"""Tests of E_74 (Avalanche Susceptibility, a sandpile on the ring of labels).

Each test is named for the rule it proves; each rule has a planted fault that a test catches (the build's decision
log entry). All on invented draws; no test reads real results or lets the real updater run.
(doc/Predictive_Randomness_E74_Method_Specification_v0_2.md, RAT-180, sections 2, 3, 5, 6, 7 and 8, with the
reviewer's E74-C03.)

Everything before the last division is whole numbers (route 1) or exact fractions (route 2), so the two routes'
heights, sums and scores must be equal exactly, not merely within the record's tolerance (section 5). Answers A to G
are the specification's; the two neutral fixtures and the sharp bounds of W are the reviewer's (E74-C03), each
reproduced independently by Claude's scratch.

Which of the project's own modules it uses
    E_074.core_v1      both routes, the closed-form probes, the two ways of toppling, the batch check, the constants
    E_074.variants     VARIANTS
    diagnose (method_template/)   main(): the template's interface check of the variant
What uses it
    The project's test suite.
"""
import itertools
import random
import sys
import unittest
from fractions import Fraction
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

DEV_ROOT = Path(__file__).resolve().parents[1]
for _folder in (DEV_ROOT / 'infrastructure' / 'deploy', DEV_ROOT / 'method_template', DEV_ROOT / 'src' / 'methods',
                DEV_ROOT / 'src', DEV_ROOT):
    if str(_folder) not in sys.path:
        sys.path.insert(0, str(_folder))

import diagnose                                             # noqa: E402  (after the path lines above)
from E_074 import core_v1 as e74                            # noqa: E402
from E_074.variants import VARIANTS                         # noqa: E402
from research.method_api import MethodFailed                # noqa: E402

VARIANT = 'AVALANCHE_PROBE_V1'

# The real barrels' sizes (n, k): Powerball's main barrel, its ball, Oz Lotto's main barrel.
BARRELS = {'Powerball main': (35, 7), 'Powerball ball': (20, 1), 'Oz Lotto main': (47, 7)}

# Answer E (section 6): a ring of 5 places numbered from 0, two numbers a draw.
ANSWER_E = [[0, 1], [0, 1], [1, 3], [2, 3]]


def invented(generator, size, drawn, total, low=1):
    """`total` invented draws of `drawn` distinct numbers from low .. low + size - 1, each sorted."""
    return [sorted(generator.sample(range(low, low + size), drawn)) for _ in range(total)]


def both_routes(draws, low, high):
    """Both routes on one history; asserts their heights, probes, running sums and scores equal exactly.

    Returns route 1's (heights, running (E, W), probes, scores)."""
    first = e74.sandpile_by_grains(draws, low, high)
    second = e74.sandpile_by_definition(draws, low, high)
    size = high - low + 1
    assert first[0] == second[0], 'heights differ'
    assert [(Fraction(e, size), Fraction(w, size)) for e, w in first[1]] == second[1], 'running sums differ'
    assert first[2] == second[2], 'probes differ'
    assert first[3] == second[3], 'scores differ'
    return first


def sharp_history(size, drawn):
    """The reviewer's construction (E74-C03): disjoint consecutive groups of k numbers from 0 until fewer than k
    remain; that remainder (perhaps none) filled up to k from the lowest numbers; then the k lowest numbers."""
    draws = []
    start = 0
    while size - start >= drawn:
        draws.append(list(range(start, start + drawn)))
        start += drawn
    draws.append(sorted(list(range(start, size)) + list(range(drawn - (size - start)))))
    draws.append(list(range(drawn)))
    return draws


