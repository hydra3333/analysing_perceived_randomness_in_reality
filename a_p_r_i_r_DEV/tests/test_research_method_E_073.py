"""Tests of E_73 (Outcome-Conditioned Pilot-Wave Path-Memory Field).

Each test is named for the rule it proves; each rule has a planted fault that a test catches (the build's decision
log entry). All on invented draws; no test reads real results or lets the real updater run.
(doc/Predictive_Randomness_E73_Method_Specification_v0_2.md, RAT-177, sections 2, 3, 5, 6, 7 and 8.)

The specification's definition (section 2.1, steps 3 to 7) is written here a third time, as plain loops over the
earlier draws with the kernel (definition_scores): both routes are held to it on short histories, and to each
other at the real lengths. Scores equal in the mathematics are compared within the tolerance, never for order
(section 5).

Which of the project's own modules it uses
    E_073.core_v1      both routes, grid_of, the constants
    E_073.variants     VARIANTS
    diagnose (method_template/)   main(): the template's interface check of each variant
What uses it
    The project's test suite.
"""
import cmath
import math
import random
import sys
import unittest
from fractions import Fraction
from pathlib import Path
from types import SimpleNamespace

import numpy

DEV_ROOT = Path(__file__).resolve().parents[1]
for _folder in (DEV_ROOT / 'infrastructure' / 'deploy', DEV_ROOT / 'method_template', DEV_ROOT / 'src' / 'methods',
                DEV_ROOT / 'src', DEV_ROOT):
    if str(_folder) not in sys.path:
        sys.path.insert(0, str(_folder))

import diagnose                                             # noqa: E402  (after the path lines above)
from E_073 import core_v1 as e73                            # noqa: E402
from E_073.variants import VARIANTS                         # noqa: E402
from research.method_api import MethodFailed                # noqa: E402

STANDING = VARIANTS['DBB_PATH_MEMORY_STANDING_V1']
WAVE_AMP = VARIANTS['DBB_PATH_MEMORY_WAVE_AMP_V1']
WAVE_INT = VARIANTS['DBB_PATH_MEMORY_WAVE_INT_V1']
ALL = (STANDING, WAVE_AMP, WAVE_INT)
ROUTES = (e73.scores_by_modes, e73.scores_by_places)
SEVEN_GON = [1, 6, 11, 16, 21, 26, 31]                       # one of the five draws that deposit nothing (answer D)


def definition_scores(selections, low, high, settings):
    """The specification's definition, by direct double sums with the kernel (sections 2.1, 3); slow.

    Returns (index, strength, {number: score}), as the routes do.
    """
    size, drawn = high - low + 1, len(selections[0])
    constant = Fraction(drawn * (size - drawn), size * (size - 1))
    places = [2 * math.pi * place / size for place in range(size)]
    grid = e73.grid_of(settings)
    evidence, variance, finals = [], [], []
    for point in grid:
        total_g = total_v = 0.0
        for target in range(2, len(selections) + 2):                  # draw t meets the field of draws 1..t-1
            field = [0j] * size
            for source in range(1, target):
                lag = target - source
                for number in selections[source - 1]:
                    for place in range(size):
                        for mode in point.modes:
                            field[place] += (point.rho ** lag * math.cos(mode * (places[place] - places[number - low]))
                                             * cmath.exp(-1j * point.alpha * mode * mode * lag))
            if settings.readout == 'AMPLITUDE':
                readout = [value.real for value in field]
            else:
                squared = [abs(value) ** 2 for value in field]
                readout = [value - sum(squared) / size for value in squared]
            if target <= len(selections):
                total_g += sum(readout[number - low] for number in selections[target - 1])
                total_v += float(constant) * sum(value * value for value in readout)
        evidence.append(total_g), variance.append(total_v), finals.append(readout)
    usable = [index for index in range(len(grid)) if variance[index] > e73.FIELD_FLOOR]
    if not usable:
        raise MethodFailed('no field')
    best = max(evidence[index] ** 2 / variance[index] for index in usable)
    index = next(i for i in usable if evidence[i] ** 2 / variance[i] >= best * (1 - e73.TIE_BAND))
    strength = evidence[index] / variance[index]
    return index, strength, {low + place: strength * value for place, value in enumerate(finals[index])}


