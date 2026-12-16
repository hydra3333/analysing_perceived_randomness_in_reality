"""E_75: Time's Arrow, the circulation of appearances between consecutive draws - the family's shared calculation.

What this file is for
    It holds the whole calculation of the family. compute() turns the draws before a target into one score for
    every number of every barrel; verify() works the same scores out again by a second, differently written route
    and refuses the record if any differs by more than max(1e-9 relative, 1e-12).

    The science, for one barrel at one target (specification sections 2 and 3). A hand-on is a pair of consecutive
    draws. The net current from i to j, F(i, j), counts the hand-ons "i, then j" less those "j, then i". The part
    of F explained by levels alone (the number's own trend, an end effect: k/n times its presence in the latest
    counted draw less its presence in the first) is taken out exactly; what is left, in whole numbers, is the
    circulation M = n F(i, j) - Phi(j) + Phi(i), Phi(j) the sum of column j of F. Before each draw the latest draw
    is the probe, and the flow toward j is the sum of the circulation's rows over the probe's numbers. Variants
    ARROW_CIRCULATION_V1 and ARROW_VORTEX_V1 use the table of the hand-ons that ended before the probe draw (the
    hand-on into it left out); ARROW_CIRCULATION_LATEST_V1 counts the hand-on into the probe draw first (in).

    The strength is fitted over every earlier origin by one Newton step from the fair law, of either sign: with b_t
    the flow before draw t+1, E sums b_t over the numbers then drawn and W the squares of b_t over the barrel; the
    score is E n (n - 1) b_T / (k (n - k) W), one whole number over another, correctly rounded to a float. W = 0
    (every earlier flow nought) is refused. The vortex variant keeps only the strongest plane of the table: its flow
    is the whole flow projected onto the top two-dimensional invariant subspace of M M', times a weight that is 0
    where that plane is not clear of the next by SEPARATION (relative) and rises to 1 at twice it; numbers with
    identical rows of the table get one common value; components at rounding size (SNAP beside the whole flow) are
    set to exactly nought. Its evidence and scale are taken from its flow less the flow's mean (E75-B03), in
    floating point; its score uses the guarded flow itself. No probability is returned, nothing is random.
    An analogy only (probability currents; combinatorial Hodge theory); nothing is claimed about a draw machine.

    Route 1 (compute) is the counts: the raw table F of whole numbers, the own trend by its closed form, the flow by
    the second line of the specification's formula, E and W whole numbers; for the vortex, the plane from the
    eigenvectors of the symmetric M M', and the guards with M's rows and the size of b. Route 2 (verify) is the
    centred form, written apart: u = n x - k, the table C = n^2 R built by adding u_(t-1) u_t' - u_t u_(t-1)' a
    hand-on, the flow a = n b as the sum of C's rows over the probe; for the circulations it requires the energy
    identity of section 2.5 to hold exactly (with its adjacent-pair term for the left-out form, without it for the
    included one); for the vortex, the plane from the singular value decomposition of C, the guards with C's rows
    and the size of a; and its own final score arithmetic (exact fractions for the circulations, the strength
    times the flow for the vortex) and its own refusals. They share only the constants and the input checks. It
    reads no file, uses no clock of the PC, no network and no randomness, and keeps nothing between calls.
Which part of the specification it carries out
    doc/Predictive_Randomness_E75_Method_Specification_v0_5.md (RAT-181): sections 2.1 (the table), 2.2 (the two
    flows), 2.3 (the law and the evidence), 2.4 (the vortex, its guards and moments), 2.5 (the energy identities),
    3 (the calculation), 4, 5 (the routes, the tolerance) and 7 (the refusals and neutral forecasts).
Which of the project's own modules it uses
    E_075.variants              VARIANTS: each variant's fixed settings (minimum history, flow, the latest hand-on)
    _common.contract_forecast   MethodOutput, BarrelOutput, ScoredRanking: what compute() returns
    _common.game_profiles       get_profile: each game's barrels (lowest and highest number, how many are drawn)
    research.method_api         MethodFailed: raised when the evidence is empty or the energy identity fails
What uses it
    E_075/ARROW_CIRCULATION_V1/method.py, E_075/ARROW_VORTEX_V1/method.py and
    E_075/ARROW_CIRCULATION_LATEST_V1/method.py; through them research/forecast_engine.compute_target; and
    tests/test_research_method_E_075.py.
"""

