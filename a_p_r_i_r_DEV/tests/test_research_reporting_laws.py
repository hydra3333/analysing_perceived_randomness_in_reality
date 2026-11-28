"""Tests of slice S2 of the reporting work: the laws of fair draws and the tails of an observed total.

Each test is named for the rule it proves. Every tail is checked against an oracle that does not share the
code's way of working: exact fractions, whole-number coefficients of a polynomial power, or the full enumeration
of a small invented game. No file is read and no draw is used: the only inputs are the games' rules.
(doc/Predictive_Randomness_Reporting_Design_And_Specification_Amendment_A1_v0_5.md, RAT-74, A4, A5 and A15; the
code plan v0.2 section 4 with the reviewer's C01 and C02; the reviewer's S2-C01 and S2-C04 of its reading of
slice S2; R3 v0.5 sections 17.4, 17.5.1 and 17.11.)
"""
import itertools
import math
import unittest
from decimal import Decimal, getcontext
from fractions import Fraction as F
from unittest import mock

from evaluation import divisions
from reporting import fair_laws as fl

# An invented game with three prize divisions, made to hold every case of the MR1 bracket at once: weights that
# lie on no grid (1/9 and 1/3), a weight that lies exactly on every grid (1/4 is 2 bits), and two different
# profiles with exactly equal scores (one Division 1 win is two Division 3 wins: 1/9 = 1/3 x 1/3).
SMALL_GAME = fl.GameLaws('INVENTED', main=(F(1, 2), F(1, 3), F(1, 6)), powerball=F(1, 4),
                         division_chances=(F(1, 9), F(1, 4), F(1, 3)))
# An invented game in which the two barrels' variances are equal, so that different pairs of totals have exactly
# equal MR17.EQ scores: the inclusive boundary of A5.4 is then really met.
TIED_GAME = fl.GameLaws('TIED', main=(F(1, 2), F(1, 2)), powerball=F(1, 2), division_chances=(F(1, 2),))
# The most draws of the small game that are enumerated in full.
MOST_DRAWS = 6
# How closely a logarithm of a tail must agree with its exact oracle.
LOG_TOLERANCE = 1e-9


def power_law(one_draw, draws: int) -> list:
    """The exact law of a total over `draws` draws: the coefficients of the one-draw polynomial's power."""
    law = [F(1)]
    for _ in range(draws):
        after = [F(0)] * (len(law) + len(one_draw) - 1)
        for total, chance in enumerate(law):
            for step, one in enumerate(one_draw):
                after[total + step] += chance * one
        law = after
    return law


def whole_power(weights, draws: int) -> list:
    """The whole-number coefficients of a polynomial's power: with a game's main-match weights (which sum to
    C(N, 7)) the law of a total over `draws` draws is these over C(N, 7) to the power `draws` (R3 17.11)."""
    law = [1]
    for _ in range(draws):
        after = [0] * (len(law) + len(weights) - 1)
        for total, count in enumerate(law):
            for step, weight in enumerate(weights):
                after[total + step] += count * weight
        law = after
    return law


def exact_log(chance: F) -> float:
    """The natural logarithm of an exact fraction, however small."""
    return math.log(chance.numerator) - math.log(chance.denominator)


def binomial_law(draws: int, chance: F) -> list:
    """The exact chance of each count 0 .. draws."""
    return [math.comb(draws, count) * chance ** count * (1 - chance) ** (draws - count) for count in range(draws + 1)]


def profiles(draws: int, count_of_divisions: int):
    """Every division profile that can be seen in `draws` draws: tuples of wins that sum to at most `draws`."""
    return [wins for wins in itertools.product(range(draws + 1), repeat=count_of_divisions) if sum(wins) <= draws]


def profile_chance(draws: int, wins, laws) -> F:
    """The exact multinomial chance of a division profile."""
    ways, left = 1, draws
    for count in wins:
        ways *= math.comb(left, count)
        left -= count
    chance = F(ways) * laws.no_prize ** left
    for count, one in zip(wins, laws.division_chances):
        chance *= one ** count
    return chance


def rarity(wins, laws) -> F:
    """The product of the chances of the prizes won: a smaller product is a greater MR1 score, so two profiles'
    scores are compared exactly by comparing these, with no logarithm."""
    product = F(1)
    for count, one in zip(wins, laws.division_chances):
        product *= one ** count
    return product


def true_rarity_tails(draws: int, wins, laws) -> tuple:
    """(P_up, P_lo, the chance of other profiles with exactly the observed score), all exact."""
    observed = rarity(wins, laws)
    at_least = at_most = partners = F(0)
    for other in profiles(draws, len(laws.division_chances)):
        chance, score = profile_chance(draws, other, laws), rarity(other, laws)
        if score <= observed:
            at_least += chance
        if score >= observed:
            at_most += chance
        if score == observed and other != wins:
            partners += chance
    return at_least, at_most, partners