class TheSandpile(unittest.TestCase):
    """Sections 2.1 to 2.3: toppling, the closed form of the probe, and what the heights depend on."""

    def test_the_closed_form_equals_real_toppling_for_every_stable_state_of_rings_of_3_to_8_places(self):
        compared = 0
        for size in range(3, 9):
            for heights in itertools.product(range(3), repeat=size):
                self.assertEqual(e74.probes_by_runs(list(heights)), e74.probes_by_toppling(list(heights)), heights)
                compared += size
        self.assertEqual(compared, 73791)

    def test_answers_a_b_c_the_fixture_the_exception_and_every_place_full(self):
        for heights, wanted in (([2, 2, 0, 2, 0], [2, 2, 0, 1, 0]), ([2, 2, 2, 2, 1], [5, 5, 5, 5, 0]),
                                ([2, 2, 2, 2, 0], [4, 4, 4, 4, 0]), ([2, 2, 2], [3, 3, 3]),
                                ([0, 2, 2, 1, 2], [0, 2, 2, 0, 1])):
            self.assertEqual(e74.probes_by_runs(heights), wanted, heights)
            self.assertEqual(e74.probes_by_toppling(heights), wanted, heights)

    def test_a_probe_leaves_the_ring_unchanged_and_toppling_keeps_its_account_of_grains(self):
        generator = random.Random(74)
        for _ in range(300):
            size = generator.randint(3, 12)
            heights = [generator.randint(0, 9) for _ in range(size)]
            stacked = list(heights)
            topplings = e74.relax_by_stack(stacked)
            swept, swept_topplings = e74.relax_by_sweeps(heights)
            self.assertEqual(stacked, swept)                                    # the Abelian property
            self.assertEqual(topplings, swept_topplings)
            self.assertTrue(all(0 <= height < e74.THRESHOLD for height in stacked))
            self.assertEqual(sum(heights) - topplings, sum(stacked))           # one grain lost a toppling
            stable = list(stacked)
            e74.probes_by_runs(stable)
            e74.probes_by_toppling(stable)
            self.assertEqual(stable, stacked)

    def test_answer_f_the_order_of_the_grains_does_not_matter_to_the_heights(self):
        grains = [0, 1, 0, 2, 3, 4, 4, 2, 1, 1, 3]
        forward, backward = [0] * 5, [0] * 5
        for place in grains:
            forward[place] += 1
            e74.relax_by_stack(forward)
        for place in reversed(grains):
            backward[place] += 1
            e74.relax_by_stack(backward)
        counts = [grains.count(place) for place in range(5)]
        self.assertEqual(forward, [1, 2, 1, 1, 1])
        self.assertEqual(backward, [1, 2, 1, 1, 1])
        self.assertEqual(e74._batch_state(counts), [1, 2, 1, 1, 1])

    def test_the_same_draws_in_another_order_give_the_same_heights_but_the_strength_may_differ(self):
        generator = random.Random(7402)
        draws = invented(generator, 35, 7, 200)
        shuffled = list(draws)
        generator.shuffle(shuffled)
        heights, running, _, _ = both_routes(draws, 1, 35)
        heights_again, running_again, _, _ = both_routes(shuffled, 1, 35)
        self.assertEqual(heights, heights_again)
        self.assertNotEqual(running[-1], running_again[-1])


class KnownAnswers(unittest.TestCase):
    """Section 6, answers E and G, and the reviewer's fixtures of E74-C03."""

    def test_answer_e_a_whole_forecast_by_hand(self):
        heights, running, probes, scores = both_routes(ANSWER_E, 0, 4)
        self.assertEqual(heights, [0, 1, 2, 2, 1])
        self.assertEqual(running, [(0, 0), (0, 0), (2, 24), (2, 24)])
        self.assertEqual(probes, [0, 0, 2, 2, 0])
        third, minus_two_ninths = float(Fraction(1, 3)), float(Fraction(-2, 9))
        self.assertEqual(scores, {0: minus_two_ninths, 1: minus_two_ninths, 2: third, 3: third,
                                  4: minus_two_ninths})
        self.assertEqual(sum(Fraction(2 * 4 * (5 * probe - 4), 2 * 3 * 24) for probe in probes), 0)

    def test_the_two_neutral_fixtures_give_every_score_exactly_nought(self):
        # E is not nought but every probe at the target is: the scores are all nought.
        heights, running, probes, scores = both_routes([[0, 1], [0, 1], [0, 1]], 0, 4)
        self.assertEqual((running[-1], heights, probes), ((12, 24), [1, 1, 1, 0, 1], [0, 0, 0, 0, 0]))
        self.assertEqual(list(scores.values()), [0.0] * 5)
        # The probes at the target differ but E is nought: the scores are all nought.
        heights, running, probes, scores = both_routes([[0, 1], [0, 1], [0, 2], [0, 1]], 0, 4)
        self.assertEqual((running[-1], heights, probes), ((0, 28), [2, 1, 2, 0, 1], [1, 0, 1, 0, 0]))
        self.assertEqual(list(scores.values()), [0.0] * 5)

    def test_the_sharp_bounds_of_w_on_the_three_real_barrel_sizes(self):
        wanted = {'Powerball main': (7, 1372, 9604), 'Powerball ball': (22, 19, 19), 'Oz Lotto main': (8, 160, 360)}
        for name, (size, drawn) in BARRELS.items():
            draws = sharp_history(size, drawn)
            for shorter in range(1, len(draws)):
                for route in (e74.sandpile_by_grains, e74.sandpile_by_definition):
                    with self.assertRaises(MethodFailed, msg=(name, shorter, route.__name__)):
                        route(draws[:shorter], 0, size - 1)
            _, running, _, _ = both_routes(draws, 0, size - 1)
            self.assertEqual((len(draws),) + running[-1], wanted[name], name)

    def test_answer_g_draws_that_share_no_number_are_refused_by_both_routes(self):
        disjoint = [list(range(7 * group + 1, 7 * group + 8)) for group in range(5)]
        with self.assertRaisesRegex(MethodFailed, r'W = 0'):
            e74.sandpile_by_grains(disjoint, 1, 35)
        with self.assertRaisesRegex(MethodFailed, r'V = 0'):
            e74.sandpile_by_definition(disjoint, 1, 35)


