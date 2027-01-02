"""Tests of the rules of PCF (DB/PCF/pcf_rules.py): each rule by a case worked by hand, and each with its fault planted
or its opposite shown. On invented draws alone."""
import cmath
import json
import math
import unittest
from unittest import mock

import numpy as np

import pcf_fixtures
import pcf_rules as rules
from pcf_rules import ALL, ANY, AVERAGE, LAST_DRAW, LEAST_DRAWN, MOST_DRAWN, NOT_USED, RECENT, REVERSED, SAME_NUMBER, Way

MAINS, BALLS = rules.BOARDS[rules.POWERBALL]
OZ = rules.BOARDS[rules.OZLOTTO][0]
SEEDS_FILE = pcf_fixtures.REPOSITORY_ROOT.parent / 'exchange/CLAUDE_WEB_TOOLS/pcf_r062/nist_seeds/the_five_seeds.json'
# Four Powerball draws. The fifth numbers out are 8, 23, 12 and 30, the baseline's own example (LCH-4); 23 came second too.
FOUR = [[1, 23, 2, 3, 8, 4, 5], [6, 9, 7, 10, 23, 11, 13], [14, 15, 16, 17, 12, 18, 19], [20, 21, 22, 24, 30, 25, 26]]


def from_nought(draws) -> list:
    return [[number - 1 for number in draw] for draw in draws]


def known(draws, board=MAINS, ranks=None) -> rules.Before:
    """What is known after some draws, written from 1. ranks: the tie order, or the numbers' own."""
    return rules.Before(board, from_nought(draws), ranks or range(1, board.numbers + 1))


def clockwise(heading) -> float:
    """A heading in degrees clockwise from straight right."""
    return math.degrees(math.atan2(heading.down, heading.across)) % 360


class TheLoops(unittest.TestCase):

    def test_there_are_23_ways_12_circles_276_settings_and_1380_combinations(self):
        ways = rules.ways(rules.STARTING_NUMBERS_TYPES, rules.PRIOR_HISTORY_LENGTHS, rules.INITIAL_VECTOR_TYPES)
        fields = rules.fields(rules.CIRCLES, (20, 60, 100))
        self.assertEqual((len(ways), len(set(ways)), len(fields), len(ways) * len(fields) * len(rules.SEEDS)), (23, 23, 12, 1380))
        self.assertEqual(sum(way.vector == ANY for way in ways), 5)

    def test_any_from_the_last_draw_uses_no_history_and_is_there_once_whichever_histories_are_asked_for(self):
        for lengths in ((RECENT, ALL), (ALL,), (RECENT,)):
            self.assertEqual(rules.ways((LAST_DRAW,), lengths, (ANY,)), [Way(LAST_DRAW, NOT_USED, ANY)])
        self.assertEqual(rules.ways((MOST_DRAWN,), (RECENT, ALL), (ANY,)), [Way(MOST_DRAWN, RECENT, ANY), Way(MOST_DRAWN, ALL, ANY)])

    def test_a_list_gives_its_values_and_no_others(self):
        self.assertEqual(rules.fields(['large_radius_weighted'], (10, 60)),
                         [('large_radius_weighted', 0.5 ** 0.5, True, 0.1), ('large_radius_weighted', 0.5 ** 0.5, True, 0.6)])
        self.assertEqual(rules.ways((LEAST_DRAWN,), (ALL,), (REVERSED,)), [(LEAST_DRAWN, ALL, REVERSED)])


