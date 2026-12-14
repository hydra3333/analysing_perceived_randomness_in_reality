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
for _folder in (DEV_ROOT / 'deploy', DEV_ROOT / 'method_template', DEV_ROOT / 'src' / 'methods', DEV_ROOT / 'src'):
    if str(_folder) not in sys.path:
        sys.path.insert(0, str(_folder))

import diagnose                                             # noqa: E402  (after the path lines above)
from E_013 import core_v1 as e13                            # noqa: E402
from E_013.variants import VARIANTS as VARIANTS_13          # noqa: E402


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


if __name__ == '__main__':
    unittest.main()
