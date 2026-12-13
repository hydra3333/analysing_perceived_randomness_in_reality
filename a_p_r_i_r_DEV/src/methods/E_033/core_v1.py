"""E_33: Fourier and Harmonic Occurrence Forecasts - the shared calculation of the family (each number's own
rhythm, in exact arithmetic).

What this file is for
    It holds the whole calculation of the family. compute() turns the draws before a target into one score for
    every number of every barrel: for each number on its own, an ordinary least-squares fit of its 0/1 history in
    the variant's span on a constant, a cosine and a sine at each step of E_58's fixed frequency grid; the step that
    explains most is that number's rhythm; the score is the fitted wave at the target without the constant.
    verify() works the chosen steps and scores out again by a second, differently written route (the raw normal
    equations by adjugate and determinant, against the first route's centred sums and Cramer's rule) and refuses
    the record unless they are exactly equal. Whole numbers and exact fractions only: the same on every PC.
    It reads no file, uses no clock, no network and no randomness, and keeps nothing between calls.
Which part of the specification it carries out
    doc/Predictive_Randomness_E33_E11_Method_Specification_v0_2.md (RAT-172): sections 3 (E_33's calculation),
    4, 5 (the second route, as amended by exchange/Claude_E33_Route2_Optimisation_Note_v0_1_20261214.md, RAT-174)
    and 7 (refusals).
Which of the project's own modules it uses
    E_033.variants              VARIANTS: each variant's span and minimum history
    _shared.wave_fit_v1         COSINE (the frozen table, 1,000,000 times the cosine), STEPS, QUARTER and
                                lowest_step: public names only, unchanged (the owner's standing rule, entry 1119)
    _common.contract_forecast   MethodOutput, BarrelOutput, ScoredRanking: what compute() returns
    _common.game_profiles       get_profile: each game's barrels
    research.method_api         MethodFailed: raised when a number has no eligible step
What uses it
    E_033/<variant>/method.py of the three variants; through them research/forecast_engine.compute_target; and
    tests/test_research_method_E_011_E_033.py.
"""

from __future__ import annotations

from fractions import Fraction

from E_033.variants import VARIANTS
from _common.contract_forecast import BarrelOutput, MethodOutput, ScoredRanking
from _common.game_profiles import get_profile
from _shared.wave_fit_v1 import COSINE, QUARTER, STEPS, lowest_step
from research.method_api import MethodFailed

# The family's ID as the engine gives it: the folder E_033 without its zero padding.
METHOD_ID = 'E_33'

# The one view the family accepts: the numbers of each draw as a set, without dates.
OBSERVATION_VIEW = 'UNORDERED_SET'

# The fastest step of the grid (a period of two draws, the Nyquist step): its sine is 0 at every lag, so its fit has
# a constant and a cosine only (specification section 3, step 2).
NYQUIST_STEP = STEPS // 2


def _config(task, view):
    """Check that a task is for this family and its view, and that the view is the one built for this task;
    return the variant's fixed settings.

    task: the frozen MethodTask, for example method_id 'E_33', variant_id 'HARMONIC_OWN_W104_V1'.
    view: the permitted view built with it.
    Returns the variant's line of VARIANTS, for example VariantSettings(span=104, minimum_earlier_draws=104).
    Refuses (ValueError) a task for another method, an unknown variant, any view but the unordered one without
    dates, or a view not built for this task.
    """
    if task.method_id != METHOD_ID:
        raise ValueError(f'this module computes {METHOD_ID} only; the task is for {task.method_id!r}.')
    if task.variant_id not in VARIANTS:
        raise ValueError(f'{METHOD_ID} has no variant {task.variant_id!r} in variants.py.')
    if task.observation_view != OBSERVATION_VIEW or task.include_dates:
        raise ValueError(f'{METHOD_ID} uses the {OBSERVATION_VIEW} view without dates; the task asks for '
                         f'{task.observation_view!r} with include_dates={task.include_dates}.')
    task_says = (task.game_id, task.method_id, task.variant_id, task.target_draw_number, task.observation_view)
    view_says = (view.game_id, view.method_id, view.variant_id, view.target, view.kind)
    if (view_says != task_says or view.draw_date is not None
            or any(int(draw) >= task.target_draw_number for draw in view.draw_number)):
        raise ValueError(f'{METHOD_ID}: the view {view_says} is not the one built for the task {task_says}, holds '
                         f'dates, or holds a draw at or after the target.')
    return VARIANTS[task.variant_id]


def _barrel_draws(rows, barrel_id):
    """The numbers drawn in one barrel at each earlier draw, oldest first.

    rows: view.simple_rows().  barrel_id: 'MAIN' or 'POWERBALL'.
    Returns one list of numbers a draw, for example [[3], [5]] for the POWERBALL barrel of two draws.
    Refuses (ValueError) any other barrel.
    """
    if barrel_id == 'MAIN':
        return [list(row['main']) for row in rows]
    if barrel_id == 'POWERBALL':
        return [[row['powerball']] for row in rows]
    raise ValueError(f'{METHOD_ID} knows the barrels MAIN and POWERBALL only, not {barrel_id!r}.')


