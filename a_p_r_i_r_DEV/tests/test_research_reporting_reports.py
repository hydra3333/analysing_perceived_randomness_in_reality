"""Tests of slice S3 of the reporting work: the report settings, the text ranking reports and their CSV.

Each test is named for the rule it proves and plants the fault that rule must catch. All on invented tracks and
invented draws; no test lets the real updater run.
(doc/Predictive_Randomness_Reporting_Design_And_Specification_Amendment_A1_v0_5.md, RAT-74, A1, A3, A6, A7, A8
and A9; the code plan v0.2 section 5; the owner's requirement of 29 November 2026 for the example settings file;
the reviewer's S3-C01 to S3-C04 of its reading of slice S3.)
"""
import csv
import io
import math
import re
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from reporting import fair_laws as fl, measures as ms, ranking_reports as rr, report_settings as rs
from reporting import track_table as tt
from test_research_reporting_measures import a_row, wins_of

POWERBALL, OZLOTTO = fl.laws_of_game('POWERBALL'), fl.laws_of_game('OZLOTTO')
TREE_ROOT = Path(__file__).resolve().parents[1]
if str(TREE_ROOT / 'infrastructure' / 'deploy') not in sys.path:
    sys.path.append(str(TREE_ROOT / 'infrastructure' / 'deploy'))     # for tree_parts below
# The records a report's first lines need, invented: a DEV tree with no foreign lists.
RECORDS = SimpleNamespace(game_id='POWERBALL', role='DEV', tree_root='<TREE>', states=[], foreign=[], cutoff=None)


def table_of(laws, rows, draw: int = 1200, **of_records) -> rr.Table:
    """The Table of some invented rows at an invented draw, with the laws' answers to them (a coarse MR1 grid,
    which changes only how tight MR1's bracket is). of_records: what the invented records hold instead, for
    example foreign=['E_901/TOY_C_V1']."""
    answers = fl.answer(laws, ms.requests_of(laws, rows), steps_per_bit=200)
    records = SimpleNamespace(**dict(vars(RECORDS), game_id=laws.game_id, **of_records))
    return rr.make_table(laws, records, draw, rows, answers)


def no_methods(table: rr.Table):
    """A method table of no methods beside an invented track table: for the sheets and words that need one where
    the invented rows have no stored lists to read."""
    from reporting import method_table as mt
    return mt.MethodTable(laws=table.laws, records=table.records, draw=table.draw, methods=[],
                          placings={sort.identity: [] for sort in ms.method_sorts_of(table.laws)},
                          tests_in_scope=table.tests_in_scope)


def three_tracks():
    """Three invented Powerball tracks, the third with no scored draw yet."""
    return [a_row('E_901/A', tt.TOP, 40, 62, 3, wins_of(9, d8=1, d9=2)),
            a_row('E_901/A', tt.WORST, 40, 50, 1, wins_of(9, d9=1)),
            a_row('E_901/B', tt.TOP, 0, 0, 0, wins_of(9))]


def sort_named(laws, identity: str):
    """The Sort of a game with this identity."""
    return next(sort for sort in ms.sorts_of(laws) if sort.identity == identity)