class TheIDs(unittest.TestCase):

    # IDs written down once by hand. They are in databases, reports and notes, so none may ever become another recipe's.
    KEPT = {
        11140601: (LAST_DRAW, RECENT, AVERAGE, 'large_radius_weighted', 60, 1),
        10411005: (LAST_DRAW, NOT_USED, ANY, 'small_radius_unweighted', 100, 5),
        22320203: (MOST_DRAWN, ALL, SAME_NUMBER, 'small_radius_weighted', 20, 3),
        31230079: (LEAST_DRAWN, RECENT, REVERSED, 'large_radius_unweighted', 7, 9)}

    def test_an_id_never_becomes_another_recipes(self):
        for its_id, (start, length, vector, circle, share, seed) in self.KEPT.items():
            self.assertEqual(rules.recipe_id(Way(start, length, vector), rules.fields([circle], [share])[0], seed), its_id)
        self.assertEqual(rules.FIGURES, {
            'STARTING_NUMBERS_TYPE': {'LAST_DRAW': 1, 'MOST_DRAWN': 2, 'LEAST_DRAWN': 3},
            'PRIOR_HISTORY_LENGTH_CONSIDERED': {'NOT_USED': 0, 'RECENT': 1, 'ALL': 2},
            'INITIAL_VECTOR_TYPE': {'EXIT_PLACE_AVERAGE': 1, 'EXIT_PLACE_AVERAGE_REVERSED': 2, 'SAME_NUMBER_AVERAGE': 3, 'ANY': 4},
            'CIRCLE': {'small_radius_unweighted': 1, 'small_radius_weighted': 2, 'large_radius_unweighted': 3, 'large_radius_weighted': 4}})

    def test_every_recipe_that_any_list_can_ask_for_has_an_id_of_its_own_and_its_figures_are_its_settings(self):
        ways = rules.ways(rules.STARTING_NUMBERS_TYPES, rules.PRIOR_HISTORY_LENGTHS, rules.INITIAL_VECTOR_TYPES)
        found = {}
        for way in ways:
            for field in rules.fields(rules.CIRCLES, range(1, 101)):
                for seed in (*rules.SEEDS, rules.FRESH_SEED):
                    found[rules.recipe_id(way, field, seed)] = way, field, seed
        self.assertEqual(len(found), 23 * 400 * 6)
        places = [{figure: value for value, figure in its.items()} for its in rules.FIGURES.values()]
        for its_id, (way, field, seed) in found.items():
            figures = str(its_id)
            self.assertEqual(len(figures), 8)
            self.assertEqual([names[int(figure)] for names, figure in zip(places, figures)], [*way, field.circle])
            self.assertEqual((int(figures[4:7]), int(figures[7])), (round(100 * field.share), seed))

    def test_what_a_recipe_is_in_english_tells_every_setting_and_no_two_are_alike(self):
        ways = rules.ways(rules.STARTING_NUMBERS_TYPES, rules.PRIOR_HISTORY_LENGTHS, rules.INITIAL_VECTOR_TYPES)
        said = {rules.in_english(way, field, seed) for way in ways for field in rules.fields(rules.CIRCLES, (1, 20, 100))
                for seed in (1, 5, 9)}
        self.assertEqual(len(said), 23 * 12 * 3)
        self.assertEqual(rules.in_english(Way(LAST_DRAW, RECENT, AVERAGE), rules.fields(['large_radius_weighted'], [60])[0], 1),
                         "The particles start from the last draw's numbers. Mostly the latest draws count. They fly the way the balls have "
                         'moved on average at the same exit place. Each number has a large circle, larger if it was drawn more often than '
                         'expected. The circles are used to 60% of their radius. Agreed seed 1.')


