"""E_11: Change-Point Segmented Propensities - the shared calculation of the family (Bayesian online change-point
detection of each number's rate, exact, every run length kept).

What this file is for
    It holds the whole calculation of the family. compute() turns the draws before a target into one score for
    every number of every barrel of the game: the posterior predictive chance that the number is drawn at the
    target, under a model in which each number's chance is constant within segments and begins afresh, at draws
    no one announces, with a constant hazard. verify() works the same chances out by a second, differently written
    route (the log-space segment recursion) and refuses the forecast record if any differs by more than a relative
    1e-9. Each variant's method.py passes its task here; the variant's fixed hazard is looked up in variants.py.
    It reads no file, uses no clock, no network and no randomness, and keeps nothing between calls.
Which part of the specification it carries out
    doc/Predictive_Randomness_E33_E11_Method_Specification_v0_2.md (RAT-172): sections 3 (E_11's calculation),
    4 (earlier draws only, determinism), 5 (the second route) and 7 (refusals).
Which of the project's own modules it uses
    E_011.variants              VARIANTS: each variant's fixed hazard and minimum history
    _common.contract_forecast   MethodOutput, BarrelOutput, ScoredRanking: what compute() returns
    _common.game_profiles       get_profile: each game's barrels (lowest and highest number, how many are drawn)
    research.method_api         MethodFailed: raised when a value is not finite
What uses it
    E_011/<variant>/method.py of both variants; through them research/forecast_engine.compute_target; and
    tests/test_research_method_E_011_E_033.py.
"""

from __future__ import annotations

import numpy
from scipy.special import betaln

from E_011.variants import VARIANTS
from _common.contract_forecast import BarrelOutput, MethodOutput, ScoredRanking
from _common.game_profiles import get_profile
from research.method_api import MethodFailed

# The family's ID as the engine gives it: the folder E_011 without its zero padding.
METHOD_ID = 'E_11'

# The one view the family accepts: the numbers of each draw as a set, without dates.
OBSERVATION_VIEW = 'UNORDERED_SET'

# The prior's strength in draws (specification section 3): Beta(2q, 2(1 - q)) for a barrel's fair rate q, so a new
# segment starts at the fair rate, worth two draws of evidence. Fixed before any run on real draws.
PRIOR_STRENGTH = 2.0

# verify()'s tolerance: the two routes must agree within this relative difference (specification section 5).
RELATIVE_TOLERANCE = 1e-9


def _config(task, view):
    """Check that a task is for this family and its view, and that the view is the one built for this task;
    return the variant's fixed settings.

    task: the frozen MethodTask, for example one with method_id 'E_11', variant_id 'BOCPD_H52_V1', game_id
        'POWERBALL', target_draw_number 1600, observation_view 'UNORDERED_SET', include_dates False.
    view: the permitted view built with it (its game, method, variant, target and kind are the task's; no dates;
        every draw before the target).
    Returns the variant's line of VARIANTS, for example VariantSettings(hazard=1/52, minimum_earlier_draws=52).
    Refuses (ValueError) a task for another method, an unknown variant, any view but the unordered one without
    dates, or a view not built for this task.
    """
    if task.method_id != METHOD_ID:
        raise ValueError(f'this module computes {METHOD_ID} only; the task is for {task.method_id!r}.')
    if task.variant_id not in VARIANTS:
        raise ValueError(f'{METHOD_ID} has no variant {task.variant_id!r} in variants.py.')
    if task.observation_view != OBSERVATION_VIEW or task.include_dates:
        raise ValueError(f'{METHOD_ID} uses the {OBSERVATION_VIEW} view without dates; the task asks for '
                         f'{task.observation_view!r} with include_dates={task.include_dates}.')
    task_says = (task.game_id, task.method_id, task.variant_id, task.target_draw_number, task.observation_view)
    view_says = (view.game_id, view.method_id, view.variant_id, view.target, view.kind)
    if (view_says != task_says or view.draw_date is not None
            or any(int(draw) >= task.target_draw_number for draw in view.draw_number)):
        raise ValueError(f'{METHOD_ID}: the view {view_says} is not the one built for the task {task_says}, holds '
                         f'dates, or holds a draw at or after the target.')
    return VARIANTS[task.variant_id]