class TheSettings(unittest.TestCase):
    """A9: one kind of switch, read as ENVIRONMENT.ini is; the defaults; refusals with the names known."""

    def test_no_file_gives_every_format_and_the_default_text_sorts(self):
        settings = rs.defaults()
        self.assertEqual(settings.formats, {'text': True, 'csv': True, 'workbook': True})
        self.assertEqual(len(settings.sorts_with_text(POWERBALL)), 19)        # phase 1's 16, MR16.M3.Z, MR12.Z, MR8.Z
        self.assertEqual(len(settings.sorts_with_text(OZLOTTO)), 14)
        self.assertEqual(len(settings.method_sorts_with_text(POWERBALL)), 7)    # RAT-92 2.6: each measure's Z
        self.assertEqual(len(settings.method_sorts_with_text(OZLOTTO)), 5)
        self.assertEqual(rs.read_settings(Path('/nonexistent/tree')).digest(), settings.digest())

    def test_a_line_switches_one_sort_and_a_line_left_out_keeps_its_default(self):
        settings = rs.settings_from_text('[text_sorts]\nMR1-T = off\nMR4.ANY.RATE = on\n', 'test')
        on = {sort.identity for sort in settings.sorts_with_text(POWERBALL)}
        self.assertNotIn('MR1-T', on)
        self.assertIn('MR4.ANY.RATE', on)
        self.assertIn('MR7.MAIN.Z', on, 'a line left out keeps its default')
        self.assertNotEqual(settings.text_digest(), rs.defaults().text_digest())

    def test_an_unknown_name_section_or_value_or_a_name_given_twice_is_refused_with_the_names_known(self):
        for text, wanted in (('[text_sorts]\nMR7.MAIN.ZZ = on\n', 'MR7.MAIN.Z'),
                             ('[formats]\nxlsx = on\n', 'text, csv, workbook'),
                             ('[colours]\nred = on\n', '[formats] and [text_sorts]'),
                             ('[formats]\ntext = yes\n', 'on or off'),
                             ('[formats]\ntext = on\ntext = off\n', 'not a readable settings file')):
            with self.assertRaises(rs.ReportSettingsRefused) as refused:
                rs.settings_from_text(text, 'REPORT_SETTINGS.ini')
            self.assertIn(wanted, str(refused.exception), text)

    def test_a_line_in_the_ini_readers_own_default_section_is_refused_alone_or_beside_the_real_sections(self):
        # The reviewer's S3-C03: [DEFAULT] gives its lines to every section, and alone it would pass unseen.
        for text in ('[DEFAULT]\nMR7.MAIN.ZZ = on\n', '[DEFAULT]\ntext = off\n[formats]\ncsv = on\n',
                     '[DEFAULT]\nMR1-T = off\n[text_sorts]\n'):
            with self.assertRaises(rs.ReportSettingsRefused) as refused:
                rs.settings_from_text(text, 'REPORT_SETTINGS.ini')
            self.assertIn('[DEFAULT] is not a section', str(refused.exception), text)
            self.assertIn('[formats] and [text_sorts]', str(refused.exception))

    def test_an_event_named_differently_in_the_two_games_has_both_names_each_with_its_game(self):
        # The reviewer's S3-C03: any prize is Division 9 or better in Powerball and Division 7 or better in Oz Lotto.
        example = ' '.join(line[2:] for line in rs.example_text().split('\n') if line.startswith('; '))
        for identity in ('MR4.ANY.RATE', 'MR4.ANY.Z'):
            self.assertIn('also named MR4.C.9 in Powerball and MR4.C.7 in Oz Lotto; it is one test', rs.sort_words(identity))
        self.assertEqual(example.count('MR4.C.9 in Powerball and MR4.C.7 in Oz Lotto'), 2)
        self.assertNotIn('also named MR4.C.9;', example)
        self.assertIn('also named MR4.X.1; it is one test', rs.sort_words('MR4.C.1.Z'), 'the same name in both games')
        self.assertEqual(rs.alias_words('MR7.MAIN.Z'), '')

    def test_the_example_file_in_the_tree_is_the_example_the_code_makes_and_gives_the_defaults(self):
        on_disk = (TREE_ROOT / rs.EXAMPLE_NAME).read_bytes()
        self.assertEqual(on_disk, rs.example_text().replace('\n', '\r\n').encode('ascii'))
        self.assertEqual(rs.settings_from_text(rs.example_text(), 'example').digest(), rs.defaults().digest())

    def test_every_setting_of_the_example_has_plain_words_above_it_and_a_blank_line_after_it(self):
        # The owner's requirement (29 November 2026): readable without another document.
        lines = rs.example_text().split('\n')
        settings = [index for index, line in enumerate(lines) if re.fullmatch(r'[\w.\-]+ = (on|off)', line)]
        self.assertEqual(len(settings), 3 + len(rs.every_sort()))
        for index in settings:
            self.assertTrue(lines[index - 1].startswith('; '), lines[index])
            self.assertEqual(lines[index + 1], '', lines[index])
            above = []
            for line in reversed(lines[:index]):
                if not line.startswith(';'):
                    break
                above.insert(0, line[2:])
            words = ' '.join(above)
            name = lines[index].split(' = ')[0]
            self.assertIn('Default: ', words, name)
            if name not in rs.FORMATS:
                self.assertIn(f'{name}:', words, name)
                self.assertRegex(words, r'Applies to (both games|Powerball only|Oz Lotto only)\.', name)
        comments = ' '.join(line[2:] for line in lines if line.startswith('; '))
        self.assertIn('Nothing here changes a computation', comments)
        self.assertIn('copy this file to REPORT_SETTINGS.ini', comments)

    def test_the_example_is_a_root_file_carried_by_installs_and_the_owners_own_file_is_not(self):
        from tree_parts import ROOT_FILES
        self.assertIn(rs.EXAMPLE_NAME, ROOT_FILES)
        self.assertNotIn(rs.SETTINGS_NAME, ROOT_FILES, 'an install or a copy never replaces the owner\'s settings')


