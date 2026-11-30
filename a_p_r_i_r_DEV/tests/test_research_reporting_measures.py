"""Tests of slice S2 of the reporting work: the registry of measures and sorts, each track's figures, the ranks,
the yardsticks, and the track table through a draw.

Each test is named for the rule it proves. The measures are worked by hand, from exact fractions, on small
invented tracks of both games and both readouts; the track table is checked on invented records made by hand
(so that every case of the grid tag can be planted exactly) and on invented trees that the real research job
has filled. All on invented draws; no test lets the real updater run.
(doc/Predictive_Randomness_Reporting_Design_And_Specification_Amendment_A1_v0_5.md, RAT-74, A3 to A7 and A15;
the code plan v0.2 sections 4 and 5 with the reviewer's C02; the reviewer's S2-C01 to S2-C03 of its reading of
slice S2; R3 v0.5 section 17.6.)
"""
import dataclasses
import math
import unittest
from fractions import Fraction as F
from pathlib import Path
from types import SimpleNamespace

from scipy.stats import norm

import research_fixtures as fx
import test_research_reporting_laws as oracle
from evaluation import divisions
from reporting import fair_laws as fl
from reporting import measures as ms
from reporting import report_inputs
from reporting import track_table as tt
from research import code_identity, method_flags
from research.game_state import TargetFacts
from research.method_flags import MethodStatus

POWERBALL, OZLOTTO = fl.laws_of_game('POWERBALL'), fl.laws_of_game('OZLOTTO')
# The sorts with a text file by default: phase 1's sixteen (RAT-74 A4), MR16.M3.Z (RAT-92 section 2.6), MR12.Z and
# MR8.Z (RAT-105, P3-5) for Powerball; Oz Lotto has those that need no Powerball barrel.
DEFAULT_TEXT_POWERBALL = ['MR0', 'MR1.RAW', 'MR1.Z', 'MR1-T', 'MR4.ANY.Z', 'MR4.C.3.Z', 'MR4.X.3.Z', 'MR4.B.2-3.Z',
                          'MR7.MAIN.RATE', 'MR7.MAIN.RAW', 'MR7.MAIN.Z', 'MR16.M3.Z', 'MR12.Z', 'MR8.Z', 'MR7.PB.RATE',
                          'MR7.PB.RAW', 'MR7.PB.Z', 'MR17.SUM.Z', 'MR17.EQ.Z']
DEFAULT_TEXT_OZLOTTO = DEFAULT_TEXT_POWERBALL[:14]


def a_row(identity: str, readout: str, scored: int, main_hits: int, powerball_hits, wins, **other) -> tt.TrackRow:
    """A track's row made by hand: `scored` draws, these hits and these division wins; nothing missing."""
    spread = (divmod(main_hits, scored) if scored else (0, 0))  # hits as even as they can be: whole draws
    counts = [0] * 8
    if scored:
        counts[min(spread[0], 7)] += scored - spread[1]
        if spread[1]:
            counts[min(spread[0] + 1, 7)] += spread[1]
    fields = dict(identity=identity, readout=readout, endpoint_draw=1200, first_target_draw=1200 - scored + 1,
                  expected_count=scored, scored_count=scored, first_scored_draw=1200 - scored + 1 if scored else None,
                  last_scored_draw=1200 if scored else None, missing_by_reason=(), grid_tag=tt.GRID_AS_DECLARED,
                  retired_from_draw=None, retired_reason=None, main_hits=main_hits,
                  powerball_hits=powerball_hits, division_wins=tuple(wins), last_main_hits=(), made_before_count=0,
                  made_after_count=scored, prevailing_from_draw=None, main_hit_counts=tuple(counts))
    fields.update(simple_runs(counts, 1200))
    fields.update(other)
    return tt.TrackRow(**fields)


def simple_runs(counts, last_draw: int) -> dict:
    """MR8's row fields for a track made by hand with these counts of draws by main hits: one stretch of all its
    scored draws, and a longest run of 1 ending at the last draw if any draw had 3 or more main hits, else 0. A test
    of MR8 itself gives its own runs."""
    scored, good = sum(counts), sum(counts[3:])
    return dict(stretch_lengths=(scored,) if scored else (), longest_run=1 if good else 0,
                longest_run_last_draw=last_draw if good else None)


def wins_of(count_of_divisions: int, **won) -> tuple:
    """A division profile, for example wins_of(9, d8=1, d9=2) is (0, 0, 0, 0, 0, 0, 0, 1, 2)."""
    return tuple(won.get(f'd{number}', 0) for number in range(1, count_of_divisions + 1))


def measured_table(laws, rows) -> list:
    """The rows measured, the laws asked once for all of them."""
    return ms.measure_rows(laws, rows, fl.answer(laws, ms.requests_of(laws, rows)))


def exact_signed_z(upper: F, lower: F) -> float:
    """The signed Z of two exact tails."""
    return fl.sigma_of(oracle.exact_log(upper)) - fl.sigma_of(oracle.exact_log(lower))


def binomial_tails(draws: int, chance: F, count: int) -> tuple:
    """(P(X >= count), P(X <= count)), exact."""
    law = oracle.binomial_law(draws, chance)
    return sum(law[count:]), sum(law[:count + 1])


def total_tails(weights, draws: int, total: int) -> tuple:
    """(P(total >= observed), P(total <= observed)) of a total whose one-draw law has these whole-number weights."""
    counts = oracle.whole_power(weights, draws)
    return F(sum(counts[total:]), sum(counts)), F(sum(counts[:total + 1]), sum(counts))


