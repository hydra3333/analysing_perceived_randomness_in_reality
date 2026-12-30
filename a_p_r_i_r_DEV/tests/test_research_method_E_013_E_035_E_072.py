"""Tests of E_13 (Latent State-Space Drift), E_35 (Singular Spectrum Analysis) and E_72 (Gap-Sequence Spline).

Each test is named for the rule it proves; each rule has a planted fault that the test catches (decision log of the
build). All on invented draws; no test reads real results or lets the real updater run.
(doc/Predictive_Randomness_E13_E35_E72_Method_Specification_v0_3.md, RAT-175, sections 3, 5, 6 and 8.)

Which of the project's own modules it uses
    E_013.core_v1, E_035.core_v1, E_072.core_v1   each family's routes and barrel_scores
    E_013.variants, E_035.variants, E_072.variants VARIANTS
    diagnose (method_template/)                   main(): the template's interface check of each variant

What uses it
    The project's test suite.
"""
import math
import sys
import unittest
from fractions import Fraction as F
from pathlib import Path
from unittest import mock

import numpy

DEV_ROOT = Path(__file__).resolve().parents[1]
for _folder in (DEV_ROOT / 'infrastructure' / 'deploy', DEV_ROOT / 'method_template', DEV_ROOT / 'src' / 'methods',
                DEV_ROOT / 'src', DEV_ROOT):
    if str(_folder) not in sys.path:
        sys.path.insert(0, str(_folder))

import diagnose                                             # noqa: E402  (after the path lines above)
from E_013 import core_v1 as e13                            # noqa: E402
from E_013.variants import VARIANTS as VARIANTS_13          # noqa: E402
from E_035 import core_v1 as e35                            # noqa: E402
from E_035.variants import VARIANTS as VARIANTS_35          # noqa: E402
from E_072 import core_v1 as e72                            # noqa: E402
from E_072.variants import VARIANTS as VARIANTS_72          # noqa: E402


def within(found, wanted, relative=1e-9, floor=1e-12):
    """True when found is within max(relative * |wanted|, floor) of wanted (the families' tolerance)."""
    return abs(found - wanted) <= max(relative * abs(wanted), floor)


def one_column(history):
    """A one-number history array from a list of 0/1, oldest first: shape (T, 1)."""
    return numpy.array(history, dtype=float)[:, None]


def hits(total, draws):
    """A 0/1 history of the given length with a 1 at each of the given draws (counted from 1)."""
    return [1 if t in draws else 0 for t in range(1, total + 1)]


# ---- E_13 ------------------------------------------------------------------------------------------------------

def exact_local_linear_trend(history, rate, memory):
    """An independent exact reference: the same filter in fractions (state 0, then a transition before draw 1).

    history: 0/1 values, oldest first.  rate: q as a Fraction.  memory: M.  Returns level(T|T) + slope(T|T).
    """
    mean = [F(rate), F(0)]
    cov = [[F(1), F(0)], [F(0), F(1, 52 ** 2)]]
    level_noise, slope_noise = F(1, memory ** 2), F(1, memory ** 4)
    for y in history:
        mean = [mean[0] + mean[1], mean[1]]
        cov = [[cov[0][0] + 2 * cov[0][1] + cov[1][1] + level_noise, cov[0][1] + cov[1][1]],
               [cov[0][1] + cov[1][1], cov[1][1] + slope_noise]]
        gain = [cov[0][0] / (cov[0][0] + 1), cov[1][0] / (cov[0][0] + 1)]
        innovation = F(y) - mean[0]
        mean = [mean[0] + gain[0] * innovation, mean[1] + gain[1] * innovation]
        cov = [[cov[0][0] - gain[0] * cov[0][0], cov[0][1] - gain[0] * cov[0][1]],
               [cov[1][0] - gain[1] * cov[0][0], cov[1][1] - gain[1] * cov[0][1]]]
    return mean[0] + mean[1]


ROUTES_13 = (e13.kalman_scores, e13.square_root_scores)

# The reviewer's counterexample (Powerball barrel, q = 1/20, M 208): the v0.1 information solve failed it.
COUNTEREXAMPLE = hits(52, {3, 10, 12, 22, 31})


