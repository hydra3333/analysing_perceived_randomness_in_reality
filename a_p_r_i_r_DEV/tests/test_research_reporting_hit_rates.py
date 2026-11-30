"""Tests of slice P2-S1 of the reporting work: MR16, the hit rates, and its three new tests of the track table.

Each test is named for the rule it proves and plants the fault that rule must catch. All on invented tracks and
invented draws; no test lets the real updater run. The exact oracle is fractions (R3 17.11; MRT-04).
(doc/Predictive_Randomness_Reporting_Phase_2_Addition_v0_3.md, RAT-92, sections 2.2, 2.6, 3, 4 and 7, with the
reviewer's P2-D01; R3 v0.5 section 17.6, MR16.)
"""
import csv
import io
import math
import re
import unittest
from fractions import Fraction as F
from math import comb

from scipy.stats import binom

import xlsx_read
from reporting import fair_laws as fl, hit_rates as hr, measures as ms, ranking_reports as rr
from reporting import track_table as tt, workbook as wb
from test_research_reporting_measures import a_row, simple_runs, wins_of
from test_research_reporting_reports import OZLOTTO, POWERBALL, table_of

# R3 17.4.4: P(main matches >= m) for m = 2, 3, 4, as R3 prints them.
R3_AT_LEAST = {'POWERBALL': (0.431748, 0.124830, 0.0182608), 'OZLOTTO': (0.276337, 0.0566231, 0.00576327)}
# The 3-sigma tail R3 17.5.3 prints: 0.00134990.
THREE_SIGMA_TAIL = F(134990, 100000000)


def with_counts(row, counts) -> tt.TrackRow:
    """A row with these counts of draws by main hits (0 to 7) and the totals that agree with them."""
    fields = dict(vars(row))
    fields.update(main_hit_counts=tuple(counts), scored_count=sum(counts),
                  main_hits=sum(number * count for number, count in enumerate(counts)))
    fields.update(simple_runs(counts, row.endpoint_draw))
    return tt.TrackRow(**fields)


def exact_at_least(draws: int, chance: F, successes: int) -> F:
    """P(X >= successes), X binomial, in fractions."""
    return sum((comb(draws, k) * chance ** k * (1 - chance) ** (draws - k) for k in range(successes, draws + 1)),
               F(0))


def three_tracks():
    """Two scored Powerball tracks with known counts of main hits, and one with no scored draw."""
    first = with_counts(a_row('E_901/A', tt.TOP, 40, 0, 3, wins_of(9, d8=1, d9=2)), (6, 14, 12, 5, 2, 1, 0, 0))
    second = with_counts(a_row('E_901/A', tt.WORST, 40, 0, 1, wins_of(9, d9=1)), (10, 18, 9, 3, 0, 0, 0, 0))
    return [first, second, a_row('E_901/B', tt.TOP, 0, 0, 0, wins_of(9))]


