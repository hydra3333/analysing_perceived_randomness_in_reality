"""Tests of E_76 (Reflection Memory: does the order of the draws leave a direction?).

Each test is named for the rule it proves; each rule has a planted fault that a test catches (the build's decision
log entry). All on invented draws; no test reads real results or lets the real updater run.
(doc/Predictive_Randomness_E76_Method_Specification_v0_3.md, RAT-184, sections 2, 3, 5, 6, 7 and 8.)

Both routes are exact (option 8(a)): they are compared by equality, of the fields at every origin as fractions of
their true size, of G and V as fractions, and of the scores as floats (+0.0 for a nought). The direction of a
product is tested at the raw field, never at the scores, which do not change when every product is reversed. The
floating compact form is a third derivation, used here only, within max(1e-9 relative, 1e-12). Known answers A to J
are the specification's.

Which of the project's own modules it uses
    E_076.core_v1      both routes of the three variants, the scale, the final scorings, compute and verify
    E_076.variants     VARIANTS
    diagnose (method_template/)   main(): the template's interface check of each variant
What uses it
    The project's test suite.
"""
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
from E_076 import core_v1 as e76                            # noqa: E402
from E_076.variants import VARIANTS                         # noqa: E402
from research.method_api import MethodFailed                # noqa: E402

LAST2, LAST8, WHOLE = 'REFLECT_LAST2_V1', 'REFLECT_LAST8_V1', 'REFLECT_WHOLE_V1'
LENGTHS = {LAST2: 2, LAST8: 8, WHOLE: None}

# The real barrels' sizes (n, k): Powerball's main barrel, its ball, Oz Lotto's main barrel.
BARRELS = {'Powerball main': (35, 7), 'Powerball ball': (20, 1), 'Oz Lotto main': (47, 7)}

# Known answer C (section 6): a whole forecast in the toy barrel n 5, k 2 (numbers 0 to 4).
ANSWER_C = [[0, 1], [1, 2], [2, 3], [0, 4], [1, 3], [0, 2], [3, 4], [1, 4]]


def invented(generator, size, drawn, total, low=0):
    """`total` invented draws of `drawn` distinct numbers from low .. low + size - 1, each sorted."""
    return [sorted(generator.sample(range(low, low + size), drawn)) for _ in range(total)]


def settings(length):
    return SimpleNamespace(minimum_earlier_draws=104, length=length)


def fields_route_1(draws, size, drawn, length):
    """Route 1's fields at every origin, each as a list of Fractions of its true size: [(index, field), ...]."""
    if length is None:
        _, _, fields, _ = e76.whole_by_reflections(draws, size, drawn)
        _, den = e76.reflection_scale(size, drawn)
        return [(index, [Fraction(v, size * den ** power) for v in field]) for index, field, power in fields]
    _, _, fields, scale = e76.window_by_reflections(draws, size, drawn, length)
    return [(index, [Fraction(v, scale) for v in field]) for index, field in fields]


def fields_route_2(draws, size, drawn, length):
    """Route 2's fields at every origin, as fields_route_1."""
    if length is None:
        fields = e76.whole_by_transpose(draws, size, drawn)[2]
        return [(index, [Fraction(v, scale) for v in field]) for index, field, scale in fields]
    _, _, fields, scale = e76.window_by_overlaps(draws, size, drawn, length)
    return [(index, [Fraction(v, scale) for v in field]) for index, field in fields]


def sums_route_1(draws, size, drawn, length):
    """Route 1's G and V as Fractions of their true size (or None, None with no origin)."""
    if length is None:
        evidence, spread, _, den = e76.whole_by_reflections(draws, size, drawn)
        if len(draws) < 2:
            return Fraction(0), Fraction(0)
        scale = size * den ** (len(draws) - 2)
        return Fraction(evidence, scale), Fraction(spread, scale * scale)
    evidence, spread, _, scale = e76.window_by_reflections(draws, size, drawn, length)
    return Fraction(evidence, scale), Fraction(spread, scale * scale)


def sums_route_2(draws, size, drawn, length):
    if length is None:
        evidence, spread, _, _ = e76.whole_by_transpose(draws, size, drawn)
        return evidence, spread
    evidence, spread, _, scale = e76.window_by_overlaps(draws, size, drawn, length)
    return Fraction(evidence, scale), Fraction(spread, scale * scale)


def field_at(older, probe, size, drawn):
    """One field, exactly (route 1, window form): the product over `older` (oldest first) read against `probe`."""
    return fields_route_1(older + [probe], size, drawn, len(older))[-1][1]


