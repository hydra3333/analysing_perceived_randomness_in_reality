"""E_12: Hidden Markov Propensity Regimes (the spectral form; regime-inspired) - the family's shared calculation.

What this file is for
    It holds the family's whole calculation. compute() turns the draws before a target into one score for every
    number of every barrel of the game; verify() works the same scores out again by a second, differently written
    route and refuses the forecast record if anything differs. Each variant's method.py passes its task here; the
    variant's fixed settings are looked up in variants.py by the task's variant ID.

    The science, for one barrel at one target (specification section 2.3): a regime-inspired spectral forecast,
    no fitted model. Each number's departure in each earlier draw is 1 if drawn, less its own rate f_i over the T
    earlier draws. The evidence before a position s is the departures of the W draws before it, added; the library
    is s = W + 1 .. T - W (the last W draws are the present evidence and are left out of it). The link matrix C is
    the average over the library of g_s y_s' + y_s g_s'; the scores are C applied P = 3 times to the present
    evidence (the last W draws' departures). Whole numbers throughout, divided once at the end; each score handed to
    the engine as one correctly rounded float. The scores add up to nought; a number never drawn scores nought.
    Higher is better; scores are no probabilities. It infers no regime and fits no model. Nothing is random.

    The division of work is the template's: the engine builds the permitted view (the draws before the target, and
    nothing else), reads the ranking, the tie order, TOP and WORST out of these scores (research/readout.read_out),
    and stores and scores the forecast. This file reads no file, uses no clock, no network and no randomness, and
    keeps nothing between calls.

Which part of the specification it carries out
    doc/Predictive_Randomness_E12_E28_E31_Method_Specification_v0_2.md (RAT-132): sections 1.2 and 1.3 (the
    contract, the refusals) and 2.3 to 2.5 (the calculation, the second route). Built from the method template
    (RAT-102).

Which of the project's own modules it uses
    E_012.variants              VARIANTS: each variant's fixed settings
    _common.contract_forecast   MethodOutput, BarrelOutput, ScoredRanking: what compute() returns
    _common.game_profiles       get_profile: each game's barrels (lowest and highest number, how many are drawn)

What uses it
    E_012/<variant>/method.py of every variant of the family; and, through them,
    research/forecast_engine.compute_target, which calls compute() and then verify() for one target.
"""
from __future__ import annotations

from fractions import Fraction

from E_012.variants import VARIANTS
from _common.contract_forecast import BarrelOutput, MethodOutput, ScoredRanking
from _common.game_profiles import get_profile

# The family's ID as the engine gives it in every task: the folder E_012 without its zero padding.
METHOD_ID = 'E_12'
# The one view of the earlier draws the family accepts: the numbers of each draw as a set, without dates. It equals
# "observation_view" in every VARIANT.json of the family.
OBSERVATION_VIEW = 'UNORDERED_SET'


def _config(task, view):
    """Check that a task is for this family and its view, and that the view is the one built for this task;
    return the variant's fixed settings.

    task: the frozen MethodTask the engine built (research/forecast_engine.make_task), for example one with
        method_id 'E_12', variant_id 'REGIME_W1_P3_V1', game_id 'POWERBALL', observation_view 'UNORDERED_SET',
        include_dates False.
    view: the permitted view the engine built with it (research/reader.permitted_view): its game_id, method_id,
        variant_id, target and kind must be the task's, it holds no dates, and every draw in it is before the target.
    Returns the variant's line of VARIANTS, for example VariantSettings(window=1, power=3,
        minimum_earlier_draws=52).
    Refuses (ValueError) a task for another method (for example method_id 'E_012' instead of 'E_12'), an unknown
        variant, any view but the unordered one without dates, or a view that was not built for this task.
    """
    if task.method_id != METHOD_ID:
        raise ValueError(f'this module computes {METHOD_ID} only; the task is for {task.method_id!r}. The method ID '
                         f'is the family folder without its zero padding (folder E_012 is method E_12).')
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


