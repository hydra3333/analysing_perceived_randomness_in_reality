"""E_77: Mobius Memory (does a number keep a rhythm in which events act on one another?) - the shared calculation.

What this file is for
    It holds the whole calculation of the family. compute() turns the draws before a target into one score for
    every number of every barrel; verify() works the same scores out again by a second, differently written route
    and refuses the record if any differs by more than max(1e-9 relative, 1e-12).

    The science, for one barrel at one target (specification sections 2 and 3). p = k / n; one rotation
    R = cos(2 pi p) + i sin(2 pi p), one turn for every average wait of a number. Every number carries a complex
    state, starting at 0. After each draw the state is turned by R and then moved: in the Mobius variants by the
    disk's own move z <- (w + a) / (1 + a w), with the boost a = tanh(eta (1 - p)) for a number drawn and
    tanh(-eta p) for one not drawn, eta = 1 / sqrt(m p (1 - p)), m the memory scale (26 or 52); in the control by
    the fading linear step l <- rho w + d, rho = 1 - 1/m, d = 1 - p or -p. The readout is the state as the next
    draw meets it, w = R * state, its two coordinates each centred over the barrel. One Newton step from the fair
    law fits two strengths: G (the readouts summed over the numbers drawn at every earlier origin) and the 2 by 2
    V (c times the sums of x^2, xy, y^2 over the barrel, c = k (n - k) / (n (n - 1))); beta = V^-1 G; a number's
    score is beta . (its readout at the target). The fourth variant first takes out of Mobius 52's readouts the
    part a straight-line fit on the control's readouts gives over the earlier origins (B = S_ML S_LL^-1, refitted
    for every target), and fits the same way on what is left. Higher is better. No probability is returned,
    nothing is random, nothing reads the numbers' labels. An analogy from the Smith chart only; nothing is
    claimed about a draw machine.

    Floating point throughout (the settings are irrational). A guard stops a forecast (MethodFailed) if a state
    is not finite, a denominator is zero or not finite, or a Mobius state's modulus exceeds 1 + 1e-9; states are
    never clipped or reset.
    Route 1 (compute): the scalar recurrences in Python's own complex numbers, every sum over the numbers by
    math.fsum, closed 2 by 2 formulas for B and for the fit, and the residual rows for the fourth variant.
    Route 2 (verify), by other algebra: the Mobius state as the ratio P_01 / P_11 of an ordered product of 2 by 2
    matrices [[R, a], [a R, 1]], newest on the left, rescaled by |P_11| after each draw; the control by its closed
    form, a convolution with the kernel (rho R)^lag; numpy array sums; B and beta by numpy.linalg.solve; its own
    residual rows, refusals and scores. They share only the input checks, the constants and the variant's
    setting (variant_values: the definition). It reads no file, uses no clock of the PC, no network and no
    randomness, and keeps nothing between calls.
Which part of the specification it carries out
    doc/Predictive_Randomness_E77_Method_Specification_v0_3.md (RAT-185): sections 2.1 (the states, moves and
    readout), 2.3 (the law and the fit), 2.6 (the fourth variant), 3 and 3A (the calculation), 4 (earlier draws
    only, the guard), 5 (route 2 and what verify requires) and 7 (refusals).
Which of the project's own modules it uses
    E_077.variants              VARIANTS: each variant's fixed settings (its kind, its memory scale, its minimum)
    _common.contract_forecast   MethodOutput, BarrelOutput, ScoredRanking: what compute() returns
    _common.game_profiles       get_profile: each game's barrels (lowest and highest number, how many are drawn)
    research.method_api         MethodFailed: raised when a fit cannot be made or the guard stops a forecast
What uses it
    The four variant folders' method.py (E_077/MOBIUS_MEMORY26_V1, MOBIUS_MEMORY52_V1, LINEAR_MEMORY52_V1,
    MOBIUS_BEYOND_LINEAR52_V1); through them research/forecast_engine.compute_target; and
    tests/test_research_method_E_077.py.
"""

from __future__ import annotations

import cmath
import math

import numpy

from E_077.variants import BEYOND, LINEAR, MOBIUS, VARIANTS
from _common.contract_forecast import BarrelOutput, MethodOutput, ScoredRanking
from _common.game_profiles import get_profile
from research.method_api import MethodFailed

# The family's ID as the engine gives it: the folder E_077 without its zero padding.
METHOD_ID = 'E_77'

