"""E_73: Outcome-Conditioned Pilot-Wave Path-Memory Field - the shared calculation of the family.

What this file is for
    It holds the whole calculation of the family. compute() turns the draws before a target into one score for
    every number of every barrel; verify() works the same scores out again by a second, differently written route
    and refuses the record if any differs by more than max(1e-9 relative, 1e-12).

    The science, for one barrel at one target (specification sections 2 and 3). The numbers of the barrel sit round
    a ring in their own order, the highest next to the lowest: number j at the angle x_j = 2 pi (j - low) / n. Every
    drawn number leaves a ripple made of the modes m (cos m (x_j - x_i)); a ripple keeps rho of its size a draw and
    each mode turns by alpha m^2 a draw, the same way for its two halves (a free wave on the ring, spreading both
    ways). The field as draw t meets it holds the ripples of the draws before t only. Its readout f_t is its real
    part (AMPLITUDE) or its squared size less its mean over the barrel (INTENSITY). For each setting of the
    variant's grid the forward evidence is G = sum over t = 2..T of the readout at the numbers drawn at t, and
    V = sum of c * (sum over the barrel of f_t^2), c = k (n - k) / (n (n - 1)). A setting with V <= FIELD_FLOOR is
    rounding only and is passed over; among the rest the greatest G^2 / V is chosen, values within TIE_BAND of it
    tied and settled by the grid's order. A number's score is (G / V) * f_(T+1)(j): the estimated log-weight,
    sign included. Higher is better. No probability is returned, nothing is random. Walking-droplet ("path memory")
    inspired; an analogy, not a claim about any draw machine. Unlike most built methods it is not blind to the
    numbers' values, on purpose (as E_61): renaming the numbers changes it.

    Route 1 (compute) works in mode space: two complex amplitudes a grid point and mode, moved on a draw at a time.
    Route 2 (verify) works in position space: the field's n complex values, moved on by an explicit n by n matrix.
    They share only the grid, the places and the choice rule. It reads no file, uses no clock, no network and no
    randomness, and keeps nothing between calls.
Which part of the specification it carries out
    doc/Predictive_Randomness_E73_Method_Specification_v0_2.md (RAT-177): sections 2.1 to 2.3 (the field, the
    forms, the evidence), 3 (the calculation), 4, 5 (the routes, the tolerance) and 7 (the refusals).
Which of the project's own modules it uses
    E_073.variants              VARIANTS, STANDING, WAVE, AMPLITUDE, INTENSITY: each variant's fixed settings
    _common.contract_forecast   MethodOutput, BarrelOutput, ScoredRanking: what compute() returns
    _common.game_profiles       get_profile: each game's barrels (lowest and highest number, how many are drawn)
    research.method_api         MethodFailed: raised when no setting has a field, or a value is not finite
What uses it
    E_073/<variant>/method.py of the three variants; through them research/forecast_engine.compute_target; and
    tests/test_research_method_E_073.py.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

import numpy

from E_073.variants import AMPLITUDE, INTENSITY, STANDING, VARIANTS, WAVE
from _common.contract_forecast import BarrelOutput, MethodOutput, ScoredRanking
from _common.game_profiles import get_profile
from research.method_api import MethodFailed

# The family's ID as the engine gives it: the folder E_073 without its zero padding.
METHOD_ID = 'E_73'

# The one view the family accepts: the numbers of each draw as a set, without dates.
OBSERVATION_VIEW = 'UNORDERED_SET'

# The modes a ripple is made of (section 3, step 2): a standing variant searches one of them at a time, a wave
# variant uses all three together. Three modes make a ripple about a seventh of the ring wide on every barrel.
MODES = (1, 2, 3)

# The memories M searched (rho = 1 - 1/M), a factor of four apart.
MEMORIES = (4, 16, 64)

# The revival times R searched by a wave variant (alpha = 2 pi / R), after "no spreading" (alpha = 0): the whole
# numbers 2^a and 3 * 2^a up to twice the longest memory.
REVIVAL_TIMES = (2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64, 96, 128)

# The choice (section 3, step 6): z^2 values within this relative distance of the greatest are tied, and the first
# of them in the grid's order is chosen.
TIE_BAND = 1e-9

# A grid point whose V is at most this holds a field of rounding only and is passed over (section 3, step 6): a
# real field gives V of order 1 a draw or more; a deposit that cancels in the mathematics leaves V of about 1e-24.
FIELD_FLOOR = 1e-12

# verify()'s tolerance: |found - wanted| <= max(RELATIVE_TOLERANCE * |wanted|, ABSOLUTE_FLOOR) (section 5).
RELATIVE_TOLERANCE = 1e-9
ABSOLUTE_FLOOR = 1e-12


@dataclass(frozen=True)
class GridPoint:
    """One setting of the field (section 3, step 2).

    modes: the modes of the ripple, for example (2,) for a standing variant or (1, 2, 3) for a wave variant.
    alpha: the turn of mode m is alpha m^2 a draw; 0 for no spreading, else 2 pi / R.
    rho: the share of a ripple kept a draw, 1 - 1/M.
    label: how the setting is named in messages, for example 'h2 M16' or 'R8 M4' ('R-' for no spreading).
    """
    modes: tuple
    alpha: float
    rho: float
    label: str


def grid_of(settings):
    """The variant's grid, in its declared order (section 3, step 2); the order settles ties.

    settings: the variant's line of VARIANTS.
    Returns a tuple of GridPoint: for STANDING, h = 1 with M = 4, 16, 64, then h = 2 likewise, then h = 3 (9
    points; for example the first is GridPoint((1,), 0.0, 0.75, 'h1 M4')); for WAVE, no spreading then each revival
    time, each with M = 4, 16, 64 (42 points; the first is GridPoint((1, 2, 3), 0.0, 0.75, 'R- M4')).
    Refuses (ValueError) a form it does not know.
    """
    if settings.form == STANDING:
        return tuple(GridPoint((mode,), 0.0, 1 - 1 / memory, f'h{mode} M{memory}')
                     for mode in MODES for memory in MEMORIES)
    if settings.form == WAVE:
        spreads = [(0.0, 'R-')] + [(2 * math.pi / revival, f'R{revival}') for revival in REVIVAL_TIMES]
        return tuple(GridPoint(MODES, alpha, 1 - 1 / memory, f'{name} M{memory}')
                     for alpha, name in spreads for memory in MEMORIES)
    raise ValueError(f'{METHOD_ID}: the form {settings.form!r} is neither {STANDING} nor {WAVE}.')


def _check_draws(selections, low, high):
    """Refuse draws the calculation cannot take (ValueError) and return k, the numbers drawn each time.

    selections: the barrel's earlier draws, oldest first, each a list of numbers, for example [[1], [6]].
    low, high: the barrel's lowest and highest number, for example 1, 20.
    Refuses an empty range, no draw, draws of different sizes or of no number, a number outside low..high or the
    same number twice in a draw. (The engine's reader refuses all of these first; this is the core's own guard.)
    """
    if not (isinstance(low, int) and isinstance(high, int) and low < high):
        raise ValueError(f'{METHOD_ID}: the barrel range {low!r}..{high!r} is not a range of whole numbers.')
    if not selections:
        raise ValueError(f'{METHOD_ID}: no earlier draw was given.')
    drawn = len(selections[0])
    for draw in selections:
        if (len(draw) != drawn or not drawn or drawn >= high - low + 1 or len(set(draw)) != drawn
                or any(not (low <= number <= high) for number in draw)):
            raise ValueError(f'{METHOD_ID}: the draw {sorted(draw)} is of another size, empty, or has a number '
                             f'twice or outside {low}..{high}.')
    return drawn


def _variance_constant(size, drawn):
    """c = k (n - k) / (n (n - 1)): the fair variance factor of a sum over k of n numbers drawn without
    replacement (section 2.3). For example 7 * 28 / (35 * 34) = 0.16470588... for Powerball's main barrel."""
    return drawn * (size - drawn) / (size * (size - 1))