class TheRegistry(unittest.TestCase):
    """A4 and A7: the measures, the sorts, and what counts as one test."""

    def test_a_powerball_track_has_28_distinct_tests_and_an_oz_lotto_track_21(self):
        # Phase 1's 23 and 16, MR16's three events that are tests of their own (RAT-92 section 7), MR12 and MR8
        # (RAT-105 section 5).
        self.assertEqual((ms.distinct_tests(POWERBALL), ms.distinct_tests(OZLOTTO)), (28, 21))
        # MR4 has 2D distinct events: D exact, D cumulative, less the one both name, plus the owner's band.
        self.assertEqual((len(ms.division_events(POWERBALL)), len(ms.division_events(OZLOTTO))), (18, 14))
        self.assertEqual([m.identity for m in ms.measures_of(POWERBALL) if not m.tested], ['MR0', 'MR1-T'])
        self.assertEqual({m.unit for laws in (POWERBALL, OZLOTTO) for m in ms.measures_of(laws)}, {ms.TRACK})

    def test_the_count_of_tests_does_not_depend_on_which_sorts_are_switched_on(self):
        for laws, count in ((POWERBALL, 28), (OZLOTTO, 21)):
            sorts = ms.sorts_of(laws)
            tested = {m.identity for m in ms.measures_of(laws) if m.tested}
            self.assertEqual({s.measure for s in sorts if s.measure in tested}, tested)    # every test has a sort
            switched_on = {s.measure for s in sorts if s.default_on and s.measure in tested}
            self.assertLess(len(switched_on), count)        # counting the sorts switched on would give fewer
            self.assertEqual(ms.distinct_tests(laws), count)

    def test_identical_events_are_one_test_under_both_their_names(self):
        for laws, last in ((POWERBALL, 9), (OZLOTTO, 7)):
            self.assertEqual(ms.canonical_measure(laws, 'MR4.X.1'), 'MR4.C.1')
            self.assertEqual(ms.canonical_measure(laws, f'MR4.C.{last}'), 'MR4.ANY')
            self.assertEqual(ms.canonical_measure(laws, 'MR4.X.3'), 'MR4.X.3')
            identities = [m.identity for m in ms.measures_of(laws)]
            self.assertEqual(len(identities), len(set(identities)))
            self.assertNotIn('MR4.X.1', identities)
            self.assertNotIn(f'MR4.C.{last}', identities)
            chances = [chance for _, _, chance in ms.event_chances(laws)]
            self.assertEqual(len(chances), len(set(chances)), 'two events of one chance would be one test twice')
        with self.assertRaises(KeyError):
            ms.canonical_measure(OZLOTTO, 'MR7.PB')

    def test_several_sorts_of_one_measure_are_one_test(self):
        by_measure = {}
        for sort in ms.sorts_of(POWERBALL):
            by_measure.setdefault(sort.measure, []).append(sort.identity)
        self.assertEqual(by_measure['MR7.MAIN'], ['MR7.MAIN.RATE', 'MR7.MAIN.RAW', 'MR7.MAIN.Z'])
        self.assertEqual(by_measure['MR1'], ['MR1.RAW', 'MR1.Z'])
        self.assertEqual(by_measure['MR4.ANY'], ['MR4.ANY.RATE', 'MR4.ANY.Z'])
        self.assertEqual(by_measure['MR17.EQ'], ['MR17.EQ.RAW', 'MR17.EQ.Z'])

    def test_nineteen_sorts_have_a_text_file_by_default_for_powerball_and_fourteen_for_oz_lotto(self):
        self.assertEqual([s.identity for s in ms.sorts_of(POWERBALL) if s.default_on], DEFAULT_TEXT_POWERBALL)
        self.assertEqual([s.identity for s in ms.sorts_of(OZLOTTO) if s.default_on], DEFAULT_TEXT_OZLOTTO)
        self.assertEqual((len(ms.sorts_of(POWERBALL)), len(ms.sorts_of(OZLOTTO))), (38, 27))
        self.assertFalse([s.identity for s in ms.sorts_of(OZLOTTO) if 'PB' in s.identity or 'MR17' in s.identity])

    def test_every_sort_has_a_title_and_a_file_name_of_plain_lower_case(self):
        for laws in (POWERBALL, OZLOTTO):
            sorts = ms.sorts_of(laws)
            self.assertEqual(len({s.identity for s in sorts}), len(sorts))
            self.assertEqual(len({s.file_title for s in sorts}), len(sorts))
            for sort in sorts:
                self.assertTrue(sort.title and sort.file_title.replace('_', '').isalnum(), sort)
                self.assertEqual(sort.file_title, sort.file_title.lower())
            for measure in ms.measures_of(laws):
                self.assertTrue(measure.title and measure.meaning.isascii() and len(measure.meaning) > 40, measure)
        titles = {s.identity: s.file_title for s in ms.sorts_of(POWERBALL)}
        self.assertEqual(titles['MR7.MAIN.Z'], 'main_hits_against_luck')        # the design's own example (A8.1)


class EveryMeasureByHand(unittest.TestCase):
    """A4 and R3 17.6: each measure of a small invented track, worked from exact fractions."""

    def test_a_powerball_top_track(self):
        row = a_row('E_901/A', tt.TOP, 40, 62, 3, wins_of(9, d8=1, d9=2))
        found = measured_table(POWERBALL, [row])[0]
        p8, p9 = F(28665, 5379616), F(51597, 3362260)
        # MR1: one Division 8 prize and two Division 9 prizes, in bits; fair draws expect 0.153679 a draw.
        bits = -math.log2(p8) - 2 * math.log2(p9)
        self.assertAlmostEqual(bits, 7.552 + 2 * 6.026, places=2)
        self.assertAlmostEqual(found.values['MR1.bits'], bits, places=12)
        self.assertAlmostEqual(found.values['MR1.bits_a_draw'], bits / 40, places=12)
        self.assertAlmostEqual(found.figures['MR1'].expected, 40 * 0.153679, places=4)
        self.assertEqual(found.figures['MR1'].tails.kind, fl.BRACKET)
        # MR1-T and MR0: no win in the three top divisions; the best division won is 8.
        self.assertEqual(found.values['MR1-T'], 0)
        self.assertEqual(found.values['MR0.best_division'], 8)
        at_least_once = 1 - (1 - POWERBALL.division_set_chance(range(1, 9))) ** 40
        self.assertAlmostEqual(found.values['MR0.side_reference'].log_up_low, oracle.exact_log(at_least_once), delta=1e-9)
        # MR4: each event's count, luck's expectation and exact binomial tails.
        for identity, numbers, count in (('MR4.ANY', range(1, 10), 3), ('MR4.X.9', (9,), 2), ('MR4.X.8', (8,), 1),
                                         ('MR4.C.8', range(1, 9), 1), ('MR4.B.2-3', (2, 3), 0), ('MR4.C.1', (1,), 0)):
            chance = sum(divisions.division_probabilities('POWERBALL')[number] for number in numbers)
            figure = found.figures[identity]
            self.assertEqual((figure.observed, figure.expected), (count, 40 * chance), identity)
            upper, lower = binomial_tails(40, chance, count)
            self.assertAlmostEqual(figure.tails.signed_z_bounds[0], exact_signed_z(upper, lower), places=8, msg=identity)
        self.assertEqual(found.figures['MR4.ANY'].expected, 40 * F(611573, 26898080))
        # MR7: 62 main hits where luck expects 40 x 7/5 = 56; 3 Powerball hits where luck expects 40/20 = 2.
        main, powerball = found.figures['MR7.MAIN'], found.figures['MR7.PB']
        self.assertEqual((main.observed, main.expected, main.excess), (62, 56, 6))
        upper, lower = total_tails(divisions.main_match_weights('POWERBALL'), 40, 62)
        self.assertAlmostEqual(main.tails.signed_z_bounds[0], exact_signed_z(upper, lower), places=8)
        self.assertGreater(main.tails.signed_z_bounds[0], 0.9)
        self.assertEqual((powerball.observed, powerball.expected), (3, 2))
        self.assertAlmostEqual(powerball.tails.signed_z_bounds[0], exact_signed_z(*binomial_tails(40, F(1, 20), 3)), places=8)
        # MR17.SUM: 65 hits of the whole ticket where luck expects 58; its one-draw law is the main law times
        # (19 + z) / 20.
        whole = found.figures['MR17.SUM']
        self.assertEqual((whole.observed, whole.expected), (65, 58))
        weights = divisions.main_match_weights('POWERBALL')
        with_powerball = [19 * (weights[h] if h < 8 else 0) + (weights[h - 1] if h else 0) for h in range(9)]
        self.assertAlmostEqual(whole.tails.signed_z_bounds[0], exact_signed_z(*total_tails(with_powerball, 40, 65)), places=8)
        # MR17.EQ: E = 6 / sqrt(40 x 392/425) + 1 / sqrt(40 x 0.0475) = 0.98780 + 0.72548.
        self.assertAlmostEqual(found.values['MR17.EQ.main_part'], 6 / math.sqrt(40 * 392 / 425), places=12)
        self.assertAlmostEqual(found.values['MR17.EQ.powerball_part'], 1 / math.sqrt(40 * 0.0475), places=12)
        self.assertAlmostEqual(found.figures['MR17.EQ'].observed, 0.98780 + 0.72548, places=4)
        self.assertEqual(found.figures['MR17.EQ'].expected, 0.0)
        request = fl.equal_say_request(40, 62, 3)
        self.assertEqual(found.figures['MR17.EQ'].tails, fl.answer(POWERBALL, [request])[request])
        self.assertEqual(len(found.figures), 28)

    def test_an_oz_lotto_worst_track(self):
        row = a_row('E_901/A', tt.WORST, 35, 30, None, wins_of(7, d6=1))
        found = measured_table(OZLOTTO, [row])[0]
        self.assertEqual(len(found.figures), 21)
        self.assertFalse([name for name in list(found.figures) + list(found.values) if 'PB' in name or 'MR17' in name])
        main = found.figures['MR7.MAIN']
        self.assertEqual((main.observed, main.expected), (30, 35 * F(49, 47)))
        upper, lower = total_tails(divisions.main_match_weights('OZLOTTO'), 35, 30)
        self.assertAlmostEqual(main.tails.signed_z_bounds[0], exact_signed_z(upper, lower), places=8)
        self.assertLess(main.tails.signed_z_bounds[0], 0)          # fewer hits than luck: a deficit, kept signed
        p6 = F(345800, 62891499)
        self.assertAlmostEqual(found.values['MR1.bits'], 7.507, places=3)
        for identity, chance, count in (('MR4.X.6', p6, 1), ('MR4.ANY', F(416512, 20963833), 1), ('MR4.X.7', None, 0),
                                        ('MR4.C.6', None, 1), ('MR4.C.5', None, 0)):
            figure = found.figures[identity]
            self.assertEqual(figure.observed, count, identity)
            if chance is not None:
                self.assertEqual(figure.expected, 35 * chance)
                self.assertAlmostEqual(figure.tails.signed_z_bounds[0], exact_signed_z(*binomial_tails(35, chance, count)),
                                       places=8)
        self.assertEqual(found.values['MR0.best_division'], 6)

    def test_the_owners_top_division_score_is_090_007_and_003_of_the_top_three_a_draw(self):
        for laws, count in ((POWERBALL, 9), (OZLOTTO, 7)):
            for readout in tt.READOUTS:
                row = a_row('E_901/A', readout, 50, 70, 2 if count == 9 else None, wins_of(count, d1=1, d2=2, d3=3, d7=4))
                found = measured_table(laws, [row])[0]
                self.assertEqual(found.values['MR1-T'], (F(90, 100) * 1 + F(7, 100) * 2 + F(3, 100) * 3) / 50)
                self.assertEqual(found.values['MR0.best_division'], 1)
                self.assertEqual(found.figures['MR4.B.2-3'].observed, 5)
                self.assertEqual(found.figures['MR4.C.3'].observed, 6)
                self.assertEqual(found.figures['MR4.ANY'].observed, 10)

    def test_a_track_with_no_prize_has_no_best_division_and_a_deficit_that_grows_with_its_draws(self):
        short, long = measured_table(POWERBALL, [a_row('E_901/A', tt.TOP, 25, 35, 1, wins_of(9)),
                                                 a_row('E_901/B', tt.TOP, 291, 400, 14, wins_of(9))])
        self.assertIsNone(short.values['MR0.best_division'])
        self.assertIsNone(short.values['MR0.side_reference'])
        self.assertEqual(short.figures['MR4.X.9'].tails.signed_z_bounds[0], 0.0)      # P_lo is above a half at 25 draws
        self.assertAlmostEqual(long.figures['MR4.X.9'].tails.signed_z_bounds[0], -2.28673, places=5)    # R3's example
        self.assertEqual(long.figures['MR1'].tails.kind, fl.EXACT)
        self.assertLess(long.figures['MR1'].tails.signed_z_bounds[0], -2.5)

    def test_a_track_with_no_scored_draw_has_no_figure_and_asks_nothing(self):
        row = a_row('E_901/A', tt.TOP, 0, 0, 0, wins_of(9))
        self.assertEqual(ms.requests_of_row(POWERBALL, row), {})
        found = ms.measure_row(POWERBALL, row, {})
        self.assertEqual((found.figures, found.values), ({}, {}))


