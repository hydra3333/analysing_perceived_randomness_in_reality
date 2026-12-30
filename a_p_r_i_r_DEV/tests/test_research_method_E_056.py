"""Tests of E_56 (The Fortunes of Simple Predictors: follow or fade).

Each test is named for the rule it proves; each rule has a planted fault that a test catches (the build's decision
log entry). All on invented draws; no test reads real results or lets the real updater run.
(doc/Predictive_Randomness_E56_Method_Specification_v0_4.md, RAT-182, sections 2, 3, 5, 6, 7 and 8.)

The family is floating point: the two routes are compared within the tolerance, never by equality of bits; exact
are only the known answers' fractions where the arithmetic is exact, the ties of numbers with equal raw values, the
noughts of silent rules and the +0.0 of neutral forecasts. Known answers A to G are the specification's (G the
reviewer's toy of E56-B01).

Which of the project's own modules it uses
    E_056.core_v1      both routes of the four variants, the rules, the scale, the discounts, the final scorings
    E_056.variants     VARIANTS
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
from E_056 import core_v1 as e56                            # noqa: E402
from E_056.variants import VARIANTS                         # noqa: E402
from research.method_api import MethodFailed                # noqa: E402

MEMORY1, MEMORY13, FULL, DIRECT = ('FORTUNES_MEMORY1_V1', 'FORTUNES_MEMORY13_V1', 'FORTUNES_FULL_MEMORY_V1',
                                   'FORTUNES_DIRECT_V1')
MEMORIES = {MEMORY1: 0.0, MEMORY13: 12 / 13, FULL: 1.0}

# The real barrels' sizes (n, k): Powerball's main barrel, its ball, Oz Lotto's main barrel.
BARRELS = {'Powerball main': (35, 7), 'Powerball ball': (20, 1), 'Oz Lotto main': (47, 7)}

# Known answer A (section 6): five numbers from 0, one a draw; and the reviewer's toy, known answer G.
ANSWER_A = [[0], [0], [0], [1]]
ANSWER_G = [[0], [0], [1], [0]]


def invented(generator, size, drawn, total, low=1):
    """`total` invented draws of `drawn` distinct numbers from low .. low + size - 1, each sorted."""
    return [sorted(generator.sample(range(low, low + size), drawn)) for _ in range(total)]


def close(first, second, largest=None):
    """Within verify's tolerance: max(1e-9 relative, 1e-12), taken against the largest size where given."""
    scale = abs(second) if largest is None else largest
    return abs(first - second) <= max(e56.RELATIVE_TOLERANCE * scale, e56.ABSOLUTE_FLOOR)


def both_fortunes(draws, low, high, memory):
    """Both routes of a fortune variant on one history; asserts G, V, the target's fortunes and the scores agree
    within the tolerance (G against an absolute floor near nought). Returns route 1's tuple."""
    first = e56.fortunes_by_counts(draws, low, high, memory)
    second = e56.fortunes_by_definition(draws, low, high, memory)
    assert abs(first[0] - second[0]) <= 1e-9 * max(1.0, abs(second[0])), ('G differs', first[0], second[0])
    assert close(first[1], second[1]), ('V differs', first[1], second[1])
    assert all(abs(a - b) <= 1e-9 * max(1.0, abs(b)) for a, b in zip(first[2], second[2])), 'fortunes differ'
    largest = max([abs(score) for score in first[4].values()] + [0.0])
    for number, score in first[4].items():
        assert close(score, second[4][number], largest), (number, score, second[4][number])
    return first


def both_direct(draws, low, high):
    """Both routes of the direct variant on one history; asserts the scores agree within the tolerance. Returns
    route 1's tuple."""
    first = e56.direct_by_counts(draws, low, high)
    second = e56.direct_by_definition(draws, low, high)
    largest = max([abs(score) for score in first[3].values()] + [0.0])
    for number, score in first[3].items():
        assert close(score, second[2][number], largest), (number, score, second[2][number])
    for m in range(3):
        mean = first[0][m] / first[1][m] if first[1][m] else 0.0
        assert abs(mean - second[0][m]) <= 1e-9 * max(1.0, abs(mean)), ('weights differ', m)
    return first


