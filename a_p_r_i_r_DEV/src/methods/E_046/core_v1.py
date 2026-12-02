"""E_46: Local S-Map Nonlinear State Forecast - the family's shared calculation.

What this file is for
    It holds the family's whole calculation. compute() turns the draws before a target into one score for every
    number of every barrel of the game; verify() works the same scores out again by a second, differently written
    route and refuses the forecast record if anything differs. Each variant's method.py passes its task here; the
    variant's fixed settings are looked up in variants.py by the task's variant ID.

    The science, for one barrel at one target (specification section 2.3): a restricted likeness-coordinate
    S-map-inspired regression. A situation is the last E draws. Each library position s (E .. T - 1, its successor
    D_(s+1) known) has E likeness coordinates u_l(s) = k - |D_(T-l) and D_(s-l)|, how many of the present draw's
    numbers at lag l the past draw lacks (0 for the present itself), and a weight: 1 (GLOBAL) or (3/2) ^ likeness
    (LOCAL). Each number's indicator "in the successor" is regressed on the coordinates by weighted least squares
    with a ridge v (the fair variance of one coordinate) on the slopes only, and read at u = 0, a past situation
    exactly like the present. That level is the number's score: a vote of every position's successor with
    corrected weights beta(s) = (w/W)(1 - a.(u - ubar)), where (C + v I) a = ubar; the beta add up to 1, so the
    exact scores add up to k. Exact fractions throughout, each score handed to the engine as one correctly rounded
    float. Higher is better; scores may be below nought and are no probabilities. Nothing is random.

    The division of work is the template's: the engine builds the permitted view (the draws before the target, and
    nothing else), reads the ranking, the tie order, TOP and WORST out of these scores (research/readout.read_out),
    and stores and scores the forecast. This file reads no file, uses no clock, no network and no randomness, and
    keeps nothing between calls.

Which part of the specification it carries out
    doc/Predictive_Randomness_E46_E48_Method_Specification_v0_2.md (RAT-130): sections 1.2 and 1.3 (the
    contract, the refusals) and 2.3 to 2.5 (the calculation, the second route). Built from the method template
    (RAT-102).

Which of the project's own modules it uses
    E_046.variants              VARIANTS: each variant's fixed settings
    _common.contract_forecast   MethodOutput, BarrelOutput, ScoredRanking: what compute() returns
    _common.game_profiles       get_profile: each game's barrels (lowest and highest number, how many are drawn)

What uses it
    E_046/<variant>/method.py of every variant of the family; and, through them,
    research/forecast_engine.compute_target, which calls compute() and then verify() for one target.
"""
from __future__ import annotations

from fractions import Fraction

from E_046.variants import VARIANTS
from _common.contract_forecast import BarrelOutput, MethodOutput, ScoredRanking
from _common.game_profiles import get_profile

# The family's ID as the engine gives it in every task: the folder E_046 without its zero padding.
METHOD_ID = 'E_46'
# The one view of the earlier draws the family accepts: the numbers of each draw as a set, without dates. It equals
# "observation_view" in every VARIANT.json of the family.
OBSERVATION_VIEW = 'UNORDERED_SET'


def _config(task, view):
    """Check that a task is for this family and its view, and that the view is the one built for this task;
    return the variant's fixed settings.

    task: the frozen MethodTask the engine built (research/forecast_engine.make_task), for example one with
        method_id 'E_46', variant_id 'SMAP_E2_LOCAL_V1', game_id 'POWERBALL', observation_view 'UNORDERED_SET',
        include_dates False.
    view: the permitted view the engine built with it (research/reader.permitted_view): its game_id, method_id,
        variant_id, target and kind must be the task's, it holds no dates, and every draw in it is before the target.
    Returns the variant's line of VARIANTS, for example VariantSettings(situation_draws=2, weight_base=(3, 2),
        minimum_earlier_draws=52).
    Refuses (ValueError) a task for another method (for example method_id 'E_046' instead of 'E_46'), an unknown
        variant, any view but the unordered one without dates, or a view that was not built for this task.
    """
    if task.method_id != METHOD_ID:
        raise ValueError(f'this module computes {METHOD_ID} only; the task is for {task.method_id!r}. The method ID '
                         f'is the family folder without its zero padding (folder E_046 is method E_46).')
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


