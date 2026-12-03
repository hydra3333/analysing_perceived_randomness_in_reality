"""E_31: Plackett-Luce Sequential Selection (the order carried forward) - the family's shared calculation.

What this file is for
    It holds the family's whole calculation. compute() turns the draws before a target into one score for every
    number of every barrel of the game; verify() works the same scores out again by a second, differently written
    route and refuses the forecast record if anything differs. Each variant's method.py passes its task here; the
    variant's fixed settings are looked up in variants.py by the task's variant ID.

    The science, for one barrel at one target (specification sections 4.2 and 4.3): the first family to read the
    draws in the order drawn (the reader's OPERATOR_DRAWN_ORDER view; the owner's assumption, R2 I-09, that the
    published sequence is the drawn order, not independently verified). A ball's class at a position is its exit
    position, 1 .. k: in that draw only (PREV), or at its latest appearance up to then (LAST). Over the positions
    1 .. T - 1, each class's rate of being in the next draw is counted; a ball's score is its present class's rate
    less the rate of all classified balls together, so that the order, and not a plain repeat, is scored. A ball
    with no class scores nought; a barrel that draws one ball has one class and every score is nought. An empirical
    class-inclusion score motivated by the Plackett-Luce law, not a fitted model. Exact fractions, each score handed
    to the engine as one correctly rounded float. Higher is better; scores are no probabilities. Nothing is random.

    The division of work is the template's: the engine builds the permitted view (the draws before the target, and
    nothing else), reads the ranking, the tie order, TOP and WORST out of these scores (research/readout.read_out),
    and stores and scores the forecast. This file reads no file, uses no clock, no network and no randomness, and
    keeps nothing between calls.

Which part of the specification it carries out
    doc/Predictive_Randomness_E12_E28_E31_Method_Specification_v0_2.md (RAT-134): sections 1.2 and 1.3 (the
    contract, the refusals) and 4.3 to 4.5 (the calculation, the second route). Built from the method template
    (RAT-102).

Which of the project's own modules it uses
    E_031.variants              VARIANTS: each variant's fixed settings
    _common.contract_forecast   MethodOutput, BarrelOutput, ScoredRanking: what compute() returns
    _common.game_profiles       get_profile: each game's barrels (lowest and highest number, how many are drawn)

What uses it
    E_031/<variant>/method.py of every variant of the family; and, through them,
    research/forecast_engine.compute_target, which calls compute() and then verify() for one target.
"""
from __future__ import annotations

from fractions import Fraction

from E_031.variants import VARIANTS
from _common.contract_forecast import BarrelOutput, MethodOutput, ScoredRanking
from _common.game_profiles import get_profile

# The family's ID as the engine gives it in every task: the folder E_031 without its zero padding.
METHOD_ID = 'E_31'
# The one view of the earlier draws the family accepts: the main numbers of each draw in the order drawn, without
# dates (the reader's OPERATOR_DRAWN_ORDER view). It equals "observation_view" in every VARIANT.json of the family.
OBSERVATION_VIEW = 'OPERATOR_DRAWN_ORDER'
# The status the reader gives that view (research/reader.py): the published sequence taken as the drawn order on
# the owner's decision (R2, I-09), not independently verified. A view without it is refused.
ORDER_STATUS = 'OPERATOR_DRAWN_ORDER_ASSUMED_OWNER_DECISION'


def _config(task, view):
    """Check that a task is for this family and its view, and that the view is the one built for this task;
    return the variant's fixed settings.

    task: the frozen MethodTask the engine built (research/forecast_engine.make_task), for example one with
        method_id 'E_31', variant_id 'ORDER_PREV_V1', game_id 'POWERBALL', observation_view 'OPERATOR_DRAWN_ORDER',
        include_dates False.
    view: the permitted view the engine built with it (research/reader.permitted_view): its game_id, method_id,
        variant_id, target and kind must be the task's, it holds no dates, its order status is the reader's
        (ORDER_STATUS), and every draw in it is before the target.
    Returns the variant's line of VARIANTS, for example VariantSettings(class_rule='PREV',
        minimum_earlier_draws=52).
    Refuses (ValueError) a task for another method (for example method_id 'E_031' instead of 'E_31'), an unknown
        variant, any view but the drawn-order one without dates, or a view that was not built for this task
        or that does not carry the reader's order status.
    """
    if task.method_id != METHOD_ID:
        raise ValueError(f'this module computes {METHOD_ID} only; the task is for {task.method_id!r}. The method ID '
                         f'is the family folder without its zero padding (folder E_031 is method E_31).')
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
            or view.order_verification_status != ORDER_STATUS
            or any(int(draw) >= task.target_draw_number for draw in view.draw_number)):
        raise ValueError(f'{METHOD_ID}: the view (game, method, variant, target, kind {view_says}) is not the one '
                         f'built for the task {task_says}, holds dates, lacks the reader\'s order status, or holds a '
                         f'draw at or after the target. Only the engine builds a view; a test that builds '
                         f'its own must build it for its task.')
    return VARIANTS[task.variant_id]