def exact(scores, wanted):
    """Every score within 1e-15 of the exact fraction (the known answers)."""
    return all(abs(scores[j] - float(w)) <= 1e-15 for j, w in enumerate(wanted))


def every_score_nought(scores):
    return all(score == 0.0 and math.copysign(1.0, score) == 1.0 for score in scores.values())


class TheRules(unittest.TestCase):
    """Sections 2.1 and 2.2: the three spans, the scale, the success, silence."""

    def test_the_three_spans_share_no_draw_and_partition_the_earlier_draws(self):
        generator = random.Random(5601)
        history = invented(generator, 35, 7, 40, low=0)
        incidence, tables = e56.rule_tables(history, 35, 7)
        for t in range(41):
            last = set(range(max(t - 1, 0), t))
            recent = set(range(max(t - 1 - e56.SPAN, 0), max(t - 1, 0)))
            long_ = set(range(0, max(t - 1 - e56.SPAN, 0)))
            self.assertFalse(last & recent or last & long_ or recent & long_, t)
            self.assertEqual(last | recent | long_, set(range(t)), t)
        # a change in one span's draw moves only that rule's values: change draw 10 at origin 30 (LONG's span)
        changed = [list(draw) for draw in history]
        changed[10] = sorted(set(range(35)) - set(history[10]))[:7]
        _, again = e56.rule_tables(changed, 35, 7)
        self.assertTrue(np.array_equal(tables[0][30], again[0][30]) and np.array_equal(tables[1][30], again[1][30]))
        self.assertFalse(np.array_equal(tables[2][30], again[2][30]))

    def test_the_rules_speak_from_origins_2_3_and_15_and_a_silent_rule_is_exactly_nought(self):
        history = invented(random.Random(5602), 35, 7, 20, low=0)
        _, tables = e56.rule_tables(history, 35, 7)
        first = [min(t for t in range(21) if tables[m][t].any()) + 1 for m in range(3)]
        self.assertEqual(first, [2, 3, 15])
        self.assertEqual(e56.scaled_by_counts([2, 2, 2, 2, 2], 5, 1), [0.0] * 5)
        self.assertEqual(e56.scaled_by_counts([1, 0, 0, 0, 0], 5, 1), [2.0, -0.5, -0.5, -0.5, -0.5])

    def test_answer_b_every_success_has_fair_mean_nought_and_variance_one_over_every_next_draw(self):
        generator = np.random.default_rng(5603)
        checked = 0
        for n, k in ((6, 2), (7, 3), (9, 1)):
            history = [sorted(generator.choice(n, size=k, replace=False).tolist()) for _ in range(30)]
            _, tables = e56.rule_tables(history, n, k)
            for t in (2, 5, 14, 20, 30):
                for m in range(3):
                    if not tables[m][t].any():
                        continue
                    values = [tables[m][t][list(draw)].sum() for draw in itertools.combinations(range(n), k)]
                    self.assertLess(abs(np.mean(values)), 1e-14)
                    self.assertLess(abs(np.mean(np.square(values)) - 1), 1e-14)
                    checked += 1
        self.assertGreater(checked, 30)

    def test_route_1s_scale_equals_route_2s_at_every_origin(self):
        history = invented(random.Random(5604), 20, 1, 60, low=0)
        _, tables = e56.rule_tables(history, 20, 1)
        spans = e56._Spans(20)
        for t in range(61):
            rules = spans.rules(history, t, 1)
            for m in range(3):
                self.assertLess(float(np.abs(np.array(rules[m]) - tables[m][t]).max()), 1e-14, (t, m))
            if t < 60:
                spans.move_on(history, t)


