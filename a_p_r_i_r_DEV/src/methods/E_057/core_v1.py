"""E_57: Fixed-Size Determinantal Seven-Set Model - the family's shared calculation.

What this file is for
    It holds the family's whole calculation. compute() turns the draws before a target into one score for every
    number of every barrel of the game; verify() works the same scores out again by a second, differently written
    route and refuses the forecast record if anything differs. Each variant's method.py passes its task here; the
    variant's fixed settings are looked up in variants.py by the task's variant ID.

    The science, for one barrel at one target (specification sections 2 and 3). The catalogued law gives a set S of
    the k numbers drawn the chance det(L[S,S]) / Z, L positive-semidefinite: numbers that are alike avoid being drawn
    together (fermion-style). It is built in a restricted form, L a positive diagonal plus one direction, whose law
    says that a hidden attribute's total in a draw is held steadier than chance: numbers on one side of it are
    rivals. Both variants first estimate that attribute from the exact covariance of the earlier draws, by eight
    exact inverse-iteration steps from the most opposed pair of numbers (a moment estimate, not a likelihood fit).
    DPP_RIVALS_STATIC_V1 scores each number by its place on the attribute (a test of the spread of a ticket's hits).
    DPP_BALANCE_DYNAMIC_V1 builds the law with a declared amplitude, tilted against the latest draw's lean on the
    attribute, and scores each number by its exact chance of inclusion under it (a predictive hypothesis: the
    attribute is balanced from draw to draw too). A barrel from which one ball is drawn has no pairs: it is scored by
    frequency in both variants. Every score is an exact fraction handed to the engine as one correctly rounded
    float; higher is better; no probability vector is returned and nothing is random. Inspired by the Born
    statistics of fermions (de Broglie-Bohm pilot-wave inspired); no evidence of any physical mechanism.

    The division of work is the template's: the engine builds the permitted view (the draws before the target, and
    nothing else), reads the ranking, the tie order, TOP and WORST out of these scores (research/readout.read_out),
    and stores and scores the forecast. This file reads no file, uses no clock, no network and no randomness, and
    keeps nothing between calls.

Which part of the specification it carries out
    doc/Predictive_Randomness_E57_Method_Specification_v0_2.md (RAT-124): sections 3 (the calculation), 4 (the
    prefix, the contract), 5 (the second route) and 7 (the refusals). Built from the method template (RAT-102).

Which of the project's own modules it uses
    E_057.variants              VARIANTS: each variant's fixed settings
    _common.contract_forecast   MethodOutput, BarrelOutput, ScoredRanking: what compute() returns
    _common.game_profiles       get_profile: each game's barrels (lowest and highest number, how many are drawn)

What uses it
    E_057/<variant>/method.py of every variant of the family; and, through them,
    research/forecast_engine.compute_target, which calls compute() and then verify() for one target.
"""
from __future__ import annotations

from fractions import Fraction
from itertools import combinations
from math import gcd

from E_057.variants import VARIANTS
from _common.contract_forecast import BarrelOutput, MethodOutput, ScoredRanking
from _common.game_profiles import get_profile

# The family's ID as the engine gives it in every task: the folder E_057 without its zero padding.
METHOD_ID = 'E_57'
# The one view of the earlier draws the family accepts: the numbers of each draw as a set, without dates. It equals
# "observation_view" in every VARIANT.json of the family.
OBSERVATION_VIEW = 'UNORDERED_SET'
STEPS = 8                  # the inverse-iteration steps (section 3, step 6)
GRID = 64                  # the attribute is rounded to 64ths for the dynamic law (step 8)
SCALE = 2 * GRID           # 128: the amplitude a_i = m_i / (128 k) and the tilt's scale (steps 9 and 10)


def _config(task, view):
    """Check that a task is for this family and its view, and that the view is the one built for this task;
    return the variant's fixed settings.

    task: the frozen MethodTask the engine built (research/forecast_engine.make_task), for example one with
        method_id 'E_57', variant_id 'DPP_BALANCE_DYNAMIC_V1', game_id 'POWERBALL', observation_view
        'UNORDERED_SET', include_dates False.
    view: the permitted view the engine built with it (research/reader.permitted_view): its game_id, method_id,
        variant_id, target and kind must be the task's, it holds no dates, and every draw in it is before the target.
    Returns the variant's line of VARIANTS, for example VariantSettings(readout='DYNAMIC', minimum_earlier_draws=104).
    Refuses (ValueError) a task for another method (for example method_id 'E_057' instead of 'E_57'), an unknown
        variant, any view but the unordered one without dates, or a view that was not built for this task.
    """
    if task.method_id != METHOD_ID:
        raise ValueError(f'this module computes {METHOD_ID} only; the task is for {task.method_id!r}. The method ID '
                         f'is the family folder without its zero padding (folder E_057 is method E_57).')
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


