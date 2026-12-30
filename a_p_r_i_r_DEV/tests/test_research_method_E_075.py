"""Tests of E_75 (Time's Arrow, the circulation of appearances between consecutive draws).

Each test is named for the rule it proves; each rule has a planted fault that a test catches (the build's decision
log entry). All on invented draws; no test reads real results or lets the real updater run.
(doc/Predictive_Randomness_E75_Method_Specification_v0_5.md, RAT-181, sections 2, 3, 5, 6, 7 and 8.)

The two circulations are whole numbers until their last division, so their two routes' sums, flows and scores must
be equal exactly (route 2's sums and flows are n and n^2 times route 1's). The vortex is floating point: its routes
agree within rounding, and exactly in the noughts and ties its guards make. Known answers A to K are the
specification's (B, C, F, G, H, I and K first the reviewer's), each reproduced by Claude's scratch.

Which of the project's own modules it uses
    E_075.core_v1      both routes of the three variants, the flows, the table, the plane, the guards, the moments
    E_075.variants     VARIANTS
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
from E_075 import core_v1 as e75                            # noqa: E402
from E_075.variants import VARIANTS                         # noqa: E402
from research.method_api import MethodFailed                # noqa: E402

LEFT_OUT = 'ARROW_CIRCULATION_V1'
VORTEX = 'ARROW_VORTEX_V1'
INCLUDED = 'ARROW_CIRCULATION_LATEST_V1'

# The real barrels' sizes (n, k): Powerball's main barrel, its ball, Oz Lotto's main barrel.
BARRELS = {'Powerball main': (35, 7), 'Powerball ball': (20, 1), 'Oz Lotto main': (47, 7)}

# Known answer A (section 6): five numbers from 0, two a draw.
ANSWER_A = [[0, 1], [1, 2], [2, 3], [0, 3], [1, 2]]

# Known answer B: three pairs in turn three times, then the first pair again; six numbers from 0.
ANSWER_B = [[0, 1], [2, 3], [4, 5]] * 3 + [[0, 1]]

# The reviewer's permutations of known answers F and G (number i is renamed to PERMUTATION[i]).
PERMUTATION_F = [4, 2, 17, 1, 5, 19, 15, 8, 6, 10, 12, 3, 7, 16, 18, 0, 9, 13, 11, 14]
PERMUTATION_G = [1, 4, 10, 8, 0, 5, 3, 16, 11, 15, 18, 6, 12, 19, 14, 13, 7, 9, 17, 2]


def invented(generator, size, drawn, total, low=1):
    """`total` invented draws of `drawn` distinct numbers from low .. low + size - 1, each sorted."""
    return [sorted(generator.sample(range(low, low + size), drawn)) for _ in range(total)]


def balls(sequence):
    """One ball a draw: [0, 1] -> [[0], [1]]."""
    return [[ball] for ball in sequence]


def renamed(draws, permutation):
    """The same draws with number i renamed permutation[i]."""
    return [sorted(permutation[number] for number in draw) for draw in draws]


def both_circulations(draws, low, high, latest):
    """Both routes of a circulation on one history; asserts their sums, flows and scores equal exactly.

    Returns route 1's (E, W, the flow at the target, scores)."""
    first = e75.circulation_by_counts(draws, low, high, latest)
    second = e75.circulation_by_centred(draws, low, high, latest)
    size = high - low + 1
    assert second[0] == size * first[0], 'evidence differs'
    assert second[1] == size * size * first[1], 'scale differs'
    assert second[2] == [size * value for value in first[2]], 'flow at the target differs'
    assert second[3] == first[3], 'scores differ'
    return first


def both_vortices(draws, low, high):
    """Both routes of the vortex on one history; asserts their scores agree within 1e-12 of the largest score or
    within verify's absolute floor (1e-12), whichever is wider, and that the exact noughts the guards made in the
    guarded flow at the target fall in the same places. Score noughts are not compared: where the evidence is
    nought in exact arithmetic, rounding can leave it exactly 0.0 by one route and about 1e-16 by the other
    (specification 2.4, "what the guards do not promise"; the reviewer's E75-C02).

    Returns (route 1's (E_v, W_v, the guarded flow at the target, scores), route 2's)."""
    first = e75.vortex_by_counts(draws, low, high)
    second = e75.vortex_by_centred(draws, low, high)
    largest = max([abs(score) for score in first[3].values()] + [1e-300])
    for number, score in first[3].items():
        assert abs(score - second[3][number]) <= max(1e-12 * largest, e75.ABSOLUTE_FLOOR), (number, score,
                                                                                            second[3][number])
    assert ((first[2] == 0.0) == (second[2] == 0.0)).all(), 'the guarded noughts differ'
    return first, second