# The one view the family accepts: the numbers of each draw as a set, without dates.
OBSERVATION_VIEW = 'UNORDERED_SET'

# The fewest numbers a barrel may have (section 3: n >= 2).
FEWEST_NUMBERS = 2

# A fit is refused (section 3, step 5; E_040's ratified rule) unless trace(V) > TRACE_FLOOR and
# det(V) > SHAPE_FLOOR * (trace / 2)^2. Safeguards with a measured margin, not guarantees (section 5).
TRACE_FLOOR = 1e-12
SHAPE_FLOOR = 1e-9

# The guard (section 3, step 3.5): a Mobius state whose modulus exceeds 1 + RIM_BOUND stops the forecast.
RIM_BOUND = 1e-9

# verify()'s tolerance: |found - wanted| <= max(RELATIVE_TOLERANCE * max(|found|, |wanted|), ABSOLUTE_FLOOR).
RELATIVE_TOLERANCE = 1e-9
ABSOLUTE_FLOOR = 1e-12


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


def variance_constant(size, drawn):
    """c = k (n - k) / (n (n - 1)): the fair variance factor of a sum over k of n numbers drawn without
    replacement (section 2.3). For example 7 * 28 / (35 * 34) = 0.16470588... for Powerball's main barrel."""
    return drawn * (size - drawn) / (size * (size - 1))


def variant_values(size, drawn, kind, scale):
    """The setting of one memory (sections 2.1 and 3, step 1): the definition both routes share.

    size: n.  drawn: k.  kind: MOBIUS or LINEAR.  scale: m, for example 26 or 52.
    Returns (rotation, drawn value, missed value, rho): for MOBIUS the two boosts tanh(eta (1 - p)) and
    tanh(-eta p) and rho 0.0, for example about (0.309+0.951j, 0.2705, -0.0692, 0.0) for Powerball's main barrel
    at m = 52; for LINEAR d = 1 - p and -p and rho = 1 - 1/m, for example (0.309+0.951j, 0.8, -0.2, 0.98077).
    """
    p = drawn / size
    theta = 2 * math.pi * p
    rotation = complex(math.cos(theta), math.sin(theta))
    if kind == MOBIUS:
        eta = 1 / math.sqrt(scale * p * (1 - p))
        return rotation, math.tanh(eta * (1 - p)), math.tanh(-eta * p), 0.0
    if kind == LINEAR:
        return rotation, 1 - p, -p, 1 - 1 / scale
    raise ValueError(f'{METHOD_ID}: no memory of the kind {kind!r}.')


def _usable(trace, determinant):
    """Route 1's rule (section 3, step 5): True when V may be inverted, for example _usable(1.0, 0.25) is True."""
    return trace > TRACE_FLOOR and determinant > SHAPE_FLOOR * (trace / 2) * (trace / 2)


def _memory_values(values, kind, size, drawn, scale):
    """A memory's setting: the one given (tests only, mapping kind to a tuple of variant_values' form), or the
    definition's."""
    if values and kind in values:
        return values[kind]
    return variant_values(size, drawn, kind, scale)


# ---------------------------------------------------------------------------------------------------------------
# Route 1 (compute): the scalar recurrences, math.fsum, closed 2 by 2 formulas.
# ---------------------------------------------------------------------------------------------------------------

def readouts_by_recurrence(selections, low, high, kind, values):
    """Route 1's readouts at every origin (section 3, steps 2 and 3), by the scalar recurrence of each number.

    selections: the barrel's earlier draws, oldest first.  low, high: the barrel's range.
    kind: MOBIUS or LINEAR.  values: (rotation, drawn value, missed value, rho), as variant_values returns.
    Returns (raw, features): raw, T + 1 lists of the n complex readouts w = R * state before centring (place 0 the
    number `low`; list t is what origin t + 1 meets, the last the target's); features, T + 1 lists of n pairs
    (x, y), each coordinate less its mean over the barrel (the means by math.fsum).
    Refuses (ValueError) draws it cannot take; MethodFailed when the guard fires: a denominator zero or not finite,
    a state not finite, or a Mobius state's modulus above 1 + RIM_BOUND.
    """
    _check_draws(selections, low, high)
    size = high - low + 1
    rotation, drawn_value, missed_value, rho = values
    state = [0j] * size
    raw, features = [], []
    for origin in range(len(selections) + 1):
        w = [rotation * z for z in state]
        mean_x = math.fsum(v.real for v in w) / size
        mean_y = math.fsum(v.imag for v in w) / size
        raw.append(w)
        features.append([(v.real - mean_x, v.imag - mean_y) for v in w])
        if origin == len(selections):
            break
        chosen = {number - low for number in selections[origin]}           # scored above, now taken in
        moved = []
        for place, v in enumerate(w):
            a = drawn_value if place in chosen else missed_value
            if kind == MOBIUS:
                below = 1 + a * v
                if not cmath.isfinite(below) or below == 0:
                    raise MethodFailed(f'{METHOD_ID}: a denominator of the Mobius move is zero or not finite.')
                z = (v + a) / below
                if not cmath.isfinite(z) or abs(z) > 1 + RIM_BOUND:
                    raise MethodFailed(f'{METHOD_ID}: a Mobius state is not finite or lies outside the disk.')
            else:
                z = rho * v + a
                if not cmath.isfinite(z):
                    raise MethodFailed(f'{METHOD_ID}: a state of the control is not finite.')
            moved.append(z)
        state = moved
    return raw, features


