"""E_37: Spline and Local-Polynomial Extrapolation - the shared calculation of the family (a parametric spline of
each number's recent path, and a penalised B-spline of each number's history).

What this file is for
    It holds the whole calculation of the family. compute() turns the draws before a target into one score for
    every number of every barrel. PARAM variants: each number's points (recent rate, absence), both in 13-draw
    windows, over the latest M draws; a parametric natural cubic spline through them by chord length, extended
    along its end tangent by the average distance per draw; the score is how much nearer the extended point lies to
    the "drawn" next point than to the "not drawn" one. PSPLINE variants: a cubic B-spline with knots every 13 draws
    and a second-order difference penalty (lambda 100) fitted to the number's 0/1 history over the span; the score
    is its value (END) or slope (SLOPE) at the target, one draw past the data. verify() works every score out again
    by a second route (scipy's natural spline derivative; least squares on the augmented system) and refuses the
    record if any differs by more than max(1e-9 relative, 1e-12). It reads no file, uses no clock, no network and
    no randomness, and keeps nothing between calls.
Which part of the specification it carries out
    doc/Predictive_Randomness_E37_Method_Specification_v0_2.md (RAT-173): sections 3A, 3B, 4, 5 and 7.
Which of the project's own modules it uses
    E_037.variants              VARIANTS: each variant's kind, settings and minimum history
    _common.contract_forecast   MethodOutput, BarrelOutput, ScoredRanking: what compute() returns
    _common.game_profiles       get_profile: each game's barrels
    research.method_api         MethodFailed: raised when a value is not finite
What uses it
    E_037/<variant>/method.py of the six variants; through them research/forecast_engine.compute_target; and
    tests/test_research_method_E_037.py.
"""

from __future__ import annotations

import math

import numpy
from scipy.interpolate import CubicSpline

from E_037.variants import VARIANTS
from _common.contract_forecast import BarrelOutput, MethodOutput, ScoredRanking
from _common.game_profiles import get_profile
from research.method_api import MethodFailed

# The family's ID as the engine gives it: the folder E_037 without its zero padding.
METHOD_ID = 'E_37'

# The one view the family accepts: the numbers of each draw as a set, without dates.
OBSERVATION_VIEW = 'UNORDERED_SET'

# The unit of both measures of the plane, and the P-spline's knot spacing, in draws (specification 3A, 3B).
WINDOW = 13

# The P-spline's roughness penalty (second-order differences), fixed before any run on real draws.
PENALTY = 100.0

# verify()'s tolerance: |found - wanted| <= max(RELATIVE_TOLERANCE * |wanted|, ABSOLUTE_FLOOR) (section 5).
RELATIVE_TOLERANCE = 1e-9
ABSOLUTE_FLOOR = 1e-12


