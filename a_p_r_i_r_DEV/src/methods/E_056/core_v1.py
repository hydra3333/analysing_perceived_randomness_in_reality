"""E_56: The Fortunes of Simple Predictors (follow or fade) - the family's shared calculation.

What this file is for
    It holds the whole calculation of the family. compute() turns the draws before a target into one score for
    every number of every barrel; verify() works the same scores out again by a second, differently written route
    and refuses the record if any differs by more than max(1e-9 relative, 1e-12).

    The science, for one barrel at one target (specification sections 2 and 3). An origin t forecasts draw t from
    draws 1 to t-1 only. At each origin three rules of thumb give every number a raw value, on three spans of the
    history that share no draw: LAST, 1 if the number was in draw t-1; RECENT, its count in the 12 draws before
    that; LONG, its count in every draw earlier than those. Each rule is centred and scaled to unit fair variance,
    s = (n r - R) / sqrt(k (n-k) Q / (n (n-1))), with R the sum of the raw values and Q the sum of the squares of
    n r - R; a rule with Q = 0 is silent (nought everywhere). A rule's success at draw t is the sum of its scaled
    values over the numbers drawn (fair mean 0 and variance 1 given the past, when it speaks).

    Three fortune variants: each rule's fortune is the discounted sum of its earlier successes,
    L(t+1) = lambda L(t) + a(t), taken in only after draw t is scored; the feature is the sum over the rules of
    fortune times scaled value; one shared strength kappa = G / V of either sign, G the sum of the feature over the
    numbers drawn at each earlier origin and V = c times the sum of its squares, c = k (n-k) / (n (n-1)); the
    score is kappa times the feature at the target. lambda 0 (memory 1), 12/13 (memory 13), 1 (full memory: the
    non-fading comparator). V = 0 is refused. The direct variant, the first-order control: each rule weighted by
    its mean success over the earlier origins at which it spoke, the score that feature as it stands; refused only
    if no rule has spoken. Floating point. No probability is returned, nothing is random. An analogy only
    (prediction with expert advice; volatility clustering); nothing is claimed about a draw machine.

    Route 1 (compute) is carried draw to draw in plain Python: rolling counts for RECENT and LONG, the centring in
    whole numbers, the fortunes by their recursion (or the direct totals and counts), G and V summed origin by
    origin. Route 2 (verify) is the definition, written apart with numpy: the cumulative incidence of the draws;
    each rule recounted from it at every origin; centred by its mean and scaled by its own formula; the fortunes as
    explicit discounted sums (a matrix of the powers of lambda, 0^0 = 1), G as the quadratic form of each rule's
    successes in that matrix, V from the rules' cross-products; where lambda is not nought, the reviewer's identity
    of the squares required to hold; and its own final arithmetic and refusals. They share only the constants and
    the input checks. It reads no file, uses no clock of the PC, no network and no randomness, and keeps nothing
    between calls.
Which part of the specification it carries out
    doc/Predictive_Randomness_E56_Method_Specification_v0_4.md (RAT-182): sections 2.1 (the rules), 2.2 (scale,
    success, fortune), 2.3 (the feature, the law, the evidence), 2.4 (the direct variant), 2.5 (the identity of the
    squares), 3A and 3B (the calculation), 4, 5 (the routes, the tolerance) and 7 (refusals and neutral forecasts).
Which of the project's own modules it uses
    E_056.variants              VARIANTS: each variant's fixed settings (minimum history, form, memory)
    _common.contract_forecast   MethodOutput, BarrelOutput, ScoredRanking: what compute() returns
    _common.game_profiles       get_profile: each game's barrels (lowest and highest number, how many are drawn)
    research.method_api         MethodFailed: raised when there is no scale (V = 0), no rule has spoken, or the
                                identity of the squares fails
What uses it
    The four variant folders' method.py (E_056/FORTUNES_MEMORY1_V1, FORTUNES_MEMORY13_V1, FORTUNES_FULL_MEMORY_V1,
    FORTUNES_DIRECT_V1); through them research/forecast_engine.compute_target; and
    tests/test_research_method_E_056.py.
"""

from __future__ import annotations

