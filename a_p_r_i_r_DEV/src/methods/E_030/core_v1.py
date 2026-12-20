"""E_30: Draw-Order Transition Signatures (the cross-number exit link) - the family's shared calculation.

What this file is for
    It holds the family's whole calculation. compute() turns the draws before a target into one score for every
    number of every barrel of the game; verify() works the same scores out again by a second, differently written
    route and refuses the forecast record if anything differs. The variant's method.py passes its task here; the
    variant's fixed settings are looked up in variants.py by the task's variant ID.

    The science, for one barrel at one target (specification section 2.2): does the place where one ball left the
    last draw change another ball's chance in the next draw? The family reads the draws in the order drawn (the
    reader's OPERATOR_DRAWN_ORDER view; the owner's assumption, R2 I-09, that the published sequence is the drawn
    order, not independently verified). A ball at exit position p of a draw of k has the weight 2p - (k + 1)
    (-6 for the first of seven out, +6 for the last); the weights of one draw add up to nought. For each trigger i
    and each other ball j, the link g_ij is the least-squares slope of "j in the next draw" on i's weight, over the
    library positions that hold i (D_1 .. D_(T-1), each with its successor), the weights centred within the ball;
    it is nought when i's weights there do not vary. A ball's score is the sum, over the balls i of the last draw
    D_T other than itself, of i's weight there (centred on the fair middle) times g_ij. A barrel that draws one
    ball has no order, and every score there is nought. Exact fractions, each score handed to the engine as one
    correctly rounded float. Higher is better; scores are no probabilities. Nothing is random.

    The division of work is the template's: the engine builds the permitted view (the draws before the target, and
    nothing else), reads the ranking, the tie order, TOP and WORST out of these scores (research/readout.read_out),
    and stores and scores the forecast. This file reads no file, uses no clock, no network and no randomness, and
    keeps nothing between calls.

Which part of the specification it carries out
    doc/Predictive_Randomness_E29_E30_Method_Specification_v0_3.md (RAT-191): section 2 (the common ground and
    section 2.2, the calculation) and section 7 (the properties, the build-time tests and the second route). Built
    from the method template (RAT-102), with E_031's handling of the drawn-order view.

Which of the project's own modules it uses
    E_030.variants              VARIANTS: the variant's fixed settings
    _common.contract_forecast   MethodOutput, BarrelOutput, ScoredRanking: what compute() returns
    _common.game_profiles       get_profile: each game's barrels (lowest and highest number, how many are drawn)

What uses it
    E_030/EXIT_LINK_V1/method.py; and, through it, research/forecast_engine.compute_target, which calls compute()
    and then verify() for one target.
"""
from __future__ import annotations

from fractions import Fraction

from E_030.variants import VARIANTS
from _common.contract_forecast import BarrelOutput, MethodOutput, ScoredRanking
from _common.game_profiles import get_profile

# The family's ID as the engine gives it in every task: the folder E_030 without its zero padding.
METHOD_ID = 'E_30'
# The one view of the earlier draws the family accepts: the main numbers of each draw in the order drawn, without
# dates (the reader's OPERATOR_DRAWN_ORDER view). It equals "observation_view" in the family's VARIANT.json.
OBSERVATION_VIEW = 'OPERATOR_DRAWN_ORDER'
# The status the reader gives that view (research/reader.py): the published sequence taken as the drawn order on
# the owner's decision (R2, I-09), not independently verified. A view without it is refused.
ORDER_STATUS = 'OPERATOR_DRAWN_ORDER_ASSUMED_OWNER_DECISION'


