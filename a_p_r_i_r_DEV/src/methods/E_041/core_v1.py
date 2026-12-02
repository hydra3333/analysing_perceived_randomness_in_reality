"""E_41: Context-Tree and Compression Prediction - the family's shared calculation.

What this file is for
    It holds the family's whole calculation. compute() turns the draws before a target into one score for every
    number of every barrel of the game; verify() works the same scores out again by a second, differently written
    route and refuses the forecast record if anything differs. Each variant's method.py passes its task here; the
    variant's fixed settings are looked up in variants.py by the task's variant ID.

    The science, for one barrel at one target (specification sections 2 and 3). Each number has a history of 0s
    and 1s (1 where it was drawn). The context of a symbol is the D symbols before it, most recent first. One binary
    context tree of depth D is kept for the barrel, pooled over its numbers: every node (a context of length 0 to D)
    counts the 0s and 1s that followed it. The context-tree weighting puts, at every inner node, half its belief on
    "this context is enough" (the Krichevsky-Trofimov estimator of the node's counts) and half on "the next symbol
    back matters" (its two children). A number's score is the tree's chance that its next symbol is 1, given its
    present context: an exact fraction, handed to the engine as one correctly rounded float. Higher is better.
    Numbers in the same present context have the same score (a true tie, which the engine's tie rule orders). No
    probability vector is returned (the scores are chances of a pooled model for one number at a time, not made to
    add up to the number of balls drawn) and nothing is random.

    The division of work is the template's: the engine builds the permitted view (the draws before the target, and
    nothing else), reads the ranking, the tie order, TOP and WORST out of these scores (research/readout.read_out),
    and stores and scores the forecast. This file reads no file, uses no clock, no network and no randomness, and
    keeps nothing between calls.

Which part of the specification it carries out
    doc/Predictive_Randomness_E41_Method_Specification_v0_2.md (RAT-122): sections 3 (the calculation), 4 (the
    prefix, the contract), 5 (the second route) and 7 (the refusals). Built from the method template (RAT-102).

Which of the project's own modules it uses
    E_041.variants              VARIANTS: each variant's fixed settings
    _common.contract_forecast   MethodOutput, BarrelOutput, ScoredRanking: what compute() returns
    _common.game_profiles       get_profile: each game's barrels (lowest and highest number, how many are drawn)

What uses it
    E_041/<variant>/method.py of every variant of the family; and, through them,
    research/forecast_engine.compute_target, which calls compute() and then verify() for one target.
"""
from __future__ import annotations

from fractions import Fraction
from math import comb

from E_041.variants import VARIANTS
from _common.contract_forecast import BarrelOutput, MethodOutput, ScoredRanking
from _common.game_profiles import get_profile

# The family's ID as the engine gives it in every task: the folder E_041 without its zero padding.
METHOD_ID = 'E_41'
# The one view of the earlier draws the family accepts: the numbers of each draw as a set, without dates. It equals
# "observation_view" in every VARIANT.json of the family.
OBSERVATION_VIEW = 'UNORDERED_SET'
HALF = Fraction(1, 2)


def _config(task, view):
    """Check that a task is for this family and its view, and that the view is the one built for this task;
    return the variant's fixed settings.

    task: the frozen MethodTask the engine built (research/forecast_engine.make_task), for example one with
        method_id 'E_41', variant_id 'CTW_D8_V1', game_id 'POWERBALL', observation_view 'UNORDERED_SET',
        include_dates False.
    view: the permitted view the engine built with it (research/reader.permitted_view): its game_id, method_id,
        variant_id, target and kind must be the task's, it holds no dates, and every draw in it is before the target.
    Returns the variant's line of VARIANTS, for example VariantSettings(depth=8, minimum_earlier_draws=52).
    Refuses (ValueError) a task for another method (for example method_id 'E_041' instead of 'E_41'), an unknown
        variant, any view but the unordered one without dates, or a view that was not built for this task.
    """
    if task.method_id != METHOD_ID:
        raise ValueError(f'this module computes {METHOD_ID} only; the task is for {task.method_id!r}. The method ID '
                         f'is the family folder without its zero padding (folder E_041 is method E_41).')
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


def _histories(selections, low, high, depth):
    """Each number's history of 0s and 1s, oldest first, after refusing arguments the calculation cannot take.

    selections: the draws, oldest first, for example [[1, 2], [3]].  low, high: the barrel's range, for example 1, 3.
    depth: the variant's depth D, for example 8.
    Returns {number: [x(1), ..., x(T)]}, for example {1: [1, 0], 2: [1, 0], 3: [0, 1]}.
    Refuses (ValueError) an empty range, a depth below 1, or a draw holding a number outside low..high or twice.
    """
    if not (isinstance(low, int) and isinstance(high, int) and low <= high):
        raise ValueError(f'{METHOD_ID}: the barrel range {low!r}..{high!r} is not a range of whole numbers.')
    if not (isinstance(depth, int) and depth >= 1):
        raise ValueError(f'{METHOD_ID}: the depth {depth!r} must be a whole number from 1.')
    for draw in selections:
        if len(set(draw)) != len(draw) or any(not (low <= number <= high) for number in draw):
            raise ValueError(f'{METHOD_ID}: the draw {sorted(draw)} has a number twice or outside {low}..{high}.')
    sets = [frozenset(draw) for draw in selections]
    return {number: [1 if number in drawn else 0 for drawn in sets] for number in range(low, high + 1)}


