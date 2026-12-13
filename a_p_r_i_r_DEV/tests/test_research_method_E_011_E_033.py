"""Tests of E_11 (Change-Point Segmented Propensities) and, when it is built, E_33 (each number's own rhythm).

Each test is named for the rule it proves; each rule has a planted fault that the test catches (decision log of the
build). All on invented draws; no test reads real results or lets the real updater run.
(doc/Predictive_Randomness_E33_E11_Method_Specification_v0_2.md, RAT-172, sections 3, 5, 6 and 8.)

Which of the project's own modules it uses
    E_011.core_v1                         the two routes, the prior and the indicator matrix
    diagnose (method_template/)           main(): the template's interface check of each variant, on invented draws

What uses it
    The project's test suite.
"""
import sys
import unittest
from fractions import Fraction as F
from itertools import product
from pathlib import Path

import numpy

DEV_ROOT = Path(__file__).resolve().parents[1]
for _folder in (DEV_ROOT / 'deploy', DEV_ROOT / 'method_template', DEV_ROOT / 'src' / 'methods', DEV_ROOT / 'src'):
    if str(_folder) not in sys.path:
        sys.path.insert(0, str(_folder))

import diagnose                                             # noqa: E402  (after the path lines above)
from E_011 import core_v1 as e11                            # noqa: E402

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

    def test_the_two_routes_agree_within_the_tolerance_on_a_long_invented_barrel(self):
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


class E11InterfaceCheck(unittest.TestCase):

    def test_each_variant_passes_the_template_interface_check(self):
        for variant in ('BOCPD_H52_V1', 'BOCPD_H208_V1'):
            lines = []
            self.assertEqual(diagnose.main([f'E_011/{variant}'], say=lines.append), 0, '\n'.join(map(str, lines)))


if __name__ == '__main__':
    unittest.main()
