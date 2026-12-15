"""E_74: Avalanche Susceptibility, a sandpile on the ring of labels - the shared calculation of the family.

What this file is for
    It holds the whole calculation of the family. compute() turns the draws before a target into one score for
    every number of every barrel; verify() works the same scores out again by a second, differently written route
    and refuses the record if any differs by more than max(1e-9 relative, 1e-12).

    The science, for one barrel at one target (specification sections 2 and 3). The barrel's n numbers stand at n
    places round a ring in label order, the lowest beside the highest. Every place starts empty. Each earlier draw
    drops one grain on the place of each number drawn; then, while any place holds THRESHOLD (three) grains or more,
    it topples: it loses three, one to each neighbour and one lost. Toppling always ends, and by the Abelian
    property its result does not depend on the order of the topplings; every place then holds 0, 1 or 2. Before
    each draw, and at the target, every number has a probe: the count of topplings that one more grain at its place
    would cause. A place that is not full (2) topples nothing; at a full place the whole unbroken run of full places
    around it topples once each, so the probe is the run's length; if every place is full, or all but one are full
    and that one holds 1 (it is fed from both ends), the probe of every full place is n.

    The strength is fitted over every earlier draw s, from the probes a_s as draw s met them: with A_s their sum,
    Q_s the sum of their squares and B_s their sum over the numbers drawn at s, E = sum of (n B_s - k A_s) and
    W = sum of (n Q_s - A_s^2), both whole numbers (one Newton step from the fair law: G = E / n, V = c W / n,
    c = k (n - k) / (n (n - 1)), kappa = G / V). A number's score is kappa times its probe less the mean probe:
    E (n - 1) (n a - A) / (k (n - k) W), one whole number over another, correctly rounded to a float. Higher is
    better; either sign of strength is allowed; W = 0 (no earlier draw before which the probes differed) is refused,
    and cannot happen to a legal history of a real barrel with 104 earlier draws (section 7). No probability is
    returned, nothing is random, and nothing is floating point before the last division. An analogy only (the
    Abelian sandpile, Dhar 1999); nothing is claimed about a draw machine.

    Route 1 (compute) carries the heights one grain at a time, each relaxed at once with a stack of unstable places,
    takes the probes by the closed form above (no toppling) and keeps E and W as whole numbers. Route 2 (verify) is
    the definition written apart: it deposits each whole draw at once and relaxes by parallel sweeps, takes every
    probe by real toppling on a copy, keeps its own sums as exact fractions of the centred probes (G and V / c
    themselves), and at the target requires that the lifetime counts, stabilised in one piece, give the same
    heights. They share only THRESHOLD. It reads no file, uses no clock of the PC, no network and no randomness,
    and keeps nothing between calls.
Which part of the specification it carries out
    doc/Predictive_Randomness_E74_Method_Specification_v0_2.md (RAT-180): sections 2.1 (the sandpile), 2.2 (the
    probe), 2.4 (the law and the evidence), 3 (the calculation), 4, 5 (the routes, the tolerance) and 7 (the
    refusals).
Which of the project's own modules it uses
    E_074.variants              VARIANTS: each variant's fixed settings (its minimum history)
    _common.contract_forecast   MethodOutput, BarrelOutput, ScoredRanking: what compute() returns
    _common.game_profiles       get_profile: each game's barrels (lowest and highest number, how many are drawn)
    research.method_api         MethodFailed: raised when the evidence is empty (W = 0) or the routes' states differ
What uses it
    E_074/AVALANCHE_PROBE_V1/method.py; through it research/forecast_engine.compute_target; and
    tests/test_research_method_E_074.py.
"""

from __future__ import annotations

import math
from fractions import Fraction

from E_074.variants import VARIANTS
from _common.contract_forecast import BarrelOutput, MethodOutput, ScoredRanking
from _common.game_profiles import get_profile
from research.method_api import MethodFailed

# The family's ID as the engine gives it: the folder E_074 without its zero padding.
METHOD_ID = 'E_74'

# The one view the family accepts: the numbers of each draw as a set, without dates.
OBSERVATION_VIEW = 'UNORDERED_SET'

# A place with this many grains or more topples, giving one grain to each of its two neighbours and losing one
# (section 2.1): the idea as first written, fixed before any real draw was seen. A stable place holds 0, 1 or 2,
# and FULL (2) is the height at which one more grain makes a place topple.
THRESHOLD = 3
FULL = THRESHOLD - 1