class TheGamesChances(unittest.TestCase):
    """The laws are made from the exact chances of evaluation/divisions.py and from nothing else."""

    def test_the_real_games_figures_are_those_of_r3(self):
        powerball, ozlotto = fl.laws_of_game('POWERBALL'), fl.laws_of_game('OZLOTTO')
        self.assertEqual((powerball.main_mean, powerball.main_variance), (F(7, 5), F(392, 425)))
        self.assertEqual((ozlotto.main_mean, ozlotto.main_variance), (F(49, 47), F(39200, 50807)))
        self.assertEqual((powerball.powerball, powerball.powerball_variance, ozlotto.powerball),
                         (F(1, 20), F(19, 400), None))
        # A5.4's constant: the ratio of the two variances, whose root is about 4.4066.
        self.assertEqual(powerball.main_variance / powerball.powerball_variance, F(6272, 323))
        self.assertEqual([round(bits, 3) for bits in powerball.division_bits],
                         [27.003, 22.755, 19.388, 15.140, 14.048, 10.196, 9.800, 7.552, 6.026])
        self.assertEqual([round(bits, 3) for bits in ozlotto.division_bits],
                         [25.906, 21.514, 17.890, 14.681, 12.135, 7.507, 6.148])
        self.assertAlmostEqual(powerball.expected_bits_a_draw, 0.153679, places=6)
        self.assertAlmostEqual(ozlotto.expected_bits_a_draw, 0.131326, places=6)
        self.assertEqual(powerball.division_set_chance((2, 3)), F(19, 134490400) + F(49, 33622600))
        self.assertEqual(1 - powerball.no_prize, F(611573, 26898080))

    def test_the_chances_come_from_the_divisions_module_and_are_written_nowhere_else(self):
        planted = {1: F(1, 3), 2: F(1, 5)}
        with mock.patch.object(divisions, 'division_probabilities', return_value=planted):
            self.assertEqual(fl.laws_of_game('OZLOTTO').division_chances, (F(1, 3), F(1, 5)))

    def test_chances_that_are_not_exact_or_do_not_sum_are_refused(self):
        for main, powerball, chances in (((0.5, 0.5), None, (F(1, 3),)), ((F(1, 2), F(1, 3)), None, (F(1, 3),)),
                                         ((F(1, 2), F(1, 2)), F(1), (F(1, 3),)), ((F(1, 2), F(1, 2)), None, ()),
                                         ((F(1, 2), F(1, 2)), None, (F(2, 3), F(1, 3)))):
            with self.assertRaises(fl.LawFault):
                fl.GameLaws('BAD', main=main, powerball=powerball, division_chances=chances)


class SigmaAndTheTwoTails(unittest.TestCase):
    """A5.1 and R3 17.5.1: inclusive tails, sigma from the logarithm of the tail, signed Z."""

    def test_no_division_9_win_in_291_draws_is_2_29_deficit_sigma(self):
        chance = fl.laws_of_game('POWERBALL').division_chances[8]
        request = fl.binomial_request(291, chance, 0)
        tails = fl.answer(fl.laws_of_game('POWERBALL'), [request])[request]
        self.assertEqual(tails.kind, fl.EXACT)
        self.assertAlmostEqual(math.exp(tails.log_lo_low), 0.0111058, places=7)
        self.assertEqual(tails.log_up_low, 0.0)                         # nought wins: P_up is exactly 1
        self.assertEqual(tails.excess_sigma_bounds, (0.0, 0.0))         # and so nought excess sigma (MRD-06)
        self.assertAlmostEqual(tails.deficit_sigma_bounds[0], 2.28673, places=5)
        self.assertAlmostEqual(tails.signed_z_bounds[0], -2.28673, places=5)
        self.assertEqual(tails.signed_z_bounds[0], tails.signed_z_bounds[1])
        self.assertEqual(tails.provisional_z, tails.signed_z_bounds[0])

    def test_sigma_is_nought_from_a_half_and_unbounded_for_a_bound_of_nought(self):
        self.assertEqual(fl.sigma_of(math.log(0.5)), 0.0)
        self.assertEqual(fl.sigma_of(0.0), 0.0)
        self.assertEqual(fl.sigma_of(-math.inf), math.inf)
        self.assertAlmostEqual(fl.sigma_of(math.log(0.158655253931457)), 1.0, places=9)
        self.assertAlmostEqual(fl.sigma_of(math.log(2.866515718791933e-07)), 5.0, places=9)
        self.assertAlmostEqual(fl.sigma_of(fl.LOG_REPORTING_LIMIT), 36.42, places=2)

    def test_sigma_comes_from_the_logarithm_so_a_tail_far_below_any_float_still_has_one(self):
        # A tail of exp(-100000) cannot be held as a number at all; one minus it would be exactly 1.
        self.assertAlmostEqual(fl.sigma_of(-100000.0), 447.19, places=1)

    def test_both_tails_include_the_observed_value_and_at_most_one_sigma_is_above_nought(self):
        chance, draws = F(1, 7), 30
        law = binomial_law(draws, chance)
        requests = [fl.binomial_request(draws, chance, count) for count in range(draws + 1)]
        answers = fl.answer(SMALL_GAME, requests)
        for request in requests:
            tails, count = answers[request], request[3]
            self.assertAlmostEqual(tails.log_up_low, exact_log(sum(law[count:])), delta=LOG_TOLERANCE)
            self.assertAlmostEqual(tails.log_lo_low, exact_log(sum(law[:count + 1])), delta=LOG_TOLERANCE)
            self.assertGreaterEqual(math.exp(tails.log_up_low) + math.exp(tails.log_lo_low), 1.0)
            excess, deficit = tails.excess_sigma_bounds[0], tails.deficit_sigma_bounds[0]
            self.assertFalse(excess > 0 and deficit > 0, f'both sigmas above nought at {count}')
            self.assertEqual(tails.signed_z_bounds[0], excess - deficit)


