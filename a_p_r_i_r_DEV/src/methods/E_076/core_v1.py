"""E_76: Reflection Memory (does the order of the draws leave a direction?) - the family's shared calculation.

What this file is for
    It holds the whole calculation of the family. compute() turns the draws before a target into one score for
    every number of every barrel; verify() works the same scores out again by a second, differently written route,
    exact as well, and refuses the record unless every score is the same float.

    The science, for one barrel at one target (specification sections 2 and 3). A draw's centred indicator d
    (1 - k/n for a number drawn, -k/n otherwise) defines a reflection H = I - (2/q) d d^T of the space of the
    numbers, q = k (n - k) / n. For a list of older draws, oldest first, the product is R = H_m ... H_1; with the
    last earlier draw as the probe d (never in the product) the field is f = (R - R^T) d: the mirrors applied
    oldest first, less the same mirrors applied newest first. Reversing the older draws turns f into -f. One
    strength kappa = G / V of either sign, G the sum of the field over the numbers drawn at each earlier origin
    and V = c times the sum of its squares, c = k (n - k) / (n (n - 1)); the score is kappa times the target's
    field. Three variants: the product of the last 2 older draws, of the last 8, of every older draw. V = 0 is
    refused; G = 0, or a target field nought everywhere, gives every score +0.0. No probability is returned,
    nothing is random. An analogy only; nothing is claimed about a draw machine.

    Both routes are exact: whole numbers (and, in route 2's whole-history form, fractions) until one correctly
    rounded division for each score, so equal histories give the same floats, numbers with the same record over
    the product tie exactly, and an exact nought is an exact nought.
    Route 1 (compute), in the space of the numbers: u = n d (n - k for a drawn number, -k otherwise) and
    two / den = 2 / (n k (n - k)) in lowest terms, so that den H v = den v - two u (u . v). The windows carry two
    vectors through the reflections, forwards and backwards; the whole history carries M = den^e R, multiplied on
    the left, leaning on the identity that every row and column of M sums to den^e; G and V are carried as whole
    numbers rescaled by den at each origin.
    Route 2 (verify), by other algebra: the windows use the compact form in the space of the draws, from their
    overlaps alone (integer recursions P, Q and the weights w over the scale n K^m, K = k (n - k)); the whole
    history carries the transpose S = den^e (H_1 ... H_e), multiplied on the right, with the actual row and column
    sums, and adds G and V up as fractions of their true size. Each route has its own fit, scoring and refusal.
    They share only the input checks and the definition of a reflection (reflection_scale and _u, which route 2's
    whole-history form uses). It reads no file, uses no clock of the PC, no network and no randomness, and
    keeps nothing between calls.
Which part of the specification it carries out
    doc/Predictive_Randomness_E76_Method_Specification_v0_3.md (RAT-184, option 8(a)): sections 2.1 (the
    reflections and the field), 2.2 (properties), 2.3 (the law and the fit), 3A and 3B (route 1), 4 (exactness), 5
    (route 2 and what verify requires) and 7 (refusals and neutral forecasts).
Which of the project's own modules it uses
    E_076.variants              VARIANTS: each variant's fixed settings (minimum history, length of the product)
    _common.contract_forecast   MethodOutput, BarrelOutput, ScoredRanking: what compute() returns
    _common.game_profiles       get_profile: each game's barrels (lowest and highest number, how many are drawn)
    research.method_api         MethodFailed: raised when there is no scale (V = 0)
What uses it
    The three variant folders' method.py (E_076/REFLECT_LAST2_V1, REFLECT_LAST8_V1, REFLECT_WHOLE_V1); through
    them research/forecast_engine.compute_target; and tests/test_research_method_E_076.py.
"""

from __future__ import annotations

import math
from fractions import Fraction

from E_076.variants import VARIANTS
from _common.contract_forecast import BarrelOutput, MethodOutput, ScoredRanking
from _common.game_profiles import get_profile
from research.method_api import MethodFailed

# The family's ID as the engine gives it: the folder E_076 without its zero padding.
METHOD_ID = 'E_76'

# The one view the family accepts: the numbers of each draw as a set, without dates.
OBSERVATION_VIEW = 'UNORDERED_SET'

