"""Tests of the calculation of the study AV (DB/AV/av_rules.py): each rule by a case worked by hand, and against slower ways.

On invented draws. The whole experiment is compared with a second program, number by number, in the cloud:
exchange/CLAUDE_WEB_TOOLS/av_step_1/compare_with_python_output.txt.
"""
import itertools
import unittest

import numpy as np
from scipy.optimize import linear_sum_assignment

import av_fixtures  # noqa: F401  (it sets the import path)
import av_rules as rules
from av_rules import COMES_BACK, STOPS, Layout, Setting

SEVEN_BY_FIVE = Layout(7, 5, 35)


def given(draws, setting) -> list:
    """The seven a setting forecasts from the last of some draws, lowest first, from 1."""
    history = rules.History(draws, setting.layout.numbers)
    return sorted((rules.forecasts(history, setting, [len(draws) - 1]).given[0] + 1).tolist())


def least_total(distance) -> float:
    """The least total distance of seven goals to seven different boxes."""
    return distance[linear_sum_assignment(distance)].sum()


class TheSettings(unittest.TestCase):

    def test_there_are_500_and_600_in_the_published_order_and_a_line_counts_once(self):
        self.assertEqual([layout.name for layout in rules.layouts(35)],
                         ['1x35', '2x18', '3x12', '4x9', '5x7', '6x6', '7x5', '9x4', '12x3', '18x2'])
        self.assertEqual([len(rules.settings(35)), len(rules.settings(47))], [500, 600])
        keys = [setting.key for setting in rules.settings(35)]
        self.assertEqual(keys[:3] + keys[40:41] + keys[-1:], ['1x35_DIST_X1_COMES_BACK', '1x35_DIST_X1_STOPS', '1x35_DIST_X2_COMES_BACK',
                                                              '1x35_TOGETHER_X1_COMES_BACK', '18x2_TOGETHER_X5_STOPS'])
        self.assertEqual(len(set(keys)), 500)