# The fewest places a ring may have: a place needs two neighbours distinct from itself (section 3).
FEWEST_PLACES = 3

# verify()'s tolerance (section 5): a stored score passes if it is within max(RELATIVE_TOLERANCE * |wanted|,
# ABSOLUTE_FLOOR) of route 2's; the tolerance of E_13, E_35, E_37, E_40, E_72 and E_73, kept for uniformity,
# though the two routes are expected to agree to the last bit.
RELATIVE_TOLERANCE = 1e-9
ABSOLUTE_FLOOR = 1e-12


def _check_draws(selections, low, high):
    """Refuse draws the calculation cannot take (ValueError) and return k, the numbers drawn each time.

    selections: the barrel's earlier draws, oldest first, each a list of numbers, for example [[1], [6]].
    low, high: the barrel's lowest and highest number, for example 1, 20.
    Returns k, for example 1.
    Refuses a range of fewer than three numbers, no draw, draws of different sizes or of no number or of every
    number, a number outside low..high, or the same number twice in a draw. (The engine's reader refuses the
    malformed ones first; this is the core's own guard.)
    """
    if not (isinstance(low, int) and isinstance(high, int) and high - low + 1 >= FEWEST_PLACES):
        raise ValueError(f'{METHOD_ID}: the barrel range {low!r}..{high!r} is not a range of at least '
                         f'{FEWEST_PLACES} whole numbers; the ring needs every place to have two neighbours.')
    if not selections:
        raise ValueError(f'{METHOD_ID}: no earlier draw was given.')
    drawn = len(selections[0])
    for draw in selections:
        if (len(draw) != drawn or not drawn or drawn >= high - low + 1 or len(set(draw)) != drawn
                or any(not (isinstance(number, int) and low <= number <= high) for number in draw)):
            raise ValueError(f'{METHOD_ID}: the draw {sorted(draw)} is of another size, empty, of every number, or '
                             f'has a number twice or outside {low}..{high}.')
    return drawn


# ------------------------------------------------------------------------------------------------------- route 1
def relax_by_stack(heights):
    """Topple a ring until every place is stable, one unstable place at a time (route 1); changes heights in place.

    heights: a list of whole numbers, one a place, for example [2, 3, 0, 1, 0].
    Returns the number of topplings, for example 2: place 1 topples ([3, 0, 1, 1, 0]), then place 0 topples, and
    heights ends as [0, 1, 1, 1, 1].
    """
    size = len(heights)
    topplings = 0
    unstable = [place for place in range(size) if heights[place] >= THRESHOLD]
    while unstable:
        place = unstable.pop()
        while heights[place] >= THRESHOLD:
            heights[place] -= THRESHOLD
            topplings += 1
            for neighbour in ((place - 1) % size, (place + 1) % size):
                heights[neighbour] += 1
                if heights[neighbour] >= THRESHOLD:
                    unstable.append(neighbour)
    return topplings


def probes_by_runs(heights):
    """Every place's probe by the closed form of section 2.2, without toppling (route 1).

    heights: a stable ring, every height 0, 1 or 2, for example [2, 2, 0, 2, 0].
    Returns one whole number a place: 0 where the place is not full; otherwise the length of the unbroken run of
    full places that holds it; n for every full place when all places are full, or when all but one are full and
    that one holds 1. For example [2, 2, 0, 1, 0]; [2, 2, 2, 2, 1] gives [5, 5, 5, 5, 0].
    """
    size = len(heights)
    full = [height == FULL for height in heights]
    if all(full):
        return [size] * size
    probes = [0] * size
    # Begin just after a place that is not full, so that no run is cut in two by the join of the ring.
    edge = full.index(False)
    offset = 1
    while offset <= size:
        place = (edge + offset) % size
        if not full[place]:
            offset += 1
            continue
        length = 0
        while full[(place + length) % size]:
            length += 1
        whole_ring = length == size - 1 and heights[edge] == FULL - 1
        for step in range(length):
            probes[(place + step) % size] = size if whole_ring else length
        offset += length
    return probes


