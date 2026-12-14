"""E_13: Latent State-Space Drift - the shared calculation of the family (a local-linear-trend Kalman filter).

What this file is for
    It holds the whole calculation of the family. compute() turns the draws before a target into one score for
    every number of every barrel: each number's 0/1 history is filtered by a local-linear-trend state-space model
    (state level and slope; observation variance q(1-q), level and slope variance ratios (1/M)^2 and (1/M)^4, which
    cancel to units of q(1-q)); state 0 has mean (q, 0) and covariance diag(1, (1/52)^2), and a transition comes
    before draw 1. The score is the predicted level for the target, level(T|T) + slope(T|T), unclipped: a ranking
    score, not a probability. Route 1 is Kalman's recursion (covariance form; the gains do not depend on the data, so
    one recursion serves every number of a barrel). verify() works every score out again by route 2, a square-root
    batch weighted least-squares solve by small Householder QR eliminations, and refuses the record if any differs
    by more than max(1e-9 relative, 1e-12). It reads no file, uses no clock, no network and no randomness, and keeps
    nothing between calls.
Which part of the specification it carries out
    doc/Predictive_Randomness_E13_E35_E72_Method_Specification_v0_3.md (RAT-175): sections 3A, 4, 5 and 7.
Which of the project's own modules it uses
    E_013.variants              VARIANTS: each variant's memory and minimum history
    _common.contract_forecast   MethodOutput, BarrelOutput, ScoredRanking: what compute() returns
    _common.game_profiles       get_profile: each game's barrels
    research.method_api         MethodFailed: raised when a value is not finite
What uses it
    E_013/<variant>/method.py of the two variants; through them research/forecast_engine.compute_target; and
    tests/test_research_method_E_013_E_035_E_072.py.
"""

from __future__ import annotations

import math

import numpy
from scipy.linalg import solve_triangular

from E_013.variants import VARIANTS
from _common.contract_forecast import BarrelOutput, MethodOutput, ScoredRanking
from _common.game_profiles import get_profile
from research.method_api import MethodFailed

# The family's ID as the engine gives it: the folder E_013 without its zero padding.
METHOD_ID = 'E_13'

# The one view the family accepts: the numbers of each draw as a set, without dates.
OBSERVATION_VIEW = 'UNORDERED_SET'

# The start's slope scale (state 0's slope variance is (1/52)^2 in units of q(1-q)), common to both variants.
START_SLOPE_SCALE = 52

# verify()'s tolerance: |found - wanted| <= max(RELATIVE_TOLERANCE * |wanted|, ABSOLUTE_FLOOR) (section 5).
RELATIVE_TOLERANCE = 1e-9
ABSOLUTE_FLOOR = 1e-12

# The model's fixed matrices (section 3A step 1): the transition F and the observation H = [1, 0].
TRANSITION = numpy.array([[1.0, 1.0], [0.0, 1.0]])


def _start(rate, memory):
    """The first predicted state, before draw 1 is observed (section 3A step 2), in units of q(1-q).

    rate: q, the fair rate k / n, for example 0.2.  memory: M, for example 52.
    Returns (mean, covariance, noise): mean = F (q, 0), covariance = F P0 F' + Q with P0 = diag(1, (1/52)^2), and
    noise Q = diag(M^-2, M^-4).
    """
    noise = numpy.diag([float(memory) ** -2, float(memory) ** -4])
    start_covariance = numpy.diag([1.0, float(START_SLOPE_SCALE) ** -2])
    mean = TRANSITION @ numpy.array([rate, 0.0])
    covariance = TRANSITION @ start_covariance @ TRANSITION.T + noise
    return mean, covariance, noise