def outcome(route, length, draws, low, high):
    """A route's scores, or 'REFUSED' for a MethodFailed."""
    try:
        return route(settings(length), draws, low, high)
    except MethodFailed:
        return 'REFUSED'


def same_floats(first, second):
    if isinstance(first, str) or isinstance(second, str):
        return first == second
    return first.keys() == second.keys() and all(
        first[j] == second[j] and math.copysign(1.0, first[j]) == math.copysign(1.0, second[j]) for j in first)


def every_score_nought(scores):
    return all(score == 0.0 and math.copysign(1.0, score) == 1.0 for score in scores.values())


def assert_routes_agree(case, draws, size, drawn, length, low=0):
    """Both routes agree exactly: fields at every origin, G and V, and the scores (or both refuse)."""
    case.assertEqual(fields_route_1(draws, size, drawn, length), fields_route_2(draws, size, drawn, length))
    case.assertEqual(sums_route_1(draws, size, drawn, length), sums_route_2(draws, size, drawn, length))
    shifted = [[number + low for number in draw] for draw in draws]
    first = outcome(e76.scores_by_route_1, length, shifted, low, low + size - 1)
    second = outcome(e76.scores_by_route_2, length, shifted, low, low + size - 1)
    case.assertTrue(same_floats(first, second), (length, first, second))
    return first


def float_compact_field(older, probe, size, drawn):
    """The floating compact form f = -(2/q) A^T (W - W^T) A d (a third derivation, for the tests only)."""
    p = drawn / size
    q = drawn * (1 - p)
    rows = np.zeros((len(older), size))
    for i, draw in enumerate(older):
        rows[i, draw] = 1.0
    rows -= p
    d = np.full(size, -p)
    d[probe] = 1 - p
    if not older:
        return np.zeros(size)
    gram = rows @ rows.T
    w = np.linalg.inv(np.eye(len(older)) + (2 / q) * np.tril(gram, -1))
    g0 = rows @ d
    return -(2 / q) * rows.T @ (w @ g0 - w.T @ g0)