import math

import numpy as np

from E_056.variants import DIRECT, VARIANTS
from _common.contract_forecast import BarrelOutput, MethodOutput, ScoredRanking
from _common.game_profiles import get_profile
from research.method_api import MethodFailed

# The family's ID as the engine gives it: the folder E_056 without its zero padding.
METHOD_ID = 'E_56'

# The one view the family accepts: the numbers of each draw as a set, without dates.
OBSERVATION_VIEW = 'UNORDERED_SET'

# RECENT counts the SPAN draws before the last one; LONG counts every draw earlier than those (section 2.1). Fixed
# before any real draw was seen.
SPAN = 12

# The three rules, in the order of the fortunes and weights.
RULES = ('LAST', 'RECENT', 'LONG')

# The fewest numbers a barrel may have (section 3A).
FEWEST_NUMBERS = 2

# Route 2's identity of the squares: |G_sq - G| may be at most this times max(1, the sum of the squared
# successes) (section 5).
IDENTITY_TOLERANCE = 1e-9

# verify()'s tolerance (section 5): a stored score passes if it is within max(RELATIVE_TOLERANCE * |wanted|,
# ABSOLUTE_FLOOR) of route 2's; the tolerance of E_13, E_35, E_37, E_40 and E_72 to E_75.
RELATIVE_TOLERANCE = 1e-9
ABSOLUTE_FLOOR = 1e-12


def _check_draws(selections, low, high):
    """Refuse draws the calculation cannot take (ValueError) and return k, the numbers drawn each time.

    selections: the barrel's earlier draws, oldest first, each a list of numbers, for example [[1], [6]].
    low, high: the barrel's lowest and highest number, for example 1, 20.
    Returns k, for example 1.
    Refuses a range of fewer than two numbers, no draw, draws of different sizes or of no number or of every
    number, a number outside low..high, or the same number twice in a draw. (The engine's reader refuses the
    malformed ones first; this is the core's own guard.)
    """
    if not (isinstance(low, int) and isinstance(high, int) and high - low + 1 >= FEWEST_NUMBERS):
        raise ValueError(f'{METHOD_ID}: the barrel range {low!r}..{high!r} is not a range of at least '
                         f'{FEWEST_NUMBERS} whole numbers.')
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


# ------------------------------------------------------------------------------------------------------- route 1
def scaled_by_counts(raw, size, drawn):
    """Route 1: one rule's values at one origin, centred in whole numbers and scaled to unit fair variance.

    raw: the rule's raw values, whole numbers, one a place, for example [1, 0, 0, 0, 0].  size: n.  drawn: k.
    Returns one float a place: (n r - R) / sqrt(k (n-k) Q / (n (n-1))); all 0.0 where Q = 0 (a silent rule).
    For the example with n = 5, k = 1: [2.0, -0.5, -0.5, -0.5, -0.5].
    """
    total = sum(raw)
    centred = [size * value - total for value in raw]
    square = sum(value * value for value in centred)
    if square == 0:
        return [0.0] * size
    scale = math.sqrt(drawn * (size - drawn) * square / (size * (size - 1)))
    return [value / scale for value in centred]


class _Spans:
    """Route 1's rolling counts of the three rules' spans, moved on one draw at a time."""

    def __init__(self, size):
        self.size = size
        self.recent = [0] * size
        self.long = [0] * size

    def rules(self, places, t, drawn):
        """The three rules' scaled values at origin t (draws 0 .. t-1 counted from 0), from the rolling counts."""
        last = [0] * self.size
        if t >= 1:
            for place in places[t - 1]:
                last[place] = 1
        return [scaled_by_counts(last, self.size, drawn), scaled_by_counts(self.recent, self.size, drawn),
                scaled_by_counts(self.long, self.size, drawn)]

    def move_on(self, places, t):
        """After origin t: the old last draw joins RECENT, and the draw SPAN before it leaves RECENT for LONG."""
        if t >= 1:
            for place in places[t - 1]:
                self.recent[place] += 1
            if t - 1 - SPAN >= 0:
                for place in places[t - 1 - SPAN]:
                    self.recent[place] -= 1
                    self.long[place] += 1


