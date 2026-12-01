"""E_59: Draw-Conditioned Coupled Latent-Wave Field - the family's shared calculation.

What this file is for
    It holds the family's whole calculation, through the shared helper _shared/wave_fit_v1.py. compute() turns the
    draws before a target into one score for every number of every barrel of the game; verify() works the same
    scores out again by the helper's second, differently written route and refuses the forecast record if
    anything differs. Each variant's method.py passes its task here; the variant's fixed settings are looked up in
    variants.py by the task's variant ID.

    The science, for one barrel at one target (specification sections 2 and 3). A rank-one coupled wave makes each
    number's weight a constant plus one sinusoid at a frequency shared by the whole barrel, each number with its
    own size and timing. To first order the best such wave is a least-squares fit of each number's 0/1 history on
    a cosine and a sine at one grid frequency. The frequency is the one that explains most, summed over the
    barrel, judged on the whole history; in this family
    the rhythm comes from all the earlier draws, as in E_58, but each number's timing on it is re-estimated at every
    target from the latest draws only (finite-window re-estimation: the draw-conditioned field). A number's score is
    its fitted wave at the target with the constant left out, an exact fraction handed to the engine as one
    correctly rounded float. Higher is better. No probability is returned and nothing is random. Inspired by de
    Broglie-Bohm's guiding wave; not a physical model and no evidence of one.

    The division of work is the template's: the engine builds the permitted view (the draws before the target, and
    nothing else), reads the ranking, the tie order, TOP and WORST out of these scores (research/readout.read_out),
    and stores and scores the forecast. This file reads no file, uses no clock, no network and no randomness, and
    keeps nothing between calls.

Which part of the specification it carries out
    doc/Predictive_Randomness_E58_E59_Method_Specification_v0_2.md (RAT-117): sections 3 (the
    calculation), 4 (the prefix, the contract), 5 (the second route) and 7 (the refusals). Built from the method
    template (RAT-102).

Which of the project's own modules it uses
    E_059.variants              VARIANTS: each variant's fixed settings
    _shared.wave_fit_v1         wave_scores (first route), wave_scores_by_elimination (second), NoAdmissibleStep
    _common.contract_forecast   MethodOutput, BarrelOutput, ScoredRanking: what compute() returns
    _common.game_profiles       get_profile: each game's barrels (lowest and highest number, how many are drawn)
    research.method_api         MethodFailed: the declared failure when no step can be fitted (never with 104 draws)

What uses it
    E_059/<variant>/method.py of every variant of the family; and, through them,
    research/forecast_engine.compute_target, which calls compute() and then verify() for one target.
"""
from __future__ import annotations

from E_059.variants import VARIANTS
from _shared import wave_fit_v1 as WF
from _common.contract_forecast import BarrelOutput, MethodOutput, ScoredRanking
from _common.game_profiles import get_profile
from research.method_api import MethodFailed

# The family's ID as the engine gives it in every task: the folder E_059 without its zero padding.
METHOD_ID = 'E_59'
# The one view of the earlier draws the family accepts: the numbers of each draw as a set, without dates. It equals
# "observation_view" in every VARIANT.json of the family.
OBSERVATION_VIEW = 'UNORDERED_SET'