def _barrel_draws(rows, barrel_id):
    """The numbers drawn in one barrel at each earlier draw, oldest first.

    rows: the permitted view's rows, view.simple_rows(), oldest first, at consecutive draw numbers (the engine's
        reader refuses a prefix with a missing or nonconsecutive draw), each 'main' list in the order
        drawn, for example
        [{'draw': 1144, 'main': [5, 1, 7, 2, 6, 3, 4], 'powerball': 3}, ...]. An Oz Lotto row has no 'powerball'
        and never its supplementary numbers: a method never sees those.
    barrel_id: 'MAIN' or 'POWERBALL'.
    Returns one list of numbers a draw, in the order drawn, for example [[3], [5]] for the POWERBALL barrel of
    two draws.
    Refuses (ValueError) any other barrel.
    """
    if barrel_id == 'MAIN':
        return [list(row['main']) for row in rows]
    if barrel_id == 'POWERBALL':
        return [[row['powerball']] for row in rows]
    raise ValueError(f'{METHOD_ID} knows the barrels MAIN and POWERBALL only, not {barrel_id!r}.')


# The class rules a variant may use (specification 4.1): a ball's exit position in the previous draw only, or at
# its latest appearance up to and including the position.
CLASS_RULES = ('PREV', 'LAST')


def _check_arguments(ordered, low, high, class_rule):
    """Refuse arguments the calculation cannot take (ValueError): a range that is not whole numbers, an unknown class
    rule, a draw holding a number outside low..high or the same number twice, or draws of different sizes.

    ordered: the draws, oldest first, each in the order drawn, for example [[1, 2, 3], [3, 4, 1]].  low, high: the
        barrel's range, for example 1, 6.  class_rule: 'PREV' or 'LAST'.
    """
    if not (isinstance(low, int) and isinstance(high, int) and low <= high):
        raise ValueError(f'{METHOD_ID}: the barrel range {low!r}..{high!r} is not a range of whole numbers.')
    if class_rule not in CLASS_RULES:
        raise ValueError(f'{METHOD_ID}: the class rule {class_rule!r} is not one of {", ".join(CLASS_RULES)}.')
    for draw in ordered:
        if len(set(draw)) != len(draw) or any(not (low <= number <= high) for number in draw):
            raise ValueError(f'{METHOD_ID}: the draw {list(draw)} has a number twice or outside {low}..{high}.')
    sizes = {len(draw) for draw in ordered}
    if len(sizes) > 1:
        raise ValueError(f'{METHOD_ID}: the draws are of different sizes {sorted(sizes)}.')


