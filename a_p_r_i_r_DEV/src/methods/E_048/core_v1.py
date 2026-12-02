"""E_48: Cross-Mapping of Potentially Connected Processes (the internal form) - the family's shared calculation.

What this file is for
    It holds the family's whole calculation. compute() turns the draws before a target into one score for every
    number of every barrel of the game; verify() works the same scores out again by a second, differently written
    route and refuses the forecast record if anything differs. Each variant's method.py passes its task here; the
    variant's fixed settings are looked up in variants.py by the task's variant ID.

    The science, for one barrel at one target (specification section 3.3): a cross-mapping-inspired exact
    pattern-conditional forecast inside one barrel. Each number j's own pattern at a library position s
    (E .. T - 1, its successor D_(s+1) known) is its E answers "drawn or not" at D_s, D_(s-1), ..., D_(s-E+1),
    absences included. The positions where j's pattern equals its present pattern are j's neighbours: M_j of them,
    of which A_j(i) have i in the successor. B(i) is how many library successors hold i, out of N = T - E. Each
    source j adds to every other number i the term (A_j(i) N - M_j B(i)) / (N (M_j + c)): i's excess rate after
    j's present pattern over its base rate, shrunk toward nought by c = 52 pretend occasions. A number's score is
    the sum over every other number. Nothing of the same draw is read; no causality is claimed. Exact fractions,
    each score handed to the engine as one correctly rounded float. Higher is better; scores may be below nought
    and are no probabilities. Nothing is random.

    The division of work is the template's: the engine builds the permitted view (the draws before the target, and
    nothing else), reads the ranking, the tie order, TOP and WORST out of these scores (research/readout.read_out),
    and stores and scores the forecast. This file reads no file, uses no clock, no network and no randomness, and
    keeps nothing between calls.

Which part of the specification it carries out
    doc/Predictive_Randomness_E46_E48_Method_Specification_v0_2.md (RAT-131): sections 1.2 and 1.3 (the
    contract, the refusals) and 3.3 to 3.5 (the calculation, the second route). Built from the method template
    (RAT-102).

Which of the project's own modules it uses
    E_048.variants              VARIANTS: each variant's fixed settings
    _common.contract_forecast   MethodOutput, BarrelOutput, ScoredRanking: what compute() returns
    _common.game_profiles       get_profile: each game's barrels (lowest and highest number, how many are drawn)

What uses it
    E_048/<variant>/method.py of every variant of the family; and, through them,
    research/forecast_engine.compute_target, which calls compute() and then verify() for one target.
"""
from __future__ import annotations

from fractions import Fraction
from math import lcm

from E_048.variants import VARIANTS
from _common.contract_forecast import BarrelOutput, MethodOutput, ScoredRanking
from _common.game_profiles import get_profile

# The family's ID as the engine gives it in every task: the folder E_048 without its zero padding.
METHOD_ID = 'E_48'
# The one view of the earlier draws the family accepts: the numbers of each draw as a set, without dates. It equals
# "observation_view" in every VARIANT.json of the family.
OBSERVATION_VIEW = 'UNORDERED_SET'


def _config(task, view):
    """Check that a task is for this family and its view, and that the view is the one built for this task;
    return the variant's fixed settings.

    task: the frozen MethodTask the engine built (research/forecast_engine.make_task), for example one with
        method_id 'E_48', variant_id 'XMAP_E2_C52_V1', game_id 'POWERBALL', observation_view 'UNORDERED_SET',
        include_dates False.
    view: the permitted view the engine built with it (research/reader.permitted_view): its game_id, method_id,
        variant_id, target and kind must be the task's, it holds no dates, and every draw in it is before the target.
    Returns the variant's line of VARIANTS, for example VariantSettings(pattern_draws=2, prior=52,
        minimum_earlier_draws=52).
    Refuses (ValueError) a task for another method (for example method_id 'E_048' instead of 'E_48'), an unknown
        variant, any view but the unordered one without dates, or a view that was not built for this task.
    """
    if task.method_id != METHOD_ID:
        raise ValueError(f'this module computes {METHOD_ID} only; the task is for {task.method_id!r}. The method ID '
                         f'is the family folder without its zero padding (folder E_048 is method E_48).')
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


def _check_arguments(selections, low, high, pattern_draws, prior):
    """Refuse arguments the calculation cannot take (ValueError): a range that is not whole numbers, a pattern of
    fewer than one draw, a prior strength below 1, or a draw holding a number outside low..high or the same number
    twice.

    selections: the draws, oldest first, for example [[1, 2], [3]].  low, high: the barrel's range, for example 1, 35.
    pattern_draws: E, the draws in a number's pattern, for example 2.  prior: the prior strength c, for example 52.
    """
    if not (isinstance(low, int) and isinstance(high, int) and low <= high):
        raise ValueError(f'{METHOD_ID}: the barrel range {low!r}..{high!r} is not a range of whole numbers.')
    if not (isinstance(pattern_draws, int) and pattern_draws >= 1 and isinstance(prior, int) and prior >= 1):
        raise ValueError(f'{METHOD_ID}: the pattern length {pattern_draws!r} and prior strength {prior!r} must be '
                         f'whole numbers from 1.')
    for draw in selections:
        if len(set(draw)) != len(draw) or any(not (low <= number <= high) for number in draw):
            raise ValueError(f'{METHOD_ID}: the draw {sorted(draw)} has a number twice or outside {low}..{high}.')