def _choose(evidence, variance, grid):
    """The choice of section 3, step 6, the same rule for both routes.

    evidence, variance: G and V of every grid point, in the grid's order (numpy arrays of floats).
    grid: the variant's grid (for the message only).
    Returns (index, strength): the first grid point, in the grid's order, whose V is above FIELD_FLOOR and whose
    G^2 / V is within TIE_BAND of the greatest such value, and its G / V. For example (0, 0.678294573643...).
    Refuses (MethodFailed) when no grid point has V above FIELD_FLOOR (the earlier draws left no field), or when a
    figure is not finite.
    """
    if not (numpy.all(numpy.isfinite(evidence)) and numpy.all(numpy.isfinite(variance))):
        raise MethodFailed(f'{METHOD_ID}: a figure of the evidence is not finite.')
    usable = variance > FIELD_FLOOR
    if not usable.any():
        raise MethodFailed(f'{METHOD_ID}: no field to fit: every one of the {len(grid)} settings has V at most '
                           f'{FIELD_FLOOR:g} (the earlier draws deposited nothing but rounding).')
    strength_squared = numpy.where(usable, evidence ** 2 / numpy.where(usable, variance, 1.0), -1.0)
    best = strength_squared.max()
    index = int(numpy.argmax(usable & (strength_squared >= best * (1 - TIE_BAND))))
    return index, float(evidence[index] / variance[index])


