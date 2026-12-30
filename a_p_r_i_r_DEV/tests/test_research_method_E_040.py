"""Tests of E_40 (Nonlinear Phase and Periodicity Maps, as pulse-coupled clocks).

Each test is named for the rule it proves; each rule has a planted fault that a test catches (the build's decision
log entry). All on invented draws; no test reads real results or lets the real updater run.
(doc/Predictive_Randomness_E40_Method_Specification_v0_2.md, RAT-178, sections 2, 3, 5, 6, 7 and 8.)

The clocks are whole numbers, so the two routes' states must be equal exactly, at every setting of the grid
(section 5). Answers A, B, C and the first steps of H are the specification's hand answers, written here as whole
numbers of steps; D's figures are the specification's (worked by its scratch's plain definition and reproduced
independently by the reviewer).

Which of the project's own modules it uses
    E_040.core_v1      both routes, grid_of, rate_of, triangle, the rounding and reset rules, the constants
    E_040.variants     VARIANTS
    diagnose (method_template/)   main(): the template's interface check of each variant
What uses it
    The project's test suite.
"""
import random
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

import numpy

DEV_ROOT = Path(__file__).resolve().parents[1]
for _folder in (DEV_ROOT / 'infrastructure' / 'deploy', DEV_ROOT / 'method_template', DEV_ROOT / 'src' / 'methods',
                DEV_ROOT / 'src', DEV_ROOT):
    if str(_folder) not in sys.path:
        sys.path.insert(0, str(_folder))

import diagnose                                             # noqa: E402  (after the path lines above)
from E_040 import core_v1 as e40                            # noqa: E402
from E_040.variants import VARIANTS                         # noqa: E402
from research.method_api import MethodFailed                # noqa: E402

OWN = VARIANTS['PCO_OWN_CLOCK_V1']
IDENTICAL = VARIANTS['PCO_COUPLED_IDENTICAL_RESET_V1']
HALF_RESET = VARIANTS['PCO_COUPLED_HALF_RESET_V1']
ALL = (OWN, IDENTICAL, HALF_RESET)
ROUTES = (e40.clocks_by_arrays, e40.clocks_by_definition)
TURN, QUARTER, HALF = e40.TURN, e40.QUARTER, e40.HALF

# Answer D's ten draws of the toy barrel 1..8, two a draw (section 6).
TOY_D = [[1, 2], [3, 4], [1, 3], [2, 5], [6, 7], [1, 8], [3, 6], [4, 7], [2, 3], [5, 8]]


def steps(fraction_of_turn):
    """A fraction of a turn as whole steps, for example steps(1 / 4) == QUARTER."""
    return round(fraction_of_turn * TURN)


def close(found, wanted):
    """True if every score agrees within the method's tolerance."""
    return all(abs(found[number] - wanted[number]) <= max(e40.RELATIVE_TOLERANCE * abs(wanted[number]),
                                                           e40.ABSOLUTE_FLOOR) for number in wanted)


def invented(generator, size, drawn, total):
    return [sorted(generator.sample(range(1, size + 1), drawn)) for _ in range(total)]


def point(settings, tug, period):
    """The GridPoint of `settings` with this tug and period."""
    return next(p for p in e40.grid_of(settings) if p.tug == tug and p.period == period)


def own_clock_fixture(present_in_draw_2, appearances):
    """Answer H's history: Powerball's main barrel; number 1 absent at draw 1, present at draw 2 or not, then
    absent and present by turns; the other six (or seven) places filled by 2..8."""
    draws = []
    for step in range(1, 3 + 2 * appearances):
        present = (step == 2 and present_in_draw_2) or (step > 2 and step % 2 == 0)
        draws.append([1, 2, 3, 4, 5, 6, 7] if present else [2, 3, 4, 5, 6, 7, 8])
    return draws[:2 + 2 * appearances]