def target_table_and_flows(history, size, drawn):
    """For the vortex fixtures: route 1's table M and whole flow b at the target, and route 2's table C and flow a,
    each built apart (the last draw is the probe; the hand-on into it is left out)."""
    flows, _ = e75.flows_by_counts(history, size, drawn, False)
    raw = [[0] * size for _ in range(size)]
    centred = e75._centred_draws(history, size, drawn)
    table = np.zeros((size, size), dtype=np.int64)
    for t in range(1, len(history) - 1):
        e75._count_hand_on(raw, history[t - 1], history[t])
        table += e75._scaled_hand_on(centred[t - 1], centred[t])
    return (e75.circulation_table(raw, size), flows[-1],
            table, table[history[-1], :].sum(axis=0).astype(float))


def every_score_nought(scores):
    return all(score == 0.0 and math.copysign(1.0, score) == 1.0 for score in scores.values())


class TheTable(unittest.TestCase):
    """Sections 2.1, 2.2 and 2.5: the table, the own trend, the two flows and their exact difference."""

    def test_the_table_is_antisymmetric_its_rows_sum_to_nought_and_the_own_trend_is_its_closed_form(self):
        generator = random.Random(7501)
        for name, (size, drawn) in BARRELS.items():
            history = invented(generator, size, drawn, 60, low=0)
            raw = [[0] * size for _ in range(size)]
            for before, after in zip(history, history[1:]):
                e75._count_hand_on(raw, before, after)
            trend = np.array(raw).sum(axis=0)
            wanted = [drawn * ((j in history[-1]) - (j in history[0])) for j in range(size)]
            self.assertEqual(trend.tolist(), wanted, name)
            table = e75.circulation_table(raw, size)
            self.assertTrue((table == -table.T).all(), name)
            self.assertTrue((table.sum(axis=0) == 0).all() and (table.sum(axis=1) == 0).all(), name)

    def test_answer_d_the_draws_in_reverse_order_give_minus_the_table(self):
        generator = random.Random(7502)
        history = invented(generator, 35, 7, 60, low=0)
        tables = []
        for order in (history, history[::-1]):
            raw = [[0] * 35 for _ in range(35)]
            for before, after in zip(order, order[1:]):
                e75._count_hand_on(raw, before, after)
            tables.append(e75.circulation_table(raw, 35))
        self.assertTrue((tables[0] == -tables[1]).all())

    def test_both_flows_sum_to_nought_and_differ_exactly_by_the_reviewers_identity_at_every_origin(self):
        generator = random.Random(7503)
        for name, (size, drawn) in BARRELS.items():
            history = invented(generator, size, drawn, 239, low=0)
            left_out, _ = e75.flows_by_counts(history, size, drawn, False)
            included, _ = e75.flows_by_counts(history, size, drawn, True)
            self.assertEqual((left_out[0], left_out[1], included[0]), ([0] * size,) * 3)
            for t in range(1, len(history)):
                self.assertEqual((sum(left_out[t]), sum(included[t])), (0, 0), (name, t))
                overlap = len(set(history[t]) & set(history[t - 1]))
                newer = [size * (j in history[t]) - drawn for j in range(size)]
                older = [size * (j in history[t - 1]) - drawn for j in range(size)]
                wanted = [(size * overlap - drawn * drawn) * newer[j] - drawn * (size - drawn) * older[j]
                          for j in range(size)]
                self.assertEqual([size * (c - b) for c, b in zip(included[t], left_out[t])], wanted, (name, t))

    def test_renaming_the_numbers_renames_the_scores(self):
        generator = random.Random(7504)
        history = invented(generator, 20, 1, 150, low=0)
        permutation = list(range(20))
        generator.shuffle(permutation)
        other = renamed(history, permutation)
        for latest in (False, True):
            scores = e75.circulation_by_counts(history, 0, 19, latest)[3]
            again = e75.circulation_by_counts(other, 0, 19, latest)[3]
            self.assertEqual([again[permutation[j]] for j in range(20)], [scores[j] for j in range(20)])
        scores = e75.vortex_by_counts(history, 0, 19)[3]
        again = e75.vortex_by_counts(other, 0, 19)[3]
        largest = max(abs(score) for score in scores.values())
        for j in range(20):
            self.assertLessEqual(abs(again[permutation[j]] - scores[j]), 1e-12 * largest)


