"""Tests of E_37 (Spline and Local-Polynomial Extrapolation): the parametric spline and the P-spline.

Each test is named for the rule it proves; each rule has a planted fault that the test catches (decision log of the
build). All on invented draws; no test reads real results or lets the real updater run.
(doc/Predictive_Randomness_E37_Method_Specification_v0_2.md, RAT-173, sections 3A, 3B, 5, 6 and 8.)

Which of the project's own modules it uses
    E_037.core_v1                         both kinds' routes, the trajectory, the basis and barrel_scores
    E_037.variants                        VARIANTS
    diagnose (method_template/)           main(): the template's interface check of each variant, on invented draws

What uses it
    The project's test suite.
"""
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
from E_037 import core_v1 as e37                            # noqa: E402
from E_037.variants import VARIANTS                         # noqa: E402

# The P-spline pins of section 6, as exact fractions worked by an independent exact solve (rational cubic B-spline
# values, elimination in fractions; the reviewer reproduced them by its own Cox-de Boor recurrence, 2d66c761).
LAST13_END = F(int('32213530765449613042196578665073551207002368219718503525859007645465927419793216'),
               int('47445576920353654601104259730839496772025517494130591592654337397808267943039525'))
LAST13_SLOPE = F(int('30059987987103230022797360162676346176687936188847361300123730834236784459157763'),
                 int('1708040769132731565639753350310221883792918629788701297335556146321097645949422900'))
MOD5_END = F(int('546063359048534024799921967704349208317805421936736976265551484014016669260547375841149628'
                 '52951'),
             int('240236552187948571500401141785414993213163882295483345609430713522626872295845292309592320'
                 '345890'))
MOD5_SLOPE = F(int('3929367976456962836384833616602739682935338858411141910625504936600663195450837181627688'
                   '39383'),
               int('4804731043758971430008022835708299864263277645909666912188614270452537445916905846191846'
                   '40691780'))

# The parametric pins of section 6 (50-digit mpmath, moments by LU) and the reviewer's stationary-step pin.
PARAMETRIC_PINS = (
    ('t mod 7, T 60, M 26', [1 if t % 7 == 0 else 0 for t in range(1, 61)], 26, -0.192448618398992),
    ('t mod 7, T 90, M 52', [1 if t % 7 == 0 else 0 for t in range(1, 91)], 52, -0.322275132408864),
    ('t mod 9 in 0..4, T 60, M 26', [1 if t % 9 in (0, 1, 2, 3, 4) else 0 for t in range(1, 61)], 26,
     -0.05402295973226091),
    ('never drawn, T 100, M 26', [0] * 100, 26, -10202 / 169),
    ('drawn every draw, T 60, M 26', [1] * 60, 26, 2 / 169),
)

ROUTES_PARAM = (e37.end_slopes_by_moments, e37.end_slopes_by_scipy)


def within(found, wanted, relative=1e-9, floor=1e-12):
    """True when found is within max(relative * |wanted|, floor) of wanted (the family's tolerance)."""
    return abs(found - wanted) <= max(relative * abs(wanted), floor)


def one_column(history):
    """A one-number history array from a list of 0/1, oldest first: shape (L, 1)."""
    return numpy.array(history, dtype=float)[:, None]


