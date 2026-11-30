"""Tests of phase 3's slice P3-S1: MR12, the information gain of a track's main-barrel hits.

Each test is named for the rule it proves. The tails are checked against full enumeration of short histories,
which shares nothing with the code's way of working; the constants against R3's printed figures; MR1 against its
own answers as they were before P3-S1, to the last bit. No file is read and no draw is used: the only inputs are
the games' rules and invented tracks. (doc/Predictive_Randomness_Reporting_Phase_3_Amendment_v0_2.md, RAT-105,
sections 3 and 5, with the reviewer's qualifications 1 to 4; R3 v0.5 section 17.6, MR12.)
"""
import itertools
import math
import unittest
from fractions import Fraction as F

from reporting import fair_laws as fl
from reporting import measures as ms
from reporting import ranking_reports as rr
from reporting import shading
from reporting import track_table as tt
from test_research_reporting_measures import a_row, measured_table, simple_runs, wins_of

POWERBALL, OZLOTTO = fl.laws_of_game('POWERBALL'), fl.laws_of_game('OZLOTTO')
# MR1's answers to four requests before P3-S1 generalised its machinery, as the exact bits of their four bounds'
# logarithms (float.hex): P3-S1 must leave them the same to the last bit (the reviewer's qualification 3).
MR1_BEFORE = {
    ('POWERBALL', 87, (0, 0, 0, 0, 0, 0, 0, 0, 1)): ('-0x1.2982a164258e4p-3', '-0x1.2982a1641e127p-3',
                                                     '-0x1.23c0a136d1c2cp+0', '-0x1.23c0a136d0d3ep+0'),
    ('POWERBALL', 87, (0, 0, 0, 0, 0, 0, 0, 0, 2)): ('-0x1.0c442064b3d46p-1', '-0x1.0c442064b1f6bp-1',
                                                     '-0x1.4298952f5ad04p-1', '-0x1.4298952f58f19p-1'),
    ('OZLOTTO', 87, (0, 0, 0, 0, 0, 0, 1)): ('-0x1.88b1ba8a7dd85p-3', '-0x1.88b1ba8a77bd6p-3',
                                             '-0x1.de43e1aa2abcap-1', '-0x1.de43e1aa29343p-1'),
    ('OZLOTTO', 87, (0, 0, 0, 0, 0, 1, 0)): ('-0x1.ff190fd71a7e6p-2', '-0x1.ff190fd7176efp-2',
                                             '-0x1.79d4e8bf5c288p-1', '-0x1.79d4e8bf5aa00p-1')}
# The most draws enumerated in full, and the grids the enumeration is checked at (coarse, the production one).
MOST_DRAWS = 4
GRIDS = (10, fl.MR12_STEPS_PER_BIT)


def exact_tails_by_listing(laws, draws: int) -> dict:
    """{hit counts (m = 1 to 7): (P_up, P_lo)} for every profile of `draws` draws, exact, found by listing every
    sequence of hit counts: the oracle. Totals equal in exact arithmetic are compared by their whole profiles."""
    chance_of, total_of = {}, {}
    for sequence in itertools.product(range(8), repeat=draws):
        counts = tuple(sequence.count(hits) for hits in range(1, 8))
        chance_of[counts] = chance_of.get(counts, F(0)) + math.prod(laws.main[hits] for hits in sequence)
        total_of[counts] = sum(count * bits for count, bits in zip(counts, laws.main_hit_bits[1:]))
    tails = {}
    for counts, total in total_of.items():
        tails[counts] = (sum(chance for other, chance in chance_of.items() if total_of[other] >= total - 1e-9),
                         sum(chance for other, chance in chance_of.items() if total_of[other] <= total + 1e-9))
    return tails