def _strength_scores(evidence, spread, feature, low, refusal):
    """Route 1's final arithmetic for the fortune variants: (G / V) times the feature; a nought is +0.0.

    evidence, spread: G and V.  feature: the feature at the target, one float a place.  low: the lowest number.
    refusal: the message of the MethodFailed raised when V is not above nought.
    Returns a dict number -> float.
    """
    if not spread > 0.0:
        raise MethodFailed(refusal)
    strength = evidence / spread
    return {low + place: strength * value + 0.0 for place, value in enumerate(feature)}


def fortunes_by_counts(selections, low, high, memory):
    """Route 1, the forecast route of the three fortune variants: every number's score at the target.

    selections: the barrel's earlier draws, oldest first.  low, high: the barrel's lowest and highest number.
    memory: lambda, for example 12 / 13.
    Returns (G, V, the fortunes at the target, the feature at the target, scores, trace), scores a dict
    number -> float and trace the list of (G, V) after each earlier origin. For the specification's known answer
    A (draws [[0], [0], [0], [1]], numbers 0..4, lambda 1): G 1, V 40, fortunes [3.5, 1.5, 0.0], scores
    {0: 0.03125, 1: 0.15625, 2: -0.0625, 3: -0.0625, 4: -0.0625}.
    Refuses (MethodFailed) V = 0: at no earlier origin did the feature have any variance.
    """
    drawn = _check_draws(selections, low, high)
    size = high - low + 1
    places = _places(selections, low)
    fair = drawn * (size - drawn) / (size * (size - 1))
    spans = _Spans(size)
    fortunes = [0.0, 0.0, 0.0]
    evidence = 0.0
    spread = 0.0
    trace = []
    feature = [0.0] * size
    for t in range(len(places) + 1):
        rules = spans.rules(places, t, drawn)
        feature = [sum(fortunes[m] * rules[m][place] for m in range(3)) for place in range(size)]
        if t == len(places):
            break
        successes = [sum(rule[place] for place in places[t]) for rule in rules]
        evidence += sum(feature[place] for place in places[t])
        spread += fair * sum(value * value for value in feature)
        trace.append((evidence, spread))
        fortunes = [memory * fortunes[m] + successes[m] for m in range(3)]     # only after the draw is scored
        spans.move_on(places, t)
    scores = _strength_scores(evidence, spread, feature, low,
                              f'{METHOD_ID}: at no earlier origin did the feature have any variance (V = 0): no '
                              f'scale to fit a strength against.')
    return evidence, spread, fortunes, feature, scores, trace


def _direct_scores(feature, low):
    """Route 1's final arithmetic for the direct variant: the feature as it stands; a nought is +0.0.

    feature: the feature at the target, one float a place.  low: the lowest number.
    Returns a dict number -> float.
    """
    return {low + place: value + 0.0 for place, value in enumerate(feature)}


def direct_by_counts(selections, low, high):
    """Route 1, the forecast route of FORTUNES_DIRECT_V1: every number's score at the target.

    selections, low, high: as for fortunes_by_counts.
    Returns (the rules' total successes, the counts of origins at which each spoke, the feature at the target,
    scores, trace), trace the list of the three weights at each earlier origin. For known answer A: totals
    [3.5, 1.5, 0.0], counts [3, 2, 0], scores {0: 0.9166..., 1: 1.9583..., 2: -0.9583..., ...}.
    Refuses (MethodFailed) no rule having spoken at any earlier origin.
    """
    drawn = _check_draws(selections, low, high)
    size = high - low + 1
    places = _places(selections, low)
    spans = _Spans(size)
    totals = [0.0, 0.0, 0.0]
    counts = [0, 0, 0]
    trace = []
    feature = [0.0] * size
    for t in range(len(places) + 1):
        rules = spans.rules(places, t, drawn)
        weights = [totals[m] / counts[m] if counts[m] else 0.0 for m in range(3)]
        feature = [sum(weights[m] * rules[m][place] for m in range(3)) for place in range(size)]
        if t == len(places):
            break
        trace.append(weights)
        for m in range(3):
            if any(rules[m]):                                   # a silent rule adds nothing and is not counted
                totals[m] += sum(rules[m][place] for place in places[t])
                counts[m] += 1
        spans.move_on(places, t)
    if not any(counts):
        raise MethodFailed(f'{METHOD_ID}: no rule spoke at any earlier origin: no weight can be fitted.')
    return totals, counts, feature, _direct_scores(feature, low), trace


