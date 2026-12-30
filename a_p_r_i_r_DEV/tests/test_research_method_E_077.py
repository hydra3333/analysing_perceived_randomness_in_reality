"""Tests of E_77 (Mobius Memory: does a number keep a rhythm in which events act on one another?).

Each test is named for the rule it proves; each rule has a planted fault that a test catches (the build's decision
log entry). All on invented draws; no test reads real results or lets the real updater run.
(doc/Predictive_Randomness_E77_Method_Specification_v0_3.md, RAT-185, sections 2, 3, 3A, 4, 5, 6, 7 and 8.)

Both routes are floating point. Each route is run on its own and its outcome recorded (its scores, or its refusal)
before the two are compared: both refused, or both finite and within max(1e-9 relative, 1e-12) (E77-B01). Their
workings are compared too (readouts, G, V, and for the fourth variant B and the residual rows). The sense of
rotation is tested at the raw readouts of each route separately, never at the scores, which cannot show it. Known
answers A to G are the specification's (exact Gaussian rationals, compared as floats within 1e-12). The runs on
invented histories are evidence, not a guarantee.

Which of the project's own modules it uses
    E_077.core_v1      both routes of the four variants, their workings, compute and verify
    E_077.variants     VARIANTS and the three kinds
    diagnose (method_template/)   main(): the template's interface check of each variant
What uses it
    The project's test suite.
"""
import itertools
import math
import random
import sys
import unittest
from fractions import Fraction
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

import numpy as np

DEV_ROOT = Path(__file__).resolve().parents[1]
for _folder in (DEV_ROOT / 'infrastructure' / 'deploy', DEV_ROOT / 'method_template', DEV_ROOT / 'src' / 'methods',
                DEV_ROOT / 'src', DEV_ROOT):
    if str(_folder) not in sys.path:
        sys.path.insert(0, str(_folder))

import diagnose                                             # noqa: E402  (after the path lines above)
from E_077 import core_v1 as e77                            # noqa: E402
from E_077.variants import BEYOND, LINEAR, MOBIUS, VARIANTS  # noqa: E402
from research.method_api import MethodFailed                # noqa: E402

M26, M52, L52, BEY = 'MOBIUS_MEMORY26_V1', 'MOBIUS_MEMORY52_V1', 'LINEAR_MEMORY52_V1', 'MOBIUS_BEYOND_LINEAR52_V1'

# The real barrels' sizes (n, k): Powerball's main barrel, its ball, Oz Lotto's main barrel.
BARRELS = {'Powerball main': (35, 7), 'Powerball ball': (20, 1), 'Oz Lotto main': (47, 7)}

# The toy settings of known answers C, D, F and G (section 6): a quarter turn; Mobius boosts 1/2 and -1/4; the
# control d = 3/5 and -2/5, rho = 3/4.
TOY = {MOBIUS: (1j, 0.5, -0.25, 0.0), LINEAR: (1j, 0.6, -0.4, 0.75)}
THREE = [[0, 1], [1, 2], [2, 3]]
FOUR = THREE + [[0, 4]]
EIGHT = FOUR + [[1, 3], [0, 2], [3, 4], [1, 4]]

REFUSED = 'REFUSED'


def fr(text):
    """A Fraction from 'a/b' (or a whole number)."""
    return Fraction(text)


def gauss(real, imaginary):
    return complex(float(fr(real)), float(fr(imaginary)))


def invented(generator, size, drawn, total, low=0):
    """`total` invented draws of `drawn` distinct numbers from low .. low + size - 1, each sorted."""
    return [sorted(generator.sample(range(low, low + size), drawn)) for _ in range(total)]


def kind_settings(kind, scale=52):
    return SimpleNamespace(kind=kind, scale=scale, minimum_earlier_draws=104)


def outcomes(settings, draws, low, high, values=None):
    """Each route run on its own: (route 1's scores or REFUSED, route 2's scores or REFUSED)."""
    found = []
    for route in (e77.scores_by_route_1, e77.scores_by_route_2):
        try:
            found.append(route(settings, draws, low, high, values))
        except MethodFailed:
            found.append(REFUSED)
    return found


def within(first, second):
    return abs(first - second) <= max(1e-9 * max(abs(first), abs(second)), 1e-12)


def assert_outcomes_agree(case, first, second, message=None):
    """Both refused, or both finite and within the tolerance for every number. Returns 'refused' or 'scored'."""
    if first == REFUSED or second == REFUSED:
        case.assertTrue(first == REFUSED and second == REFUSED, ('one route refused, one scored', message))
        return 'refused'
    case.assertEqual(first.keys(), second.keys(), message)
    for number in first:
        a, b = first[number], second[number]
        case.assertTrue(math.isfinite(a) and math.isfinite(b), ('a score is not finite', message, number))
        case.assertTrue(within(a, b), (message, number, a, b))
    return 'scored'


def routes_agree(case, variant, draws, low, high, values=None):
    settings = VARIANTS[variant] if isinstance(variant, str) else variant
    first, second = outcomes(settings, draws, low, high, values)
    return assert_outcomes_agree(case, first, second, (variant, len(draws), low, high)), first


def residual_rows_route_1(draws, low, high, values=None):
    size, drawn = high - low + 1, len(draws[0])
    m = (values or {}).get(MOBIUS) or e77.variant_values(size, drawn, MOBIUS, 52)
    l_values = (values or {}).get(LINEAR) or e77.variant_values(size, drawn, LINEAR, 52)
    _, rows_m = e77.readouts_by_recurrence(draws, low, high, MOBIUS, m)
    _, rows_l = e77.readouts_by_recurrence(draws, low, high, LINEAR, l_values)
    places = [[number - low for number in draw] for draw in draws]
    b, rows = e77.residual_rows_plain(rows_m, rows_l, places, e77.variance_constant(size, drawn))
    return np.array(b), np.array(rows), np.array(rows_m), np.array(rows_l), places