def sums_plain(rows_a, rows_b, places):
    """Route 1's sums over the earlier origins (section 3, step 3.4), each sum over the numbers by math.fsum.

    rows_a, rows_b: feature tables as readouts_by_recurrence returns (T + 1 lists of n pairs); only the first T
    are read.  places: T lists, the places (number - low) drawn at each earlier draw.
    Returns (g, s): g = [G_x, G_y] of rows_a over the numbers drawn; s = [[sum a_x b_x, sum a_x b_y], [sum a_y b_x,
    sum a_y b_y]] over all the numbers, every earlier origin, oldest first by ordinary addition.
    """
    g = [0.0, 0.0]
    s = [[0.0, 0.0], [0.0, 0.0]]
    for origin, drawn_places in enumerate(places):
        a, b = rows_a[origin], rows_b[origin]
        for i in range(2):
            g[i] += math.fsum(a[place][i] for place in drawn_places)
            for j in range(2):
                s[i][j] += math.fsum(first[i] * second[j] for first, second in zip(a, b))
    return g, s


def fit_plain(g, s, constant, what):
    """Route 1's fit (section 3, steps 4 to 6): V = c s, the rule, and beta by the closed 2 by 2 form.

    g: [G_x, G_y].  s: the 2 by 2 sums of a feature table with itself.  constant: c.
    what: how the fit is named in a refusal, for example 'V'.
    Returns (beta_x, beta_y), for example (0.5, -1.25).
    Refuses (MethodFailed) a figure that is not finite, or a V the rule does not let be inverted.
    """
    v_xx, v_xy, v_yy = constant * s[0][0], constant * s[0][1], constant * s[1][1]
    if not all(math.isfinite(value) for value in (g[0], g[1], v_xx, v_xy, v_yy)):
        raise MethodFailed(f'{METHOD_ID}: a figure of {what} or of G is not finite.')
    trace, determinant = v_xx + v_yy, v_xx * v_yy - v_xy * v_xy
    if not _usable(trace, determinant):
        raise MethodFailed(f'{METHOD_ID}: {what} cannot be inverted safely (trace {trace!r}, det {determinant!r}).')
    return (v_yy * g[0] - v_xy * g[1]) / determinant, (v_xx * g[1] - v_xy * g[0]) / determinant


def _fit_and_score_1(rows, places, constant, low):
    """Route 1's final arithmetic (section 3, steps 3.4 to 6) on one feature table (readouts or residual rows).

    rows: T + 1 lists of n pairs.  places: T lists of drawn places.  constant: c.  low: the barrel's lowest number.
    Returns {number: score}, a nought as +0.0, for example {1: 0.0123..., 2: -0.0456..., ...}.
    Refuses (MethodFailed) as fit_plain, and a score that is not finite.
    """
    g, s = sums_plain(rows, rows, places)
    beta_x, beta_y = fit_plain(g, s, constant, 'V')
    scores = {low + place: beta_x * x + beta_y * y + 0.0 for place, (x, y) in enumerate(rows[len(places)])}
    if not all(math.isfinite(score) for score in scores.values()):
        raise MethodFailed(f'{METHOD_ID}: a score is not finite.')
    return scores