class EverySortAndItsRanks(unittest.TestCase):
    """A6: competition ranks; a shared rank only for a true tie; the undefined listed last."""

    def table(self):
        """Seven invented Powerball tracks: two with exactly the same figures, two with the same main hits but
        not the same Powerball hits, a shorter history, and one with no scored draw."""
        prizes = wins_of(9, d8=1, d9=2)
        rows = [a_row('E_901/A', tt.TOP, 40, 62, 3, prizes), a_row('E_901/A', tt.WORST, 40, 50, 1, wins_of(9, d9=1)),
                a_row('E_901/B', tt.TOP, 40, 62, 3, prizes), a_row('E_901/B', tt.WORST, 40, 50, 4, wins_of(9)),
                a_row('E_902/C', tt.TOP, 25, 40, 0, wins_of(9)), a_row('E_902/C', tt.WORST, 0, 0, 0, wins_of(9)),
                a_row('E_903/D', tt.TOP, 25, 35, 1, wins_of(9, d9=1))]
        return rows, measured_table(POWERBALL, rows)

    def ranks_of(self, identity_of_sort: str) -> list:
        """[(row index, rank)] of one sort of the table, in listing order."""
        _, measured = self.table()
        sort = next(s for s in ms.sorts_of(POWERBALL) if s.identity == identity_of_sort)
        return [(placing.row_index, placing.rank) for placing in ms.rank(sort, measured)]

    def test_rates_rank_1_2_2_4_and_the_undefined_is_listed_last_unranked(self):
        # Main hits a draw above luck: C TOP 40/25 - 1.4 = 0.2; A TOP and B TOP 0.15; D TOP 0; A, B WORST -0.15.
        self.assertEqual(self.ranks_of('MR7.MAIN.RATE'), [(4, 1), (0, 2), (2, 2), (6, 4), (1, 5), (3, 5), (5, None)])

    def test_totals_order_differently_from_rates(self):
        # Main hits in total above luck: A TOP and B TOP +6; C TOP +5; D TOP 0; A WORST and B WORST -6.
        self.assertEqual(self.ranks_of('MR7.MAIN.RAW'), [(0, 1), (2, 1), (4, 3), (6, 4), (1, 5), (3, 5), (5, None)])

    def test_inside_a_shared_rank_lines_keep_method_order_with_top_before_worst(self):
        # MR1-T is nought for every track: one true tie of the six that have a scored draw.
        self.assertEqual(self.ranks_of('MR1-T'), [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (6, 1), (5, None)])

    def test_nought_wins_is_not_a_forced_tie_the_secondary_key_decides(self):
        # No track has a Division 1 win, and every signed Z is nought. The secondary key, wins less luck's
        # expectation, is greater (less below nought) for the 25-draw tracks, which share it; so do the others.
        self.assertEqual(self.ranks_of('MR4.C.1.Z'), [(4, 1), (6, 1), (0, 3), (1, 3), (2, 3), (3, 3), (5, None)])
        _, measured = self.table()
        self.assertEqual({found.figures['MR4.C.1'].tails.signed_z_bounds for found in measured if found.figures},
                         {(0.0, 0.0)})

    def test_the_division_profile_orders_best_division_first_then_by_bits_a_draw(self):
        # A TOP and B TOP hold a Division 8 win; D TOP and A WORST one Division 9 win each, D over fewer draws
        # (more bits a draw); B WORST and C TOP nothing at all.
        self.assertEqual(self.ranks_of('MR0'), [(0, 1), (2, 1), (6, 3), (1, 4), (3, 5), (4, 5), (5, None)])

    def test_z_sorts_are_ordered_by_the_unrounded_signed_z(self):
        _, measured = self.table()
        for sort in ms.sorts_of(POWERBALL):
            if sort.kind != ms.BY_Z or sort.measure == 'MR1':
                continue
            placings = [p for p in ms.rank(sort, measured) if p.rank is not None]
            keys = [(measured[p.row_index].figures[sort.measure].tails.signed_z_bounds[0],
                     measured[p.row_index].figures[sort.measure].excess) for p in placings]
            self.assertEqual(keys, sorted(keys, reverse=True), sort.identity)
            for (first, second), (key, next_key) in zip(zip(placings, placings[1:]), zip(keys, keys[1:])):
                self.assertEqual(first.rank == second.rank, key == next_key, sort.identity)
            self.assertEqual([p.tags for p in placings], [()] * 6, sort.identity)

    def test_a_bracket_shares_a_rank_only_with_the_same_draws_and_the_same_profile(self):
        _, measured = self.table()
        sort = next(s for s in ms.sorts_of(POWERBALL) if s.identity == 'MR1.Z')
        placings = {p.row_index: p for p in ms.rank(sort, measured)}
        self.assertEqual(placings[0].rank, placings[2].rank)           # A TOP and B TOP: the same request
        self.assertEqual((placings[0].rank, placings[0].tags), (1, ()))
        # A WORST and D TOP have the same profile over different draws: different laws, different places.
        self.assertNotEqual(placings[1].rank, placings[6].rank)
        # Without a prize the figure is exact: 25 draws give nought, 40 draws a small deficit.
        self.assertLess(placings[4].rank, placings[3].rank)
        self.assertIsNone(placings[5].rank)

    def test_rates_that_are_equal_in_exact_arithmetic_share_a_rank(self):
        # The reviewer's S2-C02: 3 Division 9 wins in 29 draws and 9 in 87 are the same wins a draw. Summed as
        # floats and then divided they come to 0.6233793408774334 and 0.6233793408774333 bits a draw.
        weight = POWERBALL.division_bits[8]
        self.assertNotEqual(math.fsum([3 * weight]) / 29, math.fsum([9 * weight]) / 87)        # the fault, as it was
        rows = [a_row('E_901/A', tt.TOP, 29, 40, 1, wins_of(9, d9=3)), a_row('E_901/B', tt.TOP, 87, 120, 4, wins_of(9, d9=9)),
                a_row('E_901/C', tt.TOP, 87, 120, 4, wins_of(9, d9=8))]
        measured = measured_table(POWERBALL, rows)
        self.assertEqual(measured[0].values['MR1.bits_a_draw'], measured[1].values['MR1.bits_a_draw'])
        self.assertEqual(measured[0].values['MR1.win_rates'], measured[1].values['MR1.win_rates'])
        sort = next(s for s in ms.sorts_of(POWERBALL) if s.identity == 'MR1.RAW')
        self.assertEqual([(p.row_index, p.rank) for p in ms.rank(sort, measured)], [(0, 1), (1, 1), (2, 3)])
        # MR0 orders by the division wins first, so 9 wins stand above 3; no tolerance is used anywhere.
        by_divisions = next(s for s in ms.sorts_of(POWERBALL) if s.identity == 'MR0')
        self.assertEqual([(p.row_index, p.rank) for p in ms.rank(by_divisions, measured)], [(1, 1), (2, 2), (0, 3)])

    def test_equal_say_scores_that_are_equal_in_exact_arithmetic_share_a_rank(self):
        # 20 draws with 29 main hits and 2 Powerball hits, and 980 draws with 1379 and 56: each excess is seven
        # times as great over forty-nine times the draws, so both parts of E are equal. Worked in floats from the
        # excess and the root they came to 1.2588070094138202 and 1.25880700941382.
        rows = [a_row('E_901/A', tt.TOP, 20, 29, 2, wins_of(9)), a_row('E_901/B', tt.TOP, 980, 1379, 56, wins_of(9)),
                a_row('E_901/C', tt.TOP, 980, 1379, 55, wins_of(9))]
        measured = measured_table(POWERBALL, rows)
        self.assertEqual(measured[0].values['MR17.EQ.exact_parts'], measured[1].values['MR17.EQ.exact_parts'])
        self.assertEqual(measured[0].figures['MR17.EQ'].observed, measured[1].figures['MR17.EQ'].observed)
        self.assertAlmostEqual(measured[0].figures['MR17.EQ'].observed, 1.25880700941382, places=12)
        sort = next(s for s in ms.sorts_of(POWERBALL) if s.identity == 'MR17.EQ.RAW')
        self.assertEqual([(p.row_index, p.rank) for p in ms.rank(sort, measured)], [(0, 1), (1, 1), (2, 3)])
        # Their signed Z is not shared: the laws of 20 and of 980 draws are not the same law.
        by_z = next(s for s in ms.sorts_of(POWERBALL) if s.identity == 'MR17.EQ.Z')
        self.assertEqual(sorted(p.rank for p in ms.rank(by_z, measured)), [1, 2, 3])

    def test_every_sort_ranks_every_track_once(self):
        rows, measured = self.table()
        every = ms.rank_all(POWERBALL, measured)
        self.assertEqual(list(every), [s.identity for s in ms.sorts_of(POWERBALL)])
        for identity, placings in every.items():
            self.assertEqual(sorted(p.row_index for p in placings), list(range(len(rows))), identity)
            self.assertEqual([p.row_index for p in placings if p.rank is None], [5], identity)
            ranks = [p.rank for p in placings if p.rank is not None]
            self.assertEqual(ranks, sorted(ranks), identity)
            self.assertEqual(ranks[0], 1, identity)