def cross_map_scores(selections, low, high, pattern_draws, prior):
    """The first route (specification section 3.3): for each source number j, its list of library positions whose
    pattern equals its present pattern, then the successors of each; one Fraction for each term.

    selections: the barrel's earlier draws D_1 .. D_T, oldest first, each a list of numbers, for example
        [[1, 2], [3, 4], [1, 2], [3, 5], [1, 6], [3, 4], [1, 2]] (the specification's answer A).
    low, high: the barrel's lowest and highest number, for example 1, 8.
    pattern_draws: E, how many draws a number's pattern spans (its newest E answers "drawn or not"), for example 2.
    prior: the prior strength c, in pretend occasions at the base rate, for example 52 (2 in answer A).
    Returns {number: Fraction} for every number of low..high, for example for answer A with prior 2
        {1: Fraction(-31, 50), 2: Fraction(-31, 75), 3: Fraction(31, 50), 4: Fraction(-1, 150),
         5: Fraction(137, 150), 6: Fraction(-34, 75), 7: Fraction(0), 8: Fraction(0)}.
    A library of no position (T <= E) gives every number 0. Refuses (ValueError, from _check_arguments) arguments
    the calculation cannot take.
    """
    _check_arguments(selections, low, high, pattern_draws, prior)
    sets = [frozenset(draw) for draw in selections]
    count, lags = len(sets), pattern_draws
    numbers = range(low, high + 1)
    scores = {number: Fraction(0) for number in numbers}
    positions = count - lags                              # N: the library is s = E .. T - 1, numbered from 1
    if positions < 1:
        return scores
    library = range(lags, count)
    base = {number: sum(1 for s in library if number in sets[s]) for number in numbers}    # B(i); sets[s] = D_(s+1)
    for source in numbers:
        present = tuple(source in sets[count - 1 - lag] for lag in range(lags))
        matching = [s for s in library if tuple(source in sets[s - 1 - lag] for lag in range(lags)) == present]
        seen = len(matching)                              # M_j
        follows = {number: 0 for number in numbers}       # A_j(i)
        for s in matching:
            for number in sets[s]:
                follows[number] += 1
        for number in numbers:
            if number != source:
                scores[number] += Fraction(follows[number] * positions - seen * base[number],
                                           positions * (seen + prior))
    return scores


def _bits(mask):
    """The bit positions set in a whole number, lowest first, for example [0, 2] for 5."""
    found = []
    while mask:
        lowest = mask & -mask
        found.append(lowest.bit_length() - 1)
        mask ^= lowest
    return found


def cross_map_scores_by_masks(selections, low, high, pattern_draws, prior):
    """The second route (specification section 3.5), written differently from the first: the draws as bit masks;
    for each library position one whole number marking every number whose pattern there equals its present pattern
    (lag by lag the bits where the two draws agree, ANDed over the lags); follow counts gathered position by
    position into a table by bit; base counts by a separate sweep; every score put over one common denominator (the
    least common multiple of the terms' denominators) and divided once at the end.

    Arguments and result as cross_map_scores, with which it must agree exactly.
    """
    _check_arguments(selections, low, high, pattern_draws, prior)
    width = high - low + 1
    everything = (1 << width) - 1
    masks = [sum(1 << (number - low) for number in draw) for draw in selections]
    count, lags = len(masks), pattern_draws
    positions = count - lags
    if positions < 1:
        return {low + bit: Fraction(0) for bit in range(width)}
    present = [masks[count - 1 - lag] for lag in range(lags)]
    seen = [0] * width
    follows = [[0] * width for _ in range(width)]
    for s in range(lags, count):
        agree = everything
        for lag in range(lags):
            agree &= everything ^ (masks[s - 1 - lag] ^ present[lag])
        successors = _bits(masks[s])
        for bit in _bits(agree):
            seen[bit] += 1
            row = follows[bit]
            for other in successors:
                row[other] += 1
    base = [0] * width
    for mask in masks[lags:]:
        for bit in _bits(mask):
            base[bit] += 1
    common = lcm(*(positions * (seen[bit] + prior) for bit in range(width)))
    numerators = [0] * width
    for bit in range(width):
        scale = common // (positions * (seen[bit] + prior))
        row = follows[bit]
        for other in range(width):
            if other != bit:
                numerators[other] += (row[other] * positions - seen[bit] * base[other]) * scale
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
    the specification's generic fixture at 52 earlier draws and the E = 2 variant (answer D):
        MethodOutput(barrels={'MAIN': BarrelOutput(ranking=ScoredRanking({1: -1.1022..., ..., 15: 2.7820..., ...})),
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
        scores = cross_map_scores(_barrel_draws(rows, barrel.barrel_id), barrel.low, barrel.high,
                                  settings.pattern_draws, settings.prior)
        barrels[barrel.barrel_id] = BarrelOutput(ranking=ScoredRanking(
            {number: float(score) for number, score in scores.items()}))
    return MethodOutput(barrels=barrels)


def verify(task, view, forecast, diagnostic) -> None:
    """Check the forecast record the engine assembled from compute()'s output against the second route.

    task, view: as for compute().  forecast: the record the engine built (research/readout.method_facing_record),
        for example {'record_status': 'PREDICTION_AVAILABLE', 'barrels': {'MAIN': {'scores': [-1.10, ...],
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
        second = cross_map_scores_by_masks(_barrel_draws(rows, barrel.barrel_id), barrel.low, barrel.high,
                                           settings.pattern_draws, settings.prior)
        wanted = [float(second[number]) for number in range(barrel.low, barrel.high + 1)]
        found = record['scores']
        if any(type(score) is not float for score in found) or found != wanted:
            raise ValueError(f'{METHOD_ID} check: the scores of barrel {barrel.barrel_id} differ from the second '
                             f'route\'s.')
        if record['probability'] != {'kind': 'NONE'}:
            raise ValueError(f'{METHOD_ID} check: barrel {barrel.barrel_id} has a probability vector, but this '
                             f'family publishes none.')