def _drawn_each_time(selections, low, high):
    """k, the numbers drawn each time, after refusing arguments the calculation cannot take (ValueError): an empty
    range, no draw, draws of different sizes or of no number, or a draw with a number outside low..high or twice.

    selections: the draws, oldest first, for example [[1, 2], [3, 4]].  low, high: the barrel's range.
    Returns k, for example 2.
    """
    if not (isinstance(low, int) and isinstance(high, int) and low <= high):
        raise ValueError(f'{METHOD_ID}: the barrel range {low!r}..{high!r} is not a range of whole numbers.')
    if not selections:
        raise ValueError(f'{METHOD_ID}: no earlier draw.')
    drawn = len(selections[0])
    for draw in selections:
        if (len(draw) != drawn or not drawn or len(set(draw)) != len(draw)
                or any(not (low <= number <= high) for number in draw)):
            raise ValueError(f'{METHOD_ID}: the draw {sorted(draw)} is of another size, empty, or has a number twice '
                             f'or outside {low}..{high}.')
    return drawn


def _exact(numerator, denominator):
    """numerator / denominator, which the algebra guarantees to be whole; refuses (ArithmeticError) a remainder,
    which would mean a fault in the calculation, never a property of the draws (section 3: every division said to
    be exact is checked)."""
    quotient, remainder = divmod(numerator, denominator)
    if remainder:
        raise ArithmeticError(f'{METHOD_ID}: an exact division left a remainder ({numerator} / {denominator}).')
    return quotient


def frequencies(selections, low, high):
    """The one-ball barrel's scores (section 3): each number's count over T, as exact fractions.

    selections: the draws of a barrel from which one ball is drawn, for example [[3], [5], [3]].
    Returns {number: Fraction}, for example {3: Fraction(2, 3), 5: Fraction(1, 3), others: 0} for 1..20.
    """
    _drawn_each_time(selections, low, high)
    held = {number: 0 for number in range(low, high + 1)}
    for draw in selections:
        held[draw[0]] += 1
    return {number: Fraction(count, len(selections)) for number, count in held.items()}