def kalman_scores(histories, rate, memory):
    """Route 1: every number's level(T|T) + slope(T|T) by Kalman's recursion (section 3A steps 3 and 4).

    histories: a float64 array of shape (T, numbers), the 0/1 histories, oldest first (T >= 1).
    rate: q.  memory: M.
    Returns a float64 array, one score a number. For example a single draw with q = 1/5 and M = 52 gives 2703/27050
    for a number not drawn and 8119/13525 for a number drawn.
    """
    mean, covariance, noise = _start(rate, memory)
    means = numpy.tile(mean[:, None], (1, histories.shape[1]))
    for step in range(histories.shape[0]):
        if step:
            means = TRANSITION @ means
            covariance = TRANSITION @ covariance @ TRANSITION.T + noise
        innovation_variance = covariance[0, 0] + 1.0
        gain = covariance[:, 0] / innovation_variance
        means = means + numpy.outer(gain, histories[step] - means[0])
        covariance = covariance - numpy.outer(gain, covariance[0])
    return means[0] + means[1]


def square_root_scores(histories, rate, memory):
    """Route 2: the same scores by square-root batch weighted least squares (section 5).

    histories, rate, memory: as for kalman_scores.
    Whitened prior Rt = inverse lower Cholesky factor of the first predicted covariance, d = Rt times its mean. For
    each draw t < T: the complete QR of the 5 by 4 design [[Rt, 0], [H, 0], [-W F, W]] (W = diag(M, M^2)), applied
    to the right-hand sides [d; y(t); 0; 0]; the next Rt is R[2:4, 2:4] and the next d is rows 2 and 3 (zero-based)
    of Q' rhs; row 4 is a residual and is discarded. At the end, [Rt; H] x = [d; y(T)] by reduced QR and a
    triangular solve; the score is x[0] + x[1].
    Returns a float64 array, one score a number.
    """
    mean, covariance, _noise = _start(rate, memory)
    numbers = histories.shape[1]
    whitening = numpy.diag([float(memory), float(memory) ** 2])
    observation = numpy.array([[1.0, 0.0]])
    root = numpy.linalg.inv(numpy.linalg.cholesky(covariance))
    data = numpy.tile((root @ mean)[:, None], (1, numbers))
    for step in range(histories.shape[0] - 1):
        design = numpy.zeros((5, 4))
        design[0:2, 0:2] = root
        design[2, 0:2] = observation
        design[3:5, 0:2] = -whitening @ TRANSITION
        design[3:5, 2:4] = whitening
        right = numpy.zeros((5, numbers))
        right[0:2] = data
        right[2] = histories[step]
        orthogonal, triangular = numpy.linalg.qr(design, mode='complete')
        transformed = orthogonal.T @ right
        root = triangular[2:4, 2:4]
        data = transformed[2:4]
    design = numpy.vstack([root, observation])
    right = numpy.vstack([data, histories[-1][None, :]])
    orthogonal, triangular = numpy.linalg.qr(design, mode='reduced')
    states = solve_triangular(triangular, orthogonal.T @ right)
    return states[0] + states[1]


def barrel_scores(selections, low, high, selected, settings, second_route=False):
    """One barrel's scores by route 1 (or route 2), checked finite.

    selections: as _barrel_draws() returns.  low, high: the barrel.  selected: how many numbers a draw takes from it.
    settings: the variant's line of VARIANTS.  second_route: False for compute()'s route, True for verify()'s.
    Returns {number: score as a float}. Refuses (MethodFailed) a score that is not finite.
    """
    history = indicator_matrix(selections, low, high)
    rate = selected / (high - low + 1)
    route = square_root_scores if second_route else kalman_scores
    scores = route(history, rate, settings.memory).tolist()
    if not all(math.isfinite(score) for score in scores):
        raise MethodFailed(f'{METHOD_ID}: a score for numbers {low} to {high} is not finite.')
    return {low + index: float(score) for index, score in enumerate(scores)}


# ---- The interface (as every installed family) ------------------------------------------------------------------

def _config(task, view):
    """Check that a task is for this family and its view, and that the view is the one built for this task;
    return the variant's fixed settings.

    task: the frozen MethodTask, for example method_id 'E_13', variant_id 'LLT_MEMORY52_V1'.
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
