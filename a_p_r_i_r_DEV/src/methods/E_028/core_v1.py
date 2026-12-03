"""E_28: Markov Transitions of Draw Summaries - the family's shared calculation.

What this file is for
    It holds the family's whole calculation. compute() turns the draws before a target into one score for every
    number of every barrel of the game; verify() works the same scores out again by a second, differently written
    route and refuses the forecast record if anything differs. Each variant's method.py passes its task here; the
    variant's fixed settings are looked up in variants.py by the task's variant ID.

    The science, for one barrel at one target (specification section 3.3): each draw is put in one of three bands
    of a summary, the total of its numbers' weights (SUM: the number; EDGE: twice its distance from the middle of
    the range; ODD: 1 if odd). The bands come from the fair law alone (as near to equal thirds of all k-sets as
    whole values allow). The chain of bands is counted over the positions 1 .. T - 1 with their successors; each
    band's excess chance after the present band, less its usual rate after any band, is decoded to number scores by
    the fair chance that a number is drawn given the band. So the scores use the numbers' values (that is the
    hypothesis); they add up to nought. Exact fractions, each score handed to the engine as one correctly rounded
    float. Higher is better; scores are no probabilities. Nothing is random.

    The division of work is the template's: the engine builds the permitted view (the draws before the target, and
    nothing else), reads the ranking, the tie order, TOP and WORST out of these scores (research/readout.read_out),
    and stores and scores the forecast. This file reads no file, uses no clock, no network and no randomness, and
    keeps nothing between calls.

Which part of the specification it carries out
    doc/Predictive_Randomness_E12_E28_E31_Method_Specification_v0_2.md (RAT-133): sections 1.2 and 1.3 (the
    contract, the refusals) and 3.3 to 3.5 (the calculation, the second route). Built from the method template
    (RAT-102).

Which of the project's own modules it uses
    E_028.variants              VARIANTS: each variant's fixed settings
    _common.contract_forecast   MethodOutput, BarrelOutput, ScoredRanking: what compute() returns
    _common.game_profiles       get_profile: each game's barrels (lowest and highest number, how many are drawn)

What uses it
    E_028/<variant>/method.py of every variant of the family; and, through them,
    research/forecast_engine.compute_target, which calls compute() and then verify() for one target.
"""
from __future__ import annotations

from fractions import Fraction

from E_028.variants import VARIANTS
from _common.contract_forecast import BarrelOutput, MethodOutput, ScoredRanking
from _common.game_profiles import get_profile

# The family's ID as the engine gives it in every task: the folder E_028 without its zero padding.
METHOD_ID = 'E_28'
# The one view of the earlier draws the family accepts: the numbers of each draw as a set, without dates. It equals
# "observation_view" in every VARIANT.json of the family.
OBSERVATION_VIEW = 'UNORDERED_SET'


def _config(task, view):
    """Check that a task is for this family and its view, and that the view is the one built for this task;
    return the variant's fixed settings.

    task: the frozen MethodTask the engine built (research/forecast_engine.make_task), for example one with
        method_id 'E_28', variant_id 'SUMMARY_SUM_B3_V1', game_id 'POWERBALL', observation_view 'UNORDERED_SET',
        include_dates False.
    view: the permitted view the engine built with it (research/reader.permitted_view): its game_id, method_id,
        variant_id, target and kind must be the task's, it holds no dates, and every draw in it is before the target.
    Returns the variant's line of VARIANTS, for example VariantSettings(summary='SUM', bands=3,
        minimum_earlier_draws=52).
    Refuses (ValueError) a task for another method (for example method_id 'E_028' instead of 'E_28'), an unknown
        variant, any view but the unordered one without dates, or a view that was not built for this task.
    """
    if task.method_id != METHOD_ID:
        raise ValueError(f'this module computes {METHOD_ID} only; the task is for {task.method_id!r}. The method ID '
                         f'is the family folder without its zero padding (folder E_028 is method E_28).')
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


# The summaries a variant may use (specification 3.1): each a weight for every number, the draw's value the total.
SUMMARIES = ('SUM', 'EDGE', 'ODD')