class TheEvents(unittest.TestCase):
    """RAT-92 2.2: MR16's events; three are tests of their own, the others another measure's test, counted once."""

    def test_powerball_has_fourteen_events_and_oz_lotto_eleven_in_r3s_order(self):
        self.assertEqual([event.identity for event in hr.events_of(POWERBALL)],
                         ['MR16.ANYDIV'] + [f'MR16.PD{d}' for d in range(1, 10)] + ['MR16.M2', 'MR16.M3', 'MR16.M4',
                                                                                    'MR16.PB'])
        self.assertEqual([event.identity for event in hr.events_of(OZLOTTO)],
                         ['MR16.ANYDIV'] + [f'MR16.OD{d}' for d in range(1, 8)] + ['MR16.M2', 'MR16.M3', 'MR16.M4'])

    def test_each_event_reads_the_track_tables_own_test_and_only_m2_to_m4_are_new(self):
        for laws, last in ((POWERBALL, 9), (OZLOTTO, 7)):
            measures = {measure.identity: measure for measure in ms.measures_of(laws)}
            for event in hr.events_of(laws):
                self.assertTrue(measures[event.measure].tested, event.identity)
                self.assertEqual(event.new_test, event.identity in ('MR16.M2', 'MR16.M3', 'MR16.M4'), event.identity)
            by_identity = {event.identity: event.measure for event in hr.events_of(laws)}
            letter = 'P' if laws.powerball is not None else 'O'
            self.assertEqual(by_identity['MR16.ANYDIV'], 'MR4.ANY')
            self.assertEqual(by_identity[f'MR16.{letter}D1'], 'MR4.C.1', 'Division 1 exactly is Division 1 or better')
            self.assertEqual(by_identity[f'MR16.{letter}D{last}'], f'MR4.X.{last}')
            if laws.powerball is not None:
                self.assertEqual(by_identity['MR16.PB'], 'MR7.PB')

    def test_the_chance_of_at_least_m_main_hits_is_r3s_hypergeometric_tail_exactly(self):
        for laws, barrel in ((POWERBALL, 35), (OZLOTTO, 47)):
            for hits, printed in zip(ms.MAIN_HIT_EVENTS, R3_AT_LEAST[laws.game_id]):
                exact = sum(F(comb(7, m) * comb(barrel - 7, 7 - m), comb(barrel, 7)) for m in range(hits, 8))
                self.assertEqual(ms.main_hit_chance(laws, hits), exact)
                self.assertAlmostEqual(float(exact), printed, delta=5e-7 * printed + 5e-7)

    def test_the_three_new_tests_each_count_once_among_the_tests_of_a_track(self):
        # Phase 1's 23 and 16, these three, and MR12 and MR8 of phase 3 (RAT-105): 28 and 21.
        self.assertEqual((ms.distinct_tests(POWERBALL), ms.distinct_tests(OZLOTTO)), (28, 21))
        self.assertEqual([s.identity for s in ms.sorts_of(POWERBALL) if s.measure.startswith('MR16')],
                         ['MR16.M2.Z', 'MR16.M3.Z', 'MR16.M4.Z'])
        self.assertEqual([s.identity for s in ms.sorts_of(POWERBALL) if s.default_on and s.measure.startswith('MR16')],
                         ['MR16.M3.Z'])


class TheTrackTablesNewTests(unittest.TestCase):
    """RAT-92 2.2: MR16.M2 to M4 are exact binomial tests of a track, counted from its draws by main hits."""

    def test_the_count_of_draws_with_at_least_m_hits_and_its_exact_tails(self):
        row = three_tracks()[0]                             # counts 6, 14, 12, 5, 2, 1: 20 draws with 2 or more
        found = ms.measure_rows(POWERBALL, [row], fl.answer(POWERBALL, ms.requests_of(POWERBALL, [row])))[0]
        for hits, count in ((2, 20), (3, 8), (4, 3)):
            figure = found.figures[f'MR16.M{hits}']
            chance = ms.main_hit_chance(POWERBALL, hits)
            self.assertEqual((figure.observed, figure.expected), (count, 40 * chance))
            self.assertAlmostEqual(figure.tails.log_up_low, math.log(exact_at_least(40, chance, count)),
                                   places=10)

    def test_counts_that_disagree_with_the_rows_totals_are_refused(self):
        row = three_tracks()[0]
        # Each total checked by itself: one draw too few with the same hits; one hit too many; no counts at all.
        for wrong in (dict(main_hit_counts=(5, 14, 12, 5, 2, 1, 0, 0)), dict(main_hits=row.main_hits + 1),
                      dict(main_hit_counts=())):
            fields = dict(vars(row))
            fields.update(wrong)
            with self.assertRaisesRegex(ValueError, 'counts of main hits'):
                ms.requests_of_row(POWERBALL, tt.TrackRow(**fields))