def evidence_by_grains(selections, size, drawn, offset):
    """Route 1's heights and its running whole-number sums E and W over the earlier draws.

    selections: the earlier draws, oldest first, each a list of numbers.  size: n.  drawn: k.
    offset: the barrel's lowest number (number low stands at place 0).
    Returns (heights after the last draw, the list of (E, W) after each draw), for example for the specification's
    answer E ([[0, 1], [0, 1], [1, 3], [2, 3]] on a ring of 5, offset 0): ([0, 1, 2, 2, 1],
    [(0, 0), (0, 0), (2, 24), (2, 24)]).
    """
    heights = [0] * size
    whole_sum = 0
    square_sum = 0
    running = []
    for draw in selections:
        probes = probes_by_runs(heights)
        probe_total = sum(probes)
        whole_sum += size * sum(probes[number - offset] for number in draw) - drawn * probe_total
        square_sum += size * sum(probe * probe for probe in probes) - probe_total * probe_total
        running.append((whole_sum, square_sum))
        for number in draw:                                 # one grain at a time, each relaxed at once
            heights[number - offset] += 1
            relax_by_stack(heights)
    return heights, running


def sandpile_by_grains(selections, low, high):
    """Route 1, the forecast route: every number's score at the target.

    selections: the barrel's earlier draws, oldest first.  low, high: the barrel's lowest and highest number.
    Returns (heights at the target, the list of (E, W) after each draw, the probes at the target, scores), scores a
    dict number -> float, for example for answer E: (..., ..., [0, 0, 2, 2, 0],
    {0: -0.2222222222222222, 1: -0.2222222222222222, 2: 0.3333333333333333, 3: 0.3333333333333333,
    4: -0.2222222222222222}).
    Refuses (MethodFailed) W = 0: no earlier draw before which the probes differed.
    """
    drawn = _check_draws(selections, low, high)
    size = high - low + 1
    heights, running = evidence_by_grains(selections, size, drawn, low)
    whole_sum, square_sum = running[-1]
    if square_sum == 0:
        raise MethodFailed(f'{METHOD_ID}: no earlier draw before which the probes differed (W = 0), so no strength '
                           f'can be fitted; impossible for a legal history of a real barrel with 104 earlier draws.')
    probes = probes_by_runs(heights)
    probe_total = sum(probes)
    denominator = drawn * (size - drawn) * square_sum
    # One whole number divided by another: Python rounds the quotient correctly, so the score is exact to the bit.
    scores = {low + place: whole_sum * (size - 1) * (size * probes[place] - probe_total) / denominator
              for place in range(size)}
    return heights, running, probes, scores


# ------------------------------------------------------------------------------------------------------- route 2
def relax_by_sweeps(heights):
    """Topple a copy of a ring by parallel sweeps until it is stable (route 2): in each sweep every place holding
    THRESHOLD or more topples once, all at the same time.

    heights: a list of whole numbers, one a place, for example [2, 3, 0, 1, 0]. It is not changed.
    Returns (the stable heights, the number of topplings), for example ([0, 1, 1, 1, 1], 2).
    """
    size = len(heights)
    current = list(heights)
    topplings = 0
    while True:
        unstable = [place for place in range(size) if current[place] >= THRESHOLD]
        if not unstable:
            return current, topplings
        for place in unstable:
            current[place] -= THRESHOLD
        for place in unstable:
            current[place - 1] += 1
            current[(place + 1) % size] += 1
        topplings += len(unstable)


def probes_by_toppling(heights):
    """Every place's probe by its definition (route 2): one more grain on a copy of the ring, toppled, counted.

    heights: a stable ring, for example [2, 2, 0, 2, 0].
    Returns one whole number a place, for example [2, 2, 0, 1, 0].
    """
    probes = []
    for place in range(len(heights)):
        probe = list(heights)
        probe[place] += 1
        probes.append(relax_by_sweeps(probe)[1])
    return probes


def _batch_state(counts):
    """The heights that the lifetime counts give when they are stabilised in one piece (route 2's check at the
    target; section 2.3: by the Abelian property they equal the heights carried draw by draw).

    counts: how many times each place's number has been drawn, for example [2, 3, 2, 2, 2].
    Returns the stable heights, for example [1, 2, 1, 1, 1].
    """
    return relax_by_sweeps(counts)[0]


