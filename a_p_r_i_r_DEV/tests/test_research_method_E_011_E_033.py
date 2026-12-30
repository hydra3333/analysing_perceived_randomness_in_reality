"""Tests of E_11 (Change-Point Segmented Propensities) and E_33 (each number's own rhythm).

Each test is named for the rule it proves; each rule has a planted fault that the test catches (decision log of the
build). All on invented draws; no test reads real results or lets the real updater run.
(doc/Predictive_Randomness_E33_E11_Method_Specification_v0_2.md, RAT-172, sections 3, 5, 6 and 8.)

Which of the project's own modules it uses
    E_011.core_v1                         the two routes, the prior and the indicator matrix
    E_033.core_v1                         the two routes, the regressors and the variants (route 2 as of
                                          RAT-174, against a frozen copy of the one before, kept here)
    _shared.wave_fit_v1                   COSINE, to build the pattern P of the known answers (unchanged)
    diagnose (method_template/)           main(): the template's interface check of each variant, on invented draws

What uses it
    The project's test suite.
"""
import sys
import unittest
from fractions import Fraction
from fractions import Fraction as F
from itertools import product
from pathlib import Path

import numpy

DEV_ROOT = Path(__file__).resolve().parents[1]
for _folder in (DEV_ROOT / 'infrastructure' / 'deploy', DEV_ROOT / 'method_template', DEV_ROOT / 'src' / 'methods',
                DEV_ROOT / 'src', DEV_ROOT):
    if str(_folder) not in sys.path:
        sys.path.insert(0, str(_folder))

import diagnose                                             # noqa: E402  (after the path lines above)
from E_011 import core_v1 as e11                            # noqa: E402
from E_033 import core_v1 as e33                            # noqa: E402
from _shared.wave_fit_v1 import COSINE                      # noqa: E402

# The Powerball main barrel's prior (fair rate 1/5, strength 2): a0 = 2/5, b0 = 8/5.
A0, B0 = 0.4, 1.6

# Specification section 6: (history of one number, hazard, the exact answer by enumerating every segmentation).
E11_KNOWN = (
    ((1,), F(1, 52), F(6, 13)),
    ((0,), F(1, 52), F(7, 52)),
    ((1, 0), F(1, 52), F(6207, 18200)),
    ((1, 1), F(1, 52), F(9223, 15600)),
    ((0, 0, 1), F(1, 52), F(2236421, 7795450)),
    ((1,), F(1, 208), F(121, 260)),
    ((0,), F(1, 208), F(139, 1040)),
    ((1, 0), F(1, 208), F(20107, 57824)),
    ((1, 1), F(1, 208), F(30091, 50336)),
    ((0, 0, 1), F(1, 208), F(138171623, 490321000)),
)


def enumerate_predictive(history, hazard, a0, b0):
    """The target's chance by summing over every segmentation, in exact fractions (independent of both routes).

    history: a tuple of 0/1, oldest first, for example (1, 0).  hazard, a0, b0: Fractions.
    Returns a Fraction, for example 6207/18200 for (1, 0) at hazard 1/52 with the prior (2/5, 8/5).
    """
    def sequence_chance(segment):
        chance, ones = F(1), 0
        for count, drawn in enumerate(segment):
            one = (a0 + ones) / (a0 + b0 + count)
            chance *= one if drawn else 1 - one
            ones += drawn
        return chance
    total, weighted = F(0), F(0)
    for cuts in product((0, 1), repeat=len(history) - 1):
        starts = [0] + [index + 1 for index, cut in enumerate(cuts) if cut]
        prior = F(1)
        for cut in cuts:
            prior *= hazard if cut else 1 - hazard
        segments = [history[start:end] for start, end in zip(starts, starts[1:] + [len(history)])]
        likelihood = F(1)
        for segment in segments:
            likelihood *= sequence_chance(segment)
        last = segments[-1]
        target = hazard * a0 / (a0 + b0) + (1 - hazard) * (a0 + sum(last)) / (a0 + b0 + len(last))
        total += prior * likelihood
        weighted += prior * likelihood * target
    return weighted / total


def one_number(history):
    """A one-number indicator matrix from a tuple of 0/1, for example (1, 0) -> [[1.0], [0.0]]."""
    return numpy.array(history, dtype=float)[:, None]