def residual_rows_plain(rows_m, rows_l, places, constant):
    """Route 1's fourth variant (section 3A, steps 2 to 5): the control's check, B by the closed form, the rows.

    rows_m, rows_l: Mobius 52's and the control's feature tables (T + 1 lists of n pairs).  places: T lists of
    drawn places.  constant: c.
    Returns (b, rows): b = ((B_xx, B_xy), (B_yx, B_yy)), the map from the control's features to Mobius 52's fitted
    over the earlier origins only; rows, T + 1 lists of n pairs r = f_M - B f_L (the target's included).
    Refuses (MethodFailed) a control whose V the rule does not let be inverted, and an entry of B not finite.
    """
    g_l, s_ll = sums_plain(rows_l, rows_l, places)
    _, s_ml = sums_plain(rows_m, rows_l, places)
    fit_plain(g_l, s_ll, constant, 'the control\'s V')                     # step 3: the control must be usable
    l_xx, l_xy, l_yy = s_ll[0][0], s_ll[0][1], s_ll[1][1]
    m_xx, m_xy, m_yx, m_yy = s_ml[0][0], s_ml[0][1], s_ml[1][0], s_ml[1][1]
    shape = l_xx * l_yy - l_xy * l_xy
    b_xx = (m_xx * l_yy - m_xy * l_xy) / shape
    b_xy = (m_xy * l_xx - m_xx * l_xy) / shape
    b_yx = (m_yx * l_yy - m_yy * l_xy) / shape
    b_yy = (m_yy * l_xx - m_yx * l_xy) / shape
    if not all(math.isfinite(value) for value in (b_xx, b_xy, b_yx, b_yy)):
        raise MethodFailed(f'{METHOD_ID}: an entry of B is not finite.')
    rows = [[(xm - b_xx * xl - b_xy * yl, ym - b_yx * xl - b_yy * yl) for (xm, ym), (xl, yl) in zip(a, b)]
            for a, b in zip(rows_m, rows_l)]
    return ((b_xx, b_xy), (b_yx, b_yy)), rows


def scores_by_route_1(settings, selections, low, high, values=None):
    """Route 1 (sections 3 and 3A): one barrel's scores at the target after `selections`.

    settings: the variant's line of VARIANTS (kind, scale, minimum).  selections: the earlier draws, oldest first.
    low, high: the barrel's range.  values: tests only; a mapping from MOBIUS or LINEAR to a setting of
    variant_values' form, used in place of the definition's.
    Returns {number: score}, for example {1: 0.0123..., ...}.
    Refuses (ValueError) draws it cannot take; MethodFailed when a fit cannot be made or the guard fires.
    """
    drawn = _check_draws(selections, low, high)
    size = high - low + 1
    constant = variance_constant(size, drawn)
    places = [[number - low for number in draw] for draw in selections]
    if settings.kind in (MOBIUS, LINEAR):
        _, rows = readouts_by_recurrence(selections, low, high, settings.kind,
                                         _memory_values(values, settings.kind, size, drawn, settings.scale))
        return _fit_and_score_1(rows, places, constant, low)
    if settings.kind != BEYOND:
        raise ValueError(f'{METHOD_ID}: no variant of the kind {settings.kind!r}.')
    _, rows_m = readouts_by_recurrence(selections, low, high, MOBIUS,
                                       _memory_values(values, MOBIUS, size, drawn, settings.scale))
    _, rows_l = readouts_by_recurrence(selections, low, high, LINEAR,
                                       _memory_values(values, LINEAR, size, drawn, settings.scale))
    _, rows = residual_rows_plain(rows_m, rows_l, places, constant)
    return _fit_and_score_1(rows, places, constant, low)


# ---------------------------------------------------------------------------------------------------------------
# Route 2 (verify): the ordered matrix product, the convolution, numpy sums and solves.
# ---------------------------------------------------------------------------------------------------------------