class KnownAnswers(unittest.TestCase):
    """Section 6: known answers A to K."""

    def test_answer_a_the_left_out_circulation_by_hand(self):
        flows, _ = e75.flows_by_counts(ANSWER_A, 5, 2, False)
        self.assertEqual(flows, [[0] * 5, [0] * 5, [1, -3, -2, 2, 2], [4, 4, -4, -4, 0], [-7, -8, 8, 9, -2]])
        evidence, spread, flow, scores = both_circulations(ANSWER_A, 0, 4, False)
        self.assertEqual((evidence, spread), (3, 86))
        self.assertEqual(scores, {j: float(Fraction(5 * value, 43)) for j, value in enumerate(flow)})

    def test_evidence_of_nought_with_a_flow_at_the_target_is_neutral_not_a_refusal(self):
        # The reviewer's fixtures (E75-C01): E = 0 with W > 0 and an unequal flow at the target; every score +0.0.
        for latest, history in ((False, balls([0, 1, 1, 1])), (True, balls([0, 0, 1, 1]))):
            evidence, spread, flow, scores = both_circulations(history, 0, 4, latest)
            self.assertEqual((evidence, spread, flow), (0, 12, [-3, 0, 1, 1, 1]), latest)
            self.assertTrue(every_score_nought(scores), latest)
            second = e75.circulation_by_centred(history, 0, 4, latest)
            self.assertEqual((second[0], second[1], second[2]), (0, 300, [-15, 0, 5, 5, 5]), latest)
        # The vortex's score arithmetic, each route's own: evidence 0.0 with a scale and an unequal guarded flow.
        flow = np.array([-3.0, 0.0, 1.0, 1.0, 1.0])
        for scores in (e75._vortex_scores(0.0, 12.0, flow, 5, 1, 0, 'refused'),
                       e75._vortex_scores_by_strength(0.0, 300.0, 5 * flow, 5, 1, 0),
                       e75._vortex_scores(-0.0, 12.0, flow, 5, 1, 0, 'refused'),
                       e75._vortex_scores_by_strength(-0.0, 300.0, 5 * flow, 5, 1, 0)):
            self.assertTrue(every_score_nought(scores))
        for refusal in (lambda: e75._vortex_scores(1.0, 0.0, flow, 5, 1, 0, 'refused: W_v = 0'),
                        lambda: e75._vortex_scores_by_strength(1.0, 0.0, flow, 5, 1, 0)):
            with self.assertRaisesRegex(MethodFailed, r'W_v = 0'):
                refusal()

    def test_answer_j_the_included_circulation_by_hand(self):
        flows, _ = e75.flows_by_counts(ANSWER_A, 5, 2, True)
        self.assertEqual(flows, [[0] * 5, [-4, -3, 3, 2, 2], [3, -7, -5, 5, 4], [7, 6, -8, -7, 2],
                                 [-9, -8, 8, 7, 2]])
        evidence, spread, _, scores = both_circulations(ANSWER_A, 0, 4, True)
        self.assertEqual((evidence, spread), (11, 368))
        wanted = [Fraction(-165, 184), Fraction(-55, 69), Fraction(55, 69), Fraction(385, 552), Fraction(55, 276)]
        self.assertEqual(scores, {j: float(value) for j, value in enumerate(wanted)})

    def test_answer_b_rock_paper_scissors_played_exactly_in_all_three_variants(self):
        evidence, spread, flow, scores = both_circulations(ANSWER_B, 0, 5, False)
        self.assertEqual((evidence, spread, flow), (224, 8960, [0, 0, 32, 32, -32, -32]))
        self.assertEqual(list(scores.values()), [0.0, 0.0, 3.0, 3.0, -3.0, -3.0])
        evidence, spread, flow, scores = both_circulations(ANSWER_B, 0, 5, True)
        self.assertEqual((evidence, spread, flow), (288, 13056, [0, 0, 36, 36, -36, -36]))
        third = float(Fraction(405, 136))
        self.assertEqual(list(scores.values()), [0.0, 0.0, third, third, -third, -third])
        # The vortex: exact noughts and exact pair ties (the guards), the pairs' values +3 and -3 within rounding
        # (E75-C02: the guards do not make opposite values exact), also with numbers 3 and 4 renamed.
        for draws, ties in ((ANSWER_B, ((0, 1), (2, 3), (4, 5))), (renamed(ANSWER_B, [0, 1, 2, 4, 3, 5]),
                                                                   ((0, 1), (2, 4), (3, 5)))):
            for route in both_vortices(draws, 0, 5):
                scores = route[3]
                (nought, _), (up, up_too), (down, down_too) = ties
                self.assertEqual((scores[nought], scores[nought + 1]), (0.0, 0.0))
                self.assertEqual((scores[up], scores[down]), (scores[up_too], scores[down_too]))
                self.assertAlmostEqual(scores[up], 3.0, places=12)
                self.assertAlmostEqual(scores[down], -3.0, places=12)

    def test_answer_c_no_plane_stands_clear_at_the_target(self):
        history = balls([0, 1, 2, 3, 4, 5, 0, 1])
        self.assertTrue(any(both_circulations(history, 0, 19, False)[3].values()))
        for route in both_vortices(history, 0, 19):
            self.assertTrue(every_score_nought(route[3]))
            self.assertGreater(route[1], 0.0)

    def test_answer_e_identical_draws_are_refused_by_both_routes_of_all_three_variants(self):
        same = [[1, 2, 3, 4, 5, 6, 7]] * 110
        for route in (lambda d: e75.circulation_by_counts(d, 1, 35, False),
                      lambda d: e75.circulation_by_centred(d, 1, 35, False),
                      lambda d: e75.circulation_by_counts(d, 1, 35, True),
                      lambda d: e75.circulation_by_centred(d, 1, 35, True),
                      lambda d: e75.vortex_by_counts(d, 1, 35), lambda d: e75.vortex_by_centred(d, 1, 35)):
            with self.assertRaisesRegex(MethodFailed, r'W(_v)? = 0'):
                route(same)

    def test_answer_f_a_probe_at_right_angles_to_the_plane_gives_exact_noughts_in_both_labellings(self):
        history = balls([0] + [1, 2, 0] * 3 + [3] + [4, 5, 3] + [0] + [3])
        for draws in (history, renamed(history, PERMUTATION_F)):
            self.assertTrue(any(both_circulations(draws, 0, 19, False)[3].values()))
            for route in both_vortices(draws, 0, 19):
                self.assertTrue(every_score_nought(route[3]))
                self.assertGreater(route[1], 0.0)

    def test_answer_g_exactly_at_the_cutoff_the_guarded_flow_is_nought_by_both_routes_in_both_labellings(self):
        history = balls([0] + [1, 2, 0] * 1000 + [3] + [4, 5, 3] * 999 + [0] + [1])
        for draws in (history, renamed(history, PERMUTATION_G)):
            table, flow, centred_table, centred_flow = target_table_and_flows(draws, 20, 1)
            self.assertTrue(any(flow))
            self.assertLess(e75.plane_by_eigenvectors(table)[1], 1e-12)     # the ideal weight is nought
            self.assertFalse(e75.vortex_flow_by_counts(table, flow).any())
            self.assertFalse(e75.vortex_flow_by_centred(centred_table, centred_flow).any())

    def test_the_weight_rises_from_the_cutoff_to_one_at_twice_it_and_the_routes_agree(self):
        self.assertEqual([e75.weight_of_plane(2000.0, lower) for lower in (2000.0, 1999.0, 1995.0, 1990.0)],
                         [0.0, 0.0, 1.0, 1.0])
        self.assertAlmostEqual(e75.weight_of_plane(2000.0, 1997.0), 0.5, places=12)
        self.assertEqual(e75.weight_of_plane(0.0, 0.0), 0.0)
        for upper, lower, weight in ((2000, 1999, 0.0), (2000, 1997, 0.5), (2000, 1995, 1.0)):
            history = balls([0] + [1, 2, 0] * upper + [3] + [4, 5, 3] * lower + [0] + [1])
            table, flow, centred_table, centred_flow = target_table_and_flows(history, 20, 1)
            self.assertAlmostEqual(e75.plane_by_eigenvectors(table)[1], weight, places=9)
            first = e75.vortex_flow_by_counts(table, flow)
            second = e75.vortex_flow_by_centred(centred_table, centred_flow) / 20
            if weight == 0.0:
                self.assertFalse(first.any() or second.any())
            else:
                self.assertLessEqual(float(np.abs(first - second).max()), 1e-12 * float(np.abs(first).max()))

    def test_answer_h_dependence_without_direction_both_circulations_both_phases_three_lengths(self):
        wanted = {109: ((954, 18126, 'other'), (-972, 18468, 'neutral')),
                  110: ((972, 18468, 'neutral'), (-972, 18468, 'other')),
                  111: ((972, 18468, 'other'), (-990, 18810, 'neutral'))}
        for length, forms in wanted.items():
            for phase in (0, 1):
                history = balls([(t + phase) % 2 for t in range(length)])
                other = 1 - history[-1][0]
                for latest, (evidence, spread, forecast) in zip((False, True), forms):
                    found, scale, _, scores = both_circulations(history, 0, 19, latest)
                    self.assertEqual((found, scale), (evidence, spread), (length, phase, latest))
                    if forecast == 'neutral':
                        self.assertTrue(every_score_nought(scores), (length, phase, latest))
                    else:
                        best = max(scores.values())
                        self.assertEqual([j for j, s in scores.items() if s == best], [other],
                                         (length, phase, latest))

    def test_answer_i_no_evidence_though_the_draws_differ_and_the_included_form_is_not_refused(self):
        history = balls([0] * 108 + [1, 2])
        self.assertTrue(any(e75.flows_by_counts(history, 20, 1, False)[0][-1]))
        for route in (e75.circulation_by_counts, e75.circulation_by_centred):
            with self.assertRaisesRegex(MethodFailed, r'W = 0'):
                route(history, 0, 19, False)
        evidence, spread, _, scores = both_circulations(history, 0, 19, True)
        self.assertEqual((evidence, spread), (1, 342))
        self.assertFalse(every_score_nought(scores))

    def test_answer_k_the_moments_after_a_partial_snap_are_taken_less_the_mean_by_both_routes(self):
        whole = np.array([0.0, -1.0, 4.0, -3.0, 0.0])
        guarded = 2e-12 * whole
        guarded[np.abs(guarded) <= e75.SNAP * math.sqrt(float(whole @ whole))] = 0.0
        self.assertEqual(guarded.tolist(), [0.0, 0.0, 8e-12, -6e-12, 0.0])
        for moments in (lambda pair: e75.moments_by_counts(guarded, list(pair), 2),
                        lambda pair: e75.moments_by_centred(guarded, list(pair))):
            pairs = list(itertools.combinations(range(5), 2))
            self.assertLess(abs(sum(moments(pair)[0] for pair in pairs)), 1e-26)
            for pair in pairs:
                self.assertAlmostEqual(moments(pair)[1] / 9.92e-23, 1.0, places=12)
            self.assertAlmostEqual(float(guarded @ guarded) / 1e-22, 1.0, places=12)    # the raw sum differs