class TheRoutes(unittest.TestCase):
    """Section 5 and E74-C03: the routes at every earlier origin, exact ties, the ring's symmetry."""

    def test_the_routes_agree_at_every_prefix_of_real_length_histories_and_their_reversals(self):
        generator = random.Random(7403)
        for name, (size, drawn) in BARRELS.items():
            for total in (104, 239, 452):
                draws = invented(generator, size, drawn, total)
                for history in (draws, draws[::-1]):
                    both_routes(history, 1, size)          # every prefix's sums; heights, probes, scores at the end

    def test_equal_probes_score_exactly_alike_and_unequal_probes_do_not(self):
        generator = random.Random(7404)
        seen_signs = set()
        for name, (size, drawn) in BARRELS.items():
            for _ in range(8):
                _, running, probes, scores = both_routes(invented(generator, size, drawn, 150), 1, size)
                seen_signs.add((running[-1][0] > 0) - (running[-1][0] < 0))
                for (first, a), (second, b) in itertools.combinations(enumerate(probes, start=1), 2):
                    if running[-1][0] == 0:
                        self.assertEqual(scores[first], scores[second])
                    else:
                        self.assertEqual(scores[first] == scores[second], a == b, (name, first, second))
        self.assertEqual(seen_signs, {-1, 1}, 'invented histories should give strengths of either sign')

    def test_turning_or_mirroring_the_ring_moves_the_scores_with_the_labels_and_shuffling_changes_them(self):
        generator = random.Random(7405)
        draws = invented(generator, 35, 7, 160, low=0)
        scores = e74.sandpile_by_grains(draws, 0, 34)[3]
        for turn in (1, 17, 34):
            turned = e74.sandpile_by_grains([sorted((n + turn) % 35 for n in d) for d in draws], 0, 34)[3]
            self.assertEqual([turned[(n + turn) % 35] for n in range(35)], [scores[n] for n in range(35)])
        mirrored = e74.sandpile_by_grains([sorted((-n) % 35 for n in d) for d in draws], 0, 34)[3]
        self.assertEqual([mirrored[(-n) % 35] for n in range(35)], [scores[n] for n in range(35)])
        relabel = list(range(35))
        generator.shuffle(relabel)
        shuffled = e74.sandpile_by_grains([sorted(relabel[n] for n in d) for d in draws], 0, 34)[3]
        self.assertNotEqual(sorted(shuffled.values()), sorted(scores.values()))

    def test_a_later_draw_leaves_the_earlier_running_sums_alone(self):
        generator = random.Random(7406)
        draws = invented(generator, 47, 7, 130)
        _, running, _, _ = e74.sandpile_by_grains(draws, 1, 47)
        _, longer, _, _ = e74.sandpile_by_grains(draws + invented(generator, 47, 7, 5), 1, 47)
        self.assertEqual(longer[:len(running)], running)