def order_scores(ordered, low, high, class_rule):
    """The first route (specification sections 4.3 and 4.5 "compute"): draw by draw. A running table "ball: its
    class" (its exit position, counted from 1), updated as each draw is read (emptied first for PREV); at each
    library position every classified ball adds to its class's seen count and, if it is in the next draw's set, to
    its hit count. A ball's score is its present class's hit rate less the rate of all classified balls together.

    ordered: the barrel's earlier draws D_1 .. D_T, oldest first, each a list in the order drawn, for example the
        specification's answer A31, [[1, 2, 3], [3, 4, 1], [5, 1, 6], [1, 5, 2], [2, 3, 1], [4, 2, 5]].
    low, high: the barrel's lowest and highest number, for example 1, 6.
    class_rule: 'PREV' or 'LAST'.
    Returns {number: Fraction} for every number of low..high, for example for answer A31 with PREV
        {1: 0, 2: Fraction(-1, 3), 3: 0, 4: Fraction(4, 15), 5: Fraction(1, 15), 6: 0}.
    Fewer than two draws gives every number 0. Refuses (ValueError, from _check_arguments) arguments the calculation
    cannot take.
    """
    _check_arguments(ordered, low, high, class_rule)
    scores = {number: Fraction(0) for number in range(low, high + 1)}
    count = len(ordered)
    if count < 2:
        return scores
    sets = [frozenset(draw) for draw in ordered]
    seen, hit = {}, {}
    place = {}
    for s in range(count):                                   # positions 1 .. T (here 0 .. T - 1)
        if class_rule == 'PREV':
            place = {}
        for position, number in enumerate(ordered[s], start=1):
            place[number] = position
        if s == count - 1:
            break                                            # D_T: its classes are the present ones, no successor
        for number, position in place.items():
            seen[position] = seen.get(position, 0) + 1
            hit[position] = hit.get(position, 0) + (number in sets[s + 1])
    pooled = Fraction(sum(hit.values()), sum(seen.values()))
    for number, position in place.items():
        scores[number] = Fraction(hit[position], seen[position]) - pooled
    return scores


def order_scores_by_ball(ordered, low, high, class_rule):
    """The second route (specification section 4.5 "verify"), written differently from the first: ball by ball. For
    each ball the list of its appearances (position, exit position); at each library position its class by its
    latest appearance at or before it (for PREV only an appearance at the position itself); its hit by looking the
    next position up in the same list. The totals S and H are checked against their closed forms for PREV (S = k (T
    - 1); H = the numbers that D_s and D_(s+1) share, added over the library, counted from sets) before they are
    used.

    Arguments and result as order_scores, with which it must agree exactly. Raises ValueError if a total disagrees
    with its closed form.
    """
    _check_arguments(ordered, low, high, class_rule)
    numbers = list(range(low, high + 1))
    count = len(ordered)
    if count < 2:
        return {number: Fraction(0) for number in numbers}
    appearances = {number: [] for number in numbers}
    for s, draw in enumerate(ordered):
        for position, number in enumerate(draw, start=1):
            appearances[number].append((s, position))
    width = len(ordered[0])
    seen, hit = [0] * (width + 1), [0] * (width + 1)

    def class_at(number, s):
        """The ball's class at position s (0-based), or None."""
        latest = None
        for at, position in appearances[number]:
            if at <= s:
                latest = (at, position)
        if latest is None or (class_rule == 'PREV' and latest[0] != s):
            return None
        return latest[1]
    for number in numbers:
        drawn_at = {at for at, _ in appearances[number]}
        for s in range(count - 1):
            position = class_at(number, s)
            if position is not None:
                seen[position] += 1
                hit[position] += (s + 1) in drawn_at
    total_seen, total_hit = sum(seen), sum(hit)
    if class_rule == 'PREV':
        shared = sum(len(set(ordered[s]) & set(ordered[s + 1])) for s in range(count - 1))
        if (total_seen, total_hit) != (width * (count - 1), shared):
            raise ValueError(f'{METHOD_ID}: the totals ({total_seen}, {total_hit}) disagree with their closed forms '
                             f'({width * (count - 1)}, {shared}).')
    scores = {}
    for number in numbers:
        position = class_at(number, count - 1)
        scores[number] = (Fraction(hit[position] * total_seen - total_hit * seen[position], seen[position] * total_seen)
                          if position is not None else Fraction(0))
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
        scores = order_scores(_barrel_draws(rows, barrel.barrel_id), barrel.low, barrel.high,
                             settings.class_rule)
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
        second = order_scores_by_ball(_barrel_draws(rows, barrel.barrel_id), barrel.low, barrel.high,
                                      settings.class_rule)
        wanted = [float(second[number]) for number in range(barrel.low, barrel.high + 1)]
        found = record['scores']
        if any(type(score) is not float for score in found) or found != wanted:
            raise ValueError(f'{METHOD_ID} check: the scores of barrel {barrel.barrel_id} differ from the second '
                             f'route\'s.')
        if record['probability'] != {'kind': 'NONE'}:
            raise ValueError(f'{METHOD_ID} check: barrel {barrel.barrel_id} has a probability vector, but this '
                             f'family publishes none.')