def _barrel_draws(rows, barrel_id):
    """The numbers drawn in one barrel at each earlier draw, oldest first.

    rows: view.simple_rows(), for example [{'draw': 1144, 'main': [1, 2, 3, 4, 5, 6, 7], 'powerball': 3}, ...].
    barrel_id: 'MAIN' or 'POWERBALL'.
    Returns one list of numbers a draw, for example [[3], [5]] for the POWERBALL barrel of two draws.
    Refuses (ValueError) any other barrel.
    """
    if barrel_id == 'MAIN':
        return [list(row['main']) for row in rows]
    if barrel_id == 'POWERBALL':
        return [[row['powerball']] for row in rows]
    raise ValueError(f'{METHOD_ID} knows the barrels MAIN and POWERBALL only, not {barrel_id!r}.')


def indicator_matrix(selections, low, high):
    """Each number's 0/1 history: row t is draw t (oldest first), column j is number low + j.

    selections: as _barrel_draws() returns, for example [[3], [5]].  low, high: the barrel's numbers, e.g. 1, 20.
    Returns a float64 array of shape (draws, numbers), for example [[0, 0, 1, 0, 0, ...], [0, 0, 0, 0, 1, ...]].
    """
    history = numpy.zeros((len(selections), high - low + 1))
    for draw_index, drawn in enumerate(selections):
        for number in drawn:
            history[draw_index, number - low] = 1.0
    return history


def prior_of(fair_rate):
    """The Beta prior of a new segment, centred on the barrel's fair rate.

    fair_rate: how many are drawn divided by how many numbers there are, for example 0.2 (7 of 35).
    Returns (a0, b0), for example (0.4, 1.6).
    """
    return PRIOR_STRENGTH * fair_rate, PRIOR_STRENGTH * (1.0 - fair_rate)


def predictive_by_forward_recursion(history, hazard, a0, b0):
    """Route 1 (specification section 3, steps 2 and 3): the chance that each number is drawn at the target.

    history: indicator_matrix(...), shape (draws T, numbers N); T may be 0.
    hazard: the chance that a new segment begins before a draw, for example 1/52.  a0, b0: the prior.
    Before draw t + 1 the run-length state r (the earlier draws of the segment the draw joins) has chance
    pi(0) = hazard and pi(r) = (1 - hazard) w_t(r); each state's chance of a 1 is (a0 + k_r) / (a0 + b0 + r). The
    weights w are updated by each draw's likelihood and normalised after every draw. Every r is kept.
    Returns a float64 array of N chances, for example [0.4615384615...] for one number after one draw holding it
    at hazard 1/52 with the prior (0.4, 1.6) (exactly 6/13).
    """
    draws, numbers = history.shape
    weights = numpy.zeros((numbers, 0))      # w_t(r) for r = 1..t, one row a number
    ones = numpy.zeros((numbers, 0))         # k_r: the 1s among the last r draws, for r = 1..t
    for draw_index in range(draws + 1):
        if draw_index == 0:
            state_chance = numpy.ones((numbers, 1))
        else:
            state_chance = numpy.hstack([numpy.full((numbers, 1), hazard), (1.0 - hazard) * weights])
        state_ones = numpy.hstack([numpy.zeros((numbers, 1)), ones])
        run_lengths = numpy.arange(state_ones.shape[1], dtype=float)
        chance_of_one = (a0 + state_ones) / (a0 + b0 + run_lengths)
        if draw_index == draws:
            if draws == 0:
                return a0 / (a0 + b0) * numpy.ones(numbers)
            return (state_chance * chance_of_one).sum(axis=1)
        drawn = history[draw_index][:, None]
        weights = state_chance * numpy.where(drawn == 1.0, chance_of_one, 1.0 - chance_of_one)
        weights = weights / weights.sum(axis=1, keepdims=True)
        ones = state_ones + drawn
    raise AssertionError('unreachable')