def _scores_of(readout, strength, low):
    """{number: float score} from the chosen setting's readout at the target (section 3, step 7).

    readout: a numpy array, f_(T+1) at each place 0..n-1.  strength: G / V.  low: the barrel's lowest number.
    Returns, for example, {1: 2.0348837209302326, 2: 1.9352894226928..., ...}.
    Refuses (MethodFailed) a score that is not finite.
    """
    scores = {low + place: float(strength * value) for place, value in enumerate(readout)}
    if not all(math.isfinite(score) for score in scores.values()):
        raise MethodFailed(f'{METHOD_ID}: a score for numbers {low} to {low + len(readout) - 1} is not finite.')
    return scores


def scores_by_modes(selections, low, high, settings):
    """Route 1 (section 5): mode space.

    For each draw the mode sums B_m = sum over its numbers of exp(-i m x_i). For each grid point and mode two complex
    amplitudes are moved on a draw at a time: p <- rho exp(-i alpha m^2) (p + B_m), r <- rho exp(+i alpha m^2)
    (r + B_m); the field at place j is sum over m of (p exp(i m x_j) + conj(r) exp(-i m x_j)) / 2. For an AMPLITUDE
    readout g_t and the sum of f_t^2 come from the amplitudes alone (g_t = sum over m of Re((p + r)/2 conj(B_m)),
    sum over j of f^2 = (n/2) sum over m of |(p + r)/2|^2); for an INTENSITY readout the field is evaluated at the n
    places.

    selections: the barrel's earlier draws D_1 .. D_T, oldest first.  low, high: the barrel's range.
    settings: the variant's line of VARIANTS.
    Returns (index, strength, scores): the chosen grid point's index, G / V, and {number: float score}; for example
    for the Powerball ball drawn as 1 at each of 104 draws (answer A) and the standing variant,
    (0, 0.6782945736..., {1: 2.0348837209..., 2: 1.9352894226..., ..., 11: -2.0348837209..., ...}).
    Refuses (ValueError) draws it cannot take; (MethodFailed) no field, or a value not finite.
    """
    drawn = _check_draws(selections, low, high)
    grid, size = grid_of(settings), high - low + 1
    constant = _variance_constant(size, drawn)
    modes = numpy.array(MODES)
    angles = 2 * numpy.pi * numpy.arange(size) / size
    waves = numpy.exp(1j * numpy.outer(angles, modes))                       # waves[j, m] = exp(i m x_j)
    weights = numpy.array([[1.0 if mode in point.modes else 0.0 for mode in MODES] for point in grid])
    alphas = numpy.array([point.alpha for point in grid])[:, None]
    rhos = numpy.array([point.rho for point in grid])[:, None]
    turn_back = rhos * numpy.exp(-1j * alphas * modes * modes)               # for p
    turn_forward = rhos * numpy.exp(1j * alphas * modes * modes)             # for r
    deposits = numpy.array([waves[[number - low for number in draw]].conj().sum(axis=0) for draw in selections])
    forward = numpy.zeros((len(grid), len(MODES)), complex)
    backward = numpy.zeros((len(grid), len(MODES)), complex)
    evidence, variance = numpy.zeros(len(grid)), numpy.zeros(len(grid))

    def field_at_places():
        """The field's n values for every grid point: (p exp(i m x) + conj(r) exp(-i m x)) / 2, summed over m."""
        return ((weights * forward) @ waves.T + (weights * backward.conj()) @ waves.conj().T) / 2

    def intensity():
        """|psi|^2 less its mean over the barrel, for every grid point."""
        values = field_at_places()
        squared = values.real ** 2 + values.imag ** 2
        return squared - squared.mean(axis=1, keepdims=True)

    for step, deposit in enumerate(deposits):
        if step:                                                             # draw t = step + 1 >= 2 meets the field
            if settings.readout == INTENSITY:
                readout = intensity()
                evidence += readout[:, [number - low for number in selections[step]]].sum(axis=1)
                variance += constant * (readout * readout).sum(axis=1)
            else:
                half = weights * (forward + backward) / 2
                evidence += (half * deposit.conj()).real.sum(axis=1)
                variance += constant * size / 2 * (half.real ** 2 + half.imag ** 2).sum(axis=1)
        forward = turn_back * (forward + deposit)
        backward = turn_forward * (backward + deposit)
    index, strength = _choose(evidence, variance, grid)
    if settings.readout == INTENSITY:
        final = intensity()[index]
    else:
        final = ((weights[index] * (forward[index] + backward[index]) / 2) @ waves.T).real
    return index, strength, _scores_of(final, strength, low)