class TheRandomNumbers(unittest.TestCase):

    def test_the_worked_example_comes_out_in_every_digit_and_one_digit_changed_is_refused(self):
        rules.check_random_numbers()
        name = rules.CATCH, rules.MAIN, 1, 2
        wrong = rules.EXAMPLE[name][0], rules.EXAMPLE[name][1], math.nextafter(rules.EXAMPLE[name][2], 1)
        with mock.patch.dict(rules.EXAMPLE, {name: wrong}), self.assertRaisesRegex(rules.Stopped, 'not those of PCF'):
            rules.check_random_numbers()
        with mock.patch.object(rules, 'EXAMPLE_TIE_ORDER', (20, 17, 21, 31, 11, 23, 5)), \
                self.assertRaisesRegex(rules.Stopped, 'settles ties begins here with'):
            rules.check_random_numbers()

    def test_a_repeats_numbers_are_the_same_alone_among_many_and_in_batches(self):
        name = rules.run_name(rules.CATCH, rules.OZLOTTO, rules.MAIN, 1600, rules.SEEDS[2][1])
        whole = rules.RandomRows([name], rows=50)
        whole.more()
        self.assertEqual((whole.values.shape, whole.values.min() >= 0, whole.values.max() < 1), ((50, 128), True, True))
        for first, many in ((0, 1), (0, 20), (20, 30), (49, 1)):
            batch = rules.RandomRows([name], rows=many, first_row=first)
            batch.more()
            self.assertTrue((batch.values == whole.values[first:first + many]).all(), (first, many))

    def test_every_use_barrel_target_seed_and_block_has_numbers_of_its_own(self):
        pulse = rules.SEEDS[1][1]
        names = [rules.run_name(use, game, barrel, target, seed) for use in (rules.CATCH, ANY)
                 for game, barrel in ((rules.POWERBALL, rules.MAIN), (rules.POWERBALL, rules.POWERBALL_BARREL), (rules.OZLOTTO, rules.MAIN))
                 for target in (1598, 1599) for seed in (pulse, rules.SEEDS[2][1])]
        firsts = [rules.random_block(name, block, 1)[0, 0] for name in names for block in (0, 1)]
        self.assertEqual(len(set(firsts)), 48)

    def test_the_rows_of_several_seeds_stand_one_under_the_other(self):
        names = [rules.run_name(rules.CATCH, rules.POWERBALL, rules.MAIN, 1598, rules.SEEDS[seed][1]) for seed in (3, 1)]
        both = rules.RandomRows(names).values
        self.assertTrue(both.shape == (2, 64) and both[1, 0] == rules.EXAMPLE[rules.CATCH, rules.MAIN, 0, 1][0])

    def test_the_five_seeds_are_the_pulses_that_were_fixed_beforehand(self):
        self.assertEqual([len(value) for _, value in rules.SEEDS.values()], [128] * 5)
        if SEEDS_FILE.is_file():                                            # it lies in the repository, and in no other tree
            wanted = json.loads(SEEDS_FILE.read_text())['seeds']
            self.assertEqual(rules.SEEDS, {one['seed']: (one['timeStamp'], one['outputValue']) for one in wanted})

    def test_the_tie_order_is_a_shuffle_of_its_own_for_each_target_and_has_no_seed_in_it(self):
        orders = [rules.tie_ranks(game, board, target) for game in rules.BOARDS for board in rules.BOARDS[game] for target in (1600, 1601)]
        self.assertTrue(all(sorted(one) == list(range(1, len(one) + 1)) for one in orders))
        self.assertEqual(len({tuple(one) for one in orders}), 6)
        self.assertEqual(rules.tie_name(rules.POWERBALL, rules.MAIN, 1598), 'PCF|TIE|POWERBALL|MAIN|1598')


class TheMoves(unittest.TestCase):

    def test_a_move_goes_the_shorter_way_round(self):
        self.assertEqual([rules.move(MAINS, a - 1, b - 1) for a, b in ((8, 23), (23, 12), (12, 30), (1, 35), (35, 1), (4, 4))],
                         [(3, 0), (-2, -1), (3, -2), (-1, -1), (1, 1), (0, 0)])
        self.assertEqual([rules.move(OZ, a - 1, b - 1) for a, b in ((1, 47), (47, 1), (1, 25))], [(-1, -3), (1, 3), (3, 3)])

    def test_just_half_way_round_counts_as_none_and_what_goes_across_stays(self):
        # the Powerball's board has four rows: two down is as short as two up
        self.assertEqual([rules.move(BALLS, a - 1, b - 1) for a, b in ((1, 11), (1, 12), (1, 16), (11, 1))],
                         [(0, 0), (0, 1), (-1, 0), (0, 0)])

    def test_all_counts_each_move_alike_and_recent_halves_the_one_three_later(self):
        moves = [(0, 1), (0, 0), (0, 0), (1, 0)]
        self.assertEqual(rules.average(moves, ALL), (0.25, 0.25))
        down, across = rules.average(moves, RECENT)
        self.assertAlmostEqual(down / across, 2.0, places=14)
        self.assertAlmostEqual(down, 1 / (1 + 0.5 ** (1 / 3) + 0.5 ** (2 / 3) + 0.5), places=15)