def tails_with_z(low: float, high: float, kind: str) -> fl.Tails:
    """Tails whose signed Z runs from `low` to `high` (both at or above nought, or math.inf for `high`)."""
    log_up_low = -math.inf if high == math.inf else float(norm.logsf(high))
    return fl.Tails(log_up_low, float(norm.logsf(low)), 0.0, 0.0, kind)


def fabricated(*figures) -> list:
    """Measured rows that hold only an MR1 figure each, made from (low, high, kind, request, excess)."""
    return [ms.Measured(row=a_row(f'E_90{index}/X', tt.TOP, 40, 56, 2, wins_of(9)), values={},
                        figures={'MR1': ms.Figure('MR1', excess, 0.0, tails_with_z(low, high, kind), request)})
            for index, (low, high, kind, request, excess) in enumerate(figures)]


class BracketsAndBoundsInAList(unittest.TestCase):
    """A5.3 and the reviewer's C02: a bracket or a bound is never an exact key or a falsely resolved order."""

    SORT = next(s for s in ms.sorts_of(POWERBALL) if s.identity == 'MR1.Z')

    def placings(self, *figures) -> list:
        """[(row index, rank, tags)] of the MR1.Z sort of fabricated figures, in listing order."""
        return [(p.row_index, p.rank, p.tags) for p in ms.rank(self.SORT, fabricated(*figures))]

    def test_overlapping_brackets_are_tagged_however_far_apart_in_the_list(self):
        found = self.placings((1.00, 1.30, fl.BRACKET, ('a',), 1.0),     # midpoint 1.15
                              (1.20, 1.20, fl.EXACT, ('b',), 1.0),
                              (1.10, 1.12, fl.BRACKET, ('c',), 1.0),     # midpoint 1.11
                              (0.20, 0.30, fl.BRACKET, ('d',), 1.0),
                              (1.29, 2.00, fl.BRACKET, ('e',), 1.0))     # midpoint 1.645
        unresolved = (ms.ORDER_NOT_RESOLVED,)
        # e is first and overlaps a, which is third: not neighbours, both tagged. The exact b lies inside a's
        # bracket, so its place against a is not resolved either. d overlaps nothing.
        self.assertEqual(found, [(4, 1, unresolved), (1, 2, unresolved), (0, 3, unresolved), (2, 4, unresolved),
                                 (3, 5, ())])

    def test_equal_provisional_keys_are_not_a_tie(self):
        found = self.placings((1.00, 1.20, fl.BRACKET, ('a',), 1.0), (1.05, 1.15, fl.BRACKET, ('b',), 2.0))
        # Both midpoints are 1.10; b's secondary key is the greater. Two ranks, both tagged.
        self.assertEqual(found, [(1, 1, (ms.ORDER_NOT_RESOLVED,)), (0, 2, (ms.ORDER_NOT_RESOLVED,))])

    def test_distinct_tracks_with_equal_keys_stand_in_the_order_of_the_list_and_a_true_tie_stands_together(self):
        # The reviewer's S2-C02: the first track's request sorts last as text; its place must not come from that.
        unresolved = (ms.ORDER_NOT_RESOLVED,)
        found = self.placings((1.00, 1.20, fl.BRACKET, ('zz',), 1.0), (1.00, 1.20, fl.BRACKET, ('aa',), 1.0),
                              (1.00, 1.20, fl.BRACKET, ('mm',), 1.0))
        self.assertEqual(found, [(0, 1, unresolved), (1, 2, unresolved), (2, 3, unresolved)])
        # The first and the third are one request: a true tie, standing together where the first stands.
        found = self.placings((1.00, 1.20, fl.BRACKET, ('zz',), 1.0), (1.00, 1.20, fl.BRACKET, ('aa',), 1.0),
                              (1.00, 1.20, fl.BRACKET, ('zz',), 1.0))
        self.assertEqual(found, [(0, 1, unresolved), (2, 1, unresolved), (1, 3, unresolved)])

    def test_the_same_request_is_a_true_tie_and_needs_no_tag(self):
        found = self.placings((1.00, 1.20, fl.BRACKET, ('same',), 1.0), (0.10, 0.20, fl.BRACKET, ('other',), 1.0),
                              (1.00, 1.20, fl.BRACKET, ('same',), 1.0))
        self.assertEqual(found, [(0, 1, ()), (2, 1, ()), (1, 3, ())])

    def test_a_bound_below_the_reporting_limit_is_placed_by_its_finite_end_and_never_resolved_against_another(self):
        limit = fl.sigma_of(fl.LOG_REPORTING_LIMIT)
        found = self.placings((limit, math.inf, fl.BOUND, ('a',), 300.0), (2.0, 2.0, fl.EXACT, ('b',), 5.0),
                              (limit, math.inf, fl.BOUND, ('c',), 250.0))
        both = (ms.ORDER_NOT_RESOLVED, ms.PROVISIONAL_KEY)
        self.assertEqual(found, [(0, 1, both), (2, 2, both), (1, 3, ())])

    def test_a_bracket_with_neither_end_finite_is_not_ranked_at_all(self):
        rows = fabricated((1.0, 1.0, fl.EXACT, ('a',), 1.0), (1.0, 1.0, fl.EXACT, ('b',), 1.0),
                          (1.0, 1.0, fl.EXACT, ('c',), 1.0), (2.0, 2.0, fl.EXACT, ('d',), 1.0))
        for index, request in ((0, ('a',)), (2, ('c',))):
            open_both_ways = ms.Figure('MR1', 0.0, 0.0, fl.Tails(-math.inf, 0.0, -math.inf, 0.0, fl.BRACKET), request)
            rows[index] = ms.Measured(row=rows[index].row, figures={'MR1': open_both_ways}, values={})
        # Two of them: neither has a rank, so no order between them, or against the ranked tracks, is implied;
        # they are listed after the ranked tracks, in the order given, each tagged.
        self.assertEqual([(p.row_index, p.rank, p.tags) for p in ms.rank(self.SORT, rows)],
                         [(3, 1, ()), (1, 2, ()), (0, None, (ms.ORDER_NOT_RESOLVED,)),
                          (2, None, (ms.ORDER_NOT_RESOLVED,))])

    def test_a_signed_z_of_exactly_nought_is_an_ordinary_value(self):
        nought = fl.Tails(0.0, 0.0, 0.0, 0.0, fl.EXACT)
        below = fl.Tails(0.0, 0.0, float(norm.logsf(1.0)), float(norm.logsf(1.0)), fl.EXACT)
        rows = fabricated((1.0, 1.0, fl.EXACT, ('a',), 1.0), (1.0, 1.0, fl.EXACT, ('b',), 1.0),
                          (1.0, 1.0, fl.EXACT, ('c',), 1.0))
        rows[0] = ms.Measured(rows[0].row, {'MR1': ms.Figure('MR1', 0.0, 0.0, below, ('a',))}, {})
        rows[1] = ms.Measured(rows[1].row, {'MR1': ms.Figure('MR1', 0.0, 0.0, nought, ('b',))}, {})
        self.assertEqual([(p.row_index, p.rank) for p in ms.rank(self.SORT, rows)], [(2, 1), (1, 2), (0, 3)])