def _check_arguments(selections, low, high, situation_draws, weight_base):
    """Refuse arguments the calculation cannot take (ValueError): a range that is not whole numbers, a situation of
    fewer than one draw, a weight base that is not two whole numbers from 1, a draw holding a number outside
    low..high or the same number twice, draws of different sizes, or a draw size of nought or of the whole barrel
    (then the ridge v would be nought; every real barrel draws more than none and fewer than all).

    selections: the draws, oldest first, for example [[1, 2], [3, 4]].  low, high: the barrel's range, for example
        1, 35.  situation_draws: E, for example 2.  weight_base: (numerator, denominator), (1, 1) or (3, 2).
    Returns the draw size k, for example 7.
    """
    if not (isinstance(low, int) and isinstance(high, int) and low <= high):
        raise ValueError(f'{METHOD_ID}: the barrel range {low!r}..{high!r} is not a range of whole numbers.')
    if not (isinstance(situation_draws, int) and situation_draws >= 1):
        raise ValueError(f'{METHOD_ID}: the situation must be one draw or more, not {situation_draws!r}.')
    if not (len(weight_base) == 2 and all(isinstance(x, int) and x >= 1 for x in weight_base)):
        raise ValueError(f'{METHOD_ID}: the weight base {weight_base!r} must be two whole numbers from 1.')
    sizes = {len(draw) for draw in selections}
    for draw in selections:
        if len(set(draw)) != len(draw) or any(not (low <= number <= high) for number in draw):
            raise ValueError(f'{METHOD_ID}: the draw {sorted(draw)} has a number twice or outside {low}..{high}.')
    if len(sizes) > 1:
        raise ValueError(f'{METHOD_ID}: the draws are of different sizes {sorted(sizes)}.')
    size = sizes.pop() if sizes else 0
    if not 0 < size < high - low + 1:
        raise ValueError(f'{METHOD_ID}: a draw of {size} numbers from {high - low + 1} leaves the fair variance v at '
                         f'nought; the calculation needs 0 < k < n.')
    return size


def _fair_variance(size, width):
    """v = k^2 (n - k)^2 / (n^2 (n - 1)), the variance of the overlap of a fixed draw with a fair draw, as the pair
    (numerator, denominator) of whole numbers, for example (38416, 41650) for 7 of 35."""
    return size * size * (width - size) ** 2, width * width * (width - 1)


def _solve(matrix, rhs):
    """Gauss-Jordan elimination on exact fractions. matrix: E rows of E Fractions (positive definite here); rhs: E
    Fractions. Returns the solution, a list of E Fractions."""
    order = len(rhs)
    rows = [list(row) + [value] for row, value in zip(matrix, rhs)]
    for column in range(order):
        pivot = next(r for r in range(column, order) if rows[r][column] != 0)
        rows[column], rows[pivot] = rows[pivot], rows[column]
        lead = rows[column][column]
        rows[column] = [value / lead for value in rows[column]]
        for r in range(order):
            if r != column and rows[r][column] != 0:
                factor = rows[r][column]
                rows[r] = [value - factor * other for value, other in zip(rows[r], rows[column])]
    return [rows[r][order] for r in range(order)]