class KnownAnswers(unittest.TestCase):
    """Section 6: the raw fields against exact fractions (the direction of a product is tested here)."""

    def test_answer_a_the_reviewers_toy_and_its_reversal(self):
        older, probe = [[0, 1], [1, 2], [2, 3]], [0, 4]
        wanted = [Fraction(v, 27) for v in (-20, -5, 10, -5, 20)]
        self.assertEqual(field_at(older, probe, 5, 2), wanted)
        self.assertEqual(field_at(older[::-1], probe, 5, 2), [-v for v in wanted])
        self.assertEqual(fields_route_2(older + [probe], 5, 2, 3)[-1][1], wanted)
        self.assertEqual(dict(fields_route_1(older + [probe], 5, 2, None))[4], wanted)
        self.assertEqual(dict(fields_route_2(older + [probe], 5, 2, None))[4], wanted)

    def test_answer_b_two_reflections_and_their_closed_form(self):
        a, b, d = [0, 1], [1, 2], [0, 4]
        self.assertEqual(field_at([a, b], d, 5, 2), [Fraction(2, 9), Fraction(1, 3), Fraction(-1, 9),
                                                     Fraction(-2, 9), Fraction(-2, 9)])
        generator = random.Random(7602)
        for size, drawn in ((5, 2), (35, 7), (20, 1), (47, 7), (6, 3)):
            p, q = Fraction(drawn, size), Fraction(drawn * (size - drawn), size)
            for _ in range(20):
                a, b, d = invented(generator, size, drawn, 3)
                centred = [[Fraction(int(j in draw)) - p for j in range(size)] for draw in (a, b, d)]
                dot = lambda x, y: sum(s * t for s, t in zip(x, y))
                va, vb, vd = centred
                closed = [4 * dot(va, vb) * (vb[j] * dot(va, vd) - va[j] * dot(vb, vd)) / q ** 2 for j in range(size)]
                self.assertEqual(field_at([a, b], d, size, drawn), closed)

    def test_answer_c_a_whole_forecast_by_hand(self):
        wanted = {2: [Fraction(v, 1089) for v in (100, 200, 100, -200, -200)],
                  3: [Fraction(0), Fraction(385, 342), Fraction(0), Fraction(0), Fraction(-385, 342)],
                  None: [Fraction(v, 17943399) for v in (6401500, 11977000, -11151000, 4749500, -11977000)]}
        targets = {2: [Fraction(v, 9) for v in (-4, -8, -4, 8, 8)],
                   3: [Fraction(0), Fraction(-35, 27), Fraction(0), Fraction(0), Fraction(35, 27)],
                   None: [Fraction(v, 2187) for v in (-1085, -2030, 1890, -805, 2030)]}
        strengths = {2: Fraction(-25, 121), 3: Fraction(-33, 38), None: Fraction(-1433700, 1993711)}
        for length, scores in wanted.items():
            first = assert_routes_agree(self, ANSWER_C, 5, 2, length)
            self.assertEqual(first, {j: float(w) + 0.0 for j, w in enumerate(scores)}, length)
            self.assertEqual(fields_route_1(ANSWER_C, 5, 2, length)[-1][1], targets[length], length)
            evidence, spread = sums_route_1(ANSWER_C, 5, 2, length)
            self.assertEqual(evidence / (Fraction(2 * 3, 5 * 4) * spread), strengths[length], length)

    def test_answer_d_no_order_no_field(self):
        self.assertEqual(field_at([[0, 1], [0, 1]], [2, 3], 5, 2), [Fraction(0)] * 5)
        self.assertEqual(field_at([[0, 1]], [1, 2], 5, 2), [Fraction(0)] * 5)

    def test_answer_e_reflections_that_commute_in_a_toy_barrel_give_v_nought_refused_by_both_routes(self):
        draws = [[0, 1], [1, 2], [2, 3], [0, 3], [1, 3]]
        self.assertTrue(all(all(v == 0 for v in field) for _, field in fields_route_1(draws, 4, 2, 2)))
        for route in (e76.scores_by_route_1, e76.scores_by_route_2):
            self.assertEqual(outcome(route, 2, draws, 0, 3), 'REFUSED')

    def test_answer_f_the_one_ball_barrel(self):
        quarter = Fraction(1, 4)
        self.assertEqual(field_at([[0], [1]], [2], 5, 1), [-quarter, quarter, 0, 0, 0])
        self.assertEqual(field_at([[0], [1]], [0], 5, 1), [0, -3 * quarter, quarter, quarter, quarter])
        self.assertEqual(field_at([[0], [1]], [1], 5, 1), [3 * quarter, 0, -quarter, -quarter, -quarter])

    def test_answer_g_evidence_of_nought_with_v_positive_is_neutral_by_each_route(self):
        draws = [[0, 1], [0, 1], [0, 1], [1, 2], [2, 3], [2, 3]]
        for length, wanted in ((2, [Fraction(v, 9) for v in (2, -4, -3, 3, 2)]),
                               (None, [Fraction(v, 27) for v in (35, 5, -15, 15, -40)])):
            evidence, spread = sums_route_1(draws, 5, 2, length)
            self.assertEqual(evidence, 0)
            self.assertGreater(spread, 0)
            self.assertEqual(fields_route_1(draws, 5, 2, length)[-1][1], wanted)
            first = assert_routes_agree(self, draws, 5, 2, length)
            self.assertTrue(every_score_nought(first), length)

    def test_answer_h_v_nought_with_a_target_field_is_refused(self):
        draws = [[0, 1]] * 7 + [[1, 2], [2, 3]]
        for length in (2, None):
            self.assertEqual(fields_route_1(draws, 5, 2, length)[-1][1],
                             [Fraction(1, 9), Fraction(-1, 3), Fraction(-2, 9), Fraction(2, 9), Fraction(2, 9)])
            self.assertEqual(assert_routes_agree(self, draws, 5, 2, length), 'REFUSED', length)

    def test_answer_i_palindromes_and_cancelling_neighbours_give_a_nought_field(self):
        nought = [Fraction(0)] * 5
        self.assertEqual(field_at([[0, 1], [1, 2], [0, 1]], [2, 3], 5, 2), nought)
        self.assertEqual(field_at([[0, 1], [1, 2], [2, 3], [2, 3], [1, 2], [0, 1]], [0, 4], 5, 2), nought)
        self.assertEqual(field_at([[0, 1], [0, 1], [1, 2], [1, 2]], [2, 3], 5, 2), nought)

    def test_answer_j_the_reviewers_counterexample_is_refused_by_both_routes_in_every_real_barrel(self):
        for name, (size, drawn) in BARRELS.items():
            draws = [list(range(drawn))] * 104
            for variant, length in LENGTHS.items():
                self.assertEqual(assert_routes_agree(self, draws, size, drawn, length), 'REFUSED', (name, variant))