# ------------------------------------------------------------------------------------------------------- route 2
def rule_tables(places, size, drawn):
    """Route 2: every rule's scaled values at every origin, from the cumulative incidence of the draws.

    places: the draws as places, oldest first.  size: n.  drawn: k.
    Returns (X, tables): X the incidence (T by n, 1.0 where drawn); tables[m] (T+1 by n) rule m's scaled values at
    origins 0 .. T (origin T is the target's).
    """
    total = len(places)
    incidence = np.zeros((total, size))
    for t, draw in enumerate(places):
        incidence[t, draw] = 1.0
    cumulative = np.vstack([np.zeros((1, size)), np.cumsum(incidence, axis=0)])    # counts over draws 0 .. t-1
    origins = np.arange(total + 1)
    upto = np.maximum(origins - 1, 0)
    cut = np.maximum(origins - 1 - SPAN, 0)
    last = np.vstack([np.zeros((1, size)), incidence])
    raws = (last, cumulative[upto] - cumulative[cut], cumulative[cut])
    fair = drawn * (size - drawn) / (size * (size - 1))
    tables = []
    for raw in raws:
        centred = raw - raw.mean(axis=1, keepdims=True)
        centred[raw.max(axis=1) == raw.min(axis=1)] = 0.0
        scale = np.sqrt(fair * (centred ** 2).sum(axis=1, keepdims=True))
        tables.append(np.divide(centred, scale, out=np.zeros_like(centred), where=scale > 0))
    return incidence, tables


def _discounts(total, memory):
    """Route 2: the matrix of discounts, D[t][u] = memory ** (t - 1 - u) for u < t, else 0 (with 0 ** 0 = 1).

    total: T.  memory: lambda.
    Returns a (T+1) by T numpy array; the fortunes at origins 0 .. T are the successes times its transpose.
    """
    lags = np.arange(total + 1)[:, None] - 1 - np.arange(total)[None, :]
    return np.where(lags >= 0, float(memory) ** np.maximum(lags, 0), 0.0)


def _scores_by_strength(evidence, spread, feature, low):
    """Route 2's own final arithmetic for the fortune variants, written apart from route 1's.

    evidence, spread: route 2's G and V.  feature: its feature at the target (a numpy array).  low: lowest number.
    Returns a dict number -> float; a nought is always +0.0. Refuses (MethodFailed) V not above nought.
    """
    if not spread > 0.0:
        raise MethodFailed(f'{METHOD_ID} (second route): at no earlier origin did the feature have any variance '
                           f'(V = 0).')
    kappa = float(evidence) / float(spread)
    scores = {}
    for place, value in enumerate(feature.tolist()):
        score = kappa * value
        scores[low + place] = 0.0 if score == 0.0 else score
    return scores


