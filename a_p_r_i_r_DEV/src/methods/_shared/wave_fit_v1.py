"""Shared helper, version 1: the one-rhythm wave fit of E_58 and E_59 (the coupled latent-wave field).

What this file is for
    It finds, for one barrel at one target, the one shared rhythm that best fits the barrel's whole earlier history,
    and gives each number's fitted wave at the target as its score, in exact arithmetic. It does it in two
    differently written ways (wave_scores, the first route; wave_scores_by_elimination, the second), which the
    families use to check themselves. Whole numbers and exact fractions only: no floating point and no library
    solver, so every result is the same on every PC.

    The science (specification section 3). The barrel's earlier draws are D_1 .. D_T, oldest first; the target is
    lag 0 and D_s has lag T + 1 - s. At grid step m (1 to 256; frequency pi * m / 256, a period of 512 / m draws)
    the regressors at lag l are C(l) = COSINE[(m * l) mod 512] and S(l) = COSINE[(m * l - 128) mod 512] (1,000,000
    times the cosine and the sine); at m = 256 the sine is 0 at every lag and is left out. For each number, an
    ordinary least-squares fit of its 0/1 history on a constant, C and S. The step chosen is the one at which these
    fits explain most, summed over the numbers of the barrel, always judged on the whole history, among the steps
    from ceiling(1024 / span) to 256 at which the fit is possible over both the whole history and the span; equal
    values go to the lowest step. A number's score is its fit over the latest `span` draws at that step, at lag 0,
    with the constant left out: the cosine coefficient times 1,000,000. The scores of a barrel sum to exactly 0.

    COSINE is frozen here as written. It was worked out once by exact rational arithmetic (pi as a fraction to 49
    decimal places, the cosine series summed until a term was below 10 ** -30, rounding half away from zero) and
    equals round(1000000 * math.cos(math.pi * j / 256)) at every j; COSINE_SHA256 pins it (the 512 values as ASCII
    decimals joined by commas, no spaces, no newline). Never change the table or the scale: a change is a new
    version of this file.

Which part of the specification it carries out
    doc/Predictive_Randomness_E58_E59_Method_Specification_v0_2.md (RAT-117): sections 3 (the calculation), 5 (the
    second route) and 7 (no admissible step). Its place in the layout: a helper used by more than one family,
    versioned by its name.

Which of the project's own modules it uses
    None. It reads nothing and starts nothing.

What uses it
    E_058/core_v1.py and E_059/core_v1.py (each variant declares this file among its helpers); and
    tests/test_research_method_E_058_E_059.py.

    A change to any behaviour here is a change to every method that uses it: each gets a new revision.
"""
from __future__ import annotations

import hashlib
from fractions import Fraction
from math import gcd
from operator import itemgetter

# The scale of the regressors: COSINE holds 1,000,000 times the cosine, rounded to a whole number.
SCALE = 1000000
# The grid: 512 table entries around the circle; step 256 is the fastest rhythm (a period of two draws), and a
# shift of 128 entries turns the cosine into the sine.
STEPS = 512
HALF = 256
QUARTER = 128
# The pin of COSINE (see the header).
COSINE_SHA256 = '8f4425a979028a1030991445770e04b1d342f714e7ccbc3f2ba3f161c58ba3f0'