class TheYardsticks(unittest.TestCase):
    """A7: reference lines worked out from what is in scope; no figure is fixed in the code."""

    def test_the_lines_for_eighty_tracks_are_those_of_the_design(self):
        lines = ms.yardsticks(tracks_in_list=80, tests_in_game=23 * 80)      # phase 1's count; the arithmetic
        self.assertEqual({name: round(z, 2) for name, z in lines.items()},
                         {'illustrative': 2.38, 'list_one_end': 3.23, 'list_both_ends': 3.42, 'game_both_ends': 4.20})
        self.assertEqual(round(ms.yardsticks(80, 16 * 80)['game_both_ends'], 2), 4.11)
        # Independently: the share over N tests is the normal deviate of 0.05 / N; the typical greatest is the
        # deviate at which N independent tests all fall below with chance a half.
        self.assertAlmostEqual(ms.sigma_for_share(160), float(norm.isf(0.05 / 160)), places=9)
        self.assertAlmostEqual(ms.typical_greatest_of(80), float(norm.ppf(0.5 ** (1 / 80))), places=9)

    def test_they_count_the_tracks_and_tests_actually_in_scope(self):
        rows = [a_row('E_901/A', tt.TOP, 40, 62, 3, wins_of(9)), a_row('E_901/A', tt.WORST, 40, 50, 1, wins_of(9)),
                a_row('E_902/C', tt.TOP, 0, 0, 0, wins_of(9))]
        # The track with no scored draw has no test; the one method with scores has the method table's ten.
        self.assertEqual(ms.tests_in_scope(POWERBALL, rows), 28 * 2 + 10 * 1)
        self.assertNotEqual(ms.yardsticks(2, 46)['list_one_end'], ms.yardsticks(80, 46)['list_one_end'])
        self.assertEqual(ms.yardsticks(0, 0), {'illustrative': None, 'list_one_end': None, 'list_both_ends': None,
                                               'game_both_ends': None})