def smap_scores(selections, low, high, situation_draws, weight_base):
    """The first route (specification section 2.3): coordinates by set intersection, the E by E system by
    Gauss-Jordan elimination on fractions, the corrected weight of each library position, then votes position by
    position.

    selections: the barrel's earlier draws D_1 .. D_T, oldest first, each a list of numbers, for example
        [[1, 2], [3, 4], [1, 2], [3, 5], [1, 6], [3, 4], [1, 2]] (the specification's answer A).
    low, high: the barrel's lowest and highest number, for example 1, 8.
    situation_draws: E, the draws in a situation, for example 2.
    weight_base: (3, 2) for weights (3/2) ^ likeness, or (1, 1) for equal weights.
    Returns {number: Fraction} for every number of low..high, for example for answer A with equal weights
        {1: Fraction(-33, 1121), 2: Fraction(-22, 1121), 3: Fraction(1154, 1121), 4: Fraction(381, 1121),
         5: Fraction(773, 1121), 6: Fraction(-11, 1121), 7: Fraction(0), 8: Fraction(0)}; they add up to k.
    Needs a library of at least one position (T >= E + 1); the variants' 52 earlier draws always give one.
    Refuses (ValueError, from _check_arguments) arguments the calculation cannot take.
    """
    size = _check_arguments(selections, low, high, situation_draws, weight_base)
    sets = [frozenset(draw) for draw in selections]
    count, lags = len(sets), situation_draws
    if count < lags + 1:
        raise ValueError(f'{METHOD_ID}: {count} draws give no library position for a situation of {lags} draws.')
    numerator, denominator = weight_base
    library = range(lags, count)                          # positions s = E .. T - 1, numbered from 1
    coordinates = {s: [size - len(sets[count - 1 - lag] & sets[s - 1 - lag]) for lag in range(lags)]
                   for s in library}
    weights = {s: numerator ** (lags * size - sum(coordinates[s])) * denominator ** sum(coordinates[s])
               for s in library}
    total = sum(weights.values())
    means = [Fraction(sum(weights[s] * coordinates[s][lag] for s in library), total) for lag in range(lags)]
    v_numerator, v_denominator = _fair_variance(size, high - low + 1)
    ridge = Fraction(v_numerator, v_denominator)
    system = [[sum(weights[s] * (coordinates[s][l] - means[l]) * (coordinates[s][m] - means[m]) for s in library)
               / total + (ridge if l == m else 0) for m in range(lags)] for l in range(lags)]
    slopes = _solve(system, means)
    scores = {number: Fraction(0) for number in range(low, high + 1)}
    for s in library:
        corrected = Fraction(weights[s], total) * (1 - sum(slopes[lag] * (coordinates[s][lag] - means[lag])
                                                            for lag in range(lags)))
        for number in sets[s]:                            # sets[s] is D_(s+1), the position's successor
            scores[number] += corrected
    return scores


def _bits(mask):
    """The bit positions set in a whole number, lowest first, for example [0, 2] for 5."""
    found = []
    while mask:
        lowest = mask & -mask
        found.append(lowest.bit_length() - 1)
        mask ^= lowest
    return found


def _determinant(matrix):
    """The determinant of a small square matrix of whole numbers, by cofactor expansion along the first row."""
    if len(matrix) == 1:
        return matrix[0][0]
    return sum((-1) ** column * matrix[0][column]
               * _determinant([row[:column] + row[column + 1:] for row in matrix[1:]])
               for column in range(len(matrix)))


def _adjugate(matrix):
    """The adjugate (the transposed matrix of cofactors) of a small square matrix of whole numbers."""
    order = len(matrix)
    if order == 1:
        return [[1]]
    return [[(-1) ** (r + c) * _determinant([row[:r] + row[r + 1:] for i, row in enumerate(matrix) if i != c])
             for c in range(order)] for r in range(order)]