class StateSpaceAnswers(unittest.TestCase):

    def test_both_routes_give_the_one_observation_pins(self):
        pins = {(52, 0): F(2703, 27050), (52, 1): F(8119, 13525),
                (208, 0): F(43248, 432725), (208, 1): F(259733, 432725)}
        for (memory, y), wanted in pins.items():
            self.assertEqual(exact_local_linear_trend([y], F(1, 5), memory), wanted)
            for route in ROUTES_13:
                self.assertTrue(within(route(one_column([y]), 0.2, memory)[0], float(wanted)), (route, memory, y))

    def test_both_routes_give_the_eight_draw_pin(self):
        history = [0, 1, 1, 0, 0, 0, 1, 0]
        pin52 = F(24705479465151097986492748348322547358757748089894867,
                  69812655090961214945032009650325173802167868529231565)
        self.assertEqual(exact_local_linear_trend(history, F(1, 5), 52), pin52)
        for memory, wanted in ((52, float(pin52)), (208, 0.3540943870649729)):
            for route in ROUTES_13:
                self.assertTrue(within(route(one_column(history), 0.2, memory)[0], wanted), (route, memory))

    def test_both_routes_pass_the_counterexample_against_the_exact_filter(self):
        wanted = float(exact_local_linear_trend(COUNTEREXAMPLE, F(1, 20), 208))
        self.assertTrue(within(wanted, 6.1173439199364276e-06, floor=0.0), wanted)
        for route in ROUTES_13:
            self.assertTrue(within(route(one_column(COUNTEREXAMPLE), 0.05, 208)[0], wanted), route)

    def test_the_integration_pins_on_all_three_barrels(self):
        cases = ((COUNTEREXAMPLE, 0.05, {52: -0.00041454809569412904, 208: 6.1173439199364276e-06}),
                 ([1 if t % 5 == 0 else 0 for t in range(1, 53)], 0.2,
                  {52: 0.20953586404135152, 208: 0.2099440122605741}),
                 ([1 if t % 7 == 3 else 0 for t in range(1, 53)], 7 / 47,
                  {52: 0.16974082218896858, 208: 0.16836242374573246}),
                 ([0] * 52, 0.2, {208: -0.005510464736821641}),
                 ([1] * 52, 0.2, {208: 1.0220418589472866}))
        for history, rate, pins in cases:
            for memory, wanted in pins.items():
                for route in ROUTES_13:
                    self.assertTrue(within(route(one_column(history), rate, memory)[0], wanted), (route, memory))

    def test_the_score_is_not_clipped_and_follows_the_trend(self):
        for route in ROUTES_13:
            self.assertLess(route(one_column([0] * 52), 0.2, 208)[0], 0.0)
            self.assertGreater(route(one_column([1] * 52), 0.2, 208)[0], 1.0)
            rising = [0] * 40 + [1] * 12
            self.assertGreater(route(one_column(rising), 0.2, 52)[0], route(one_column(rising[::-1]), 0.2, 52)[0])

    def test_the_routes_agree_on_invented_barrels_at_full_length(self):
        generator = numpy.random.default_rng(20261214)
        for numbers, selected, total in ((35, 7, 452), (20, 1, 452), (47, 7, 239), (35, 7, 1000)):
            histories = (generator.random((total, numbers)) < selected / numbers).astype(float)
            histories[:, 0], histories[:, 1], histories[:, 2] = 0.0, 1.0, 0.0
            histories[-1, 2] = 1.0
            for memory in (52, 208):
                first = e13.kalman_scores(histories, selected / numbers, memory)
                second = e13.square_root_scores(histories, selected / numbers, memory)
                for number in range(numbers):
                    self.assertTrue(within(first[number], second[number]), (numbers, total, memory, number))

    def test_the_barrel_uses_its_own_fair_rate(self):
        # Number 1 of a Powerball main barrel (7 of 35 drawn, q = 1/5) drawn at every 5th draw: the integration pin.
        selections = [[1, 2, 3, 4, 5, 6, 7] if t % 5 == 0 else [2, 3, 4, 5, 6, 7, 8] for t in range(1, 53)]
        for second in (False, True):
            scores = e13.barrel_scores(selections, 1, 35, 7, VARIANTS_13['LLT_MEMORY52_V1'], second_route=second)
            self.assertTrue(within(scores[1], 0.20953586404135152), scores[1])

    def test_a_non_finite_second_route_is_refused(self):
        with mock.patch.object(e13, 'square_root_scores', lambda h, r, m: numpy.full(h.shape[1], numpy.nan)):
            with self.assertRaises(e13.MethodFailed):
                e13.barrel_scores([[t % 20 + 1] for t in range(60)], 1, 20, 1, VARIANTS_13['LLT_MEMORY52_V1'],
                                  second_route=True)

    def test_the_variants_and_the_interface(self):
        self.assertEqual({name: (v.memory, v.minimum_earlier_draws) for name, v in VARIANTS_13.items()},
                         {'LLT_MEMORY52_V1': (52, 52), 'LLT_MEMORY208_V1': (208, 52)})
        self.assertEqual((e13.START_SLOPE_SCALE, e13.RELATIVE_TOLERANCE, e13.ABSOLUTE_FLOOR), (52, 1e-9, 1e-12))
        for variant in VARIANTS_13:
            lines = []
            self.assertEqual(diagnose.main([f'E_013/{variant}'], say=lines.append), 0, '\n'.join(map(str, lines)))