# ---------------------------------------------------------------- the track table, on records made by hand

def a_state(identity: str, first_target: int, lines: dict, retired_from=None, reason=None, eligible_from=None,
            game_id: str = 'POWERBALL'):
    """One method's records made by hand, in the form the research job keeps them.

    lines: {draw: ('scored', top main hits, worst main hits, top Powerball, worst Powerball, top division, worst
    division, made after the result), or ('no forecast', reason), or ('not scored',)}; a draw left out has no
    line at all.
    """
    targets, scores = {}, {}
    for draw, line in lines.items():
        scored = line[0] == 'scored'
        targets[draw] = TargetFacts(status='NO_FORECAST' if line[0] == 'no forecast' else 'FORECAST',
                                    reason=line[1] if line[0] == 'no forecast' else None, content_digest='', sets=None,
                                    view_digest='', result_on_file=bool(line[7]) if scored else True, rerun=None,
                                    role='DEV')
        if scored:
            scores[draw] = {'target': draw, 'matches': {'MAIN': {'top': line[1], 'worst': line[2]}},
                            'divisions': {'top': line[5], 'worst': line[6]}}
            if game_id == 'POWERBALL':
                scores[draw]['matches']['POWERBALL'] = {'top': line[3], 'worst': line[4]}
    return SimpleNamespace(variant=SimpleNamespace(identity=identity), first_target=first_target, targets=targets,
                           score_contents=scores,
                           status=MethodStatus(withdrawn_from=retired_from, withdrawn_reason=reason,
                                               eligible_from=eligible_from))


def some_records(states, last_draw: int, game_id: str = 'POWERBALL'):
    """A game's records made by hand."""
    return SimpleNamespace(game_id=game_id, results=SimpleNamespace(last_draw=last_draw), workable=list(states))


def plain(top: int = 1, worst: int = 2, after: bool = True) -> tuple:
    """A scored line with these main hits, no Powerball hit and no prize."""
    return 'scored', top, worst, 0, 0, 0, 0, after