class TheStarts(unittest.TestCase):

    def test_the_most_drawn_starts_where_it_last_came_out(self):
        first = {vector: known(FOUR).starts(Way(MOST_DRAWN, ALL, vector))[0] for vector in (AVERAGE, REVERSED, SAME_NUMBER)}
        # 23 last came fifth: 8 to 23, 23 to 12, 12 to 30 are (3, 0), (-2, -1), (3, -2)
        self.assertEqual({one.number for one in first.values()}, {22})
        self.assertEqual((first[AVERAGE].place, first[AVERAGE].down, first[AVERAGE].across), (4, 4 / 3, -1.0))
        self.assertEqual((first[REVERSED].place, first[REVERSED].down, first[REVERSED].across), (4, -4 / 3, 1.0))
        # what followed 23 itself: second, 23 to 9, (-3, 1); fifth, 23 to 12, (-2, -1)
        self.assertEqual((first[SAME_NUMBER].place, first[SAME_NUMBER].down, first[SAME_NUMBER].across), (None, -2.5, 0.0))
        self.assertAlmostEqual(abs(clockwise(first[AVERAGE].heading) - clockwise(first[REVERSED].heading)), 180, places=9)
        self.assertEqual(first[SAME_NUMBER].heading, (-1.0, 0.0))

    def test_the_last_draw_starts_in_the_order_it_came_out_each_from_its_own_place(self):
        starts = known(FOUR).starts(Way(LAST_DRAW, RECENT, AVERAGE))
        self.assertEqual([(one.number + 1, one.place) for one in starts], list(zip(FOUR[-1], range(7))))

    def test_equal_counts_go_by_the_tie_order_and_never_by_the_number(self):
        ranks = list(range(35, 0, -1))                                       # 35 is first in this order
        its = known(FOUR, ranks=ranks)
        self.assertEqual([number + 1 for number in its.starting_numbers(MOST_DRAWN, ALL)], [23, 30, 26, 25, 24, 22, 21])
        self.assertEqual([number + 1 for number in its.starting_numbers(LEAST_DRAWN, ALL)], [35, 34, 33, 32, 31, 29, 28])

    def test_recent_counts_the_last_25_draws_and_all_counts_them_all(self):
        old, new = [1, 2, 3, 4, 5, 6, 7], [8, 9, 10, 11, 12, 13, 14]
        its = known([old] * 30 + [new] * 24)
        self.assertEqual((its.times[0], its.times_recent[0], its.times[7], its.times_recent[7]), (30, 1, 24, 24))
        self.assertEqual([number + 1 for number in its.starting_numbers(MOST_DRAWN, RECENT)], new)
        self.assertEqual([number + 1 for number in its.starting_numbers(MOST_DRAWN, ALL)], old)

    def test_the_exit_place_is_looked_for_in_all_earlier_draws_also_when_recent_picked_the_number(self):
        # 1 came third, more than 25 draws ago; among the last 25 it is one of the least drawn
        its = known([[2, 3, 1, 4, 5, 6, 7]] + [[2, 3, 8 + at % 20, 4, 5, 6, 7] for at in range(30)])
        start = next(one for one in its.starts(Way(LEAST_DRAWN, RECENT, AVERAGE)) if one.number == 0)
        self.assertEqual((start.place, its.last_place[0], its.last_draw[0], its.times_recent[0]), (2, 2, 0, 0))

    def test_a_number_never_drawn_takes_the_exit_place_of_its_launch_order(self):
        its = known(FOUR)
        starts = its.starts(Way(LEAST_DRAWN, ALL, AVERAGE))
        self.assertEqual([(one.number + 1, one.place) for one in starts], list(zip((27, 28, 29, 31, 32, 33, 34), range(7))))
        self.assertEqual([(one.down, one.across) for one in starts], its.place_averages[ALL])
        self.assertEqual({its.times[one.number] for one in starts} | {its.last_place[one.number] for one in starts}, {0, None})

    def test_a_number_without_a_move_of_its_own_borrows_its_exit_places_average(self):
        its = known(FOUR)
        last = its.starts(Way(LAST_DRAW, ALL, SAME_NUMBER))                  # all but none of them came before the last draw
        self.assertTrue(all(one.borrowed and one.place == order for order, one in enumerate(last)))
        self.assertEqual([(one.down, one.across) for one in last], its.place_averages[ALL])
        never = its.starts(Way(LEAST_DRAWN, ALL, SAME_NUMBER))
        self.assertTrue(all(one.borrowed and one.place == order for order, one in enumerate(never)))
        self.assertFalse(any(one.borrowed for one in its.starts(Way(LAST_DRAW, ALL, AVERAGE))))

    def test_the_move_into_the_target_is_known_to_nobody(self):
        # 23 in the last draw: its last appearance has no move, and the two before give what they gave
        last = [23, 21, 22, 24, 30, 25, 26]
        one = known(FOUR[:3] + [last]).starts(Way(LAST_DRAW, ALL, SAME_NUMBER))[0]
        self.assertEqual((one.number, one.borrowed, one.down, one.across), (22, False, -2.5, 0.0))
        with_target = known(FOUR[:3] + [last, FOUR[3]]).own_moves(22)        # the target let in on purpose: one move more
        self.assertEqual((len(known(FOUR[:3] + [last]).own_moves(22)), len(with_target)), (2, 3))

    def test_recent_counts_a_numbers_own_appearances_and_not_the_draws_between(self):
        # 1 comes first in draws 0, 1, 2 and 9: its moves are 0, 1 and 2 appearances back, whatever lies between
        firsts = [1, 1, 1, 2, 3, 4, 5, 6, 7, 1, 11]
        its = known([[first, 30, 31, 32, 33, 34, 35] for first in firsts])
        start = its.starts(Way(MOST_DRAWN, RECENT, SAME_NUMBER))
        one = next(each for each in start if each.number == 0)
        self.assertEqual(its.own_moves(0), [(0, 0), (0, 0), (0, 1), (2, 0)])
        self.assertEqual((one.down, one.across), rules.average([(0, 0), (0, 0), (0, 1), (2, 0)], RECENT))