def close(found, wanted):
    """True if every score agrees within the method's tolerance."""
    return all(abs(found[number] - wanted[number]) <= max(e73.RELATIVE_TOLERANCE * abs(wanted[number]),
                                                           e73.ABSOLUTE_FLOOR) for number in wanted)


def label(settings, index):
    return e73.grid_of(settings)[index].label


def ball_history(pattern, total=104):
    """The Powerball barrel (1..20), one ball a draw, the balls of `pattern` in turn, oldest first."""
    return [[pattern[step % len(pattern)]] for step in range(total)]


def invented(generator, size, drawn, total):
    return [sorted(generator.sample(range(1, size + 1), drawn)) for _ in range(total)]


class Kernel(unittest.TestCase):
    """K1 to K4 (section 6): one deposit at the lowest number of a ring of 20, through route 2's own matrix."""

    def kernel(self, revival, lag, rho=1.0):
        """The field after `lag` draws of one deposit at place 0, modes 1..3, by the definition."""
        alpha = 0.0 if revival is None else 2 * math.pi / revival
        return [sum(rho ** lag * math.cos(mode * 2 * math.pi * place / 20) * cmath.exp(-1j * alpha * mode * mode * lag)
                    for mode in (1, 2, 3)) for place in range(20)]

    def bump(self, shift=0):
        return [sum(math.cos(mode * 2 * math.pi * (place - shift) / 20) for mode in (1, 2, 3)) for place in range(20)]

    def assert_field(self, found, wanted):
        for a, b in zip(found, wanted):
            self.assertAlmostEqual(complex(a).real, complex(b).real, places=12)
            self.assertAlmostEqual(complex(a).imag, complex(b).imag, places=12)

    def test_k1_to_k4_the_revivals_are_exact_at_whole_draw_lags(self):
        self.assert_field(self.kernel(None, 5, 0.75), [0.75 ** 5 * b for b in self.bump()])                 # K1
        self.assert_field(self.kernel(2, 1), self.bump(10))                                                 # K2
        self.assert_field(self.kernel(2, 2), self.bump())
        quarter = [(1 - 1j) / 2 * a + (1 + 1j) / 2 * b for a, b in zip(self.bump(), self.bump(10))]
        self.assert_field(self.kernel(4, 1), quarter)                                                       # K3
        self.assert_field(self.kernel(4, 2), self.bump(10))
        self.assert_field(self.kernel(4, 4), self.bump())
        intensity = [abs(value) ** 2 for value in self.kernel(4, 1)]                                        # K4
        self.assertAlmostEqual(intensity[0], 5.0, places=12)
        self.assertAlmostEqual(intensity[10], 5.0, places=12)
        self.assertAlmostEqual(intensity[5], 1.0, places=12)
        self.assertAlmostEqual(sum(intensity) / 20, 1.5, places=12)

    def test_the_grids_in_their_declared_order(self):
        standing = [point.label for point in e73.grid_of(STANDING)]
        self.assertEqual(standing, ['h1 M4', 'h1 M16', 'h1 M64', 'h2 M4', 'h2 M16', 'h2 M64', 'h3 M4', 'h3 M16',
                                    'h3 M64'])
        wave = e73.grid_of(WAVE_AMP)
        self.assertEqual(len(wave), 42)
        self.assertEqual([point.label for point in wave[:4]], ['R- M4', 'R- M16', 'R- M64', 'R2 M4'])
        self.assertEqual(wave[-1].label, 'R128 M64')
        self.assertEqual({point.modes for point in wave}, {(1, 2, 3)})
        self.assertEqual([point.rho for point in wave[:3]], [0.75, 15 / 16, 63 / 64])
        self.assertAlmostEqual(wave[3].alpha, math.pi, places=15)
        self.assertEqual(e73.grid_of(WAVE_INT), wave)


