"""E_40: Nonlinear Phase and Periodicity Maps, as pulse-coupled clocks - the shared calculation of the family.

What this file is for
    It holds the whole calculation of the family. compute() turns the draws before a target into one score for
    every number of every barrel; verify() works the same scores out again by a second, differently written route
    and refuses the record if any differs by more than max(1e-9 relative, 1e-12).

    The science, for one barrel at one target (specification sections 2 and 3). Every number carries a clock: a
    phase on a dial of TURN = 2^20 whole steps, 0 the top and HALF the bottom. All clocks start at 0. At each draw,
    every change is worked from the phases as the draw met them: an undrawn clock is tugged toward the drawn clocks
    by tug * (the sum of the triangle wave of their phase differences) / k, rounded to the nearest whole step (an
    exact half toward nought); a drawn clock keeps part of its distance from 0, the shorter way round (rounded toward
    nought; a clock exactly at HALF counts as -HALF); then every clock ticks on by the same rate. Nothing depends on
    the numbers' labels. The readout of draw t is the cosine and the sine of each clock as draw t meets it, each less
    its mean over the barrel. For each setting of the variant's grid the forward evidence is the pair G (the readout
    summed over the numbers drawn) and the 2 by 2 matrix V (c times the sums of x^2, xy, y^2 over the barrel,
    c = k (n - k) / (n (n - 1))), summed over the history. A setting whose V cannot be inverted safely is passed over;
    among the rest the greatest z^2 = G . V^-1 G is chosen, values within TIE_BAND of it tied and settled by the
    grid's order. A number's score is kx * x + ky * y at the target, with (kx, ky) = V^-1 G: the estimated log-weight
    (the favoured position on the dial and its strength are both learned). Higher is better. No probability is
    returned, nothing is random. Inspired by pulse-coupled oscillators (fireflies; Mirollo and Strogatz; Kuramoto);
    an analogy, not a claim about any draw machine. The clocks fall into step under fair draws when the tug is
    strong: that is the model, never evidence.

    The clocks are exact: whole numbers moved by whole-number rules, so their state is the same by both routes and on
    every PC. Only the readout uses floating point, and it feeds nothing back.

    Route 1 (compute) moves every setting's clocks at once as numpy whole-number arrays (the triangle wave by its
    closed form, the rounding on magnitudes with the sign restored) and makes its choice with numpy. Route 2 (verify)
    is the definition written apart: one setting and one clock at a time in Python's own whole numbers, the triangle
    wave by its three cases, the rounding by quotient and remainder, the sums by math.fsum, its own 2 by 2 solution
    and its own choice. They share only the constants and the grid. It reads no file, uses no clock of the PC, no
    network and no randomness, and keeps nothing between calls.
Which part of the specification it carries out
    doc/Predictive_Randomness_E40_Method_Specification_v0_2.md (RAT-178): sections 2.1 (the clocks), 2.3 (the law
    and the evidence), 2.5 (whole numbers), 3 (the calculation), 4, 5 (the routes, the tolerance) and 7 (the
    refusals).
Which of the project's own modules it uses
    E_040.variants              VARIANTS: each variant's fixed settings (its tugs and its reset)
    _common.contract_forecast   MethodOutput, BarrelOutput, ScoredRanking: what compute() returns
    _common.game_profiles       get_profile: each game's barrels (lowest and highest number, how many are drawn)
    research.method_api         MethodFailed: raised when no setting can be fitted, or a value is not finite
What uses it
    E_040/<variant>/method.py of the three variants; through them research/forecast_engine.compute_target; and
    tests/test_research_method_E_040.py.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

import numpy

from E_040.variants import VARIANTS
from _common.contract_forecast import BarrelOutput, MethodOutput, ScoredRanking
from _common.game_profiles import get_profile
from research.method_api import MethodFailed

# The family's ID as the engine gives it: the folder E_040 without its zero padding.
METHOD_ID = 'E_40'

# The one view the family accepts: the numbers of each draw as a set, without dates.
OBSERVATION_VIEW = 'UNORDERED_SET'

# The dial (section 3): whole steps in one turn of a clock, a quarter and a half of it.
TURN = 1 << 20
QUARTER = TURN // 4
HALF = TURN // 2

# The periods searched (section 3, step 1), as p / q times the barrel's mean wait n / k, in the grid's order.
PERIODS = ((1, 2), (1, 1), (2, 1))

# The choice (section 3, step 6): z^2 values within this relative distance of the greatest are tied, and the first
# of them in the grid's order is chosen.
TIE_BAND = 1e-9

# A setting is passed over (section 3, step 6) when trace(V) <= TRACE_FLOOR or det(V) <= SHAPE_FLOOR * (trace/2)^2:
# its V cannot be inverted safely (for example every clock at 0 or at half a turn: answer F). Safeguards, not
# guarantees (section 2.5).
TRACE_FLOOR = 1e-12
SHAPE_FLOOR = 1e-9

# verify()'s tolerance: |found - wanted| <= max(RELATIVE_TOLERANCE * |wanted|, ABSOLUTE_FLOOR) (section 5).
RELATIVE_TOLERANCE = 1e-9
ABSOLUTE_FLOOR = 1e-12


@dataclass(frozen=True)
class GridPoint:
    """One setting of the clocks (section 3, step 1).

    period: (p, q), the clock's period as p / q times the barrel's mean wait n / k, for example (1, 1).
    tug: (a, b), the tug a / b, for example (1, 8); (0, 1) for no tug.
    reset: (rn, rd), the share of a drawn clock's distance from 0 taken away: (1, 2) the half reset, (1, 1) the
        identical reset.
    label: how the setting is named in messages, for example 'tug 1/8 period 1/2 reset 1/2'.
    """
    period: tuple
    tug: tuple
    reset: tuple
    label: str


def grid_of(settings):
    """The variant's grid, in its declared order (section 3, step 1); the order settles ties.

    settings: the variant's line of VARIANTS.
    Returns a tuple of GridPoint: for each tug of the variant in turn, the periods 1/2, 1 and 2 in turn; for
    example the own clock's first is GridPoint((1, 2), (0, 1), (1, 2), 'tug 0/1 period 1/2 reset 1/2').
    """
    return tuple(GridPoint(period, tug, settings.reset,
                           f'tug {tug[0]}/{tug[1]} period {period[0]}/{period[1]} reset {settings.reset[0]}/'
                           f'{settings.reset[1]}')
                 for tug in settings.tugs for period in PERIODS)


def rate_of(size, drawn, period):
    """The whole steps a clock ticks on a draw (section 3, step 1): TURN * k * q / (n * p), rounded half up.

    size: n, the barrel's count of numbers.  drawn: k, how many are drawn each time.  period: (p, q).
    Returns, for example, 209715 for Powerball's main barrel (35, 7) at period (1, 1); 52429 for its ball barrel.
    """
    p, q = period
    return (2 * TURN * drawn * q + size * p) // (2 * size * p)


def triangle(difference):
    """The triangle wave of a phase difference, the definition's three cases (section 3, step 3).

    difference: a whole number from 0 to TURN - 1.
    Returns the difference itself up to a quarter turn, HALF - difference up to three quarters, and difference -
    TURN beyond: for example triangle(10) == 10, triangle(HALF) == 0, triangle(TURN - 1) == -1.
    """
    if difference <= QUARTER:
        return difference
    if difference < 3 * QUARTER:
        return HALF - difference
    return difference - TURN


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


def _usable(trace, determinant):
    """True when a setting's V can be inverted safely (section 3, step 6)."""
    return trace > TRACE_FLOOR and determinant > SHAPE_FLOOR * (trace / 2) * (trace / 2)


