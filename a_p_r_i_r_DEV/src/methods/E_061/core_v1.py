"""E_61: Guided-Particle Circulation on the ring of the numbers - the family's shared calculation.

What this file is for
    It holds the family's whole calculation, with the frozen cosine table and the band of the shared helper
    _shared/wave_fit_v1.py. compute() turns the draws before a target into one score for every number of every
    barrel of the game; verify() works the same scores out again by a second, differently written route and
    refuses the forecast record if anything differs. Each variant's method.py passes its task here; the variant's
    fixed settings are looked up in variants.py by the task's variant ID.

    The science, for one barrel at one target (specification sections 2 and 3). The numbers of a barrel are put
    round a ring in their own order, the highest next to the lowest (the hypothesis: that the printed numbers mean
    something to the machine). A wave with h crests travels round the ring, turning by a fixed step a draw in one
    direction or the other; numbers under a crest are favoured. The first-order evidence for a wave is the size of
    Z: the places of every earlier draw's numbers, turned back by the draw's lag, added as unit arrows. The search
    tries every signed step of the band (both directions of travel) and h = 1 (or 1 to 3), and keeps the greatest
    |Z|^2, ties to the smallest step, then the fewest crests, then the forward direction. A number's score is the
    fitted wave at its place, an exact fraction handed to the engine as one correctly rounded float. Higher is
    better. No probability is returned and nothing is random. Inspired by de Broglie-Bohm's guided particles; a
    phenomenological travelling wave, not a simulation of quantum trajectories and no evidence of one. Unlike every
    other built method it is not blind to the numbers' values, on purpose: renaming the numbers changes it.

    The division of work is the template's: the engine builds the permitted view (the draws before the target, and
    nothing else), reads the ranking, the tie order, TOP and WORST out of these scores (research/readout.read_out),
    and stores and scores the forecast. This file reads no file, uses no clock, no network and no randomness, and
    keeps nothing between calls.

Which part of the specification it carries out
    doc/Predictive_Randomness_E61_Method_Specification_v0_2.md (RAT-123): sections 3 (the calculation), 4 (the
    prefix, the contract), 5 (the second route) and 7 (the refusals). Built from the method template (RAT-102).

Which of the project's own modules it uses
    E_061.variants              VARIANTS: each variant's fixed settings
    _shared.wave_fit_v1         COSINE (the frozen table, SHA-256 pinned there) and lowest_step (the band)
    _common.contract_forecast   MethodOutput, BarrelOutput, ScoredRanking: what compute() returns
    _common.game_profiles       get_profile: each game's barrels (lowest and highest number, how many are drawn)

What uses it
    E_061/<variant>/method.py of every variant of the family; and, through them,
    research/forecast_engine.compute_target, which calls compute() and then verify() for one target.
"""
from __future__ import annotations

from fractions import Fraction
from operator import itemgetter, mul

from E_061.variants import VARIANTS
from _shared.wave_fit_v1 import COSINE, lowest_step
from _common.contract_forecast import BarrelOutput, MethodOutput, ScoredRanking
from _common.game_profiles import get_profile

# The family's ID as the engine gives it in every task: the folder E_061 without its zero padding.
METHOD_ID = 'E_61'
# The one view of the earlier draws the family accepts: the numbers of each draw as a set, without dates. It equals
# "observation_view" in every VARIANT.json of the family.
OBSERVATION_VIEW = 'UNORDERED_SET'
STEPS = 512                # the ring and the table have 512 steps; step j of the table is the angle pi * j / 256
QUARTER = 128              # a quarter turn: c[(x - 128) mod 512] is the sine of the angle of x
NYQUIST = 256              # the half turn: +256 and -256 are one step, counted once (as +256)
UNIT = 10 ** 18            # one table entry times another: 10^6 * 10^6 a ball


def _config(task, view):
    """Check that a task is for this family and its view, and that the view is the one built for this task;
    return the variant's fixed settings.

    task: the frozen MethodTask the engine built (research/forecast_engine.make_task), for example one with
        method_id 'E_61', variant_id 'DBB_LABEL_RING_K1_V1', game_id 'POWERBALL', observation_view 'UNORDERED_SET',
        include_dates False.
    view: the permitted view the engine built with it (research/reader.permitted_view): its game_id, method_id,
        variant_id, target and kind must be the task's, it holds no dates, and every draw in it is before the target.
    Returns the variant's line of VARIANTS, for example VariantSettings(crests=1, minimum_earlier_draws=104).
    Refuses (ValueError) a task for another method (for example method_id 'E_061' instead of 'E_61'), an unknown
        variant, any view but the unordered one without dates, or a view that was not built for this task.
    """
    if task.method_id != METHOD_ID:
        raise ValueError(f'this module computes {METHOD_ID} only; the task is for {task.method_id!r}. The method ID '
                         f'is the family folder without its zero padding (folder E_061 is method E_61).')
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