class KnownAnswers(unittest.TestCase):
    """Answers A, B, C (section 6) by both routes: the choice and the scores."""

    WANTED = {
        ('A', 'STANDING'): ('h1 M4', 175 / 258, {1: 2.034883720930, 2: 1.935289422693, 6: 0.0, 11: -2.034883720930}),
        ('A', 'WAVE_AMP'): ('R- M4', 175 / 258, {1: 6.104651162790, 2: 4.777619575795, 6: -2.034883720930}),
        ('A', 'WAVE_INT'): ('R- M4', 0.158304346524, {1: 10.685543390363, 2: 5.716681327715, 6: -0.712369559358}),
        ('B', 'STANDING'): ('h2 M4', 175 / 258, {1: 2.034883720930, 2: 1.646255511809, 6: -2.034883720930}),
        ('B', 'WAVE_AMP'): ('R8 M4', -4.70306973382, {1: 5.934276320657, 2: 4.645766105812, 6: -2.015601314494,
                                                     11: -1.903073691668}),
        ('B', 'WAVE_INT'): ('R12 M4', 7.21957603359, {1: 10.182477821850, 2: 4.593409799924, 6: -1.131052575708,
                                                      11: -1.821326145925}),
        ('C', 'STANDING'): ('h2 M4', -4.59057971014, {1: 1.967391304348, 2: 1.591652999803, 6: -1.967391304348}),
        ('C', 'WAVE_AMP'): ('R4 M16', 0.289356890354, {1: 4.055392296083, 2: 3.114766362480, 6: 0.139841113658,
                                                       11: -4.335074523399}),
        ('C', 'WAVE_INT'): ('R16 M16', 2.3600273774, {1: 4.691343037878, 2: 6.210177964645, 6: -0.744958043318,
                                                      11: -1.332868745132}),
    }
    HISTORIES = {'A': ball_history([1]), 'B': ball_history([1, 11]), 'C': ball_history([1, 6, 11, 16])}
    SETTINGS = {'STANDING': STANDING, 'WAVE_AMP': WAVE_AMP, 'WAVE_INT': WAVE_INT}

    def test_both_routes_give_answers_a_b_c_choice_strength_and_scores(self):
        for (history, variant), (wanted_label, wanted_strength, wanted_scores) in self.WANTED.items():
            for route in ROUTES:
                index, strength, scores = route(self.HISTORIES[history], 1, 20, self.SETTINGS[variant])
                where = (history, variant, route.__name__)
                self.assertEqual(label(self.SETTINGS[variant], index), wanted_label, where)
                self.assertAlmostEqual(strength, wanted_strength, delta=1e-10 * max(1, abs(wanted_strength)),
                                       msg=where)
                for number, score in wanted_scores.items():
                    self.assertAlmostEqual(scores[number], score, delta=1e-11, msg=(where, number))

    def test_answer_a_standing_is_the_exact_hand_answer(self):
        for route in ROUTES:
            _, strength, scores = route(self.HISTORIES['A'], 1, 20, STANDING)
            for number in range(1, 21):
                self.assertAlmostEqual(scores[number], 175 / 86 * math.cos(2 * math.pi * (number - 1) / 20),
                                       delta=1e-12)

    def test_scores_equal_in_the_mathematics_agree_within_the_tolerance(self):
        for history, pairs in (('A', [(6, 16), (2, 20)]), ('B', [(6, 16)]), ('C', [(6, 16)])):
            for settings in ALL:
                for route in ROUTES:
                    _, _, scores = route(self.HISTORIES[history], 1, 20, settings)
                    for a, b in pairs:
                        self.assertTrue(close({a: scores[a]}, {a: scores[b]}), (history, settings, a, b))