# ---------------------------------------------------------------------------------------------------------------
# Route 1 (compute): every setting at once, numpy whole-number arrays.
# ---------------------------------------------------------------------------------------------------------------

def _choose_arrays(evidence, variance, grid):
    """Route 1's fit and choice (section 3, step 6).

    evidence: numpy array (settings, 2) of G.  variance: numpy array (settings, 2, 2) of V.  grid: for messages.
    Returns (index, kx, ky): the first setting, in the grid's order, whose V is usable and whose z^2 lies within
    TIE_BAND of the greatest usable z^2, and its V^-1 G.
    Refuses (MethodFailed) a figure that is not finite, or no usable setting.
    """
    if not (numpy.all(numpy.isfinite(evidence)) and numpy.all(numpy.isfinite(variance))):
        raise MethodFailed(f'{METHOD_ID}: a figure of the evidence is not finite.')
    a, b, d = variance[:, 0, 0], variance[:, 0, 1], variance[:, 1, 1]
    trace = a + d
    determinant = a * d - b * b
    usable = (trace > TRACE_FLOOR) & (determinant > SHAPE_FLOOR * (trace / 2) ** 2)
    if not usable.any():
        raise MethodFailed(f'{METHOD_ID}: none of the {len(grid)} settings has a V that can be inverted (the clocks '
                           f'stood only at 0 or at half a turn, or did not move).')
    safe = numpy.where(usable, determinant, 1.0)
    kx = (d * evidence[:, 0] - b * evidence[:, 1]) / safe
    ky = (a * evidence[:, 1] - b * evidence[:, 0]) / safe
    strength_squared = numpy.where(usable, kx * evidence[:, 0] + ky * evidence[:, 1], -1.0)
    best = strength_squared.max()
    index = int(numpy.argmax(usable & (strength_squared >= best * (1 - TIE_BAND))))
    return index, float(kx[index]), float(ky[index])