class NumbersAsText(unittest.TestCase):
    """How figures are shown: exact where exact, a bracket's two bounds, the nominal limit of a bound."""

    def test_a_tail_below_the_limit_is_shown_as_its_nominal_limit_and_a_bracket_as_its_two_bounds(self):
        self.assertEqual(rr.tail_text(-math.inf, fl.LOG_REPORTING_BOUND, fl.BOUND), '<1e-290')
        self.assertEqual(rr.tail_text(math.log(0.0360), math.log(0.0360), fl.EXACT), '0.0360')
        self.assertEqual(rr.tail_text(math.log(0.0123), math.log(0.0131), fl.BRACKET), '0.0123 to 0.0131')
        self.assertEqual(rr.chance_text(math.log(2.41e-6)), '2.41e-06')
        self.assertEqual(rr.chance_text(-1000.0), '5.08e-435', 'below what a float holds, from the logarithm')

    def test_z_is_one_figure_where_its_bounds_agree_and_both_where_they_do_not(self):
        self.assertEqual(rr.z_text(1.801, 1.803), '+1.80')
        self.assertEqual(rr.z_text(1.79, 1.81), '+1.79 to +1.81')
        self.assertEqual(rr.z_text(36.4, math.inf), '>= +36.40')
        self.assertEqual(rr.z_text(-math.inf, -2.5), '<= -2.50')

    def test_how_rare_a_tail_is_reads_one_track_in_n_however_small_the_tail(self):
        # The reviewer's S3-C01: a reciprocal of 1e15 or more once read "1 track in 1".
        self.assertEqual(rr.one_in(math.log(1 / 28)), '1 track in 28')
        self.assertEqual(rr.one_in(-math.log(134490400)), '1 track in 134,490,400')
        self.assertRegex(rr.one_in(math.log(1e-15) + 1e-9), r'^1 track in 999,999,999,\d{3},\d{3}$',
                         'written out in full just below a thousand million million')
        self.assertEqual(rr.one_in(math.log(1e-16)), '1 track in 1.00e16')
        self.assertEqual(rr.one_in(-40.0), '1 track in 2.35e17')
        self.assertEqual(rr.one_in(-1000.0), '1 track in 1.97e434', 'from the logarithm: below what a float holds')
        self.assertEqual(rr.one_in(math.log(9.999e-21)), '1 track in 1.00e20', 'a mantissa that rounds up to ten')
        for log_value in (-35.0, -100.0, -667.0, -5000.0):
            self.assertNotEqual(rr.one_in(log_value), '1 track in 1', log_value)

    def test_odds_and_divisions_read_as_the_legend_says(self):
        self.assertEqual(rr.odds_text(fl.laws_of_game('POWERBALL').division_chances[0] ** -1), '134,490,400')
        self.assertEqual(rr.divisions_text((0, 0, 0, 0, 0, 0, 1, 4, 9)), '7x1 8x4 9x9')
        self.assertEqual(rr.divisions_text((0,) * 9), '-')


