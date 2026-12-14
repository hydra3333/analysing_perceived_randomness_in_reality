"""E_72: Gap-Sequence Spline - the shared calculation of the family (a penalised B-spline of the completed gaps).

What this file is for
    It holds the whole calculation of the family. compute() turns the draws before a target into one score for
    every number of every barrel. From the full history: the completed gaps between the number's appearances (the
    stretch before the first appearance and the gap now in progress are not gaps) and the current absence A (the
    draws since the last appearance, or every earlier draw if never drawn). With fewer than 6 gaps used, the
    predicted gap is the barrel's expected gap n / k; otherwise a uniform cubic B-spline (knots every 4 gap
    positions) with a second-order difference penalty (lambda 100) is fitted to the gaps against their order and read
    at the next position, checked finite, and floored at one draw. The score is log((A + 1) / predicted gap): an
    "overdue" ranking heuristic, not a hazard or a chance. Route 1 solves the penalised normal equations by Cholesky;
    verify() works every score out again by route 2, least squares on the augmented system, and refuses the record if
    any differs by more than max(1e-9 relative, 1e-12). It reads no file, uses no clock, no network and no
    randomness, and keeps nothing between calls. E_037's code is neither called nor changed.
Which part of the specification it carries out
    doc/Predictive_Randomness_E13_E35_E72_Method_Specification_v0_3.md (RAT-175): sections 3C, 4, 5 and 7.
Which of the project's own modules it uses
    E_072.variants              VARIANTS: each variant's gaps used and minimum history
    _common.contract_forecast   MethodOutput, BarrelOutput, ScoredRanking: what compute() returns
    _common.game_profiles       get_profile: each game's barrels
    research.method_api         MethodFailed: raised when a value is not finite
What uses it
    E_072/<variant>/method.py of the two variants; through them research/forecast_engine.compute_target; and
    tests/test_research_method_E_013_E_035_E_072.py.
"""

from __future__ import annotations

import math

import numpy
from scipy.linalg import cho_factor, cho_solve

from E_072.variants import VARIANTS
from _common.contract_forecast import BarrelOutput, MethodOutput, ScoredRanking
from _common.game_profiles import get_profile
from research.method_api import MethodFailed

# The family's ID as the engine gives it: the folder E_072 without its zero padding.
METHOD_ID = 'E_72'

# The one view the family accepts: the numbers of each draw as a set, without dates.
OBSERVATION_VIEW = 'UNORDERED_SET'

# The fewest gaps the spline is fitted to; with fewer, the barrel's expected gap n / k (section 3C step 3).
MINIMUM_GAPS = 6

# The knot spacing, in gap positions, and the roughness penalty (second-order differences), fixed (section 3C step 4).
KNOT_SPACING = 4
PENALTY = 100.0

# The predicted gap's floor: a gap is at least one draw (section 3C step 5).
SHORTEST_GAP = 1.0

# verify()'s tolerance: |found - wanted| <= max(RELATIVE_TOLERANCE * |wanted|, ABSOLUTE_FLOOR) (section 5).
RELATIVE_TOLERANCE = 1e-9
ABSOLUTE_FLOOR = 1e-12


def gaps_and_absence(history):
    """One number's completed gaps and current absence, from its full 0/1 history (section 3C step 1).

    history: 0/1 values, oldest first, draws 1 .. T.
    Returns (gaps, absence): gaps a list of whole numbers a_(i+1) - a_i between consecutive appearances (the stretch
    before the first appearance is not a gap); absence T - a_m (0 if drawn at T), or T if never drawn. For example
    appearances at draws 10, 12, 16 of 20 give ([2, 4], 4).
    """
    appearances = [draw for draw, value in enumerate(history, start=1) if value]
    gaps = [later - earlier for earlier, later in zip(appearances, appearances[1:])]
    absence = len(history) - appearances[-1] if appearances else len(history)
    return gaps, absence