def _ratio(counts, child_0, child_1):
    """ratio(s) of section 3, step 2: P_e(child 0) * P_e(child 1) / P_e(s), by binomial coefficients.

    counts, child_0, child_1: (zeros, ones) of the node and of its two children, for example (0, 2), (0, 1), (0, 1).
    Returns a Fraction, for example Fraction(2, 3) for those counts (the specification's toy A).
    """
    (a, b), (a0, b0) = counts, child_0
    return Fraction(comb(a + b, a0 + b0) * comb(a, a0) * comb(b, b0), comb(2 * a, 2 * a0) * comb(2 * b, 2 * b0))


def context_tree_scores(selections, low, high, depth):
    """The first route (specification section 3): the counts at every node, the ratios by binomial coefficients
    bottom-up, then the mixture down each present context's path.

    selections: the barrel's earlier draws D_1 .. D_T, oldest first, each a list of numbers.
    low, high: the barrel's lowest and highest number, for example 1, 35.  depth: the variant's depth D, 8 or 12.
    Returns {number: Fraction} for every number of low..high: the tree's chance that the number's next symbol is 1,
    for example {1: Fraction(4, 5)} for the one number 1 with history 0, 1, 1 at depth 1 (the specification's toy A).
    With no symbol that has a full context (T <= D) every score is 1/2.
    Refuses (ValueError, from _histories) arguments the calculation cannot take.
    """
    histories = _histories(selections, low, high, depth)
    counts = {}                                               # context tuple, most recent first -> [zeros, ones]
    for history in histories.values():
        for t in range(depth, len(history)):
            context = tuple(history[t - 1 - d] for d in range(depth))
            symbol = history[t]
            for length in range(depth + 1):
                node = counts.get(context[:length])
                if node is None:
                    node = counts[context[:length]] = [0, 0]
                node[symbol] += 1
    q, r = {}, {}                                             # q = P_w / P_e; r(s) as section 3, step 2
    for node in sorted(counts, key=len, reverse=True):
        if len(node) == depth:
            q[node] = Fraction(1)
            continue
        child_0, child_1 = node + (0,), node + (1,)
        r[node] = (_ratio(tuple(counts[node]), tuple(counts.get(child_0, (0, 0))), tuple(counts.get(child_1, (0, 0))))
                   * q.get(child_0, 1) * q.get(child_1, 1))
        q[node] = (1 + r[node]) / 2
    scores, by_context = {}, {}
    for number, history in histories.items():
        present = tuple(history[len(history) - 1 - d] for d in range(depth)) if len(history) >= depth else None
        if present not in by_context:
            chance = None
            for length in range(depth, -1, -1):
                node = present[:length] if present is not None else ()
                if node not in counts:
                    chance = HALF
                    continue
                a, b = counts[node]
                kt = Fraction(2 * b + 1, 2 * (a + b + 1))
                chance = kt if length == depth else (kt + r[node] * chance) / (1 + r[node])
            by_context[present] = chance
        scores[number] = by_context[present]
    return scores