class NoDirection(unittest.TestCase):

    def test_an_average_of_nought_flies_one_radian_clockwise_from_straight_right_and_reversed_does_too(self):
        # the first numbers go 1, 6, 1: one down, one up
        its = known([[1, 2, 3, 4, 5, 7, 8], [6, 12, 13, 14, 15, 17, 18], [1, 22, 23, 24, 25, 27, 28]])
        for vector in (AVERAGE, REVERSED):
            first = its.starts(Way(LAST_DRAW, ALL, vector))[0]
            self.assertEqual((first.number, first.no_direction, first.borrowed, first.heading),
                             (0, True, False, (math.sin(1), math.cos(1))), vector)
            self.assertEqual(math.copysign(1, first.down), 1)                # nought without a sign
        self.assertFalse(its.starts(Way(LAST_DRAW, RECENT, AVERAGE))[0].no_direction)

    def test_borrowed_and_no_direction_can_hold_at_once(self):
        its = known([[1, 2, 3, 4, 5, 7, 8], [6, 12, 13, 14, 15, 17, 18], [1, 22, 23, 24, 25, 27, 28]])
        starts = its.starts(Way(LEAST_DRAWN, ALL, SAME_NUMBER))             # the first was never drawn, and takes place 1
        self.assertEqual((starts[0].borrowed, starts[0].no_direction, starts[0].place), (True, True, 0))
        self.assertEqual((starts[1].borrowed, starts[1].no_direction), (True, False))

    def test_the_limit_is_a_million_millionth_of_a_box_on_both_sides(self):
        self.assertEqual(rules.heading_of(0.0, 0.99e-12), (rules.ONE_RADIAN, True))
        self.assertEqual(rules.heading_of(0.0, 1.01e-12), ((0.0, 1.0), False))

    def test_only_the_direction_of_an_average_counts(self):
        one, two = rules.heading_of(1.0, 2.0)[0], rules.heading_of(0.01, 0.02)[0]
        self.assertAlmostEqual(one.down, two.down, places=15)
        self.assertAlmostEqual(one.across / one.down, 2.0, places=14)
        self.assertAlmostEqual(math.hypot(*one), 1.0, places=15)