def place(number, low, high):
    """The number's place on the ring of 512 steps (section 3, step 1): the nearest step to 512 (j - low) / n.

    number: a number of the barrel, for example 6.  low, high: the barrel's range, for example 1, 20.
    Returns a whole number from 0 to 511, for example 128 for 6 in 1..20, 0 for the lowest number.
    """
    size = high - low + 1
    return (2 * STEPS * (number - low) + size) // (2 * size) % STEPS


def _check_arguments(selections, low, high, crests):
    """Refuse arguments the calculation cannot take (ValueError), and return k, the numbers drawn each time.

    selections: the draws, oldest first, for example [[1], [6]].  low, high: the barrel's range.
    crests: the greatest number of crests H, 1 to 3.
    Refuses an empty range, crests outside 1..3, no draw at all, draws of different sizes or of no number, a draw
    with a number outside low..high or the same number twice, and a history too short for any step (T below 4:
    the band's lowest step would pass 255).
    """
    if not (isinstance(low, int) and isinstance(high, int) and low <= high):
        raise ValueError(f'{METHOD_ID}: the barrel range {low!r}..{high!r} is not a range of whole numbers.')
    if crests not in (1, 2, 3):
        raise ValueError(f'{METHOD_ID}: the greatest number of crests {crests!r} must be 1, 2 or 3.')
    if len(selections) < 4:
        raise ValueError(f'{METHOD_ID}: {len(selections)} earlier draws are too few for any step of the band.')
    drawn = len(selections[0])
    for draw in selections:
        if (len(draw) != drawn or not drawn or len(set(draw)) != len(draw)
                or any(not (low <= number <= high) for number in draw)):
            raise ValueError(f'{METHOD_ID}: the draw {sorted(draw)} is of another size, empty, or has a number twice '
                             f'or outside {low}..{high}.')
    return drawn


def _better(new, old):
    """True if the candidate `new` beats `old` (section 3, step 4): the greater power; at equal power the smaller
    |m|, then the fewer crests h, then the positive m before the negative.

    new, old: (power, signed step m, crests h); old may be None (nothing chosen yet).
    """
    if old is None:
        return True
    if new[0] != old[0]:
        return new[0] > old[0]
    return (abs(new[1]), new[2], new[1] < 0) < (abs(old[1]), old[2], old[1] < 0)


def _scores(low, high, crests, zc, zs, count, drawn):
    """The fitted wave at every number's place (section 3, step 5), as exact fractions.

    low, high: the barrel's range.  crests: the chosen h.  zc, zs: the chosen Z's real and imaginary parts.
    count: T, the earlier draws.  drawn: k, the numbers drawn each time.
    Returns {number: Fraction}, for example {1: Fraction(1), 6: Fraction(0), ...} for answer Q.
    """
    denominator = count * drawn * UNIT
    scores = {}
    for number in range(low, high + 1):
        turned = crests * place(number, low, high)
        scores[number] = Fraction(zc * COSINE[turned % STEPS] + zs * COSINE[(turned - QUARTER) % STEPS], denominator)
    return scores


def ring_wave_scores(selections, low, high, crests):
    """The first route (specification section 5): number by number. For each |m| of the band, each number's sums of
    the time cosines and sines over its own lags; then, for each h, combined with the number's place; the negative
    step from the same sums (its time sine changes sign).

    selections: the barrel's earlier draws D_1 .. D_T, oldest first, each a list of k numbers.
    low, high: the barrel's lowest and highest number, for example 1, 20.
    crests: the variant's greatest number of crests H, 1 or 3.
    Returns ((h, signed m), {number: Fraction}), the choice and every number's score, for example, for the ball
    going 1, 6, 11, 16 in turn for 104 draws (answer Q), ((1, 128), {1: Fraction(1), 6: Fraction(0),
    11: Fraction(-1), 16: Fraction(0), 2: Fraction(118691, 125000), ...}).
    Refuses (ValueError, from _check_arguments) arguments the calculation cannot take.
    """
    drawn = _check_arguments(selections, low, high, crests)
    count = len(selections)
    lags = {}                                                  # number -> its lags, 1 for the newest draw
    for lag in range(1, count + 1):
        for number in selections[count - lag]:
            lags.setdefault(number, []).append(lag)
    pickers = {number: (itemgetter(*held) if len(held) > 1 else (lambda row, only=held[0]: (row[only],)))
               for number, held in lags.items()}
    places = {number: place(number, low, high) for number in lags}
    best = None
    for step in range(lowest_step(count), NYQUIST + 1):
        time_cos = [COSINE[(step * lag) % STEPS] for lag in range(count + 1)]
        time_sin = [COSINE[(step * lag - QUARTER) % STEPS] for lag in range(count + 1)]
        sums = {number: (sum(pick(time_cos)), sum(pick(time_sin))) for number, pick in pickers.items()}
        for h in range(1, crests + 1):
            forward_c = forward_s = backward_c = backward_s = 0
            for number, (p, s) in sums.items():
                c = COSINE[(h * places[number]) % STEPS]
                q = COSINE[(h * places[number] - QUARTER) % STEPS]
                forward_c += c * p - q * s
                forward_s += c * s + q * p
                backward_c += c * p + q * s
                backward_s += q * p - c * s
            candidates = [(step, forward_c, forward_s)]
            if step != NYQUIST:
                candidates.append((-step, backward_c, backward_s))
            for signed, zc, zs in candidates:
                new = (zc * zc + zs * zs, signed, h)
                if _better(new, best and best[:3]):
                    best = new + (zc, zs)
    _, signed, h, zc, zs = best
    return (h, signed), _scores(low, high, h, zc, zs, count, drawn)