from __future__ import annotations

import math
from fractions import Fraction

import numpy as np

from E_075.variants import VARIANTS, VORTEX
from _common.contract_forecast import BarrelOutput, MethodOutput, ScoredRanking
from _common.game_profiles import get_profile
from research.method_api import MethodFailed

# The family's ID as the engine gives it: the folder E_075 without its zero padding.
METHOD_ID = 'E_75'

# The one view the family accepts: the numbers of each draw as a set, without dates.
OBSERVATION_VIEW = 'UNORDERED_SET'

# The vortex's weight is 0 where the strongest plane is not clear of the next by this much (relative to its
# strength), rises in a straight line to 1 at twice it, and is 1 beyond (section 2.4, guard 1). Fixed beforehand.
SEPARATION = 1e-3

# A component of the vortex's flow at most this size beside the size of the whole flow is rounding and is set to
# exactly nought (section 2.4, guard 3). Fixed beforehand.
SNAP = 1e-12

# The fewest numbers a barrel may have: the vortex compares the first two planes, four singular values (section 3).
FEWEST_NUMBERS = 5

# verify()'s tolerance (section 5): a stored score passes if it is within max(RELATIVE_TOLERANCE * |wanted|,
# ABSOLUTE_FLOOR) of route 2's; the tolerance of E_13, E_35, E_37, E_40 and E_72 to E_74. The two circulations'
# routes are expected to agree to the last bit; the vortex's within rounding.
RELATIVE_TOLERANCE = 1e-9
ABSOLUTE_FLOOR = 1e-12


def _check_draws(selections, low, high):
    """Refuse draws the calculation cannot take (ValueError) and return k, the numbers drawn each time.

    selections: the barrel's earlier draws, oldest first, each a list of numbers, for example [[1], [6]].
    low, high: the barrel's lowest and highest number, for example 1, 20.
    Returns k, for example 1.
    Refuses a range of fewer than five numbers, no draw, draws of different sizes or of no number or of every
    number, a number outside low..high, or the same number twice in a draw. (The engine's reader refuses the
    malformed ones first; this is the core's own guard.)
    """
    if not (isinstance(low, int) and isinstance(high, int) and high - low + 1 >= FEWEST_NUMBERS):
        raise ValueError(f'{METHOD_ID}: the barrel range {low!r}..{high!r} is not a range of at least '
                         f'{FEWEST_NUMBERS} whole numbers; the vortex compares two planes of the table.')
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


def _exact_scores(evidence, spread, flow, size, drawn, low, refusal):
    """Route 1: the circulations' scores: evidence n (n - 1) flow(j) / (k (n - k) spread), one whole number over
    another. (Route 2 writes its own, _scores_by_fractions.)

    evidence, spread: the whole numbers E and W.  flow: the flow at the target, whole numbers.  size: n.
    drawn: k.  low: the barrel's lowest number.
    refusal: the message of the MethodFailed raised when spread is 0.
    Returns a dict number -> float, for known answer A {0: -0.8139..., 1: -0.9302..., ...}; every score 0.0 when
    the evidence or the flow is nought (Python's int / int division is correctly rounded, and 0 / d is 0.0).
    """
    if spread == 0:
        raise MethodFailed(refusal)
    denominator = drawn * (size - drawn) * spread
    return {low + place: evidence * size * (size - 1) * value / denominator for place, value in enumerate(flow)}


def _vortex_scores(evidence, spread, flow, size, drawn, low, refusal):
    """Route 1: the vortex's scores: evidence n (n - 1) v(j) / (k (n - k) spread), in floating point (section
    2.4). (Route 2 writes its own, _vortex_scores_by_strength.)

    evidence, spread: E_v and W_v, floats.  flow: the guarded vortex flow at the target (a numpy array).
    size: n.  drawn: k.  low: the barrel's lowest number.  refusal: the message of the MethodFailed for spread 0.
    Returns a dict number -> float; a nought is always +0.0 (never -0.0), so a neutral forecast is every score 0.0.
    """
    if spread == 0.0:
        raise MethodFailed(refusal)
    factor = evidence * size * (size - 1) / (drawn * (size - drawn) * spread)
    return {low + place: factor * float(value) + 0.0 for place, value in enumerate(flow)}