def _weight(number, summary, low, high):
    """A number's weight in a summary (specification 3.1): itself (SUM), twice its distance from the middle of the
    barrel, |2 x number - (low + high)| (EDGE), or 1 if odd and 0 if even (ODD). For example _weight(1, 'EDGE', 1,
    35) is 34 and _weight(18, 'EDGE', 1, 35) is 0."""
    if summary == 'SUM':
        return number
    if summary == 'EDGE':
        return abs(2 * number - (low + high))
    if summary == 'ODD':
        return number % 2
    raise ValueError(f'{METHOD_ID}: the summary {summary!r} is not one of {", ".join(SUMMARIES)}.')


def _check_arguments(selections, low, high, summary, bands):
    """Refuse arguments the calculation cannot take (ValueError): a range that is not whole numbers, an unknown
    summary, fewer than two bands, a draw holding a number outside low..high or the same number twice, draws of
    different sizes, or a draw size of nought or above the barrel's.

    selections: the draws, oldest first, for example [[2, 4], [1, 6]].  low, high: the barrel's range, for example
        1, 6.  summary: 'SUM', 'EDGE' or 'ODD'.  bands: how many bands, 3.
    Returns the draw size k, for example 2.
    """
    if not (isinstance(low, int) and isinstance(high, int) and low <= high):
        raise ValueError(f'{METHOD_ID}: the barrel range {low!r}..{high!r} is not a range of whole numbers.')
    if summary not in SUMMARIES or not (isinstance(bands, int) and bands >= 2):
        raise ValueError(f'{METHOD_ID}: the summary {summary!r} and the bands {bands!r} must be one of '
                         f'{", ".join(SUMMARIES)} and a whole number from 2.')
    for draw in selections:
        if len(set(draw)) != len(draw) or any(not (low <= number <= high) for number in draw):
            raise ValueError(f'{METHOD_ID}: the draw {sorted(draw)} has a number twice or outside {low}..{high}.')
    sizes = {len(draw) for draw in selections}
    if len(sizes) > 1:
        raise ValueError(f'{METHOD_ID}: the draws are of different sizes {sorted(sizes)}.')
    size = sizes.pop() if sizes else 1
    if not 0 < size <= high - low + 1:
        raise ValueError(f'{METHOD_ID}: a draw of {size} numbers from {high - low + 1} is not a draw.')
    return size


def _fair_counts(low, high, size, summary):
    """Specification 3.3, steps 1 and 3, first route: for every value v, how many k-sets of the barrel have value v,
    and how many of those hold each number. One table built number by number (ways[j][t]: the j-sets of the
    numbers so far whose weights total t); the sets that do not hold a number i by taking i out again
    (without[j][t] = ways[j][t] - without[j - 1][t - w(i)]); those that hold it are the rest.

    Returns ({value: how many k-sets}, {number: {value: how many of them hold the number}}), for example for 1..6,
    two drawn, SUM: ({3: 1, 4: 1, 5: 2, ...}, {1: {3: 1, 4: 1, 5: 1, ...}, ...}).
    """
    numbers = range(low, high + 1)
    weights = {number: _weight(number, summary, low, high) for number in numbers}
    top = sum(sorted(weights.values())[-size:])
    ways = [[0] * (top + 1) for _ in range(size + 1)]
    ways[0][0] = 1
    for number in numbers:
        weight = weights[number]
        for j in range(size, 0, -1):
            row, below = ways[j], ways[j - 1]
            for t in range(top, weight - 1, -1):
                row[t] += below[t - weight]
    totals = {t: ways[size][t] for t in range(top + 1) if ways[size][t]}
    holding = {}
    for number in numbers:
        weight = weights[number]
        without = ways[0][:]
        for j in range(1, size + 1):
            without = [ways[j][t] - (without[t - weight] if t >= weight else 0) for t in range(top + 1)]
        holding[number] = {t: totals[t] - without[t] for t in totals}
    return totals, holding