class TheRoutes(unittest.TestCase):
    """Sections 3 and 5: the two exact routes agree; the floating compact form agrees within its tolerance."""

    def test_the_routes_agree_exactly_at_every_prefix_in_toy_barrels(self):
        generator = random.Random(7610)
        for size, drawn in ((4, 2), (5, 2), (6, 3), (5, 1), (7, 3)):
            draws = invented(generator, size, drawn, 22)
            for cut in range(1, len(draws) + 1):
                for length in LENGTHS.values():
                    assert_routes_agree(self, draws[:cut], size, drawn, length)

    def test_the_routes_agree_exactly_at_every_prefix_in_the_real_barrels(self):
        generator = random.Random(7611)
        for name, (size, drawn) in BARRELS.items():
            draws = invented(generator, size, drawn, 40, low=1)
            places = [[number - 1 for number in draw] for draw in draws]
            for cut in range(3, len(draws) + 1):
                for length in LENGTHS.values():
                    assert_routes_agree(self, places[:cut], size, drawn, length, low=1)

    def test_the_routes_agree_at_real_lengths(self):
        generator = random.Random(7612)
        for name, (size, drawn) in BARRELS.items():
            draws = invented(generator, size, drawn, 160)
            for length in LENGTHS.values():
                self.assertNotEqual(assert_routes_agree(self, draws, size, drawn, length), 'REFUSED', name)

    def test_degenerate_and_near_degenerate_histories(self):
        size, drawn = 35, 7
        a, b, c, d = list(range(0, 7)), list(range(5, 12)), list(range(10, 17)), list(range(20, 27))
        e = [0, 3, 8, 13, 21, 28, 34]
        generator = random.Random(7613)
        fair = invented(generator, size, drawn, 104)
        fair[-3] = list(fair[-2])
        cases = {'odd palindrome': [a, b, a, c, d], 'even palindrome': [a, b, c, d, d, c, b, a, e, c],
                 'cancelling neighbours': [a, a, b, b, c, d],
                 'constant then a different last pair': [a] * 100 + [a, b, c],
                 'one early draw': [a] * 50 + [b] + [a] * 53, 'the last three draws': [a] * 101 + [b, c, d],
                 'alternating': [a, b] * 52, 'last older pair the same': fair}
        for label, draws in cases.items():
            for length in LENGTHS.values():
                first = assert_routes_agree(self, draws, size, drawn, length)
                if not isinstance(first, str):
                    self.assertTrue(all(math.isfinite(score) for score in first.values()), (label, length))
        self.assertNotEqual(outcome(e76.scores_by_route_1, None, cases['the last three draws'], 0, 34), 'REFUSED')
        self.assertTrue(every_score_nought(outcome(e76.scores_by_route_1, 2, fair, 0, 34)))

    def test_the_floating_compact_form_agrees_within_its_tolerance_on_ordinary_histories(self):
        generator = random.Random(7614)
        for name, (size, drawn) in BARRELS.items():
            draws = invented(generator, size, drawn, 60)
            for length in LENGTHS.values():
                for index, field in fields_route_1(draws, size, drawn, length):
                    older = draws[:index - 1] if length is None else draws[index - 1 - length:index - 1]
                    approximate = float_compact_field(older, draws[index - 1], size, drawn)
                    for exact, value in zip(field, approximate):
                        self.assertLessEqual(abs(float(exact) - value),
                                             max(1e-9 * max(abs(float(exact)), abs(value)), 1e-12), (name, length))

    def test_no_leakage_later_draws_leave_every_earlier_origin_alone(self):
        generator = random.Random(7615)
        common = invented(generator, 35, 7, 30)
        first = common + invented(generator, 35, 7, 10)
        second = common + invented(generator, 35, 7, 10)
        for length in LENGTHS.values():
            a = dict(fields_route_1(first, 35, 7, length))
            b = dict(fields_route_1(second, 35, 7, length))
            for index in a:
                if index <= len(common):
                    self.assertEqual(a[index], b[index], (length, index))
        # the probe is never in the product, and a window reaches no further back than its m older draws
        older = invented(generator, 35, 7, 8)
        probe = invented(generator, 35, 7, 1)[0]
        self.assertEqual(field_at(older[-2:], probe, 35, 7),
                         fields_route_1([[0, 1, 2, 3, 4, 5, 6]] * 3 + older + [probe], 35, 7, 2)[-1][1])

    def test_a_fault_in_route_1s_final_scoring_alone_is_refused_by_verify(self):
        # E75-B01's lesson: route 2 writes its own final arithmetic. With route 1's scoring made wrong in scale or
        # sign for both compute and verify, verify must still refuse; it would not if route 2 shared it.
        real = e76._scores_route_1
        faults = {'scale': lambda scores: {j: score * 1.5 for j, score in scores.items()},
                  'sign': lambda scores: {j: -score for j, score in scores.items()}}
        for variant in VARIANTS:
            for name, fault in faults.items():
                with mock.patch.object(e76, '_scores_route_1', lambda *a: fault(real(*a))):
                    task, view, record = Refusals().a_clean_record(variant)
                    with self.assertRaisesRegex(ValueError, "is not the second route's", msg=(variant, name)):
                        e76.verify(task, view, record, None)


