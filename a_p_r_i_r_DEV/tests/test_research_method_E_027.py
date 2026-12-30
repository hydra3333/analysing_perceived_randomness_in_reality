"""Tests of E_27 (Nearest Neighbour of Historical Draw Sets).

Each test is named for the rule it proves; each rule has a planted fault that a test catches (decision log of the
build). All on invented draws; no test reads real results or lets the real updater run.
(doc/Predictive_Randomness_E27_Method_Specification_v0_3.md, RAT-176, sections 3, 5, 6 and 8.)

Which of the project's own modules it uses
    E_027.core_v1      both routes and barrel_scores
    E_027.variants     VARIANTS
    diagnose (method_template/)   main(): the template's interface check of each variant

What uses it
    The project's test suite.
"""
import random
import sys
import unittest
from types import SimpleNamespace
from fractions import Fraction as F
from pathlib import Path

DEV_ROOT = Path(__file__).resolve().parents[1]
for _folder in (DEV_ROOT / 'infrastructure' / 'deploy', DEV_ROOT / 'method_template', DEV_ROOT / 'src' / 'methods',
                DEV_ROOT / 'src', DEV_ROOT):
    if str(_folder) not in sys.path:
        sys.path.insert(0, str(_folder))

import diagnose                                             # noqa: E402  (after the path lines above)
from E_027 import core_v1 as e27                            # noqa: E402
from E_027.variants import VARIANTS                         # noqa: E402

ROUTES = (e27.scores_by_sets, e27.scores_by_matrices)

TOY_A = [[1, 2], [3, 4], [1, 3], [2, 5], [1, 2], [4, 6], [1, 5]]
TOY_B = [[3], [5], [3], [7], [5], [3]]
PATTERN_A = {1, 5, 11, 19, 52}
PATTERN_B = {2, 3, 6, 7, 12, 13, 20, 21}


def patterned(draw_a, draw_b, draw_c):
    """The section-6 integration history of 52 draws: A, B or C at each draw by the fixed pattern."""
    return [sorted(draw_a if t in PATTERN_A else draw_b if t in PATTERN_B else draw_c) for t in range(1, 53)]


def expect(groups, high):
    """A full score table from {numbers: score}, every other number 0."""
    table = {number: F(0) for number in range(1, high + 1)}
    for numbers, score in groups.items():
        for number in numbers:
            table[number] = score
    return table