def attribute_by_bareiss(selections, low, high, steps=STEPS):
    """The attribute u, the first route (sections 3 and 5): counts by plain loops; one fraction-free (Bareiss)
    elimination of M = T G + diag(g) in number order, kept; for each step the same updates on the right-hand side and
    an exact back-substitution, in whole numbers.

    selections: the barrel's earlier draws D_1 .. D_T, oldest first, each a list of k >= 2 numbers.
    low, high: the barrel's lowest and highest number.  steps: 8 (a test may ask for another number).
    Returns {number: Fraction} in -1..1 for every number of low..high; 0 for an inactive number, and 0 everywhere
    when no number is active or the tied start cancels. For example, for the specification's toy B,
    {1: 1, 2: 1, 3: Fraction(-2, 3), 4: Fraction(-2, 3), 5: Fraction(-2, 3), 6: Fraction(-2, 3)}.
    """
    _drawn_each_time(selections, low, high)
    size, count = high - low + 1, len(selections)
    held = [0] * size
    together = [[0] * size for _ in range(size)]
    for draw in selections:
        places = [number - low for number in draw]
        for i in places:
            held[i] += 1
            for j in places:
                together[i][j] += 1
    active = [i for i in range(size) if held[i] * (count - held[i]) > 0]
    zero = {number: Fraction(0) for number in range(low, high + 1)}
    if not active:
        return zero
    cov = [[count * together[i][j] - held[i] * held[j] for j in active] for i in active]
    g = [cov[r][r] for r in range(len(active))]
    m = len(active)
    best, pairs = None, []                                   # the starting pairs (step 4)
    for r in range(m):
        for c in range(r + 1, m):
            if cov[r][c] < 0:
                strength = (cov[r][c] * cov[r][c], g[r] * g[c])
                if best is None or strength[0] * best[1] > best[0] * strength[1]:
                    best, pairs = strength, [(r, c)]
                elif strength[0] * best[1] == best[0] * strength[1]:
                    pairs.append((r, c))
    if not pairs:
        return zero
    total = sum(g)
    u = [0] * m                                              # the start (step 5)
    for r, c in pairs:
        for x in range(m):
            u[x] += (total if x in (r, c) else 0) - (g[r] + g[c])
    if not any(u):
        return zero
    upper = [[count * cov[r][c] + (g[r] if r == c else 0) for c in range(m)] for r in range(m)]
    pivots = [1]
    for p in range(m):                                       # Bareiss, kept: row p below the diagonal is unused
        lead, previous = upper[p][p], pivots[-1]
        for r in range(p + 1, m):
            factor = upper[r][p]
            for c in range(p + 1, m):
                upper[r][c] = _exact(upper[r][c] * lead - factor * upper[p][c], previous)
        pivots.append(lead)
    determinant = pivots[-1]
    for _ in range(steps):                                   # u <- det(M) M^-1 (g * u), then common factors out
        y = [g[x] * u[x] for x in range(m)]
        for p in range(m):
            lead, previous = upper[p][p], pivots[p]
            for r in range(p + 1, m):
                y[r] = _exact(y[r] * lead - upper[r][p] * y[p], previous)
        x_solution = [0] * m
        for p in range(m - 1, -1, -1):
            x_solution[p] = _exact(determinant * y[p] - sum(upper[p][c] * x_solution[c] for c in range(p + 1, m)),
                                   upper[p][p])
        common = gcd(*x_solution)
        if not common:
            return zero
        u = [value // common for value in x_solution]
    largest = max(abs(value) for value in u)
    return zero | {low + active[x]: Fraction(u[x], largest) for x in range(m)}


def attribute_by_gauss_jordan(selections, low, high, steps=STEPS):
    """The attribute u, the second route (section 5), written differently: counts by bit masks; the starting pairs
    found from the last pair backwards; the vector kept is y = g * u (operator diag(g) M^-1); the elimination runs
    from the last number upwards as a full fraction-free Gauss-Jordan sweep, recorded once and replayed on y each
    step; u is formed only at the end.

    Arguments and result as attribute_by_bareiss, with which it must agree exactly.
    """
    _drawn_each_time(selections, low, high)
    size, count = high - low + 1, len(selections)
    masks = [sum(1 << (number - low) for number in draw) for draw in selections]
    held = [sum((mask >> i) & 1 for mask in masks) for i in range(size)]
    active = [i for i in range(size) if 0 < held[i] < count]
    zero = {number: Fraction(0) for number in range(low, high + 1)}
    if not active:
        return zero

    def covariance(i, j):
        both = sum(1 for mask in masks if (mask >> i) & 1 and (mask >> j) & 1)
        return count * both - held[i] * held[j]
    order = list(reversed(active))                           # the elimination runs from the last number upwards
    m = len(order)
    cov = [[covariance(i, j) for j in order] for i in order]
    g = [cov[x][x] for x in range(m)]
    candidates = [(cov[r][c] * cov[r][c], g[r] * g[c], r, c)
                  for r, c in combinations(range(m), 2) if cov[r][c] < 0]
    if not candidates:
        return zero
    best = max(Fraction(num, den) for num, den, _, _ in candidates)
    chosen = [(r, c) for num, den, r, c in candidates if Fraction(num, den) == best]
    total = sum(g)
    start = [sum(total * ((x == r) + (x == c)) - (g[r] + g[c]) for r, c in chosen) for x in range(m)]
    if not any(start):
        return zero
    work = [[count * cov[r][c] + (g[r] if r == c else 0) for c in range(m)] for r in range(m)]
    sweep, previous = [], 1                                  # one Gauss-Jordan sweep of M, its multipliers recorded
    for p in range(m):
        lead = work[p][p]
        column = [work[r][p] for r in range(m)]
        sweep.append((lead, previous, column))
        for r in range(m):
            if r != p:
                factor = work[r][p]
                work[r] = [_exact(work[r][c] * lead - factor * work[p][c], previous) for c in range(m)]
        previous = lead

    def scaled_solution(right):                              # det(M) M^-1 right, by replaying the sweep
        vector = right[:]
        for p, (lead, before, column) in enumerate(sweep):
            pivot_value = vector[p]
            vector = [vector[r] if r == p else _exact(vector[r] * lead - column[r] * pivot_value, before)
                      for r in range(m)]
        return vector
    y = [g[x] * start[x] for x in range(m)]
    solution = start
    for step in range(steps):
        solution = scaled_solution(y)
        common = gcd(*solution)
        if not common:
            return zero
        solution = [value // common for value in solution]
        if step < steps - 1:
            y = [g[x] * solution[x] for x in range(m)]
    largest = max(abs(value) for value in solution)
    return zero | {low + order[x]: Fraction(solution[x], largest) for x in range(m)}


def in_64ths(value):
    """A fraction in -1..1 to the nearest 64th, halves away from nought, as a whole number of 64ths (step 8), for
    example 32 for Fraction(1, 2), -43 for Fraction(-2, 3), 1 for Fraction(1, 128)."""
    magnitude = abs(value)
    whole = (2 * GRID * magnitude.numerator + magnitude.denominator) // (2 * magnitude.denominator)
    return whole if value >= 0 else -whole


def law_weights(selections, sixty_fourths, drawn):
    """The dynamic law's whole-number weights (steps 9 and 10).

    selections: the earlier draws.  sixty_fourths: {number: m_i}, the attribute in 64ths.  drawn: k.
    Returns (base, b, c): base = 128 k; b[i] the weight of taking i in, 128 Zd - Zn m_i; c[i] the weight of leaving
    it out, 128 k + m_i; with Zn = T A_T - (the sum of every A_t) and Zd = 128 k T, A_t the sum of m over D_t. A set S
    weighs (base + the sum of m over S) * (the product of b over S) * (the product of c over the rest).
    """
    count, base = len(selections), SCALE * drawn
    totals = [sum(sixty_fourths[number] for number in draw) for draw in selections]
    lean_numerator, lean_denominator = count * totals[-1] - sum(totals), base * count
    b = {number: SCALE * lean_denominator - lean_numerator * m for number, m in sixty_fourths.items()}
    c = {number: base + m for number, m in sixty_fourths.items()}
    return base, b, c


def chances_by_halves(sixty_fourths, b, c, base, drawn):
    """Every number's exact chance of inclusion, the first route (step 11): in whole numbers, the polynomials of the
    numbers before and after each number (a pair E, B: E sums the products of the weights by how many are taken, B
    the same each times the sum of m taken), joined at the number that is taken.

    sixty_fourths: {number: m_i}.  b, c, base: from law_weights.  drawn: k.
    Returns {number: Fraction}; they sum to k. For example, for m = (0, 2, 2) with base 8, b all 1, k = 2 (the
    specification's law of three): {1: Fraction(25, 37), 2: Fraction(49, 74), 3: Fraction(49, 74)}.
    """
    numbers = sorted(sixty_fourths)

    def taken(polynomial, number):
        counted, carried = polynomial
        new_counted = [c[number] * counted[r] + (b[number] * counted[r - 1] if r else 0) for r in range(drawn + 1)]
        new_carried = [c[number] * carried[r] + (b[number] * (carried[r - 1] + sixty_fourths[number]
                                                                * counted[r - 1]) if r else 0)
                       for r in range(drawn + 1)]
        return new_counted, new_carried
    empty = ([1] + [0] * drawn, [0] * (drawn + 1))
    before = [empty]
    for number in numbers:
        before.append(taken(before[-1], number))
    after = [empty]
    for number in reversed(numbers):
        after.append(taken(after[-1], number))
    after.reverse()
    counted, carried = before[-1]
    total = base * counted[drawn] + carried[drawn]
    chances = {}
    for place, number in enumerate(numbers):
        (left_counted, left_carried), (right_counted, right_carried) = before[place], after[place + 1]
        joined_counted = sum(left_counted[r] * right_counted[drawn - 1 - r] for r in range(drawn))
        joined_carried = sum(left_carried[r] * right_counted[drawn - 1 - r]
                             + left_counted[r] * right_carried[drawn - 1 - r] for r in range(drawn))
        chances[number] = Fraction(b[number] * ((base + sixty_fourths[number]) * joined_counted + joined_carried),
                                   total)
    return chances


def chances_by_leaving_out(sixty_fourths, b, c, base, drawn):
    """Every number's exact chance of inclusion, the second route (section 5): in fractions, with d = b / c and
    a = m / base, for each number one pass over all the others (E_r' = E_r + d_j E_(r-1),
    B_r' = B_r + d_j (B_(r-1) + a_j E_(r-1))); the chance is d_i ((1 + a_i) E_(k-1) + B_(k-1)) / (E_k + B_k).

    Arguments and result as chances_by_halves, with which it must agree exactly.
    """
    numbers = sorted(sixty_fourths)
    d = {number: Fraction(b[number], c[number]) for number in numbers}
    a = {number: Fraction(sixty_fourths[number], base) for number in numbers}

    def sums(left_out):
        e_terms, b_terms = [Fraction(1)] + [Fraction(0)] * drawn, [Fraction(0)] * (drawn + 1)
        for number in numbers:
            if number == left_out:
                continue
            for r in range(drawn, 0, -1):
                b_terms[r] += d[number] * (b_terms[r - 1] + a[number] * e_terms[r - 1])
                e_terms[r] += d[number] * e_terms[r - 1]
        return e_terms, b_terms
    e_all, b_all = sums(None)
    total = e_all[drawn] + b_all[drawn]
    chances = {}
    for number in numbers:
        e_terms, b_terms = sums(number)
        chances[number] = d[number] * ((1 + a[number]) * e_terms[drawn - 1] + b_terms[drawn - 1]) / total
    return chances


def scores(selections, low, high, readout, second_route=False):
    """Every number's score in one barrel, by one route.

    selections: the barrel's earlier draws.  low, high: its range.  readout: 'STATIC' or 'DYNAMIC'.
    second_route: False for compute()'s route, True for verify()'s.
    Returns {number: Fraction}: frequency for a one-ball barrel; otherwise the attribute (STATIC) or the dynamic
    law's chances of inclusion (DYNAMIC).
    """
    drawn = _drawn_each_time(selections, low, high)
    if drawn == 1:
        return frequencies(selections, low, high)
    attribute = (attribute_by_gauss_jordan if second_route else attribute_by_bareiss)(selections, low, high)
    if readout == 'STATIC':
        return attribute
    sixty_fourths = {number: in_64ths(value) for number, value in attribute.items()}
    base, b, c = law_weights(selections, sixty_fourths, drawn)
    return (chances_by_leaving_out if second_route else chances_by_halves)(sixty_fourths, b, c, base, drawn)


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
    the dynamic variant, MethodOutput(barrels={'MAIN': BarrelOutput(ranking=ScoredRanking({1: 0.2003..., ...})),
    'POWERBALL': BarrelOutput(ranking=ScoredRanking({1: 0.0480..., ...}))}).
    With fewer earlier draws than the variant's minimum (104) it returns MethodOutput(barrels={}), which the engine
    records as NO_FORECAST with the reason INSUFFICIENT_HISTORY. It never raises MethodFailed: every degenerate
    history has its declared answer.
    Refuses (ValueError, from _config) a task that is not this family's, or a view not built for it.
    """
    settings = _config(task, view)
    rows = view.simple_rows()
    if not _has_enough_history(rows, settings):
        return MethodOutput(barrels={})
    barrels = {}
    for barrel in get_profile(task.game_id).barrels:
        found = scores(_barrel_draws(rows, barrel.barrel_id), barrel.low, barrel.high, settings.readout)
        barrels[barrel.barrel_id] = BarrelOutput(ranking=ScoredRanking(
            {number: float(score) for number, score in found.items()}))
    return MethodOutput(barrels=barrels)


def verify(task, view, forecast, diagnostic) -> None:
    """Check the forecast record the engine assembled from compute()'s output against the second route.

    task, view: as for compute().  forecast: the record the engine built (research/readout.method_facing_record),
        for example {'record_status': 'PREDICTION_AVAILABLE', 'barrels': {'MAIN': {'scores': [0.2003, ...],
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
        second = scores(_barrel_draws(rows, barrel.barrel_id), barrel.low, barrel.high, settings.readout,
                        second_route=True)
        wanted = [float(second[number]) for number in range(barrel.low, barrel.high + 1)]
        found = record['scores']
        if any(type(score) is not float for score in found) or found != wanted:
            raise ValueError(f'{METHOD_ID} check: the scores of barrel {barrel.barrel_id} differ from the second '
                             f'route\'s.')
        if record['probability'] != {'kind': 'NONE'}:
            raise ValueError(f'{METHOD_ID} check: barrel {barrel.barrel_id} has a probability vector, but this '
                             f'family publishes none.')