# 1,000,000 times cos(pi * j / 256), rounded to a whole number, for j = 0 .. 511 (frozen; see the header).
COSINE = (
    1000000, 999925, 999699, 999322, 998795, 998118, 997290, 996313, 995185, 993907, 992480, 990903, 989177, 987301,
    985278, 983105, 980785, 978317, 975702, 972940, 970031, 966976, 963776, 960431, 956940, 953306, 949528, 945607,
    941544, 937339, 932993, 928506, 923880, 919114, 914210, 909168, 903989, 898674, 893224, 887640, 881921, 876070,
    870087, 863973, 857729, 851355, 844854, 838225, 831470, 824589, 817585, 810457, 803208, 795837, 788346, 780737,
    773010, 765167, 757209, 749136, 740951, 732654, 724247, 715731, 707107, 698376, 689541, 680601, 671559, 662416,
    653173, 643832, 634393, 624859, 615232, 605511, 595699, 585798, 575808, 565732, 555570, 545325, 534998, 524590,
    514103, 503538, 492898, 482184, 471397, 460539, 449611, 438616, 427555, 416430, 405241, 393992, 382683, 371317,
    359895, 348419, 336890, 325310, 313682, 302006, 290285, 278520, 266713, 254866, 242980, 231058, 219101, 207111,
    195090, 183040, 170962, 158858, 146730, 134581, 122411, 110222, 98017, 85797, 73565, 61321, 49068, 36807, 24541,
    12272, 0, -12272, -24541, -36807, -49068, -61321, -73565, -85797, -98017, -110222, -122411, -134581, -146730,
    -158858, -170962, -183040, -195090, -207111, -219101, -231058, -242980, -254866, -266713, -278520, -290285,
    -302006, -313682, -325310, -336890, -348419, -359895, -371317, -382683, -393992, -405241, -416430, -427555,
    -438616, -449611, -460539, -471397, -482184, -492898, -503538, -514103, -524590, -534998, -545325, -555570,
    -565732, -575808, -585798, -595699, -605511, -615232, -624859, -634393, -643832, -653173, -662416, -671559,
    -680601, -689541, -698376, -707107, -715731, -724247, -732654, -740951, -749136, -757209, -765167, -773010,
    -780737, -788346, -795837, -803208, -810457, -817585, -824589, -831470, -838225, -844854, -851355, -857729,
    -863973, -870087, -876070, -881921, -887640, -893224, -898674, -903989, -909168, -914210, -919114, -923880,
    -928506, -932993, -937339, -941544, -945607, -949528, -953306, -956940, -960431, -963776, -966976, -970031,
    -972940, -975702, -978317, -980785, -983105, -985278, -987301, -989177, -990903, -992480, -993907, -995185,
    -996313, -997290, -998118, -998795, -999322, -999699, -999925, -1000000, -999925, -999699, -999322, -998795,
    -998118, -997290, -996313, -995185, -993907, -992480, -990903, -989177, -987301, -985278, -983105, -980785,
    -978317, -975702, -972940, -970031, -966976, -963776, -960431, -956940, -953306, -949528, -945607, -941544,
    -937339, -932993, -928506, -923880, -919114, -914210, -909168, -903989, -898674, -893224, -887640, -881921,
    -876070, -870087, -863973, -857729, -851355, -844854, -838225, -831470, -824589, -817585, -810457, -803208,
    -795837, -788346, -780737, -773010, -765167, -757209, -749136, -740951, -732654, -724247, -715731, -707107,
    -698376, -689541, -680601, -671559, -662416, -653173, -643832, -634393, -624859, -615232, -605511, -595699,
    -585798, -575808, -565732, -555570, -545325, -534998, -524590, -514103, -503538, -492898, -482184, -471397,
    -460539, -449611, -438616, -427555, -416430, -405241, -393992, -382683, -371317, -359895, -348419, -336890,
    -325310, -313682, -302006, -290285, -278520, -266713, -254866, -242980, -231058, -219101, -207111, -195090,
    -183040, -170962, -158858, -146730, -134581, -122411, -110222, -98017, -85797, -73565, -61321, -49068, -36807,
    -24541, -12272, 0, 12272, 24541, 36807, 49068, 61321, 73565, 85797, 98017, 110222, 122411, 134581, 146730,
    158858, 170962, 183040, 195090, 207111, 219101, 231058, 242980, 254866, 266713, 278520, 290285, 302006, 313682,
    325310, 336890, 348419, 359895, 371317, 382683, 393992, 405241, 416430, 427555, 438616, 449611, 460539, 471397,
    482184, 492898, 503538, 514103, 524590, 534998, 545325, 555570, 565732, 575808, 585798, 595699, 605511, 615232,
    624859, 634393, 643832, 653173, 662416, 671559, 680601, 689541, 698376, 707107, 715731, 724247, 732654, 740951,
    749136, 757209, 765167, 773010, 780737, 788346, 795837, 803208, 810457, 817585, 824589, 831470, 838225, 844854,
    851355, 857729, 863973, 870087, 876070, 881921, 887640, 893224, 898674, 903989, 909168, 914210, 919114, 923880,
    928506, 932993, 937339, 941544, 945607, 949528, 953306, 956940, 960431, 963776, 966976, 970031, 972940, 975702,
    978317, 980785, 983105, 985278, 987301, 989177, 990903, 992480, 993907, 995185, 996313, 997290, 998118, 998795,
    999322, 999699, 999925,
)