class TheHitRates(unittest.TestCase):
    """RAT-92 2.2 and P2-D01: rate, interval, tails, k_3, the required rate, power; and the edges."""

    def test_k3_and_the_power_reproduce_r3s_reference_table_exactly(self):
        # R3 17.6, MR16, "computed exactly": n, k_3, threshold ratio, power at 1.5x and 2x.
        thresholds = hr.Thresholds()
        three_main = ms.main_hit_chance(POWERBALL, 3)
        for laws, draws, chance, k_3, ratio, powers in (
                (POWERBALL, 291, 1 - POWERBALL.no_prize, 16, 2.42, (0.04, 0.25)),
                (POWERBALL, 291, three_main, 55, 1.51, (0.49, 0.99)),
                (POWERBALL, 291, POWERBALL.powerball, 28, 1.92, (0.11, 0.61)),
                (OZLOTTO, 220, 1 - OZLOTTO.no_prize, 13, 2.97, (0.02, 0.10)),
                (OZLOTTO, 220, ms.main_hit_chance(OZLOTTO, 3), 25, 2.01, (0.08, 0.52))):
            self.assertEqual(thresholds.needed(draws, chance), k_3)
            self.assertLessEqual(exact_at_least(draws, chance, k_3), THREE_SIGMA_TAIL, 'k_3 reaches 3 sigma')
            self.assertGreater(exact_at_least(draws, chance, k_3 - 1), THREE_SIGMA_TAIL, 'and is the least that does')
            self.assertEqual(round(k_3 / (draws * float(chance)), 2), ratio)
            self.assertEqual(tuple(round(power, 2) for power in thresholds.powers(draws, chance, k_3)), powers)

    def test_a_threshold_no_count_can_reach_is_said_to_be_not_attainable_in_every_column_of_it(self):
        rows = [with_counts(a_row('E_901/A', tt.TOP, 3, 0, 0, wins_of(9)), (0, 0, 3, 0, 0, 0, 0, 0))]
        header, values = hr.values(table_of(POWERBALL, rows))
        line = dict(zip(header, next(row for row in values if row[header.index('event')] == 'MR16.M2')))
        self.assertGreater(exact_at_least(3, ms.main_hit_chance(POWERBALL, 2), 3), THREE_SIGMA_TAIL)
        for name in ('k_3', 'needed_rate', 'needed_ratio', 'power_1.5x', 'power_2x'):
            self.assertEqual(line[name], hr.NOT_ATTAINABLE, name)
        self.assertEqual(line['successes'], 3)

    def test_the_interval_is_clopper_pearsons_with_its_ends_fixed_at_nought_and_one(self):
        self.assertEqual(hr.interval_of(0, 40)[0], 0.0)
        self.assertEqual(hr.interval_of(40, 40)[1], 1.0)
        for successes, draws in ((60, 449), (3, 40), (1, 291)):
            low, high = hr.interval_of(successes, draws)
            # Each end is the rate at which the observed count is just at the edge of its 2.5 per cent tail.
            self.assertAlmostEqual(binom.sf(successes - 1, draws, low), 0.025, places=9)
            self.assertAlmostEqual(binom.cdf(successes, draws, high), 0.025, places=9)
        self.assertEqual(tuple(round(end, 5) for end in hr.interval_of(60, 449)), (0.10355, 0.16864))

    def test_every_events_tails_and_z_rank_are_the_track_tables_own_counted_once(self):
        table = table_of(POWERBALL, three_tracks())
        header, values = hr.values(table)
        for rate in hr.hit_rates(table):
            if rate.successes is None:
                continue
            figure = table.measured[rate.row_index].figures[rate.event.measure]
            self.assertIs(rate.tails, figure.tails, rate.event.identity)
            self.assertEqual(rate.successes, figure.observed)
        for row in values:
            line = dict(zip(header, row))
            sort = f'{line["same_test_as"]}.Z'
            index = next(i for i, item in enumerate(table.measured)
                         if (item.row.identity, item.row.readout) == (line['line'], line['readout']))
            placing = next(p for p in table.placings[sort] if p.row_index == index)
            self.assertEqual(line['Z.rank'], placing.rank, (line['event'], line['line'], line['readout']))

    def test_a_track_with_no_scored_draw_has_rows_with_no_figure_and_no_rank(self):
        header, values = hr.values(table_of(POWERBALL, three_tracks()))
        empty = [dict(zip(header, row)) for row in values if row[header.index('line')] == 'E_901/B']
        self.assertEqual(len(empty), 14)
        for line in empty:
            for name in header[header.index('successes'):]:
                if name != 'Z.tags':
                    self.assertIsNone(line[name], (line['event'], name))

    def test_the_rank_by_lower_bound_is_within_the_event_greatest_first_and_shared_by_equal_keys(self):
        rows = [with_counts(a_row(f'E_901/{name}', readout, 0, 0, 0, wins_of(9)), counts)
                for name, readout, counts in (('A', tt.TOP, (20, 10, 6, 4, 0, 0, 0, 0)),
                                              ('A', tt.WORST, (20, 10, 6, 4, 0, 0, 0, 0)),
                                              ('B', tt.TOP, (25, 10, 5, 0, 0, 0, 0, 0)),
                                              ('B', tt.WORST, (40, 30, 12, 8, 0, 0, 0, 0)))]
        rates = hr.hit_rates(table_of(POWERBALL, rows))
        ranks = hr.bound_ranks(rates)
        found = [ranks[('MR16.M3', rate.row_index)] for rate in rates if rate.event.identity == 'MR16.M3']
        # 4 in 40 twice (the same k and n: one shared rank); 0 in 40; 8 in 90, whose lower end is the greatest.
        lows = [rate.interval[0] for rate in rates if rate.event.identity == 'MR16.M3']
        self.assertGreater(lows[3], lows[0])
        self.assertEqual(found, [2, 2, 4, 1])
        planted = [rate for rate in rates if rate.event.identity == 'MR16.M3']
        self.assertEqual(sorted({rate.row_index for rate in planted}), [0, 1, 2, 3])

    def test_equal_keys_share_a_rank_whatever_the_tracks_draws(self):
        # The reviewer's P2-S1-C01: no Division 1 over 40 and over 90 draws are both a lower end of 0 and a Z of 0.
        rows = [with_counts(a_row(f'E_901/{name}', tt.TOP, 0, 0, 0, wins_of(9)), counts)
                for name, counts in (('A', (20, 10, 6, 4, 0, 0, 0, 0)), ('B', (45, 25, 12, 8, 0, 0, 0, 0)),
                                     ('C', (30, 6, 4, 0, 0, 0, 0, 0)))]
        rates = hr.hit_rates(table_of(POWERBALL, rows))
        division_1 = [rate for rate in rates if rate.event.identity == 'MR16.PD1']
        self.assertEqual([(rate.successes, rate.draws) for rate in division_1], [(0, 40), (0, 90), (0, 40)])
        self.assertEqual({hr.bound_key(rate) for rate in division_1}, {(0.0, 0.0)})
        ranks = hr.bound_ranks(rates)
        self.assertEqual([ranks[('MR16.PD1', rate.row_index)] for rate in division_1], [1, 1, 1])
        # No prize at all over 40 and over 90 draws: the lower ends are 0, but luck expected 0.9 and 2.0 prizes, so
        # the Zs differ and the ranks do too; the two of 40 draws share.
        any_prize = [rate for rate in rates if rate.event.identity == 'MR16.ANYDIV']
        self.assertNotEqual(hr.bound_key(any_prize[0]), hr.bound_key(any_prize[1]))
        self.assertEqual([ranks[('MR16.ANYDIV', rate.row_index)] for rate in any_prize], [1, 3, 1])
        self.assertIn('Shared by tracks whose lower end and Z are both equal',
                      next(column.words for column in hr.columns() if column.name == 'interval_low.rank'))

    def test_a_rare_probability_is_shown_written_out_never_as_nought(self):
        # The reviewer's P2-S1-C02: a fair rate, an interval's end and a power shown as the Fair reference's
        # chances are, with twelve decimals, so that Division 1's chance (7.4e-9) shows four figures, not 0.00000.
        kinds = {column.name: column.kind for column in hr.columns()}
        for name in ('fair_rate', 'interval_low', 'interval_high', 'power_1.5x', 'power_2x'):
            self.assertEqual(kinds[name], rr.PROBABILITY, name)
        self.assertEqual(wb.NUMBER_FORMATS[rr.PROBABILITY], wb.CHANCE_FORMAT)
        rates = hr.hit_rates(table_of(POWERBALL, three_tracks()))
        division_1 = next(rate for rate in rates if rate.event.identity == 'MR16.PD1' and rate.successes is not None)
        for value in (float(division_1.chance), *division_1.powers):
            self.assertGreater(value, 0.0)
            self.assertGreaterEqual(value * 1e12, 1000, 'at least four figures in twelve decimals')