def _check_arguments(selections, low, high, window, power):
    """Refuse arguments the calculation cannot take (ValueError): a range that is not whole numbers, a window or a
    power below 1, a draw holding a number outside low..high or the same number twice, or draws of different sizes
    (each draw's departures add to nought only when every draw has the same size).

    selections: the draws, oldest first, for example [[1, 2], [3, 4]].  low, high: the barrel's range, for example
        1, 35.  window: W, for example 8.  power: P, for example 3.
    """
    if not (isinstance(low, int) and isinstance(high, int) and low <= high):
        raise ValueError(f'{METHOD_ID}: the barrel range {low!r}..{high!r} is not a range of whole numbers.')
    if not (isinstance(window, int) and window >= 1 and isinstance(power, int) and power >= 1):
        raise ValueError(f'{METHOD_ID}: the window {window!r} and the power {power!r} must be whole numbers from 1.')
    for draw in selections:
        if len(set(draw)) != len(draw) or any(not (low <= number <= high) for number in draw):
            raise ValueError(f'{METHOD_ID}: the draw {sorted(draw)} has a number twice or outside {low}..{high}.')
    sizes = {len(draw) for draw in selections}
    if len(sizes) > 1:
        raise ValueError(f'{METHOD_ID}: the draws are of different sizes {sorted(sizes)}.')


def regime_scores(selections, low, high, window, power):
    """The first route (specification section 2.3, step by step; 2.5 "compute"): the link matrix never formed.
    Whole numbers T y_s(i) = T [i in D_s] - (the count of i) held sparsely: each draw as its numbers and one shared
    vector of counts, each window as its counts, kept as the window slides; each application of the link matrix is
    one pass over the library taking the two sums of products and adding the two multiples; one division at the end
    by T ^ (2P + 1) x N ^ P.

    selections: the barrel's earlier draws D_1 .. D_T, oldest first, each a list of numbers, for example the
        specification's answer A12, [[1, 2], [2, 4], [1, 3], [2, 4], [1, 2], [1, 3], [3, 4], [3, 4]].
    low, high: the barrel's lowest and highest number, for example 1, 4.
    window: W, how many of the latest draws make the present evidence, for example 1.
    power: P, how many times the link matrix is applied, for example 3.
    Returns {number: Fraction} for every number of low..high, for example for answer A12
        {1: Fraction(7, 54), 2: Fraction(-1, 18), 3: Fraction(1, 18), 4: Fraction(-7, 54)}.
    A library of no position (T < 2W + 1) gives every number 0. Refuses (ValueError, from _check_arguments)
    arguments the calculation cannot take.
    """
    _check_arguments(selections, low, high, window, power)
    width = high - low + 1
    members = [[number - low for number in draw] for draw in selections]
    count = len(members)
    positions = count - 2 * window                    # N: the library is s = W + 1 .. T - W
    if positions < 1:
        return {low + index: Fraction(0) for index in range(width)}
    often = [0] * width                               # the count of each number over the T earlier draws
    for draw in members:
        for index in draw:
            often[index] += 1
    # windows[d]: {number index: how often it is in the W draws before draw d (0-based)}, for d = W .. T
    windows, current = {}, {}
    for d in range(count + 1):
        if d >= window:
            windows[d] = dict(current)
            for index in members[d - window]:
                current[index] -= 1
                if not current[index]:
                    del current[index]
        if d < count:
            for index in members[d]:
                current[index] = current.get(index, 0) + 1
    present = windows[count]                          # the last W draws: the present evidence
    vector = [count * present.get(index, 0) - window * often[index] for index in range(width)]
    for _ in range(power):
        counted = sum(often[index] * vector[index] for index in range(width))
        sparse = [0] * width
        constant = 0
        for d in range(window, count - window):        # library positions s = d + 1 = W + 1 .. T - W
            held = windows[d]
            alpha = count * sum(vector[index] for index in members[d]) - counted                     # y_s . v
            beta = count * sum(times * vector[index] for index, times in held.items()) - window * counted   # g_s . v
            for index, times in held.items():
                sparse[index] += times * alpha
            for index in members[d]:
                sparse[index] += beta
            constant += window * alpha + beta
        vector = [count * sparse[index] - often[index] * constant for index in range(width)]
    scale = count ** (2 * power + 1) * positions ** power
    return {low + index: Fraction(vector[index], scale) for index in range(width)}