def predictive_by_segment_recursion(history, hazard, a0, b0):
    """Route 2 (specification section 5): the same chances by a different route, in logs.

    history, hazard, a0, b0: as for route 1.
    log F(t) = log-sum-exp over s = 1..t of log F(s - 1) + log c_s + (t - s) log(1 - hazard) + log ML(s..t), with
    F(0) = 1, c_1 = 1, c_s = hazard for s > 1, and ML the ordered-sequence Beta-Bernoulli marginal likelihood
    B(a0 + k, b0 + n - k) / B(a0, b0) (no binomial coefficient). The last segment starts at s with chance
    proportional to F(s - 1) c_s (1 - hazard)^(T - s) ML(s..T); the target's chance is
    hazard q + (1 - hazard) times the sum over s of that chance times (a0 + k_s) / (a0 + b0 + T - s + 1).
    Returns a float64 array of N chances, equal to route 1's within rounding (for example 6/13 as above).
    """
    draws, numbers = history.shape
    fair_part = a0 / (a0 + b0)
    if draws == 0:
        return fair_part * numpy.ones(numbers)
    cumulative = numpy.vstack([numpy.zeros(numbers), numpy.cumsum(history, axis=0)])
    log_f = numpy.zeros((draws + 1, numbers))
    log_hazard, log_stay = numpy.log(hazard), numpy.log1p(-hazard)
    prior_beta = betaln(a0, b0)

    def last_segment_terms(end):
        starts = numpy.arange(1, end + 1)
        ones_in = cumulative[end] - cumulative[starts - 1]
        lengths = (end - starts + 1)[:, None].astype(float)
        log_ml = betaln(a0 + ones_in, b0 + lengths - ones_in) - prior_beta
        log_c = numpy.where(starts == 1, 0.0, log_hazard)[:, None]
        terms = log_f[starts - 1] + log_c + ((end - starts) * log_stay)[:, None] + log_ml
        return terms, ones_in, lengths

    for end in range(1, draws + 1):
        terms, _, _ = last_segment_terms(end)
        largest = terms.max(axis=0)
        log_f[end] = largest + numpy.log(numpy.exp(terms - largest).sum(axis=0))
    terms, ones_in, lengths = last_segment_terms(draws)
    chances = numpy.exp(terms - terms.max(axis=0))
    chances = chances / chances.sum(axis=0)
    continuing = (chances * (a0 + ones_in) / (a0 + b0 + lengths)).sum(axis=0)
    return hazard * fair_part + (1.0 - hazard) * continuing


def barrel_chances(selections, low, high, selected, hazard, route):
    """One barrel's chances by the route given, checked finite.

    selections: as _barrel_draws() returns.  low, high, selected: the barrel, for example 1, 35, 7.
    hazard: the variant's hazard.  route: predictive_by_forward_recursion or predictive_by_segment_recursion.
    Returns {number: chance as a float}, for example {1: 0.19..., 2: 0.21..., ...}.
    Refuses (MethodFailed) a chance that is not finite or not between 0 and 1, naming the barrel's range.
    """
    a0, b0 = prior_of(selected / (high - low + 1))
    chances = route(indicator_matrix(selections, low, high), hazard, a0, b0)
    if not numpy.all(numpy.isfinite(chances)) or numpy.any(chances < 0.0) or numpy.any(chances > 1.0):
        raise MethodFailed(f'{METHOD_ID}: a chance for numbers {low} to {high} is not finite or not between 0 '
                           f'and 1.')
    return {low + index: float(chance) for index, chance in enumerate(chances)}