class TheChoice(unittest.TestCase):
    """Section 3, step 6, on the choice rule itself: the floor, the band and the grid's order."""

    def test_values_within_the_band_go_to_the_first_and_those_beyond_it_do_not(self):
        grid = e73.grid_of(STANDING)[:3]
        within = numpy.array([1.0, 1.0 + 2e-10, 0.5]), numpy.ones(3)       # z^2 1 against 1 + 4e-10: tied
        self.assertEqual(e73._choose(*within, grid), (0, 1.0))
        beyond = numpy.array([1.0, 1.0 + 1e-8, 0.5]), numpy.ones(3)        # 2e-8 apart: beyond the band
        self.assertEqual(e73._choose(*beyond, grid)[0], 1)
        negative = numpy.array([0.5, -2.0, 1.0]), numpy.ones(3)
        self.assertEqual(e73._choose(*negative, grid), (1, -2.0))

    def test_a_point_at_or_under_the_floor_is_passed_over_and_none_left_is_refused(self):
        grid = e73.grid_of(STANDING)[:3]
        self.assertEqual(e73._choose(numpy.array([1e-7, 0.1, 0.2]), numpy.array([1e-12, 1.0, 1.0]), grid)[0], 2)
        with self.assertRaises(MethodFailed):
            e73._choose(numpy.array([1e-7, 1e-7, 0.0]), numpy.array([1e-12, 5e-13, 0.0]), grid)


class Definition(unittest.TestCase):
    """Both routes against the definition, and against each other."""

    def test_both_routes_equal_the_definition_on_short_histories_of_every_barrel(self):
        generator = random.Random(73)
        for size, drawn in ((35, 7), (20, 1), (47, 7)):
            for total in (9, 12):
                draws = invented(generator, size, drawn, total)
                for settings in ALL:
                    wanted = definition_scores(draws, 1, size, settings)
                    for route in ROUTES:
                        index, strength, scores = route(draws, 1, size, settings)
                        where = (size, total, settings.form, settings.readout, route.__name__)
                        self.assertEqual(index, wanted[0], where)
                        self.assertAlmostEqual(strength, wanted[1], delta=1e-9 * abs(wanted[1]), msg=where)
                        self.assertTrue(close(scores, wanted[2]), where)

    def test_the_routes_agree_at_the_real_lengths(self):
        generator = random.Random(452)
        for size, drawn, total in ((35, 7, 452), (20, 1, 452), (47, 7, 239)):
            for _ in range(3):
                draws = invented(generator, size, drawn, total)
                for settings in ALL:
                    first, second = e73.scores_by_modes(draws, 1, size, settings), e73.scores_by_places(draws, 1, size,
                                                                                                          settings)
                    self.assertEqual(first[0], second[0], (size, settings))
                    self.assertTrue(close(first[2], second[2]), (size, settings))

    def test_only_earlier_draws_count_and_an_earlier_change_changes_the_scores(self):
        generator = random.Random(5)
        draws = invented(generator, 35, 7, 110)
        for settings in ALL:
            base = e73.scores_by_modes(draws, 1, 35, settings)[2]
            changed = [list(draw) for draw in draws]
            changed[50] = sorted(set(range(1, 36)) - set(changed[50]))[:7]
            self.assertFalse(close(e73.scores_by_modes(changed, 1, 35, settings)[2], base), settings)
            self.assertEqual(e73.scores_by_modes(draws[:110], 1, 35, settings)[2], base)