# ------------------------------------------------------------------------------------------------------- route 1
def flows_by_counts(places, size, drawn, latest, keep_tables=False):
    """Route 1: the flow at every origin, from the raw counts F and the own trend's closed form (section 2.2).

    places: the draws as places counted from 0, oldest first, for example [[0, 1], [1, 2], [2, 3]].
    size: n.  drawn: k.
    latest: False for the hand-on into the probe draw left out (b_t), True for it counted first (c_t).
    keep_tables: True to keep a copy of the raw table at every origin (the vortex needs it).
    Returns (flows, tables): flows[t] is the whole-number flow with draw t (counted from 0) as the probe, the
    forecast for draw t + 1; tables[t] is the raw table F (a list of lists) the flow was taken from, a copy, or
    None for t = 0 or when keep_tables is False. For example, latest False, the three draws above with n = 5:
    flows [[0]*5, [0]*5, [1, -3, -2, 2, 2]].
    """
    current = [[0] * size for _ in range(size)]
    first = set(places[0])
    flows = [[0] * size]
    tables = [None]
    for t in range(1, len(places)):
        probe = places[t]
        if latest:                                          # the hand-on into the probe draw, counted first
            _count_hand_on(current, places[t - 1], probe)
        ended = set(probe) if latest else set(places[t - 1])  # the latest draw the table has counted
        overlap_ended = len(ended & set(probe))
        overlap_first = len(first & set(probe))
        sums = [sum(current[i][j] for i in probe) for j in range(size)]
        flows.append([size * sums[j] - drawn * drawn * ((j in ended) - (j in first))
                      + drawn * (overlap_ended - overlap_first) for j in range(size)])
        tables.append([list(row) for row in current] if keep_tables else None)
        if not latest:                                      # the hand-on into the probe draw, counted afterwards
            _count_hand_on(current, places[t - 1], probe)
    return flows, tables


def _count_hand_on(table, before, after):
    """Count one hand-on into the raw table in place: F(i, j) up by one and F(j, i) down by one for i in the draw
    before and j in the draw after.

    table: the raw table, a list of lists of whole numbers.  before, after: two draws as places, e.g. [0, 1], [1, 2].
    Returns nothing.
    """
    for i in before:
        for j in after:
            table[i][j] += 1
            table[j][i] -= 1


def circulation_table(raw, size):
    """The circulation in whole numbers, M = n F(i, j) - Phi(j) + Phi(i), Phi(j) the sum of column j of F.

    raw: the raw table F (a list of lists).  size: n.
    Returns a numpy int64 array n by n: antisymmetric, every row and column summing to nought.
    """
    table = np.array(raw, dtype=np.int64)
    trend = table.sum(axis=0)                               # Phi(j) = k (x_last(j) - x_first(j))
    return size * table - trend[None, :] + trend[:, None]


def weight_of_plane(strongest, next_strongest):
    """The vortex's weight (guard 1): 0 if the strongest plane's strength is 0 or it is not clear of the next by more
    than SEPARATION (relative); (rho - SEPARATION) / SEPARATION between SEPARATION and twice it; 1 from twice it up.

    strongest, next_strongest: s_1 and s_2, floats, for example 2000.0 and 1997.0.
    Returns a float in 0..1, for example 0.5 (rho = 0.0015).
    """
    if strongest <= 0.0:
        return 0.0
    separation = (strongest - next_strongest) / strongest
    if separation <= SEPARATION:
        return 0.0
    if separation >= 2 * SEPARATION:
        return 1.0
    return (separation - SEPARATION) / SEPARATION