class NoAdmissibleStep(Exception):
    """No step of the band can be fitted over both the whole history and the span. With 104 or more earlier draws
    it never happens; the families turn it into the engine's MethodFailed, saying which barrel."""


def cosine_digest() -> str:
    """The SHA-256 of COSINE in its pinned form: the 512 values as ASCII decimals joined by commas, no spaces, no
    newline. Returns, for example, '8f4425a9...', which must equal COSINE_SHA256."""
    return hashlib.sha256(','.join(str(value) for value in COSINE).encode('ascii')).hexdigest()


def lowest_step(span: int) -> int:
    """The slowest step a span allows: two full periods (1024 / m draws) must fit in it.

    span: how many of the latest draws the scores are fitted from, for example 104.
    Returns ceiling(1024 / span), for example 10 for 104, 20 for 52 and 3 for 450.
    """
    return -(-2 * STEPS // span)


def _check_arguments(selections, low, high, span):
    """Refuse (ValueError) arguments the fit cannot take; return the span as a number of draws.

    selections, low, high, span: as for wave_scores().
    Returns span, or len(selections) when span is None, for example 104.
    """
    count = len(selections)
    span = count if span is None else span
    if not 1 <= span <= count:
        raise ValueError(f'the span {span} must lie between 1 and the {count} earlier draws')
    for drawn in selections:
        if any(not low <= number <= high for number in drawn):
            raise ValueError(f'a draw {sorted(drawn)} holds a number outside {low}..{high}')
    return span


def wave_scores(selections, low, high, span=None):
    """The first route: the chosen step and every number's score, by the centred sums of section 3.

    selections: the numbers drawn in one barrel at each earlier draw, oldest first, for example
        [[1, 2, 3, 32, 33, 34, 35], [4, 5, 6, 32, 33, 34, 35], ...] or [[3], [7], ...] for the Powerball barrel.
    low, high: the barrel's lowest and highest number, for example 1 and 35.
    span: the latest draws the scores are fitted from, for example 104; None for all of them (E_58).
    Returns (step, {number: Fraction}) for every number from low to high, for example, for 104 draws of four groups
        of three in turn with the newest the fourth, (128, {1: Fraction(1, 2), ..., 7: Fraction(-1, 2), ...}).
    Refuses (ValueError) a span outside 1..len(selections) or a number outside the barrel; raises NoAdmissibleStep
    when no step of the band can be fitted.
    """
    span = _check_arguments(selections, low, high, span)
    count = len(selections)
    lags_all, lags_span = {}, {}
    for lag in range(1, count + 1):
        for number in selections[count - lag]:
            lags_all.setdefault(number, []).append(lag)
            if lag <= span:
                lags_span.setdefault(number, []).append(lag)
    whole = _getters(lags_all)
    recent = _getters(lags_span)
    best = None                                              # (step, numerator, denominator) of the most explained
    for step in range(lowest_step(span), HALF + 1):
        cosines, sines = _regressors(step, count)
        fitted = _centred_fit(whole, count, cosines, sines, False)
        if fitted is None or (span != count and _centred_fit({}, span, cosines, sines, False) is None):
            continue
        numerator, denominator, _ = fitted
        if best is None or numerator * best[2] > best[1] * denominator:
            best = (step, numerator, denominator)
    if best is None:
        raise NoAdmissibleStep(f'no step from {lowest_step(span)} to {HALF} can be fitted over the {count} earlier '
                               f'draws and the latest {span}')
    cosines, sines = _regressors(best[0], count)
    waves = _centred_fit(recent, span, cosines, sines, True)[2]
    return best[0], {number: waves.get(number, Fraction(0)) for number in range(low, high + 1)}


def _getters(lags_of):
    """For each number, a quick way to pick its lags out of a row of regressors, and how many draws hold it.

    lags_of: {number: [lags of the draws that hold it]}, for example {3: [1, 5, 9]}.
    Returns {number: (picker, count)}; picker(row) gives (row[1], row[5], row[9]).
    """
    getters = {}
    for number, lags in lags_of.items():
        picker = itemgetter(*lags) if len(lags) > 1 else (lambda row, lag=lags[0]: (row[lag],))
        getters[number] = (picker, len(lags))
    return getters


def _regressors(step, count):
    """The cosine and sine regressors at lags 0..count of one step, from COSINE.

    step: 1 to 256.  count: the longest lag wanted, for example 450.
    Returns (cosines, sines), each a list indexed by lag; sines is None at step 256 (its sine is 0 at every lag).
    """
    cosines = [COSINE[(step * lag) % STEPS] for lag in range(count + 1)]
    if step == HALF:
        return cosines, None
    return cosines, [COSINE[(step * lag - QUARTER) % STEPS] for lag in range(count + 1)]


def _centred_fit(getters, length, cosines, sines, want_scores):
    """The least-squares fit over lags 1..length by the centred sums of section 3, step 4.

    getters: from _getters() for the lags within 1..length.  length: L, for example 104.
    cosines, sines: from _regressors(); sines None at step 256.  want_scores: True to return the waves.
    Returns None when the fit is impossible (D <= 0, or Scc <= 0 at step 256); otherwise (numerator, denominator,
        waves): the summed explained sum of squares is numerator / denominator, and waves is {number: Fraction}
        (each number's wave at lag 0 times 1,000,000) when wanted, else {}.
    """
    cos_part = cosines[1:length + 1]
    a = sum(cos_part)
    scc = length * sum(value * value for value in cos_part) - a * a
    waves = {}
    if sines is None:
        if scc <= 0:
            return None
        numerator = 0
        for number, (picker, held) in getters.items():
            u = length * sum(picker(cosines)) - held * a
            numerator += u * u
            if want_scores:
                waves[number] = Fraction(SCALE * u, scc)
        return numerator, length * scc, waves
    sin_part = sines[1:length + 1]
    b = sum(sin_part)
    sss = length * sum(value * value for value in sin_part) - b * b
    scs = length * sum(map(int.__mul__, cos_part, sin_part)) - a * b
    d = scc * sss - scs * scs
    if d <= 0:
        return None
    numerator = 0
    for number, (picker, held) in getters.items():
        u = length * sum(picker(cosines)) - held * a
        v = length * sum(picker(sines)) - held * b
        numerator += sss * u * u - 2 * scs * u * v + scc * v * v
        if want_scores:
            waves[number] = Fraction(SCALE * (sss * u - scs * v), d)
    return numerator, length * d, waves


def wave_scores_by_elimination(selections, low, high, span=None):
    """The second route: the same step and scores, written differently so that one mistake is not made twice.

    The draws are held as bit masks taken lag by lag; at each step the normal equations of the fit (constant,
    cosine, sine; two by two at step 256) are built uncentred and inverted by Gauss-Jordan elimination in fractions;
    the explained sum is the fitted sum of squares less N * N / L for each number.
    Arguments, result and refusals as for wave_scores(); for example the same (128, {1: Fraction(1, 2), ...}).
    """
    span = _check_arguments(selections, low, high, span)
    count = len(selections)
    masks = [0] * (count + 1)
    for lag in range(1, count + 1):
        for number in selections[count - lag]:
            masks[lag] |= 1 << (number - low)
    width = high - low + 1
    whole = _lags_by_number(masks, width, count)
    recent = whole if span == count else _lags_by_number(masks, width, span)
    chosen, most = None, None
    for step in range(lowest_step(span), HALF + 1):
        solved = _solve_by_elimination(whole, count, step, False)
        if solved is None or (span != count and _solve_by_elimination([], span, step, False) is None):
            continue
        if most is None or solved[0] > most:
            chosen, most = step, solved[0]
    if chosen is None:
        raise NoAdmissibleStep(f'no step from {lowest_step(span)} to {HALF} can be fitted over the {count} earlier '
                               f'draws and the latest {span}')
    waves = _solve_by_elimination(recent, span, chosen, True)[1]
    return chosen, {low + index: waves.get(index, Fraction(0)) for index in range(width)}


def _lags_by_number(masks, width, length):
    """For each position in the barrel (number - low), the lags 1..length whose mask holds it.

    masks: one bit mask a lag (index 0 unused).  width: high - low + 1.  length: the last lag wanted.
    Returns a list of lists, for example [[1, 5, 9], [], ...].
    """
    found = []
    for index in range(width):
        bit = 1 << index
        found.append([lag for lag in range(1, length + 1) if masks[lag] & bit])
    return found


def _inverse_by_elimination(matrix):
    """The inverse of a square matrix of whole numbers by Gauss-Jordan elimination in fractions.

    matrix: for example [[4, 0], [0, 2]].
    Returns the inverse as lists of Fractions, for example [[1/4, 0], [0, 1/2]]; None when it is singular.
    """
    size = len(matrix)
    rows = [[Fraction(value) for value in row] + [Fraction(int(r == c)) for c in range(size)]
            for r, row in enumerate(matrix)]
    for column in range(size):
        pivot = next((r for r in range(column, size) if rows[r][column] != 0), None)
        if pivot is None:
            return None
        rows[column], rows[pivot] = rows[pivot], rows[column]
        lead = rows[column][column]
        rows[column] = [value / lead for value in rows[column]]
        for r in range(size):
            if r != column and rows[r][column] != 0:
                factor = rows[r][column]
                rows[r] = [value - factor * pivot_value for value, pivot_value in zip(rows[r], rows[column])]
    return [row[size:] for row in rows]


def _solve_by_elimination(lags, length, step, want_scores):
    """The uncentred normal equations over lags 1..length at one step, inverted by elimination.

    lags: from _lags_by_number() (or [] to test only whether the fit is possible).  length: L.  step: 1 to 256.
    want_scores: True to return the waves.
    Returns None when the normal equations are singular; otherwise (explained, waves): the summed explained sum of
        squares as a Fraction, and {index: Fraction} (the cosine coefficient times 1,000,000) when wanted, else {}.
    """
    columns = [[1] * (length + 1), [COSINE[(step * lag) % STEPS] for lag in range(length + 1)]]
    if step != HALF:
        columns.append([COSINE[(step * lag - QUARTER) % STEPS] for lag in range(length + 1)])
    size = len(columns)
    normal = [[sum(map(int.__mul__, columns[r][1:], columns[c][1:])) for c in range(size)] for r in range(size)]
    inverse = _inverse_by_elimination(normal)
    if inverse is None:
        return None
    common = 1
    for row in inverse:
        for value in row:
            common = common * value.denominator // gcd(common, value.denominator)
    whole_inverse = [[int(value * common) for value in row] for row in inverse]
    fitted, squares, waves = 0, 0, {}
    for index, held in enumerate(lags):
        if not held:
            continue
        right = [len(held)] + [sum(map(columns[c].__getitem__, held)) for c in range(1, size)]
        fitted += sum(right[r] * whole_inverse[r][c] * right[c] for r in range(size) for c in range(size))
        squares += right[0] * right[0]
        if want_scores:
            waves[index] = Fraction(SCALE * sum(whole_inverse[1][c] * right[c] for c in range(size)), common)
    return Fraction(fitted * length - common * squares, length * common), waves