class Properties(unittest.TestCase):
    """Section 2.2, each exactly."""

    def test_the_field_sums_to_nought_misses_the_probe_is_bounded_and_ties_equal_records(self):
        generator = random.Random(7620)
        for name, (size, drawn) in BARRELS.items():
            draws = invented(generator, size, drawn, 40)
            q = Fraction(drawn * (size - drawn), size)
            for length in LENGTHS.values():
                for index, field in fields_route_1(draws, size, drawn, length):
                    self.assertEqual(sum(field), 0)
                    self.assertEqual(sum(field[j] for j in draws[index - 1]), 0)
                    self.assertLessEqual(sum(v * v for v in field), 4 * q)
                    first = 0 if length is None else index - 1 - length
                    seen = {}
                    for j in range(size):
                        record = tuple(j in draw for draw in draws[first:index - 1])
                        self.assertEqual(seen.setdefault(record, field[j]), field[j], (name, length, index))

    def test_reversing_the_older_draws_negates_the_raw_field(self):
        generator = random.Random(7621)
        for name, (size, drawn) in BARRELS.items():
            for length in (2, 3, 8):
                older = invented(generator, size, drawn, length)
                probe = invented(generator, size, drawn, 1)[0]
                field = field_at(older, probe, size, drawn)
                self.assertEqual(field_at(older[::-1], probe, size, drawn), [-v for v in field], (name, length))

    def test_reversing_every_product_leaves_the_scores_unchanged(self):
        # every field negated: G negated, V not, so (G / V) f is the same; the direction cannot be seen in scores
        generator = random.Random(7622)
        draws = invented(generator, 35, 7, 60)
        evidence, spread, fields, _ = e76.window_by_reflections(draws, 35, 7, 2)
        flipped = [-v for v in fields[-1][1]]
        self.assertEqual(e76._scores_route_1(evidence, spread, fields[-1][1], 1, 35, 7, 1),
                         e76._scores_route_1(-evidence, spread, flipped, 1, 35, 7, 1))

    def test_renaming_the_numbers_renames_the_scores_to_the_bit(self):
        generator = random.Random(7623)
        for name, (size, drawn) in BARRELS.items():
            draws = invented(generator, size, drawn, 30)
            order = list(range(size))
            generator.shuffle(order)
            renamed = [sorted(order[j] for j in draw) for draw in draws]
            for length in LENGTHS.values():
                first = e76.scores_by_route_1(settings(length), draws, 0, size - 1)
                second = e76.scores_by_route_1(settings(length), renamed, 0, size - 1)
                self.assertTrue(all(first[j] == second[order[j]] for j in range(size)), (name, length))

    def test_the_rows_and_columns_of_the_product_sum_to_its_scale(self):
        # route 1's identity, shown on a dense product built here
        generator = random.Random(7624)
        size, drawn = 35, 7
        two, den = e76.reflection_scale(size, drawn)
        matrix = [[1 if i == j else 0 for j in range(size)] for i in range(size)]
        power = 1
        for draw in invented(generator, size, drawn, 6):
            u = e76._u(draw, size, drawn)
            row = [sum(u[i] * matrix[i][j] for i in range(size)) for j in range(size)]
            matrix = [[den * matrix[i][j] - two * u[i] * row[j] for j in range(size)] for i in range(size)]
            power *= den
            self.assertTrue(all(sum(line) == power for line in matrix))
            self.assertTrue(all(sum(column) == power for column in zip(*matrix)))

    def test_the_last2_field_is_nought_exactly_when_its_two_older_draws_are_the_same_set(self):
        generator = random.Random(7625)
        for name, (size, drawn) in BARRELS.items():
            for _ in range(200):
                a, b, d = invented(generator, size, drawn, 3)
                nought = all(v == 0 for v in field_at([a, b], d, size, drawn))
                self.assertEqual(nought, a == b, name)
            a, d = invented(generator, size, drawn, 2)
            self.assertTrue(all(v == 0 for v in field_at([a, a], d, size, drawn)))