def states_by_arrays(selections, low, high, settings):
    """Route 1's clocks and evidence (section 3, steps 2 to 5): every setting of the grid at once.

    selections: the barrel's earlier draws, oldest first (each a list of numbers).  low, high: the barrel's range.
    settings: the variant's line of VARIANTS.
    Returns (phase, evidence, variance): phase, a numpy whole-number array (settings, n) of the clocks as the target
    meets them, place 0 the number `low`; evidence (settings, 2) of G; variance (settings, 2, 2) of V.
    Refuses (ValueError) draws it cannot take.
    """
    drawn = _check_draws(selections, low, high)
    size = high - low + 1
    grid = grid_of(settings)
    rates = numpy.array([rate_of(size, drawn, point.period) for point in grid], dtype=numpy.int64)[:, None]
    pulls = numpy.array([point.tug[0] for point in grid], dtype=numpy.int64)[:, None]
    divisors = numpy.array([point.tug[1] * drawn for point in grid], dtype=numpy.int64)[:, None]
    taken, whole = settings.reset
    constant = _variance_constant(size, drawn)
    phase = numpy.zeros((len(grid), size), dtype=numpy.int64)
    evidence = numpy.zeros((len(grid), 2))
    variance = numpy.zeros((len(grid), 2, 2))
    for draw in selections:
        places = numpy.array(draw, dtype=numpy.int64) - low
        angle = phase * (2 * math.pi / TURN)
        x = numpy.cos(angle)
        y = numpy.sin(angle)
        x -= x.mean(axis=1, keepdims=True)
        y -= y.mean(axis=1, keepdims=True)
        evidence[:, 0] += x[:, places].sum(axis=1)
        evidence[:, 1] += y[:, places].sum(axis=1)
        variance[:, 0, 0] += constant * (x * x).sum(axis=1)
        variance[:, 0, 1] += constant * (x * y).sum(axis=1)
        variance[:, 1, 1] += constant * (y * y).sum(axis=1)
        difference = (phase[:, None, places] - phase[:, :, None]) % TURN          # (settings, n, k): drawn - each
        wave = QUARTER - numpy.abs((difference + QUARTER) % TURN - HALF)
        pull = pulls * wave.sum(axis=2)
        step = (2 * numpy.abs(pull) + divisors - 1) // (2 * divisors)          # nearest; a half toward nought
        moved = phase + numpy.sign(pull) * step
        centred = phase[:, places]
        centred = numpy.where(centred >= HALF, centred - TURN, centred)
        moved[:, places] = numpy.sign(centred) * ((numpy.abs(centred) * (whole - taken)) // whole)
        phase = (moved + rates) % TURN
    variance[:, 1, 0] = variance[:, 0, 1]
    return phase, evidence, variance


def clocks_by_arrays(selections, low, high, settings):
    """Route 1 (section 5): the clocks of every setting at once (states_by_arrays), route 1's own choice, the scores.

    Arguments as states_by_arrays.
    Returns (states, index, (kx, ky), scores): states, a list (one a setting, in the grid's order) of the n clocks'
    whole-number phases as the target meets them, place 0 the number `low`; index, the chosen setting; its V^-1 G;
    scores, {number: float}.
    Refuses (ValueError) draws it cannot take; MethodFailed when no setting can be fitted or a value is not finite.
    """
    phase, evidence, variance = states_by_arrays(selections, low, high, settings)
    index, kx, ky = _choose_arrays(evidence, variance, grid_of(settings))
    values, where = numpy.unique(phase[index], return_inverse=True)         # one cosine for each distinct phase
    x = numpy.cos(values * (2 * math.pi / TURN))[where]
    y = numpy.sin(values * (2 * math.pi / TURN))[where]
    x = x - x.mean()
    y = y - y.mean()
    readout = kx * x + ky * y
    if not numpy.all(numpy.isfinite(readout)):
        raise MethodFailed(f'{METHOD_ID}: a score for numbers {low} to {high} is not finite.')
    scores = {low + place: float(value) for place, value in enumerate(readout)}
    return [row.tolist() for row in phase], index, (kx, ky), scores


# ---------------------------------------------------------------------------------------------------------------
# Route 2 (verify): the definition, one setting and one clock at a time, Python's own whole numbers.
# ---------------------------------------------------------------------------------------------------------------

def _tug(pull, divisor):
    """pull / divisor rounded to the nearest whole number, an exact half toward nought (section 3, step 3).

    pull: a whole number of either sign.  divisor: a whole number above 0.
    Returns, for example, _tug(3, 2) == 1, _tug(-3, 2) == -1, _tug(5, 2) == 2, _tug(7, 4) == 2, _tug(-7, 4) == -2.
    """
    quotient, remainder = divmod(abs(pull), divisor)
    if 2 * remainder > divisor:
        quotient += 1
    return quotient if pull >= 0 else -quotient


def _reset(phase, taken, whole):
    """A drawn clock's new place (section 3, step 3): the part of its distance from 0 that is kept, the shorter way
    round, rounded toward nought; a clock exactly at HALF counts as -HALF.

    phase: 0..TURN - 1.  taken, whole: the reset (rn, rd).
    Returns a whole number of either sign, for example _reset(209715, 1, 2) == 104857, _reset(629145, 1, 2) ==
    -209715, _reset(HALF, 1, 2) == -QUARTER, and 0 whenever taken == whole.
    """
    centred = phase if phase < HALF else phase - TURN
    kept = (abs(centred) * (whole - taken)) // whole
    return kept if centred >= 0 else -kept


def states_by_definition(selections, low, high, point):
    """The n clocks of one setting, moved by every earlier draw (section 3, steps 2 and 3), one clock at a time.

    selections, low, high: as for clocks_by_definition.  point: one GridPoint.
    Returns the list of every clock's phase as each draw meets it: T + 1 lists of n whole numbers (the last is the
    target's), for example [[0, 0, ...], [209715, 209715, ...], ...].
    """
    size = high - low + 1
    drawn = len(selections[0])
    rate = rate_of(size, drawn, point.period)
    pull_by, divide_by = point.tug
    taken, whole = point.reset
    phase = [0] * size
    history = [list(phase)]
    for draw in selections:
        chosen = {number - low for number in draw}
        moved = []
        for place in range(size):
            if place in chosen:
                moved.append(_reset(phase[place], taken, whole))
            else:
                total = 0
                for source in chosen:
                    total += triangle((phase[source] - phase[place]) % TURN)
                moved.append(phase[place] + _tug(pull_by * total, divide_by * drawn))
        phase = [(value + rate) % TURN for value in moved]
        history.append(list(phase))
    return history


def _centred_readout(phases):
    """The cosine and the sine of each phase, each less its mean (section 3, step 4), by math.fsum."""
    size = len(phases)
    x = [math.cos(2 * math.pi * value / TURN) for value in phases]
    y = [math.sin(2 * math.pi * value / TURN) for value in phases]
    mean_x, mean_y = math.fsum(x) / size, math.fsum(y) / size
    return [value - mean_x for value in x], [value - mean_y for value in y]


def _choose_plain(fits):
    """Route 2's choice (section 3, step 6), written apart from route 1's.

    fits: one entry a setting, in the grid's order: None for a setting passed over, else (z^2, kx, ky).
    Returns the index of the first setting whose z^2 lies within TIE_BAND of the greatest, for example 2.
    Refuses (MethodFailed) when every setting was passed over.
    """
    usable = [fit[0] for fit in fits if fit is not None]
    if not usable:
        raise MethodFailed(f'{METHOD_ID} (second route): none of the {len(fits)} settings has a V that can be '
                           f'inverted.')
    top = max(usable)
    for position, fit in enumerate(fits):
        if fit is not None and fit[0] >= top * (1 - TIE_BAND):
            return position
    raise MethodFailed(f'{METHOD_ID} (second route): no setting reached the greatest z^2 (a value is not finite).')


def clocks_by_definition(selections, low, high, settings):
    """Route 2 (section 5): the definition, written apart from route 1.

    Arguments and return as clocks_by_arrays: (states, index, (kx, ky), scores), states being every setting's
    clocks as the target meets them.
    Refuses (ValueError) draws it cannot take; MethodFailed when no setting can be fitted or a value is not finite.
    """
    drawn = _check_draws(selections, low, high)
    size = high - low + 1
    constant = _variance_constant(size, drawn)
    grid = grid_of(settings)
    finals, fits = [], []
    for point in grid:
        history = states_by_definition(selections, low, high, point)
        g_x = g_y = v_xx = v_xy = v_yy = 0.0
        for step, draw in enumerate(selections):
            x, y = _centred_readout(history[step])
            g_x += math.fsum(x[number - low] for number in draw)
            g_y += math.fsum(y[number - low] for number in draw)
            v_xx += constant * math.fsum(value * value for value in x)
            v_xy += constant * math.fsum(a * b for a, b in zip(x, y))
            v_yy += constant * math.fsum(value * value for value in y)
        finals.append(history[-1])
        if not all(math.isfinite(value) for value in (g_x, g_y, v_xx, v_xy, v_yy)):
            raise MethodFailed(f'{METHOD_ID} (second route): a figure of the evidence is not finite.')
        trace, determinant = v_xx + v_yy, v_xx * v_yy - v_xy * v_xy
        if not _usable(trace, determinant):
            fits.append(None)
            continue
        kx = (v_yy * g_x - v_xy * g_y) / determinant
        ky = (v_xx * g_y - v_xy * g_x) / determinant
        fits.append((kx * g_x + ky * g_y, kx, ky))
    index = _choose_plain(fits)
    _, kx, ky = fits[index]
    x, y = _centred_readout(finals[index])
    scores = {low + place: kx * x[place] + ky * y[place] for place in range(size)}
    if not all(math.isfinite(score) for score in scores.values()):
        raise MethodFailed(f'{METHOD_ID} (second route): a score for numbers {low} to {high} is not finite.')
    return finals, index, (kx, ky), scores


# ---------------------------------------------------------------------------------------------------------------
# The engine's entry points.
# ---------------------------------------------------------------------------------------------------------------

def _config(task, view):
    """Check that a task is for this family and its view, and that the view is the one built for this task; return
    the variant's fixed settings.

    task: the frozen MethodTask the engine built, for example one with method_id 'E_40', variant_id
        'PCO_COUPLED_HALF_RESET_V1', game_id 'POWERBALL', observation_view 'UNORDERED_SET', include_dates False.
    view: the permitted view the engine built with it: its game_id, method_id, variant_id, target and kind must be
        the task's, it holds no dates, and every draw in it is before the target.
    Returns the variant's line of VARIANTS, for example VariantSettings(tugs=((1, 8), (1, 4), (1, 2)),
        reset=(1, 2), minimum_earlier_draws=104).
    Refuses (ValueError) a task for another method (for example 'E_040' instead of 'E_40'), an unknown variant, any
        view but the unordered one without dates, or a view that was not built for this task.
    """
    if task.method_id != METHOD_ID:
        raise ValueError(f'this module computes {METHOD_ID} only; the task is for {task.method_id!r}. The method ID '
                         f'is the family folder without its zero padding (folder E_040 is method E_40).')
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
    Refuses (ValueError, from _config) a task not this family's; MethodFailed when a barrel has no setting that can
    be fitted or a value is not finite.
    """
    settings = _config(task, view)
    rows = view.simple_rows()
    if len(rows) < settings.minimum_earlier_draws:
        return MethodOutput(barrels={})
    barrels = {}
    for barrel in get_profile(task.game_id).barrels:
        _, _, _, scores = clocks_by_arrays(_barrel_draws(rows, barrel.barrel_id), barrel.low, barrel.high, settings)
        barrels[barrel.barrel_id] = BarrelOutput(ranking=ScoredRanking(scores), probability=None)
    return MethodOutput(barrels=barrels)


def verify(task, view, forecast, diagnostic) -> None:
    """Check the forecast record against route 2, number by number, within max(1e-9 relative, 1e-12).

    task, view: as for compute().  forecast: the record the engine built.  diagnostic: always None.
    Returns None when the record is right. Raises ValueError, naming the barrel and what differs, when it is not
    (route 2's MethodFailed is turned into ValueError, the only exception the engine catches from verify). It
    compares scores only; the two routes' states and choices are compared in the tests.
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
            _, _, _, wanted = clocks_by_definition(_barrel_draws(rows, barrel.barrel_id), barrel.low, barrel.high,
                                                   settings)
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