# The fewest numbers a barrel may have (section 3).
FEWEST_NUMBERS = 2


def _check_draws(selections, low, high):
    """Refuse draws the calculation cannot take (ValueError) and return k, the numbers drawn each time.

    selections: the barrel's earlier draws, oldest first, each a list of numbers, for example [[1], [6]].
    low, high: the barrel's lowest and highest number, for example 1, 20.
    Returns k, for example 1.
    Refuses a range of fewer than two numbers, no draw, draws of different sizes or of no number or of every
    number, a number outside low..high, or the same number twice in a draw. (The engine's reader refuses the
    malformed ones first; this is the core's own guard.)
    """
    if not (isinstance(low, int) and isinstance(high, int) and high - low + 1 >= FEWEST_NUMBERS):
        raise ValueError(f'{METHOD_ID}: the barrel range {low!r}..{high!r} is not a range of at least '
                         f'{FEWEST_NUMBERS} whole numbers.')
    if not selections:
        raise ValueError(f'{METHOD_ID}: no earlier draw was given.')
    drawn = len(selections[0])
    for draw in selections:
        if (len(draw) != drawn or not drawn or drawn >= high - low + 1 or len(set(draw)) != drawn
                or any(not (isinstance(number, int) and low <= number <= high) for number in draw)):
            raise ValueError(f'{METHOD_ID}: the draw {sorted(draw)} is of another size, empty, of every number, or '
                             f'has a number twice or outside {low}..{high}.')
    return drawn


def _places(selections, low):
    """Each draw's numbers as places counted from 0 (number low is place 0), oldest first.

    selections: for example [[1, 3], [2, 5]]; low: for example 1.
    Returns for example [[0, 2], [1, 4]].
    """
    return [[number - low for number in draw] for draw in selections]


# ------------------------------------------------------------------------------------------------------- route 1
def reflection_scale(size, drawn):
    """two and den with two / den = 2 / (n k (n - k)) in lowest terms (section 3).

    size: n, for example 35.  drawn: k, for example 7.
    Returns (two, den), for example (1, 3430) for n 35, k 7, or (1, 15) for n 5, k 2.
    """
    two, den = 2, size * drawn * (size - drawn)
    common = math.gcd(two, den)
    return two // common, den // common


def _u(places, size, drawn):
    """u = n d for one draw: n - k at each place drawn, -k elsewhere.

    places: the draw's places, for example [0, 1]; size 5, drawn 2.
    Returns for example [3, 3, -2, -2, -2].
    """
    vector = [-drawn] * size
    for place in places:
        vector[place] = size - drawn
    return vector


def _reflect(vector, u, two, den):
    """den H v = den v - two u (u . v), in whole numbers."""
    dot = sum(a * b for a, b in zip(u, vector))
    step = two * dot
    return [den * value - step * a for value, a in zip(vector, u)]


def window_by_reflections(places, size, drawn, length):
    """Route 1 for a window variant (section 3A): the fields of every origin and the sums G and V.

    places: the barrel's earlier draws as places, oldest first (see _places), for example [[0, 1], [1, 2], ...].
    size, drawn: n and k.  length: m, the number of older draws in the product, for example 2.
    Returns (G, V, fields, scale): G and V whole numbers over the scales `scale` and `scale` squared; fields a list
        of (index, F) for every origin, index the place in `places` of the draw it forecasts (len(places) for the
        target) and F the whole-number numerators of the field over `scale` = n den^m.
    """
    two, den = reflection_scale(size, drawn)
    us = [_u(draw, size, drawn) for draw in places]
    total = len(places)
    evidence = spread = 0
    fields = []
    for index in range(length + 1, total + 1):
        probe = us[index - 1]
        older = us[index - 1 - length:index - 1]
        forward = probe
        for u in older:                                    # R d: the oldest reflection first
            forward = _reflect(forward, u, two, den)
        backward = probe
        for u in reversed(older):                          # R^T d: the newest reflection first
            backward = _reflect(backward, u, two, den)
        field = [a - b for a, b in zip(forward, backward)]
        fields.append((index, field))
        if index < total:
            evidence += sum(field[place] for place in places[index])
            spread += sum(value * value for value in field)
    return evidence, spread, fields, size * den ** length