class TheRoutes(unittest.TestCase):
    """Section 5: the two routes of each variant at every prefix, the energy identities, ties and signs."""

    def test_the_circulations_routes_agree_exactly_and_the_identity_holds_at_every_prefix(self):
        generator = random.Random(7505)
        for name, (size, drawn) in BARRELS.items():
            history = invented(generator, size, drawn, 120)
            for latest in (False, True):
                for end in range(3, len(history) + 1):
                    try:
                        both_circulations(history[:end], 1, size, latest)
                    except MethodFailed as failure:
                        self.assertIn('W = 0', str(failure), (name, end, latest))

    def test_the_routes_of_all_three_variants_agree_on_real_length_histories_and_their_reversals(self):
        generator = random.Random(7506)
        for name, (size, drawn) in BARRELS.items():
            for total in (104, 239, 452):
                draws = invented(generator, size, drawn, total)
                for history in (draws, draws[::-1]):
                    both_circulations(history, 1, size, False)
                    both_circulations(history, 1, size, True)
                    both_vortices(history, 1, size)

    def test_the_vortex_routes_agree_at_every_prefix_of_a_history_of_each_barrel(self):
        generator = random.Random(7507)
        for name, (size, drawn) in BARRELS.items():
            history = invented(generator, size, drawn, 60)
            for end in range(4, len(history) + 1):
                both_vortices(history[:end], 1, size)

    def test_a_short_history_whose_evidence_is_nought_only_in_exact_arithmetic_passes_within_the_floor(self):
        # The reviewer's toy (E75-C02): one route may round the evidence to exactly 0.0, the other to about 1e-16.
        (_, _, _, scores), _ = both_vortices(balls([3, 2, 1, 0]), 0, 4)
        self.assertLessEqual(max(abs(score) for score in scores.values()), e75.ABSOLUTE_FLOOR)

    def test_a_table_carried_wrongly_breaks_the_energy_identity_and_verify_says_so(self):
        real = e75._scaled_hand_on
        calls = []

        def one_hand_on_doubled(before, after):
            calls.append(1)
            return real(before, after) * (2 if len(calls) == 50 else 1)

        for variant, latest in ((LEFT_OUT, False), (INCLUDED, True)):
            task, view, record = Refusals().a_clean_record(variant)
            calls.clear()
            with mock.patch.object(e75, '_scaled_hand_on', side_effect=one_hand_on_doubled):
                with self.assertRaisesRegex(MethodFailed, 'energy identity does not hold'):
                    e75.circulation_by_centred(invented(random.Random(1), 35, 7, 120), 1, 35, latest)
            calls.clear()
            with mock.patch.object(e75, '_scaled_hand_on', side_effect=one_hand_on_doubled):
                with self.assertRaisesRegex(ValueError, 'the second route failed: .*energy identity') as caught:
                    e75.verify(task, view, record, None)
            self.assertIsInstance(caught.exception.__cause__, MethodFailed)
            self.assertIn('energy identity does not hold', str(caught.exception.__cause__))
            self.assertIsNone(e75.verify(task, view, record, None))    # the clean record is still accepted

    def test_a_fault_in_route_1s_final_scoring_alone_is_refused_by_verify(self):
        # E75-B01: route 2 writes its own final arithmetic. With route 1's final scoring made wrong (scale or
        # sign) for both compute and verify, verify must still refuse the record: it would pass if route 2 shared
        # route 1's scoring, because the same fault would then be in both.
        real_exact, real_vortex = e75._exact_scores, e75._vortex_scores
        faults = {'scale': lambda scores: {j: score * 1.5 for j, score in scores.items()},
                  'sign': lambda scores: {j: -score for j, score in scores.items()}}
        for variant in VARIANTS:
            for name, fault in faults.items():
                with mock.patch.object(e75, '_exact_scores', lambda *a: fault(real_exact(*a))), \
                        mock.patch.object(e75, '_vortex_scores', lambda *a: fault(real_vortex(*a))):
                    task, view, record = Refusals().a_clean_record(variant)
                    with self.assertRaisesRegex(ValueError, 'differs from the second route', msg=(variant, name)):
                        e75.verify(task, view, record, None)

    def test_equal_flows_score_exactly_alike_and_both_signs_of_strength_occur(self):
        generator = random.Random(7508)
        signs = {False: set(), True: set()}
        for name, (size, drawn) in BARRELS.items():
            for _ in range(6):
                history = invented(generator, size, drawn, 150)
                for latest in (False, True):
                    evidence, _, flow, scores = both_circulations(history, 1, size, latest)
                    signs[latest].add((evidence > 0) - (evidence < 0))
                    for (a, fa), (b, fb) in itertools.combinations(enumerate(flow, start=1), 2):
                        self.assertEqual(scores[a] == scores[b], fa == fb or evidence == 0, (name, a, b))
        self.assertEqual(signs, {False: {-1, 1}, True: {-1, 1}})