class KnownAnswers(unittest.TestCase):
    """Section 6: known answers A to G."""

    def test_answer_a_a_whole_forecast_by_hand_in_all_four_variants(self):
        wanted = {1.0: (Fraction(1), Fraction(40), ['1/32', '5/32', '-1/16', '-1/16', '-1/16']),
                  12 / 13: (Fraction(14, 13), Fraction(6452, 169),
                            ['5523/167752', '25683/167752'] + ['-5201/83876'] * 3),
                  0.0: (Fraction(2), Fraction(20), ['-3/40', '-3/40', '1/20', '1/20', '1/20'])}
        for memory, (evidence, spread, scores) in wanted.items():
            found = both_fortunes(ANSWER_A, 0, 4, memory)
            self.assertLess(abs(found[0] - float(evidence)), 1e-14, memory)
            self.assertLess(abs(found[1] - float(spread)), 1e-12, memory)
            self.assertTrue(exact(found[4], [Fraction(s) for s in scores]), (memory, found[4]))
        totals, counts, _, scores, _ = both_direct(ANSWER_A, 0, 4)
        self.assertEqual((totals, counts), ([3.5, 1.5, 0.0], [3, 2, 0]))
        self.assertTrue(exact(scores, [Fraction(11, 12), Fraction(47, 24)] + [Fraction(-23, 24)] * 3), scores)

    def test_answer_g_the_full_memory_turns_its_own_totals_round_and_the_direct_variant_does_not(self):
        evidence, spread, fortunes, _, scores, _ = both_fortunes(ANSWER_G, 0, 4, 1.0)
        self.assertEqual(fortunes, [1.0, 1.5, 0.0])
        self.assertLess(abs(evidence + 11 / 4), 1e-14)
        self.assertLess(abs(spread - 55 / 8), 1e-14)
        self.assertTrue(exact(scores, [Fraction(-37, 20), Fraction(-1, 10)] + [Fraction(13, 20)] * 3), scores)
        self.assertEqual(min(scores, key=scores.get), 0)
        _, _, _, direct, _ = both_direct(ANSWER_G, 0, 4)
        self.assertTrue(exact(direct, [Fraction(95, 48), Fraction(5, 24)] + [Fraction(-35, 48)] * 3), direct)
        self.assertEqual(max(direct, key=direct.get), 0)

    def test_answer_c_the_same_draw_every_time_is_followed(self):
        same = [[1, 2, 3, 4, 5, 6, 7]] * 110
        evidence, _, fortunes, _, scores, _ = both_fortunes(same, 1, 35, 12 / 13)
        self.assertGreater(evidence, 0.0)
        self.assertTrue(all(value > 70 for value in fortunes))
        self.assertEqual(sorted(sorted(scores, key=scores.get)[-7:]), [1, 2, 3, 4, 5, 6, 7])

    def test_answer_d_two_balls_taking_turns_score_the_other_ball_uniquely_best(self):
        for length in (110, 111):
            history = [[t % 2] for t in range(length)]
            evidence, _, fortunes, _, scores, _ = both_fortunes(history, 0, 19, 12 / 13)
            self.assertGreater(evidence, 0.0)
            self.assertLess(fortunes[0], 0.0)
            best = max(scores.values())
            self.assertEqual([j for j, s in scores.items() if s == best], [1 - history[-1][0]])

    def test_answer_e_the_identity_of_the_squares_on_the_reviewers_toy(self):
        successes, memory = (0.5, -1.0, 2.0, 0.0, -0.3), 0.9
        fortune, direct, squares = 0.0, 0.0, 0.0
        for a in successes:
            direct += fortune * a
            after = memory * fortune + a
            squares += after * after - memory * memory * fortune * fortune - a * a
            fortune = after
        self.assertLess(abs(direct + 2.00635), 1e-12)
        self.assertLess(abs(squares / (2 * memory) - direct), 1e-12)

    def test_answer_f_too_little_to_fit(self):
        for memory in MEMORIES.values():
            for route in (e56.fortunes_by_counts, e56.fortunes_by_definition):
                with self.assertRaisesRegex(MethodFailed, r'V = 0'):
                    route([[0], [1]], 0, 4, memory)
        both_direct([[0], [1]], 0, 4)                                       # LAST has spoken once: it answers
        for route in (e56.direct_by_counts, e56.direct_by_definition):
            with self.assertRaisesRegex(MethodFailed, 'no rule spoke'):
                route([[0]], 0, 4)