def plane_by_eigenvectors(table):
    """Route 1: the dominant plane of an antisymmetric whole-number table, from the symmetric M M'.

    table: M, a numpy int64 array n by n (n >= 5).
    Returns (Q, weight): Q an n by 2 orthonormal basis of the plane (the eigenvectors of the two greatest
    eigenvalues of M M'), and the weight of guard 1 with s_1 the root of the mean of the two greatest eigenvalues
    and s_2 of the next two.
    """
    matrix = table.astype(float)
    values, vectors = np.linalg.eigh(matrix @ matrix.T)
    strongest = math.sqrt(max((float(values[-1]) + float(values[-2])) / 2, 0.0))
    next_strongest = math.sqrt(max((float(values[-3]) + float(values[-4])) / 2, 0.0))
    return vectors[:, -2:], weight_of_plane(strongest, next_strongest)


def vortex_flow_by_counts(table, flow):
    """Route 1: the vortex's flow at one origin: the whole flow projected onto the dominant plane, weighted, then
    the equal-rows guard and the snap (section 2.4, in that order).

    table: M, the whole-number circulation the flow was taken from (numpy int64, n by n).
    flow: the whole flow b (a list of whole numbers).
    Returns a numpy float array of n entries; all 0.0 when the flow is nought or the weight is 0.
    """
    size = len(flow)
    if not any(flow):
        return np.zeros(size)
    basis, weight = plane_by_eigenvectors(table)
    if weight == 0.0:
        return np.zeros(size)
    vortex = weight * (basis @ (basis.T @ np.array(flow, dtype=float)))
    groups = {}
    for place, row in enumerate(table.tolist()):            # guard 2: identical rows, one common value
        groups.setdefault(tuple(row), []).append(place)
    for members in groups.values():
        if len(members) > 1:
            vortex[members] = sum(float(vortex[member]) for member in members) / len(members)
    whole = math.sqrt(sum(value * value for value in flow))
    vortex[np.abs(vortex) <= SNAP * whole] = 0.0            # guard 3: rounding-sized components set to nought
    return vortex


def moments_by_counts(vortex, following, drawn):
    """Route 1: the vortex's addition to its evidence and to its scale at one origin, from its guarded flow less the
    flow's mean (section 2.4, E75-B03).

    vortex: the guarded flow (a numpy float array of n entries).  following: the places drawn next, for example
    [2, 3].  drawn: k.
    Returns (sum over the next draw of v(j), less k times the mean; the sum over all j of (v(j) - mean)^2), floats;
    for the specification's known answer K's flow (0, 0, 8e-12, -6e-12, 0) and next draw [2, 3], (1.2e-12, 9.92e-23)
    within rounding; summed over all ten draws of two from five, the first is nought.
    """
    mean = float(vortex.sum()) / len(vortex)
    return float(vortex[following].sum()) - drawn * mean, float(((vortex - mean) ** 2).sum())


def circulation_by_counts(selections, low, high, latest):
    """Route 1, the forecast route of the two circulations: every number's score at the target.

    selections: the barrel's earlier draws, oldest first.  low, high: the barrel's lowest and highest number.
    latest: False for ARROW_CIRCULATION_V1, True for ARROW_CIRCULATION_LATEST_V1.
    Returns (E, W, the flow at the target, scores), scores a dict number -> float; for the specification's known
    answer A (draws [[0, 1], [1, 2], [2, 3], [0, 3], [1, 2]], numbers 0..4, latest False): (3, 86,
    [-7, -8, 8, 9, -2], {0: -0.8139..., 1: -0.9302..., 2: 0.9302..., 3: 1.0465..., 4: -0.2325...}), each
    score 5 b / 43.
    Refuses (MethodFailed) W = 0: every flow at every earlier origin was nought.
    """
    drawn = _check_draws(selections, low, high)
    size = high - low + 1
    places = _places(selections, low)
    flows, _ = flows_by_counts(places, size, drawn, latest)
    evidence = 0
    spread = 0
    for t in range(len(places) - 1):
        evidence += sum(flows[t][j] for j in places[t + 1])
        spread += sum(value * value for value in flows[t])
    scores = _exact_scores(evidence, spread, flows[-1], size, drawn, low,
                           f'{METHOD_ID}: every flow at every earlier origin was nought (W = 0), so no strength can '
                           f'be fitted.')
    return evidence, spread, flows[-1], scores