def basis_row(position, intervals):
    """The uniform cubic B-spline basis at one gap position (section 3C step 4).

    position: 1 .. 1 + 4 * intervals (the gap positions and the next one).  intervals: N = ceil(G / 4).
    Knots 1 + 4j for j = -3 .. N + 3; N + 3 functions covering [1, 1 + 4N]. With t = (position - 1) / 4,
    m = min(floor(t), N - 1) and u = t - m, the non-zero values at indices m .. m + 3 are (1 - u)^3 / 6,
    (3u^3 - 6u^2 + 4) / 6, (-3u^3 + 3u^2 + 3u + 1) / 6 and u^3 / 6 (the right end 1 + 4N uses u = 1).
    Returns a float64 array of N + 3 values.
    """
    scaled = (position - 1) / KNOT_SPACING
    interval = min(math.floor(scaled), intervals - 1)
    local = scaled - interval
    values = numpy.zeros(intervals + 3)
    values[interval:interval + 4] = [(1 - local) ** 3 / 6, (3 * local ** 3 - 6 * local ** 2 + 4) / 6,
                                     (-3 * local ** 3 + 3 * local ** 2 + 3 * local + 1) / 6, local ** 3 / 6]
    return values


def predicted_gap(gaps, route):
    """The spline's raw prediction of the next gap, before the finite check and the floor (section 3C steps 4, 5).

    gaps: the G >= 6 gaps used, in order.  route: 'normal' (route 1: Cholesky of B'B + lambda D'D) or 'lstsq'
    (route 2: least squares on [B; sqrt(lambda) D] c = [g; 0]).
    Returns the basis row at G + 1 times the coefficients, as a float. For example the gaps 2, 4, 3, 7, 6, 9 give
    78485844079642522867/8119084909313843235 = 9.666833757287986 within rounding.
    """
    count = len(gaps)
    intervals = math.ceil(count / KNOT_SPACING)
    basis = numpy.array([basis_row(position, intervals) for position in range(1, count + 1)])
    differences = numpy.diff(numpy.eye(intervals + 3), n=2, axis=0)
    observed = numpy.asarray(gaps, dtype=float)
    if route == 'normal':
        coefficients = cho_solve(cho_factor(basis.T @ basis + PENALTY * differences.T @ differences),
                                 basis.T @ observed)
    elif route == 'lstsq':
        stacked = numpy.vstack([basis, math.sqrt(PENALTY) * differences])
        padded = numpy.concatenate([observed, numpy.zeros(differences.shape[0])])
        coefficients = numpy.linalg.lstsq(stacked, padded, rcond=None)[0]
    else:
        raise ValueError(f'{METHOD_ID}: unknown spline route {route!r}.')
    return float(basis_row(count + 1, intervals) @ coefficients)


def number_score(history, latest_gaps, expected_gap, route):
    """One number's score, log((A + 1) / h) (section 3C steps 1 to 6).

    history: the number's full 0/1 history, oldest first.  latest_gaps: 26 or None (every completed gap).
    expected_gap: the barrel's n / k, the fallback.  route: 'normal' or 'lstsq'.
    Returns the score as a float. For example appearances at draws 10, 12, 16, 19, 26, 32, 41 of 52 give
    log(12 / 9.666833757287986) = 0.21620582338233585.
    Refuses (MethodFailed) a raw predicted gap that is not finite (checked before the floor).
    """
    gaps, absence = gaps_and_absence(history)
    used = gaps if latest_gaps is None else gaps[-latest_gaps:]
    if len(used) < MINIMUM_GAPS:
        gap = expected_gap
    else:
        raw = predicted_gap(used, route)
        if not math.isfinite(raw):
            raise MethodFailed(f'{METHOD_ID}: the predicted gap is not finite ({raw!r}).')
        gap = max(SHORTEST_GAP, raw)
    return math.log((absence + 1) / gap)


