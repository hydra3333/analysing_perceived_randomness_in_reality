"""E_45: Delay-Embedded Nearest-Analogue Forecast - the family's shared calculation.

What this file is for
    It holds the whole calculation of the family (the project owner's Method B). compute() turns the draws before a
    target into one whole-number score for every number of every barrel of the game; verify() works the same scores
    out again by a second, differently written route and refuses the forecast record if anything differs. Each
    variant's method.py passes its task here; the variant's fixed settings are looked up in variants.py by the
    task's variant ID.

    The science, for one barrel at one target, in whole numbers only. The barrel's earlier draws are D_1 .. D_T,
    oldest first. The present situation is the last E draws. Every earlier position s, from E to T - 1, is a past
    situation whose successor D_(s+1) is already known. Its likeness to the present is the count of numbers shared
    draw against draw at the same lag:  O(s) = sum over j = 0 .. E-1 of |D_(T-j) intersect D_(s-j)|.  theta is the
    k-th largest likeness (repeats counted); the nearest set is every position with O(s) >= theta, all ties at the
    boundary included; each has the weight 2 ** (O(s) - theta). A number's score is the total weight of the nearest
    positions whose successor holds it. Higher is better. No probability is returned, nothing is random, and no
    floating point is used.

    The division of work is the template's: the engine builds the permitted view (the draws before the target, and
    nothing else), reads the ranking, the tie order, TOP and WORST out of these scores (research/readout.read_out),
    and stores and scores the forecast. This file reads no file, uses no clock, no network and no randomness, and
    keeps nothing between calls.

Which part of the specification it carries out
    doc/Predictive_Randomness_E45_Method_Specification_v0_2.md (RAT-113): sections 3 (the calculation), 4 (the
    prefix, the contract), 5 (the second route) and 7 (the refusals). Built from the method template (RAT-102).

Which of the project's own modules it uses
    E_045.variants              VARIANTS: each variant's fixed settings
    _common.contract_forecast   MethodOutput, BarrelOutput, ScoredRanking: what compute() returns
    _common.game_profiles       get_profile: each game's barrels (lowest and highest number, how many are drawn)

What uses it
    E_045/<variant>/method.py of every variant of the family; and, through them,
    research/forecast_engine.compute_target, which calls compute() and then verify() for one target.
"""
from __future__ import annotations

from E_045.variants import VARIANTS
from _common.contract_forecast import BarrelOutput, MethodOutput, ScoredRanking
from _common.game_profiles import get_profile

# The family's ID as the engine gives it in every task: the folder E_045 without its zero padding.
METHOD_ID = 'E_45'
# The one view of the earlier draws the family accepts: the numbers of each draw as a set, without dates. It equals
# "observation_view" in every VARIANT.json of the family.
OBSERVATION_VIEW = 'UNORDERED_SET'