def smap_scores_by_classes(selections, low, high, situation_draws, weight_base):
    """The second route (specification section 2.5), written differently from the first: the draws as bit masks;
    the coordinates by counting the bits of the AND; the library grouped into classes of equal coordinates; whole
    numbers only, with Cramer's rule by the adjugate and the determinant; one division for each score at the end.

    With S_l = sum of w u_l, S_lm = sum of w u_l u_m and v = v_num / v_den:
        M = v_den (W S_lm - S_l S_m) + v_num W^2 [l = m],   p = adj(M) S,
        a class with coordinates u has the corrected weight  w (det M - v_den sum_l p_l (W u_l - S_l)) / (W det M).
    Arguments and result as smap_scores, with which it must agree exactly.
    """
    size = _check_arguments(selections, low, high, situation_draws, weight_base)
    width = high - low + 1
    masks = [sum(1 << (number - low) for number in draw) for draw in selections]
    count, lags = len(masks), situation_draws
    if count < lags + 1:
        raise ValueError(f'{METHOD_ID}: {count} draws give no library position for a situation of {lags} draws.')
    numerator, denominator = weight_base
    present = [masks[count - 1 - lag] for lag in range(lags)]
    classes = {}                                          # coordinates -> successor counts by bit
    for s in range(lags, count):
        key = tuple(size - (present[lag] & masks[s - 1 - lag]).bit_count() for lag in range(lags))
        follows = classes.setdefault(key, [0] * (width + 1))
        follows[width] += 1                               # how many positions the class holds
        for bit in _bits(masks[s]):
            follows[bit] += 1
    weight = {key: numerator ** (lags * size - sum(key)) * denominator ** sum(key) for key in classes}
    total = sum(weight[key] * follows[width] for key, follows in classes.items())
    first = [sum(weight[key] * follows[width] * key[l] for key, follows in classes.items()) for l in range(lags)]
    second = [[sum(weight[key] * follows[width] * key[l] * key[m] for key, follows in classes.items())
               for m in range(lags)] for l in range(lags)]
    v_numerator, v_denominator = _fair_variance(size, width)
    matrix = [[v_denominator * (total * second[l][m] - first[l] * first[m])
               + (v_numerator * total * total if l == m else 0) for m in range(lags)] for l in range(lags)]
    determinant = _determinant(matrix)
    adjugate = _adjugate(matrix)
    p = [sum(adjugate[l][m] * first[m] for m in range(lags)) for l in range(lags)]
    numerators = [0] * width
    for key, follows in classes.items():
        factor = weight[key] * (determinant - v_denominator * sum(p[l] * (total * key[l] - first[l])
                                                                  for l in range(lags)))
        for bit in range(width):
            numerators[bit] += factor * follows[bit]
    common = total * determinant
    return {low + bit: Fraction(numerators[bit], common) for bit in range(width)}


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
    float score for every number (the exact fraction correctly rounded) and no probability vector; for example, for
    the specification's generic fixture at 52 earlier draws and the GLOBAL variant (answer D):
        MethodOutput(barrels={'MAIN': BarrelOutput(ranking=ScoredRanking({1: 0.0111..., ..., 15: 0.9555..., ...})),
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
        scores = smap_scores(_barrel_draws(rows, barrel.barrel_id), barrel.low, barrel.high,
                             settings.situation_draws, settings.weight_base)
        barrels[barrel.barrel_id] = BarrelOutput(ranking=ScoredRanking(
            {number: float(score) for number, score in scores.items()}))
    return MethodOutput(barrels=barrels)


def verify(task, view, forecast, diagnostic) -> None:
    """Check the forecast record the engine assembled from compute()'s output against the second route.

    task, view: as for compute().  forecast: the record the engine built (research/readout.method_facing_record),
        for example {'record_status': 'PREDICTION_AVAILABLE', 'barrels': {'MAIN': {'scores': [0.0111, ...],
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
        second = smap_scores_by_classes(_barrel_draws(rows, barrel.barrel_id), barrel.low, barrel.high,
                                        settings.situation_draws, settings.weight_base)
        wanted = [float(second[number]) for number in range(barrel.low, barrel.high + 1)]
        found = record['scores']
        if any(type(score) is not float for score in found) or found != wanted:
            raise ValueError(f'{METHOD_ID} check: the scores of barrel {barrel.barrel_id} differ from the second '
                             f'route\'s.')
        if record['probability'] != {'kind': 'NONE'}:
            raise ValueError(f'{METHOD_ID} check: barrel {barrel.barrel_id} has a probability vector, but this '
                             f'family publishes none.')