class TheTextReport(unittest.TestCase):
    """A8.2 and A8.4: the core columns, the criterion's columns, a rank column for every sort with a text file;
    the introduction, the yardsticks and a legend entry for every column printed."""

    def setUp(self):
        self.table = table_of(POWERBALL, three_tracks())
        self.text_sorts = rs.defaults().sorts_with_text(POWERBALL)

    def report(self, identity: str) -> str:
        """The text report of one sort of the invented table."""
        return rr.text_report(self.table, sort_named(POWERBALL, identity), self.text_sorts)

    def test_the_table_has_the_core_columns_then_the_criterion_then_a_rank_column_for_every_text_sort(self):
        text = self.report('MR7.MAIN.Z')
        heading = next(line for line in text.split('\n') if line.startswith('#  line'))
        names = re.split(r'\s{2,}', heading.strip())
        core = ['#'] + rr.core_headings(POWERBALL)
        self.assertEqual(names[:len(core)], core)
        criterion = rr.criterion_headings(sort_named(POWERBALL, 'MR7.MAIN.Z'))
        self.assertEqual(names[len(core):len(core) + len(criterion)], criterion)
        self.assertEqual(names[len(core) + len(criterion):], [sort.identity for sort in self.text_sorts])

    def test_every_column_printed_has_its_legend_entry(self):
        for sort in ms.sorts_of(POWERBALL):
            text = rr.text_report(self.table, sort, self.text_sorts)
            legend = text[text.index('\nLEGEND\n'):]
            for heading in rr.core_headings(POWERBALL) + rr.criterion_headings(sort):
                self.assertTrue(re.search(rf'(^ *|, ){re.escape(heading)}(,|:)', legend, re.M), (sort.identity, heading))

    def test_the_introduction_states_the_game_the_draw_the_tree_the_counts_and_the_yardsticks_with_their_scope(self):
        text = self.report('MR7.MAIN.Z')
        for wanted in ('RANKING - POWERBALL - through draw 1200 - MR7.MAIN.Z', rr.HEADLINE, 'the DEV tree at <TREE>',
                       'Tracks shown: 3; ranked: 2; not ranked: 1', 'tracks ranked in this list: 2',
                       '28 a track, 2 tracks with scores; 10 a method, 1 method with scores: 66 tests',
                       'nothing here is a finding'):
            self.assertIn(wanted, ' '.join(text.split()), wanted)
        line = f'{ms.yardsticks(2, 46)["list_one_end"]:+.2f}'
        self.assertIn(line, text)

    def test_the_worked_example_is_worked_from_the_first_ranked_line_with_its_actual_reference(self):
        text = ' '.join(self.report('MR7.MAIN.Z').split())
        self.assertIn('Worked example: E_901/A TOP, the first ranked line, over 40 scored draws', text)
        self.assertIn('its reference is exact', text)
        self.assertIn('As intuition only, and approximate', text)
        rate = ' '.join(self.report('MR7.MAIN.RATE').split())
        self.assertIn('(62 - 56.000) / 40 = +0.1500 a draw above luck', rate)

    def test_a_description_says_it_is_not_an_additional_test_and_mr1_t_that_it_has_no_p_value(self):
        self.assertIn('not an additional test', ' '.join(self.report('MR7.MAIN.RATE').split()))
        self.assertIn('MR1-T has no p-value', ' '.join(self.report('MR1-T').split()))
        self.assertIn('not the p-value of its order', ' '.join(self.report('MR0').split()))

    def test_a_list_with_no_ranked_track_says_so_and_states_no_yardstick(self):
        table = table_of(POWERBALL, [a_row('E_901/B', tt.TOP, 0, 0, 0, wins_of(9))])
        text = ' '.join(rr.text_report(table, sort_named(POWERBALL, 'MR7.MAIN.Z'), self.text_sorts).split())
        self.assertIn('no track has an applicable value', text)
        self.assertIn('no reference line is stated', text)

    def test_a_track_with_no_scored_draw_is_listed_last_unranked_with_dashes_never_noughts(self):
        lines = self.report('MR7.MAIN.Z').split('\n')
        rows = [line for line in lines if line.startswith(('1 ', '2 ', '- '))]
        self.assertTrue(rows[-1].startswith('-  E_901/B'), rows)
        self.assertIn(' -  ', rows[-1])

    def test_a_tail_below_the_limit_is_shown_as_the_nominal_limit_with_z_as_a_lower_bound(self):
        row = a_row('E_901/A', tt.TOP, 60, 420, 60, wins_of(9, d1=60))     # every hit in every draw
        table = table_of(POWERBALL, [row])
        text = rr.text_report(table, sort_named(POWERBALL, 'MR17.SUM.Z'), self.text_sorts)
        line = next(line for line in text.split('\n') if line.startswith('1  E_901/A'))
        self.assertIn('<1e-290', line)
        self.assertIn('>= +', line)

    def test_an_extreme_deficit_is_shown_with_z_as_an_upper_bound_and_the_legend_says_both_directions(self):
        # The reviewer's S3-C01: a bounded signed Z is not always a lower bound.
        row = a_row('E_901/A', tt.TOP, 600, 0, 0, wins_of(9))               # no main hit in 600 draws
        table = table_of(POWERBALL, [row])
        text = rr.text_report(table, sort_named(POWERBALL, 'MR7.MAIN.Z'), self.text_sorts)
        line = next(line for line in text.split('\n') if line.startswith('1  E_901/A'))
        self.assertIn('<= -', line)
        self.assertNotIn('>= ', line)
        legend = ' '.join(text[text.index('\nLEGEND\n'):].split())
        self.assertIn('Where that tail is P_up, the signed Z is shown as ">= +x": at least that.', legend)
        self.assertIn('Where it is P_lo, the signed Z is shown as "<= -x": at most that.', legend)
        self.assertNotIn('its sigma and Z are lower bounds', legend)
        self.assertIn('by luck fewer than 1 track in 1.00e290 would do at most this well (P_lo <1e-290', legend)

    def test_the_worked_example_of_a_very_small_exact_tail_says_one_track_in_a_power_of_ten(self):
        row = a_row('E_901/A', tt.TOP, 60, 84, 60, wins_of(9))             # the Powerball picked at all 60 draws
        text = ' '.join(rr.text_report(table_of(POWERBALL, [row]), sort_named(POWERBALL, 'MR7.PB.Z'),
                                       self.text_sorts).split())
        self.assertIn('by luck about 1 track in 1.15e78 would do at least this well (P_up = 8.67e-79)', text)
        self.assertNotIn('1 track in 1 ', text)
        bound = ' '.join(rr.text_report(table_of(POWERBALL, [a_row('E_901/A', tt.TOP, 60, 420, 60, wins_of(9, d1=60))]),
                                        sort_named(POWERBALL, 'MR17.SUM.Z'), self.text_sorts).split())
        self.assertIn('by luck fewer than 1 track in 1.00e290 would do at least this well (P_up <1e-290', bound)
        self.assertNotIn('between fewer than', bound)

    def test_no_date_appears_and_nothing_is_ordered_by_anything_but_the_draw_number(self):
        text = self.report('MR1.Z') + rr.csv_report(self.table)
        self.assertIsNone(re.search(r'\b(19|20)\d\d-\d\d-\d\d\b', text))
        self.assertNotIn('Date', text)