class PSplineAnswers(unittest.TestCase):

    def test_both_routes_give_the_pinned_value_and_slope(self):
        cases = (([0] * 91 + [1] * 13, LAST13_END, LAST13_SLOPE),
                 ([1 if p % 5 == 0 else 0 for p in range(1, 111)], MOD5_END, MOD5_SLOPE))
        for history, end, slope in cases:
            for route in ('normal', 'lstsq'):
                values, slopes = e37.pspline_scores(one_column(history), route)
                self.assertTrue(within(values[0], float(end)), f'{route} END {len(history)}: {values[0]}')
                self.assertTrue(within(slopes[0], float(slope)), f'{route} SLOPE {len(history)}: {slopes[0]}')

    def test_constant_histories(self):
        for route in ('normal', 'lstsq'):
            values, slopes = e37.pspline_scores(one_column([0] * 104), route)
            self.assertEqual((values[0], slopes[0]), (0.0, 0.0))
            values, slopes = e37.pspline_scores(one_column([1] * 104), route)
            self.assertTrue(within(values[0], 1.0, floor=1e-12) and within(slopes[0], 0.0, floor=1e-12))

    def test_the_span_and_the_reading(self):
        history = [[1, 2, 3, 4, 5, 6, 7] if t % 3 == 0 else [8, 9, 10, 11, 12, 13, 14] for t in range(120)]
        changed_early = [list(draw) for draw in history]
        changed_early[0] = [15, 16, 17, 18, 19, 20, 21]
        w104_end = VARIANTS['PSPLINE_END_W104_V1']
        full_end = VARIANTS['PSPLINE_END_FULL_V1']
        self.assertEqual(e37.barrel_scores(history, 1, 35, w104_end), e37.barrel_scores(changed_early, 1, 35, w104_end))
        self.assertNotEqual(e37.barrel_scores(history, 1, 35, full_end)[15],
                            e37.barrel_scores(changed_early, 1, 35, full_end)[15])
        slope = e37.barrel_scores(history, 1, 35, VARIANTS['PSPLINE_SLOPE_W104_V1'])
        self.assertNotEqual(slope, e37.barrel_scores(history, 1, 35, w104_end))


class ParametricAnswers(unittest.TestCase):

    def test_both_routes_give_the_pinned_scores(self):
        for name, history, length, wanted in PARAMETRIC_PINS:
            for route in ROUTES_PARAM:
                found = e37.parametric_score(history, length, route)
                self.assertTrue(within(found, wanted), f'{route.__name__} {name}: {found}')

    def test_only_consecutive_equal_points_are_merged(self):
        stationary = [1 if t % 9 in (0, 1, 2, 3, 4) else 0 for t in range(1, 61)]
        self.assertEqual(len(e37.trajectory(stationary, 26)[0]), 23)
        knots = e37.trajectory(stationary, 26)[0]
        self.assertTrue(all(first != second for first, second in zip(knots, knots[1:])))
        self.assertLess(len(set(knots)), len(knots))

    def test_the_two_next_points(self):
        knots, drawn_next, not_drawn_next = e37.trajectory([0] * 40, 26)
        self.assertEqual((knots[0], knots[-1], drawn_next, not_drawn_next), ((0, 15), (0, 40), (1, 0), (0, 41)))
        history = [0] * 27 + [1] + [0] * 12
        self.assertEqual(e37.trajectory(history, 26)[1:], ((1, 0), (0, 13)))

    def test_a_non_finite_second_route_is_refused(self):
        with mock.patch.object(e37, 'end_slopes_by_scipy', lambda parameter, points: numpy.array([numpy.nan] * 2)):
            with self.assertRaises(e37.MethodFailed):
                e37.barrel_scores([[t % 35 + 1] for t in range(60)], 1, 35, VARIANTS['PARAM_SPLINE_M26_V1'],
                                  second_route=True)


class VariantsAndInterface(unittest.TestCase):

    def test_the_variants(self):
        self.assertEqual({name: (v.kind, v.trajectory, v.span, v.reading, v.minimum_earlier_draws)
                          for name, v in VARIANTS.items()},
                         {'PARAM_SPLINE_M26_V1': ('PARAM', 26, None, None, 38),
                          'PARAM_SPLINE_M52_V1': ('PARAM', 52, None, None, 64),
                          'PSPLINE_END_W104_V1': ('PSPLINE', None, 104, 'END', 104),
                          'PSPLINE_SLOPE_W104_V1': ('PSPLINE', None, 104, 'SLOPE', 104),
                          'PSPLINE_END_FULL_V1': ('PSPLINE', None, None, 'END', 104),
                          'PSPLINE_SLOPE_FULL_V1': ('PSPLINE', None, None, 'SLOPE', 104)})
        self.assertEqual((e37.WINDOW, e37.PENALTY), (13, 100.0))

    def test_each_variant_passes_the_template_interface_check(self):
        for variant in VARIANTS:
            lines = []
            self.assertEqual(diagnose.main([f'E_037/{variant}'], say=lines.append), 0, '\n'.join(map(str, lines)))


if __name__ == '__main__':
    unittest.main()