def whole_by_reflections(places, size, drawn):
    """Route 1 for the whole-history variant (section 3B): M = den^e R, multiplied on the left.

    places, size, drawn: as for window_by_reflections.
    Returns (G, V, fields, den): G a whole number over n den^(T-2) and V over its square (T = len(places)); fields
        a list of (index, F, e) for every origin, F the whole-number numerators of the field over n den^e; den, the
        one factor left in the final division.
    Uses the identity that every row and every column of M sums to den^e, since each reflection leaves the
    all-ones vector alone: u^T M and (M - M^T) P need only the rows and columns of the numbers drawn.
    """
    two, den = reflection_scale(size, drawn)
    total = len(places)
    matrix = [[1 if i == j else 0 for j in range(size)] for i in range(size)]
    power = 1                                              # den^e
    evidence = spread = 0
    fields = []
    for index in range(1, total + 1):
        if index >= 2:
            newest = places[index - 2]
            tu = [two * value for value in _u(newest, size, drawn)]
            rows = [matrix[place] for place in newest]
            row = [size * sum(column) - drawn * power for column in zip(*rows)]       # u^T M
            matrix = [[den * a - t * b for a, b in zip(line, row)] for line, t in zip(matrix, tu)]
            power *= den
        probe = places[index - 1]
        field = [size * sum(matrix[i][j] - matrix[j][i] for j in probe) for i in range(size)]
        fields.append((index, field, index - 1))
        if index < total:
            evidence = evidence * den + sum(field[place] for place in places[index])
            spread = spread * den * den + sum(value * value for value in field)
    return evidence, spread, fields, den


def _scores_route_1(evidence, spread, field, extra, size, drawn, low):
    """Route 1's scores: n (n - 1) G F / (k (n - k) V extra), each one correctly rounded division, +0.0 for nought.

    Refuses (MethodFailed) V = 0.
    Returns a dict number -> float.
    """
    if spread == 0:
        raise MethodFailed(f'{METHOD_ID}: no earlier field (V = 0): nothing to fit a strength to.')
    top = size * (size - 1) * evidence
    bottom = drawn * (size - drawn) * spread * extra
    return {low + place: float(Fraction(top * value, bottom)) + 0.0 for place, value in enumerate(field)}


def scores_by_route_1(settings, selections, low, high):
    """The forecast route for a variant: its scores at the target, a dict number -> float."""
    drawn = _check_draws(selections, low, high)
    size = high - low + 1
    places = _places(selections, low)
    if settings.length is None:
        evidence, spread, fields, den = whole_by_reflections(places, size, drawn)
        return _scores_route_1(evidence, spread, fields[-1][1], den, size, drawn, low)
    evidence, spread, fields, _scale = window_by_reflections(places, size, drawn, settings.length)
    if not fields:
        raise MethodFailed(f'{METHOD_ID}: too few draws for a product of {settings.length}.')
    return _scores_route_1(evidence, spread, fields[-1][1], 1, size, drawn, low)