def second_route_chances(selections, low, high, selected, hazard, route=None):
    """verify()'s chances by route 2, a mathematical failure turned into the ValueError the engine records as
    NO_FORECAST, METHOD_FAILED (the engine catches only ValueError from verify; review finding E11-B01).

    selections, low, high, selected, hazard: as for barrel_chances.  route: route 2 unless a test gives another.
    Returns {number: chance}, as barrel_chances.
    Refuses (ValueError) with MethodFailed's detail when route 2's chances are not finite or not in 0..1.
    """
    try:
        return barrel_chances(selections, low, high, selected, hazard, route or predictive_by_segment_recursion)
    except MethodFailed as failure:
        raise ValueError(f'{METHOD_ID} check: the second route failed: {failure}') from failure


def compute(task, view) -> MethodOutput:
    """Compute every number's score for one target draw, from the draws before it only (route 1).

    task: the frozen MethodTask.  view: the permitted view.
    Returns a MethodOutput with one BarrelOutput a barrel, each a ScoredRanking of floats (no probability vector),
    for example MethodOutput(barrels={'MAIN': BarrelOutput(ranking=ScoredRanking({1: 0.198..., ...})), ...});
    MethodOutput(barrels={}) with fewer earlier draws than the variant's minimum.
    Refuses (ValueError, from _config) a task not this family's; MethodFailed for a value that is not finite.
    """
    settings = _config(task, view)
    rows = view.simple_rows()
    if len(rows) < settings.minimum_earlier_draws:
        return MethodOutput(barrels={})
    barrels = {}
    for barrel in get_profile(task.game_id).barrels:
        scores = barrel_chances(_barrel_draws(rows, barrel.barrel_id), barrel.low, barrel.high, barrel.selected,
                                settings.hazard, predictive_by_forward_recursion)
        barrels[barrel.barrel_id] = BarrelOutput(ranking=ScoredRanking(scores), probability=None)
    return MethodOutput(barrels=barrels)


def verify(task, view, forecast, diagnostic) -> None:
    """Check the forecast record against route 2, number by number, within a relative 1e-9.

    task, view: as for compute().  forecast: the record the engine built, for example {'record_status':
        'PREDICTION_AVAILABLE', 'barrels': {'MAIN': {'scores': [0.198..., ...], 'probability': {'kind': 'NONE'},
        ...}, ...}}.  diagnostic: always None.
    Returns None when the record is right. Raises ValueError, naming the barrel and what differs, when it is not.
    """
    settings = _config(task, view)
    if diagnostic is not None:
        raise ValueError(f'{METHOD_ID} declares no diagnostic record, but one was given.')
    if not isinstance(forecast, dict):
        raise ValueError(f'{METHOD_ID} check: the forecast record is not a record.')
    rows = view.simple_rows()
    if len(rows) < settings.minimum_earlier_draws:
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
        wanted = second_route_chances(_barrel_draws(rows, barrel.barrel_id), barrel.low, barrel.high,
                                      barrel.selected, settings.hazard)
        found = record['scores']
        if (len(found) != len(wanted) or any(type(score) is not float for score in found)
                or not all(numpy.isfinite(found))):
            raise ValueError(f'{METHOD_ID} check: barrel {barrel.barrel_id} does not hold one finite float a '
                             f'number.')
        for number, score in zip(range(barrel.low, barrel.high + 1), found):
            if abs(score - wanted[number]) > RELATIVE_TOLERANCE * abs(wanted[number]):
                raise ValueError(f'{METHOD_ID} check: barrel {barrel.barrel_id} number {number}: {score!r} differs '
                                 f'from the second route\'s {wanted[number]!r} by more than a relative '
                                 f'{RELATIVE_TOLERANCE}.')
        if record['probability'] != {'kind': 'NONE'}:
            raise ValueError(f'{METHOD_ID} check: barrel {barrel.barrel_id} has a probability vector; this family '
                             f'publishes none.')