def evidence_by_definition(selections, size, offset):
    """Route 2's heights and its running sums, as exact fractions of the centred probes, over the earlier draws.

    selections: the earlier draws, oldest first.  size: n.  offset: the barrel's lowest number.
    Returns (heights after the last draw, the list of (G, V / c) after each draw, both Fractions), where G sums the
    centred probes of the numbers drawn and V / c sums the squares of the centred probes over the barrel; for
    answer E: ([0, 1, 2, 2, 1], [(0, 0), (0, 0), (Fraction(2, 5), Fraction(24, 5)), (Fraction(2, 5), ...)]).
    Refuses (MethodFailed) the lifetime counts stabilised in one piece not giving the carried heights.
    """
    heights = [0] * size
    counts = [0] * size
    evidence = Fraction(0)
    spread = Fraction(0)
    running = []
    for draw in selections:
        probes = probes_by_toppling(heights)
        mean = Fraction(sum(probes), size)
        evidence += sum(probes[number - offset] - mean for number in draw)
        spread += sum((probe - mean) ** 2 for probe in probes)
        running.append((evidence, spread))
        deposited = list(heights)
        for number in draw:                                 # the whole draw at once
            deposited[number - offset] += 1
            counts[number - offset] += 1
        heights = relax_by_sweeps(deposited)[0]
    if _batch_state(counts) != heights:
        raise MethodFailed(f'{METHOD_ID}: the lifetime counts, stabilised in one piece, do not give the heights '
                           f'carried draw by draw (a broken calculation, never a property of the draws).')
    return heights, running


def sandpile_by_definition(selections, low, high):
    """Route 2, the checking route: every number's score at the target, worked out apart from route 1.

    selections: the barrel's earlier draws, oldest first.  low, high: the barrel's lowest and highest number.
    Returns (heights at the target, the list of (G, V / c) after each draw, the probes at the target, scores),
    scores a dict number -> float, equal to route 1's (for answer E, {0: -0.2222222222222222, ...}).
    Refuses (MethodFailed) V = 0, or the batch check failing.
    """
    drawn = _check_draws(selections, low, high)
    size = high - low + 1
    heights, running = evidence_by_definition(selections, size, low)
    evidence, spread = running[-1]
    if spread == 0:
        raise MethodFailed(f'{METHOD_ID} (second route): no earlier draw before which the probes differed '
                           f'(V = 0), so no strength can be fitted.')
    strength = evidence / (Fraction(drawn * (size - drawn), size * (size - 1)) * spread)
    probes = probes_by_toppling(heights)
    mean = Fraction(sum(probes), size)
    scores = {low + place: float(strength * (probes[place] - mean)) for place in range(size)}
    return heights, running, probes, scores


# ------------------------------------------------------------------------------------------------- the engine's
def _config(task, view):
    """Check that a task is for this family and its view, and that the view is the one built for this task; return
    the variant's fixed settings.

    task: the frozen MethodTask the engine built, for example one with method_id 'E_74', variant_id
        'AVALANCHE_PROBE_V1', game_id 'POWERBALL', observation_view 'UNORDERED_SET', include_dates False.
    view: the permitted view the engine built with it: its game_id, method_id, variant_id, target and kind must be
        the task's, it holds no dates, and every draw in it is before the target.
    Returns the variant's line of VARIANTS, for example VariantSettings(minimum_earlier_draws=104).
    Refuses (ValueError) a task for another method (for example 'E_074' instead of 'E_74'), an unknown variant, any
        view but the unordered one without dates, or a view that was not built for this task.
    """
    if task.method_id != METHOD_ID:
        raise ValueError(f'this module computes {METHOD_ID} only; the task is for {task.method_id!r}. The method ID '
                         f'is the family folder without its zero padding (folder E_074 is method E_74).')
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
        _, _, _, scores = sandpile_by_grains(_barrel_draws(rows, barrel.barrel_id), barrel.low, barrel.high)
        barrels[barrel.barrel_id] = BarrelOutput(ranking=ScoredRanking(scores), probability=None)
    return MethodOutput(barrels=barrels)


def verify(task, view, forecast, diagnostic) -> None:
    """Check the forecast record against route 2, number by number, within max(1e-9 relative, 1e-12).

    task, view: as for compute().  forecast: the record the engine built.  diagnostic: always None.
    Returns None when the record is right. Raises ValueError, naming the barrel and what differs, when it is not
    (route 2's MethodFailed is turned into ValueError, the only exception the engine catches from verify). It
    compares scores only; the two routes' heights, sums and scores are compared exactly in the tests.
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
            _, _, _, wanted = sandpile_by_definition(_barrel_draws(rows, barrel.barrel_id), barrel.low, barrel.high)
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