class ThePairings(unittest.TestCase):

    def companions(self, before, now, way, layout=SEVEN_BY_FIVE) -> dict:
        """{number: the number it came from} for two draws."""
        history = rules.History([before, now], layout.numbers)
        back, _ = rules.links(history, layout, way)
        return {int(n) + 1: int(history.mains[0][back[1][k]]) + 1 for k, n in enumerate(history.mains[1])}

    def test_a_number_in_both_draws_stands_still_in_every_pairing(self):
        before, now = [3, 9, 14, 20, 26, 31, 35], [35, 1, 14, 2, 26, 8, 3]
        for way in rules.PAIRINGS:
            found = self.companions(before, now, way)
            self.assertEqual({n: found[n] for n in (3, 14, 26, 35)}, {3: 3, 14: 14, 26: 26, 35: 35}, way)
            self.assertEqual(sorted(found.values()), sorted(before), way)

    def test_the_order_drawn_pairs_the_first_left_with_the_first_left(self):
        self.assertEqual(self.companions([20, 1, 7, 30, 31, 32, 33], [2, 7, 6, 33, 32, 31, 30], rules.ORDER),
                         {2: 20, 6: 1, 7: 7, 30: 30, 31: 31, 32: 32, 33: 33})

    def test_of_equal_pairings_the_lowest_number_takes_the_lowest_partner(self):
        # 1 and 7, 2 and 6, in 7x5: 1 to 2 and 7 to 6, or 1 to 6 and 7 to 2: each is one box twice
        history = rules.History([[7, 1, 31, 32, 33, 34, 35], [6, 2, 31, 32, 33, 34, 35]], 35)
        back, had_equal = rules.links(history, SEVEN_BY_FIVE, rules.LEAST)
        self.assertEqual((back[1].tolist(), had_equal.tolist()), ([0, 1, 2, 3, 4, 5, 6], [False, True]))

    def test_each_pairing_is_the_best_of_all_5040_by_its_own_measure(self):
        dice, ways = np.random.default_rng(4), list(itertools.permutations(range(7)))
        for layout in (SEVEN_BY_FIVE, Layout(1, 35, 35), Layout(3, 12, 35)):
            draws = [dice.choice(35, 7, replace=False) + 1 for _ in range(12)]
            history = rules.History(draws, 35)
            for way, cost in ((rules.LEAST, lambda d: d), (rules.SQUARES, lambda d: d * d), (rules.GREATEST, lambda d: -d)):
                back, _ = rules.links(history, layout, way)
                for t in range(1, 12):
                    a, b = history.mains[t - 1], history.mains[t]
                    far = cost(np.hypot(a[:, None] % layout.cols - b % layout.cols, a[:, None] // layout.cols - b // layout.cols))
                    still = [(i, int(np.flatnonzero(b == n)[0])) for i, n in enumerate(a) if n in b]
                    best = min(sum(far[i, w[i]] for i in range(7)) for w in ways if all(w[i] == j for i, j in still))
                    self.assertAlmostEqual(sum(far[back[t][k], k] for k in range(7)), best, places=9)


class TheForecast(unittest.TestCase):

    def test_the_papers_example_1_8_13_with_two_arrows_goes_on_to_19(self):
        rest = [21, 22, 23, 24, 25, 31]
        history = rules.History([[1, *rest], [8, *rest], [13, *rest]], 35)
        found = rules.forecasts(history, Setting(SEVEN_BY_FIVE, rules.LEAST, 2, COMES_BACK), [2])
        k = history.mains[2].tolist().index(12)
        self.assertEqual((found.start[0][k] + 1, found.across[0][k], found.down[0][k], found.wanted[0][k] + 1), (1, 2, 2, 19))

    def test_the_reviewers_case_gives_the_strictly_better_seven(self):
        draws = [[20, 18, 22, 1, 25, 19, 23]] * 3 + [[21, 9, 8, 29, 5, 31, 2]]
        self.assertEqual(given(draws, Setting(SEVEN_BY_FIVE, rules.ORDER, 3, COMES_BACK)), [3, 4, 5, 9, 25, 32, 35])

    def test_the_edges_halves_and_seams(self):
        def land(place, total, divisor, length, edge):
            """(goal in boxes, box) of one landing."""
            _, goal, box = rules._landing(np.array([place]), np.array([total]), divisor, length, edge)
            return goal[0] / (2 * divisor), int(box[0])
        self.assertEqual(land(1, 1, 2, 5, STOPS), (1.5, 2), 'a half going right takes the further box')
        self.assertEqual(land(3, -1, 2, 5, STOPS), (2.5, 2), 'a half going left takes the further box')
        self.assertEqual(land(4, 1, 1, 5, COMES_BACK), (0, 0), 'past the right side, on at the left')
        self.assertEqual(land(4, 1, 2, 5, COMES_BACK), (-.5, 0), 'right, exactly at the seam')
        self.assertEqual(land(0, -1, 2, 5, COMES_BACK), (4.5, 4), 'left, exactly at the seam')
        self.assertEqual(land(4, 3, 1, 5, STOPS), (4, 4), 'it stops at the middle of the last box')
        self.assertEqual(land(0, -9, 4, 5, STOPS), (0, 0))
        self.assertEqual(land(0, 0, 3, 1, COMES_BACK), (0, 0), 'a line one box wide')

    def test_together_moves_all_seven_by_the_centre_whatever_the_order(self):
        dice = np.random.default_rng(7)
        draws = [(dice.choice(35, 7, replace=False) + 1).tolist() for _ in range(5)]
        setting = Setting(SEVEN_BY_FIVE, rules.TOGETHER, 3, COMES_BACK)
        found = rules.forecasts(rules.History(draws, 35), setting, [4])
        cols = [sum((n - 1) % 5 for n in draws[t]) for t in (4, 1)]
        self.assertEqual((set(found.across[0]), setting.divisor), ({cols[0] - cols[1]}, 21))
        self.assertEqual(given(draws, setting), given([draw[::-1] for draw in draws], setting))

    def test_seven_different_boxes_at_the_least_total_the_most_kept_then_the_lowest(self):
        dice, ties = np.random.default_rng(8), 0
        for layout in (SEVEN_BY_FIVE, Layout(5, 10, 47), Layout(1, 35, 35)):
            draws = [dice.choice(layout.numbers, 7, replace=False) + 1 for _ in range(40)]
            for setting in (Setting(layout, rules.LEAST, 2, STOPS), Setting(layout, rules.GREATEST, 1, COMES_BACK)):
                found = rules.forecasts(rules.History(draws, layout.numbers), setting, range(5, 39))
                distance = rules._distances(found.goal_across / (2. * setting.divisor), found.goal_down / (2. * setting.divisor), layout)
                for row in np.flatnonzero(found.settled):
                    chosen, least = found.given[row], least_total(distance[row])
                    self.assertEqual(len(set(chosen.tolist())), 7)
                    self.assertAlmostEqual(distance[row][np.arange(7), chosen].sum(), least, places=9)
                    # any other box for one position, all else free, is not better, or keeps no more, or is not lower
                    kept = (chosen == found.wanted[row]).sum()
                    for k in range(7):
                        for box in range(layout.numbers):
                            if box == chosen[k]:
                                continue
                            rest = np.delete(np.delete(distance[row], k, axis=0), box, axis=1)
                            total = distance[row][k, box] + rest[linear_sum_assignment(rest)].sum()
                            self.assertGreater(total, least - 1e-9)
                            if total < least + 1e-9:
                                ties += 1
                                wants = np.delete(found.wanted[row], k)[:, None] == np.delete(np.arange(layout.numbers), box)
                                a, b = linear_sum_assignment(rest - 1e-7 * wants)
                                keeps = wants[a, b].sum() + (box == found.wanted[row][k])
                                self.assertLessEqual(keeps, kept)
        self.assertGreater(ties, 20, 'equal settlings were met')

    def test_a_later_draw_changes_no_earlier_forecast_and_a_forecast_needs_only_its_own_past(self):
        dice = np.random.default_rng(9)
        draws = [dice.choice(35, 7, replace=False) + 1 for _ in range(30)]
        other = draws[:20] + [dice.choice(35, 7, replace=False) + 1 for _ in range(10)]
        for setting in rules.settings(35)[::37]:
            first = rules.forecasts(rules.History(draws, 35), setting, range(5, 20))
            second = rules.forecasts(rules.History(other, 35), setting, range(5, 20))
            alone = rules.forecasts(rules.History(draws[14 - 5:15], 35), setting, [5])
            self.assertTrue((first.given == second.given).all(), setting.key)
            self.assertTrue((first.given[14 - 5] == alone.given[0]).all(), setting.key)


class TheWorst(unittest.TestCase):

    def setUp(self):
        dice = np.random.default_rng(10)
        self.history = rules.History([dice.choice(35, 7, replace=False) + 1 for _ in range(30)], 35)
        self.found = {setting: rules.forecasts(self.history, setting, range(5, 29)) for setting in rules.settings(35)[::23]}

    def distances(self, setting, found) -> np.ndarray:
        """The distances its goals are from every box."""
        return rules._distances(found.goal_across / (2. * setting.divisor), found.goal_down / (2. * setting.divisor), setting.layout)

    def test_it_shares_no_number_with_the_forecast_and_leaving_it_out_changes_nothing_else(self):
        for setting, found in self.found.items():
            for seven in found.worst.values():
                self.assertFalse((seven[:, :, None] == found.given[:, None, :]).any())
                self.assertTrue((np.diff(seven, axis=1) > 0).all())
            without = rules.forecasts(self.history, setting, range(5, 29), with_worst=False)
            self.assertEqual((without.worst, (without.given == found.given).all()), ({}, True))

    def test_the_cost_is_what_the_least_total_grows_by_and_the_last_seven_are_the_dearest(self):
        for setting, found in list(self.found.items())[:8]:
            distance = self.distances(setting, found)
            costs = rules._extra_costs(distance, found.given)
            for row in range(0, len(distance), 6):
                least = least_total(distance[row])
                forced = np.zeros((7, 35))
                for k in range(7):
                    for box in range(35):
                        rest = np.delete(np.delete(distance[row], k, axis=0), box, axis=1)
                        forced[k, box] = distance[row][k, box] + rest[linear_sum_assignment(rest)].sum() - least
                self.assertLess(np.abs(forced - costs[row]).max(), 1e-9)
                cost = forced.min(axis=0)
                cost[found.given[row]] = -1
                worst = found.worst[rules.BY_COST][row]
                self.assertGreater(cost[worst].min(), np.sort(cost)[-7] - 1e-9)

    def test_by_density_the_last_seven_are_the_emptiest(self):
        for setting, found in self.found.items():
            distance = self.distances(setting, found)
            if distance.max() > 30:
                continue                                    # there the plain sum below is lost in rounding; the logarithm is not
            crowd = np.exp(-.5 * distance ** 2).sum(axis=1)
            np.put_along_axis(crowd, found.given, np.inf, axis=1)
            for row, worst in enumerate(found.worst[rules.BY_DENSITY]):
                self.assertLessEqual(crowd[row][worst].max(), np.sort(crowd[row])[6] * (1 + 1e-9))

    def test_equals_are_judged_from_the_largest_left_and_the_reasons_are_told_apart(self):
        # Nine numbers: 1 is TOP. A chain of near-equals: judged one from the next, all would be equal; from the largest, not.
        first = np.array([[9., 5, 5, 5, 4, 3, 2, 1, 0]])
        second = np.array([[0., 1, 1, 7, 0, 0, 0, 0, 0]])
        top = np.array([[True] + [False] * 8])
        last, equal, by_number = rules._last_seven((first, second), top)
        self.assertEqual((last.tolist(), equal.tolist(), by_number.tolist()), ([[1, 2, 3, 4, 5, 6, 7]], [False], [False]))
        first = np.array([[9., 8, 8, 8, 8, 8, 8, 1, 1]])
        second = np.array([[0., 1, 1, 1, 1, 1, 1, 2, 3]])
        last, equal, by_number = rules._last_seven((first, second), top)
        self.assertEqual((last.tolist(), equal.tolist(), by_number.tolist()), ([[1, 2, 3, 4, 5, 6, 8]], [True], [False]),
                         'the second measure')
        last, equal, by_number = rules._last_seven((first,), top)
        self.assertEqual((last.tolist(), equal.tolist(), by_number.tolist()), ([[1, 2, 3, 4, 5, 6, 8]], [True], [True]),
                         'the higher number')
        step = rules.EQUAL * .7
        chain = np.array([[9., 1 + 2 * step, 1 + step, 1, 8, 8, 8, 8, 8]])
        self.assertEqual(rules._last_seven((chain,), top)[0].tolist(), [[1, 2, 4, 5, 6, 7, 8]])


if __name__ == '__main__':
    unittest.main()