class BinomialTails(unittest.TestCase):
    """R3 17.11 and MRT-04; the reviewer's C02: binomial tails in logarithms hold at any size."""

    def test_they_agree_with_exact_fractions_for_every_count(self):
        for draws, chance in ((1, F(1, 20)), (29, F(51597, 3362260)), (60, F(1, 134490400)), (80, F(611573, 26898080)),
                              (45, F(19, 20))):
            law = binomial_law(draws, chance)
            at_least, at_most = fl.binomial_log_tails(draws, chance, fl.log_combinations(draws))
            for count in range(draws + 1):
                self.assertAlmostEqual(at_least[count], exact_log(sum(law[count:])), delta=LOG_TOLERANCE)
                self.assertAlmostEqual(at_most[count], exact_log(sum(law[:count + 1])), delta=LOG_TOLERANCE)

    def test_a_tail_below_1e_300_is_still_a_figure_at_5000_draws_and_a_chance_of_1e_9(self):
        draws, chance, count = 5000, F(1, 10 ** 9), 50
        numerators = [math.comb(draws, wins) * (chance.denominator - 1) ** (draws - wins)
                      for wins in range(count, draws + 1)]
        exact = math.log(sum(numerators)) - draws * math.log(chance.denominator)
        self.assertLess(exact, math.log(1e-300))
        request = fl.binomial_request(draws, chance, count)
        tails = fl.answer(SMALL_GAME, [request])[request]
        self.assertEqual(tails.kind, fl.EXACT)
        self.assertAlmostEqual(tails.log_up_low, exact, delta=1e-8)
        self.assertTrue(math.isfinite(tails.excess_sigma_bounds[0]) and tails.excess_sigma_bounds[0] > 37)
        self.assertAlmostEqual(tails.log_lo_low, 0.0, delta=LOG_TOLERANCE)

    def test_at_least_nought_and_at_most_all_are_exactly_certain(self):
        at_least, at_most = fl.binomial_log_tails(291, F(51597, 3362260), fl.log_combinations(291))
        self.assertEqual((at_least[0], at_most[291]), (0.0, 0.0))
        total = fl.TotalLaw('main hits', fl.laws_of_game('POWERBALL').main)
        for _ in range(30):
            total.advance()
        at_least, at_most = total.tails()
        self.assertEqual((at_least[0], at_most[-1]), (1.0, 1.0))

    def test_a_count_that_cannot_be_is_refused(self):
        for request in (fl.binomial_request(10, F(1, 3), 11), fl.binomial_request(10, F(1, 3), -1),
                        fl.binomial_request(0, F(1, 3), 0), fl.binomial_request(10, 0.3, 2),
                        fl.binomial_request(10, F(1), 2), (fl.BINOMIAL_REQUEST, 10)):
            with self.assertRaises(fl.LawFault):
                fl.answer(SMALL_GAME, [request])