def _edges(totals, bands):
    """Specification 3.3, step 2, first route: edge j (j = 1 .. bands - 1) is the value at which bands x (the k-sets
    with that value or less) is nearest to j x (all k-sets); of two equally near, the lower. A running sum, value by
    value upward, keeping the first value that is strictly nearer.

    totals: {value: how many k-sets}.  Returns the edges, for example [115, 136] for SUM of seven of 35.
    """
    values = sorted(totals)
    everything = sum(totals.values())
    edges = []
    for j in range(1, bands):
        best, running = None, 0
        for value in values:
            running += totals[value]
            distance = abs(bands * running - j * everything)
            if best is None or distance < best[0]:
                best = (distance, value)
        edges.append(best[1])
    return edges


def _band(value, edges):
    """A draw's band: how many edges lie strictly below its value, 0 .. bands - 1."""
    return sum(1 for edge in edges if value > edge)


def summary_scores(selections, low, high, summary, bands):
    """The first route (specification sections 3.3 and 3.5 "compute"): the fair counts by one table taken apart
    number by number; the bands; each band's decoder g_c(i); the chain by one pass over the positions; the excess
    e_c of each band after the present band; score(i) = the sum over the bands of e_c x g_c(i). Exact fractions.

    selections: the barrel's earlier draws D_1 .. D_T, oldest first, each a list of numbers, for example the
        specification's answer A28, [[2, 4], [1, 6], [2, 4], [2, 5], [1, 5], [2, 4], [4, 5], [4, 5]].
    low, high: the barrel's lowest and highest number, for example 1, 6.
    summary: 'SUM', 'EDGE' or 'ODD'.  bands: 3.
    Returns {number: Fraction} for every number of low..high, for example for answer A28 with SUM
        {1: Fraction(-2, 7), 2: Fraction(-1, 6), 3: Fraction(2, 21), 4: Fraction(-1, 21), 5: Fraction(1, 14),
         6: Fraction(1, 3)}.
    Fewer than two draws, or a present band never seen at a library position, gives every number 0. Refuses
    (ValueError, from _check_arguments) arguments the calculation cannot take.
    """
    size = _check_arguments(selections, low, high, summary, bands)
    numbers = range(low, high + 1)
    scores = {number: Fraction(0) for number in numbers}
    count = len(selections)
    if count < 2:
        return scores
    totals, holding = _fair_counts(low, high, size, summary)
    edges = _edges(totals, bands)
    band_total = {}
    for value, total in totals.items():
        band_total[_band(value, edges)] = band_total.get(_band(value, edges), 0) + total
    decoder = {band: {number: Fraction(sum(times for value, times in holding[number].items()
                                           if _band(value, edges) == band), total) for number in numbers}
               for band, total in band_total.items()}
    states = [_band(sum(_weight(number, summary, low, high) for number in draw), edges) for draw in selections]
    pairs = count - 1                                        # N: positions 1 .. T - 1 with their successors
    now = states[-1]
    seen = sum(1 for s in range(pairs) if states[s] == now)  # N_a
    if seen == 0:
        return scores
    for band, chance in decoder.items():
        after = sum(1 for s in range(pairs) if states[s] == now and states[s + 1] == band)     # N_ac
        base = sum(1 for s in range(pairs) if states[s + 1] == band)                           # B_c
        excess = Fraction(after, seen) - Fraction(base, pairs)
        for number in numbers:
            scores[number] += excess * chance[number]
    return scores