def lags_by_number(selections, low, high, span):
    """For each number, the lags (1 = the latest earlier draw) at which it was drawn, within the span.

    selections: as _barrel_draws() returns, oldest first.  low, high: the barrel's numbers.
    span: how many of the latest draws count, for example 104 (at most len(selections)).
    Returns {number: [lag, ...]}, for example {3: [2], 5: [1], 1: [], ...} for two draws [[3], [5]] and span 2.
    """
    lags = {number: [] for number in range(low, high + 1)}
    for lag in range(1, span + 1):
        for number in selections[-lag]:
            lags[number].append(lag)
    return lags


def regressors(step, span):
    """The cosine and sine columns at one grid step over lags 1..span (the sine None at the Nyquist step).

    step: 1 to 256, for example 26.  span: for example 104.
    Returns (cosines, sines): lists of whole numbers indexed by lag - 1, for example cosines[0] = COSINE[26];
    sines is None when step is 256.
    """
    cosines = [COSINE[(step * lag) % STEPS] for lag in range(1, span + 1)]
    if step == NYQUIST_STEP:
        return cosines, None
    sines = [COSINE[(step * lag - QUARTER) % STEPS] for lag in range(1, span + 1)]
    return cosines, sines


def route_one(lags, span):
    """Route 1: each number's step and score from centred sums and Cramer's rule (specification section 3).

    lags: lags_by_number(...).  span: the number of lags fitted.
    With L = span, each centred sum is held times L as a whole number (for example L*sum(c*c) - sum(c)**2), so the
    coefficients are exact and the explained sums of squares are L times the true ones (the same factor at every
    step, so the choice is unchanged). A step is eligible when the centred determinant is not 0.
    Returns {number: (step, score as a Fraction)}, for example {3: (256, Fraction(1, 2)), ...}.
    Refuses (MethodFailed) a number with no eligible step.
    """
    chosen = {}
    prepared = {}
    for step in range(lowest_step(span), NYQUIST_STEP + 1):
        cosines, sines = regressors(step, span)
        sum_c = sum(cosines)
        s_cc = span * sum(c * c for c in cosines) - sum_c * sum_c
        if sines is None:
            prepared[step] = (cosines, None, sum_c, s_cc, 0, 0, 0)
            continue
        sum_s = sum(sines)
        s_ss = span * sum(s * s for s in sines) - sum_s * sum_s
        s_cs = span * sum(c * s for c, s in zip(cosines, sines)) - sum_c * sum_s
        prepared[step] = (cosines, sines, sum_c, s_cc, sum_s, s_ss, s_cs)
    for number, drawn in lags.items():
        count = len(drawn)
        best = None
        for step, (cosines, sines, sum_c, s_cc, sum_s, s_ss, s_cs) in prepared.items():
            s_xc = span * sum(cosines[lag - 1] for lag in drawn) - count * sum_c
            if sines is None:
                if s_cc == 0:
                    continue
                coefficient_c = Fraction(s_xc, s_cc)
                explained = coefficient_c * s_xc
            else:
                s_xs = span * sum(sines[lag - 1] for lag in drawn) - count * sum_s
                determinant = s_cc * s_ss - s_cs * s_cs
                if determinant == 0:
                    continue
                coefficient_c = Fraction(s_xc * s_ss - s_xs * s_cs, determinant)
                coefficient_s = Fraction(s_xs * s_cc - s_xc * s_cs, determinant)
                explained = coefficient_c * s_xc + coefficient_s * s_xs
            if best is None or explained > best[1]:
                best = (step, explained, coefficient_c * COSINE[0])
        if best is None:
            raise MethodFailed(f'{METHOD_ID}: number {number} has no eligible step over a span of {span} draws.')
        chosen[number] = (best[0], best[2])
    return chosen


def _adjugate_and_determinant(matrix):
    """The adjugate and determinant of a 2 by 2 or 3 by 3 matrix of whole numbers, in whole numbers.

    matrix: a list of rows, for example [[104, 0], [0, 104000000000000]].
    Returns (adjugate, determinant), so that the inverse is adjugate / determinant; the determinant 0 when the
    matrix is singular, for example ([[104000000000000, 0], [0, 104]], 10816000000000000).
    """
    if len(matrix) == 2:
        (a, b), (c, d) = matrix
        return [[d, -b], [-c, a]], a * d - b * c
    (a, b, c), (d, e, f), (g, h, i) = matrix
    adjugate = [[e * i - f * h, c * h - b * i, b * f - c * e],
                [f * g - d * i, a * i - c * g, c * d - a * f],
                [d * h - e * g, b * g - a * h, a * e - b * d]]
    return adjugate, a * adjugate[0][0] + b * adjugate[1][0] + c * adjugate[2][0]