class ConvolvedTotals(unittest.TestCase):
    """A5.2: MR7.MAIN is the n-th power of the one-draw hypergeometric law; MR17.SUM the same with the Powerball
    factor. The oracle is the exact power, in fractions (R3 17.11; MRT-19)."""

    def check_against_the_exact_power(self, laws, kind_of_request, one_draw, most_draws):
        """Both tails of every total, for 1 .. most_draws draws, against the exact power of the one-draw law."""
        requests = {}
        for draws in range(1, most_draws + 1):
            for total in range(draws * (len(one_draw) - 1) + 1):
                requests[kind_of_request(draws, total)] = (draws, total)
        answers = fl.answer(laws, requests)
        exact = {draws: power_law(one_draw, draws) for draws in range(1, most_draws + 1)}
        for request, (draws, total) in requests.items():
            tails = answers[request]
            self.assertEqual(tails.kind, fl.EXACT, request)
            self.assertAlmostEqual(tails.log_up_low, exact_log(sum(exact[draws][total:])), delta=LOG_TOLERANCE)
            self.assertAlmostEqual(tails.log_lo_low, exact_log(sum(exact[draws][:total + 1])), delta=LOG_TOLERANCE)

    def test_main_hits_agree_with_the_exact_power_in_both_games(self):
        for game_id in ('POWERBALL', 'OZLOTTO'):
            laws = fl.laws_of_game(game_id)
            self.check_against_the_exact_power(laws, fl.main_request, laws.main, most_draws=12)

    def test_main_plus_powerball_hits_is_the_main_law_times_095_plus_005_z(self):
        laws = fl.laws_of_game('POWERBALL')
        one_draw = power_law(list(laws.main), 1)
        with_powerball = [F(19, 20) * (one_draw[hits] if hits < 8 else 0) + F(1, 20) * (one_draw[hits - 1] if hits else 0)
                          for hits in range(9)]
        self.assertEqual(sum(with_powerball), 1)
        self.check_against_the_exact_power(laws, fl.sum_request, with_powerball, most_draws=10)

    def test_extreme_tails_are_right_down_to_the_reporting_limit_and_only_bounds_below_it(self):
        # The reviewer's C02: a law whose total is 1 may still be wrong in its far tail, so the far tail itself
        # is compared with the exact power, on both sides of the reporting limit.
        laws, draws = fl.laws_of_game('POWERBALL'), 60
        counts = whole_power(divisions.main_match_weights('POWERBALL'), draws)
        self.assertEqual(sum(counts), math.comb(35, 7) ** draws)
        requests = [fl.main_request(draws, total) for total in range(7 * draws + 1)]
        answers = fl.answer(laws, requests)
        figures = bounds = 0
        for request in requests:
            tails, total = answers[request], request[2]
            upper = exact_log(F(sum(counts[total:]), math.comb(35, 7) ** draws))
            if tails.log_up_low == -math.inf:
                # Stated as a bound: the true tail must lie inside the bound that is stated (S2-C04), and it
                # must indeed be at the limit or below it, rounding aside.
                self.assertEqual((tails.log_up_high, tails.kind), (fl.LOG_REPORTING_BOUND, fl.BOUND), total)
                self.assertLess(upper, tails.log_up_high, total)
                self.assertEqual(tails.excess_sigma_bounds[1], math.inf)
                self.assertAlmostEqual(tails.signed_z_bounds[0], 36.42, places=2)
                self.assertEqual(tails.provisional_z, tails.signed_z_bounds[0])    # the finite end, never a midpoint
                bounds += 1
            else:
                self.assertEqual((tails.log_up_low, tails.kind), (tails.log_up_high, fl.EXACT), total)
                self.assertAlmostEqual(tails.log_up_low, upper, delta=LOG_TOLERANCE)
                self.assertGreaterEqual(upper, fl.LOG_REPORTING_LIMIT - LOG_TOLERANCE, total)
                figures += 1
        self.assertGreater(bounds, 5, 'the test must reach below the reporting limit')
        self.assertGreater(figures, 250)
        smallest_figure = min(math.exp(answers[request].log_up_low) for request in requests
                              if answers[request].kind == fl.EXACT)
        self.assertLess(smallest_figure, 1e-280, 'figures must be shown right down to the limit')

    def test_a_tail_below_the_limit_is_never_given_as_nought(self):
        laws = fl.laws_of_game('POWERBALL')
        request = fl.main_request(449, 0)       # no main hit at all in 449 draws: about 1e-338
        tails = fl.answer(laws, [request])[request]
        self.assertEqual((tails.kind, tails.log_lo_low, tails.log_lo_high), (fl.BOUND, -math.inf, fl.LOG_REPORTING_BOUND))
        self.assertEqual(tails.signed_z_bounds[0], -math.inf)
        self.assertAlmostEqual(tails.signed_z_bounds[1], -36.42, places=2)
        self.assertLess(449 * exact_log(laws.main[0]), fl.LOG_REPORTING_LIMIT)

    def test_a_bound_allows_for_rounding_at_the_limit(self):
        # A tail that arithmetic gives as a hair under the limit may in truth be a hair over it. The bound that is
        # stated is the limit and one part in a million more, so the truth is inside it either way.
        low, high, is_figure = fl.bounds_of_value(fl.REPORTING_LIMIT * (1 - 1e-12))
        self.assertEqual((low, high, is_figure), (-math.inf, fl.LOG_REPORTING_BOUND, False))
        self.assertGreater(high, math.log(fl.REPORTING_LIMIT * (1 + 1e-9)))
        self.assertAlmostEqual(high, fl.LOG_REPORTING_LIMIT + 1e-6, delta=1e-11)
        self.assertEqual(fl.bounds_of_value(fl.REPORTING_LIMIT), (fl.LOG_REPORTING_LIMIT, fl.LOG_REPORTING_LIMIT, True))
        for value in (-1e-9, 1.1, math.nan):
            with self.assertRaises(fl.LawFault):
                fl.bounds_of_value(value)

    def test_every_hit_in_both_barrels_at_every_draw_is_one_in_134490400_to_the_power_n(self):
        # The far upper tail of MR17.SUM and of MR17.EQ has a closed form: all seven main numbers and the
        # Powerball at each of n draws. It is a figure down to the limit (35 draws) and a bound below it (36).
        laws = fl.laws_of_game('POWERBALL')
        for draws in (1, 2, 10, 35, 36):
            exact = -draws * math.log(134490400)
            whole_ticket, equal_say = fl.sum_request(draws, 8 * draws), fl.equal_say_request(draws, 7 * draws, draws)
            answers = fl.answer(laws, [whole_ticket, equal_say])
            for request in (whole_ticket, equal_say):
                tails = answers[request]
                self.assertAlmostEqual(tails.log_lo_low, 0.0, delta=1e-12, msg=str(request))        # "at most all": certain
                if draws <= 35:
                    self.assertEqual(tails.kind, fl.EXACT, request)
                    self.assertAlmostEqual(tails.log_up_low, exact, delta=LOG_TOLERANCE, msg=str(request))
                else:
                    self.assertLess(exact, fl.LOG_REPORTING_LIMIT)
                    self.assertEqual((tails.kind, tails.log_up_low, tails.log_up_high),
                                     (fl.BOUND, -math.inf, fl.LOG_REPORTING_BOUND), request)
        # And the far lower tail: no hit in either barrel at any draw.
        no_hit = 30 * (exact_log(laws.main[0]) + math.log(19 / 20))
        for request in (fl.sum_request(30, 0), fl.equal_say_request(30, 0, 0)):
            self.assertAlmostEqual(fl.answer(laws, [request])[request].log_lo_low, no_hit, delta=LOG_TOLERANCE)

    def test_a_law_that_has_lost_chance_is_refused(self):
        leaking = fl.TotalLaw('an invented total', [F(1, 2), F(499, 1000)])
        with self.assertRaises(fl.LawFault) as refused:
            for _ in range(3):
                leaking.advance()
        self.assertIn('not 1', str(refused.exception))

    def test_asking_for_all_draws_at_once_gives_what_asking_one_at_a_time_gives(self):
        laws = fl.laws_of_game('OZLOTTO')
        requests = [fl.main_request(draws, total) for draws, total in ((3, 2), (7, 9), (12, 20), (12, 0))]
        together = fl.answer(laws, requests + requests)
        self.assertEqual(len(together), 4)
        for request in requests:
            self.assertEqual(together[request], fl.answer(laws, [request])[request])

    def test_a_total_that_cannot_be_and_a_powerball_in_oz_lotto_are_refused(self):
        ozlotto = fl.laws_of_game('OZLOTTO')
        for laws, request in ((ozlotto, fl.main_request(5, 36)), (ozlotto, fl.main_request(0, 0)),
                              (ozlotto, fl.sum_request(5, 3)), (ozlotto, fl.equal_say_request(5, 3, 1)),
                              (SMALL_GAME, fl.equal_say_request(5, 3, 6)), (SMALL_GAME, ('MR99', 5, 3)),
                              (SMALL_GAME, 'MAIN')):
            with self.assertRaises(fl.LawFault):
                fl.answer(laws, [request])