def _config(task, view):
    """Check that a task is for this family and its view, and that the view is the one built for this task;
    return the variant's fixed settings.

    task: the frozen MethodTask the engine built (research/forecast_engine.make_task), for example one with
        method_id 'E_30', variant_id 'EXIT_LINK_V1', game_id 'POWERBALL', observation_view 'OPERATOR_DRAWN_ORDER',
        include_dates False.
    view: the permitted view the engine built with it (research/reader.permitted_view): its game_id, method_id,
        variant_id, target and kind must be the task's, it holds no dates, its order status is the reader's
        (ORDER_STATUS), and every draw in it is before the target.
    Returns the variant's line of VARIANTS, for example VariantSettings(minimum_earlier_draws=52).
    Refuses (ValueError) a task for another method (for example method_id 'E_030' instead of 'E_30'), an unknown
        variant, any view but the drawn-order one without dates, or a view that was not built for this task
        or that does not carry the reader's order status.
    """
    if task.method_id != METHOD_ID:
        raise ValueError(f'this module computes {METHOD_ID} only; the task is for {task.method_id!r}. The method ID '
                         f'is the family folder without its zero padding (folder E_030 is method E_30).')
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
    """The numbers drawn in one barrel at each earlier draw, oldest first, in the order drawn.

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


def _check_arguments(ordered, low, high):
    """Refuse arguments the calculation cannot take (ValueError): a range that is not whole numbers, a draw holding
    a number outside low..high or the same number twice, an empty draw, or draws of different sizes.

    ordered: the draws, oldest first, each in the order drawn, for example [[1, 2, 3], [3, 4, 1]].  low, high: the
        barrel's range, for example 1, 5.
    """
    if not (isinstance(low, int) and isinstance(high, int) and low <= high):
        raise ValueError(f'{METHOD_ID}: the barrel range {low!r}..{high!r} is not a range of whole numbers.')
    for draw in ordered:
        if not draw or len(set(draw)) != len(draw) or any(not (low <= number <= high) for number in draw):
            raise ValueError(f'{METHOD_ID}: the draw {list(draw)} is empty, or has a number twice or outside '
                             f'{low}..{high}.')
    sizes = {len(draw) for draw in ordered}
    if len(sizes) > 1:
        raise ValueError(f'{METHOD_ID}: the draws are of different sizes {sorted(sizes)}.')


def exit_weights(draw):
    """The exit weights of one draw: 2p - (k + 1) for the ball at exit position p of a draw of k (p from 1).

    draw: one draw in the order drawn, for example [3, 1, 4].
    Returns {number: weight}, for example {3: -2, 1: 0, 4: 2}; the weights add up to nought, and a draw of one
    ball gives its ball 0.
    """
    width = len(draw)
    return {number: 2 * position - (width + 1) for position, number in enumerate(draw, start=1)}


def exit_links(ordered, low, high):
    """The first route (specification sections 2.2 and 7): draw by draw, by running moments. For each trigger i,
    over the library positions s = 1 .. T - 1 that hold it: m_i (their count), W_i (the sum of its weights there)
    and Q_i (the sum of their squares); and for each ball j of the successor D_(s+1): the sum of i's weight and
    the count. Then V_i = m_i (m_i Q_i - W_i^2), G_ij = m_i (sum of w y) - W_i (sum of y), and the link
    g_ij = m_i G_ij / V_i, or nought when V_i is nought (i seen at most once, or always at the same place).

    ordered: the barrel's earlier draws D_1 .. D_T, oldest first, each a list in the order drawn, for example the
        specification's known answer, [[3, 1, 4], [1, 5, 2], [2, 3, 5], [4, 1, 3], [5, 2, 1], [1, 4, 2]].
    low, high: the barrel's lowest and highest number, for example 1, 5.
    Returns {(i, j): Fraction} for every ordered pair of different numbers of low..high, for example for the known
        answer {(1, 3): Fraction(-1, 4), (1, 4): Fraction(1, 4), (1, 5): Fraction(-1, 4), (1, 2): 0, ...}.
    Refuses (ValueError, from _check_arguments) arguments the calculation cannot take.
    """
    _check_arguments(ordered, low, high)
    numbers = range(low, high + 1)
    count, total, squares = {}, {}, {}
    weighted, plain = {}, {}
    for s in range(len(ordered) - 1):                        # library positions 1 .. T - 1 (here 0 .. T - 2)
        successor = ordered[s + 1]
        for trigger, weight in exit_weights(ordered[s]).items():
            count[trigger] = count.get(trigger, 0) + 1
            total[trigger] = total.get(trigger, 0) + weight
            squares[trigger] = squares.get(trigger, 0) + weight * weight
            for follower in successor:
                weighted[trigger, follower] = weighted.get((trigger, follower), 0) + weight
                plain[trigger, follower] = plain.get((trigger, follower), 0) + 1
    links = {}
    for trigger in numbers:
        m = count.get(trigger, 0)
        spread = m * (m * squares.get(trigger, 0) - total.get(trigger, 0) ** 2)
        for follower in numbers:
            if follower == trigger:
                continue
            if spread == 0:
                links[trigger, follower] = Fraction(0)
                continue
            numerator = (m * weighted.get((trigger, follower), 0)
                         - total[trigger] * plain.get((trigger, follower), 0))
            links[trigger, follower] = Fraction(m * numerator, spread)
    return links


def exit_links_by_occasion(ordered, low, high):
    """The second route (specification section 7), written differently from the first: trigger by trigger, from
    the explicit list of its occasions. For each trigger i the library positions that hold it, its weight at each,
    the centred weights u = m_i w - W_i, V_i = the sum of u^2, and for each other ball j G_ij = the sum of u over the
    occasions whose successor holds j. Two closed forms are checked before the links are given: the centred weights
    of each trigger add up to nought, and the sum of G_ij over the other balls is minus the sum of u over the
    occasions whose successor holds i itself (a successor holds k balls, and the u add up to nought).

    Arguments and result as exit_links, with which it must agree exactly. Raises ValueError if a closed form fails.
    """
    _check_arguments(ordered, low, high)
    numbers = list(range(low, high + 1))
    library = ordered[:-1]
    width = len(ordered[0]) if ordered else 0
    links = {}
    for trigger in numbers:
        occasions = [(s, draw.index(trigger) + 1) for s, draw in enumerate(library) if trigger in draw]
        m = len(occasions)
        weights = [2 * position - (width + 1) for _, position in occasions]
        centred = [m * weight - sum(weights) for weight in weights]
        spread = sum(value * value for value in centred)
        if sum(centred) != 0:
            raise ValueError(f'{METHOD_ID}: the centred weights of trigger {trigger} add up to {sum(centred)}, '
                             f'not nought.')
        sums = {follower: sum(value for (s, _), value in zip(occasions, centred) if follower in ordered[s + 1])
                for follower in numbers}
        own = sums.pop(trigger)
        if sum(sums.values()) != -own:
            raise ValueError(f'{METHOD_ID}: the links from trigger {trigger} add up to {sum(sums.values())}, not '
                             f'{-own}, the closed form.')
        for follower, numerator in sums.items():
            links[trigger, follower] = Fraction(m * numerator, spread) if spread else Fraction(0)
    return links


def scores_from_links(ordered, low, high, links):
    """A ball's score from the links: the sum, over the balls i of the last draw D_T other than itself, of i's
    weight in D_T (centred on the fair middle) times g_ij.

    ordered, low, high: as exit_links.  links: {(i, j): Fraction}, from either route.
    Returns {number: Fraction} for every number of low..high, for example for the known answer
        {1: Fraction(-1, 2), 2: 0, 3: Fraction(1, 2), 4: -1, 5: 1}. No draws gives every number 0.
    """
    scores = {number: Fraction(0) for number in range(low, high + 1)}
    if not ordered:
        return scores
    for trigger, weight in exit_weights(ordered[-1]).items():
        for follower in scores:
            if follower != trigger:
                scores[follower] += weight * links[trigger, follower]
    return scores


def exit_link_scores(ordered, low, high):
    """Every number's score by the first route (running moments).

    Arguments as exit_links. Returns {number: Fraction}, as scores_from_links.
    """
    return scores_from_links(ordered, low, high, exit_links(ordered, low, high))


def exit_link_scores_by_occasion(ordered, low, high):
    """Every number's score by the second route (explicit occasion lists).

    Arguments as exit_links. Returns {number: Fraction}, as scores_from_links; it must agree with
    exit_link_scores exactly.
    """
    return scores_from_links(ordered, low, high, exit_links_by_occasion(ordered, low, high))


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
        scores = exit_link_scores(_barrel_draws(rows, barrel.barrel_id), barrel.low, barrel.high)
        barrels[barrel.barrel_id] = BarrelOutput(ranking=ScoredRanking(
            {number: float(score) for number, score in scores.items()}))
    return MethodOutput(barrels=barrels)


def verify(task, view, forecast, diagnostic) -> None:
    """Check the forecast record the engine assembled from compute()'s output against the second route.

    task, view: as for compute().  forecast: the record the engine built (research/readout.method_facing_record),
        for example {'record_status': 'PREDICTION_AVAILABLE', 'barrels': {'MAIN': {'scores': [-0.04, ...],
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
        second = exit_link_scores_by_occasion(_barrel_draws(rows, barrel.barrel_id), barrel.low, barrel.high)
        wanted = [float(second[number]) for number in range(barrel.low, barrel.high + 1)]
        found = record['scores']
        if any(type(score) is not float for score in found) or found != wanted:
            raise ValueError(f'{METHOD_ID} check: the scores of barrel {barrel.barrel_id} differ from the second '
                             f'route\'s.')
        if record['probability'] != {'kind': 'NONE'}:
            raise ValueError(f'{METHOD_ID} check: barrel {barrel.barrel_id} has a probability vector, but this '
                             f'family publishes none.')