class TheVortex(unittest.TestCase):
    """Section 2.4 and 8: the plane, the projector, and that the guards act only where they should."""

    def table_and_flow(self, seed, size=35, drawn=7, total=200):
        history = invented(random.Random(seed), size, drawn, total, low=0)
        table, flow, centred_table, _ = target_table_and_flows(history, size, drawn)
        return table, flow, centred_table

    def test_the_plain_projector_is_the_same_by_eigenvectors_and_by_singular_vectors_and_is_idempotent(self):
        for seed in (1, 2, 3):
            table, flow, centred_table = self.table_and_flow(seed)
            basis, weight = e75.plane_by_eigenvectors(table)
            self.assertEqual(weight, 1.0)
            projector = basis @ basis.T
            left = np.linalg.svd(centred_table.astype(float))[0][:, :2]
            self.assertLess(float(np.abs(projector - left @ left.T).max()), 1e-10)
            self.assertLess(float(np.abs(projector @ projector - projector).max()), 1e-12)
            angle = 0.7
            turned = basis @ np.array([[math.cos(angle), -math.sin(angle)], [math.sin(angle), math.cos(angle)]])
            turned[:, 0] *= -1.0
            self.assertLess(float(np.abs(turned @ turned.T - projector).max()), 1e-12)
            matrix = table.astype(float)
            reconstruction = projector @ matrix @ projector
            self.assertLess(float(np.abs(reconstruction + reconstruction.T).max()), 1e-8)
            self.assertEqual(np.linalg.matrix_rank(reconstruction, tol=1e-6 * float(np.abs(matrix).max())), 2)

    def test_where_no_guard_acts_the_vortex_flow_is_the_plain_projection(self):
        for seed in (4, 5, 6):
            table, flow, _ = self.table_and_flow(seed)
            basis, weight = e75.plane_by_eigenvectors(table)
            plain = basis @ (basis.T @ np.array(flow, dtype=float))
            self.assertEqual(weight, 1.0)
            self.assertEqual(len({tuple(row) for row in table.tolist()}), 35)
            self.assertTrue((np.abs(plain) > 1e-6 * math.sqrt(sum(v * v for v in flow))).all())
            self.assertLess(float(np.abs(e75.vortex_flow_by_counts(table, flow) - plain).max()), 1e-13 * float(
                np.abs(plain).max()))

    def test_numbers_with_identical_rows_get_exactly_one_value_by_each_route(self):
        # Numbers 21 to 35 are never drawn: their rows of the table are identical, so their vortex flows are equal
        # in exact arithmetic, and each route's equal-rows guard must make them exactly equal.
        for seed in range(6):
            history = invented(random.Random(seed), 20, 7, 160, low=0)
            table, flow, centred_table, centred_flow = target_table_and_flows(history, 35, 7)
            for vortex in (e75.vortex_flow_by_counts(table, flow),
                           e75.vortex_flow_by_centred(centred_table, centred_flow)):
                self.assertTrue(vortex.any())
                self.assertEqual(len(set(vortex[20:].tolist())), 1, seed)

    def test_both_signs_of_the_vortexs_strength_occur(self):
        generator = random.Random(7511)
        signs = set()
        for _ in range(12):
            (evidence, _, flow, scores), _ = both_vortices(invented(generator, 20, 1, 150), 1, 20)
            signs.add((evidence > 0) - (evidence < 0))
            best = max(scores, key=scores.get)
            self.assertEqual(flow[best - 1] > 0, evidence > 0)        # the score follows kappa times the flow
        self.assertEqual(signs, {-1, 1})

    def test_every_origins_plane_comes_from_that_origins_own_table(self):
        # A later hand-on that would change an earlier plane leaves the earlier origins' sums alone.
        generator = random.Random(7509)
        history = invented(generator, 20, 1, 140)
        shorter = e75.vortex_by_counts(history[:120], 1, 20)
        longer_prefix = e75.vortex_by_counts(history[:120] + [[history[119][0]]], 1, 20)
        self.assertNotEqual(shorter[1], longer_prefix[1])
        again = e75.vortex_by_counts(history[:120], 1, 20)
        self.assertEqual((shorter[0], shorter[1]), (again[0], again[1]))