class TheCsv(unittest.TestCase):
    """A8.3: rectangular, one row a track, every value, a rank for every sort, no prose rows."""

    def test_it_is_rectangular_with_a_rank_for_every_sort_switched_on_or_off_and_no_prose_rows(self):
        for laws in (POWERBALL, OZLOTTO):
            powerball_hits = 2 if laws.powerball is not None else None
            rows = [a_row('E_901/A', tt.TOP, 40, 62, powerball_hits, wins_of(len(laws.division_chances), d6=1)),
                    a_row('E_901/A', tt.WORST, 40, 50, powerball_hits, wins_of(len(laws.division_chances)))]
            text = rr.csv_report(table_of(laws, rows))
            self.assertFalse(any(line.startswith('#') for line in text.split('\n')))
            table = list(csv.reader(io.StringIO(text)))
            header = table[0]
            self.assertEqual(len(header), len(set(header)), 'every column has a name of its own')
            self.assertTrue(all(len(row) == len(header) for row in table[1:]))
            self.assertEqual(len(table), 3)
            for sort in ms.sorts_of(laws):
                self.assertIn(f'{sort.identity}.rank', header)
            for measure in ms.measures_of(laws):
                if measure.tested:
                    self.assertIn(f'{measure.identity}.log_P_up_low', header)

    def test_a_bound_is_given_as_the_conservative_bound_kept_never_its_nominal_limit(self):
        # The reviewer's S3-C01: the machine-readable file holds the actual bound and its logarithm.
        row = a_row('E_901/A', tt.TOP, 60, 420, 60, wins_of(9, d1=60))
        record = next(csv.DictReader(io.StringIO(rr.csv_report(table_of(POWERBALL, [row])))))
        self.assertEqual(record['MR17.SUM.kind'], fl.BOUND)
        self.assertEqual(record['MR17.SUM.P_up_low'], '-', 'the unknown lower end is undefined, never nought')
        self.assertEqual(float(record['MR17.SUM.log_P_up_high']), fl.LOG_REPORTING_BOUND)
        self.assertGreater(float(record['MR17.SUM.log_P_up_high']), fl.LOG_REPORTING_LIMIT)
        self.assertEqual(float(record['MR17.SUM.P_up_high']), math.exp(fl.LOG_REPORTING_BOUND))
        self.assertNotEqual(record['MR17.SUM.P_up_high'], '1e-290')
        self.assertEqual(float(record['MR17.SUM.Z_low']), fl.sigma_of(fl.LOG_REPORTING_BOUND))
        self.assertEqual(record['MR17.SUM.Z_high'], 'inf')
        # A chance too small for an ordinary number is undefined, never nought; its logarithm holds it.
        self.assertEqual(record['MR4.C.1.P_up_low'], '-')
        self.assertLess(float(record['MR4.C.1.log_P_up_low']), -1000.0)
        self.assertEqual(rr.chance_and_log(-800.0, fl.EXACT, True), (None, -800.0))
        self.assertEqual(rr.chance_and_log(-math.inf, fl.BRACKET, False), (0.0, -math.inf), 'a true bound of nought')

    def test_a_positive_chance_no_number_can_hold_is_undefined_in_either_tail_and_a_true_nought_is_nought(self):
        # The reviewer's item for S4 (H-2 v17): numerical underflow is told from a chance that is truly nought,
        # and the limit is the number format's own (the smallest normal float), not a round figure.
        smallest = sys.float_info.min
        self.assertEqual(rr.SMALLEST_CHANCE_SHOWN, smallest)
        self.assertEqual(rr.chance_and_log(math.log(smallest * 2), fl.EXACT, True)[0], math.exp(math.log(smallest * 2)))
        below = math.log(smallest) - 1.0                       # a subnormal float: positive, but not held
        self.assertGreater(math.exp(below), 0.0)
        self.assertEqual(rr.chance_and_log(below, fl.EXACT, False), (None, below))
        self.assertEqual(rr.chance_and_log(-5000.0, fl.EXACT, True), (None, -5000.0))
        self.assertEqual(rr.chance_and_log(-math.inf, fl.EXACT, True), (0.0, -math.inf))
        self.assertEqual(rr.chance_and_log(-math.inf, fl.BOUND, False), (None, None), 'a bound\'s unknown end')
        # Both tails of one figure: an upper tail and a lower tail no number holds, each with its logarithm,
        # the sigmas and the signed Z still worked from the logarithms.
        names = [part for part, _ in rr.TAIL_PARTS]
        for tails in (fl.Tails(-900.0, -900.0, 0.0, 0.0, fl.EXACT), fl.Tails(0.0, 0.0, -900.0, -900.0, fl.EXACT)):
            cells = dict(zip(names, rr.tail_cells(ms.Figure('MR7.PB', 60, 3.0, tails, ('x',)))))
            small = 'P_up' if tails.log_up_low < 0 else 'P_lo'
            other = 'P_lo' if small == 'P_up' else 'P_up'
            self.assertEqual((cells[f'{small}_low'], cells[f'{small}_high']), (None, None))
            self.assertEqual((cells[f'log_{small}_low'], cells[f'log_{small}_high']), (-900.0, -900.0))
            self.assertEqual((cells[f'{other}_low'], cells[f'{other}_high']), (1.0, 1.0))
            self.assertEqual(abs(cells['Z_low']), fl.sigma_of(-900.0))
            self.assertEqual(cells['Z_low'] > 0, small == 'P_up')
            self.assertEqual([rr.csv_cell(cells[f'{small}_low']), rr.csv_cell(cells[f'log_{small}_low'])], ['-', '-900.0'])
        deficit = next(csv.DictReader(io.StringIO(rr.csv_report(table_of(
            POWERBALL, [a_row('E_901/A', tt.TOP, 600, 0, 0, wins_of(9))])))))
        self.assertEqual((deficit['MR7.MAIN.kind'], deficit['MR7.MAIN.Z_low']), (fl.BOUND, '-inf'))
        self.assertEqual(float(deficit['MR7.MAIN.Z_high']), -fl.sigma_of(fl.LOG_REPORTING_BOUND))

    def test_what_the_text_says_of_foreign_lists_and_results_not_current_is_in_the_csv_too(self):
        # The reviewer's S3-C02.
        held = SimpleNamespace(held=True, variant=SimpleNamespace(identity='E_901/TOY_H_V1'),
                               foreign_reason='made by other software')
        table = table_of(POWERBALL, three_tracks(), states=[held], foreign=['E_901/TOY_C_V1'],
                         cutoff=(1250, 'a correction is awaited'))
        text = rr.text_report(table, sort_named(POWERBALL, 'MR7.MAIN.Z'), rs.defaults().sorts_with_text(POWERBALL))
        words = 'E_901/TOY_H_V1 (installed, held: made by other software); E_901/TOY_C_V1 (not installed here)'
        self.assertIn(f'Foreign lists ignored: {words}', text)
        rows = list(csv.DictReader(io.StringIO(rr.csv_report(table))))
        self.assertEqual({row['foreign_lists_ignored'] for row in rows}, {words})
        self.assertEqual({row['results_not_current_from'] for row in rows}, {'1250 (a correction is awaited)'})
        plain = next(csv.DictReader(io.StringIO(rr.csv_report(table_of(POWERBALL, three_tracks())))))
        self.assertEqual((plain['foreign_lists_ignored'], plain['results_not_current_from']), ('none', '-'))

    def test_every_column_of_the_csv_is_explained_in_the_games_one_companion_text(self):
        # The reviewer's S3-C02: one explainer a game, from the definitions the header is made from.
        for laws in (POWERBALL, OZLOTTO):
            powerball_hits = 2 if laws.powerball is not None else None
            rows = [a_row('E_901/A', tt.TOP, 40, 62, powerball_hits, wins_of(len(laws.division_chances)))]
            header = next(csv.reader(io.StringIO(rr.csv_report(table_of(laws, rows)))))
            self.assertEqual(header, rr.csv_header(laws))
            text = rr.csv_columns_text(laws)
            self.assertLessEqual(max(len(line) for line in text.split('\n')), rr.LEGEND_WIDTH)
            fixed = [name for name, _ in rr.fixed_columns(laws)]
            tested = [measure.identity for measure in ms.measures_of(laws) if measure.tested]
            explained = set(fixed)
            # Every column under its own name, once, in the file's order (the owner's review: a heading he looked
            # for was explained only as a pattern).
            columns, place = text.split('THE MEASURES')[0], 0
            for name in header:
                found = re.compile(rf'(?m)^  {re.escape(name)}: \S').search(columns, place)
                self.assertIsNotNone(found, f'{name}: not explained under its own name, or out of the file\'s order')
                place = found.end()
                self.assertEqual(len(re.findall(rf'(?m)^  {re.escape(name)}: \S', columns)), 1, name)
            for part, words in rr.TAIL_PARTS:
                self.assertIn(' '.join(f'MR7.MAIN.{part}: MR7.MAIN (main hits): {words}.'.split()),
                              ' '.join(text.split()), part)
            for measure in ms.measures_of(laws):
                self.assertRegex(text, rf'(?m)^  {re.escape(measure.identity)} \(', measure.identity)
            for sort in ms.sorts_of(laws):
                self.assertRegex(text, rf'(?m)^  {re.escape(sort.identity)}: \S', sort.identity)
            explained |= {f'{identity}.{part}' for identity in tested for part, _ in rr.TAIL_PARTS}
            explained |= {f'{sort.identity}.{part}' for sort in ms.sorts_of(laws) for part, _ in rr.RANK_PARTS}
            self.assertEqual(set(header), explained, 'no column is without its explanation')
            self.assertEqual(len(rr.TAIL_PARTS), 17)
            self.assertNotIn('d01', text, 'one text for the game, not for a draw')
        self.assertIn('MR4.C.7', rr.csv_columns_text(OZLOTTO))
        self.assertNotIn('MR4.C.9', rr.csv_columns_text(OZLOTTO))

    def test_each_measures_columns_stand_together_its_values_then_its_tails_then_its_sorts_ranks_and_tags(self):
        # The owner's review of the workbook (decision log entries 470 to 472): a measure is read in one place.
        for laws in (POWERBALL, OZLOTTO):
            columns = rr.column_definitions(laws)
            header = [column.name for column in columns]
            self.assertEqual(header, rr.csv_header(laws))
            self.assertEqual(sorted(header), sorted(column.name for column in rr.canonical_columns(laws)),
                             'the same columns as before, each once')
            runs = []
            for column in columns:
                if not runs or runs[-1] != column.group:
                    runs.append(column.group)
            self.assertEqual(runs, [rr.CORE_GROUP] + [measure.identity for measure in ms.measures_of(laws)])
            self.assertEqual(header[:3], ['game', 'draw', 'tree_role'])
            start = header.index('MR7.MAIN.observed')
            wanted = [f'MR7.MAIN.{part}' for part, _ in rr.TAIL_PARTS]
            for sort in ('MR7.MAIN.RATE', 'MR7.MAIN.RAW', 'MR7.MAIN.Z'):
                wanted += [f'{sort}.rank', f'{sort}.tags']
            self.assertEqual(header[start:start + len(wanted)], wanted)
            mr1 = [column.name for column in columns if column.group == 'MR1']
            self.assertEqual(mr1[:4], ['MR1.bits', 'MR1.bits_a_draw', 'MR1.expected_bits_a_draw', 'MR1.observed'])
            self.assertEqual(mr1[-4:], ['MR1.RAW.rank', 'MR1.RAW.tags', 'MR1.Z.rank', 'MR1.Z.tags'])
            self.assertEqual([column.name for column in columns if column.group == 'MR1-T'],
                             ['MR1-T', 'MR1-T.rank', 'MR1-T.tags'])
            self.assertEqual([column.name for column in columns if column.group == 'MR0'][-2:], ['MR0.rank', 'MR0.tags'])
            for sort in ms.sorts_of(laws):
                self.assertEqual({column.group for column in columns if column.name.startswith(sort.identity + '.')
                                  and column.name.split('.')[-1] in ('rank', 'tags')}, {sort.measure}, sort.identity)

    def test_a_value_stays_under_its_own_name_when_the_columns_are_put_in_groups(self):
        # The values are made in one order and written in another: a wrong move would put a figure under another
        # column's name. Each value is checked here against the track's own figures, by name.
        table = table_of(POWERBALL, three_tracks())
        header, rows = rr.table_values(table)
        self.assertEqual(header, rr.csv_header(POWERBALL))
        first = dict(zip(header, rows[0]))
        measured = table.measured[0]
        figure = measured.figures['MR7.MAIN']
        self.assertEqual((first['line'], first['readout'], first['scored'], first['main_hits']), ('E_901/A', 'TOP', 40, 62))
        self.assertEqual((first['MR7.MAIN.observed'], first['MR7.MAIN.expected']), (figure.observed, figure.expected))
        self.assertEqual((first['MR0.W8'], first['MR0.W9'], first['pb_hits']), (1, 2, 3))
        for sort in ms.sorts_of(POWERBALL):
            placing = next(p for p in table.placings[sort.identity] if p.row_index == 0)
            self.assertEqual(first[f'{sort.identity}.rank'], placing.rank, sort.identity)
        self.assertEqual(first['MR1-T'], measured.values['MR1-T'])

    def test_a_column_that_belongs_to_no_measure_of_the_game_is_refused_not_left_out(self):
        stray = ms.Sort('MR99.Z', 'MR99', ms.BY_Z, 'a stray', 'a_stray', False)
        with mock.patch.object(ms, 'sorts_of', lambda laws: [stray]):
            with self.assertRaisesRegex(ValueError, 'columns of MR99 belong to no measure of the game'):
                rr.column_definitions(POWERBALL)

    def test_every_column_has_a_kind_and_the_kinds_of_the_fixed_columns_name_real_columns(self):
        for laws in (POWERBALL, OZLOTTO):
            columns = rr.column_definitions(laws)
            kinds = {column.name: column.kind for column in columns}
            self.assertEqual(len(kinds), len(columns))
            self.assertEqual((kinds['line'], kinds['scored'], kinds['main_luck'], kinds['main_a_draw']),
                             (rr.WORDS, rr.COUNT, rr.FIGURE, rr.RATE))
            self.assertEqual((kinds['MR7.MAIN.P_up_low'], kinds['MR7.MAIN.log_P_up_low'], kinds['MR7.MAIN.Z_low'],
                              kinds['MR7.MAIN.Z.rank'], kinds['MR7.MAIN.Z.tags'], kinds['MR7.MAIN.kind'], kinds['MR0.W1']),
                             (rr.CHANCE, rr.LOG, rr.SIGMA, rr.COUNT, rr.WORDS, rr.WORDS, rr.COUNT))
        both = {column.name for laws in (POWERBALL, OZLOTTO) for column in rr.column_definitions(laws)}
        named = [name for names in rr.FIXED_KINDS.values() for name in names]
        self.assertEqual(len(named), len(set(named)), 'a column has one kind')
        self.assertEqual(set(named) - both, set(), 'a kind is given to a column that exists')
        self.assertEqual(set(rr.TAIL_KINDS), {part for part, _ in rr.TAIL_PARTS})
        self.assertEqual(set(rr.RANK_KINDS), {part for part, _ in rr.RANK_PARTS})

    def test_the_same_tracks_give_the_same_bytes(self):
        first, second = (rr.csv_report(table_of(POWERBALL, three_tracks())) for _ in range(2))
        self.assertEqual(first, second)
        text_sorts = rs.defaults().sorts_with_text(POWERBALL)
        sort = sort_named(POWERBALL, 'MR1.Z')
        self.assertEqual(rr.text_report(table_of(POWERBALL, three_tracks()), sort, text_sorts),
                         rr.text_report(table_of(POWERBALL, three_tracks()), sort, text_sorts))


if __name__ == '__main__':
    unittest.main()