def holds(tails, up: F, low: F) -> bool:
    """Whether a Tails's bounds enclose the two exact tails (a part in a million million allowed for the final
    rounding of a float)."""
    slack = 1e-12
    return (math.exp(tails.log_up_low) <= float(up) * (1 + slack) and float(up) <= math.exp(tails.log_up_high) * (1 + slack)
            and math.exp(tails.log_lo_low) <= float(low) * (1 + slack) and float(low) <= math.exp(tails.log_lo_high) * (1 + slack))


def with_counts(row, counts):
    """A row with these counts of draws by main hits (0 to 7), its main hits made to agree."""
    return tt.TrackRow(**dict(vars(row), main_hit_counts=tuple(counts),
                              main_hits=sum(hits * count for hits, count in enumerate(counts)),
                              **simple_runs(counts, row.endpoint_draw)))


class TheWeightsAndConstants(unittest.TestCase):
    """R3 17.6, MR12: u = -log2 P0(M >= m); the fair mean and spread a draw."""

    def test_the_fair_mean_and_spread_a_draw_are_r3s_in_both_games(self):
        for laws, mean, spread in ((POWERBALL, 0.911756, 1.138676), (OZLOTTO, 0.879151, 1.143974)):
            self.assertAlmostEqual(laws.expected_main_bits_a_draw, mean, places=6)
            self.assertAlmostEqual(laws.main_bits_spread, spread, places=6)

    def test_the_weights_are_the_bits_of_at_least_that_many_hits(self):
        for laws, barrel in ((POWERBALL, 35), (OZLOTTO, 47)):
            for hits in range(8):
                at_least = sum(F(math.comb(7, m) * math.comb(barrel - 7, 7 - m), math.comb(barrel, 7)) for m in range(hits, 8))
                self.assertEqual(laws.main_at_least[hits], at_least)
                self.assertAlmostEqual(laws.main_hit_bits[hits], -math.log2(at_least), places=12)
        self.assertEqual(POWERBALL.main_hit_bits[0], 0.0)
        self.assertAlmostEqual(POWERBALL.main_hit_bits[7], 22.68, places=2)       # R3: "7 matches is about 22.7 bits"
        self.assertAlmostEqual(POWERBALL.main_hit_bits[3], 3.002, places=3)