def summary_scores_by_splits(selections, low, high, summary, bands):
    """The second route (specification section 3.5 "verify", with the reviewer's build point of decision log entry
    627), written differently from the first: tables built from the numbers below each number (prefix) and above it
    (suffix); the value distribution from the prefix table over every number, and its own band edges from that
    (values ranked by nearness, then by value); for each number and band, the k-sets holding the number counted by
    joining the two tables at every split of the other k - 1 numbers, the upper table summed over the band's values
    by a difference of running sums; the bands' totals from those (each k-set is counted once for each of its k
    numbers); the chain from a table of pairs filled in a separate pass, the base rates from its column sums; one
    common denominator for each score.

    Arguments and result as summary_scores, with which it must agree exactly.
    """
    size = _check_arguments(selections, low, high, summary, bands)
    numbers = list(range(low, high + 1))
    count = len(selections)
    if count < 2:
        return {number: Fraction(0) for number in numbers}
    weights = [_weight(number, summary, low, high) for number in numbers]
    top = sum(sorted(weights)[-size:])

    def grow(table, weight):
        grown = [row[:] for row in table]
        for j in range(1, size + 1):
            row, below = grown[j], table[j - 1]
            for t in range(weight, top + 1):
                row[t] += below[t - weight]
        return grown
    empty = [[1] + [0] * top] + [[0] * (top + 1) for _ in range(size)]
    prefix = [empty]                                         # prefix[p]: the numbers before position p
    for weight in weights:
        prefix.append(grow(prefix[-1], weight))
    suffix = [empty]
    for weight in reversed(weights):
        suffix.append(grow(suffix[-1], weight))
    suffix.reverse()                                         # suffix[p]: the numbers from position p on
    distribution = prefix[-1][size]
    everything = sum(distribution)
    running, below = 0, []
    for t in range(top + 1):
        running += distribution[t]
        below.append(running)
    possible = [t for t in range(top + 1) if distribution[t]]
    edges = [min(possible, key=lambda t: (abs(bands * below[t] - j * everything), t)) for j in range(1, bands)]
    limits = [-1] + edges + [top]                            # band c: limits[c] < value <= limits[c + 1]
    holding = {}
    for p, number in enumerate(numbers):
        left, right = prefix[p], suffix[p + 1]
        cumulative = []
        for j in range(size):
            run, line = 0, [0]
            for t in range(top + 1):
                run += right[j][t]
                line.append(run)                             # line[x]: right[j][0 .. x - 1] added
            cumulative.append(line)

        def upto(j, x):
            return cumulative[j][min(max(x, 0), top + 1)]
        for band in range(bands):
            total = 0
            for j in range(size):
                for t in range(top + 1):
                    if left[j][t]:
                        used = weights[p] + t
                        total += left[j][t] * (upto(size - 1 - j, limits[band + 1] - used + 1)
                                               - upto(size - 1 - j, limits[band] - used + 1))
            holding[(band, number)] = total
    band_total = {band: sum(holding[(band, number)] for number in numbers) // size for band in range(bands)}
    states = []
    for draw in selections:
        value = sum(weights[number - low] for number in draw)
        states.append(next(band for band in range(bands) if limits[band] < value <= limits[band + 1]))
    pairs = [[0] * bands for _ in range(bands)]
    for s in range(count - 1):
        pairs[states[s]][states[s + 1]] += 1
    now = states[-1]
    seen, library = sum(pairs[now]), count - 1
    if seen == 0:
        return {number: Fraction(0) for number in numbers}
    used_bands = [band for band in range(bands) if band_total[band]]
    common = seen * library
    for band in used_bands:
        common *= band_total[band]
    scores = {}
    for number in numbers:
        numerator = 0
        for band in used_bands:
            column = sum(pairs[state][band] for state in range(bands))
            excess = pairs[now][band] * library - column * seen          # over seen x library
            numerator += excess * holding[(band, number)] * (common // (seen * library * band_total[band]))
        scores[number] = Fraction(numerator, common)
    return scores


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
    float score for every number (the exact fraction correctly rounded) and no probability vector, for example
        MethodOutput(barrels={'MAIN': BarrelOutput(ranking=ScoredRanking({1: -0.0412..., 2: 0.0183..., ...})),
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
        scores = summary_scores(_barrel_draws(rows, barrel.barrel_id), barrel.low, barrel.high,
                               settings.summary, settings.bands)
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
        second = summary_scores_by_splits(_barrel_draws(rows, barrel.barrel_id), barrel.low, barrel.high,
                                          settings.summary, settings.bands)
        wanted = [float(second[number]) for number in range(barrel.low, barrel.high + 1)]
        found = record['scores']
        if any(type(score) is not float for score in found) or found != wanted:
            raise ValueError(f'{METHOD_ID} check: the scores of barrel {barrel.barrel_id} differ from the second '
                             f'route\'s.')
        if record['probability'] != {'kind': 'NONE'}:
            raise ValueError(f'{METHOD_ID} check: barrel {barrel.barrel_id} has a probability vector, but this '
                             f'family publishes none.')