class E11KnownAnswersAndRoutes(unittest.TestCase):

    def test_both_routes_give_the_known_answers_of_section_6(self):
        for history, hazard, exact in E11_KNOWN:
            first = e11.predictive_by_forward_recursion(one_number(history), float(hazard), A0, B0)[0]
            second = e11.predictive_by_segment_recursion(one_number(history), float(hazard), A0, B0)[0]
            self.assertAlmostEqual(first, float(exact), places=14, msg=f'route 1 {history} {hazard}')
            self.assertAlmostEqual(second, float(exact), places=12, msg=f'route 2 {history} {hazard}')

    def test_every_run_length_is_kept_against_full_enumeration_of_twelve_draws(self):
        history = (0, 1, 0, 0, 0, 1, 1, 1, 0, 0, 1, 0)
        exact = enumerate_predictive(history, F(1, 52), F(2, 5), F(8, 5))
        first = e11.predictive_by_forward_recursion(one_number(history), 1.0 / 52.0, A0, B0)[0]
        self.assertAlmostEqual(first, float(exact), places=14)

    def test_the_two_routes_agree_within_the_tolerance_on_long_independent_binary_histories(self):
        rows = numpy.zeros((452, 35))
        for draw in range(452):
            rows[draw, [(draw * 3 + step * 5) % 35 for step in range(7)]] = 1.0
        rows[300:, 4] = 1.0
        for hazard in (1.0 / 52.0, 1.0 / 208.0):
            first = e11.predictive_by_forward_recursion(rows, hazard, A0, B0)
            second = e11.predictive_by_segment_recursion(rows, hazard, A0, B0)
            self.assertTrue(numpy.all(numpy.abs(first - second) <= e11.RELATIVE_TOLERANCE * numpy.abs(second)))

    def test_a_planted_rate_jump_raises_the_score_promptly(self):
        steady = tuple(1 if draw % 5 == 0 else 0 for draw in range(200))
        before = e11.predictive_by_forward_recursion(one_number(steady), 1.0 / 52.0, A0, B0)[0]
        after = e11.predictive_by_forward_recursion(one_number(steady + (1,) * 8), 1.0 / 52.0, A0, B0)[0]
        self.assertLess(before, 0.3)
        self.assertGreater(after, 0.6)

    def test_the_target_includes_the_chance_of_a_change_just_before_it(self):
        history = (1,) * 60
        first = e11.predictive_by_forward_recursion(one_number(history), 1.0 / 52.0, A0, B0)[0]
        ceiling = (A0 + 60) / (A0 + B0 + 60)
        self.assertLess(first, (1 - 1.0 / 52.0) * ceiling + (1.0 / 52.0) * 0.2 + 1e-12)

    def test_the_prior_is_centred_on_the_fair_rate_with_strength_two(self):
        self.assertEqual(e11.prior_of(0.2), (0.4, 1.6))
        self.assertEqual(e11.PRIOR_STRENGTH, 2.0)


    def test_every_fair_rate_and_hazard_matches_exact_enumeration(self):
        history = (0, 1, 0, 0, 1, 0, 0, 0, 1, 1)
        for selected, numbers in ((7, 35), (1, 20), (7, 47)):
            a0, b0 = e11.prior_of(selected / numbers)
            exact_prior = (F(2 * selected, numbers), F(2 * (numbers - selected), numbers))
            for hazard in (F(1, 52), F(1, 208)):
                exact = enumerate_predictive(history, hazard, *exact_prior)
                found = e11.predictive_by_forward_recursion(one_number(history), float(hazard), a0, b0)[0]
                self.assertAlmostEqual(found, float(exact), places=13, msg=f'{selected} of {numbers}, {hazard}')

    def test_an_earlier_draw_changes_the_score_and_identical_histories_tie_exactly(self):
        rows = numpy.array([[1, 1, 0], [0, 0, 0], [1, 1, 1], [0, 0, 0]], dtype=float)
        chances = e11.predictive_by_forward_recursion(rows, 1.0 / 52.0, A0, B0)
        self.assertEqual(chances[0], chances[1])
        changed = rows.copy()
        changed[0, 1] = 0.0
        self.assertNotEqual(e11.predictive_by_forward_recursion(changed, 1.0 / 52.0, A0, B0)[1], chances[1])

    def test_a_non_finite_second_route_is_a_verify_refusal_not_a_crash(self):
        def broken_route(history, hazard, a0, b0):
            return numpy.full(history.shape[1], numpy.nan)
        with self.assertRaises(ValueError):
            e11.second_route_chances([[1, 2, 3, 4, 5, 6, 7]] * 3, 1, 35, 7, 1.0 / 52.0, broken_route)
        with self.assertRaises(e11.MethodFailed):
            e11.barrel_chances([[1, 2, 3, 4, 5, 6, 7]] * 3, 1, 35, 7, 1.0 / 52.0, broken_route)