# ---- E_35 ------------------------------------------------------------------------------------------------------

ROUTES_35 = (e35.svd_score, e35.eigen_score)


def periodic(total, period):
    """A 0/1 history of the given length with a 1 at every draw t = 1 mod period (t counted from 1)."""
    return [1 if t % period == 1 else 0 for t in range(1, total + 1)]


class SpectrumAnswers(unittest.TestCase):

    def test_both_routes_give_the_pins_and_the_same_branch(self):
        rec, sep, zero = e35.RECURRENT, e35.NOT_SEPARATED, e35.ALL_ZERO
        cases = (('period 3, N 104', periodic(104, 3), {52: (0.0, rec), 26: (0.0, rec)}),
                 ('period 3, N 105', periodic(105, 3), {52: (1.0, rec), 26: (1.0, rec)}),
                 ('period 4, N 104', periodic(104, 4), {52: (0.25, sep), 26: (0.25, sep)}),
                 ('period 4, N 452', periodic(452, 4), {52: (0.25, sep), 26: (0.25, sep)}),
                 ('period 4, N 239', periodic(239, 4), {52: (60 / 239, sep), 26: (0.0, rec)}),
                 ('all zero', [0] * 104, {52: (0.0, zero), 26: (0.0, zero)}),
                 ('all one', [1] * 104, {52: (1.0, sep), 26: (1.0, sep)}),
                 ('alternation', [t % 2 for t in range(1, 105)], {52: (0.5, sep), 26: (0.5, sep)}),
                 ('one hit at the end', [0] * 103 + [1], {52: (1 / 104, sep), 26: (1 / 104, sep)}),
                 ('one hit at the start', [1] + [0] * 103, {52: (1 / 104, sep), 26: (1 / 104, sep)}),
                 ('(t^2 + 3t) mod 11 in (0, 4), N 120',
                  [1 if (t * t + 3 * t) % 11 in (0, 4) else 0 for t in range(1, 121)],
                  {52: (0.7290292763092545, rec), 26: (0.744843949538607, rec)}),
                 ('t mod 7 in (1, 3) or t mod 13 = 5, N 130',
                  [1 if t % 7 in (1, 3) or t % 13 == 5 else 0 for t in range(1, 131)],
                  {52: (0.46560527957819625, rec), 26: (0.3965278134243266, rec)}))
        for name, history, pins in cases:
            for embedding, (wanted, branch) in pins.items():
                for route in ROUTES_35:
                    score, found_branch = route(history, embedding, 3)
                    self.assertEqual(found_branch, branch, (name, embedding, route))
                    self.assertTrue(within(score, wanted), (name, embedding, route, score))

    def test_the_trajectory_matrix_indexing(self):
        history = list(range(1, 11))
        matrix = e35.trajectory_matrix(history, 4)
        self.assertEqual(matrix.shape, (4, 7))
        self.assertEqual((matrix[0, 0], matrix[3, 6], matrix[2, 1]), (1.0, 10.0, 4.0))

    def test_the_branch_tests_and_their_inclusive_thresholds(self):
        identity = numpy.eye(4)
        spread = numpy.array([1.0, 0.5, 0.25, 0.0])
        self.assertEqual(e35.branch(numpy.zeros(4), identity[:, :3], 3), (e35.ALL_ZERO, None))
        self.assertEqual(e35.branch(numpy.array([1.0, 0.5, 1e-6, 0.0]), identity[:, :3], 3)[0], e35.NOT_SEPARATED)
        self.assertEqual(e35.branch(numpy.array([1.0, 0.5, 2e-6, 0.0]), identity[:, :3], 3)[0], e35.RECURRENT)
        vertical = identity[:, [3, 0, 1]]
        self.assertEqual(e35.branch(spread, vertical, 3), (e35.NEAR_VERTICAL, 1.0))
        tilt = math.sqrt(1.0 - 2e-9)
        nearly = numpy.array([[0.0, 1.0, 0.0], [0.0, 0.0, 1.0], [math.sqrt(2e-9), 0.0, 0.0], [tilt, 0.0, 0.0]])
        self.assertEqual(e35.branch(spread, nearly, 3)[0], e35.RECURRENT)

    def test_the_routes_agree_on_invented_barrels_in_score_and_branch(self):
        generator = numpy.random.default_rng(14122026)
        for numbers, selected, total in ((35, 7, 452), (20, 1, 452), (47, 7, 239), (20, 1, 104)):
            histories = (generator.random((total, numbers)) < selected / numbers).astype(int)
            for embedding in (52, 26):
                for number in range(numbers):
                    first = e35.svd_score(histories[:, number], embedding, 3)
                    second = e35.eigen_score(histories[:, number], embedding, 3)
                    self.assertEqual(first[1], second[1], (numbers, total, embedding, number))
                    self.assertTrue(within(first[0], second[0]), (numbers, total, embedding, number))

    def test_a_materially_negative_eigenvalue_is_refused(self):
        original = numpy.linalg.eigh

        def bent(matrix):
            values, vectors = original(matrix)
            values[0] = -1e-6 * values[-1]
            return values, vectors
        with mock.patch.object(e35.numpy.linalg, 'eigh', bent):
            with self.assertRaises(e35.MethodFailed):
                e35.eigen_score(periodic(104, 3), 26, 3)

    def test_a_non_finite_second_route_is_refused(self):
        with mock.patch.object(e35, 'eigen_score', lambda h, e, c: (float('nan'), e35.RECURRENT)):
            with self.assertRaises(e35.MethodFailed):
                e35.barrel_scores([[t % 20 + 1] for t in range(110)], 1, 20, 1, VARIANTS_35['SSA_L26_R3_FULL_V1'],
                                  second_route=True)

    def test_the_variants_and_the_interface(self):
        self.assertEqual({name: (v.embedding, v.components, v.minimum_earlier_draws)
                          for name, v in VARIANTS_35.items()},
                         {'SSA_L52_R3_FULL_V1': (52, 3, 104), 'SSA_L26_R3_FULL_V1': (26, 3, 104)})
        self.assertEqual((e35.SEPARATION, e35.VERTICALITY, e35.NEGATIVE_EIGENVALUE, e35.RELATIVE_TOLERANCE,
                          e35.ABSOLUTE_FLOOR), (1e-6, 1e-9, 1e-9, 1e-9, 1e-12))
        for variant in VARIANTS_35:
            lines = []
            self.assertEqual(diagnose.main([f'E_035/{variant}'], say=lines.append), 0, '\n'.join(map(str, lines)))