# ------------------------------------------------------------------------------------------------------- route 2
def window_by_overlaps(places, size, drawn, length):
    """Route 2 for a window variant (section 5A): the compact form in the space of the draws, in whole numbers.

    places, size, drawn, length: as for window_by_reflections.
    Returns (G, V, fields, scale) as window_by_reflections does, but with fields over `scale` = n K^m,
        K = k (n - k). For older draws 1 (oldest) to m: gam(i, l) = n ov(i, l) - k^2, gam(i) = n ov(i, probe) - k^2;
        P(i) = K^(i-1) gam(i) - 2 sum_{l<i} gam(i, l) K^(i-1-l) P(l); Q(i) = K^(m-i) gam(i)
        - 2 sum_{l>i} gam(l, i) K^(l-1-i) Q(l); w(i) = -2 (K^(m-i) P(i) - K^(i-1) Q(i)); F = sum of w(i) u_i.
    No reflection is applied to a vector and no n by n product is formed.
    """
    big_k = drawn * (size - drawn)
    powers = [big_k ** i for i in range(length + 1)]
    sets = [set(draw) for draw in places]
    total = len(places)
    evidence = spread = 0
    fields = []
    for index in range(length + 1, total + 1):
        first = index - 1 - length
        older = sets[first:index - 1]
        probe = sets[index - 1]
        gam = [[size * len(a & b) - drawn * drawn for b in older] for a in older]
        gam_probe = [size * len(a & probe) - drawn * drawn for a in older]
        lower = [0] * length                               # P(i) = n K^i p_i, p = (I + h L)^-1 g0 (0-based i)
        for i in range(length):
            lower[i] = powers[i] * gam_probe[i] - 2 * sum(gam[i][l] * powers[i - 1 - l] * lower[l] for l in range(i))
        upper = [0] * length                               # Q(i) = n K^(m-1-i) r_i, r = (I + h L^T)^-1 g0
        for i in range(length - 1, -1, -1):
            upper[i] = (powers[length - 1 - i] * gam_probe[i]
                        - 2 * sum(gam[l][i] * powers[l - 1 - i] * upper[l] for l in range(i + 1, length)))
        weights = [-2 * (powers[length - 1 - i] * lower[i] - powers[i] * upper[i]) for i in range(length)]
        field = [-drawn * sum(weights)] * size             # the sum of w(i) u_i: -k everywhere, then n on each draw
        for weight, draw in zip(weights, places[first:index - 1]):
            for place in draw:
                field[place] += size * weight
        fields.append((index, field))
        if index < total:
            evidence += sum(field[place] for place in places[index])
            spread += sum(value * value for value in field)
    return evidence, spread, fields, size * big_k ** length


def whole_by_transpose(places, size, drawn):
    """Route 2 for the whole-history variant (section 5B): S = den^e (H_1 H_2 ... H_e), multiplied on the right.

    places, size, drawn: as for window_by_reflections.
    Returns (G, V, fields, target): G and V Fractions of their true size; fields a list of (index, F, scale), F the
        whole-number numerators of the field over `scale` = n den^e; target, the target's field as Fractions of its
        true size.
    Forms the actual row and column sums of S at every step (route 1 leans on the identity that they all equal
    den^e; this route does not).
    """
    two, den = reflection_scale(size, drawn)
    total = len(places)
    transpose = [[1 if i == j else 0 for j in range(size)] for i in range(size)]
    scale = size                                           # n den^e
    evidence = spread = Fraction(0)
    fields = []
    for index in range(1, total + 1):
        if index >= 2:
            newest = places[index - 2]
            tu = [two * value for value in _u(newest, size, drawn)]
            su = [size * sum([line[j] for j in newest]) - drawn * sum(line) for line in transpose]   # S u
            transpose = [[den * a - s * b for a, b in zip(line, tu)] for line, s in zip(transpose, su)]
            scale *= den
        probe = places[index - 1]
        column_sums = [sum(column) for column in zip(*transpose)]
        down = [size * sum(column) - drawn * total_ for column, total_ in
                zip(zip(*[transpose[j] for j in probe]), column_sums)]                              # S^T P
        across = [size * sum([line[j] for j in probe]) - drawn * sum(line) for line in transpose]   # S P
        numerators = [a - b for a, b in zip(down, across)]                                          # (R - R^T) P
        fields.append((index, numerators, scale))
        if index < total:
            evidence += Fraction(sum(numerators[place] for place in places[index]), scale)
            spread += Fraction(sum(value * value for value in numerators), scale * scale)
    last, last_scale = fields[-1][1], fields[-1][2]
    return evidence, spread, fields, [Fraction(value, last_scale) for value in last]


def scores_by_route_2(settings, selections, low, high):
    """The checking route for a variant: its scores at the target, a dict number -> float, by its own arithmetic.

    Refuses (MethodFailed) V = 0, exactly.
    """
    drawn = _check_draws(selections, low, high)
    size = high - low + 1
    places = _places(selections, low)
    if settings.length is None:
        evidence, spread, _fields, target = whole_by_transpose(places, size, drawn)
        if spread == 0:
            raise MethodFailed(f'{METHOD_ID} route 2: no earlier field (V = 0).')
        strength = evidence / (Fraction(drawn * (size - drawn), size * (size - 1)) * spread)
        return {low + place: float(strength * value) + 0.0 for place, value in enumerate(target)}
    evidence, spread, fields, _scale = window_by_overlaps(places, size, drawn, settings.length)
    if not fields or spread == 0:
        raise MethodFailed(f'{METHOD_ID} route 2: no earlier field (V = 0).')
    target = fields[-1][1]
    top = size * (size - 1) * evidence
    bottom = drawn * (size - drawn) * spread
    return {low + place: float(Fraction(top * value, bottom)) + 0.0 for place, value in enumerate(target)}