class E11InterfaceCheck(unittest.TestCase):

    def test_each_variant_passes_the_template_interface_check(self):
        for variant in ('BOCPD_H52_V1', 'BOCPD_H208_V1'):
            lines = []
            self.assertEqual(diagnose.main([f'E_011/{variant}'], say=lines.append), 0, '\n'.join(map(str, lines)))


def one_number_lags(history):
    """E_33's lags for one number from a 0/1 history indexed by lag - 1, for example [0, 1] -> {1: [2]}."""
    return {1: [lag for lag in range(1, len(history) + 1) if history[lag - 1]]}


# Specification section 6 for E_33: the pattern P (drawn at lag l exactly when COSINE[(26 l) mod 512] > 0) and the
# pinned exact answers, worked by an independent exact least-squares solve.
PATTERN = [1 if COSINE[(26 * lag) % 512] > 0 else 0 for lag in range(1, 106)]
E33_KNOWN = (
    ('alternating, last at lag 2', [1 if lag % 2 == 0 else 0 for lag in range(1, 105)], 104, 256, F(1, 2)),
    ('alternating, last at lag 1', [1 if lag % 2 == 1 else 0 for lag in range(1, 105)], 104, 256, F(-1, 2)),
    ('never drawn, 104', [0] * 104, 104, 10, F(0)),
    ('never drawn, 52', [0] * 52, 52, 20, F(0)),
    ('P, W104', PATTERN[:104], 104, 26, F(55976084600917637155500000, 87427372421440677476453563)),
    ('P, W52', PATTERN[:52], 52, 26, F(10882591541470138982456500000, 17095609258883456084753043277)),
    ('P lag 104 flipped, W104', PATTERN[:103] + [1 - PATTERN[103]], 104, 26,
     F(55563753670223227618150000, 87427372421440677476453563)),
    ('P, FULL over 105', PATTERN[:105], 105, 26, F(2308431571648826494103750000, 3596155600179600344083426987)),
)


class E33KnownAnswersAndRoutes(unittest.TestCase):

    def test_both_routes_give_the_pinned_steps_and_exact_scores_of_section_6(self):
        for name, history, span, step, score in E33_KNOWN:
            for route in (e33.route_one, e33.route_two):
                self.assertEqual(route(one_number_lags(history), span)[1], (step, score), f'{route.__name__} {name}')

    def test_the_span_ignores_draws_outside_it(self):
        flipped = PATTERN[:103] + [1 - PATTERN[103]]
        self.assertEqual(e33.route_one(one_number_lags(flipped[:52]), 52),
                         e33.route_one(one_number_lags(PATTERN[:52]), 52))

    def test_the_nyquist_step_has_no_sine_and_steps_start_at_two_whole_periods(self):
        self.assertIsNone(e33.regressors(256, 104)[1])
        self.assertIsNotNone(e33.regressors(255, 104)[1])
        self.assertEqual(min(e33.route_one(one_number_lags([0] * 104), 104)[1][0], 99), 10)

    def test_equal_explained_sums_go_to_the_lowest_step(self):
        self.assertEqual(e33.route_one(one_number_lags([1] * 104), 104)[1], (10, F(0)))

    def test_the_variants_spans_and_minimums(self):
        self.assertEqual([(v.span, v.minimum_earlier_draws) for v in e33.VARIANTS.values()],
                         [(None, 104), (104, 104), (52, 52)])

# ---- RAT-174: the route-2 optimisation. Below, E_033's route 2 as it was before RAT-174, copied unchanged (only its
# names prefixed reference_, its module references written e33., and one long line wrapped), the frozen reference. --

def reference_solve_by_elimination(matrix, right):
    """Solve a small linear system exactly by Gaussian elimination with row swaps; None if it is singular.

    matrix: a list of rows of whole numbers, for example [[104, 3, 0], ...].  right: a list of whole numbers.
    Returns a list of Fractions, for example [Fraction(1, 2), Fraction(1, 2000000)], or None.
    """
    size = len(matrix)
    rows = [[Fraction(value) for value in row] + [Fraction(target)] for row, target in zip(matrix, right)]
    for column in range(size):
        pivot = next((index for index in range(column, size) if rows[index][column] != 0), None)
        if pivot is None:
            return None
        rows[column], rows[pivot] = rows[pivot], rows[column]
        for index in range(size):
            if index != column and rows[index][column] != 0:
                factor = rows[index][column] / rows[column][column]
                rows[index] = [value - factor * base for value, base in zip(rows[index], rows[column])]
    return [rows[index][size] / rows[index][index] for index in range(size)]