def regime_scores_by_matrix(selections, low, high, window, power):
    """The second route (specification section 2.5 "verify"), written differently from the first: dense vectors of
    the whole numbers T y_s(i); each evidence by adding its W departures afresh (no running window); the n x n
    matrix A = the sum over the library of g_s y_s', then M = A + A'; for P = 3 the matrix M M by ordinary matrix
    multiplication first and then (M M) (M g_(T+1)), for any other P the products one at a time; one division at
    the end.

    Arguments and result as regime_scores, with which it must agree exactly.
    """
    _check_arguments(selections, low, high, window, power)
    width = high - low + 1
    count = len(selections)
    positions = count - 2 * window
    if positions < 1:
        return {low + index: Fraction(0) for index in range(width)}
    sets = [frozenset(draw) for draw in selections]
    often = [sum(1 for held in sets if low + index in held) for index in range(width)]
    departures = [[count * (low + index in held) - often[index] for index in range(width)] for held in sets]

    def evidence(d):
        """g before draw d (0-based): the W departures before it, added afresh."""
        return [sum(departures[d - lag][index] for lag in range(1, window + 1)) for index in range(width)]
    product = [[0] * width for _ in range(width)]
    for d in range(window, count - window):
        g, y = evidence(d), departures[d]
        for row in range(width):
            if g[row]:
                line = product[row]
                for column in range(width):
                    line[column] += g[row] * y[column]
    matrix = [[product[row][column] + product[column][row] for column in range(width)] for row in range(width)]

    def times(left, vector):
        return [sum(left[row][k] * vector[k] for k in range(width)) for row in range(width)]
    vector = evidence(count)
    if power == 3:
        square = [[sum(matrix[row][k] * matrix[k][column] for k in range(width)) for column in range(width)]
                  for row in range(width)]
        vector = times(square, times(matrix, vector))
    else:
        for _ in range(power):
            vector = times(matrix, vector)
    scale = count ** (2 * power + 1) * positions ** power
    return {low + index: Fraction(vector[index], scale) for index in range(width)}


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
    float score for every number (the exact fraction correctly rounded) and no probability vector, for example
        MethodOutput(barrels={'MAIN': BarrelOutput(ranking=ScoredRanking({1: -0.0412..., 2: 0.0183..., ...})),
                              'POWERBALL': ...})
    With fewer earlier draws than the variant's minimum (52) it returns MethodOutput(barrels={}), which the engine
    records as NO_FORECAST with the reason INSUFFICIENT_HISTORY. It never raises MethodFailed: the calculation
    always answers with 52 earlier draws.
    Refuses (ValueError, from _config) a task that is not this family's, or a view not built for it.
    """
    settings = _config(task, view)
    rows = view.simple_rows()
    if not _has_enough_history(rows, settings):
        return MethodOutput(barrels={})
    barrels = {}
    for barrel in get_profile(task.game_id).barrels:
        scores = regime_scores(_barrel_draws(rows, barrel.barrel_id), barrel.low, barrel.high,
                              settings.window, settings.power)
        barrels[barrel.barrel_id] = BarrelOutput(ranking=ScoredRanking(
            {number: float(score) for number, score in scores.items()}))
    return MethodOutput(barrels=barrels)


def verify(task, view, forecast, diagnostic) -> None:
    """Check the forecast record the engine assembled from compute()'s output against the second route.

    task, view: as for compute().  forecast: the record the engine built (research/readout.method_facing_record),
        for example {'record_status': 'PREDICTION_AVAILABLE', 'barrels': {'MAIN': {'scores': [-1.10, ...],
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
        second = regime_scores_by_matrix(_barrel_draws(rows, barrel.barrel_id), barrel.low, barrel.high,
                                         settings.window, settings.power)
        wanted = [float(second[number]) for number in range(barrel.low, barrel.high + 1)]
        found = record['scores']
        if any(type(score) is not float for score in found) or found != wanted:
            raise ValueError(f'{METHOD_ID} check: the scores of barrel {barrel.barrel_id} differ from the second '
                             f'route\'s.')
        if record['probability'] != {'kind': 'NONE'}:
            raise ValueError(f'{METHOD_ID} check: barrel {barrel.barrel_id} has a probability vector, but this '
                             f'family publishes none.')