def vortex_by_counts(selections, low, high):
    """Route 1, the forecast route of ARROW_VORTEX_V1: every number's score at the target.

    selections: the barrel's earlier draws, oldest first.  low, high: the barrel's lowest and highest number.
    Returns (E_v, W_v, the guarded vortex flow at the target (numpy floats), scores), scores a dict number -> float.
    Refuses (MethodFailed) W_v = 0 after centring: no earlier origin gave a vortex flow that was not the same for
    every number.
    """
    drawn = _check_draws(selections, low, high)
    size = high - low + 1
    places = _places(selections, low)
    flows, tables = flows_by_counts(places, size, drawn, False, keep_tables=True)
    evidence = 0.0
    spread = 0.0
    last = np.zeros(size)
    for t in range(len(places)):
        if t >= 2:
            vortex = vortex_flow_by_counts(circulation_table(tables[t], size), flows[t])
        else:
            vortex = np.zeros(size)
        if t == len(places) - 1:
            last = vortex
            break
        addition, square = moments_by_counts(vortex, places[t + 1], drawn)
        evidence += addition
        spread += square
    scores = _vortex_scores(evidence, spread, last, size, drawn, low,
                            f'{METHOD_ID}: no earlier origin gave a vortex flow (W_v = 0), so no strength can be '
                            f'fitted.')
    return evidence, spread, last, scores


# ------------------------------------------------------------------------------------------------------- route 2
def _centred_draws(places, size, drawn):
    """Route 2: each draw as u = n x - k, a numpy int64 vector: n - k at the drawn places, -k elsewhere.

    places: the draws as places, for example [[0, 1]]; size: n, for example 5; drawn: k, for example 2.
    Returns a list of arrays, for example [array([3, 3, -2, -2, -2])].
    """
    centred = []
    for draw in places:
        vector = np.full(size, -drawn, dtype=np.int64)
        vector[draw] = size - drawn
        centred.append(vector)
    return centred


def _scaled_hand_on(before, after):
    """Route 2: the scaled hand-on B = u_before u_after' - u_after u_before' (n^2 times the reviewer's A).

    before, after: two centred draws (numpy int64 vectors).
    Returns a numpy int64 array n by n, antisymmetric.
    """
    return np.outer(before, after) - np.outer(after, before)


def _scores_by_fractions(evidence, spread, flow, size, drawn, low):
    """Route 2's own final arithmetic for the circulations: the strength as an exact fraction,
    kappa = G / V = (E2 / n^2) / (c W2 / n^4) with c = k (n - k) / (n (n - 1)), times f = a / n^2, rounded once.

    evidence, spread: route 2's whole numbers n E and n^2 W.  flow: route 2's flow a = n b at the target.
    size: n.  drawn: k.  low: the barrel's lowest number.
    Returns a dict number -> float, equal to route 1's to the last bit (both are the same exact rational, correctly
    rounded once). Refuses (MethodFailed) a scale of nought.
    """
    if spread == 0:
        raise MethodFailed(f'{METHOD_ID} (second route): every flow at every earlier origin was nought (W = 0), so '
                           f'no strength can be fitted.')
    fair_variance = Fraction(drawn * (size - drawn), size * (size - 1))
    strength = Fraction(evidence, size ** 2) / (fair_variance * Fraction(spread, size ** 4))
    return {low + place: float(strength * Fraction(value, size ** 2)) for place, value in enumerate(flow)}


def _vortex_scores_by_strength(evidence, spread, flow, size, drawn, low):
    """Route 2's own final arithmetic for the vortex: the strength kappa = G / (c S), G the evidence and S the
    scale in route 2's units, times each component of route 2's guarded flow, in floating point.

    evidence, spread: route 2's n E_v and n^2 W_v.  flow: route 2's guarded flow (n times route 1's, within
    rounding).  size: n.  drawn: k.  low: the barrel's lowest number.
    Returns a dict number -> float, equal to route 1's within rounding; a nought is always +0.0. Refuses
    (MethodFailed) a scale of nought.
    """
    if not spread > 0.0:
        raise MethodFailed(f'{METHOD_ID} (second route): no earlier origin gave a vortex flow (W_v = 0), so no '
                           f'strength can be fitted.')
    strength = evidence / (spread * drawn * (size - drawn) / (size * (size - 1)))
    scores = {}
    for place, value in enumerate(flow):
        score = strength * float(value)
        scores[low + place] = 0.0 if score == 0.0 else score
    return scores