def context_tree_scores_by_definition(selections, low, high, depth):
    """The second route (specification section 5), written differently from the first: the score is
    P_w'(root) / P_w(root), where the dash means "with a 1 added in the number's present context". Each P_w is
    written as P_e times q; the estimators' ratios are taken from central binomial coefficients (P_e(a, b) =
    C(2a, a) * C(2b, b) / (4^(a+b) * C(a+b, a))), the contexts are kept as whole numbers (bit d is the symbol d + 1
    draws back), and q is recomputed along the changed path only.

    Arguments and result as context_tree_scores, with which it must agree exactly.
    """
    histories = _histories(selections, low, high, depth)
    binomials = {}

    def binomial(n, k):
        """C(n, k), each worked out once a call."""
        if (n, k) not in binomials:
            binomials[n, k] = comb(n, k)
        return binomials[n, k]

    def split(child_0, child_1, parent):
        """P_e(child 0) * P_e(child 1) / P_e(parent) by central binomial coefficients (the powers of 4 cancel)."""
        (a0, b0), (a1, b1), (a, b) = child_0, child_1, parent
        return Fraction(binomial(2 * a0, a0) * binomial(2 * b0, b0) * binomial(2 * a1, a1) * binomial(2 * b1, b1)
                        * binomial(a + b, a),
                        binomial(2 * a, a) * binomial(2 * b, b) * binomial(a0 + b0, a0) * binomial(a1 + b1, a1))

    counts = {}                                               # (length, context bits) -> [zeros, ones]
    for history in histories.values():
        for t in range(depth, len(history)):
            bits = 0
            for d in range(depth):
                bits |= history[t - 1 - d] << d
            for length in range(depth + 1):
                key = (length, bits & ((1 << length) - 1))
                if key not in counts:
                    counts[key] = [0, 0]
                counts[key][history[t]] += 1
    q = {}
    for length, bits in sorted(counts, key=lambda key: -key[0]):
        if length == depth:
            q[length, bits] = Fraction(1)
            continue
        zero, one = (length + 1, bits), (length + 1, bits | (1 << length))
        q[length, bits] = (1 + split(tuple(counts.get(zero, (0, 0))), tuple(counts.get(one, (0, 0))),
                                     tuple(counts[length, bits])) * q.get(zero, 1) * q.get(one, 1)) / 2
    root = (0, 0)
    a, b = counts.get(root, (0, 0))
    # P_e'(root) / P_e(root): the root's counts with one more 1.
    estimator_gain = Fraction(binomial(2 * b + 2, b + 1) * binomial(a + b, a),
                              4 * binomial(2 * b, b) * binomial(a + b + 1, a))
    scores, by_context = {}, {}
    for number, history in histories.items():
        if len(history) < depth:
            present = None
        else:
            present = 0
            for d in range(depth):
                present |= history[len(history) - 1 - d] << d
        if present not in by_context:
            if present is None or root not in counts:
                by_context[present] = HALF                    # no symbol with a full context has been seen
            else:
                changed_q, below = None, None
                for length in range(depth, -1, -1):
                    key = (length, present & ((1 << length) - 1))
                    zeros, ones = counts.get(key, (0, 0))
                    changed = (zeros, ones + 1)
                    if length == depth:
                        changed_q = Fraction(1)
                    else:
                        bit = (present >> length) & 1
                        other = (length + 1, key[1] | ((1 - bit) << length))
                        others = tuple(counts.get(other, (0, 0)))
                        children = (below, others) if bit == 0 else (others, below)
                        changed_q = (1 + split(children[0], children[1], changed) * changed_q * q.get(other, 1)) / 2
                    below = changed
                by_context[present] = estimator_gain * changed_q / q[root]
        scores[number] = by_context[present]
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
    float score for every number (the exact fraction correctly rounded) and no probability vector; for example, for
    the specification's generic fixture at target offset 52 and depth 8, the numbers of block C (due next) share
    the highest score, about 0.99838:
        MethodOutput(barrels={'MAIN': BarrelOutput(ranking=ScoredRanking({15: 0.99838..., 1: 0.00161..., ...})),
                              'POWERBALL': ...})
    With fewer earlier draws than the variant's minimum (52) it returns MethodOutput(barrels={}), which the engine
    records as NO_FORECAST with the reason INSUFFICIENT_HISTORY. It never raises MethodFailed.
    Refuses (ValueError, from _config) a task that is not this family's, or a view not built for it.
    """
    settings = _config(task, view)
    rows = view.simple_rows()
    if not _has_enough_history(rows, settings):
        return MethodOutput(barrels={})
    barrels = {}
    for barrel in get_profile(task.game_id).barrels:
        scores = context_tree_scores(_barrel_draws(rows, barrel.barrel_id), barrel.low, barrel.high,
                                     settings.depth)
        barrels[barrel.barrel_id] = BarrelOutput(ranking=ScoredRanking(
            {number: float(score) for number, score in scores.items()}))
    return MethodOutput(barrels=barrels)


def verify(task, view, forecast, diagnostic) -> None:
    """Check the forecast record the engine assembled from compute()'s output against the second route.

    task, view: as for compute().  forecast: the record the engine built (research/readout.method_facing_record),
        for example {'record_status': 'PREDICTION_AVAILABLE', 'barrels': {'MAIN': {'scores': [0.0016, ...],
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
        second = context_tree_scores_by_definition(_barrel_draws(rows, barrel.barrel_id), barrel.low, barrel.high,
                                                   settings.depth)
        wanted = [float(second[number]) for number in range(barrel.low, barrel.high + 1)]
        found = record['scores']
        if any(type(score) is not float for score in found) or found != wanted:
            raise ValueError(f'{METHOD_ID} check: the scores of barrel {barrel.barrel_id} differ from the second '
                             f'route\'s.')
        if record['probability'] != {'kind': 'NONE'}:
            raise ValueError(f'{METHOD_ID} check: barrel {barrel.barrel_id} has a probability vector, but this '
                             f'family publishes none.')