def readouts_by_product(selections, low, high, kind, values):
    """Route 2's readouts at every origin (section 5), by other algebra than route 1's.

    Arguments as readouts_by_recurrence.
    Returns (raw, features, table): raw, a complex numpy array (T + 1, n) of w = R * state before centring;
    features, a numpy array (T + 1, n, 2) of the centred coordinates; table, a numpy array (T, n), 1.0 where a
    number was drawn at an earlier draw and 0.0 elsewhere.
    Mobius: the state is P_01 / P_11 of P, the product of [[R, a], [a R, 1]] over the draws taken in, newest on
    the left, its four entries divided by |P_11| after each draw. The control: the state after t draws is the sum
    over earlier draws s of (rho R)^(t-1-s) d(s), one convolution a number.
    Refuses (ValueError) draws it cannot take; MethodFailed when its own guard fires: |P_11| zero or not finite
    before the division, a state not finite, or a Mobius state's modulus above 1 + RIM_BOUND.
    """
    _check_draws(selections, low, high)
    size = high - low + 1
    total = len(selections)
    rotation, drawn_value, missed_value, rho = values
    table = numpy.zeros((total, size))
    for origin, draw in enumerate(selections):
        table[origin, [number - low for number in draw]] = 1.0
    raw = numpy.zeros((total + 1, size), dtype=complex)
    if kind == MOBIUS:
        p00, p01 = numpy.ones(size, dtype=complex), numpy.zeros(size, dtype=complex)
        p10, p11 = numpy.zeros(size, dtype=complex), numpy.ones(size, dtype=complex)
        for origin in range(total + 1):
            state = p01 / p11
            if not (numpy.all(numpy.isfinite(state)) and numpy.all(numpy.abs(state) <= 1 + RIM_BOUND)):
                raise MethodFailed(f'{METHOD_ID} (second route): a Mobius state is not finite or lies outside the '
                                   f'disk.')
            raw[origin] = rotation * state
            if origin == total:
                break
            a = numpy.where(table[origin] > 0, drawn_value, missed_value)
            n00, n01 = rotation * p00 + a * p10, rotation * p01 + a * p11
            n10, n11 = a * rotation * p00 + p10, a * rotation * p01 + p11
            scale = numpy.abs(n11)
            if not (numpy.all(numpy.isfinite(scale)) and numpy.all(scale > 0)):
                raise MethodFailed(f'{METHOD_ID} (second route): a denominator of the product is zero or not '
                                   f'finite.')
            p00, p01, p10, p11 = n00 / scale, n01 / scale, n10 / scale, n11 / scale
    else:
        if total:
            steps = numpy.where(table > 0, drawn_value, missed_value)
            kernel = (rho * rotation) ** numpy.arange(total)
            for place in range(size):
                raw[1:, place] = rotation * numpy.convolve(steps[:, place], kernel)[:total]
        if not numpy.all(numpy.isfinite(raw)):
            raise MethodFailed(f'{METHOD_ID} (second route): a state of the control is not finite.')
    features = numpy.stack([raw.real - raw.real.mean(axis=1, keepdims=True),
                            raw.imag - raw.imag.mean(axis=1, keepdims=True)], axis=2)
    return raw, features, table


def evidence_arrays(features, table, constant):
    """Route 2's G and V over the earlier origins (array sums).

    features: (T + 1, n, 2).  table: (T, n).  constant: c.
    Returns (G, V): numpy arrays of shape (2,) and (2, 2).
    """
    total = len(table)
    evidence = numpy.einsum('tj,tja->a', table, features[:total])
    variance = constant * numpy.einsum('tja,tjb->ab', features[:total], features[:total])
    return evidence, variance


def _solve_2(evidence, variance, what):
    """Route 2's own refusal and solve: finite figures; trace and det of its own; numpy.linalg.solve.

    evidence: (2,) or (2, m).  variance: (2, 2).  what: how the fit is named in a refusal.
    Returns V^-1 evidence. Refuses (MethodFailed) a figure not finite, a V the rule does not let be inverted, or
    a solve that fails.
    """
    if not (numpy.all(numpy.isfinite(evidence)) and numpy.all(numpy.isfinite(variance))):
        raise MethodFailed(f'{METHOD_ID} (second route): a figure of {what} is not finite.')
    trace = float(variance[0, 0] + variance[1, 1])
    determinant = float(numpy.linalg.det(variance))
    if not (trace > TRACE_FLOOR and determinant > SHAPE_FLOOR * (trace / 2) ** 2):
        raise MethodFailed(f'{METHOD_ID} (second route): {what} cannot be inverted safely.')
    try:
        solution = numpy.linalg.solve(variance, evidence)
    except numpy.linalg.LinAlgError as failure:
        raise MethodFailed(f'{METHOD_ID} (second route): {what}: the solve failed ({failure}).') from failure
    if not numpy.all(numpy.isfinite(solution)):
        raise MethodFailed(f'{METHOD_ID} (second route): a solution with {what} is not finite.')
    return solution