def _config(task, view):
    """Check that a task is for this family and its view, and that the view is the one built for this task;
    return the variant's fixed settings.

    task: the frozen MethodTask, for example method_id 'E_37', variant_id 'PSPLINE_END_W104_V1'.
    view: the permitted view built with it.
    Returns the variant's line of VARIANTS, for example VariantSettings(kind='PSPLINE', trajectory=None, span=104,
    reading='END', minimum_earlier_draws=104).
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


# ---- The parametric spline (specification 3A) ------------------------------------------------------------------

def trajectory(history, trajectory_length):
    """One number's retained knots and its two possible next points, in whole-number units (counts and ages).

    history: the number's 0/1 history, oldest first, a sequence of 0 and 1 of length T (T >= trajectory_length + 12).
    trajectory_length: M, for example 26.
    For each draw t: count(t) = the 1s among draws t-12..t; age(t) = t minus the last draw at or before t holding the
    number, or t if none. The points (count, age) for t = T-M+1..T; consecutive equal points merged.
    Returns (knots, drawn_next, not_drawn_next): knots a list of (count, age) pairs; drawn_next = (count(T) + 1 -
    x(T-12), 0); not_drawn_next = (count(T) - x(T-12), age(T) + 1). Divide by 13 for the plane's coordinates.
    For example a history of 40 zeros and M = 26 gives knots (0, 15) .. (0, 40), drawn_next (1, 0),
    not_drawn_next (0, 41).
    """
    total = len(history)
    last_drawn = 0
    counts, ages = [], []
    for t in range(1, total + 1):
        if history[t - 1]:
            last_drawn = t
        counts.append(sum(history[max(0, t - WINDOW):t]))
        ages.append(t - last_drawn)
    points = [(int(counts[t - 1]), int(ages[t - 1])) for t in range(total - trajectory_length + 1, total + 1)]
    knots = [points[0]] + [point for previous, point in zip(points, points[1:]) if point != previous]
    leaving = int(history[total - WINDOW])
    drawn_next = (int(counts[-1]) + 1 - leaving, 0)
    not_drawn_next = (int(counts[-1]) - leaving, int(ages[-1]) + 1)
    return knots, drawn_next, not_drawn_next


def _chord_parameter(coordinates):
    """The cumulative chord length of a list of plane points: s_0 = 0, s_j = s_(j-1) + |Q_j - Q_(j-1)|.

    coordinates: a float64 array of shape (J + 1, 2).  Returns a float64 array of J + 1 values.
    """
    steps = numpy.sqrt(((coordinates[1:] - coordinates[:-1]) ** 2).sum(axis=1))
    return numpy.concatenate([[0.0], numpy.cumsum(steps)])


def end_slopes_by_moments(parameter, coordinates):
    """Route 1: the natural cubic spline's first derivative at its last knot, for each coordinate.

    parameter: s_0 .. s_J (strictly increasing, J >= 2).  coordinates: shape (J + 1, 2).
    Solves the moments' tridiagonal system (M_0 = M_J = 0) by the Thomas algorithm, then
    y'(s_J) = (y_J - y_(J-1)) / d + d M_(J-1) / 6 with d = s_J - s_(J-1).
    Returns a float64 array of 2 slopes, for example [0.0, 1.0] for points evenly along the second axis.
    """
    gaps = numpy.diff(parameter)
    count = len(parameter) - 1
    lower = gaps[:-1].copy()
    diagonal = 2.0 * (gaps[:-1] + gaps[1:])
    upper = gaps[1:].copy()
    right = 6.0 * ((coordinates[2:] - coordinates[1:-1]) / gaps[1:, None]
                   - (coordinates[1:-1] - coordinates[:-2]) / gaps[:-1, None])
    for index in range(1, count - 1):
        factor = lower[index] / diagonal[index - 1]
        diagonal[index] -= factor * upper[index - 1]
        right[index] -= factor * right[index - 1]
    moments = numpy.zeros_like(right)
    moments[-1] = right[-1] / diagonal[-1]
    for index in range(count - 3, -1, -1):
        moments[index] = (right[index] - upper[index] * moments[index + 1]) / diagonal[index]
    last_gap = gaps[-1]
    return (coordinates[-1] - coordinates[-2]) / last_gap + last_gap * moments[-1] / 6.0


def end_slopes_by_scipy(parameter, coordinates):
    """Route 2: the same derivatives by scipy's natural cubic spline (CubicSpline, bc_type='natural').

    parameter, coordinates: as for end_slopes_by_moments.  Returns a float64 array of 2 slopes.
    """
    return CubicSpline(parameter, coordinates, axis=0, bc_type='natural')(parameter[-1], 1)


def parametric_score(history, trajectory_length, slopes):
    """One number's parametric-spline score (specification 3A steps 1 to 7).

    history: the number's 0/1 history, oldest first.  trajectory_length: M.
    slopes: end_slopes_by_moments or end_slopes_by_scipy.
    Returns |P* - P_0|^2 - |P* - P_1|^2 as a float, with P* = Q_J + h (end slopes), h = s_J / (M - 1); with fewer
    than three retained knots (or a zero length) P* = Q_J. For example a number never drawn in 101 earlier draws, M
    26, gives -10202/169 = -60.3668639...
    """
    knots, drawn_next, not_drawn_next = trajectory(history, trajectory_length)
    coordinates = numpy.array(knots, dtype=float) / WINDOW
    parameter = _chord_parameter(coordinates)
    if len(knots) < 3 or parameter[-1] == 0.0:
        extended = coordinates[-1]
    else:
        step = parameter[-1] / (trajectory_length - 1)
        extended = coordinates[-1] + step * slopes(parameter, coordinates)
    drawn_point = numpy.array(drawn_next, dtype=float) / WINDOW
    not_drawn_point = numpy.array(not_drawn_next, dtype=float) / WINDOW
    return float(((extended - not_drawn_point) ** 2).sum() - ((extended - drawn_point) ** 2).sum())


# ---- The P-spline (specification 3B) -----------------------------------------------------------------------------

def basis_row(position, span):
    """The cubic B-spline basis on knots every 13 draws covering [1, span + 1], at one position.

    position: 1 .. span + 1 (span + 1 is the target).  span: L, for example 104.
    Returns (values, slopes): two float64 arrays of length ceil(L / 13) + 3, the basis values and their
    derivatives per draw at the position (four non-zero entries each).
    """
    intervals = math.ceil(span / WINDOW)
    interval = min((position - 1) // WINDOW, intervals - 1)
    local = (position - 1 - WINDOW * interval) / WINDOW
    values = numpy.zeros(intervals + 3)
    slopes = numpy.zeros(intervals + 3)
    values[interval:interval + 4] = [(1 - local) ** 3 / 6, (3 * local ** 3 - 6 * local ** 2 + 4) / 6,
                                     (-3 * local ** 3 + 3 * local ** 2 + 3 * local + 1) / 6, local ** 3 / 6]
    slopes[interval:interval + 4] = [-(1 - local) ** 2 / 2, (3 * local ** 2 - 4 * local) / 2,
                                     (-3 * local ** 2 + 2 * local + 1) / 2, local ** 2 / 2]
    return values, slopes / WINDOW


def pspline_scores(histories, route):
    """Every number's P-spline value and slope at the target, one draw past the data.

    histories: a float64 array of shape (L, numbers), the span's 0/1 histories, oldest first.
    route: 'normal' (route 1: Cholesky of B'B + lambda D'D) or 'lstsq' (route 2: least squares on [B; sqrt(lambda) D]).
    Returns (values, slopes): two float64 arrays, one entry a number. For example a number drawn at every draw gives
    a value of 1 and a slope of 0 (within rounding).
    """
    span = histories.shape[0]
    basis = numpy.array([basis_row(position, span)[0] for position in range(1, span + 1)])
    size = basis.shape[1]
    differences = numpy.diff(numpy.eye(size), n=2, axis=0)
    if route == 'normal':
        factor = numpy.linalg.cholesky(basis.T @ basis + PENALTY * differences.T @ differences)
        coefficients = numpy.linalg.solve(factor.T, numpy.linalg.solve(factor, basis.T @ histories))
    elif route == 'lstsq':
        stacked = numpy.vstack([basis, math.sqrt(PENALTY) * differences])
        padded = numpy.vstack([histories, numpy.zeros((differences.shape[0], histories.shape[1]))])
        coefficients = numpy.linalg.lstsq(stacked, padded, rcond=None)[0]
    else:
        raise ValueError(f'{METHOD_ID}: unknown P-spline route {route!r}.')
    values, slopes = basis_row(span + 1, span)
    return values @ coefficients, slopes @ coefficients


# ---- Both kinds ------------------------------------------------------------------------------------------------

def barrel_scores(selections, low, high, settings, second_route=False):
    """One barrel's scores by route 1 (or route 2), checked finite.

    selections: as _barrel_draws() returns.  low, high: the barrel.  settings: the variant's line of VARIANTS.
    second_route: False for compute()'s route, True for verify()'s.
    Returns {number: score as a float}. Refuses (MethodFailed) a score that is not finite.
    """
    history = indicator_matrix(selections, low, high)
    if settings.kind == 'PARAM':
        slopes = end_slopes_by_scipy if second_route else end_slopes_by_moments
        scores = [parametric_score(history[:, column].tolist(), settings.trajectory, slopes)
                  for column in range(history.shape[1])]
    else:
        span = history.shape[0] if settings.span is None else min(history.shape[0], settings.span)
        values, slopes = pspline_scores(history[-span:], 'lstsq' if second_route else 'normal')
        scores = (values if settings.reading == 'END' else slopes).tolist()
    if not all(math.isfinite(score) for score in scores):
        raise MethodFailed(f'{METHOD_ID}: a score for numbers {low} to {high} is not finite.')
    return {low + index: float(score) for index, score in enumerate(scores)}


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
        scores = barrel_scores(_barrel_draws(rows, barrel.barrel_id), barrel.low, barrel.high, settings)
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
            wanted = barrel_scores(_barrel_draws(rows, barrel.barrel_id), barrel.low, barrel.high, settings,
                                   second_route=True)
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