class NeighbourAnswers(unittest.TestCase):

    def test_both_routes_give_the_toy_pins_with_the_tie_kept(self):
        wanted = expect({(1,): F(-1, 4), (2, 4): F(1, 6), (3, 5): F(-1, 12), (6,): F(1, 12)}, 6)
        for route in ROUTES:
            self.assertEqual(route(TOY_A, 1, 6, 3), (wanted, 1, 4))
            self.assertEqual(route(TOY_A, 1, 6, 5), (expect({}, 6), 0, 6))
            self.assertEqual(route(TOY_B, 1, 8, 1), (expect({(3,): F(-2, 5), (5,): F(1, 10), (7,): F(3, 10)}, 8), 1, 2))
            self.assertEqual(route(TOY_B, 1, 8, 3), (expect({}, 8), 0, 5))

    def test_both_routes_give_the_integration_pins_on_all_three_barrels(self):
        main = patterned(set(range(1, 8)), {1, 8, 9, 10, 11, 12, 13}, set(range(14, 21)))
        k3 = {(1,): F(13, 17), tuple(range(2, 8)): F(-4, 51), tuple(range(8, 14)): F(43, 51),
              tuple(range(14, 21)): F(-13, 17)}
        k12 = {(1,): F(22, 51), tuple(range(2, 8)): F(-4, 51), tuple(range(8, 14)): F(26, 51),
               tuple(range(14, 21)): F(-22, 51)}
        ball = patterned({3}, {5}, {7})
        for route in ROUTES:
            for high in (35, 47):
                self.assertEqual(route(main, 1, high, 3), (expect(k3, high), 7, 4))
                self.assertEqual(route(main, 1, high, 12), (expect(k12, high), 1, 12))
            self.assertEqual(route(ball, 1, 20, 3), (expect({(3,): F(-4, 51), (5,): F(43, 51), (7,): F(-13, 17)}, 20),
                                                     1, 4))
            self.assertEqual(route(ball, 1, 20, 12), (expect({}, 20), 0, 51))

    def test_the_latest_draw_is_never_its_own_neighbour_and_all_same_gives_zero(self):
        same = [[1, 2]] * 10
        for route in ROUTES:
            self.assertEqual(route(same, 1, 4, 3), (expect({}, 4), 2, 9))
            repeated = [[3, 4], [1, 2], [5, 6], [1, 2], [1, 2]]
            scores, theta, chosen = route(repeated, 1, 6, 1)
            self.assertEqual((theta, chosen), (2, 2))
            self.assertEqual(scores[1], F(1, 2) - F(3, 4))
            self.assertEqual(scores[5], F(1, 2) - F(1, 4))

    def test_the_routes_agree_on_seeded_legal_barrels(self):
        generator = random.Random(27)
        for numbers, selected, total in ((35, 7, 452), (20, 1, 452), (47, 7, 239), (35, 7, 52)):
            draws = [generator.sample(range(1, numbers + 1), selected) for _ in range(total)]
            for neighbours in (3, 12):
                first = e27.scores_by_sets(draws, 1, numbers, neighbours)
                self.assertEqual(first, e27.scores_by_matrices(draws, 1, numbers, neighbours))
                self.assertEqual(sum(first[0].values()), 0)

    def test_the_barrel_scores_are_the_floats_of_the_exact_fractions(self):
        main = patterned(set(range(1, 8)), {1, 8, 9, 10, 11, 12, 13}, set(range(14, 21)))
        for second in (False, True):
            scores = e27.barrel_scores(main, 1, 35, 7, VARIANTS['NN_OVERLAP_K3_V1'], second_route=second)
            self.assertEqual(scores[1], float(F(13, 17)))
            self.assertIs(type(scores[1]), float)

    def test_the_public_minimum_is_52_earlier_draws_for_both_variants(self):
        generator = random.Random(52)
        for variant in VARIANTS:
            for earlier, wanted in ((51, set()), (52, {'MAIN', 'POWERBALL'})):
                rows = [{'main': sorted(generator.sample(range(1, 36), 7)), 'powerball': generator.randint(1, 20)}
                        for _ in range(earlier)]
                target = 1000 + earlier
                task = SimpleNamespace(method_id='E_27', variant_id=variant, observation_view='UNORDERED_SET',
                                       include_dates=False, game_id='POWERBALL', target_draw_number=target)
                view = SimpleNamespace(game_id='POWERBALL', method_id='E_27', variant_id=variant, target=target,
                                       kind='UNORDERED_SET', draw_date=None,
                                       draw_number=list(range(target - earlier, target)), simple_rows=lambda r=rows: r)
                self.assertEqual(set(e27.compute(task, view).barrels), wanted, (variant, earlier))

    def test_the_variants_and_the_interface(self):
        self.assertEqual({name: (v.neighbours, v.minimum_earlier_draws) for name, v in VARIANTS.items()},
                         {'NN_OVERLAP_K3_V1': (3, 52), 'NN_OVERLAP_K12_V1': (12, 52)})
        self.assertEqual((e27.RELATIVE_TOLERANCE, e27.ABSOLUTE_FLOOR), (0.0, 0.0))
        for variant in VARIANTS:
            lines = []
            self.assertEqual(diagnose.main([f'E_027/{variant}'], say=lines.append), 0, '\n'.join(map(str, lines)))


if __name__ == '__main__':
    unittest.main()