def residual_rows_route_2(draws, low, high, values=None):
    size, drawn = high - low + 1, len(draws[0])
    m = (values or {}).get(MOBIUS) or e77.variant_values(size, drawn, MOBIUS, 52)
    l_values = (values or {}).get(LINEAR) or e77.variant_values(size, drawn, LINEAR, 52)
    _, features_m, table = e77.readouts_by_product(draws, low, high, MOBIUS, m)
    _, features_l, _ = e77.readouts_by_product(draws, low, high, LINEAR, l_values)
    b, rows = e77.residual_rows_arrays(features_m, features_l, table, e77.variance_constant(size, drawn))
    return b, rows, features_m, features_l, table


def stress_histories(size, drawn, length, generator):
    """The five stress histories of section 8 (places 0 .. size - 1)."""
    first, last = list(range(drawn)), list(range(size - drawn, size))
    five = invented(generator, size, drawn, 5)
    return {'constant': [first] * length,
            'alternating': ([first, last] * (length // 2 + 1))[:length],
            'constant, then another set': [first] * (length - 20) + [last] * 20,
            'a cycle of five sets': (five * (length // 5 + 1))[:length],
            'ordinary': invented(generator, size, drawn, length)}


class KnownAnswers(unittest.TestCase):
    """Section 6: exact values, compared as floats within 1e-12, by both routes."""

    def assert_close(self, found, wanted, message=None):
        self.assertEqual(len(found), len(wanted), message)
        for a, b in zip(found, wanted):
            self.assertLessEqual(abs(a - b), 1e-12, (message, a, b))

    def raw_target(self, draws, low, high, kind, values):
        """Each route's raw readouts at the target (before centring), separately."""
        raw_1, _ = e77.readouts_by_recurrence(draws, low, high, kind, values)
        raw_2, _, _ = e77.readouts_by_product(draws, low, high, kind, values)
        return raw_1[-1], list(raw_2[-1])

    def test_answers_a_and_b_the_reviewers_toy_the_same_counts_give_different_states_in_each_route(self):
        values = (1j, 0.4, -0.1, 0.0)
        history_a = [[0], [1], [1], [1], [1], [0], [1], [1]]          # drawn, four misses, drawn, two misses
        history_b = [[1], [0], [1], [1], [0], [1], [1], [1]]          # miss, drawn, two misses, drawn, three misses
        z_a = complex(-384156051349940, -284699115304560) / 728869537515041
        z_b = complex(-280127228509940, -438114999904560) / 767518038315041
        for history, z in ((history_a, z_a), (history_b, z_b)):
            for raw in self.raw_target(history, 0, 1, MOBIUS, values):
                self.assertLessEqual(abs(raw[0] - 1j * z), 1e-12, (history, raw[0]))
        self.assertGreater(abs(z_a - z_b), 0.1)

    def test_answer_c_a_whole_forecast_mobius_raw_readouts_g_v_beta_and_scores_in_each_route(self):
        raw = [gauss('3/13', '-17/26'), gauss('-75/164', '-101/164'), gauss('-51/164', '115/164'),
               gauss('51/325', '439/650'), gauss('255/916', '-17/458')]
        for found in self.raw_target(THREE, 0, 4, MOBIUS, TOY[MOBIUS]):
            self.assert_close([v.real for v in found] + [v.imag for v in found],
                              [v.real for v in raw] + [v.imag for v in raw], 'raw')
        _, rows = e77.readouts_by_recurrence(THREE, 0, 4, MOBIUS, TOY[MOBIUS])
        g, s = e77.sums_plain(rows, rows, THREE)
        self.assert_close(g, [float(fr('686184/1419925')), float(fr('1696587/5679700'))], 'G')
        self.assert_close([0.3 * s[0][0], 0.3 * s[0][1], 0.3 * s[1][1]],
                          [float(fr('287529400404/2016187005625')), float(fr('-50586512202/2016187005625')),
                           float(fr('14654539841841/32258992090000'))], 'V')
        self.assert_close(e77.fit_plain(g, s, 0.3, 'V'),
                          [float(fr('8189783720/2314348929')), float(fr('45405028420/53230025367'))], 'beta')
        scores = [float(fr(v)) for v in ('691575188020072/2165699068739973', '-4511565971108303/2165699068739973',
                                          '-318988918669981/721899689579991', '860389744065784/721899689579991',
                                          '2195788306900822/2165699068739973')]
        for route in (e77.scores_by_route_1, e77.scores_by_route_2):
            self.assert_close(list(route(kind_settings(MOBIUS), THREE, 0, 4, TOY).values()), scores, route.__name__)

    def test_answer_c_the_control_raw_readouts_g_v_beta_and_scores_in_each_route(self):
        raw = [gauss('3/10', '-59/80'), gauss('-9/20', '-59/80'), gauss('-9/20', '33/40'), gauss('3/10', '33/40'),
               gauss('3/10', '-7/40')]
        for found in self.raw_target(THREE, 0, 4, LINEAR, TOY[LINEAR]):
            self.assert_close([v.real for v in found] + [v.imag for v in found],
                              [v.real for v in raw] + [v.imag for v in raw], 'raw')
        _, features, table = e77.readouts_by_product(THREE, 0, 4, LINEAR, TOY[LINEAR])
        evidence, variance = e77.evidence_arrays(features, table, 0.3)
        self.assert_close(list(evidence), [0.6, 0.4], 'G')
        self.assert_close([variance[0, 0], variance[0, 1], variance[1, 1]], [81 / 400, -9 / 200, 18 / 25], 'V')
        for route in (e77.scores_by_route_1, e77.scores_by_route_2):
            self.assert_close(list(route(kind_settings(LINEAR), THREE, 0, 4, TOY).values()),
                              [82 / 213, -418 / 213, -56 / 71, 332 / 213, 172 / 213], route.__name__)

    def test_answer_d_eight_earlier_draws(self):
        mobius = [0.14036563311258465, -0.03766286399769759, 1.1076962386532891, -0.11699247205126512,
                  -1.0934065357169112]
        control = [float(fr(v)) for v in ('85715292843924433/92215296415983144', '27038483544653953/92215296415983144',
                                          '45869245947969029/46107648207991572', '-3944986625938417/15369216069330524',
                                          '-30137058088147657/15369216069330524')]
        for route in (e77.scores_by_route_1, e77.scores_by_route_2):
            self.assert_close(list(route(kind_settings(MOBIUS), EIGHT, 0, 4, TOY).values()), mobius, route.__name__)
            self.assert_close(list(route(kind_settings(LINEAR), EIGHT, 0, 4, TOY).values()), control, route.__name__)
        _, rows = e77.readouts_by_recurrence(EIGHT, 0, 4, MOBIUS, TOY[MOBIUS])
        g, s = e77.sums_plain(rows, rows, EIGHT)
        self.assert_close(e77.fit_plain(g, s, 0.3, 'V'), [1.0807309957627014, -0.9351313851165575], 'beta')
        _, rows = e77.readouts_by_recurrence(EIGHT, 0, 4, LINEAR, TOY[LINEAR])
        g, _ = e77.sums_plain(rows, rows, EIGHT)
        self.assert_close(g, [9369 / 5120, -74569 / 20480], 'G')

    def test_answer_f_the_fourth_variant_b_g_v_beta_and_scores_in_each_route(self):
        b_wanted = [float(fr(v)) for v in ('16828008/20162935', '37032/4032587', '-279594/20162935',
                                            '3191553/4032587')]
        b_1, rows_1, _, _, places = residual_rows_route_1(THREE, 0, 4, TOY)
        b_2, rows_2, _, _, table = residual_rows_route_2(THREE, 0, 4, TOY)
        self.assert_close(list(b_1.ravel()), b_wanted, 'B route 1')
        self.assert_close(list(b_2.ravel()), b_wanted, 'B route 2')
        g, s = e77.sums_plain(rows_1.tolist(), rows_1.tolist(), places)
        self.assert_close(g, [float(fr('-427056/20162935')), float(fr('-769863/80651740'))], 'G_b')
        self.assert_close([0.3 * s[0][0], 0.3 * s[0][1], 0.3 * s[1][1]],
                          [float(fr('62594861184/28629855479875')), float(fr('49784564898/28629855479875')),
                           float(fr('1034665746471/458077687678000'))], 'V_b')
        self.assert_close(e77.fit_plain(g, s, 0.3, 'V'), [float(fr('-207955/12744')), float(fr('13280/1593'))],
                          'beta_b')
        evidence, variance = e77.evidence_arrays(rows_2, table, 0.3)
        self.assert_close(list(evidence), g, 'G_b route 2')
        self.assert_close([variance[0, 0], variance[0, 1], variance[1, 1]],
                          [float(fr('62594861184/28629855479875')), float(fr('49784564898/28629855479875')),
                           float(fr('1034665746471/458077687678000'))], 'V_b route 2')
        self.assert_close(list(e77._solve_2(evidence, variance, 'V')),
                          [float(fr('-207955/12744')), float(fr('13280/1593'))], 'beta_b route 2')
        scores = [float(fr(v)) for v in ('-194041707181/245422451040', '55624852897/122711225520',
                                          '-31594943207/30677806380', '348624372049/245422451040',
                                          '-6536412503/122711225520')]
        for route in (e77.scores_by_route_1, e77.scores_by_route_2):
            self.assert_close(list(route(kind_settings(BEYOND), THREE, 0, 4, TOY).values()), scores, route.__name__)

    def test_answer_g_the_fourth_variant_longer(self):
        for draws, b_wanted, scores in (
                (FOUR, [0.822538002380748, 0.013418417373164779, 0.0035142300211260047, 0.8158089654442563],
                 [-1.0727098328128517, 1.580943751185402, 0.4077060495791231, -0.4765566914754059,
                  -0.43938327647626746]),
                (EIGHT, [0.9116902245843806, -0.0869985916774311, 0.07033777221210025, 0.8444439079431757],
                 [0.8884094205114238, 0.2690780569490671, -0.47088881161448576, -0.1676663933397092,
                  -0.5189322725062959])):
            self.assert_close(list(residual_rows_route_1(draws, 0, 4, TOY)[0].ravel()), b_wanted, 'B route 1')
            self.assert_close(list(residual_rows_route_2(draws, 0, 4, TOY)[0].ravel()), b_wanted, 'B route 2')
            for route in (e77.scores_by_route_1, e77.scores_by_route_2):
                self.assert_close(list(route(kind_settings(BEYOND), draws, 0, 4, TOY).values()), scores,
                                  (len(draws), route.__name__))

    def test_answer_e_no_rotation_gives_a_count_in_odds_in_each_route(self):
        generator = random.Random(771)
        draws = invented(generator, 35, 7, 40)
        p = 7 / 35
        eta = 1 / math.sqrt(26 * p * (1 - p))
        values = (1 + 0j, math.tanh(eta * (1 - p)), math.tanh(-eta * p), 0.0)
        wanted = [math.tanh(eta * sum((1 - p) if j in draw else -p for draw in draws)) for j in range(35)]
        for raw in self.raw_target(draws, 0, 34, MOBIUS, values):
            self.assertLessEqual(max(abs(complex(w) - v) for w, v in zip(raw, wanted)), 1e-12)


class TheRoutes(unittest.TestCase):
    """Section 5: each route on its own, then compared; their workings; stress; the floor and the guard."""

    def test_every_prefix_of_each_real_barrel_both_refused_or_both_scored_within_the_tolerance(self):
        generator = random.Random(7701)
        for name, (size, drawn) in BARRELS.items():
            draws = invented(generator, size, drawn, 120, low=1)
            for variant in VARIANTS:
                for cut in range(1, 121):
                    verdict, _ = routes_agree(self, variant, draws[:cut], 1, size)
                    if cut <= 2:
                        self.assertEqual(verdict, 'refused', (name, variant, cut))
                    if cut >= 5:
                        self.assertEqual(verdict, 'scored', (name, variant, cut))

    def test_every_six_draw_history_of_a_toy_barrel(self):
        sets = ([0, 1], [1, 2], [2, 3], [0, 4])
        tally = {}
        for combination in itertools.product(range(4), repeat=6):
            draws = [sets[i] for i in combination]
            for variant in VARIANTS:
                verdict, _ = routes_agree(self, variant, draws, 0, 4)
                tally[variant, verdict] = tally.get((variant, verdict), 0) + 1
        self.assertEqual(sum(tally.values()), 4 * 4096)
        for variant in (M26, M52, L52):
            self.assertEqual(tally.get((variant, 'scored')), 4096, variant)

    def test_the_routes_workings_agree_readouts_g_v_and_b_and_the_residual_rows(self):
        generator = random.Random(7702)
        for name, (size, drawn) in BARRELS.items():
            draws = invented(generator, size, drawn, 300, low=1)
            constant = e77.variance_constant(size, drawn)
            places = [[number - 1 for number in draw] for draw in draws]
            for kind in (MOBIUS, LINEAR):
                for scale in (26, 52):
                    values = e77.variant_values(size, drawn, kind, scale)
                    raw_1, rows_1 = e77.readouts_by_recurrence(draws, 1, size, kind, values)
                    raw_2, rows_2, table = e77.readouts_by_product(draws, 1, size, kind, values)
                    self.assertLess(np.abs(np.array(raw_1) - raw_2).max(), 1e-11, (name, kind, scale))
                    self.assertLess(np.abs(np.array(rows_1) - rows_2).max(), 1e-11, (name, kind, scale))
                    g, s = e77.sums_plain(rows_1, rows_1, places)
                    evidence, variance = e77.evidence_arrays(rows_2, table, constant)
                    self.assertLess(np.abs(np.array(g) - evidence).max(), 1e-11 * max(1, np.abs(evidence).max()))
                    self.assertLess(np.abs(constant * np.array(s) - variance).max(), 1e-11 * np.abs(variance).max())
            b_1, rows_1, _, _, places_1 = residual_rows_route_1(draws, 1, size)
            b_2, rows_2, _, _, table_2 = residual_rows_route_2(draws, 1, size)
            self.assertLess(np.abs(b_1 - b_2).max(), 1e-11, name)
            self.assertLess(np.abs(rows_1 - rows_2).max(), 1e-11, name)
            g, s = e77.sums_plain(rows_1.tolist(), rows_1.tolist(), places_1)       # the residual G and V
            evidence, variance = e77.evidence_arrays(rows_2, table_2, constant)
            self.assertLess(np.abs(np.array(g) - evidence).max(), 1e-11 * max(1, np.abs(evidence).max()), name)
            self.assertLess(np.abs(constant * np.array(s) - variance).max(), 1e-11 * np.abs(variance).max(), name)

    def test_stress_histories_at_104_and_1000_draws_every_variant(self):
        generator = random.Random(7703)
        for name, (size, drawn) in BARRELS.items():
            for length in (104, 1000):
                for label, draws in stress_histories(size, drawn, length, generator).items():
                    for variant in VARIANTS:
                        verdict, _ = routes_agree(self, variant, draws, 0, size - 1)
                        self.assertEqual(verdict, 'scored', (name, length, label, variant))

    def test_stress_histories_at_3000_draws_and_the_largest_modulus(self):
        # The first three variants on all five histories; the fourth on the ordinary one only (section 5: on
        # constant and alternating histories of 3,000 draws its routes come nearest the tolerance; disclosed).
        generator = random.Random(7704)
        largest = 0.0
        for name, (size, drawn) in BARRELS.items():
            for label, draws in stress_histories(size, drawn, 3000, generator).items():
                for variant in (M26, M52, L52) + ((BEY,) if label == 'ordinary' else ()):
                    verdict, _ = routes_agree(self, variant, draws, 0, size - 1)
                    self.assertEqual(verdict, 'scored', (name, label, variant))
                for scale in (26, 52):
                    values = e77.variant_values(size, drawn, MOBIUS, scale)
                    raw_1, _ = e77.readouts_by_recurrence(draws, 0, size - 1, MOBIUS, values)
                    raw_2, _, _ = e77.readouts_by_product(draws, 0, size - 1, MOBIUS, values)
                    largest = max(largest, max(abs(w) for row in raw_1 for w in row), float(np.abs(raw_2).max()))
        self.assertLessEqual(largest, 1 + e77.RIM_BOUND)

    def test_the_floor_of_the_rule_at_and_around_both_thresholds(self):
        self.assertFalse(e77._usable(1e-12, 1.0 * (1e-12 / 2) ** 2))
        self.assertTrue(e77._usable(1.0000001e-12, 1.0 * (1.0000001e-12 / 2) ** 2))
        self.assertFalse(e77._usable(1.0, 1e-9 * 0.5 * 0.5))
        self.assertTrue(e77._usable(1.0, 1.0000001e-9 * 0.25))
        self.assertFalse(e77._usable(1.0, 0.9999999e-9 * 0.25))
        for trace, determinant in ((-1.0, 0.25), (0.0, 0.0), (math.nan, 0.25), (1.0, math.nan)):
            self.assertFalse(e77._usable(trace, determinant), (trace, determinant))
        self.assertFalse(e77._usable(math.inf, math.inf))
        # each route's own fit, on contrived figures
        for s, refused in (([[0.0, 0.0], [0.0, 0.0]], True), ([[1.0, 1.0], [1.0, 1.0]], True),
                           ([[1.0, 0.0], [0.0, 1e-12]], True), ([[1.0, 0.0], [0.0, 1e-6]], False),
                           ([[math.nan, 0.0], [0.0, 1.0]], True), ([[1.0, 0.2], [0.2, 2.0]], False)):
            for fit in (lambda: e77.fit_plain([1.0, 1.0], s, 1.0, 'V'),
                        lambda: e77._solve_2(np.array([1.0, 1.0]), np.array(s), 'V')):
                if refused:
                    with self.assertRaises(MethodFailed, msg=s):
                        fit()
                else:
                    self.assertTrue(all(math.isfinite(v) for v in fit()), s)
        # one and two earlier draws refused by both routes, three scored, for the first three variants
        for variant in (M26, M52, L52):
            for name, (size, drawn) in BARRELS.items():
                draws = invented(random.Random(3), size, drawn, 3)
                self.assertEqual([routes_agree(self, variant, draws[:cut], 0, size - 1)[0] for cut in (1, 2, 3)],
                                 ['refused', 'refused', 'scored'], (variant, name))

    def test_the_guard_refuses_in_both_routes(self):
        draws = invented(random.Random(5), 35, 7, 60)
        rotation = e77.variant_values(35, 7, MOBIUS, 52)[0]
        for label, values in (('a boost of 1.5, not a map of the disk', (rotation, 1.5, -0.07, 0.0)),
                              ('a boost of exactly 1 with the rotation -1', (-1.0 + 0j, 1.0, -1.0, 0.0)),
                              ('a boost that is not a number', (rotation, math.nan, -0.07, 0.0))):
            for readouts in (e77.readouts_by_recurrence, e77.readouts_by_product):
                with self.assertRaises(MethodFailed, msg=(label, readouts.__name__)):
                    readouts(draws, 0, 34, MOBIUS, values)
        for readouts in (e77.readouts_by_recurrence, e77.readouts_by_product):
            with self.assertRaises(MethodFailed, msg=readouts.__name__):
                readouts(draws, 0, 34, LINEAR, (rotation, math.inf, -0.2, 0.98))

    def test_no_leakage_later_draws_leave_every_earlier_origin_alone(self):
        generator = random.Random(7705)
        common = invented(generator, 35, 7, 120)
        first = common + invented(generator, 35, 7, 15)
        second = common + invented(generator, 35, 7, 15)
        cut = len(common) + 1                       # origins 0 .. len(common): formed before draw len(common)
        for kind in (MOBIUS, LINEAR):
            values = e77.variant_values(35, 7, kind, 52)
            self.assertEqual(e77.readouts_by_recurrence(first, 0, 34, kind, values)[1][:cut],
                             e77.readouts_by_recurrence(second, 0, 34, kind, values)[1][:cut])
            self.assertTrue(np.array_equal(e77.readouts_by_product(first, 0, 34, kind, values)[1][:cut],
                                           e77.readouts_by_product(second, 0, 34, kind, values)[1][:cut]))
            # the target's readouts after `common` are those the longer history meets at that origin: a draw is
            # scored before it is taken into the states
            self.assertEqual(e77.readouts_by_recurrence(common, 0, 34, kind, values)[1][-1],
                             e77.readouts_by_recurrence(first, 0, 34, kind, values)[1][len(common)])
        # the fourth variant's B for the target after `common` is fitted over the origins before it only: the
        # rows of the longer history at those origins, less B times the control's, are those of `common`
        for route in (residual_rows_route_1, residual_rows_route_2):
            b_common, rows_common, _, _, _ = route(common, 0, 34)
            _, _, fm, fl, _ = route(first, 0, 34)
            self.assertLess(np.abs(rows_common - (fm[:cut] - fl[:cut] @ b_common.T)).max(), 1e-14, route.__name__)

    def test_a_fault_in_route_1s_final_arithmetic_alone_is_refused_by_verify(self):
        # E75-B01's lesson: route 2 writes its own final arithmetic. With route 1's made wrong in scale or sign for
        # both compute and verify, verify must still refuse; it would not if route 2 shared it.
        real = e77._fit_and_score_1
        faults = {'scale': lambda scores: {j: score * 1.5 for j, score in scores.items()},
                  'sign': lambda scores: {j: -score for j, score in scores.items()}}
        for variant in VARIANTS:
            for name, fault in faults.items():
                with mock.patch.object(e77, '_fit_and_score_1', lambda *a, f=fault: f(real(*a))):
                    task, view, record = Refusals().a_clean_record(variant)
                    with self.assertRaisesRegex(ValueError, "is not the second route's", msg=(variant, name)):
                        e77.verify(task, view, record, None)


class TheFourthVariant(unittest.TestCase):
    """Sections 2.6, 3A and 5: what Mobius 52 holds beyond the control."""

    def test_the_residual_rows_are_uncorrelated_with_the_control_and_the_identities_hold(self):
        generator = random.Random(7706)
        for name, (size, drawn) in BARRELS.items():
            draws = invented(generator, size, drawn, 300)
            constant = e77.variance_constant(size, drawn)
            total = len(draws)
            for b, rows, fm, fl in (residual_rows_route_1(draws, 0, size - 1)[:4],
                                    residual_rows_route_2(draws, 0, size - 1)[:4]):
                cross = np.einsum('tja,tjb->ab', rows[:total], fl[:total])
                bound = math.sqrt(np.einsum('tja,tja->', rows[:total], rows[:total])
                                  * np.einsum('tja,tja->', fl[:total], fl[:total]))
                self.assertLess(np.abs(cross).max(), 1e-12 * bound, name)
                _, _, table = e77.readouts_by_product(draws, 0, size - 1, MOBIUS,
                                                      e77.variant_values(size, drawn, MOBIUS, 52))
                g_b, v_b = e77.evidence_arrays(rows, table, constant)
                g_m, v_mm = e77.evidence_arrays(fm, table, constant)
                g_l, v_ll = e77.evidence_arrays(fl, table, constant)
                v_ml = constant * np.einsum('tja,tjb->ab', fm[:total], fl[:total])
                self.assertLess(np.abs(g_b - (g_m - b @ g_l)).max(), 1e-10 * max(1, np.abs(g_m).max()), name)
                self.assertLess(np.abs(v_b - (v_mm - b @ v_ml.T)).max(), 1e-10 * np.abs(v_mm).max(), name)
                f4 = np.concatenate([fm, fl], axis=2)
                g4, v4 = e77.evidence_arrays(f4, table, constant)
                q_joint = float(g4 @ np.linalg.solve(v4, g4))
                q_control = float(g_l @ np.linalg.solve(v_ll, g_l))
                q_b = float(g_b @ np.linalg.solve(v_b, g_b))
                self.assertLess(abs(q_b - (q_joint - q_control)), 1e-9 * max(1.0, q_joint), name)

    def fixture_outcomes(self, features_m, features_l, draws, size, drawn):
        """Both routes' outcomes on feature tables given directly (route 1 as lists, route 2 as arrays)."""
        constant = e77.variance_constant(size, drawn)
        places = [list(draw) for draw in draws]
        table = np.zeros((len(draws), size))
        for t, draw in enumerate(draws):
            table[t, draw] = 1.0
        found = []
        try:
            _, rows = e77.residual_rows_plain(features_m.tolist(), features_l.tolist(), places, constant)
            found.append(e77._fit_and_score_1(rows, places, constant, 0))
        except MethodFailed:
            found.append(REFUSED)
        try:
            _, rows = e77.residual_rows_arrays(features_m, features_l, table, constant)
            found.append(e77._fit_and_score_2(rows, table, constant, 0))
        except MethodFailed:
            found.append(REFUSED)
        return found

    def test_refusal_fixtures_copies_of_the_control_are_refused_by_both_routes_and_real_differences_scored(self):
        generator = np.random.default_rng(5)
        base = generator.normal(size=(61, 35, 2)) * 0.3
        base -= base.mean(axis=1, keepdims=True)
        other = generator.normal(size=(61, 35, 2)) * 0.3
        other -= other.mean(axis=1, keepdims=True)
        turn = np.array([[0.6, -0.8], [0.8, 0.6]])
        draws = invented(random.Random(5), 35, 7, 60)
        for label, features_m, wanted in (('an exact copy', base.copy(), 'refused'), ('twice', 2 * base, 'refused'),
                                          ('turned and stretched', base @ (3 * turn).T, 'refused'),
                                          ('plus a thousandth of another', base + 1e-3 * other, 'scored'),
                                          ('plus another', base + other, 'scored'), ('another', other, 'scored')):
            first, second = self.fixture_outcomes(features_m, base, draws, 35, 7)
            self.assertEqual(assert_outcomes_agree(self, first, second, label), wanted, label)
        # a control whose own V cannot be inverted (nought everywhere, or along one line): refused by both routes
        line = base.copy()
        line[:, :, 1] = 0.0
        for label, control in (('a control of noughts', np.zeros_like(base)), ('a control along one line', line)):
            first, second = self.fixture_outcomes(other, control, draws, 35, 7)
            self.assertEqual(assert_outcomes_agree(self, first, second, label), 'refused', label)
        # Near a copy (a hundred-thousandth of another table) the routes may disagree: the specification discloses
        # it. Whatever each route does, it refuses or gives finite scores; a disagreement is refused by verify.
        for outcome in self.fixture_outcomes(base + 1e-5 * other, base, draws, 35, 7):
            self.assertTrue(outcome == REFUSED or all(math.isfinite(v) for v in outcome.values()))

    def test_a_failed_solve_in_route_2_is_a_refusal(self):
        draws = invented(random.Random(7712), 35, 7, 150)
        with mock.patch.object(e77.numpy.linalg, 'solve', side_effect=np.linalg.LinAlgError('planted')):
            for variant in (M52, L52, BEY):
                with self.assertRaisesRegex(MethodFailed, 'the solve failed', msg=variant):
                    e77.scores_by_route_2(VARIANTS[variant], draws, 0, 34)

    def test_b_is_fitted_afresh_for_every_forecast(self):
        generator = random.Random(7707)
        first, second = invented(generator, 35, 7, 150), invented(generator, 35, 7, 150)
        for route in (e77.scores_by_route_1, e77.scores_by_route_2):
            alone = route(VARIANTS[BEY], second, 0, 34)
            route(VARIANTS[BEY], first, 0, 34)
            self.assertEqual(route(VARIANTS[BEY], second, 0, 34), alone, route.__name__)
        self.assertGreater(np.abs(residual_rows_route_1(first, 0, 34)[0]
                                  - residual_rows_route_1(second, 0, 34)[0]).max(), 1e-6)


class Properties(unittest.TestCase):
    """Section 2.2."""

    def test_the_disk_identity_holds_at_every_move(self):
        draws = invented(random.Random(7708), 20, 1, 200)
        values = e77.variant_values(20, 1, MOBIUS, 26)
        rotation, drawn_value, missed_value, _ = values
        raw, _ = e77.readouts_by_recurrence(draws, 0, 19, MOBIUS, values)
        worst = 0.0
        for t, draw in enumerate(draws):
            for j in range(20):
                w, after = raw[t][j], raw[t + 1][j] / rotation
                a = drawn_value if j in draw else missed_value
                left = 1 - abs(after) ** 2
                right = (1 - a * a) * (1 - abs(w) ** 2) / abs(1 + a * w) ** 2
                worst = max(worst, abs(left - right))
        self.assertLess(worst, 1e-13)

    def test_the_weak_limit_is_the_unfaded_wave_and_the_difference_falls_as_eta_squared(self):
        draws = invented(random.Random(7709), 35, 7, 60)
        p = 0.2
        rotation = e77.variant_values(35, 7, MOBIUS, 52)[0]
        unfaded, _ = e77.readouts_by_recurrence(draws, 0, 34, LINEAR, (rotation, 1 - p, -p, 1.0))
        gaps = []
        for scale in (5200, 520000):
            eta = 1 / math.sqrt(scale * p * (1 - p))
            raw, _ = e77.readouts_by_recurrence(draws, 0, 34, MOBIUS,
                                                (rotation, math.tanh(eta * (1 - p)), math.tanh(-eta * p), 0.0))
            gaps.append(max(abs(w / eta - v) for w, v in zip(raw[-1], unfaded[-1])))
        self.assertTrue(50 < gaps[0] / gaps[1] < 200, gaps)

    def test_the_conjugate_rotation_conjugates_each_routes_raw_states_and_leaves_the_scores(self):
        generator = random.Random(7710)
        for name, (size, drawn) in BARRELS.items():
            draws = invented(generator, size, drawn, 150)
            for variant, settings in VARIANTS.items():
                values = {kind: e77.variant_values(size, drawn, kind, settings.scale) for kind in (MOBIUS, LINEAR)}
                turned = {kind: (v[0].conjugate(),) + v[1:] for kind, v in values.items()}
                self.assertEqual(e77.scores_by_route_1(settings, draws, 0, size - 1, values),
                                 e77.scores_by_route_1(settings, draws, 0, size - 1, turned), (name, variant))
                second = e77.scores_by_route_2(settings, draws, 0, size - 1, values)
                second_turned = e77.scores_by_route_2(settings, draws, 0, size - 1, turned)
                self.assertTrue(all(within(second[j], second_turned[j]) for j in second), (name, variant))
            for kind in (MOBIUS, LINEAR):
                values = e77.variant_values(size, drawn, kind, 52)
                turned = (values[0].conjugate(),) + values[1:]
                raw, _ = e77.readouts_by_recurrence(draws, 0, size - 1, kind, values)
                raw_turned, _ = e77.readouts_by_recurrence(draws, 0, size - 1, kind, turned)
                self.assertEqual([[w.conjugate() for w in row] for row in raw], raw_turned, (name, kind))
                array, _, _ = e77.readouts_by_product(draws, 0, size - 1, kind, values)
                array_turned, _, _ = e77.readouts_by_product(draws, 0, size - 1, kind, turned)
                self.assertLess(np.abs(np.conj(array) - array_turned).max(), 1e-12, (name, kind))

    def test_renaming_the_numbers_renames_route_1s_scores_to_the_bit_and_equal_histories_tie(self):
        generator = random.Random(7711)
        for name, (size, drawn) in BARRELS.items():
            draws = invented(generator, size, drawn, 150)
            order = list(range(size))
            generator.shuffle(order)
            renamed = [sorted(order[j] for j in draw) for draw in draws]
            for variant, settings in VARIANTS.items():
                a = e77.scores_by_route_1(settings, draws, 0, size - 1)
                b = e77.scores_by_route_1(settings, renamed, 0, size - 1)
                self.assertTrue(all(a[j] == b[order[j]] for j in range(size)), (name, variant))
        # two numbers with the same record get the same score, exactly
        draws = [sorted({0, 1} | set(generator.sample(range(2, 35), 5))) if t % 3 else
                 sorted(generator.sample(range(2, 35), 7)) for t in range(150)]
        for variant, settings in VARIANTS.items():
            scores = e77.scores_by_route_1(settings, draws, 0, 34)
            self.assertEqual(scores[0], scores[1], variant)


class Refusals(unittest.TestCase):
    """Sections 4 and 7, and the interface."""

    def task_and_view(self, variant, game, rows, target):
        task = SimpleNamespace(method_id='E_77', variant_id=variant, observation_view='UNORDERED_SET',
                               include_dates=False, game_id=game, target_draw_number=target)
        view = SimpleNamespace(game_id=game, method_id='E_77', variant_id=variant, target=target,
                               kind='UNORDERED_SET', draw_date=None,
                               draw_number=list(range(target - len(rows), target)), simple_rows=lambda: rows)
        return task, view

    def test_the_public_minimum_is_104_earlier_draws_in_both_games_for_every_variant(self):
        generator = random.Random(104)
        for variant in VARIANTS:
            for game, rows_of, wanted_barrels in (
                    ('POWERBALL', lambda: {'main': sorted(generator.sample(range(1, 36), 7)),
                                           'powerball': generator.randint(1, 20)}, {'MAIN', 'POWERBALL'}),
                    ('OZLOTTO', lambda: {'main': sorted(generator.sample(range(1, 48), 7))}, {'MAIN'})):
                for earlier, wanted in ((103, set()), (104, wanted_barrels)):
                    task, view = self.task_and_view(variant, game, [rows_of() for _ in range(earlier)],
                                                    2000 + earlier)
                    self.assertEqual(set(e77.compute(task, view).barrels), wanted, (variant, game, earlier))

    def a_clean_record(self, variant):
        generator = random.Random(9)
        rows = [{'main': sorted(generator.sample(range(1, 36), 7)), 'powerball': generator.randint(1, 20)}
                for _ in range(110)]
        task, view = self.task_and_view(variant, 'POWERBALL', rows, 3000)
        output = e77.compute(task, view)
        record = {'record_status': 'PREDICTION_AVAILABLE', 'barrels': {
            barrel: {'scores': [output.barrels[barrel].ranking.scores[number] for number in sorted(
                output.barrels[barrel].ranking.scores)], 'probability': {'kind': 'NONE'}} for barrel in output.barrels}}
        return task, view, record

    def test_verify_accepts_its_own_record_and_refuses_an_altered_or_non_finite_score_for_every_variant(self):
        for variant in VARIANTS:
            task, view, record = self.a_clean_record(variant)
            self.assertIsNone(e77.verify(task, view, record, None), variant)
            score = record['barrels']['MAIN']['scores'][3]
            record['barrels']['MAIN']['scores'][3] = score * (1 + 1e-6) + 1e-9
            with self.assertRaisesRegex(ValueError, "barrel MAIN number 4: .* is not the second route's"):
                e77.verify(task, view, record, None)
            record['barrels']['MAIN']['scores'][3] = math.nan
            with self.assertRaisesRegex(ValueError, 'one finite float a number'):
                e77.verify(task, view, record, None)

    def test_verify_turns_the_second_routes_methodfailed_into_valueerror(self):
        for variant in VARIANTS:
            task, view, record = self.a_clean_record(variant)
            planted = MethodFailed('planted for the test')
            with mock.patch.object(e77, 'scores_by_route_2', side_effect=planted) as route:
                with self.assertRaisesRegex(ValueError, 'the second route failed: planted for the test') as caught:
                    e77.verify(task, view, record, None)
            self.assertIs(caught.exception.__cause__, planted)
            self.assertEqual(route.call_count, 1)
            self.assertIsNone(e77.verify(task, view, record, None))

    def test_a_task_for_another_method_id_and_malformed_draws_are_refused(self):
        task, view, _ = self.a_clean_record(M52)
        with self.assertRaises(ValueError):
            e77.compute(SimpleNamespace(**{**vars(task), 'method_id': 'E_077'}), view)
        for draws, low, high in (([[1, 1]], 1, 5), ([[1, 2], [3]], 1, 5), ([[0, 1]], 1, 5), ([[1]], 1, 1),
                                 ([], 1, 5), ([[1, 2, 3, 4, 5]], 1, 5)):
            for route in (e77.scores_by_route_1, e77.scores_by_route_2):
                for settings in VARIANTS.values():
                    with self.assertRaises(ValueError, msg=(draws, low, high, settings)):
                        route(settings, draws, low, high)

    def test_the_variants_the_constants_and_the_interface(self):
        self.assertEqual({name: (v.kind, v.scale, v.minimum_earlier_draws) for name, v in VARIANTS.items()},
                         {M26: (MOBIUS, 26, 104), M52: (MOBIUS, 52, 104), L52: (LINEAR, 52, 104),
                          BEY: (BEYOND, 52, 104)})
        self.assertEqual((e77.METHOD_ID, e77.OBSERVATION_VIEW, e77.FEWEST_NUMBERS), ('E_77', 'UNORDERED_SET', 2))
        self.assertEqual((e77.TRACE_FLOOR, e77.SHAPE_FLOOR, e77.RIM_BOUND, e77.RELATIVE_TOLERANCE,
                          e77.ABSOLUTE_FLOOR), (1e-12, 1e-9, 1e-9, 1e-9, 1e-12))
        # the settings of section 2.1 (four decimals)
        for (size, drawn), rows in (((35, 7), ((26, 0.3733, -0.0977), (52, 0.2705, -0.0692))),
                                    ((20, 1), ((26, 0.6936, -0.0450), (52, 0.5402, -0.0318))),
                                    ((47, 7), ((26, 0.4372, -0.0819), (52, 0.3199, -0.0579)))):
            for scale, a_drawn, a_missed in rows:
                values = e77.variant_values(size, drawn, MOBIUS, scale)
                self.assertEqual((round(values[1], 4), round(values[2], 4)), (a_drawn, a_missed), (size, scale))
        self.assertEqual(e77.variant_values(35, 7, LINEAR, 52)[1:], (0.8, -0.2, 1 - 1 / 52))
        for (size, drawn) in BARRELS.values():                  # one turn every n / k draws, the same for all kinds
            for kind in (MOBIUS, LINEAR):
                rotation = e77.variant_values(size, drawn, kind, 52)[0]
                self.assertLess(abs(rotation - complex(math.cos(2 * math.pi * drawn / size),
                                                       math.sin(2 * math.pi * drawn / size))), 1e-15, (size, kind))
        for variant in VARIANTS:
            lines = []
            self.assertEqual(diagnose.main([f'E_077/{variant}'], say=lines.append), 0, '\n'.join(map(str, lines)))


if __name__ == '__main__':
    unittest.main()