class TheRoutes(unittest.TestCase):
    """Section 5: the routes at every prefix, the identity, independent final arithmetic, no leakage."""

    def test_the_routes_of_all_four_variants_agree_at_every_prefix(self):
        generator = random.Random(5605)
        for name, (size, drawn) in BARRELS.items():
            history = invented(generator, size, drawn, 120)
            for end in range(3, len(history) + 1):
                for memory in MEMORIES.values():
                    both_fortunes(history[:end], 1, size, memory)
                both_direct(history[:end], 1, size)

    def test_the_routes_agree_on_real_length_histories_and_their_reversals(self):
        generator = random.Random(5606)
        for name, (size, drawn) in BARRELS.items():
            for total in (104, 239, 452):
                draws = invented(generator, size, drawn, total)
                for history in (draws, draws[::-1]):
                    for memory in MEMORIES.values():
                        both_fortunes(history, 1, size, memory)
                    both_direct(history, 1, size)

    def test_no_leakage_a_later_draw_leaves_every_earlier_origins_sums_and_weights_alone(self):
        generator = random.Random(5607)
        history = invented(generator, 35, 7, 120)
        other = history + invented(generator, 35, 7, 30)
        another = history + invented(generator, 35, 7, 30)
        for memory in MEMORIES.values():
            first = e56.fortunes_by_counts(other, 1, 35, memory)[5]
            second = e56.fortunes_by_counts(another, 1, 35, memory)[5]
            self.assertEqual(first[:120], second[:120])
            self.assertEqual(first[:120], e56.fortunes_by_counts(history, 1, 35, memory)[5])
        first = e56.direct_by_counts(other, 1, 35)[4]
        self.assertEqual(first[:120], e56.direct_by_counts(another, 1, 35)[4][:120])
        # a fortune first shows a success at the next origin: memory 1's fortune at the target is the last success
        _, tables = e56.rule_tables([[x - 1 for x in d] for d in history], 35, 7)
        last = [float(tables[m][119][[x - 1 for x in history[119]]].sum()) for m in range(3)]
        fortunes = e56.fortunes_by_counts(history, 1, 35, 0.0)[2]
        self.assertTrue(all(abs(a - b) < 1e-12 for a, b in zip(fortunes, last)))

    def test_a_final_fortune_carried_wrongly_breaks_the_identity_and_verify_says_so(self):
        real = e56._discounts

        def final_row_off(total, memory):
            discounts = real(total, memory)
            discounts[total, total - 1] += 0.5              # the final fortunes only; G (rows before T) unchanged
            return discounts                                # (the first draw's successes are nought: a silent start)

        for variant in (MEMORY13, FULL):
            task, view, record = Refusals().a_clean_record(variant)
            self.assertIsNone(e56.verify(task, view, record, None))
            with mock.patch.object(e56, '_discounts', side_effect=final_row_off):
                with self.assertRaisesRegex(MethodFailed, 'identity of the squares does not hold'):
                    e56.fortunes_by_definition(invented(random.Random(1), 35, 7, 120), 1, 35, MEMORIES[variant])
                with self.assertRaisesRegex(ValueError, 'the second route failed: .*identity of the squares') as caught:
                    e56.verify(task, view, record, None)
            self.assertIsInstance(caught.exception.__cause__, MethodFailed)
            self.assertIsNone(e56.verify(task, view, record, None))

    def test_memory_1_the_matrix_equals_the_recursion_without_an_identity(self):
        history = invented(random.Random(5608), 20, 1, 80, low=0)
        discounts = e56._discounts(80, 0.0)
        self.assertTrue(np.array_equal(discounts, np.eye(81, 80, k=-1)))     # fortune(t) = success(t-1)
        both_fortunes(history, 0, 19, 0.0)

    def test_a_fault_in_route_1s_final_scoring_alone_is_refused_by_verify(self):
        # E75-B01's lesson: route 2 writes its own final arithmetic. With route 1's scoring made wrong in scale or
        # sign for both compute and verify, verify must still refuse; it would not if route 2 shared it.
        real_strength, real_direct = e56._strength_scores, e56._direct_scores
        faults = {'scale': lambda scores: {j: score * 1.5 for j, score in scores.items()},
                  'sign': lambda scores: {j: -score for j, score in scores.items()}}
        for variant in VARIANTS:
            for name, fault in faults.items():
                with mock.patch.object(e56, '_strength_scores', lambda *a: fault(real_strength(*a))), \
                        mock.patch.object(e56, '_direct_scores', lambda *a: fault(real_direct(*a))):
                    task, view, record = Refusals().a_clean_record(variant)
                    with self.assertRaisesRegex(ValueError, 'differs from the second route', msg=(variant, name)):
                        e56.verify(task, view, record, None)

    def test_equal_raw_values_score_exactly_alike_and_renaming_renames_the_scores(self):
        generator = random.Random(5609)
        history = invented(generator, 35, 7, 150, low=0)
        incidence, _ = e56.rule_tables(history, 35, 7)
        counts = incidence.sum(axis=0)
        recent = incidence[-13:-1].sum(axis=0)
        last = incidence[-1]
        keys = [(last[j], recent[j], counts[j] - recent[j] - last[j]) for j in range(35)]
        permutation = list(range(35))
        generator.shuffle(permutation)
        renamed = [sorted(permutation[x] for x in draw) for draw in history]
        for variant, settings in VARIANTS.items():
            scores = e56.scores_by_route_1(settings, history, 0, 34)
            for a, b in itertools.combinations(range(35), 2):
                if keys[a] == keys[b]:
                    self.assertEqual(scores[a], scores[b], (variant, a, b))
            again = e56.scores_by_route_1(settings, renamed, 0, 34)
            largest = max(abs(s) for s in scores.values())
            for j in range(35):
                self.assertTrue(close(again[permutation[j]], scores[j], largest), (variant, j))

    def test_both_signs_of_strength_and_of_the_direct_weights_occur(self):
        generator = random.Random(5610)
        signs = {memory: set() for memory in MEMORIES.values()}
        weights = set()
        for _ in range(12):
            history = invented(generator, 20, 1, 150)
            for memory in MEMORIES.values():
                evidence = e56.fortunes_by_counts(history, 1, 20, memory)[0]
                signs[memory].add(evidence > 0)
            totals, counts, _, _, _ = e56.direct_by_counts(history, 1, 20)
            weights.update(total > 0 for total, count in zip(totals, counts) if count)
        self.assertEqual(signs, {memory: {False, True} for memory in MEMORIES.values()})
        self.assertEqual(weights, {False, True})