class Refusals(unittest.TestCase):

    def test_answer_d_a_field_of_rounding_alone_is_refused_by_both_routes(self):
        for history in ([SEVEN_GON] * 104, [SEVEN_GON] * 103 + [[2, 3, 4, 5, 7, 8, 9]]):
            for settings in ALL:
                for route in ROUTES:
                    with self.assertRaises(MethodFailed, msg=(settings, route.__name__)):
                        route(history, 1, 35, settings)

    def test_a_cancelling_draw_among_ordinary_ones_still_forecasts(self):
        generator = random.Random(4)
        draws = [SEVEN_GON if step % 2 else sorted(generator.sample(range(1, 36), 7)) for step in range(104)]
        for settings in ALL:
            first, second = e73.scores_by_modes(draws, 1, 35, settings), e73.scores_by_places(draws, 1, 35, settings)
            self.assertEqual(first[0], second[0])
            self.assertTrue(close(first[2], second[2]))

    def test_the_public_minimum_is_104_earlier_draws_for_every_variant_and_game(self):
        generator = random.Random(104)
        for game, rows_of, wanted_barrels in (
                ('POWERBALL', lambda: {'main': sorted(generator.sample(range(1, 36), 7)),
                                       'powerball': generator.randint(1, 20)}, {'MAIN', 'POWERBALL'}),
                ('OZLOTTO', lambda: {'main': sorted(generator.sample(range(1, 48), 7))}, {'MAIN'})):
            for variant in VARIANTS:
                for earlier, wanted in ((103, set()), (104, wanted_barrels)):
                    rows = [rows_of() for _ in range(earlier)]
                    target = 2000 + earlier
                    task = SimpleNamespace(method_id='E_73', variant_id=variant, observation_view='UNORDERED_SET',
                                           include_dates=False, game_id=game, target_draw_number=target)
                    view = SimpleNamespace(game_id=game, method_id='E_73', variant_id=variant, target=target,
                                           kind='UNORDERED_SET', draw_date=None,
                                           draw_number=list(range(target - earlier, target)),
                                           simple_rows=lambda r=rows: r)
                    self.assertEqual(set(e73.compute(task, view).barrels), wanted, (game, variant, earlier))

    def test_verify_refuses_an_altered_score_and_a_failed_second_route(self):
        generator = random.Random(9)
        rows = [{'main': sorted(generator.sample(range(1, 36), 7)), 'powerball': generator.randint(1, 20)}
                for _ in range(104)]
        variant = 'DBB_PATH_MEMORY_WAVE_AMP_V1'
        task = SimpleNamespace(method_id='E_73', variant_id=variant, observation_view='UNORDERED_SET',
                               include_dates=False, game_id='POWERBALL', target_draw_number=3000)
        view = SimpleNamespace(game_id='POWERBALL', method_id='E_73', variant_id=variant, target=3000,
                               kind='UNORDERED_SET', draw_date=None, draw_number=list(range(2896, 3000)),
                               simple_rows=lambda: rows)
        output = e73.compute(task, view)
        record = {'record_status': 'PREDICTION_AVAILABLE', 'barrels': {
            barrel: {'scores': [output.barrels[barrel].ranking.scores[number] for number in sorted(
                output.barrels[barrel].ranking.scores)], 'probability': {'kind': 'NONE'}} for barrel in output.barrels}}
        e73.verify(task, view, record, None)
        record['barrels']['MAIN']['scores'][3] *= 1 + 1e-6
        with self.assertRaises(ValueError):
            e73.verify(task, view, record, None)
        cancelled = [{'main': SEVEN_GON, 'powerball': 1 + step % 20} for step in range(104)]
        view_d = SimpleNamespace(**{**vars(view), 'simple_rows': lambda: cancelled})
        with self.assertRaises(ValueError):
            e73.verify(task, view_d, record, None)


class TheVariants(unittest.TestCase):

    def test_the_variants_the_constants_and_the_interface(self):
        self.assertEqual({name: (v.form, v.readout, v.minimum_earlier_draws) for name, v in VARIANTS.items()},
                         {'DBB_PATH_MEMORY_STANDING_V1': ('STANDING', 'AMPLITUDE', 104),
                          'DBB_PATH_MEMORY_WAVE_AMP_V1': ('WAVE', 'AMPLITUDE', 104),
                          'DBB_PATH_MEMORY_WAVE_INT_V1': ('WAVE', 'INTENSITY', 104)})
        self.assertEqual((e73.MODES, e73.MEMORIES, e73.REVIVAL_TIMES),
                         ((1, 2, 3), (4, 16, 64), (2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64, 96, 128)))
        self.assertEqual((e73.TIE_BAND, e73.FIELD_FLOOR, e73.RELATIVE_TOLERANCE, e73.ABSOLUTE_FLOOR),
                         (1e-9, 1e-12, 1e-9, 1e-12))
        for variant in VARIANTS:
            lines = []
            self.assertEqual(diagnose.main([f'E_073/{variant}'], say=lines.append), 0, '\n'.join(map(str, lines)))


if __name__ == '__main__':
    unittest.main()