class Refusals(unittest.TestCase):

    def task_and_view(self, game, rows, target):
        task = SimpleNamespace(method_id='E_74', variant_id=VARIANT, observation_view='UNORDERED_SET',
                               include_dates=False, game_id=game, target_draw_number=target)
        view = SimpleNamespace(game_id=game, method_id='E_74', variant_id=VARIANT, target=target,
                               kind='UNORDERED_SET', draw_date=None,
                               draw_number=list(range(target - len(rows), target)), simple_rows=lambda: rows)
        return task, view

    def test_the_public_minimum_is_104_earlier_draws_in_both_games(self):
        generator = random.Random(104)
        for game, rows_of, wanted_barrels in (
                ('POWERBALL', lambda: {'main': sorted(generator.sample(range(1, 36), 7)),
                                       'powerball': generator.randint(1, 20)}, {'MAIN', 'POWERBALL'}),
                ('OZLOTTO', lambda: {'main': sorted(generator.sample(range(1, 48), 7))}, {'MAIN'})):
            for earlier, wanted in ((103, set()), (104, wanted_barrels)):
                task, view = self.task_and_view(game, [rows_of() for _ in range(earlier)], 2000 + earlier)
                self.assertEqual(set(e74.compute(task, view).barrels), wanted, (game, earlier))

    def test_w_nought_is_a_refusal_and_too_short_a_history_is_the_public_empty_return(self):
        # 103 draws of the same seven numbers: too short, so no barrel at all, not a refusal.
        same = [{'main': [1, 2, 3, 4, 5, 6, 7], 'powerball': 1}] * 103
        task, view = self.task_and_view('POWERBALL', same, 3000)
        self.assertEqual(e74.compute(task, view).barrels, {})
        # The barrels' own W = 0 (no draw before which the probes differed) is MethodFailed, never an empty return.
        with self.assertRaisesRegex(MethodFailed, r'W = 0'):
            e74.sandpile_by_grains([[1, 2, 3, 4, 5, 6, 7]] * 2, 1, 35)

    def a_clean_record(self):
        generator = random.Random(9)
        rows = [{'main': sorted(generator.sample(range(1, 36), 7)), 'powerball': generator.randint(1, 20)}
                for _ in range(104)]
        task, view = self.task_and_view('POWERBALL', rows, 3000)
        output = e74.compute(task, view)
        record = {'record_status': 'PREDICTION_AVAILABLE', 'barrels': {
            barrel: {'scores': [output.barrels[barrel].ranking.scores[number] for number in sorted(
                output.barrels[barrel].ranking.scores)], 'probability': {'kind': 'NONE'}} for barrel in output.barrels}}
        return task, view, record

    def test_verify_accepts_its_own_record_and_refuses_an_altered_score(self):
        task, view, record = self.a_clean_record()
        self.assertIsNone(e74.verify(task, view, record, None))
        record['barrels']['MAIN']['scores'][3] *= 1 + 1e-6
        with self.assertRaisesRegex(ValueError, 'barrel MAIN number 4: .* differs from the second route'):
            e74.verify(task, view, record, None)

    def test_verify_turns_the_second_routes_methodfailed_into_valueerror(self):
        task, view, record = self.a_clean_record()
        planted = MethodFailed('planted for the test: no strength can be fitted')
        with mock.patch.object(e74, 'sandpile_by_definition', side_effect=planted) as second_route:
            with self.assertRaisesRegex(ValueError, 'the second route failed: planted for the test') as caught:
                e74.verify(task, view, record, None)
        self.assertIs(caught.exception.__cause__, planted)
        self.assertEqual(second_route.call_count, 1)
        self.assertIsNone(e74.verify(task, view, record, None))        # the clean record is still accepted

    def test_the_batch_check_refuses_a_wrong_state_and_verify_says_so(self):
        # E74-C03: a controlled wrong state, not a score mismatch. The batch stabilisation is made to give heights
        # that differ in one place from those carried draw by draw; the record itself is clean.
        task, view, record = self.a_clean_record()
        real_batch = e74._batch_state

        def one_place_off(counts):
            heights = real_batch(counts)
            heights[0] = (heights[0] + 1) % e74.THRESHOLD
            return heights

        with mock.patch.object(e74, '_batch_state', side_effect=one_place_off) as batch:
            with self.assertRaisesRegex(MethodFailed, 'do not give the heights carried draw by draw'):
                e74.evidence_by_definition(ANSWER_E, 5, 0)
            with self.assertRaisesRegex(ValueError, 'the second route failed: .*do not give the heights') as caught:
                e74.verify(task, view, record, None)
        self.assertIsInstance(caught.exception.__cause__, MethodFailed)
        self.assertEqual(batch.call_count, 2)
        self.assertIsNone(e74.verify(task, view, record, None))        # the clean record is still accepted

    def test_a_task_for_another_method_id_and_malformed_draws_are_refused(self):
        task, view, _ = self.a_clean_record()
        with self.assertRaises(ValueError):
            e74.compute(SimpleNamespace(**{**vars(task), 'method_id': 'E_074'}), view)
        for draws, low, high in (([[1, 1]], 1, 5), ([[1, 2], [3]], 1, 5), ([[0, 1]], 1, 5), ([[1]], 1, 2),
                                 ([], 1, 5), ([[1, 2, 3, 4, 5]], 1, 5)):
            for route in (e74.sandpile_by_grains, e74.sandpile_by_definition):
                with self.assertRaises(ValueError, msg=(draws, low, high)):
                    route(draws, low, high)


class TheVariant(unittest.TestCase):

    def test_the_variant_the_constants_and_the_interface(self):
        self.assertEqual({name: v.minimum_earlier_draws for name, v in VARIANTS.items()}, {VARIANT: 104})
        self.assertEqual((e74.METHOD_ID, e74.OBSERVATION_VIEW, e74.THRESHOLD, e74.FULL, e74.FEWEST_PLACES,
                          e74.RELATIVE_TOLERANCE, e74.ABSOLUTE_FLOOR),
                         ('E_74', 'UNORDERED_SET', 3, 2, 3, 1e-9, 1e-12))
        lines = []
        self.assertEqual(diagnose.main([f'E_074/{VARIANT}'], say=lines.append), 0, '\n'.join(map(str, lines)))


if __name__ == '__main__':
    unittest.main()