class TheEqualSayTail(unittest.TestCase):
    """A5.4: MR17.EQ's exact tail, its boundary settled in whole numbers."""

    def test_the_least_whole_number_is_settled_without_rounding(self):
        ratio = F(6272, 323)
        self.assertEqual([fl.least_whole_at_least(step, ratio) for step in (-2, -1, 0, 1, 2)], [-8, -4, 0, 5, 9])
        self.assertEqual([fl.greatest_whole_at_most(step, ratio) for step in (-2, -1, 0, 1, 2)], [-9, -5, 0, 4, 8])
        for step in range(-500, 501):
            least, most = fl.least_whole_at_least(step, ratio), fl.greatest_whole_at_most(step, ratio)
            target = step * abs(step) * ratio.numerator

            def signed_square(x):
                """x compared with step * root is, in whole numbers, this compared with `target`."""
                return x * abs(x) * ratio.denominator

            self.assertTrue(signed_square(least) >= target > signed_square(least - 1), step)
            self.assertTrue(signed_square(most) <= target < signed_square(most + 1), step)
            self.assertEqual(most, least - (0 if step == 0 else 1), step)   # the root is never a whole number

    def test_a_boundary_met_exactly_is_included(self):
        ratio = F(9, 4)                                    # its root is exactly 1.5
        self.assertEqual((fl.least_whole_at_least(2, ratio), fl.greatest_whole_at_most(2, ratio)), (3, 3))
        self.assertEqual((fl.least_whole_at_least(-2, ratio), fl.greatest_whole_at_most(-2, ratio)), (-3, -3))
        self.assertEqual((fl.least_whole_at_least(1, ratio), fl.greatest_whole_at_most(1, ratio)), (2, 1))

    def check_against_enumeration(self, laws, most_draws):
        """Both tails of MR17.EQ for every pair of totals, against the exact joint law of the two barrels, the
        two scores compared in whole numbers."""
        ratio = laws.main_variance / laws.powerball_variance
        top = len(laws.main) - 1
        for draws in range(1, most_draws + 1):
            main, powerball = power_law(list(laws.main), draws), binomial_law(draws, laws.powerball)
            requests = [fl.equal_say_request(draws, m, b) for m in range(top * draws + 1) for b in range(draws + 1)]
            answers = fl.answer(laws, requests)
            for request in requests:
                _, _, m_observed, b_observed = request

                def side(m, b):
                    """The sign of E(m, b) - E(observed), exactly: (m - m_obs) root(var_B) + (b - b_obs)
                    root(var_M) compared with nought by signed squares."""
                    left, right = m - m_observed, b_observed - b       # left >= right * root(ratio)?
                    signed_left = left * abs(left) * ratio.denominator
                    signed_right = right * abs(right) * ratio.numerator
                    return (signed_left > signed_right) - (signed_left < signed_right)

                upper = sum(main[m] * powerball[b] for m in range(len(main)) for b in range(draws + 1)
                            if side(m, b) >= 0)
                lower = sum(main[m] * powerball[b] for m in range(len(main)) for b in range(draws + 1)
                            if side(m, b) <= 0)
                tails = answers[request]
                self.assertAlmostEqual(tails.log_up_low, exact_log(upper), delta=LOG_TOLERANCE, msg=str(request))
                self.assertAlmostEqual(tails.log_lo_low, exact_log(lower), delta=LOG_TOLERANCE, msg=str(request))

    def test_it_agrees_with_the_full_enumeration_of_a_small_game(self):
        self.check_against_enumeration(SMALL_GAME, most_draws=5)

    def test_it_agrees_with_enumeration_where_different_totals_tie_exactly(self):
        self.assertEqual(TIED_GAME.main_variance / TIED_GAME.powerball_variance, 1)
        self.check_against_enumeration(TIED_GAME, most_draws=6)
        # With equal variances E is M + B on a common scale, so (1, 0) and (0, 1) tie and each counts the other.
        tied = fl.answer(TIED_GAME, [fl.equal_say_request(1, 1, 0), fl.equal_say_request(1, 0, 1)])
        self.assertEqual(len({tails.log_up_low for tails in tied.values()}), 1)
        self.assertAlmostEqual(math.exp(next(iter(tied.values())).log_up_low), 0.75, places=12)

    def test_it_agrees_with_the_exact_power_for_powerball_itself(self):
        laws = fl.laws_of_game('POWERBALL')
        self.check_against_enumeration(laws, most_draws=3)