def fortunes_by_definition(selections, low, high, memory):
    """Route 2, the checking route of the three fortune variants, written apart from route 1.

    selections, low, high, memory: as for fortunes_by_counts.
    Returns (G, V, the fortunes at the target, the feature at the target (numpy), scores), the scores equal to
    route 1's within rounding.
    Refuses (MethodFailed) the identity of the squares failing (where lambda is not nought), or V = 0.
    """
    drawn = _check_draws(selections, low, high)
    size = high - low + 1
    places = _places(selections, low)
    total = len(places)
    fair = drawn * (size - drawn) / (size * (size - 1))
    incidence, tables = rule_tables(places, size, drawn)
    successes = np.array([(table[:total] * incidence).sum(axis=1) for table in tables])      # 3 by T
    discounts = _discounts(total, memory)
    fortunes = successes @ discounts.T                                                       # 3 by T+1
    evidence = float(sum(successes[m] @ (discounts[:total] @ successes[m]) for m in range(3)))
    if memory > 0:
        squares = float((successes ** 2).sum())
        by_squares = ((fortunes[:, total] ** 2).sum() + (1 - memory * memory) * (fortunes[:, 1:total] ** 2).sum()
                      - squares) / (2 * memory)
        if abs(by_squares - evidence) > IDENTITY_TOLERANCE * max(1.0, squares):
            raise MethodFailed(f'{METHOD_ID} (second route): the identity of the squares does not hold (G '
                               f'{evidence!r}, from the squares {by_squares!r}): a broken calculation, never a '
                               f'property of the draws.')
    spread = 0.0
    for t in range(total):
        gram = np.array([[tables[a][t] @ tables[b][t] for b in range(3)] for a in range(3)])
        spread += fair * float(fortunes[:, t] @ gram @ fortunes[:, t])
    feature = sum(fortunes[m, total] * tables[m][total] for m in range(3))
    return evidence, spread, fortunes[:, total].tolist(), feature, _scores_by_strength(evidence, spread, feature,
                                                                                      low)


def direct_by_definition(selections, low, high):
    """Route 2, the checking route of FORTUNES_DIRECT_V1, written apart from route 1.

    selections, low, high: as for direct_by_counts.
    Returns (the three rules' mean successes, the feature at the target (numpy), scores), the scores equal to
    route 1's within rounding. Refuses (MethodFailed) no rule having spoken at any earlier origin.
    """
    drawn = _check_draws(selections, low, high)
    size = high - low + 1
    places = _places(selections, low)
    total = len(places)
    incidence, tables = rule_tables(places, size, drawn)
    means = []
    for table in tables:
        speaking = int((np.abs(table[:total]).sum(axis=1) > 0).sum())
        means.append(float((table[:total] * incidence).sum()) / speaking if speaking else 0.0)
    if not any(np.abs(table[:total]).sum() > 0 for table in tables):
        raise MethodFailed(f'{METHOD_ID} (second route): no rule spoke at any earlier origin.')
    feature = means[0] * tables[0][total] + means[1] * tables[1][total] + means[2] * tables[2][total]
    scores = {}
    for place, value in enumerate(feature.tolist()):
        scores[low + place] = 0.0 if value == 0.0 else float(value)
    return means, feature, scores


# ------------------------------------------------------------------------------------------------- the engine's
def scores_by_route_1(settings, selections, low, high):
    """The forecast route for a variant: its scores at the target, a dict number -> float."""
    if settings.form == DIRECT:
        return direct_by_counts(selections, low, high)[3]
    return fortunes_by_counts(selections, low, high, settings.memory)[4]


def scores_by_route_2(settings, selections, low, high):
    """The checking route for a variant: its scores at the target, a dict number -> float."""
    if settings.form == DIRECT:
        return direct_by_definition(selections, low, high)[2]
    return fortunes_by_definition(selections, low, high, settings.memory)[4]


def _config(task, view):
    """Check that a task is for this family and its view, and that the view is the one built for this task; return
    the variant's fixed settings.

    task: the frozen MethodTask the engine built, for example one with method_id 'E_56', variant_id
        'FORTUNES_MEMORY13_V1', game_id 'POWERBALL', observation_view 'UNORDERED_SET', include_dates False.
    view: the permitted view the engine built with it: its game_id, method_id, variant_id, target and kind must be
        the task's, it holds no dates, and every draw in it is before the target.
    Returns the variant's line of VARIANTS, for example VariantSettings(minimum_earlier_draws=104,
        form='FORTUNES', memory=0.9230769230769231).
    Refuses (ValueError) a task for another method (for example 'E_056' instead of 'E_56'), an unknown variant, any
        view but the unordered one without dates, or a view that was not built for this task.
    """
    if task.method_id != METHOD_ID:
        raise ValueError(f'this module computes {METHOD_ID} only; the task is for {task.method_id!r}. The method ID '
                         f'is the family folder without its zero padding (folder E_056 is method E_56).')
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
    Refuses (ValueError, from _config) a task not this family's; MethodFailed when a barrel has nothing to fit.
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
    compares scores only; the two routes' sums are compared in the tests.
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