class AnyAndTheTurns(unittest.TestCase):

    def test_any_flies_in_the_middle_of_a_degree_clockwise_from_straight_right(self):
        self.assertEqual(rules.turns([0.0, 0.5 / 360, 0.25, 0.999999]).tolist(), [0, 0, 90, 359])
        self.assertEqual([round(clockwise(rules.ANY_HEADINGS[degree]), 9) for degree in (0, 90, 359)], [0.5, 90.5, 359.5])
        self.assertGreater(rules.ANY_HEADINGS[90].down, 0.99)                # 90 is straight down

    def test_any_starts_from_the_numbers_of_its_way_with_the_headings_given(self):
        its = known(FOUR).starts(Way(MOST_DRAWN, ALL, ANY), [0, 10, 20, 30, 40, 50, 359])
        self.assertEqual([one.number for one in its], known(FOUR).starting_numbers(MOST_DRAWN, ALL))
        self.assertEqual([one.heading for one in its], [rules.ANY_HEADINGS[degree] for degree in (0, 10, 20, 30, 40, 50, 359)])
        self.assertTrue(all((one.down, one.across) == one.heading and one.place is None for one in its))

    def test_each_later_launch_turns_one_radian_further_and_is_worked_out_from_the_first(self):
        heading = rules.ANY_HEADINGS[200]
        self.assertIs(heading.launched(1), heading)
        for launch in (2, 3, 700):
            turned = complex(heading.across, heading.down) * cmath.exp(1j * (launch - 1))
            self.assertAlmostEqual(abs(complex(heading.launched(launch).across, heading.launched(launch).down) - turned), 0, places=12)


class TheWeights(unittest.TestCase):

    def test_ten_per_cent_more_often_than_expected_is_a_circle_ten_per_cent_wider(self):
        its = known(FOUR)
        its.draws, its.times = 50, [11, 9, 10, 0, 1] + [10] * 30            # ten times each would be the average
        weighted, plain = (its.radii(field) for field in rules.fields(['large_radius_weighted', 'large_radius_unweighted'], [60]))
        self.assertEqual([round(one, 3) for one in weighted[:3]], [0.467, 0.382, 0.424])
        self.assertEqual({round(one, 3) for one in plain}, {0.424})

    def test_a_number_never_drawn_has_the_circle_of_one_drawn_once_and_its_true_count_is_nought(self):
        its = known(FOUR)
        small = its.radii(rules.fields(['small_radius_weighted'], [100])[0])
        self.assertEqual((its.times[26], its.times[0], small[26] == small[0] > 0), (0, 1, True))
        self.assertEqual(small[22], 2 * small[0])                            # 23 came twice

    def test_the_weights_are_times_drawn_over_times_expected_on_every_board(self):
        for game, boards in rules.BOARDS.items():
            earlier = pcf_fixtures.draws(game, 6301, 60)
            for board in boards:
                its = pcf_fixtures.before(board, game, earlier[board.name], 1600)
                counts = np.bincount(np.ravel(earlier[board.name]), minlength=board.numbers)
                self.assertEqual(its.times, counts.tolist())
                self.assertTrue(np.allclose(its.weights(), np.maximum(counts, 1) / (board.particles * 60 / board.numbers), rtol=1e-15))

    def test_a_forecast_needs_two_earlier_draws(self):
        with self.assertRaisesRegex(rules.Stopped, 'at least two earlier draws, and there are 1'):
            known(FOUR[:1])


if __name__ == '__main__':
    unittest.main()