class TheRarityBracket(unittest.TestCase):
    """A5.3 with the reviewer's C01 and C02: MR1's two tails bounded on a grid, the bounds always holding."""

    def test_the_weights_are_rounded_the_right_way_proved_against_fifty_digits(self):
        getcontext().prec = 60
        for laws in (fl.laws_of_game('POWERBALL'), fl.laws_of_game('OZLOTTO'), SMALL_GAME):
            for chance in laws.division_chances:
                for steps in (1, 10, 1000, fl.MR1_STEPS_PER_BIT):
                    bits = -(Decimal(chance.numerator) / Decimal(chance.denominator)).ln() / Decimal(2).ln() * steps
                    down, up = fl.whole_bits_bounds(chance, steps)
                    if bits == bits.to_integral_value():
                        self.assertEqual((down, up), (int(bits), int(bits)))
                    else:
                        self.assertEqual((down, up), (math.floor(bits), math.floor(bits) + 1), (chance, steps))

    def test_a_weight_exactly_on_the_grid_is_not_widened(self):
        self.assertEqual(fl.whole_bits_bounds(F(1, 4), 10), (20, 20))
        self.assertEqual(fl.whole_bits_bounds(F(1, 2), 1), (1, 1))
        self.assertEqual(fl.whole_bits_bounds(F(1, 3), 1), (1, 2))

    def every_outcome(self, steps, one_at_a_time=False):
        """{(draws, wins): (Tails, exact P_up, exact P_lo, the chance of equal-score partners)} for every profile
        of the small game that can be seen in 1 .. MOST_DRAWS draws."""
        requests = {fl.rarity_request(draws, wins): (draws, wins) for draws in range(1, MOST_DRAWS + 1)
                    for wins in profiles(draws, 3)}
        if one_at_a_time:
            answers = {request: fl.answer(SMALL_GAME, [request], steps_per_bit=steps)[request] for request in requests}
        else:
            answers = fl.answer(SMALL_GAME, requests, steps_per_bit=steps)
        return {key: (answers[request],) + true_rarity_tails(key[0], key[1], SMALL_GAME)
                for request, key in requests.items()}

    def assert_inside(self, tails, upper: F, lower: F, where) -> None:
        """The exact tails lie inside the bounds: strictly for a bracket (its bounds are moved outward past any
        rounding), and to the last digits for a figure given as exact."""
        if tails.kind == fl.EXACT:
            self.assertAlmostEqual(tails.log_up_low, exact_log(upper), delta=1e-12, msg=str(where))
            self.assertAlmostEqual(tails.log_lo_low, exact_log(lower), delta=1e-12, msg=str(where))
            return
        self.assertLessEqual(math.exp(tails.log_up_low), float(upper), where)
        self.assertGreaterEqual(math.exp(tails.log_up_high), float(upper), where)
        self.assertLessEqual(math.exp(tails.log_lo_low), float(lower), where)
        self.assertGreaterEqual(math.exp(tails.log_lo_high), float(lower), where)

    def test_the_true_tails_lie_inside_the_bracket_for_every_outcome_at_every_grid(self):
        for steps in (1, 7, 100, fl.MR1_STEPS_PER_BIT):
            for (draws, wins), (tails, upper, lower, _) in self.every_outcome(steps).items():
                where = f'{steps} steps a bit, {wins} in {draws} draws'
                self.assert_inside(tails, upper, lower, where)
                low, high = tails.signed_z_bounds
                true_z = fl.sigma_of(exact_log(upper)) - fl.sigma_of(exact_log(lower))
                self.assertTrue(low <= true_z + 1e-9 and true_z - 1e-9 <= high, where)

    def test_a_profile_asked_alone_gets_the_figures_it_gets_among_all_the_others_to_the_last_bit(self):
        # The reviewer's S2-C01. Asked alone, a profile's arrays end at its own total and stop at its own n;
        # among the others they run on to the greatest total and the greatest n. The bounds must not differ.
        alone, together = self.every_outcome(100, one_at_a_time=True), self.every_outcome(100)
        for key, (tails, upper, lower, _) in alone.items():
            self.assert_inside(tails, upper, lower, key)
            self.assertEqual(tails, together[key][0], key)

    def test_the_tails_on_the_grid_are_worked_directly_and_lost_chance_is_refused(self):
        tails = fl.RarityTails('down', [2, 5], [0.25, 0.125], 0.625, length=4)
        tails.advance()
        # One draw: nought with chance 0.625, 2 steps with 0.25, 5 steps (beyond the array) with 0.125.
        self.assertEqual(list(tails.at_least), [1.0, 0.375, 0.375, 0.125])
        self.assertEqual(list(tails.at_most), [0.625, 0.625, 0.875, 0.875])
        tails.check()
        tails.advance()
        tails.check()
        # Two draws reach 3 steps with a prize of 5 steps at either draw, or with the prize of 2 steps at both.
        self.assertAlmostEqual(float(tails.at_least[3]), (1 - 0.875 ** 2) + 0.25 * 0.25, places=15)
        leaking = fl.RarityTails('up', [2, 5], [0.25, 0.125], 0.6, length=4)       # the chances sum to 0.975
        leaking.advance()
        with self.assertRaises(fl.LawFault) as refused:
            leaking.check()
        self.assertIn('rounded up', str(refused.exception))

    def test_the_own_chance_of_a_profile_is_its_exact_multinomial_chance(self):
        for laws, draws, wins in ((SMALL_GAME, 6, (1, 2, 1)), (fl.laws_of_game('POWERBALL'), 29, (0,) * 8 + (1,)),
                                  (fl.laws_of_game('POWERBALL'), 449, (0, 0, 0, 0, 0, 1, 0, 2, 5)),
                                  (fl.laws_of_game('OZLOTTO'), 236, (0, 0, 0, 0, 1, 0, 3))):
            self.assertEqual(fl.chance_of_profile(draws, wins, laws), float(profile_chance(draws, wins, laws)))
        self.assertEqual(fl.chance_of_profile(2000, (2000,) + (0,) * 8, fl.laws_of_game('POWERBALL')), 0.0)

    def test_a_track_without_a_prize_is_exact_and_is_not_counted_twice(self):
        for draws in (1, 6, 291):
            request = fl.rarity_request(draws, (0, 0, 0))
            tails = fl.answer(SMALL_GAME, [request])[request]
            self.assertEqual((tails.kind, tails.log_up_low, tails.log_up_high), (fl.EXACT, 0.0, 0.0))
            self.assertAlmostEqual(tails.log_lo_low, draws * exact_log(SMALL_GAME.no_prize), delta=1e-12)

    def test_a_profile_whose_total_lies_exactly_on_the_grid_does_not_have_its_own_chance_added(self):
        # Only Division 2 wins (2 bits each): l_obs equals u_obs although a prize was won, so the profile is
        # already inside both lower bounds (C01). Adding its chance again would put them above the truth.
        for draws, wins in ((3, (0, 1, 0)), (6, (0, 4, 0))):
            request = fl.rarity_request(draws, wins)
            tails = fl.answer(SMALL_GAME, [request], steps_per_bit=10)[request]
            upper, lower, _ = true_rarity_tails(draws, wins, SMALL_GAME)
            self.assertLessEqual(math.exp(tails.log_up_low), float(upper))
            self.assertLessEqual(math.exp(tails.log_lo_low), float(lower))

    def test_the_bracket_closes_as_the_grid_is_refined_but_stays_open_between_equal_scores(self):
        widths = {}
        for steps in (1, 10, 100, fl.MR1_STEPS_PER_BIT):
            outcomes = self.every_outcome(steps)
            widths[steps] = sum(math.exp(tails.log_up_high) - math.exp(tails.log_up_low)
                                for tails, _, _, _ in outcomes.values())
        self.assertGreater(widths[1], widths[10])
        self.assertGreater(widths[10], widths[100])
        # From there on only the equal-score pairs are open, and only the outward margin differs.
        self.assertAlmostEqual(widths[100], widths[fl.MR1_STEPS_PER_BIT], delta=1e-6)
        closed = still_open = open_in_z = 0
        for key, (tails, upper, lower, partners) in outcomes.items():
            if tails.kind == fl.EXACT:
                continue
            up_width = math.exp(tails.log_up_high) - math.exp(tails.log_up_low)
            lo_width = math.exp(tails.log_lo_high) - math.exp(tails.log_lo_low)
            if partners:
                # Two profiles with exactly equal scores: no grid can tell them apart, so the bracket stays at
                # least as wide as the partner's chance. It is shown as a bracket, never closed by force.
                self.assertGreaterEqual(up_width, float(partners) * (1 - 1e-9), key)
                self.assertGreaterEqual(lo_width, float(partners) * (1 - 1e-9), key)
                open_in_z += tails.signed_z_bounds[0] < tails.signed_z_bounds[1]
                still_open += 1
            else:
                self.assertLess(up_width, 1e-9 * float(upper) + 1e-12, key)
                self.assertLess(lo_width, 1e-9 * float(lower) + 1e-12, key)
                closed += 1
        self.assertGreater(still_open, 20)
        self.assertGreater(open_in_z, 10, 'where a tail is below a half the open bracket shows in Z as well')
        self.assertGreater(closed, 50)

    def test_a_bound_below_the_reporting_limit_is_nought_below_and_the_limit_above(self):
        tails = fl.bracket_tails(up_low=1e-300, up_high=1e-295, lo_low=0.5, lo_high=1.0)
        self.assertEqual((tails.log_up_low, tails.log_up_high, tails.kind), (-math.inf, fl.LOG_REPORTING_BOUND, fl.BRACKET))
        low, high = tails.signed_z_bounds
        self.assertEqual(high, math.inf)
        self.assertEqual(tails.provisional_z, low)          # one end unbounded: the finite end, labelled by the caller
        both_open = fl.Tails(-math.inf, 0.0, -math.inf, 0.0, fl.BRACKET)
        self.assertIsNone(both_open.provisional_z)          # neither end finite: no key at all
        with self.assertRaises(fl.LawFault):
            fl.bracket_tails(up_low=0.6, up_high=0.5, lo_low=0.5, lo_high=1.0)

    def test_a_boundary_outside_the_array_and_a_profile_that_cannot_be_are_refused(self):
        self.assertEqual(fl.rarity_array_length([3, 60, 12]), 61)
        with mock.patch.object(fl, 'rarity_array_length', return_value=4):     # planted: an array too short
            with self.assertRaises(fl.LawFault) as refused:
                fl.answer(SMALL_GAME, [fl.rarity_request(2, (1, 0, 0))], steps_per_bit=1)
        self.assertIn('outside the array', str(refused.exception))
        for request in (fl.rarity_request(2, (1, 1, 1)), fl.rarity_request(2, (1, 0)), fl.rarity_request(2, (-1, 0, 0)),
                        fl.rarity_request(0, (0, 0, 0)), (fl.RARITY_REQUEST, 2)):
            with self.assertRaises(fl.LawFault):
                fl.answer(SMALL_GAME, [request])

    def test_one_division_9_win_in_29_draws_at_the_production_grid_against_its_closed_form(self):
        # Division 9 is Powerball's least prize, so "at least this rarity" is "any prize at all", and "at most
        # this rarity" is "no prize, or exactly this one win". The own chance (0.23) is most of P_lo's lower
        # bound and a third of P_up's (C01; the reviewer's S2-C04).
        laws = fl.laws_of_game('POWERBALL')
        request = fl.rarity_request(29, (0,) * 8 + (1,))
        tails = fl.answer(laws, [request])[request]
        own = 29 * laws.division_chances[8] * laws.no_prize ** 28
        upper, lower = 1 - laws.no_prize ** 29, laws.no_prize ** 29 + own
        self.assertGreater(float(own), 0.23)
        self.assert_inside(tails, upper, lower, 'one Division 9 win in 29 draws')
        for low, high, exact in ((tails.log_up_low, tails.log_up_high, upper), (tails.log_lo_low, tails.log_lo_high, lower)):
            self.assertAlmostEqual(low, exact_log(exact), delta=1e-9)
            self.assertAlmostEqual(high, exact_log(exact), delta=1e-9)

    def test_five_division_9_wins_in_449_draws_at_the_production_grid_against_enumeration(self):
        # A history of the real length. Every profile at most as rare as five Division 9 wins is listed (there
        # are few: the total is about 30 bits) and its exact chance summed; P_up is the rest and the profile itself.
        laws = fl.laws_of_game('POWERBALL')
        draws, wins = 449, (0,) * 8 + (5,)
        observed = rarity(wins, laws)
        most = [0] * 9
        for division in range(9):
            while laws.division_chances[division] ** (most[division] + 1) >= observed:
                most[division] += 1
        no_rarer = [other for other in itertools.product(*(range(count + 1) for count in most))
                    if rarity(other, laws) >= observed]
        self.assertGreater(len(no_rarer), 20)
        self.assertEqual([other for other in no_rarer if rarity(other, laws) == observed], [wins])
        lower = sum(profile_chance(draws, other, laws) for other in no_rarer)
        own = profile_chance(draws, wins, laws)
        upper = 1 - lower + own
        self.assertGreater(own / lower, F(1, 10), 'the own chance must matter in this test')     # it is about a sixth
        request = fl.rarity_request(draws, wins)
        tails = fl.answer(laws, [request])[request]
        self.assert_inside(tails, upper, lower, 'five Division 9 wins in 449 draws')
        self.assertGreaterEqual(math.exp(tails.log_lo_low), float(own) * (1 - 1e-9))
        low, high = tails.signed_z_bounds
        self.assertLess(high - low, 0.005)
        self.assertAlmostEqual(low, fl.sigma_of(exact_log(upper)) - fl.sigma_of(exact_log(lower)), delta=0.005)

    def test_the_real_games_weights_and_a_real_sized_history_give_a_usable_bracket(self):
        # Powerball at a coarse grid (so that the test is quick): a track with a few small prizes in 60 draws.
        laws = fl.laws_of_game('POWERBALL')
        requests = [fl.rarity_request(60, (0, 0, 0, 0, 0, 0, 0, 1, 2)), fl.rarity_request(60, (0,) * 9),
                    fl.rarity_request(29, (0, 0, 0, 0, 0, 0, 0, 0, 1))]
        answers = fl.answer(laws, requests, steps_per_bit=100)
        with_prizes, without, one_win = (answers[request] for request in requests)
        self.assertEqual(with_prizes.kind, fl.BRACKET)
        low, high = with_prizes.signed_z_bounds
        self.assertTrue(0 < low <= high < low + 0.05, (low, high))
        self.assertAlmostEqual(without.log_lo_low, 60 * exact_log(laws.no_prize), delta=1e-12)
        # One Division 9 win in 29 draws: its own chance is large (the plan's example), and without it in the
        # lower bound the bracket would be useless. P_up is at least the chance of that one profile.
        own = 29 * laws.division_chances[8] * laws.no_prize ** 28
        self.assertGreaterEqual(math.exp(one_win.log_up_low), float(own) * (1 - 1e-9))
        self.assertLess(one_win.signed_z_bounds[1] - one_win.signed_z_bounds[0], 0.05)