class Neutral(unittest.TestCase):
    """Section 7: refusals and neutral forecasts, at the arithmetic of each route."""

    def test_evidence_of_nought_with_a_scale_gives_every_score_plus_nought_by_each_routes_own_arithmetic(self):
        feature = [-3.0, 0.0, 1.0, 1.0, 1.0]
        for evidence in (0.0, -0.0):
            self.assertTrue(every_score_nought(e56._strength_scores(evidence, 12.0, feature, 0, 'refused')))
            self.assertTrue(every_score_nought(e56._scores_by_strength(evidence, 12.0, np.array(feature), 0)))
        with self.assertRaisesRegex(MethodFailed, 'V = 0'):
            e56._strength_scores(1.0, 0.0, feature, 0, 'refused: V = 0')
        with self.assertRaisesRegex(MethodFailed, 'V = 0'):
            e56._scores_by_strength(1.0, 0.0, np.array(feature), 0)

    def test_the_direct_variant_with_weights_of_nought_is_neutral_not_refused(self):
        # The reviewer's fixture: n 4, k 2, draws {0,1}, {0,2}: an overlap of 1, its fair mean; LAST's mean success 0.
        totals, counts, _, scores, _ = both_direct([[0, 1], [0, 2]], 0, 3)
        self.assertEqual(counts, [1, 0, 0])
        self.assertLess(abs(totals[0]), 1e-15)
        self.assertTrue(every_score_nought(scores))
        _, _, second = e56.direct_by_definition([[0, 1], [0, 2]], 0, 3)
        self.assertTrue(every_score_nought(second))

    def test_a_silent_origin_adds_nothing_and_is_not_counted(self):
        # LONG first speaks at origin 15: its count is the number of origins from then on, not every origin.
        history = invented(random.Random(5611), 35, 7, 40, low=0)
        totals, counts, _, _, _ = e56.direct_by_counts(history, 0, 34)
        self.assertEqual(counts, [39, 38, 26])


