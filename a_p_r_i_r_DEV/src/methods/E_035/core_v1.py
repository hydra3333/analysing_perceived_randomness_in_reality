"""E_35: Singular Spectrum Analysis - the shared calculation of the family (three components, recurrent forecast).

What this file is for
    It holds the whole calculation of the family. compute() turns the draws before a target into one score for
    every number of every barrel: each number's 0/1 history over every earlier draw (length N) makes the L by K
    trajectory matrix X[i, j] = y(i + j + 1) (zero-based i, j; K = N - L + 1); its three leading left singular
    vectors span the kept subspace; the rank-3 projection, averaged along anti-diagonals, smooths the series, and the
    recurrent forecast continues it one draw. A fixed fallback, the history's mean, applies when the history is all
    zero, when the third singular value is not separated from the fourth (s3 - s4 <= 1e-6 s1, which takes in every
    history of rank below 3), or when nu2 >= 1 - 1e-9. The score is a real-valued continuation, not a probability.
    Route 1 is the singular value decomposition (scipy, gesdd) and rebuilds only the last L - 1 smoothed values;
    verify() works every score out again by route 2, the eigen-decomposition of X X' with the full rebuild by an
    explicit double loop, each route deciding its own branch, and refuses the record if any score differs by more
    than max(1e-9 relative, 1e-12). It reads no file, uses no clock, no network and no randomness, and keeps nothing
    between calls.
Which part of the specification it carries out
    doc/Predictive_Randomness_E13_E35_E72_Method_Specification_v0_3.md (RAT-175): sections 3B, 4, 5 and 7.
Which of the project's own modules it uses
    E_035.variants              VARIANTS: each variant's embedding, components and minimum history
    _common.contract_forecast   MethodOutput, BarrelOutput, ScoredRanking: what compute() returns
    _common.game_profiles       get_profile: each game's barrels
    research.method_api         MethodFailed: raised when a value is not finite
What uses it
    E_035/<variant>/method.py of the two variants; through them research/forecast_engine.compute_target; and
    tests/test_research_method_E_013_E_035_E_072.py.
"""

from __future__ import annotations

import math

import numpy
from scipy.linalg import svd

from E_035.variants import VARIANTS
from _common.contract_forecast import BarrelOutput, MethodOutput, ScoredRanking
from _common.game_profiles import get_profile
from research.method_api import MethodFailed

# The family's ID as the engine gives it: the folder E_035 without its zero padding.
METHOD_ID = 'E_35'

# The one view the family accepts: the numbers of each draw as a set, without dates.
OBSERVATION_VIEW = 'UNORDERED_SET'

# The branch tests' fixed thresholds (section 3B step 4), inclusive, the same in both routes.
SEPARATION = 1e-6
VERTICALITY = 1e-9

# Route 2: an eigenvalue below -NEGATIVE_EIGENVALUE times the largest (when that is positive) is refused.
NEGATIVE_EIGENVALUE = 1e-9

# verify()'s tolerance: |found - wanted| <= max(RELATIVE_TOLERANCE * |wanted|, ABSOLUTE_FLOOR) (section 5).
RELATIVE_TOLERANCE = 1e-9
ABSOLUTE_FLOOR = 1e-12

# The branches (section 3B steps 4 and 5): (a), (b), (c) fall back to the history's mean.
ALL_ZERO = 'ALL_ZERO'
NOT_SEPARATED = 'NOT_SEPARATED'
NEAR_VERTICAL = 'NEAR_VERTICAL'
RECURRENT = 'RECURRENT'


def trajectory_matrix(history, embedding):
    """The L by K trajectory matrix X[i, j] = y(i + j + 1) (zero-based i, j), as float64.

    history: one number's 0/1 history, oldest first, length N >= embedding.  embedding: L, for example 52.
    Returns an array of shape (L, N - L + 1); X[0, 0] is y(1) and X[L-1, K-1] is y(N).
    """
    values = numpy.asarray(history, dtype=float)
    width = len(values) - embedding + 1
    return numpy.array([values[row:row + width] for row in range(embedding)])


def branch(singular_values, basis, components):
    """The branch tests (section 3B step 4), in order, on one route's own values.

    singular_values: s_1 >= s_2 >= ... (at least components + 1 of them).  basis: the L by components leading
    vectors.  components: r, 3.
    Returns (name, nu2): ALL_ZERO when s_1 == 0; NOT_SEPARATED when s_r - s_(r+1) <= 1e-6 s_1; NEAR_VERTICAL when
    nu2 = (sum of the squared last entries of the basis) >= 1 - 1e-9; else RECURRENT. nu2 is None when not reached.
    """
    if singular_values[0] == 0.0:
        return ALL_ZERO, None
    if singular_values[components - 1] - singular_values[components] <= SEPARATION * singular_values[0]:
        return NOT_SEPARATED, None
    last_row = basis[-1, :]
    nu2 = float(last_row @ last_row)
    if nu2 >= 1.0 - VERTICALITY:
        return NEAR_VERTICAL, nu2
    return RECURRENT, nu2