def reference_route_two(lags, span):
    """Route 2 (specification section 5): the same choice and scores from the raw normal equations.

    lags, span: as for route_one.  For each number and step, the uncentred normal equations of the 0/1 history on
    a constant, the cosine and (but at the Nyquist step) the sine are solved by elimination; the explained sum of
    squares is b . X'y - (sum y)^2 / L; the largest wins, ties to the lowest step; the score is the cosine
    coefficient times COSINE[0].
    Returns {number: (step, score as a Fraction)}, equal to route_one's when both are right.
    Refuses (MethodFailed) a number with no eligible step.
    """
    chosen = {}
    systems = []
    for step in range(e33.lowest_step(span), e33.NYQUIST_STEP + 1):
        cosines, sines = e33.regressors(step, span)
        columns = [[1] * span, cosines] + ([] if sines is None else [sines])
        matrix = [[sum(a * b for a, b in zip(first, second)) for second in columns] for first in columns]
        systems.append((step, columns, matrix))
    for number, drawn in lags.items():
        count = len(drawn)
        best = None
        for step, columns, matrix in systems:
            right = [sum(column[lag - 1] for lag in drawn) for column in columns]
            solution = reference_solve_by_elimination(matrix, right)
            if solution is None:
                continue
            explained = sum(value * total for value, total in zip(solution, right)) - Fraction(count * count, span)
            if best is None or explained > best[1]:
                best = (step, explained, solution[1] * COSINE[0])
        if best is None:
            raise e33.MethodFailed(f'{e33.METHOD_ID}: number {number} has no eligible step over a span of '
                                   f'{span} draws.')
        chosen[number] = (best[0], best[2])
    return chosen


def invented_barrel(seed, draws, numbers, drawn):
    """An invented barrel's draws, oldest first, from a fixed seed (no real draws)."""
    generator = numpy.random.default_rng(seed)
    return [sorted((generator.choice(numbers, drawn, replace=False) + 1).tolist()) for _ in range(draws)]


class E33Route2Optimisation(unittest.TestCase):

    def test_the_new_route_two_equals_the_frozen_reference_and_route_one_on_every_barrel_configuration(self):
        cases = 0
        for seed, (drawn, numbers) in enumerate(((7, 35), (1, 20), (7, 47)) * 3):
            history = invented_barrel(seed, 104 + seed * 38, numbers, drawn)
            for span in (len(history), 104, 52):
                lags = e33.lags_by_number(history, 1, numbers, span)
                new = e33.route_two(lags, span)
                self.assertEqual(new, reference_route_two(lags, span), f'seed {seed}, span {span}')
                self.assertEqual(new, e33.route_one(lags, span), f'seed {seed}, span {span}')
                cases += 1
        self.assertGreaterEqual(cases, 24)

    def test_the_new_route_two_gives_the_pinned_answers(self):
        for name, history, span, step, score in E33_KNOWN:
            self.assertEqual(reference_route_two(one_number_lags(history), span)[1], (step, score), name)
            self.assertEqual(e33.route_two(one_number_lags(history), span)[1], (step, score), name)

    def test_the_adjugate_and_determinant(self):
        self.assertEqual(e33._adjugate_and_determinant([[2, 1], [1, 3]]), ([[3, -1], [-1, 2]], 5))
        matrix = [[2, 0, 1], [0, 3, 0], [1, 0, 2]]
        adjugate, determinant = e33._adjugate_and_determinant(matrix)
        self.assertEqual(determinant, 9)
        product = [[sum(adjugate[r][k] * matrix[k][c] for k in range(3)) for c in range(3)] for r in range(3)]
        self.assertEqual(product, [[9, 0, 0], [0, 9, 0], [0, 0, 9]])


class E33InterfaceCheck(unittest.TestCase):

    def test_each_variant_passes_the_template_interface_check(self):
        for variant in ('HARMONIC_OWN_FULL_V1', 'HARMONIC_OWN_W104_V1', 'HARMONIC_OWN_W52_V1'):
            lines = []
            self.assertEqual(diagnose.main([f'E_033/{variant}'], say=lines.append), 0, '\n'.join(map(str, lines)))


if __name__ == '__main__':
    unittest.main()