class TheBracket(unittest.TestCase):
    """RAT-105 3.2: an exact law, bracketed through MR1's machinery; masses and cumulative chances kept apart."""

    def test_the_exact_tails_lie_inside_the_bracket_for_every_profile_of_short_histories_in_both_games(self):
        for laws in (POWERBALL, OZLOTTO):
            for draws in range(1, MOST_DRAWS + 1):
                exact = exact_tails_by_listing(laws, draws)
                for grid in GRIDS:
                    answers = fl.answer(laws, [fl.information_request(draws, counts) for counts in exact],
                                        information_steps_per_bit=grid)
                    for counts, (up, low) in exact.items():
                        tails = answers[fl.information_request(draws, counts)]
                        self.assertTrue(holds(tails, up, low), (laws.game_id, draws, grid, counts))
                        self.assertIn(tails.kind, (fl.BRACKET, fl.EXACT))

    def test_masses_and_cumulative_chances_swapped_would_be_caught(self):
        # The fault qualification 3 guards against. The outcomes given the chances of AT LEAST m hits: chance is
        # made, and the walk refuses it. The weights made from the masses of EXACTLY m: the oracle refuses the
        # answers, some exact tail falling outside its bracket.
        exact = exact_tails_by_listing(POWERBALL, 3)
        requests = [fl.information_request(3, counts) for counts in exact]
        with self.assertRaisesRegex(fl.LawFault, 'MR12 tails .* chance was lost or made'):
            fl.answer_bit_totals('POWERBALL', 'MR12', requests, POWERBALL.main_at_least[1:], POWERBALL.main_at_least[1:],
                                 POWERBALL.main[0], fl.MR12_STEPS_PER_BIT, {})
        answers = {}
        fl.answer_bit_totals('POWERBALL', 'MR12', requests, POWERBALL.main[1:], POWERBALL.main[1:], POWERBALL.main[0],
                             fl.MR12_STEPS_PER_BIT, answers)
        self.assertFalse(all(holds(answers[fl.information_request(3, counts)], up, low)
                             for counts, (up, low) in exact.items()))

    def test_a_track_with_no_main_hit_is_exact(self):
        request = fl.information_request(20, (0,) * 7)
        tails = fl.answer(OZLOTTO, [request])[request]
        self.assertEqual(tails.kind, fl.EXACT)
        self.assertEqual(tails.log_up_low, 0.0)
        self.assertAlmostEqual(tails.log_lo_low, 20 * math.log(float(OZLOTTO.main[0])), places=12)

    def test_the_own_profiles_chance_is_its_multinomial_of_the_masses(self):
        counts = (2, 1, 0, 0, 0, 0, 0)
        expected = math.comb(5, 2) * math.comb(3, 1) * POWERBALL.main[1] ** 2 * POWERBALL.main[2] * POWERBALL.main[0] ** 2
        self.assertEqual(fl.chance_of_counts(5, counts, POWERBALL.main[1:], POWERBALL.main[0]), float(expected))

    def test_mr1s_answers_are_the_same_to_the_last_bit_as_before_p3_s1(self):
        for (game_id, draws, wins), bits in MR1_BEFORE.items():
            laws = fl.laws_of_game(game_id)
            request = fl.rarity_request(draws, wins)
            tails = fl.answer(laws, [request])[request]
            self.assertEqual((tails.log_up_low.hex(), tails.log_up_high.hex(), tails.log_lo_low.hex(),
                              tails.log_lo_high.hex()), bits, request)

    def test_a_request_gets_the_same_answer_alone_and_among_every_other_to_the_last_bit(self):
        for laws in (POWERBALL, OZLOTTO):
            every = {fl.information_request(draws, (draws // 3, draws // 6, draws // 15, 0, 0, 0, 0))
                     for draws in range(1, 61)}
            every |= {fl.information_request(60, (10, 8, 6, 3, 1, 0, 0))}
            together = fl.answer(laws, every)
            for request in sorted(every)[::7]:
                self.assertEqual(fl.answer(laws, [request])[request], together[request], request)

    def test_a_profile_that_cannot_be_is_refused_with_its_measure_named(self):
        for counts in ((5, 0, 0, 0, 0, 0, 0), (1, 0, 0), (-1, 0, 0, 0, 0, 0, 0)):
            with self.assertRaisesRegex(fl.LawFault, 'MR12'):
                fl.answer(POWERBALL, [fl.information_request(4, counts)])

    def test_mr12s_grid_is_its_own_and_leaves_mr1s_alone(self):
        # A coarser MR12 grid widens MR12's bracket and changes nothing of MR1's: each measure walks its own grid.
        information = fl.information_request(40, (14, 12, 5, 2, 1, 0, 0))
        rarity = fl.rarity_request(40, (0, 0, 0, 0, 0, 0, 0, 1, 2))
        fine = fl.answer(POWERBALL, [information, rarity])
        coarse = fl.answer(POWERBALL, [information, rarity], information_steps_per_bit=20)
        self.assertEqual(coarse[rarity], fine[rarity])
        width = lambda tails: tails.signed_z_bounds[1] - tails.signed_z_bounds[0]
        self.assertGreater(width(coarse[information]), 5 * width(fine[information]))
        self.assertEqual(fl.MR12_STEPS_PER_BIT, 1000)
        self.assertEqual(fl.MR1_STEPS_PER_BIT, 10000)

    def test_the_production_grid_keeps_a_bracket_narrow_at_a_real_length(self):
        # The benchmark's target (RAT-105 3.2): the two ends of Z within 0.05. A target, not a guarantee; here at a
        # length near the real Oz Lotto history, a profile well above luck.
        request = fl.information_request(236, (90, 60, 25, 6, 1, 0, 0))
        low, high = fl.answer(OZLOTTO, [request])[request].signed_z_bounds
        self.assertGreater(low, 2.0)
        self.assertLess(high - low, 0.05)


class TheMeasure(unittest.TestCase):
    """RAT-105 3.3 and 5: MR12 in the registry, a row's figures, the sort and the words."""

    def test_mr12_is_one_test_of_the_main_barrel_alone_with_one_sort_by_z_on_by_default(self):
        for laws in (POWERBALL, OZLOTTO):
            identities = [measure.identity for measure in ms.measures_of(laws)]
            self.assertIn('MR12', identities)
            self.assertFalse([identity for identity in identities if identity.startswith('MR12.')])
            sorts = [sort for sort in ms.sorts_of(laws) if sort.measure == 'MR12']
            self.assertEqual([(sort.identity, sort.kind, sort.default_on) for sort in sorts], [('MR12.Z', ms.BY_Z, True)])
            self.assertEqual(sorts[0].file_title, 'main_hit_information_against_luck')

    def test_a_tracks_figure_is_its_bits_against_luck_and_equal_counts_give_equal_figures(self):
        counts = (6, 14, 12, 5, 2, 1, 0, 0)
        first = with_counts(a_row('E_901/A', tt.TOP, 40, 0, 3, wins_of(9, d9=1)), counts)
        second = with_counts(a_row('E_902/B', tt.WORST, 40, 0, 1, wins_of(9)), counts)
        found = measured_table(POWERBALL, [first, second])
        figure = found[0].figures['MR12']
        bits = 14 * POWERBALL.main_hit_bits[1] + 12 * POWERBALL.main_hit_bits[2] + 5 * POWERBALL.main_hit_bits[3] \
            + 2 * POWERBALL.main_hit_bits[4] + POWERBALL.main_hit_bits[5]
        self.assertAlmostEqual(figure.observed, bits, places=12)
        self.assertAlmostEqual(figure.expected, 40 * 0.911756, places=4)
        self.assertEqual(figure.request, fl.information_request(40, counts[1:]))
        self.assertEqual(figure, found[1].figures['MR12'], 'the same counts: the same figure, to the last bit')
        self.assertIn(figure.tails.kind, (fl.BRACKET, fl.EXACT))

    def test_the_text_report_gives_bits_the_bracket_and_a_worked_example(self):
        from test_research_reporting_reports import table_of
        rows = [with_counts(a_row('E_901/A', tt.TOP, 40, 0, 3, wins_of(9, d9=1)), (4, 10, 14, 8, 3, 1, 0, 0)),
                with_counts(a_row('E_901/A', tt.WORST, 40, 0, 1, wins_of(9)), (12, 18, 8, 2, 0, 0, 0, 0))]
        table = table_of(POWERBALL, rows)
        sort = next(sort for sort in ms.sorts_of(POWERBALL) if sort.identity == 'MR12.Z')
        text = ' '.join(rr.text_report(table, sort, [sort]).split())
        self.assertIn('MR12.Z: main-hit information against luck', text)
        self.assertIn('Worked example: E_901/A TOP', text)
        self.assertIn('its reference is a bracket of two exact bounds', text)
        self.assertIn('luck\'s spread here is about', text)
        words = {column.name: column.words for column in rr.column_definitions(POWERBALL)}
        self.assertIn('for MR12 those of its main hits', words['MR12.observed'])
        self.assertIn('MR1 and MR12: an exact law', words['MR12.kind'])

    def test_its_direction_has_words_and_it_is_shaded_as_mr1s_bracket(self):
        self.assertEqual(shading.direction_words('MR12', 2.1, 2.2), 'more surprising main hits than luck gives')
        self.assertEqual(shading.direction_words('MR12', -2.2, -2.1), 'less surprising main hits than luck gives')
        self.assertIn('MR12', rr.OBSERVED_NOT_WHOLE)


if __name__ == '__main__':
    unittest.main()