def ring_wave_scores_by_draws(selections, low, high, crests):
    """The second route (specification section 5), written differently from the first: draw by draw. For each h,
    each draw's sums of its numbers' place cosines and sines; then, for every signed step of the band taken
    straight from the table (a negative step as its own index, mod 512), each draw's sums turned by its lag and
    added; the choice made with the same rule over every (h, signed step).

    Arguments and result as ring_wave_scores, with which it must agree exactly, choice and scores.
    """
    drawn = _check_arguments(selections, low, high, crests)
    count = len(selections)
    first = lowest_step(count)
    signed_steps = [m for m in range(first, NYQUIST + 1)] + [-m for m in range(first, NYQUIST)]
    by_crests = {}                                             # h -> each draw's place sums, by lag
    for h in range(1, crests + 1):
        draw_c, draw_s = [0] * count, [0] * count              # index 0 is lag 1, the newest draw
        for lag in range(1, count + 1):
            for number in selections[count - lag]:
                turned = h * place(number, low, high)
                draw_c[lag - 1] += COSINE[turned % STEPS]
                draw_s[lag - 1] += COSINE[(turned - QUARTER) % STEPS]
        by_crests[h] = (draw_c, draw_s)
    best = None                                                # the rule is a strict order: any visiting order
    for signed in signed_steps:                                # gives the same choice
        t_c = [COSINE[(signed * lag) % STEPS] for lag in range(1, count + 1)]
        t_s = [COSINE[(signed * lag - QUARTER) % STEPS] for lag in range(1, count + 1)]
        for h, (draw_c, draw_s) in by_crests.items():
            zc = sum(map(mul, draw_c, t_c)) - sum(map(mul, draw_s, t_s))
            zs = sum(map(mul, draw_c, t_s)) + sum(map(mul, draw_s, t_c))
            new = (zc * zc + zs * zs, signed, h)
            if _better(new, best and best[:3]):
                best = new + (zc, zs)
    _, signed, h, zc, zs = best
    return (h, signed), _scores(low, high, h, zc, zs, count, drawn)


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
    the Powerball going 1, 6, 11, 16 in turn (answer Q):
        MethodOutput(barrels={..., 'POWERBALL': BarrelOutput(ranking=ScoredRanking({1: 1.0, 2: 0.949528, ...}))})
    With fewer earlier draws than the variant's minimum (104) it returns MethodOutput(barrels={}), which the engine
    records as NO_FORECAST with the reason INSUFFICIENT_HISTORY. It never raises MethodFailed: the band is never
    empty with 104 earlier draws.
    Refuses (ValueError, from _config) a task that is not this family's, or a view not built for it.
    """
    settings = _config(task, view)
    rows = view.simple_rows()
    if not _has_enough_history(rows, settings):
        return MethodOutput(barrels={})
    barrels = {}
    for barrel in get_profile(task.game_id).barrels:
        _, scores = ring_wave_scores(_barrel_draws(rows, barrel.barrel_id), barrel.low, barrel.high,
                                     settings.crests)
        barrels[barrel.barrel_id] = BarrelOutput(ranking=ScoredRanking(
            {number: float(score) for number, score in scores.items()}))
    return MethodOutput(barrels=barrels)


def verify(task, view, forecast, diagnostic) -> None:
    """Check the forecast record the engine assembled from compute()'s output against the second route.

    task, view: as for compute().  forecast: the record the engine built (research/readout.method_facing_record),
        for example {'record_status': 'PREDICTION_AVAILABLE', 'barrels': {'MAIN': {'scores': [0.12, ...],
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
        _, second = ring_wave_scores_by_draws(_barrel_draws(rows, barrel.barrel_id), barrel.low, barrel.high,
                                              settings.crests)
        wanted = [float(second[number]) for number in range(barrel.low, barrel.high + 1)]
        found = record['scores']
        if any(type(score) is not float for score in found) or found != wanted:
            raise ValueError(f'{METHOD_ID} check: the scores of barrel {barrel.barrel_id} differ from the second '
                             f'route\'s.')
        if record['probability'] != {'kind': 'NONE'}:
            raise ValueError(f'{METHOD_ID} check: barrel {barrel.barrel_id} has a probability vector, but this '
                             f'family publishes none.')