def _config(task, view):
    """Check that a task is for this family and its view, and that the view is the one built for this task;
    return the variant's fixed settings.

    task: the frozen MethodTask the engine built (research/forecast_engine.make_task), for example one with
        method_id 'E_45', variant_id 'ANALOG_E2_K3_V1', game_id 'POWERBALL', target_draw_number 1196,
        observation_view 'UNORDERED_SET', include_dates False.
    view: the permitted view the engine built with it (research/reader.permitted_view): its game_id, method_id,
        variant_id, target and kind must be the task's, it holds no dates, and every draw in it is before the target.
    Returns the variant's line of VARIANTS, for example VariantSettings(situation_draws=2, nearest_wanted=3,
        minimum_earlier_draws=52).
    Refuses (ValueError) a task for another method (for example method_id 'E_045' instead of 'E_45'), an unknown
    variant, any view but the unordered one without dates, or a view that was not built for this task. Such a
    refusal means the code and its declaration disagree: raised in compute(), the engine passes it on and the job
    passes the method over and ends "not cleanly"; raised in verify(), the engine records NO_FORECAST,
    METHOD_FAILED.
    """
    if task.method_id != METHOD_ID:
        raise ValueError(f'this module computes {METHOD_ID} only; the task is for {task.method_id!r}. The method ID '
                         f'is the family folder without its zero padding (folder E_045 is method E_45).')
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
    Returns one list of numbers a draw, for example [[3], [5]] for the POWERBALL barrel of two draws, or
        [[1, 2, 3, 4, 5, 6, 7], ...] for MAIN.
    Refuses (ValueError) any other barrel.
    """
    if barrel_id == 'MAIN':
        return [list(row['main']) for row in rows]
    if barrel_id == 'POWERBALL':
        return [[row['powerball']] for row in rows]
    raise ValueError(f'{METHOD_ID} knows the barrels MAIN and POWERBALL only, not {barrel_id!r}.')


def analogue_scores(selections, low, high, situation_draws, nearest_wanted):
    """The first route: every number's score, going through the past situations with Python sets.

    selections: the numbers drawn in one barrel at each earlier draw, oldest first, as _barrel_draws() returns
        them, for example [[1, 2], [3, 4], [1, 2], [3, 5], [1, 6], [3, 4], [1, 2]].
    low, high: the barrel's lowest and highest number, for example 1 and 8.
    situation_draws: E, the draws in a situation, for example 2.  nearest_wanted: k, for example 3.
        The caller has checked that there are at least E + k earlier draws (the variants need 52).
    Returns {number: score} for every number from low to high, whole numbers 0 or more, for example (the
        specification's answer A) {1: 3, 2: 2, 3: 20, 4: 4, 5: 16, 6: 1, 7: 0, 8: 0}.
    """
    draws = [frozenset(drawn) for drawn in selections]
    newest = len(draws) - 1                                  # index of D_T
    likeness = {}
    for position in range(situation_draws - 1, newest):      # index of D_s; the successor D_(s+1) exists
        likeness[position] = sum(len(draws[newest - lag] & draws[position - lag]) for lag in range(situation_draws))
    theta = sorted(likeness.values(), reverse=True)[nearest_wanted - 1]
    scores = {number: 0 for number in range(low, high + 1)}
    for position, shared in likeness.items():
        if shared >= theta:
            for number in draws[position + 1]:
                scores[number] += 2 ** (shared - theta)
    return scores


def verify_scores(selections, low, high, situation_draws, nearest_wanted):
    """The second route: the same scores by bit masks, a count of positions at each likeness from the top down,
    and the scores number by number (written differently, so that one mistake is not made twice).

    Arguments and result as for analogue_scores(); for example verify_scores([[3], [5], [3], [7], [3], [5]], 1, 8,
    2, 3) is {1: 0, 2: 0, 3: 6, 4: 0, 5: 1, 6: 0, 7: 1, 8: 0} (the specification's answer C).
    """
    masks = []
    for drawn in selections:
        mask = 0
        for number in drawn:
            mask |= 1 << (number - low)
        masks.append(mask)
    count = len(masks)
    shared_at = []                                           # (likeness, index of the successor draw)
    for successor in range(situation_draws, count):
        shared = 0
        for lag in range(situation_draws):
            shared += bin(masks[count - 1 - lag] & masks[successor - 1 - lag]).count('1')
        shared_at.append((shared, successor))
    most = situation_draws * max(len(drawn) for drawn in selections)
    theta, reached = most, 0
    while True:
        reached += sum(1 for shared, _ in shared_at if shared == theta)
        if reached >= nearest_wanted:
            break
        theta -= 1
    scores = {}
    for number in range(low, high + 1):
        bit = 1 << (number - low)
        scores[number] = sum(1 << (shared - theta) for shared, successor in shared_at
                             if shared >= theta and masks[successor] & bit)
    return scores


def _has_enough_history(rows, settings):
    """True if the view holds at least the variant's minimum of earlier draws.

    rows: view.simple_rows().  settings: the variant's line of VARIANTS.
    Returns True or False, for example False for 51 earlier draws when the minimum is 52.
    """
    return len(rows) >= settings.minimum_earlier_draws


def compute(task, view) -> MethodOutput:
    """Compute every number's score for one target draw, from the draws before it only.

    task: the frozen MethodTask.  view: the permitted view (research/reader.permitted_view): the draws before the
        target and nothing else; view.simple_rows() gives them as plain numbers.
    Returns a MethodOutput with one BarrelOutput for every barrel of the game, each holding a ScoredRanking with a
    whole-number score for every number and no probability vector; for example, for ANALOG_E2_K3_V1 in Powerball
    with the template test's 52 repeating draws before the target:
        MethodOutput(barrels={'MAIN': BarrelOutput(ranking=ScoredRanking({1: 0, ..., 15: 10, ..., 21: 10, ...})),
                              'POWERBALL': BarrelOutput(ranking=ScoredRanking({1: 12, 2: 0, ...}))})
    With fewer earlier draws than the variant's minimum (52) it returns MethodOutput(barrels={}), which the engine
    records as NO_FORECAST with the reason INSUFFICIENT_HISTORY. Its mathematics always answers once there is
    enough history, so it never raises MethodFailed.
    Refuses (ValueError, from _config) a task that is not this family's, or a view not built for it.
    """
    settings = _config(task, view)
    rows = view.simple_rows()
    if not _has_enough_history(rows, settings):
        return MethodOutput(barrels={})
    barrels = {}
    for barrel in get_profile(task.game_id).barrels:
        scores = analogue_scores(_barrel_draws(rows, barrel.barrel_id), barrel.low, barrel.high,
                                 settings.situation_draws, settings.nearest_wanted)
        barrels[barrel.barrel_id] = BarrelOutput(ranking=ScoredRanking(scores))
    return MethodOutput(barrels=barrels)


def verify(task, view, forecast, diagnostic) -> None:
    """Check the forecast record the engine assembled from compute()'s output against the second route.

    task, view: as for compute().  forecast: the record the engine built (research/readout.method_facing_record),
        for example {'record_status': 'PREDICTION_AVAILABLE', 'barrels': {'MAIN': {'scores': [0, 0, ...],
        'ranking': [...], 'top': {'labels': [...]}, 'worst': {'labels': [...]}, 'probability': {'kind': 'NONE'},
        ...}, ...}}, or {'record_status': 'INSUFFICIENT_HISTORY', 'barrels': {}} when compute() returned no barrel.
    diagnostic: always None in this system.
    Returns None when the record is right. Raises ValueError, saying which barrel and what, when it is not; the
    engine then records NO_FORECAST with the reason METHOD_FAILED. It checks the scores (whole numbers, each equal to
    the second route's) and that no probability is given; the ranking, the tie order, TOP and WORST are the
    engine's, read out from the scores.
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
        second = verify_scores(_barrel_draws(rows, barrel.barrel_id), barrel.low, barrel.high,
                               settings.situation_draws, settings.nearest_wanted)
        wanted = [second[number] for number in range(barrel.low, barrel.high + 1)]
        found = record['scores']
        if any(type(score) is not int for score in found) or found != wanted:
            raise ValueError(f'{METHOD_ID} check: the scores of barrel {barrel.barrel_id} differ from the second '
                             f'route\'s.')
        if record['probability'] != {'kind': 'NONE'}:
            raise ValueError(f'{METHOD_ID} check: barrel {barrel.barrel_id} has a probability vector, but this '
                             f'family publishes none.')