class Refusals(unittest.TestCase):

    def task_and_view(self, variant, game, rows, target):
        task = SimpleNamespace(method_id='E_75', variant_id=variant, observation_view='UNORDERED_SET',
                               include_dates=False, game_id=game, target_draw_number=target)
        view = SimpleNamespace(game_id=game, method_id='E_75', variant_id=variant, target=target,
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
                    self.assertEqual(set(e75.compute(task, view).barrels), wanted, (variant, game, earlier))

    def test_too_short_a_history_is_the_public_empty_return_never_a_refusal(self):
        same = [{'main': [1, 2, 3, 4, 5, 6, 7], 'powerball': 1}] * 103
        for variant in VARIANTS:
            task, view = self.task_and_view(variant, 'POWERBALL', same, 3000)
            self.assertEqual(e75.compute(task, view).barrels, {})

    def a_clean_record(self, variant):
        generator = random.Random(9)
        rows = [{'main': sorted(generator.sample(range(1, 36), 7)), 'powerball': generator.randint(1, 20)}
                for _ in range(130)]
        task, view = self.task_and_view(variant, 'POWERBALL', rows, 3000)
        output = e75.compute(task, view)
        record = {'record_status': 'PREDICTION_AVAILABLE', 'barrels': {
            barrel: {'scores': [output.barrels[barrel].ranking.scores[number] for number in sorted(
                output.barrels[barrel].ranking.scores)], 'probability': {'kind': 'NONE'}} for barrel in output.barrels}}
        return task, view, record

    def test_verify_accepts_its_own_record_and_refuses_an_altered_score_for_every_variant(self):
        for variant in VARIANTS:
            task, view, record = self.a_clean_record(variant)
            self.assertIsNone(e75.verify(task, view, record, None), variant)
            record['barrels']['MAIN']['scores'][3] *= 1 + 1e-6
            with self.assertRaisesRegex(ValueError, 'barrel MAIN number 4: .* differs from the second route'):
                e75.verify(task, view, record, None)

    def test_verify_turns_the_second_routes_methodfailed_into_valueerror(self):
        for variant, second in ((LEFT_OUT, 'circulation_by_centred'), (VORTEX, 'vortex_by_centred'),
                                (INCLUDED, 'circulation_by_centred')):
            task, view, record = self.a_clean_record(variant)
            planted = MethodFailed('planted for the test: no strength can be fitted')
            with mock.patch.object(e75, second, side_effect=planted) as route:
                with self.assertRaisesRegex(ValueError, 'the second route failed: planted for the test') as caught:
                    e75.verify(task, view, record, None)
            self.assertIs(caught.exception.__cause__, planted)
            self.assertEqual(route.call_count, 1)
            self.assertIsNone(e75.verify(task, view, record, None))

    def test_a_task_for_another_method_id_and_malformed_draws_are_refused(self):
        task, view, _ = self.a_clean_record(LEFT_OUT)
        with self.assertRaises(ValueError):
            e75.compute(SimpleNamespace(**{**vars(task), 'method_id': 'E_075'}), view)
        routes = (lambda d, low, high: e75.circulation_by_counts(d, low, high, False),
                  lambda d, low, high: e75.circulation_by_centred(d, low, high, True),
                  e75.vortex_by_counts, e75.vortex_by_centred)
        for draws, low, high in (([[1, 1]], 1, 5), ([[1, 2], [3]], 1, 5), ([[0, 1]], 1, 5), ([[1]], 1, 4),
                                 ([], 1, 5), ([[1, 2, 3, 4, 5]], 1, 5)):
            for route in routes:
                with self.assertRaises(ValueError, msg=(draws, low, high)):
                    route(draws, low, high)


class TheVariants(unittest.TestCase):

    def test_the_variants_the_constants_and_the_interface(self):
        self.assertEqual({name: (v.minimum_earlier_draws, v.flow, v.latest_hand_on) for name, v in VARIANTS.items()},
                         {LEFT_OUT: (104, 'CIRCULATION', False), VORTEX: (104, 'VORTEX', False),
                          INCLUDED: (104, 'CIRCULATION', True)})
        self.assertEqual((e75.METHOD_ID, e75.OBSERVATION_VIEW, e75.SEPARATION, e75.SNAP, e75.FEWEST_NUMBERS,
                          e75.RELATIVE_TOLERANCE, e75.ABSOLUTE_FLOOR),
                         ('E_75', 'UNORDERED_SET', 1e-3, 1e-12, 5, 1e-9, 1e-12))
        for variant in VARIANTS:
            lines = []
            self.assertEqual(diagnose.main([f'E_075/{variant}'], say=lines.append), 0, '\n'.join(map(str, lines)))


if __name__ == '__main__':
    unittest.main()