def _config(task, view):
    """Check that a task is for this family and its view, and that the view is the one built for this task;
    return the variant's fixed settings.

    task: the frozen MethodTask the engine built (research/forecast_engine.make_task), for example one with
        method_id 'E_59', variant_id 'DBB_PILOT_WAVE_W104_V1', game_id 'POWERBALL', observation_view
        'UNORDERED_SET', include_dates False.
    view: the permitted view the engine built with it (research/reader.permitted_view): its game_id, method_id,
        variant_id, target and kind must be the task's, it holds no dates, and every draw in it is before the target.
    Returns the variant's line of VARIANTS, for example
        VariantSettings(span=104, minimum_earlier_draws=104).
    Refuses (ValueError) a task for another method (for example method_id 'E_059' instead of 'E_59'), an
        unknown variant, any view but the unordered one without dates, or a view that was not built for this task.
    """
    if task.method_id != METHOD_ID:
        raise ValueError(f'this module computes {METHOD_ID} only; the task is for {task.method_id!r}. The method ID '
                         f'is the family folder without its zero padding (folder E_059 is method E_59).')
    if task.variant_id not in VARIANTS:
        raise ValueError(f'{METHOD_ID} has no variant {task.variant_id!r} in variants.py. Add its line there, with '
                         f'the same name as its folder and VARIANT.json.')
    if task.observation_view != OBSERVATION_VIEW or task.include_dates:
        raise ValueError(f'{METHOD_ID} uses the {OBSERVATION_VIEW} view without dates; the task asks for '
                         f'{task.observation_view!r} with include_dates={task.include_dates}. Correct '
                         f'"observation_view" in VARIANT.json.')
    task_says = (task.game_id, task.method_id, task.variant_id, task.target_draw_number, task.observation_view)
    view_says = (view.game_id, view.method_id, view.variant_id, view.target, view.kind)
    if (view_says != task_says or view.draw_date is not None
            or any(int(draw) >= task.target_draw_number for draw in view.draw_number)):
        raise ValueError(f'{METHOD_ID}: the view (game, method, variant, target, kind {view_says}) is not the one '
                         f'built for the task {task_says}, holds dates, or holds a draw at or after the target. '
                         f'Only the engine builds a view; a test that builds its own must build it for its task.')
    return VARIANTS[task.variant_id]


def _barrel_draws(rows, barrel_id):
    """The numbers drawn in one barrel at each earlier draw, oldest first.

    rows: the permitted view's rows, view.simple_rows(), oldest first, at consecutive draw numbers (the engine's
        reader refuses a prefix with a missing or nonconsecutive draw), for example
        [{'draw': 1144, 'main': [1, 2, 3, 4, 5, 6, 7], 'powerball': 3}, ...]. An Oz Lotto row has no 'powerball'
        and never its supplementary numbers: a method never sees those.
    barrel_id: 'MAIN' or 'POWERBALL'.
    Returns one list of numbers a draw, for example [[3], [5]] for the POWERBALL barrel of two draws.
    Refuses (ValueError) any other barrel.
    """
    if barrel_id == 'MAIN':
        return [list(row['main']) for row in rows]
    if barrel_id == 'POWERBALL':
        return [[row['powerball']] for row in rows]
    raise ValueError(f'{METHOD_ID} knows the barrels MAIN and POWERBALL only, not {barrel_id!r}.')


def _has_enough_history(rows, settings):
    """True if the view holds at least the variant's minimum of earlier draws.

    rows: view.simple_rows().  settings: the variant's line of VARIANTS.
    Returns True or False, for example False for 103 earlier draws when the minimum is 104.
    """
    return len(rows) >= settings.minimum_earlier_draws


def compute(task, view) -> MethodOutput:
    """Compute every number's score for one target draw, from the draws before it only.

    task: the frozen MethodTask.  view: the permitted view (research/reader.permitted_view): the draws before the
        target and nothing else; view.simple_rows() gives them as plain numbers.
    Returns a MethodOutput with one BarrelOutput for every barrel of the game, each holding a ScoredRanking with a
    float score for every number (the exact fraction correctly rounded) and no probability vector; for example, for
    104 earlier draws of four groups of three in turn, the newest the fourth (the specification's answer P):
        MethodOutput(barrels={'MAIN': BarrelOutput(ranking=ScoredRanking({1: 0.5, ..., 7: -0.5, ...})), ...})
    With fewer earlier draws than the variant's minimum (104) it returns MethodOutput(barrels={}), which the engine
    records as NO_FORECAST with the reason INSUFFICIENT_HISTORY.
    Raises MethodFailed, naming the barrel, if no step can be fitted (it cannot happen with 104 earlier draws).
    Refuses (ValueError, from _config) a task that is not this family's, or a view not built for it.
    """
    settings = _config(task, view)
    rows = view.simple_rows()
    if not _has_enough_history(rows, settings):
        return MethodOutput(barrels={})
    barrels = {}
    for barrel in get_profile(task.game_id).barrels:
        try:
            _, scores = WF.wave_scores(_barrel_draws(rows, barrel.barrel_id), barrel.low, barrel.high, settings.span)
        except WF.NoAdmissibleStep as failure:
            raise MethodFailed(f'{METHOD_ID} {task.variant_id}: barrel {barrel.barrel_id}: '
                               f'{failure}') from failure
        barrels[barrel.barrel_id] = BarrelOutput(ranking=ScoredRanking(
            {number: float(score) for number, score in scores.items()}))
    return MethodOutput(barrels=barrels)