# ------------------------------------------------------------------------------------------------- the interface
def _config(task, view):
    """Check that a task is for this family and its view, and that the view is the one built for this task; return
    the variant's fixed settings.

    task: the frozen MethodTask the engine built, for example one with method_id 'E_76', variant_id
        'REFLECT_LAST2_V1', game_id 'POWERBALL', observation_view 'UNORDERED_SET', include_dates False.
    view: the permitted view the engine built with it: its game_id, method_id, variant_id, target and kind must be
        the task's, it holds no dates, and every draw in it is before the target.
    Returns the variant's line of VARIANTS, for example VariantSettings(minimum_earlier_draws=104, length=2).
    Refuses (ValueError) a task for another method (for example 'E_076' instead of 'E_76'), an unknown variant, any
        view but the unordered one without dates, or a view that was not built for this task.
    """
    if task.method_id != METHOD_ID:
        raise ValueError(f'this module computes {METHOD_ID} only; the task is for {task.method_id!r}. The method ID '
                         f'is the family folder without its zero padding (folder E_076 is method E_76).')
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


def compute(task, view) -> MethodOutput:
    """Compute every number's score for one target draw, from the draws before it only (route 1).

    task: the frozen MethodTask.  view: the permitted view (the draws before the target, and nothing else).
    Returns a MethodOutput with one BarrelOutput a barrel, each a ScoredRanking of floats, no probability vector;
    MethodOutput(barrels={}) with fewer earlier draws than the variant's minimum (104).
    Refuses (ValueError, from _config) a task not this family's; MethodFailed when a barrel has nothing to fit.
    """
    settings = _config(task, view)
    rows = view.simple_rows()
    if len(rows) < settings.minimum_earlier_draws:
        return MethodOutput(barrels={})
    barrels = {}
    for barrel in get_profile(task.game_id).barrels:
        scores = scores_by_route_1(settings, _barrel_draws(rows, barrel.barrel_id), barrel.low, barrel.high)
        barrels[barrel.barrel_id] = BarrelOutput(ranking=ScoredRanking(scores), probability=None)
    return MethodOutput(barrels=barrels)


def verify(task, view, forecast, diagnostic) -> None:
    """Check the forecast record against route 2: every score must be the same float (+0.0 for a nought).

    task, view: as for compute().  forecast: the record the engine built.  diagnostic: always None.
    Returns None when the record is right. Raises ValueError, naming the barrel and what differs, when it is not
    (route 2's MethodFailed is turned into ValueError, the only exception the engine catches from verify). It
    compares scores only; the two routes' fields and sums are compared in the tests.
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
            wanted = scores_by_route_2(settings, _barrel_draws(rows, barrel.barrel_id), barrel.low, barrel.high)
        except MethodFailed as failure:
            raise ValueError(f'{METHOD_ID} check: the second route failed: {failure}') from failure
        found = record['scores']
        if (len(found) != len(wanted) or any(type(score) is not float for score in found)
                or not all(math.isfinite(score) for score in found)):
            raise ValueError(f'{METHOD_ID} check: barrel {barrel.barrel_id} does not hold one finite float a '
                             f'number.')
        for number, score in zip(range(barrel.low, barrel.high + 1), found):
            expected = wanted[number]
            if score != expected or math.copysign(1.0, score) != math.copysign(1.0, expected):
                raise ValueError(f'{METHOD_ID} check: barrel {barrel.barrel_id} number {number}: {score!r} is not '
                                 f'the second route\'s {expected!r}.')
        if record['probability'] != {'kind': 'NONE'}:
            raise ValueError(f'{METHOD_ID} check: barrel {barrel.barrel_id} has a probability vector; this family '
                             f'publishes none.')