class Refusals(unittest.TestCase):

    def task_and_view(self, variant, game, rows, target):
        task = SimpleNamespace(method_id='E_56', variant_id=variant, observation_view='UNORDERED_SET',
                               include_dates=False, game_id=game, target_draw_number=target)
        view = SimpleNamespace(game_id=game, method_id='E_56', variant_id=variant, target=target,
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
                    self.assertEqual(set(e56.compute(task, view).barrels), wanted, (variant, game, earlier))

    def a_clean_record(self, variant):
        generator = random.Random(9)
        rows = [{'main': sorted(generator.sample(range(1, 36), 7)), 'powerball': generator.randint(1, 20)}
                for _ in range(130)]
        task, view = self.task_and_view(variant, 'POWERBALL', rows, 3000)
        output = e56.compute(task, view)
        record = {'record_status': 'PREDICTION_AVAILABLE', 'barrels': {
            barrel: {'scores': [output.barrels[barrel].ranking.scores[number] for number in sorted(
                output.barrels[barrel].ranking.scores)], 'probability': {'kind': 'NONE'}} for barrel in output.barrels}}
        return task, view, record

    def test_verify_accepts_its_own_record_and_refuses_an_altered_score_for_every_variant(self):
        for variant in VARIANTS:
            task, view, record = self.a_clean_record(variant)
            self.assertIsNone(e56.verify(task, view, record, None), variant)
            record['barrels']['MAIN']['scores'][3] *= 1 + 1e-6
            with self.assertRaisesRegex(ValueError, 'barrel MAIN number 4: .* differs from the second route'):
                e56.verify(task, view, record, None)

    def test_verify_turns_the_second_routes_methodfailed_into_valueerror(self):
        for variant in VARIANTS:
            second = 'direct_by_definition' if variant == DIRECT else 'fortunes_by_definition'
            task, view, record = self.a_clean_record(variant)
            planted = MethodFailed('planted for the test')
            with mock.patch.object(e56, second, side_effect=planted) as route:
                with self.assertRaisesRegex(ValueError, 'the second route failed: planted for the test') as caught:
                    e56.verify(task, view, record, None)
            self.assertIs(caught.exception.__cause__, planted)
            self.assertEqual(route.call_count, 1)
            self.assertIsNone(e56.verify(task, view, record, None))

    def test_a_task_for_another_method_id_and_malformed_draws_are_refused(self):
        task, view, _ = self.a_clean_record(MEMORY13)
        with self.assertRaises(ValueError):
            e56.compute(SimpleNamespace(**{**vars(task), 'method_id': 'E_056'}), view)
        routes = (lambda d, low, high: e56.fortunes_by_counts(d, low, high, 1.0),
                  lambda d, low, high: e56.fortunes_by_definition(d, low, high, 0.0),
                  e56.direct_by_counts, e56.direct_by_definition)
        for draws, low, high in (([[1, 1]], 1, 5), ([[1, 2], [3]], 1, 5), ([[0, 1]], 1, 5), ([[1]], 1, 1),
                                 ([], 1, 5), ([[1, 2, 3, 4, 5]], 1, 5)):
            for route in routes:
                with self.assertRaises(ValueError, msg=(draws, low, high)):
                    route(draws, low, high)


class TheVariants(unittest.TestCase):

    def test_the_variants_the_constants_and_the_interface(self):
        self.assertEqual({name: (v.minimum_earlier_draws, v.form, v.memory) for name, v in VARIANTS.items()},
                         {MEMORY1: (104, 'FORTUNES', 0.0), MEMORY13: (104, 'FORTUNES', 12 / 13),
                          FULL: (104, 'FORTUNES', 1.0), DIRECT: (104, 'DIRECT', 0.0)})
        self.assertEqual((e56.METHOD_ID, e56.OBSERVATION_VIEW, e56.SPAN, e56.RULES, e56.FEWEST_NUMBERS,
                          e56.IDENTITY_TOLERANCE, e56.RELATIVE_TOLERANCE, e56.ABSOLUTE_FLOOR),
                         ('E_56', 'UNORDERED_SET', 12, ('LAST', 'RECENT', 'LONG'), 2, 1e-9, 1e-9, 1e-12))
        for variant in VARIANTS:
            lines = []
            self.assertEqual(diagnose.main([f'E_056/{variant}'], say=lines.append), 0, '\n'.join(map(str, lines)))


if __name__ == '__main__':
    unittest.main()