def _fit_and_score_2(features, table, constant, low):
    """Route 2's final arithmetic: its G and V, its refusal and solve, its scores by a matrix product.

    features: (T + 1, n, 2).  table: (T, n).  constant: c.  low: the barrel's lowest number.
    Returns {number: score}, a nought as +0.0. Refuses (MethodFailed) as _solve_2, and a score not finite.
    """
    evidence, variance = evidence_arrays(features, table, constant)
    beta = _solve_2(evidence, variance, 'V')
    scores = features[len(table)] @ beta
    if not numpy.all(numpy.isfinite(scores)):
        raise MethodFailed(f'{METHOD_ID} (second route): a score is not finite.')
    return {low + place: float(value) + 0.0 for place, value in enumerate(scores)}


def residual_rows_arrays(features_m, features_l, table, constant):
    """Route 2's fourth variant: its own check of the control's V, B by a solve, the residual table.

    features_m, features_l: (T + 1, n, 2) tables of Mobius 52 and of the control.  table: (T, n).  constant: c.
    Returns (B, rows): B a (2, 2) array with B S_LL = S_ML over the earlier origins; rows = f_M - B f_L, shape
    (T + 1, n, 2), the target's included.
    Refuses (MethodFailed) a control whose V cannot be inverted, a solve that fails or a B not finite.
    """
    total = len(table)
    evidence_l, variance_l = evidence_arrays(features_l, table, constant)
    _solve_2(evidence_l, variance_l, 'the control\'s V')
    cross = constant * numpy.einsum('tja,tjb->ab', features_m[:total], features_l[:total])
    b = _solve_2(cross.T, variance_l.T, 'the control\'s V (for B)').T
    return b, features_m - features_l @ b.T


def scores_by_route_2(settings, selections, low, high, values=None):
    """Route 2 (section 5): one barrel's scores at the target after `selections`, written apart from route 1.

    Arguments, return and refusals as scores_by_route_1.
    """
    drawn = _check_draws(selections, low, high)
    size = high - low + 1
    constant = variance_constant(size, drawn)
    if settings.kind in (MOBIUS, LINEAR):
        _, features, table = readouts_by_product(selections, low, high, settings.kind,
                                                 _memory_values(values, settings.kind, size, drawn, settings.scale))
        return _fit_and_score_2(features, table, constant, low)
    if settings.kind != BEYOND:
        raise ValueError(f'{METHOD_ID}: no variant of the kind {settings.kind!r}.')
    _, features_m, table = readouts_by_product(selections, low, high, MOBIUS,
                                               _memory_values(values, MOBIUS, size, drawn, settings.scale))
    _, features_l, _ = readouts_by_product(selections, low, high, LINEAR,
                                           _memory_values(values, LINEAR, size, drawn, settings.scale))
    _, rows = residual_rows_arrays(features_m, features_l, table, constant)
    return _fit_and_score_2(rows, table, constant, low)


# ---------------------------------------------------------------------------------------------------------------
# The engine's entry points.
# ---------------------------------------------------------------------------------------------------------------

def _config(task, view):
    """Check that a task is for this family and its view, and that the view is the one built for this task; return
    the variant's fixed settings.

    task: the frozen MethodTask the engine built, for example one with method_id 'E_77', variant_id
        'MOBIUS_MEMORY52_V1', game_id 'POWERBALL', observation_view 'UNORDERED_SET', include_dates False.
    view: the permitted view the engine built with it: its game_id, method_id, variant_id, target and kind must be
        the task's, it holds no dates, and every draw in it is before the target.
    Returns the variant's line of VARIANTS, for example VariantSettings(kind='MOBIUS', scale=52,
        minimum_earlier_draws=104).
    Refuses (ValueError) a task for another method (for example 'E_077' instead of 'E_77'), an unknown variant, any
        view but the unordered one without dates, or a view that was not built for this task.
    """
    if task.method_id != METHOD_ID:
        raise ValueError(f'this module computes {METHOD_ID} only; the task is for {task.method_id!r}. The method ID '
                         f'is the family folder without its zero padding (folder E_077 is method E_77).')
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
    Refuses (ValueError, from _config) a task not this family's; MethodFailed when a barrel's fit cannot be made
    or the guard fires.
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
            if not math.isfinite(expected) or abs(score - expected) > max(
                    RELATIVE_TOLERANCE * max(abs(score), abs(expected)), ABSOLUTE_FLOOR):
                raise ValueError(f'{METHOD_ID} check: barrel {barrel.barrel_id} number {number}: {score!r} is not '
                                 f'the second route\'s {expected!r}.')
        if record['probability'] != {'kind': 'NONE'}:
            raise ValueError(f'{METHOD_ID} check: barrel {barrel.barrel_id} has a probability vector; this family '
                             f'publishes none.')