class TheTrackTableByHand(unittest.TestCase):
    """A3: each track on its own scored draws, read relative to the requested draw; the grid tag; LOW_N."""

    def test_hits_prizes_and_draws_are_counted_for_each_readout(self):
        lines = {1150: ('scored', 2, 0, 1, 0, 9, 0, True), 1151: ('scored', 3, 1, 0, 0, 0, 0, True),
                 1152: ('scored', 0, 4, 0, 1, 0, 6, False), 1153: ('scored', 2, 1, 1, 0, 9, 0, True)}
        table = tt.TrackTable(some_records([a_state('E_901/A', 1150, lines, eligible_from=1152)], 1153))
        top, worst = table.through(1153)
        self.assertEqual((top.identity, top.readout, worst.readout), ('E_901/A', tt.TOP, tt.WORST))
        self.assertEqual((top.main_hits, top.powerball_hits, top.division_wins), (7, 2, wins_of(9, d9=2)))
        self.assertEqual((worst.main_hits, worst.powerball_hits, worst.division_wins), (6, 1, wins_of(9, d6=1)))
        self.assertEqual((top.prizes, worst.prizes), (2, 1))
        for row in (top, worst):
            self.assertEqual((row.expected_count, row.scored_count, row.missing_count), (4, 4, 0))
            self.assertEqual((row.first_scored_draw, row.last_scored_draw, row.endpoint_draw), (1150, 1153, 1153))
            self.assertEqual((row.made_before_count, row.made_after_count, row.prevailing_from_draw), (1, 3, 1152))
            self.assertEqual((row.grid_tag, row.missing_by_reason, row.tags),
                             (tt.GRID_AS_DECLARED, (), ('LOW_N', tt.GRID_AS_DECLARED)))
        self.assertEqual((top.last_main_hits, worst.last_main_hits), ((2, 3, 0, 2), (0, 1, 4, 1)))

    def test_everything_is_read_relative_to_the_requested_draw(self):
        lines = {draw: plain(top=draw % 3, worst=draw % 2) for draw in range(1150, 1171)}
        whole = tt.TrackTable(some_records([a_state('E_901/A', 1150, lines), a_state('E_901/B', 1165, lines)], 1170))
        for draw in (1150, 1158, 1164, 1165, 1170):
            cut = {target: line for target, line in lines.items() if target <= draw}
            alone = tt.TrackTable(some_records([a_state('E_901/A', 1150, cut), a_state('E_901/B', 1165, cut)], draw))
            self.assertEqual(whole.through(draw), alone.through(draw), draw)
        # A track is in the table only if it has a target at or before the draw.
        early = tt.TrackTable(some_records([a_state('E_901/A', 1150, lines), a_state('E_901/B', 1165, lines)], 1170))
        self.assertEqual([row.identity for row in early.through(1164)], ['E_901/A', 'E_901/A'])
        self.assertEqual([row.identity for row in early.through(1165)], ['E_901/A', 'E_901/A', 'E_901/B', 'E_901/B'])

    def test_too_little_history_answered_inside_the_declared_grid_is_missing_and_selection_unverified(self):
        # The reviewer's S2-C03. The declared grid already begins at the first draw with enough history, so a
        # "too little history" inside it is not explained by the declaration, and nothing in the records shows
        # that it did not depend on the outcomes: it is counted and tagged, and the scored figures are kept.
        lines = {1150: ('no forecast', 'INSUFFICIENT_HISTORY'), 1151: plain(top=3), 1152: plain(top=1),
                 1153: ('no forecast', 'INSUFFICIENT_HISTORY')}
        row = tt.TrackTable(some_records([a_state('E_901/A', 1150, lines)], 1153)).through(1153)[0]
        self.assertEqual((row.expected_count, row.scored_count, row.missing_count), (4, 2, 2))
        self.assertEqual(row.missing_by_reason, ((tt.TOO_LITTLE_HISTORY, 2),))
        self.assertEqual(row.grid_tag, tt.SELECTION_UNVERIFIED)
        self.assertIn('selection unverified: too little history inside the declared grid x2', row.tags)
        self.assertEqual((row.main_hits, row.first_scored_draw, row.last_scored_draw), (4, 1151, 1152))

    def test_the_draws_before_the_first_declared_target_are_not_expected_and_leave_the_grid_as_declared(self):
        # The genuine, fixed case of too little history: the method declares that it needs earlier draws, and
        # the grid begins after them. Nothing is missing, whatever lines the records hold for those draws.
        lines = {1148: ('no forecast', 'INSUFFICIENT_HISTORY'), 1149: ('no forecast', 'INSUFFICIENT_HISTORY'),
                 1150: plain(), 1151: plain()}
        row = tt.TrackTable(some_records([a_state('E_901/A', 1150, lines)], 1151)).through(1151)[0]
        self.assertEqual((row.expected_count, row.scored_count, row.missing_by_reason), (2, 2, ()))
        self.assertEqual(row.grid_tag, tt.GRID_AS_DECLARED)

    def test_each_reason_for_a_target_without_a_score_sets_selection_unverified_with_its_count(self):
        lines = {1150: plain(), 1151: ('no forecast', 'METHOD_FAILED'), 1152: ('no forecast', 'METHOD_FAILED'),
                 1153: plain(), 1154: ('not scored',), 1156: plain()}          # 1155 has no line at all
        row = tt.TrackTable(some_records([a_state('E_901/A', 1150, lines)], 1156)).through(1156)[1]
        self.assertEqual(row.grid_tag, tt.SELECTION_UNVERIFIED)
        self.assertEqual(dict(row.missing_by_reason), {'no forecast (METHOD_FAILED)': 2, tt.FORECAST_NOT_SCORED: 1,
                                                  tt.NO_LINE: 1})
        self.assertEqual((row.expected_count, row.scored_count, row.missing_count), (7, 3, 4))
        self.assertIn('selection unverified: ', row.tags[-1])
        self.assertIn('no forecast (METHOD_FAILED) x2', row.tags[-1])
        # The figures are shown either way: the three scored draws are counted.
        self.assertEqual(row.main_hits, 6)

    def test_a_retirement_shows_only_from_its_own_draw_on_and_exactly_at_it(self):
        lines = {draw: plain() for draw in range(1150, 1156)}                  # retired from 1156: nothing later
        retired = a_state('E_901/A', 1150, lines, retired_from=1156, reason='an invented reason')
        never = a_state('E_901/A', 1150, lines)
        table, twin = tt.TrackTable(some_records([retired], 1160)), tt.TrackTable(some_records([never], 1160))
        self.assertEqual(table.through(1155), twin.through(1155))              # before it: no trace at all
        at_it = table.through(1156)[0]                                         # exactly at the endpoint (A3)
        self.assertEqual((at_it.retired_from_draw, at_it.retired_reason), (1156, 'an invented reason'))
        self.assertEqual((at_it.grid_tag, at_it.missing_by_reason),
                         (tt.SELECTION_UNVERIFIED, (('retired from draw 1156', 1),)))
        self.assertEqual((at_it.scored_count, at_it.missing_count), (6, 1))
        self.assertIn('RETIRED from draw 1156: an invented reason', at_it.tags)
        later = table.through(1159)[0]
        self.assertEqual((later.missing_by_reason, later.scored_count, later.last_scored_draw),
                         ((('retired from draw 1156', 4),), 6, 1155))

    def test_low_n_is_fewer_than_thirty_scored_draws(self):
        lines = {draw: plain() for draw in range(1150, 1180)}
        table = tt.TrackTable(some_records([a_state('E_901/A', 1150, lines)], 1179))
        at_29, at_30 = table.through(1178)[0], table.through(1179)[0]
        self.assertEqual((at_29.scored_count, at_29.low_n, at_29.tags), (29, True, ('LOW_N', tt.GRID_AS_DECLARED)))
        self.assertEqual((at_30.scored_count, at_30.low_n, at_30.tags), (30, False, (tt.GRID_AS_DECLARED,)))
        self.assertEqual(len(at_30.last_main_hits), tt.LAST_DRAWS_SHOWN)

    def test_the_last_ten_are_the_latest_scored_draws_oldest_first(self):
        lines = {draw: plain(top=draw - 1150) for draw in range(1150, 1157)}
        lines.update({draw: plain(top=draw % 7) for draw in range(1157, 1170)})
        row = tt.TrackTable(some_records([a_state('E_901/A', 1150, lines)], 1169)).through(1169)[0]
        self.assertEqual(row.last_main_hits, tuple(draw % 7 for draw in range(1160, 1170)))

    def test_oz_lotto_has_seven_divisions_and_no_powerball_figure(self):
        lines = {1480: ('scored', 4, 1, None, None, 6, 0, True), 1481: ('scored', 3, 3, None, None, 7, 7, True)}
        state = a_state('E_901/A', 1480, lines, game_id='OZLOTTO')
        top, worst = tt.TrackTable(some_records([state], 1481, game_id='OZLOTTO')).through(1481)
        self.assertEqual((top.division_wins, worst.division_wins), (wins_of(7, d6=1, d7=1), wins_of(7, d7=1)))
        self.assertEqual((top.powerball_hits, worst.powerball_hits, top.main_hits, worst.main_hits), (None, None, 7, 4))

    def test_the_draws_are_walked_once_upward_and_only_draws_on_file_can_be_asked(self):
        lines = {draw: plain() for draw in range(1150, 1161)}
        table = tt.TrackTable(some_records([a_state('E_901/A', 1150, lines)], 1160))
        self.assertEqual(table.scored_draws(), list(range(1150, 1161)))
        self.assertEqual([draw for draw, _ in table.snapshots([1158, 1152, 1158])], [1152, 1158])
        self.assertEqual(table.through(1158)[0].scored_count, 9)                # the same draw again is the same
        for draw in (1157, 1149, 1161, '1160', None):
            with self.assertRaises(tt.TableFault):
                table.through(draw)
        self.assertEqual(tt.TrackTable(some_records([], 1160)).scored_draws(), [])
        with self.assertRaises(tt.TableFault):
            tt.TrackTable(some_records([], 1160)).through(1160)

    def test_a_score_that_no_score_line_can_hold_is_refused(self):
        for line in (('scored', 2, 0, 2, 0, 0, 0, True), ('scored', 2, 0, 0, 0, 10, 0, True),
                     ('scored', 2, -1, 0, 0, 0, 0, True), ('scored', 2.0, 0, 0, 0, 0, 0, True)):
            table = tt.TrackTable(some_records([a_state('E_901/A', 1150, {1150: line})], 1150))
            with self.assertRaises(tt.TableFault):
                table.through(1150)