def circulation_by_centred(selections, low, high, latest):
    """Route 2, the checking route of the two circulations, written apart from route 1, with the energy identity.

    selections, low, high, latest: as for circulation_by_counts.
    Returns (n E, n^2 W, n times the flow at the target, scores), the scores equal to route 1's to the last bit.
    Refuses (MethodFailed) the energy identity not holding exactly (4 n^2 (n E) = ||C_T||^2 - sum ||B_t||^2, less
    2 sum <B_(t-1), B_t> when the latest hand-on is left out), or W = 0.
    """
    drawn = _check_draws(selections, low, high)
    size = high - low + 1
    places = _places(selections, low)
    centred = _centred_draws(places, size, drawn)
    table = np.zeros((size, size), dtype=np.int64)
    evidence = 0
    spread = 0
    singles = 0                                             # sum of ||B_t||^2 (Python whole numbers)
    adjacent = 0                                            # sum of <B_(t-1), B_t>
    last = None
    for t in range(len(places)):
        if latest and t >= 1:
            table += _scaled_hand_on(centred[t - 1], centred[t])
        flow = [int(value) for value in table[places[t], :].sum(axis=0)]
        if t < len(places) - 1:
            evidence += sum(flow[j] for j in places[t + 1])
            spread += sum(value * value for value in flow)
        else:
            last = flow
        if not latest and t >= 1:
            table += _scaled_hand_on(centred[t - 1], centred[t])
        if t >= 1:
            older = int(centred[t - 1] @ centred[t - 1])
            newer = int(centred[t] @ centred[t])
            between = int(centred[t - 1] @ centred[t])
            singles += 2 * (older * newer - between * between)
            if t >= 2:
                adjacent += 2 * (int(centred[t - 2] @ centred[t - 1]) * between
                                 - int(centred[t - 2] @ centred[t]) * older)
    energy = sum(int(value) * int(value) for value in table.ravel())
    wanted = energy - singles if latest else energy - singles - 2 * adjacent
    if 4 * size * size * evidence != wanted:
        raise MethodFailed(f'{METHOD_ID} (second route): the energy identity does not hold (4 n^2 E = '
                           f'{4 * size * size * evidence}, the energies give {wanted}): a broken calculation, never a '
                           f'property of the draws.')
    return evidence, spread, last, _scores_by_fractions(evidence, spread, last, size, drawn, low)


def vortex_flow_by_centred(table, flow):
    """Route 2: the vortex's flow at one origin from the centred table C = n^2 R and its own flow a = n b, written
    apart from route 1: the plane by the singular value decomposition, the guards with C's rows and a's size.

    table: C (numpy int64, n by n).  flow: a (a numpy float array).
    Returns a numpy float array of n entries, n times route 1's within rounding.
    """
    size = len(flow)
    whole = float(np.sqrt(flow @ flow))
    if whole == 0.0:
        return np.zeros(size)
    left, values, _ = np.linalg.svd(table.astype(float))
    strongest = (float(values[0]) + float(values[1])) / 2
    next_strongest = (float(values[2]) + float(values[3])) / 2
    if strongest <= 0.0:
        return np.zeros(size)
    separation = (strongest - next_strongest) / strongest
    if separation <= SEPARATION:
        return np.zeros(size)
    weight = 1.0 if separation >= 2 * SEPARATION else (separation - SEPARATION) / SEPARATION
    plane = left[:, :2]
    vortex = weight * (plane @ (plane.T @ flow))
    _, label = np.unique(table, axis=0, return_inverse=True)   # equal rows of the table: one common value
    label = np.asarray(label).ravel()
    for group in range(int(label.max()) + 1):
        members = np.flatnonzero(label == group)
        if len(members) > 1:
            vortex[members] = vortex[members].sum() / len(members)
    vortex[np.abs(vortex) <= SNAP * whole] = 0.0
    return vortex


def moments_by_centred(vortex, following):
    """Route 2's own writing of the vortex's centred moments at one origin (section 2.4, E75-B03).

    vortex: the guarded flow (a numpy float array).  following: the places drawn next.
    Returns (the sum over the next draw of v(j) less the mean, the sum over all j of the squared differences from
    the mean), floats, equal to moments_by_counts' within rounding.
    """
    centre = vortex.sum() / len(vortex)
    return float((vortex[following] - centre).sum()), float(((vortex - centre) * (vortex - centre)).sum())