def verify(task, view, forecast, diagnostic) -> None:
    """Check the forecast record the engine assembled from compute()'s output against the second route.

    task, view: as for compute().  forecast: the record the engine built (research/readout.method_facing_record),
        for example {'record_status': 'PREDICTION_AVAILABLE', 'barrels': {'MAIN': {'scores': [0.5, 0.0, ...],
        'ranking': [...], 'top': {'labels': [...]}, 'worst': {'labels': [...]}, 'probability': {'kind': 'NONE'},
        ...}, ...}}, or {'record_status': 'INSUFFICIENT_HISTORY', 'barrels': {}} when compute() returned no barrel.
    diagnostic: always None in this system.
    Returns None when the record is right. Raises ValueError, saying which barrel and what, when it is not; the
    engine then records NO_FORECAST with the reason METHOD_FAILED. It checks the status, that every score is a
    float equal to the second route's exact score correctly rounded, and that no probability is given; the
    ranking, the tie order, TOP and WORST are the engine's, read out from the scores.
    """
    settings = _config(task, view)
    if diagnostic is not None:
        raise ValueError(f'{METHOD_ID} declares no diagnostic record, but one was given.')
    if not isinstance(forecast, dict):
        raise ValueError(f'{METHOD_ID} check: the forecast record is not a record.')
    rows = view.simple_rows()
    if not _has_enough_history(rows, settings):
        if forecast.get('record_status') != 'INSUFFICIENT_HISTORY' or forecast.get('barrels'):
            raise ValueError(f'{METHOD_ID} check: too few earlier draws ({len(rows)}), but the record is not '
                             f'INSUFFICIENT_HISTORY with no barrel.')
        return
    if forecast.get('record_status') != 'PREDICTION_AVAILABLE':
        raise ValueError(f'{METHOD_ID} check: enough earlier draws, but the record is '
                         f'{forecast.get("record_status")!r}.')
    barrels = get_profile(task.game_id).barrels
    if set(forecast['barrels']) != {barrel.barrel_id for barrel in barrels}:
        raise ValueError(f'{METHOD_ID} check: the record has the barrels {sorted(forecast["barrels"])}, not the '
                         f'game\'s.')
    for barrel in barrels:
        record = forecast['barrels'][barrel.barrel_id]
        try:
            _, second = WF.wave_scores_by_elimination(_barrel_draws(rows, barrel.barrel_id), barrel.low,
                                                      barrel.high, settings.span)
        except WF.NoAdmissibleStep as failure:
            raise ValueError(f'{METHOD_ID} check: barrel {barrel.barrel_id}: the second route finds '
                             f'{failure}') from failure
        wanted = [float(second[number]) for number in range(barrel.low, barrel.high + 1)]
        found = record['scores']
        if any(type(score) is not float for score in found) or found != wanted:
            raise ValueError(f'{METHOD_ID} check: the scores of barrel {barrel.barrel_id} differ from the second '
                             f'route\'s.')
        if record['probability'] != {'kind': 'NONE'}:
            raise ValueError(f'{METHOD_ID} check: barrel {barrel.barrel_id} has a probability vector, but this '
                             f'family publishes none.')