class TheTrackTableOnTreesTheJobHasFilled(fx.JobCase):
    """The same table, made from what the real research job stored and the reporting part's own reading."""

    def records(self, tree, game_id: str):
        """A game's records as the reporting part reads them (reporting/report_inputs.py)."""
        with fx.ImportPath(tree):
            return report_inputs.load_game(tree, game_id)[0]

    def both_games(self, last: dict, name: str = 'both'):
        """A tree with two toy methods in both games, filled by the job."""
        tree = fx.make_tree(self.root / name)
        for game_id, last_draw in last.items():
            fx.write_results(tree, game_id, last_draw)
        fx.add_toy_variant(tree, 'E_901', 'TOY_A_V1')
        fx.add_toy_variant(tree, 'E_901', 'TOY_B_V1', minimum=5, behaviour={'reverse': True})
        code, said = fx.run_job(tree, games=tuple(last))
        self.assertEqual(code, 0, said)
        return tree

    def test_every_count_equals_a_recount_of_the_stored_score_lines_in_both_games(self):
        last = {'POWERBALL': 1190, 'OZLOTTO': 1520}
        tree = self.both_games(last)
        for game_id in last:
            table = tt.TrackTable(self.records(tree, game_id))
            first_draw = 1144 if game_id == 'POWERBALL' else 1474
            self.assertEqual(table.scored_draws(), list(range(first_draw + 3, last[game_id] + 1)))
            for draw, rows in table.snapshots([first_draw + 3, first_draw + 10, last[game_id]]):
                for row in rows:
                    variant = row.identity.split('/')[1]
                    scores = [line['content'] for line in fx.list_lines(tree, 'E_901', variant, 'scores', game_id)
                              if line['content']['target'] <= draw]
                    key = tt.SCORE_KEY[row.readout]
                    self.assertEqual(row.scored_count, len(scores))
                    self.assertEqual(row.main_hits, sum(score['matches']['MAIN'][key] for score in scores))
                    self.assertEqual(row.main_hit_counts,       # MR16's events count draws by their main hits
                                     tuple(sum(1 for score in scores if score['matches']['MAIN'][key] == hits)
                                           for hits in range(8)))
                    self.assertEqual(row.division_wins,
                                     tuple(sum(1 for score in scores if score['divisions'][key] == number)
                                           for number in range(1, len(row.division_wins) + 1)))
                    self.assertEqual(row.powerball_hits, None if game_id == 'OZLOTTO' else
                                     sum(score['matches']['POWERBALL'][key] for score in scores))
                    self.assertEqual(row.first_target_draw, first_draw + (3 if variant == 'TOY_A_V1' else 5))
                    self.assertEqual((row.expected_count, row.missing_count), (draw - row.first_target_draw + 1, 0))
                    self.assertEqual(row.grid_tag, tt.GRID_AS_DECLARED)
                self.assertEqual(len(rows), 4 if draw >= first_draw + 5 else 2)
            self.assertFalse(rows[0].low_n)
            self.assertTrue(any(row.main_hits for row in rows))

    def test_a_table_through_an_earlier_draw_is_the_table_of_a_tree_that_ends_there(self):
        whole = self.both_games({'POWERBALL': 1170}, name='whole')
        ends_early = self.both_games({'POWERBALL': 1160}, name='early')
        rows = tt.TrackTable(self.records(whole, 'POWERBALL')).through(1160)
        alone = tt.TrackTable(self.records(ends_early, 'POWERBALL')).through(1160)
        # "OV-1 from" is each tree's own bookkeeping (its establishment draw) and rightly differs.
        self.assertNotEqual(rows[0].prevailing_from_draw, alone[0].prevailing_from_draw)
        self.assertEqual([dataclasses.replace(row, prevailing_from_draw=None) for row in rows],
                         [dataclasses.replace(row, prevailing_from_draw=None) for row in alone])

    def test_the_grid_tag_follows_what_the_job_recorded(self):
        tree = self.tree(variants=(('TOY_A_V1', {}), ('TOY_FAILS_V1', {'fail_at': [1150, 1151]}),
                                   ('TOY_SHORT_V1', {'short_below': 6})))
        code, said = fx.run_job(tree)
        self.assertEqual(code, 0, said)
        rows = {row.identity: row for row in tt.TrackTable(self.records(tree, fx.GAME)).through(fx.LAST_AT_START)
                if row.readout == tt.TOP}
        expected = fx.LAST_AT_START - fx.FIRST_TOY_TARGET + 1
        self.assertEqual((rows['E_901/TOY_A_V1'].grid_tag, rows['E_901/TOY_A_V1'].missing_count), (tt.GRID_AS_DECLARED, 0))
        failed = rows['E_901/TOY_FAILS_V1']
        self.assertEqual((failed.grid_tag, failed.missing_by_reason, failed.scored_count),
                         (tt.SELECTION_UNVERIFIED, (('no forecast (METHOD_FAILED)', 2),), expected - 2))
        # A method that answers "too little history" for three draws its declaration says it can forecast.
        short = rows['E_901/TOY_SHORT_V1']
        self.assertEqual((short.grid_tag, short.missing_by_reason, short.scored_count),
                         (tt.SELECTION_UNVERIFIED, ((tt.TOO_LITTLE_HISTORY, 3),), expected - 3))

    def test_a_method_that_stopped_part_way_keeps_its_scored_draws_and_is_tagged(self):
        # The S1 review's C02 remainder: valid partial research is kept, and the table names what is missing.
        tree = self.tree(variants=(('TOY_A_V1', {}), ('TOY_STOPS_V1', {'crash_at': [1156]})))
        code, said = fx.run_job(tree)
        self.assertEqual(code, 1, said)
        rows = {row.identity: row for row in tt.TrackTable(self.records(tree, fx.GAME)).through(fx.LAST_AT_START)
                if row.readout == tt.TOP}
        stopped = rows['E_901/TOY_STOPS_V1']
        self.assertEqual((stopped.scored_count, stopped.last_scored_draw), (1156 - fx.FIRST_TOY_TARGET, 1155))
        self.assertEqual(stopped.grid_tag, tt.SELECTION_UNVERIFIED)
        self.assertEqual(sum(count for _, count in stopped.missing_by_reason), fx.LAST_AT_START - 1156 + 1)
        self.assertEqual(rows['E_901/TOY_A_V1'].grid_tag, tt.GRID_AS_DECLARED)

    def test_a_retired_method_is_read_relative_to_each_draw(self):
        tree = self.tree()
        fx.run_job(tree)
        fx.write_results(tree, fx.GAME, fx.LAST_AFTER_NEW)
        method_flags.write_retired(fx.method_folder(tree, 'E_901', 'TOY_B_V1'), {fx.GAME: 1163}, 'an invented reason')
        code, said = fx.run_job(tree)
        self.assertEqual(code, 0, said)
        table = tt.TrackTable(self.records(tree, fx.GAME))
        before = {row.identity: row for row in table.through(1162) if row.readout == tt.WORST}['E_901/TOY_B_V1']
        self.assertEqual((before.retired_from_draw, before.grid_tag, before.missing_count), (None, tt.GRID_AS_DECLARED, 0))
        at_it = {row.identity: row for row in table.through(1163) if row.readout == tt.WORST}['E_901/TOY_B_V1']
        self.assertEqual((at_it.retired_from_draw, at_it.missing_by_reason), (1163, (('retired from draw 1163', 1),)))
        at_end = {row.identity: row for row in table.through(fx.LAST_AFTER_NEW)}
        self.assertEqual(at_end['E_901/TOY_B_V1'].last_scored_draw, 1162)
        self.assertEqual(at_end['E_901/TOY_A_V1'].grid_tag, tt.GRID_AS_DECLARED)

    def test_the_whole_way_from_a_filled_tree_to_every_rank_in_both_games(self):
        last = {'POWERBALL': 1180, 'OZLOTTO': 1510}
        tree = self.both_games(last)
        for game_id, laws in (('POWERBALL', POWERBALL), ('OZLOTTO', OZLOTTO)):
            table = tt.TrackTable(self.records(tree, game_id))
            snapshots = dict(table.snapshots(table.scored_draws()))
            asked = ms.requests_of(laws, [row for rows in snapshots.values() for row in rows])
            answers = fl.answer(laws, asked)            # every draw of the game's history, each law walked once
            for draw, rows in snapshots.items():
                measured = ms.measure_rows(laws, rows, answers)
                every = ms.rank_all(laws, measured)
                self.assertEqual(len(every), 38 if game_id == 'POWERBALL' else 27)
                for identity, placings in every.items():
                    self.assertEqual(sorted(p.row_index for p in placings), list(range(len(rows))), (draw, identity))
                    self.assertEqual([p for p in placings if p.rank is None], [], (draw, identity))
            self.assertEqual(ms.tests_in_scope(laws, rows), ms.distinct_tests(laws) * 4 + ms.distinct_method_tests(laws) * 2)

    def test_the_new_files_are_in_the_reporting_part_and_leave_the_engines_fingerprint_alone(self):
        living = Path(code_identity.__file__).resolve().parents[2]
        reporting = code_identity.reporting_files(living)
        for name in ('fair_laws.py', 'measures.py', 'track_table.py'):
            self.assertIn(f'src/reporting/{name}', reporting)
        self.assertFalse([path for path in code_identity.infrastructure_files(living) if 'reporting' in path])


if __name__ == '__main__':
    unittest.main()