def vortex_by_centred(selections, low, high):
    """Route 2, the checking route of ARROW_VORTEX_V1, written apart from route 1.

    selections, low, high: as for vortex_by_counts.
    Returns (n E_v, n^2 W_v, n times the guarded flow at the target, scores), the scores equal to route 1's within
    rounding.
    Refuses (MethodFailed) W_v = 0.
    """
    drawn = _check_draws(selections, low, high)
    size = high - low + 1
    places = _places(selections, low)
    centred = _centred_draws(places, size, drawn)
    table = np.zeros((size, size), dtype=np.int64)
    evidence = 0.0
    spread = 0.0
    last = np.zeros(size)
    for t in range(len(places)):
        flow = table[places[t], :].sum(axis=0).astype(float)
        vortex = vortex_flow_by_centred(table, flow) if t >= 2 else np.zeros(size)
        if t < len(places) - 1:
            addition, square = moments_by_centred(vortex, places[t + 1])
            evidence += addition
            spread += square
        else:
            last = vortex
        if t >= 1:
            table += _scaled_hand_on(centred[t - 1], centred[t])
    return evidence, spread, last, _vortex_scores_by_strength(evidence, spread, last, size, drawn, low)


# ------------------------------------------------------------------------------------------------- the engine's
def scores_by_route_1(settings, selections, low, high):
    """The forecast route for a variant: its scores at the target, a dict number -> float.

    settings: the variant's line of VARIANTS.  selections, low, high: one barrel's earlier draws and range.
    """
    if settings.flow == VORTEX:
        return vortex_by_counts(selections, low, high)[3]
    return circulation_by_counts(selections, low, high, settings.latest_hand_on)[3]


def scores_by_route_2(settings, selections, low, high):
    """The checking route for a variant: its scores at the target, a dict number -> float.

    settings: the variant's line of VARIANTS.  selections, low, high: one barrel's earlier draws and range.
    """
    if settings.flow == VORTEX:
        return vortex_by_centred(selections, low, high)[3]
    return circulation_by_centred(selections, low, high, settings.latest_hand_on)[3]


def _config(task, view):
    """Check that a task is for this family and its view, and that the view is the one built for this task; return
    the variant's fixed settings.

    task: the frozen MethodTask the engine built, for example one with method_id 'E_75', variant_id
        'ARROW_CIRCULATION_V1', game_id 'POWERBALL', observation_view 'UNORDERED_SET', include_dates False.
    view: the permitted view the engine built with it: its game_id, method_id, variant_id, target and kind must be
        the task's, it holds no dates, and every draw in it is before the target.
    Returns the variant's line of VARIANTS, for example VariantSettings(minimum_earlier_draws=104,
        flow='CIRCULATION', latest_hand_on=False).
    Refuses (ValueError) a task for another method (for example 'E_075' instead of 'E_75'), an unknown variant, any
        view but the unordered one without dates, or a view that was not built for this task.
    """
    if task.method_id != METHOD_ID:
        raise ValueError(f'this module computes {METHOD_ID} only; the task is for {task.method_id!r}. The method ID '
                         f'is the family folder without its zero padding (folder E_075 is method E_75).')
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
    Refuses (ValueError, from _config) a task not this family's; MethodFailed when a barrel's evidence is empty.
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
    (route 2's MethodFailed is turned into ValueError, the only exception the engine catches from verify). It
    compares scores only; the two routes' sums and flows are compared in the tests.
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
            if abs(score - wanted[number]) > max(RELATIVE_TOLERANCE * abs(wanted[number]), ABSOLUTE_FLOOR):
                raise ValueError(f'{METHOD_ID} check: barrel {barrel.barrel_id} number {number}: {score!r} differs '
                                 f'from the second route\'s {wanted[number]!r}.')
        if record['probability'] != {'kind': 'NONE'}:
            raise ValueError(f'{METHOD_ID} check: barrel {barrel.barrel_id} has a probability vector; this family '
                             f'publishes none.')