# ---- E_72 ------------------------------------------------------------------------------------------------------

def cox_de_boor(index, degree, knots, x):
    """An independent exact B-spline value by the Cox-de Boor recursion (half-open intervals), in fractions."""
    if degree == 0:
        return F(1) if knots[index] <= x < knots[index + 1] else F(0)
    left = (x - knots[index]) / (knots[index + degree] - knots[index]) * cox_de_boor(index, degree - 1, knots, x)
    right = ((knots[index + degree + 1] - x) / (knots[index + degree + 1] - knots[index + 1])
             * cox_de_boor(index + 1, degree - 1, knots, x))
    return left + right


def exact_predicted_gap(gaps):
    """An independent exact reference for the spline's raw prediction: Cox-de Boor basis, normal equations solved by
    elimination in fractions. At the right end 1 + 4N (G divisible by 4) the standard knot values are used."""
    count = len(gaps)
    intervals = -(-count // 4)
    knots = [F(1 + 4 * j) for j in range(-3, intervals + 4)]
    size = intervals + 3

    basis = [[cox_de_boor(i, 3, knots, F(p)) for i in range(size)] for p in range(1, count + 1)]
    second = [[F(0)] * size for _ in range(size - 2)]
    for i in range(size - 2):
        second[i][i], second[i][i + 1], second[i][i + 2] = F(1), F(-2), F(1)
    matrix = [[sum(b[i] * b[j] for b in basis) + 100 * sum(d[i] * d[j] for d in second) for j in range(size)]
              + [sum(b[i] * g for b, g in zip(basis, gaps))] for i in range(size)]
    for col in range(size):
        pivot = next(r for r in range(col, size) if matrix[r][col] != 0)
        matrix[col], matrix[pivot] = matrix[pivot], matrix[col]
        for r in range(size):
            if r != col and matrix[r][col] != 0:
                factor = matrix[r][col] / matrix[col][col]
                matrix[r] = [a - factor * b for a, b in zip(matrix[r], matrix[col])]
    coefficients = [matrix[i][size] / matrix[i][i] for i in range(size)]
    target = F(count + 1)
    if target < knots[intervals + 3]:
        target_row = [cox_de_boor(i, 3, knots, target) for i in range(size)]
    else:                                 # G divisible by 4: the right end; cubic B-splines there are 1/6, 2/3, 1/6
        target_row = [F(0)] * intervals + [F(1, 6), F(2, 3), F(1, 6)]
    return sum(c * v for c, v in zip(coefficients, target_row))


# The exact rational pins of section 6 (the reviewer's and Claude's, agreeing).
GAP_PINS = (([5] * 6, F(5)),
            ([2, 4, 3, 7, 6, 9], F(78485844079642522867, 8119084909313843235)),
            ([9, 7, 6, 3, 2, 1], F(-9200225486367232028, 8119084909313843235)),
            ([8, 7, 6, 5, 4, 3, 2, 1], F(0)),
            ([3, 4, 5, 6, 7, 8, 9], F(10)),
            ([2, 3, 5, 8, 6, 4, 7, 9, 12], F(38526452309407031752, 3484271888608912215)),
            ([4, 6, 5, 9, 3, 7, 8, 2, 6, 10, 5, 7], None))


def history_of(appearances, total):
    """A 0/1 history of the given length with a 1 at each appearance (draws counted from 1)."""
    return hits(total, set(appearances))


class GapSplineAnswers(unittest.TestCase):

    def test_both_routes_give_the_exact_predicted_gaps(self):
        for gaps, wanted in GAP_PINS:
            exact = exact_predicted_gap(gaps)
            if wanted is not None:
                self.assertEqual(exact, wanted, gaps)
            for route in ('normal', 'lstsq'):
                self.assertTrue(within(e72.predicted_gap(gaps, route), float(exact)), (gaps, route))
        self.assertTrue(within(float(exact_predicted_gap(GAP_PINS[-1][0])), 6.95418220144601))

    def test_gaps_and_absence_from_the_full_history(self):
        self.assertEqual(e72.gaps_and_absence(history_of([10, 12, 16], 20)), ([2, 4], 4))
        self.assertEqual(e72.gaps_and_absence(history_of([3, 20], 20)), ([17], 0))
        self.assertEqual(e72.gaps_and_absence([0] * 52), ([], 52))

    def test_the_integration_pins(self):
        cases = ((history_of([10, 12, 16, 19, 26, 32, 41], 52), None, 0.21620582338233585),
                 (history_of(range(5, 61, 5), 60), None, math.log(1 / 5)),
                 (history_of(range(5, 61, 5), 64), None, 0.0))
        for history, latest, wanted in cases:
            for route in ('normal', 'lstsq'):
                self.assertTrue(within(e72.number_score(history, latest, 5.0, route), wanted), (wanted, route))

    def test_the_floor_and_the_26_27_boundary(self):
        appearances = [1, 41] + list(range(44, 120, 3))
        self.assertEqual((appearances[-1], len(appearances) - 1), (119, 27))
        history = history_of(appearances, 121)
        self.assertTrue(within(e72.predicted_gap(e72.gaps_and_absence(history)[0], 'normal'), 0.934691394314227))
        for route in ('normal', 'lstsq'):
            self.assertTrue(within(e72.number_score(history, None, 5.0, route), math.log(3)), route)
            self.assertTrue(within(e72.number_score(history, 26, 5.0, route), 0.0), route)
            # 26 gaps of 5 after a first gap of 40 span 130 draws: LAST26 counts gaps, not draws (h = 5, not n / k).
            spread = history_of([1] + list(range(41, 172, 5)), 173)
            self.assertTrue(within(e72.number_score(spread, 26, 20.0, route), math.log(3 / 5)), route)
            self.assertTrue(within(e72.number_score(history_of([1, 11, 18, 22, 24, 25, 26], 30), None, 5.0, route),
                                   math.log(5)), route)

    def test_the_5_6_boundary_and_the_fallback_on_each_barrel(self):
        five = history_of([10, 15, 20, 25, 30, 35], 52)                    # 5 gaps: the fallback
        six = history_of([10, 15, 20, 25, 30, 35, 40], 52)                  # 6 gaps: the spline (h = 5)
        for expected in (5.0, 20.0, 47 / 7):
            self.assertTrue(within(e72.number_score(five, None, expected, 'normal'), math.log(18 / expected)))
            self.assertTrue(within(e72.number_score(six, None, expected, 'normal'), math.log(13 / 5)))
            self.assertTrue(within(e72.number_score([0] * 52, None, expected, 'lstsq'), math.log(53 / expected)))

    def test_the_same_gaps_with_a_different_absence(self):
        early = history_of([5, 7, 11, 14, 21, 27, 36], 40)
        late = history_of([5, 7, 11, 14, 21, 27, 36], 52)
        self.assertEqual(e72.gaps_and_absence(early)[0], e72.gaps_and_absence(late)[0])
        self.assertTrue(within(e72.number_score(late, None, 5.0, 'normal') - e72.number_score(early, None, 5.0,
                                                                                              'normal'),
                               math.log(17 / 5)))

    def test_the_barrel_uses_its_expected_gap(self):
        selections = [[1, 2, 3, 4, 5, 6, 7] if t in (20, 40) else [8, 9, 10, 11, 12, 13, 14] for t in range(1, 53)]
        for second in (False, True):
            scores = e72.barrel_scores(selections, 1, 35, 7, VARIANTS_72['GAP_SPLINE_FULL_V1'], second_route=second)
            self.assertTrue(within(scores[1], math.log(13 / 5)), scores[1])
            self.assertTrue(within(scores[35], math.log(53 / 5)), scores[35])
        balls = [[t % 19 + 2] for t in range(1, 53)]                      # number 1 of the Powerball barrel never drawn
        for second in (False, True):
            scores = e72.barrel_scores(balls, 1, 20, 1, VARIANTS_72['GAP_SPLINE_LAST26_V1'], second_route=second)
            self.assertTrue(within(scores[1], math.log(53 / 20)), scores[1])

    def test_the_routes_agree_on_invented_barrels(self):
        generator = numpy.random.default_rng(72)
        for numbers, selected, total in ((35, 7, 452), (20, 1, 452), (47, 7, 239), (35, 7, 1000)):
            histories = (generator.random((total, numbers)) < selected / numbers).astype(int)
            for latest in (None, 26):
                for number in range(numbers):
                    column = histories[:, number].tolist()
                    first = e72.number_score(column, latest, numbers / selected, 'normal')
                    second = e72.number_score(column, latest, numbers / selected, 'lstsq')
                    self.assertTrue(within(first, second), (numbers, total, latest, number))

    def test_a_non_finite_prediction_is_refused_before_the_floor(self):
        with mock.patch.object(e72, 'predicted_gap', lambda gaps, route: float('nan')):
            with self.assertRaises(e72.MethodFailed):
                e72.number_score(history_of(range(5, 61, 5), 60), None, 5.0, 'lstsq')

    def test_the_variants_and_the_interface(self):
        self.assertEqual({name: (v.latest_gaps, v.minimum_earlier_draws) for name, v in VARIANTS_72.items()},
                         {'GAP_SPLINE_FULL_V1': (None, 52), 'GAP_SPLINE_LAST26_V1': (26, 52)})
        self.assertEqual((e72.MINIMUM_GAPS, e72.KNOT_SPACING, e72.PENALTY, e72.SHORTEST_GAP, e72.RELATIVE_TOLERANCE,
                          e72.ABSOLUTE_FLOOR), (6, 4, 100.0, 1.0, 1e-9, 1e-12))
        for variant in VARIANTS_72:
            lines = []
            self.assertEqual(diagnose.main([f'E_072/{variant}'], say=lines.append), 0, '\n'.join(map(str, lines)))


if __name__ == '__main__':
    unittest.main()