def recurrent_coefficients(basis, nu2):
    """The recurrent forecast's coefficients R = (sum of pi_i U_i') / (1 - nu2) (section 3B step 6).

    basis: the L by r leading vectors U_1 .. U_r.  nu2: as branch() returns it.
    Returns a float64 array of L - 1 coefficients, R_1 .. R_(L-1).
    """
    return (basis[:-1, :] @ basis[-1, :]) / (1.0 - nu2)


def svd_score(history, embedding, components):
    """Route 1: one number's score by the singular value decomposition, rebuilding only the last L - 1 values.

    history: one number's 0/1 history, oldest first.  embedding: L.  components: r.
    The last L - 1 smoothed values z(N - L + 2) .. z(N) need only the last L - 1 columns of X (indices K - L + 1 ..
    K - 1): their rank-r projection Ur Ur' X[:, K-L+1:], averaged along the anti-diagonals i + j + 1 = p.
    Returns (score, branch name); the score is the history's mean on any branch but RECURRENT. For example a
    history with a 1 at every draw t = 1 mod 3, N = 105, L = 52, gives (1.0 within rounding, 'RECURRENT').
    """
    matrix = trajectory_matrix(history, embedding)
    vectors, singular_values, _right = svd(matrix, full_matrices=False, lapack_driver='gesdd')
    basis = vectors[:, :components]
    name, nu2 = branch(singular_values, basis, components)
    if name != RECURRENT:
        return float(numpy.mean(history)), name
    length = len(history)
    width = matrix.shape[1]
    first_column = width - (embedding - 1)
    projected = basis @ (basis.T @ matrix[:, first_column:])
    smoothed = numpy.empty(embedding - 1)
    for index, position in enumerate(range(length - embedding + 2, length + 1)):
        terms = [projected[row, position - 1 - row - first_column] for row in range(embedding)
                 if 0 <= position - 1 - row <= width - 1]
        smoothed[index] = sum(terms) / len(terms)
    return float(recurrent_coefficients(basis, nu2) @ smoothed), name


def eigen_score(history, embedding, components):
    """Route 2: one number's score by the eigen-decomposition of X X', with the full rebuild by an explicit loop.

    history, embedding, components: as for svd_score.
    The eigenvalues are sorted in descending order; they must be finite, one below -1e-9 times the largest (when
    that is positive) is refused, and any other negative one is clipped to 0 before s = sqrt(eigenvalue).
    Returns (score, branch name), as svd_score.
    Refuses (MethodFailed) an eigenvalue that is not finite or is materially negative.
    """
    matrix = trajectory_matrix(history, embedding)
    eigenvalues, eigenvectors = numpy.linalg.eigh(matrix @ matrix.T)
    order = numpy.argsort(eigenvalues)[::-1]
    eigenvalues, eigenvectors = eigenvalues[order], eigenvectors[:, order]
    if not numpy.all(numpy.isfinite(eigenvalues)):
        raise MethodFailed(f'{METHOD_ID}: an eigenvalue is not finite.')
    if eigenvalues[0] > 0.0 and eigenvalues[-1] < -NEGATIVE_EIGENVALUE * eigenvalues[0]:
        raise MethodFailed(f'{METHOD_ID}: an eigenvalue ({eigenvalues[-1]!r}) is materially negative.')
    singular_values = numpy.sqrt(numpy.clip(eigenvalues, 0.0, None))
    basis = eigenvectors[:, :components]
    name, nu2 = branch(singular_values, basis, components)
    if name != RECURRENT:
        return float(numpy.mean(history)), name
    length, width = len(history), matrix.shape[1]
    projected = (basis @ basis.T) @ matrix
    totals = [0.0] * length
    counts = [0] * length
    for row in range(embedding):
        for column in range(width):
            totals[row + column] += projected[row, column]
            counts[row + column] += 1
    smoothed = numpy.array([totals[index] / counts[index] for index in range(length - embedding + 1, length)])
    return float(recurrent_coefficients(basis, nu2) @ smoothed), name


def barrel_scores(selections, low, high, selected, settings, second_route=False):
    """One barrel's scores by route 1 (or route 2), checked finite.

    selections: as _barrel_draws() returns.  low, high: the barrel.  selected: unused by this family (the fallback is
    each number's own mean).  settings: the variant's line of VARIANTS.  second_route: False for compute()'s route,
    True for verify()'s.
    Returns {number: score as a float}. Refuses (MethodFailed) a score that is not finite.
    """
    history = indicator_matrix(selections, low, high)
    route = eigen_score if second_route else svd_score
    scores = [route(history[:, column], settings.embedding, settings.components)[0]
              for column in range(history.shape[1])]
    if not all(math.isfinite(score) for score in scores):
        raise MethodFailed(f'{METHOD_ID}: a score for numbers {low} to {high} is not finite.')
    return {low + index: float(score) for index, score in enumerate(scores)}


# ---- The interface (as every installed family) ------------------------------------------------------------------

def _config(task, view):
    """Check that a task is for this family and its view, and that the view is the one built for this task;
    return the variant's fixed settings.

    task: the frozen MethodTask, for example method_id 'E_35', variant_id 'SSA_L52_R3_FULL_V1'.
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