class Refusals(unittest.TestCase):
    """Sections 4 and 7, and the interface."""

    def task_and_view(self, variant, game, rows, target):
        task = SimpleNamespace(method_id='E_76', variant_id=variant, observation_view='UNORDERED_SET',
                               include_dates=False, game_id=game, target_draw_number=target)
        view = SimpleNamespace(game_id=game, method_id='E_76', variant_id=variant, target=target,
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
                    self.assertEqual(set(e76.compute(task, view).barrels), wanted, (variant, game, earlier))

    def a_clean_record(self, variant):
        generator = random.Random(9)
        rows = [{'main': sorted(generator.sample(range(1, 36), 7)), 'powerball': generator.randint(1, 20)}
                for _ in range(110)]
        task, view = self.task_and_view(variant, 'POWERBALL', rows, 3000)
        output = e76.compute(task, view)
        record = {'record_status': 'PREDICTION_AVAILABLE', 'barrels': {
            barrel: {'scores': [output.barrels[barrel].ranking.scores[number] for number in sorted(
                output.barrels[barrel].ranking.scores)], 'probability': {'kind': 'NONE'}} for barrel in output.barrels}}
        return task, view, record

    def test_verify_accepts_its_own_record_and_refuses_any_altered_score_for_every_variant(self):
        for variant in VARIANTS:
            task, view, record = self.a_clean_record(variant)
            self.assertIsNone(e76.verify(task, view, record, None), variant)
            score = record['barrels']['MAIN']['scores'][3]
            record['barrels']['MAIN']['scores'][3] = math.nextafter(score, math.inf)
            with self.assertRaisesRegex(ValueError, "barrel MAIN number 4: .* is not the second route's"):
                e76.verify(task, view, record, None)

    def test_verify_turns_the_second_routes_methodfailed_into_valueerror(self):
        for variant in VARIANTS:
            task, view, record = self.a_clean_record(variant)
            planted = MethodFailed('planted for the test')
            with mock.patch.object(e76, 'scores_by_route_2', side_effect=planted) as route:
                with self.assertRaisesRegex(ValueError, 'the second route failed: planted for the test') as caught:
                    e76.verify(task, view, record, None)
            self.assertIs(caught.exception.__cause__, planted)
            self.assertEqual(route.call_count, 1)
            self.assertIsNone(e76.verify(task, view, record, None))

    def test_a_task_for_another_method_id_and_malformed_draws_are_refused(self):
        task, view, _ = self.a_clean_record(LAST2)
        with self.assertRaises(ValueError):
            e76.compute(SimpleNamespace(**{**vars(task), 'method_id': 'E_076'}), view)
        for draws, low, high in (([[1, 1]], 1, 5), ([[1, 2], [3]], 1, 5), ([[0, 1]], 1, 5), ([[1]], 1, 1),
                                 ([], 1, 5), ([[1, 2, 3, 4, 5]], 1, 5)):
            for route in (e76.scores_by_route_1, e76.scores_by_route_2):
                for length in LENGTHS.values():
                    with self.assertRaises(ValueError, msg=(draws, low, high, length)):
                        route(settings(length), draws, low, high)

    def test_the_variants_the_constants_and_the_interface(self):
        self.assertEqual({name: (v.minimum_earlier_draws, v.length) for name, v in VARIANTS.items()},
                         {LAST2: (104, 2), LAST8: (104, 8), WHOLE: (104, None)})
        self.assertEqual((e76.METHOD_ID, e76.OBSERVATION_VIEW, e76.FEWEST_NUMBERS), ('E_76', 'UNORDERED_SET', 2))
        self.assertEqual(e76.reflection_scale(35, 7), (1, 3430))
        self.assertEqual(e76.reflection_scale(5, 2), (1, 15))
        for variant in VARIANTS:
            lines = []
            self.assertEqual(diagnose.main([f'E_076/{variant}'], say=lines.append), 0, '\n'.join(map(str, lines)))


if __name__ == '__main__':
    unittest.main()