class TheDial(unittest.TestCase):
    """Section 3, steps 1 and 3: the rate, the triangle wave, the rounding of a tug, the reset."""

    def test_the_rates_are_rounded_half_up_for_every_barrel(self):
        self.assertEqual([e40.rate_of(35, 7, period) for period in e40.PERIODS], [419430, 209715, 104858])
        self.assertEqual([e40.rate_of(20, 1, period) for period in e40.PERIODS], [104858, 52429, 26214])
        self.assertEqual([e40.rate_of(47, 7, period) for period in e40.PERIODS], [312342, 156171, 78085])
        self.assertEqual([e40.rate_of(8, 2, period) for period in e40.PERIODS], [HALF, QUARTER, TURN // 8])

    def test_the_triangle_wave_at_its_corners_and_its_closed_form_everywhere(self):
        corners = {0: 0, QUARTER: QUARTER, QUARTER + 1: QUARTER - 1, HALF: 0, 3 * QUARTER - 1: -QUARTER + 1,
                   3 * QUARTER: -QUARTER, TURN - 1: -1}
        self.assertEqual({d: e40.triangle(d) for d in corners}, corners)
        every = numpy.arange(TURN, dtype=numpy.int64)
        closed = QUARTER - numpy.abs((every + QUARTER) % TURN - HALF)
        self.assertTrue(numpy.array_equal(closed, numpy.array([e40.triangle(d) for d in range(TURN)])))

    def test_a_tug_is_the_nearest_whole_step_an_exact_half_toward_nought(self):
        wanted = {(-3, 2): -1, (-1, 2): 0, (1, 2): 0, (3, 2): 1, (5, 2): 2, (-5, 2): -2,
                  (-4, 2): -2, (-2, 2): -1, (2, 2): 1, (4, 2): 2, (7, 4): 2, (-7, 4): -2, (6, 4): 1, (-6, 4): -1,
                  (5, 4): 1, (-5, 4): -1, (0, 4): 0}
        self.assertEqual({key: e40._tug(*key) for key in wanted}, wanted)

    def test_the_reset_keeps_its_part_toward_nought_and_the_bottom_counts_as_minus_half(self):
        self.assertEqual(e40._reset(209715, 1, 2), 104857)
        self.assertEqual(e40._reset(629145, 1, 2), -209715)
        self.assertEqual(e40._reset(HALF, 1, 2), -QUARTER)
        self.assertEqual(e40._reset(HALF - 1, 1, 2), QUARTER - 1)
        self.assertEqual([e40._reset(phase, 1, 1) for phase in (0, 1, HALF, TURN - 1)], [0, 0, 0, 0])
        # by both routes: number 1 is drawn at 0, then exactly at the bottom; then not drawn for four draws. Toy
        # barrel, period 1/2 (half a turn a draw): H, then -QUARTER + HALF = QUARTER, then four more half turns.
        history = [[1, 2], [1, 3], [4, 5], [6, 7], [2, 8], [3, 4]]
        self.assertEqual(e40.states_by_definition(history, 1, 8, point(OWN, (0, 1), (1, 2)))[2][0], QUARTER)
        for route in ROUTES:
            self.assertEqual(route(history, 1, 8, OWN)[0][0][0], QUARTER, route.__name__)


class KnownAnswers(unittest.TestCase):
    """Section 6: A, B, C, D, E, F, G and H."""

    def states(self, draws, settings, tug, period):
        """The target's clocks of one setting, by both routes (asserted equal), as whole numbers of steps."""
        index = e40.grid_of(settings).index(point(settings, tug, period))
        first = e40.states_by_arrays(draws, 1, 8, settings)[0][index].tolist()
        second = e40.states_by_definition(draws, 1, 8, point(settings, tug, period))[-1]
        self.assertEqual(first, second)
        return second

    def test_answer_a_the_plain_clock_is_the_rate_times_the_age(self):
        plain = SimpleNamespace(tugs=((0, 1),), reset=(1, 1), minimum_earlier_draws=104)
        draws = [[1, 2], [3, 4], [1, 5], [6, 7]]
        for period, wanted in (((1, 2), [0, 0, 1 / 2, 1 / 2, 0, 1 / 2, 1 / 2, 0]),
                               ((1, 1), [1 / 2, 0, 3 / 4, 3 / 4, 1 / 2, 1 / 4, 1 / 4, 0]),
                               ((2, 1), [1 / 4, 1 / 2, 3 / 8, 3 / 8, 1 / 4, 1 / 8, 1 / 8, 1 / 2])):
            self.assertEqual(self.states(draws, plain, (0, 1), period), [steps(f) for f in wanted], period)

    def test_answer_b_the_first_two_draws_never_tug(self):
        self.assertEqual(self.states([[1, 2], [3, 4]], IDENTICAL, (1, 2), (1, 1)),
                         [steps(f) for f in (1 / 2, 1 / 2, 1 / 4, 1 / 4, 1 / 2, 1 / 2, 1 / 2, 1 / 2)])
        self.assertEqual(self.states([[1, 2], [3, 4]], HALF_RESET, (1, 2), (1, 1)),
                         [steps(f) for f in (1 / 2, 1 / 2, 3 / 8, 3 / 8, 1 / 2, 1 / 2, 1 / 2, 1 / 2)])

    def test_answer_c_the_tug_and_the_half_reset_together(self):
        self.assertEqual(self.states([[1, 2], [3, 4], [1, 3]], HALF_RESET, (1, 2), (2, 1)),
                         [steps(f) for f in (1 / 4, 23 / 64, 7 / 32, 21 / 64, 23 / 64, 23 / 64, 23 / 64, 23 / 64)])

    def test_answer_d_the_choice_the_strengths_and_the_scores_by_both_routes(self):
        wanted = {
            'PCO_OWN_CLOCK_V1': ((-0.208865928106, -1.016375736793), (
                0.072066492, -0.318063078, -0.331665853, -0.313036487, -0.095271623, 0.851928082, 0.447078954,
                -0.313036487)),
            'PCO_COUPLED_IDENTICAL_RESET_V1': ((-0.447433419243, -1.326836175473), (
                1.885456573, -0.822920015, -0.822920015, 0.036796996, -0.740014004, 1.166817473, 0.036796996,
                -0.740014004)),
            'PCO_COUPLED_HALF_RESET_V1': ((-1.123947238186, -1.573568334802), (
                0.590370054, -0.312083385, 0.164911768, 0.145515616, -0.306252081, -0.070451075, -0.230836239,
                0.018825341))}
        for name, (strengths, scores) in wanted.items():
            for route in ROUTES:
                _, index, found, table = route(TOY_D, 1, 8, VARIANTS[name])
                self.assertEqual(index, 2, (name, route.__name__))
                for got, want in zip(found, strengths):
                    self.assertAlmostEqual(got, want, places=11, msg=(name, route.__name__))
                for number, want in zip(range(1, 9), scores):
                    self.assertAlmostEqual(table[number], want, places=8, msg=(name, route.__name__, number))

    def test_answer_e_clocks_at_one_phase_score_exactly_alike(self):
        for route in ROUTES:
            states, index, _, scores = route(TOY_D[:4], 1, 8, HALF_RESET)
            self.assertEqual(states[index][5], states[index][6])
            self.assertEqual(states[index][6], states[index][7])
            self.assertEqual(states[index][5], steps(127 / 256))
            self.assertTrue(scores[6] == scores[7] == scores[8], route.__name__)

    def test_answer_f_a_setting_whose_clocks_stand_only_at_0_or_half_is_passed_over(self):
        for tug in ((1, 8), (1, 4), (1, 2)):
            final = e40.states_by_definition(TOY_D, 1, 8, point(IDENTICAL, tug, (1, 2)))[-1]
            self.assertEqual(set(final), {0, HALF})
        for route in ROUTES:
            self.assertNotIn(route(TOY_D, 1, 8, IDENTICAL)[1], (0, 3, 6))

    def test_answer_g_an_earlier_draw_changes_the_scores_and_the_first_draw_does_not(self):
        second = [TOY_D[0], [3, 6]] + TOY_D[2:]
        first = [[1, 6]] + TOY_D[1:]
        for settings in ALL:
            for route in ROUTES:
                plain = route(TOY_D, 1, 8, settings)[3]
                self.assertGreater(max(abs(plain[j] - route(second, 1, 8, settings)[3][j]) for j in plain), 0.3)
                self.assertEqual(plain, route(first, 1, 8, settings)[3])

    def test_answer_h_a_past_that_is_never_forgotten_runs_round_one_cycle_of_five(self):
        own_period_1 = point(OWN, (0, 1), (1, 1))
        cycle = (290895, 460020, 20295, 324720, 1001221)
        for present, first, offset in ((True, 314572, 0), (False, 419430, 3)):
            history = e40.states_by_definition(own_clock_fixture(present, 110), 1, 35, own_period_1)
            self.assertEqual(history[2][0], first)                         # as draw 3 meets it
            self.assertEqual(history[4][0], 471858 if present else 0)       # after the first later appearance
            for count in (20, 40, 100, 101, 102, 103, 104, 105):
                self.assertEqual(history[2 + 2 * count][0], cycle[(count - 20 + offset) % 5], (present, count))
            for count in (20, 103, 105):
                fast = e40.clocks_by_arrays(own_clock_fixture(present, count), 1, 35, OWN)[0][1][0]
                self.assertEqual(fast, history[2 + 2 * count][0], (present, count))


class TheChoice(unittest.TestCase):
    """Section 3, step 6, by route 1's choice directly (route 2's is held to it by every agreement test)."""

    def test_the_band_the_grids_order_and_the_passing_over(self):
        identity = numpy.array([[[1.0, 0.0], [0.0, 1.0]]] * 3)
        tied = numpy.array([[3.0, 0.0], [3.0 * (1 + 4e-10), 0.0], [0.0, 3.0]])
        self.assertEqual(e40._choose_arrays(tied, identity, range(3))[0], 0)
        beyond = numpy.array([[3.0, 0.0], [3.0 * (1 + 1e-6), 0.0], [0.0, 3.0]])
        self.assertEqual(e40._choose_arrays(beyond, identity, range(3))[0], 1)
        singular = identity.copy()
        singular[1] = [[1.0, 1.0], [1.0, 1.0]]
        self.assertEqual(e40._choose_arrays(beyond, singular, range(3))[0], 0)
        with self.assertRaises(MethodFailed):
            e40._choose_arrays(beyond, numpy.zeros((3, 2, 2)), range(3))

    def test_route_2s_own_choice_the_band_the_order_and_the_passing_over(self):
        self.assertEqual(e40._choose_plain([(3.0, 1, 0), (3.0 * (1 + 4e-10), 1, 0), (2.0, 0, 1)]), 0)
        self.assertEqual(e40._choose_plain([(3.0, 1, 0), (3.0 * (1 + 1e-6), 1, 0), (2.0, 0, 1)]), 1)
        self.assertEqual(e40._choose_plain([None, (3.0, 1, 0), (3.0, 0, 1)]), 1)
        with self.assertRaises(MethodFailed):
            e40._choose_plain([None, None, None])

    def test_a_history_too_short_to_move_the_clocks_apart_is_refused_by_both_routes(self):
        for history in ([[1, 2]], [[1, 2], [3, 4]]):
            for settings in ALL:
                for route in ROUTES:
                    with self.assertRaises(MethodFailed, msg=(len(history), route.__name__)):
                        route(history, 1, 8, settings)


class TheRoutes(unittest.TestCase):
    """Section 5: equal states at every setting, equal choices, scores within the tolerance."""

    def test_the_routes_agree_at_the_real_lengths_for_every_variant(self):
        generator = random.Random(40)
        for size, drawn, total in ((35, 7, 452), (20, 1, 452), (47, 7, 239)):
            draws = invented(generator, size, drawn, total)
            for settings in ALL:
                first = e40.clocks_by_arrays(draws, 1, size, settings)
                second = e40.clocks_by_definition(draws, 1, size, settings)
                self.assertEqual(first[0], second[0], (size, settings))
                self.assertEqual(first[1], second[1], (size, settings))
                self.assertTrue(close(first[3], second[3]), (size, settings))

    def test_the_identical_reset_gives_one_phase_to_each_age(self):
        draws = invented(random.Random(17), 35, 7, 200)
        age = {number: None for number in range(1, 36)}
        for step, draw in enumerate(draws):
            for number in draw:
                age[number] = len(draws) - step
        for state in e40.clocks_by_arrays(draws, 1, 35, IDENTICAL)[0]:
            by_age = {}
            for number in range(1, 36):
                by_age.setdefault(age[number], set()).add(state[number - 1])
            self.assertTrue(all(len(phases) == 1 for phases in by_age.values()))

    def test_renaming_the_numbers_renames_the_clocks_and_the_scores(self):
        generator = random.Random(23)
        draws = invented(generator, 35, 7, 150)
        names = list(range(1, 36))
        generator.shuffle(names)
        renamed = [sorted(names[number - 1] for number in draw) for draw in draws]
        for settings in ALL:
            first = e40.clocks_by_arrays(draws, 1, 35, settings)
            second = e40.clocks_by_arrays(renamed, 1, 35, settings)
            self.assertEqual(first[1], second[1])
            for one, two in zip(first[0], second[0]):
                self.assertEqual([one[number - 1] for number in range(1, 36)],
                                 [two[names[number - 1] - 1] for number in range(1, 36)])
            self.assertTrue(close({names[n - 1]: s for n, s in first[3].items()}, second[3]))


class Refusals(unittest.TestCase):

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
                    task = SimpleNamespace(method_id='E_40', variant_id=variant, observation_view='UNORDERED_SET',
                                           include_dates=False, game_id=game, target_draw_number=target)
                    view = SimpleNamespace(game_id=game, method_id='E_40', variant_id=variant, target=target,
                                           kind='UNORDERED_SET', draw_date=None,
                                           draw_number=list(range(target - earlier, target)),
                                           simple_rows=lambda r=rows: r)
                    self.assertEqual(set(e40.compute(task, view).barrels), wanted, (game, variant, earlier))

    def a_task_its_view_and_its_clean_record(self, rows):
        """A Powerball task of the half-reset variant, the view of `rows`, and the record compute() gives for it."""
        variant = 'PCO_COUPLED_HALF_RESET_V1'
        task = SimpleNamespace(method_id='E_40', variant_id=variant, observation_view='UNORDERED_SET',
                               include_dates=False, game_id='POWERBALL', target_draw_number=3000)
        view = SimpleNamespace(game_id='POWERBALL', method_id='E_40', variant_id=variant, target=3000,
                               kind='UNORDERED_SET', draw_date=None, draw_number=list(range(2896, 3000)),
                               simple_rows=lambda: rows)
        output = e40.compute(task, view)
        record = {'record_status': 'PREDICTION_AVAILABLE', 'barrels': {
            barrel: {'scores': [output.barrels[barrel].ranking.scores[number] for number in sorted(
                output.barrels[barrel].ranking.scores)], 'probability': {'kind': 'NONE'}} for barrel in output.barrels}}
        return task, view, record

    def invented_rows(self):
        generator = random.Random(9)
        return [{'main': sorted(generator.sample(range(1, 36), 7)), 'powerball': generator.randint(1, 20)}
                for _ in range(104)]

    def test_verify_accepts_its_own_record_also_for_104_identical_draws(self):
        task, view, record = self.a_task_its_view_and_its_clean_record(self.invented_rows())
        self.assertIsNone(e40.verify(task, view, record, None))
        # 104 identical legal draws are an ordinary history: every setting's V is usable (the reviewer's E40-B01),
        # both routes fit it, and the record is accepted.
        same = [{'main': [1, 2, 3, 4, 5, 6, 7], 'powerball': 1}] * 104
        task, view, record = self.a_task_its_view_and_its_clean_record(same)
        self.assertEqual(set(record['barrels']), {'MAIN', 'POWERBALL'})
        self.assertIsNone(e40.verify(task, view, record, None))

    def test_verify_refuses_an_altered_score_naming_the_barrel_and_the_number(self):
        task, view, record = self.a_task_its_view_and_its_clean_record(self.invented_rows())
        record['barrels']['MAIN']['scores'][3] *= 1 + 1e-6
        with self.assertRaisesRegex(ValueError, 'barrel MAIN number 4: .* differs from the second route'):
            e40.verify(task, view, record, None)

    def test_verify_turns_the_second_routes_methodfailed_into_valueerror(self):
        task, view, record = self.a_task_its_view_and_its_clean_record(self.invented_rows())
        planted = MethodFailed('planted for the test: no setting can be fitted')
        with mock.patch.object(e40, 'clocks_by_definition', side_effect=planted) as second_route:
            with self.assertRaisesRegex(ValueError, 'the second route failed: planted for the test') as caught:
                e40.verify(task, view, record, None)
        self.assertIs(caught.exception.__cause__, planted)
        self.assertEqual(second_route.call_count, 1)
        self.assertIsNone(e40.verify(task, view, record, None))        # the clean record is still accepted

    def test_a_task_for_another_method_id_is_refused(self):
        task, view, _ = self.a_task_its_view_and_its_clean_record(self.invented_rows())
        with self.assertRaises(ValueError):
            e40.compute(SimpleNamespace(**{**vars(task), 'method_id': 'E_040'}), view)


class TheVariants(unittest.TestCase):

    def test_the_variants_the_grid_the_constants_and_the_interface(self):
        self.assertEqual({name: (v.tugs, v.reset, v.minimum_earlier_draws) for name, v in VARIANTS.items()},
                         {'PCO_OWN_CLOCK_V1': (((0, 1),), (1, 2), 104),
                          'PCO_COUPLED_IDENTICAL_RESET_V1': (((1, 8), (1, 4), (1, 2)), (1, 1), 104),
                          'PCO_COUPLED_HALF_RESET_V1': (((1, 8), (1, 4), (1, 2)), (1, 2), 104)})
        self.assertEqual([(p.tug, p.period) for p in e40.grid_of(HALF_RESET)],
                         [(tug, period) for tug in ((1, 8), (1, 4), (1, 2)) for period in ((1, 2), (1, 1), (2, 1))])
        self.assertEqual((e40.TURN, e40.PERIODS, e40.TIE_BAND, e40.TRACE_FLOOR, e40.SHAPE_FLOOR,
                          e40.RELATIVE_TOLERANCE, e40.ABSOLUTE_FLOOR),
                         (1 << 20, ((1, 2), (1, 1), (2, 1)), 1e-9, 1e-12, 1e-9, 1e-9, 1e-12))
        for variant in VARIANTS:
            lines = []
            self.assertEqual(diagnose.main([f'E_040/{variant}'], say=lines.append), 0, '\n'.join(map(str, lines)))


if __name__ == '__main__':
    unittest.main()