class TheSameRequestTheSameAnswer(unittest.TestCase):
    """The reviewer's S2-C01 (RAT-74 A15 and 9.12): a track at a draw gets the same figures, to the last bit,
    whether its draw is worked alone, with the latest draws, or with every draw of the history."""

    def requests_of_a_history(self, laws, most_draws: int) -> dict:
        """{draws: the requests of four invented tracks at that draw}, for 1 .. most_draws draws: every kind of
        request the game has, with totals that grow as the draws do."""
        count = len(laws.division_chances)
        by_draws = {}
        for draws in range(1, most_draws + 1):
            asked = set()
            for track in range(4):
                main, prizes = (draws * (3 + track)) // 4, (draws + track) // 9
                wins = tuple(prizes if division == count - 1 - (track % 2) else (1 if division == 2 and draws > 40 + track
                                                                              else 0) for division in range(count))
                asked.add(fl.main_request(draws, main))
                asked.add(fl.rarity_request(draws, wins))
                asked.add(fl.binomial_request(draws, laws.division_chances[-1], wins[-1]))
                if laws.powerball is not None:
                    powerball = (draws + 3 * track) // 17
                    asked.add(fl.sum_request(draws, main + powerball))
                    asked.add(fl.equal_say_request(draws, main, powerball))
            by_draws[draws] = asked
        return by_draws

    def test_alone_with_the_latest_draws_and_with_every_draw(self):
        for laws, most_draws in ((fl.laws_of_game('POWERBALL'), 60), (fl.laws_of_game('OZLOTTO'), 50)):
            by_draws = self.requests_of_a_history(laws, most_draws)
            every = fl.answer(laws, set().union(*by_draws.values()), steps_per_bit=50)        # like ALL
            latest = fl.answer(laws, set().union(*(by_draws[draws] for draws in range(most_draws - 2, most_draws + 1))),
                               steps_per_bit=50)                                             # like LAST after a catch-up
            brackets = 0
            for draws in (7, 31, most_draws - 2, most_draws):
                alone = fl.answer(laws, by_draws[draws], steps_per_bit=50)                    # like DRAW n
                for request in by_draws[draws]:
                    self.assertEqual(alone[request], every[request], request)
                    if draws >= most_draws - 2:
                        self.assertEqual(latest[request], every[request], request)
                    one = fl.answer(laws, [request], steps_per_bit=50)[request]               # the one request alone
                    self.assertEqual(one, every[request], request)
                    brackets += every[request].kind == fl.BRACKET
            self.assertGreater(brackets, 5, 'the test must hold MR1 brackets, where the answer once depended on the rest')


if __name__ == '__main__':
    unittest.main()