def barrel_scores(selections, low, high, selected, settings, second_route=False):
    """One barrel's scores by route 1 (or route 2), checked finite.

    selections: as _barrel_draws() returns.  low, high: the barrel.  selected: k, how many numbers a draw takes
    from it (the fallback gap is n / k).  settings: the variant's line of VARIANTS.  second_route: False for
    compute()'s route, True for verify()'s.
    Returns {number: score as a float}. Refuses (MethodFailed) a score that is not finite.
    """
    history = indicator_matrix(selections, low, high)
    expected_gap = (high - low + 1) / selected
    route = 'lstsq' if second_route else 'normal'
    scores = [number_score(history[:, column].tolist(), settings.latest_gaps, expected_gap, route)
              for column in range(history.shape[1])]
    if not all(math.isfinite(score) for score in scores):
        raise MethodFailed(f'{METHOD_ID}: a score for numbers {low} to {high} is not finite.')
    return {low + index: float(score) for index, score in enumerate(scores)}


# ---- The interface (as every installed family) ------------------------------------------------------------------

def _config(task, view):
    """Check that a task is for this family and its view, and that the view is the one built for this task;
    return the variant's fixed settings.

    task: the frozen MethodTask, for example method_id 'E_72', variant_id 'GAP_SPLINE_FULL_V1'.
    view: the permitted view built with it.
    Returns the variant's line of VARIANTS.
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

    rows: view.simple_rows().  barrel_id: 'MAIN' or 'POWERBALL'.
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
    Returns a float64 array of shape (draws, numbers).
    """
    history = numpy.zeros((len(selections), high - low + 1))
    for draw_index, drawn in enumerate(selections):
        for number in drawn:
            history[draw_index, number - low] = 1.0
    return history


def compute(task, view) -> MethodOutput:
    """Compute every number's score for one target draw, from the draws before it only (route 1).

    task: the frozen MethodTask.  view: the permitted view.
    Returns a MethodOutput with one BarrelOutput a barrel, each a ScoredRanking of floats, no probability vector;
    MethodOutput(barrels={}) with fewer earlier draws than the variant's minimum.
    Refuses (ValueError, from _config) a task not this family's; MethodFailed for a value that is not finite.
    """
    settings = _config(task, view)
    rows = view.simple_rows()
    if len(rows) < settings.minimum_earlier_draws:
        return MethodOutput(barrels={})
    barrels = {}
    for barrel in get_profile(task.game_id).barrels:
        scores = barrel_scores(_barrel_draws(rows, barrel.barrel_id), barrel.low, barrel.high, barrel.selected,
                               settings)
        barrels[barrel.barrel_id] = BarrelOutput(ranking=ScoredRanking(scores), probability=None)
    return MethodOutput(barrels=barrels)


def verify(task, view, forecast, diagnostic) -> None:
    """Check the forecast record against route 2, number by number, within max(1e-9 relative, 1e-12).

    task, view: as for compute().  forecast: the record the engine built.  diagnostic: always None.
    Returns None when the record is right. Raises ValueError, naming the barrel and what differs, when it is not
    (route 2's MethodFailed is turned into ValueError, the only exception the engine catches from verify).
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
        try:
            wanted = barrel_scores(_barrel_draws(rows, barrel.barrel_id), barrel.low, barrel.high, barrel.selected,
                                   settings, second_route=True)
        except MethodFailed as failure:
            raise ValueError(f'{METHOD_ID} check: the second route failed: {failure}') from failure
        found = record['scores']
        if (len(found) != len(wanted) or any(type(score) is not float for score in found)
                or not all(math.isfinite(score) for score in found)):
            raise ValueError(f'{METHOD_ID} check: barrel {barrel.barrel_id} does not hold one finite float a '
                             f'number.')
        for number, score in zip(range(barrel.low, barrel.high + 1), found):
            if abs(score - wanted[number]) > max(RELATIVE_TOLERANCE * abs(wanted[number]), ABSOLUTE_FLOOR):
                raise ValueError(f'{METHOD_ID} check: barrel {barrel.barrel_id} number {number}: {score!r} differs '
                                 f'from the second route\'s {wanted[number]!r}.')
        if record['probability'] != {'kind': 'NONE'}:
            raise ValueError(f'{METHOD_ID} check: barrel {barrel.barrel_id} has a probability vector; this family '
                             f'publishes none.')
