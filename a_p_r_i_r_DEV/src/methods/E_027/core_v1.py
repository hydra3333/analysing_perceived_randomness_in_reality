"""E_27: Nearest Neighbour of Historical Draw Sets - the shared calculation of the family.

What this file is for
    It holds the whole calculation of the family. compute() turns the draws before a target into one score for
    every number of every barrel. For each barrel: every earlier draw D_t (t = 1 .. T - 1, each with a known successor
    D_(t+1); the latest draw D_T is never its own neighbour) is compared with D_T by the count of numbers they share;
    the neighbours are every candidate at least as similar as the K-th most similar (all boundary ties kept); a
    number's score is its frequency in the neighbours' successors minus its frequency in all known successors
    D_2 .. D_T, an exact fraction stored as its float: a ranking score, not a probability. Route 1 uses sets and
    sorting; verify() works every score out again by route 2 (integer matrices, a histogram for the threshold) and
    refuses the record unless every float is exactly equal. It reads no file, uses no clock, no network and no
    randomness, and keeps nothing between calls.
Which part of the specification it carries out
    doc/Predictive_Randomness_E27_Method_Specification_v0_3.md (RAT-176): sections 3, 4, 5 and 7.
Which of the project's own modules it uses
    E_027.variants              VARIANTS: each variant's K and minimum history
    _common.contract_forecast   MethodOutput, BarrelOutput, ScoredRanking: what compute() returns
    _common.game_profiles       get_profile: each game's barrels
    research.method_api         MethodFailed: raised when a value is not finite
What uses it
    E_027/<variant>/method.py of the two variants; through them research/forecast_engine.compute_target; and
    tests/test_research_method_E_027.py.
"""

from __future__ import annotations

import math
from fractions import Fraction

import numpy

from E_027.variants import VARIANTS
from _common.contract_forecast import BarrelOutput, MethodOutput, ScoredRanking
from _common.game_profiles import get_profile
from research.method_api import MethodFailed

# The family's ID as the engine gives it: the folder E_027 without its zero padding.
METHOD_ID = 'E_27'

# The one view the family accepts: the numbers of each draw as a set, without dates.
OBSERVATION_VIEW = 'UNORDERED_SET'

# verify() requires exact equality (the scores are floats of exact fractions): both are zero.
RELATIVE_TOLERANCE = 0.0
ABSOLUTE_FLOOR = 0.0


def scores_by_sets(selections, low, high, neighbours):
    """Route 1: every number's exact uplift score (specification section 3), by sets and sorting.

    selections: one list of numbers a draw, oldest first (T >= 2).  low, high: the barrel.  neighbours: K.
    Returns (scores, theta, m): scores {number: Fraction}, the threshold overlap and the number of neighbours.
    For example Toy A of section 6 with K = 3 gives theta 1, m 4 and number 1 scoring -1/4.
    """
    draws = [set(drawn) for drawn in selections]
    latest = draws[-1]
    overlaps = [len(draws[t] & latest) for t in range(len(draws) - 1)]
    theta = sorted(overlaps, reverse=True)[neighbours - 1]
    chosen = [t for t, overlap in enumerate(overlaps) if overlap >= theta]
    candidates = len(overlaps)
    scores = {}
    for number in range(low, high + 1):
        conditional = sum(1 for t in chosen if number in draws[t + 1])
        base = sum(1 for t in range(candidates) if number in draws[t + 1])
        scores[number] = Fraction(conditional, len(chosen)) - Fraction(base, candidates)
    return scores, theta, len(chosen)


def scores_by_matrices(selections, low, high, neighbours):
    """Route 2: the same scores by integer matrices, the threshold by a histogram counted down from the largest.

    selections, low, high, neighbours: as for scores_by_sets.  Returns (scores, theta, m) as it does.
    """
    history = numpy.zeros((len(selections), high - low + 1), dtype=numpy.int64)
    for row, drawn in enumerate(selections):
        for number in drawn:
            history[row, number - low] = 1
    overlaps = history[:-1] @ history[-1]
    counts = numpy.bincount(overlaps)
    theta, reached = len(counts) - 1, 0
    while True:
        reached += int(counts[theta])
        if reached >= neighbours:
            break
        theta -= 1
    mask = overlaps >= theta
    successors = history[1:]
    chosen = int(mask.sum())
    conditional = successors[mask].sum(axis=0)
    base = successors.sum(axis=0)
    candidates = int(successors.shape[0])
    scores = {low + index: Fraction(int(conditional[index]), chosen) - Fraction(int(base[index]), candidates)
              for index in range(history.shape[1])}
    return scores, int(theta), chosen


def barrel_scores(selections, low, high, selected, settings, second_route=False):
    """One barrel's scores by route 1 (or route 2), as floats of the exact fractions, checked finite.

    selections: as _barrel_draws() returns.  low, high: the barrel.  selected: unused (each draw holds the barrel's
    fixed count).  settings: the variant's line of VARIANTS.  second_route: False for compute(), True for verify().
    Returns {number: float}. Refuses (MethodFailed) a score that is not finite.
    """
    route = scores_by_matrices if second_route else scores_by_sets
    exact = route(selections, low, high, settings.neighbours)[0]
    scores = {number: float(value) for number, value in exact.items()}
    if not all(math.isfinite(score) for score in scores.values()):
        raise MethodFailed(f'{METHOD_ID}: a score for numbers {low} to {high} is not finite.')
    return scores


# ---- The interface (as every installed family) ------------------------------------------------------------------

def _config(task, view):
    """Check that a task is for this family and its view, and that the view is the one built for this task;
    return the variant's fixed settings.

    task: the frozen MethodTask, for example method_id 'E_27', variant_id 'NN_OVERLAP_K3_V1'.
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
    """Check the forecast record against route 2, number by number, exactly (the floats of exact fractions).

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