def scores_by_places(selections, low, high, settings):
    """Route 2 (section 5): position space, written differently from route 1.

    The field is held as its n complex values. A draw's deposit is the bump b(d) = sum over m of cos(2 pi m d / n)
    laid at each drawn number (d the distance from it in places); the field is moved on a draw by one n by n matrix
    whose entry for places j and i is (2 rho / n) * sum over m of cos(2 pi m (j - i) / n) exp(-i alpha m^2). The
    readout, g_t and v_t are read from the n values themselves.

    Arguments, result and refusals as scores_by_modes, with which it must agree within the tolerance.
    """
    drawn = _check_draws(selections, low, high)
    grid, size = grid_of(settings), high - low + 1
    constant = _variance_constant(size, drawn)
    distances = (numpy.arange(size)[:, None] - numpy.arange(size)[None, :]) % size     # (j - i) mod n
    bumps, steps = [], []
    for point in grid:
        bump = numpy.zeros(size)
        step = numpy.zeros(size, complex)
        for mode in point.modes:
            cosine = numpy.array([math.cos(2 * math.pi * ((mode * distance) % size) / size)
                                  for distance in range(size)])
            bump += cosine
            step += 2 * cosine * complex(math.cos(point.alpha * mode * mode), -math.sin(point.alpha * mode * mode))
        bumps.append(bump[distances])
        steps.append(point.rho / size * step[distances])
    bumps, steps = numpy.array(bumps), numpy.array(steps)
    field = numpy.zeros((len(grid), size), complex)
    evidence, variance = numpy.zeros(len(grid)), numpy.zeros(len(grid))

    def read(values):
        """The readout at the n places, for every grid point."""
        if settings.readout == AMPLITUDE:
            return values.real
        squared = (values * values.conj()).real
        return squared - squared.sum(axis=1, keepdims=True) / size

    for step, draw in enumerate(selections):
        places = [number - low for number in draw]
        if step:
            readout = read(field)
            for place in places:
                evidence += readout[:, place]
            variance += constant * numpy.einsum('gj,gj->g', readout, readout)
        landed = bumps[:, :, places].sum(axis=2)
        field = numpy.einsum('gji,gi->gj', steps, field + landed)
    index, strength = _choose(evidence, variance, grid)
    return index, strength, _scores_of(read(field)[index], strength, low)


def _config(task, view):
    """Check that a task is for this family and its view, and that the view is the one built for this task; return
    the variant's fixed settings.

    task: the frozen MethodTask the engine built, for example one with method_id 'E_73', variant_id
        'DBB_PATH_MEMORY_STANDING_V1', game_id 'POWERBALL', observation_view 'UNORDERED_SET', include_dates False.
    view: the permitted view the engine built with it: its game_id, method_id, variant_id, target and kind must be
        the task's, it holds no dates, and every draw in it is before the target.
    Returns the variant's line of VARIANTS, for example VariantSettings(form='STANDING', readout='AMPLITUDE',
        minimum_earlier_draws=104).
    Refuses (ValueError) a task for another method (for example 'E_073' instead of 'E_73'), an unknown variant, any
        view but the unordered one without dates, or a view that was not built for this task.
    """
    if task.method_id != METHOD_ID:
        raise ValueError(f'this module computes {METHOD_ID} only; the task is for {task.method_id!r}. The method ID '
                         f'is the family folder without its zero padding (folder E_073 is method E_73).')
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
    Refuses (ValueError, from _config) a task not this family's; MethodFailed when a barrel has no field to fit or a
    value is not finite.
    """
    settings = _config(task, view)
    rows = view.simple_rows()
    if len(rows) < settings.minimum_earlier_draws:
        return MethodOutput(barrels={})
    barrels = {}
    for barrel in get_profile(task.game_id).barrels:
        _, _, scores = scores_by_modes(_barrel_draws(rows, barrel.barrel_id), barrel.low, barrel.high, settings)
        barrels[barrel.barrel_id] = BarrelOutput(ranking=ScoredRanking(scores), probability=None)
    return MethodOutput(barrels=barrels)


def verify(task, view, forecast, diagnostic) -> None:
    """Check the forecast record against route 2, number by number, within max(1e-9 relative, 1e-12).

    task, view: as for compute().  forecast: the record the engine built.  diagnostic: always None.
    Returns None when the record is right. Raises ValueError, naming the barrel and what differs, when it is not
    (route 2's MethodFailed is turned into ValueError, the only exception the engine catches from verify). It
    compares scores only; the two routes' choices are compared in the tests.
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
            _, _, wanted = scores_by_places(_barrel_draws(rows, barrel.barrel_id), barrel.low, barrel.high, settings)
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