def route_two(lags, span):
    """Route 2 (specification section 5, as RAT-174 amends it): the same choice and scores from the raw normal
    equations, in whole numbers until the choice is made.

    lags, span: as for route_one.  For each step, once: the uncentred normal-equation matrix of a constant, the
    cosine and (but at the Nyquist step) the sine, its adjugate A and determinant d (d = 0: the step is ineligible).
    For each number, its right-hand side r (its count and its sums of the columns at its lags): the explained sum of
    squares is (L r'Ar - count^2 d) / (L d), compared between steps by cross-multiplying whole numbers (denominator
    made positive); the largest wins, ties to the lowest step; only then the score
    Fraction((row 2 of A) . r * COSINE[0], d).
    Returns {number: (step, score as a Fraction)}, equal to route_one's when both are right.
    Refuses (MethodFailed) a number with no eligible step.
    """
    systems = []
    for step in range(lowest_step(span), NYQUIST_STEP + 1):
        cosines, sines = regressors(step, span)
        columns = [[1] * span, cosines] + ([] if sines is None else [sines])
        matrix = [[sum(a * b for a, b in zip(first, second)) for second in columns] for first in columns]
        adjugate, determinant = _adjugate_and_determinant(matrix)
        if determinant != 0:
            systems.append((step, columns, adjugate, determinant))
    chosen = {}
    for number, drawn in lags.items():
        count = len(drawn)
        best = None
        for step, columns, adjugate, determinant in systems:
            right = [sum(column[lag - 1] for lag in drawn) for column in columns]
            size = len(right)
            quadratic = sum(right[row] * sum(adjugate[row][col] * right[col] for col in range(size))
                            for row in range(size))
            numerator, denominator = span * quadratic - count * count * determinant, determinant * span
            if denominator < 0:
                numerator, denominator = -numerator, -denominator
            if best is None or numerator * best[2] > best[1] * denominator:
                best = (step, numerator, denominator, adjugate, right, determinant)
        if best is None:
            raise MethodFailed(f'{METHOD_ID}: number {number} has no eligible step over a span of {span} draws.')
        step, _, _, adjugate, right, determinant = best
        cosine_part = sum(adjugate[1][col] * right[col] for col in range(len(right)))
        chosen[number] = (step, Fraction(cosine_part * COSINE[0], determinant))
    return chosen


def span_of(rows, settings):
    """The number of latest draws a variant fits: all of them (span None) or its span.

    rows: view.simple_rows().  settings: the variant's line of VARIANTS.
    Returns a whole number, for example 104 for W104 with 300 earlier draws, or 300 for FULL.
    """
    return len(rows) if settings.span is None else min(len(rows), settings.span)


def compute(task, view) -> MethodOutput:
    """Compute every number's score for one target draw, from the draws before it only (route 1).

    task: the frozen MethodTask.  view: the permitted view.
    Returns a MethodOutput with one BarrelOutput a barrel, each a ScoredRanking of floats (the exact scores
    rounded once), no probability vector, for example
    MethodOutput(barrels={'MAIN': BarrelOutput(ranking=ScoredRanking({1: 0.0123..., ...})), ...});
    MethodOutput(barrels={}) with fewer earlier draws than the variant's minimum.
    Refuses (ValueError, from _config) a task not this family's; MethodFailed for a number with no eligible step.
    """
    settings = _config(task, view)
    rows = view.simple_rows()
    if len(rows) < settings.minimum_earlier_draws:
        return MethodOutput(barrels={})
    span = span_of(rows, settings)
    barrels = {}
    for barrel in get_profile(task.game_id).barrels:
        chosen = route_one(lags_by_number(_barrel_draws(rows, barrel.barrel_id), barrel.low, barrel.high, span), span)
        scores = {number: float(score) for number, (_, score) in chosen.items()}
        barrels[barrel.barrel_id] = BarrelOutput(ranking=ScoredRanking(scores), probability=None)
    return MethodOutput(barrels=barrels)


def verify(task, view, forecast, diagnostic) -> None:
    """Check the forecast record against route 2: the same score for every number, exactly.

    task, view: as for compute().  forecast: the record the engine built.  diagnostic: always None.
    Returns None when the record is right. Raises ValueError, naming the barrel, when it is not.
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
    span = span_of(rows, settings)
    for barrel in barrels:
        record = forecast['barrels'][barrel.barrel_id]
        try:
            chosen = route_two(lags_by_number(_barrel_draws(rows, barrel.barrel_id), barrel.low, barrel.high, span),
                               span)
        except MethodFailed as failure:
            raise ValueError(f'{METHOD_ID} check: the second route failed: {failure}') from failure
        wanted = [float(chosen[number][1]) for number in range(barrel.low, barrel.high + 1)]
        found = record['scores']
        if [type(score) for score in found] != [float] * len(wanted) or found != wanted:
            raise ValueError(f'{METHOD_ID} check: the scores of barrel {barrel.barrel_id} differ from the second '
                             f'route\'s.')
        if record['probability'] != {'kind': 'NONE'}:
            raise ValueError(f'{METHOD_ID} check: barrel {barrel.barrel_id} has a probability vector; this family '
                             f'publishes none.')