class TheFiles(unittest.TestCase):
    """RAT-92 3 and 4: the hit-rate CSV, its companion text, the Hit rates sheet, its Legends, the fair rates."""

    def test_the_csv_holds_one_row_for_each_track_and_event_under_the_shared_columns(self):
        for laws in (POWERBALL, OZLOTTO):
            hits = 1 if laws.powerball is not None else None
            rows = [with_counts(a_row('E_901/A', readout, 0, 0, hits, wins_of(len(laws.division_chances))),
                                (6, 14, 12, 5, 2, 1, 0, 0)) for readout in tt.READOUTS]
            text = hr.csv_report(table_of(laws, rows))
            table = list(csv.reader(io.StringIO(text)))
            self.assertEqual(table[0], [column.name for column in hr.columns()])
            self.assertEqual(len(table), 1 + 2 * len(hr.events_of(laws)))
            self.assertTrue(all(len(row) == len(table[0]) for row in table))
            self.assertFalse(any(line.startswith('#') for line in text.split('\n')))

    def test_the_companion_text_explains_every_column_once_in_the_files_order(self):
        for laws in (POWERBALL, OZLOTTO):
            text = hr.columns_text(laws)
            self.assertLessEqual(max(len(line) for line in text.split('\n')), rr.LEGEND_WIDTH)
            part, place = text.split('EVERY COLUMN')[1], 0
            for column in hr.columns():
                pattern = rf'(?m)^  {re.escape(column.name)}: \S'
                found = re.compile(pattern).search(part, place)
                self.assertIsNotNone(found, column.name)
                self.assertEqual(len(re.findall(pattern, part)), 1, column.name)
                place = found.end()
            for event in hr.events_of(laws):
                self.assertRegex(text, rf'(?m)^  {re.escape(event.identity)}: ')
            for words in ('Counted once', 'constant-rate reference interval', rr.HEADLINE):
                self.assertIn(words, ' '.join(text.split()))

    def test_the_sheet_holds_the_csvs_values_with_its_identity_columns_first_and_numbers_by_kind(self):
        import xlsxwriter
        table = table_of(POWERBALL, three_tracks())
        buffer = io.BytesIO()
        book = xlsxwriter.Workbook(buffer, {'in_memory': True})
        wb.write_hit_rates(book, table)
        from test_research_reporting_reports import no_methods
        wb.write_legends(book, table, no_methods(table))
        wb.write_fair_reference(book, table, no_methods(table))
        book.close()
        read = xlsx_read.Book(buffer.getvalue())
        sheet = read.sheet(wb.HIT_RATES_SHEET)
        heading = sheet.row(1)
        self.assertEqual(heading[:3], ['line', 'readout', 'event'])
        self.assertEqual(sheet.frozen, (1, 3))
        records = list(csv.DictReader(io.StringIO(hr.csv_report(table))))
        self.assertEqual(sheet.height, len(records) + 1)
        kinds = {column.name: column.kind for column in hr.columns()}
        for number, record in enumerate(records, start=2):
            for column, name in enumerate(heading, start=1):
                value, text = sheet.value(number, column), record[name]
                if sheet.kind(number, column) == 'number':
                    self.assertAlmostEqual(value, float(text), delta=1e-15 * abs(float(text)) + 1e-300, msg=name)
                    self.assertEqual(sheet.number_format(number, column), wb.NUMBER_FORMATS[kinds[name]], name)
                else:
                    self.assertEqual(value, text, name)
        legends = read.sheet(wb.LEGENDS_SHEET)
        said = {legends.value(row, 1): legends.value(row, 2) for row in range(1, legends.height + 1)}
        for column in hr.columns():
            self.assertEqual(said[f'{column.name} ({wb.HIT_RATES_SHEET})'], column.words + '.')
        self.assertIn('constant-rate reference interval', said['What it is'])
        fair = read.sheet(wb.FAIR_SHEET)
        named = [fair.value(row, 1) for row in range(1, fair.height + 1)]
        for event in hr.events_of(POWERBALL):
            self.assertIn(event.identity, named)

    def test_the_text_report_of_mr16_m3_has_its_worked_example_and_the_yardstick_counts_the_new_tests(self):
        from reporting import report_settings as rs
        table = table_of(POWERBALL, three_tracks())
        sort = next(sort for sort in ms.sorts_of(POWERBALL) if sort.identity == 'MR16.M3.Z')
        text = rr.text_report(table, sort, rs.defaults().sorts_with_text(POWERBALL))
        self.assertIn('MR16.M3.Z', text)
        self.assertIn('Worked example: ', text)
        self.assertIn('luck\'s spread here is about', text)
        self.assertIn('28 a track, 2 tracks with scores; 10 a method, 1 method with scores: 66 tests',
                      ' '.join(text.split()))


if __name__ == '__main__':
    unittest.main()
