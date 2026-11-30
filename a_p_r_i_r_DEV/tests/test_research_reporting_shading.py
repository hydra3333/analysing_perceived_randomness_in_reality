"""Tests of slice P2-S4 of the reporting work, as simplified by amendment A1: the shading of each Z, the lines under
each shaded table, and the At a glance sheet.

Each test is named for the rule it proves and plants the fault that rule must catch. All on invented tracks and
methods; no test lets the real updater run.
(doc/Predictive_Randomness_Reporting_Phase_2_Amendment_A1_v0_2.md, RAT-95, sections 2, 3 and 6, with the
reviewer's S4-C01 to S4-C03.)
"""
import io
import math
import unittest
from fractions import Fraction as F
from types import SimpleNamespace

import xlsx_read
from reporting import measures as ms, method_table as mt, shading as sh, track_table as tt, workbook as wb
from reporting import fair_laws as fl, ranking_reports as rr
from test_research_reporting_measures import a_row, wins_of
from test_research_reporting_reports import OZLOTTO, POWERBALL, table_of

YARD = 4.26


def strong_tracks():
    """Invented Powerball tracks: E_901/A TOP with far more main hits than luck over 200 draws (a large exact Z);
    the same history tagged "selection unverified" (E_901/B TOP); two ordinary tracks; one with no scored draw."""
    return [a_row('E_901/A', tt.TOP, 200, 420, 10, wins_of(9)),
            a_row('E_901/A', tt.WORST, 200, 280, 10, wins_of(9)),
            a_row('E_901/B', tt.TOP, 200, 420, 10, wins_of(9), grid_tag=tt.SELECTION_UNVERIFIED,
                  missing_by_reason=(('no line', 1),), expected_count=201),
            a_row('E_901/B', tt.WORST, 200, 281, 10, wins_of(9)),
            a_row('E_901/C', tt.TOP, 0, 0, 0, wins_of(9)), a_row('E_901/C', tt.WORST, 0, 0, 0, wins_of(9))]


def a_method(identity: str, rows_by_id: dict, figures: dict) -> mt.MethodRow:
    """An invented method: its TOP track's row and its figures."""
    return mt.MethodRow(top=rows_by_id[identity], worst_main_hits=0, figures=figures)


def invented_methods(table) -> mt.MethodTable:
    """Invented methods beside the invented track table: E_901/A with an approximate MR5 of Z 3.6 and an exact MR11
    far beyond the game's yardstick; E_901/B (selection unverified) with the same exact MR11; a LOW_N method with
    an approximate MR10 of Z 3.6; and E_901/C, with no scored draw."""
    laws = table.laws
    rows = {item.row.identity: item.row for item in table.measured if item.row.readout == tt.TOP}
    rows['E_901/L'] = a_row('E_901/L', tt.TOP, 12, 20, 1, wins_of(9))
    far = fl.exact_tails(-40.0, 0.0)
    exact = mt.MethodFigure('MR11.MAIN', mt.EXACT_WORDS, F(1, 2), F(0), 30, far.provisional_z, far, None,
                            extra={'top_wins': 50, 'worst_wins': 20, 'ties': 130})
    approximate = mt.MethodFigure('MR5.MAIN', mt.APPROXIMATE_WORDS, F(15), F(18), F(600), 3.6)
    low = mt.MethodFigure('MR10.MAIN', mt.APPROXIMATE_WORDS, 2.5, 1.9, 7.0, 3.6)
    methods = [a_method('E_901/A', rows, {'MR5.MAIN': approximate, 'MR11.MAIN': exact}),
               a_method('E_901/B', rows, {'MR11.MAIN': exact}),
               a_method('E_901/L', rows, {'MR10.MAIN': low}),
               a_method('E_901/C', rows, {})]
    return mt.MethodTable(laws=laws, records=table.records, draw=table.draw, methods=methods,
                          placings=mt.rank_all(laws, methods), tests_in_scope=table.tests_in_scope)


def sheet_of(writer, *arguments, name: str) -> xlsx_read.Sheet:
    """One sheet written alone and read back."""
    import xlsxwriter
    buffer = io.BytesIO()
    book = xlsxwriter.Workbook(buffer, {'in_memory': True})
    writer(book, *arguments)
    book.close()
    return xlsx_read.Book(buffer.getvalue()).sheet(name)


def column_of(sheet, name: str, heading_row: int = 1) -> int:
    """The column number of a heading."""
    return sheet.row(heading_row).index(name) + 1


def row_of(sheet, line: str, readout: str = None) -> int:
    """The row number of a track (or a method) on a sheet."""
    for row in range(1, sheet.height + 1):
        cells = sheet.row(row)
        if line in cells and (readout is None or readout in cells):
            return row
    raise AssertionError(line)


class TheRule(unittest.TestCase):
    """A1 2.2 and 2.3: one figure, one shade, by fixed marks, conservatively, on unrounded figures."""

    def test_the_magnitude_is_the_end_nearer_nought_and_nought_for_an_interval_across_it(self):
        self.assertEqual([sh.magnitude(*pair) for pair in ((2.4, 2.4), (3.1, math.inf), (-5.0, -2.0),
                                                           (-0.5, 1.2), (-math.inf, -36.4))],
                         [2.4, 3.1, 2.0, 0.0, 36.4])

    def test_the_marks_are_two_two_and_a_half_and_three_either_way(self):
        for z, level in ((1.9999, 0), (2.0, 1), (2.4999, 1), (2.5, 2), (2.9999, 2), (3.0, 3), (-2.0, 1),
                         (-3.2, 3)):
            self.assertEqual(sh.shade_of(z, z, False, True, YARD).level, level, z)
        self.assertEqual(sh.shade_of(1.5, 3.5, False, True, YARD).level, 0, 'a bracket by its end nearer nought')
        self.assertEqual(sh.shade_of(-0.5, 2.2, False, True, YARD).level, 0, 'straddling nought: no direction')
        self.assertEqual(sh.shade_of(3.1, math.inf, False, True, YARD).level, 3, 'a bound by its finite end')

    def test_blue_is_a_whole_exact_interval_beyond_the_game_yardstick_grid_as_declared_only(self):
        self.assertTrue(sh.shade_of(4.3, 4.3, False, True, YARD).blue)
        self.assertTrue(sh.shade_of(-math.inf, -36.4, False, True, YARD).blue, 'a bound of an exact law')
        self.assertFalse(sh.shade_of(4.26, math.inf, False, True, YARD).blue, 'beyond, not at, the line')
        self.assertFalse(sh.shade_of(3.9, 5.0, False, True, YARD).blue, 'a bracket not wholly beyond')
        self.assertFalse(sh.shade_of(9.0, 9.0, False, False, YARD).blue, 'selection unverified')
        self.assertFalse(sh.shade_of(9.0, 9.0, True, True, YARD).blue, 'approximate')
        self.assertFalse(sh.shade_of(9.0, 9.0, False, True, None).blue, 'no yardstick in scope')

    def test_the_shades_look_as_the_rule_says(self):
        self.assertEqual(sh.Shade(0, False, False).properties(), {})
        self.assertEqual(sh.Shade(1, False, False).properties(), {'bg_color': sh.SHADE_FILLS[1]})
        self.assertEqual(sh.Shade(3, False, False).properties(), {'bg_color': sh.SHADE_FILLS[3], 'bold': True})
        self.assertEqual(sh.Shade(3, True, False).properties(), {'bg_color': sh.BLUE_FILL, 'bold': True})
        self.assertEqual(sh.Shade(0, False, True).properties(), {'italic': True})
        self.assertEqual(len({*sh.SHADE_FILLS.values(), sh.BLUE_FILL}), 4)

    def test_each_measure_points_its_own_way_in_words(self):
        self.assertIn('inverse placement', sh.direction_words('MR10.BOTTOM.MAIN', 3.0, 3.0))
        self.assertIn('very top', sh.direction_words('MR10.PB', 3.0, 3.0))
        self.assertIn('WORST ticket won more', sh.direction_words('MR11.MAIN', -3.0, -3.0))
        self.assertIn('rarer prizes', sh.direction_words('MR1', 3.0, 3.0))
        self.assertIn('nearer the top', sh.direction_words('MR5.FROZEN.MAIN', 3.0, 3.0))
        self.assertEqual(sh.direction_words('MR7.MAIN', -0.5, 1.0), 'no established direction')
        for measure in [m.identity for m in ms.measures_of(POWERBALL) if m.tested] + [
                m.identity for m in ms.method_measures_of(POWERBALL)]:
            self.assertNotEqual(sh.direction_words(measure, 1.0, 1.0), sh.direction_words(measure, -1.0, -1.0))


class TheTables(unittest.TestCase):
    """Which figures each table shades and counts (S4-C01, S4-C03)."""

    def setUp(self):
        self.table = table_of(POWERBALL, strong_tracks())
        self.methods = invented_methods(self.table)

    def test_every_defined_z_of_each_track_counts_once_and_selection_unverified_is_never_blue(self):
        shades, eligible = sh.track_shades(self.table)
        self.assertEqual(len(eligible), ms.distinct_tests(POWERBALL) * 4, 'four tracks with scores, each test once')
        strong = shades[('E_901/A', tt.TOP)]['MR7.MAIN']
        self.assertTrue(strong.blue)
        unverified = shades[('E_901/B', tt.TOP)]['MR7.MAIN']
        self.assertEqual((unverified.level, unverified.blue), (3, False), 'shaded as a description, never blue')
        self.assertEqual(shades[('E_901/C', tt.TOP)], {}, 'no scored draw: nothing to shade')

    def test_an_approximate_figure_is_italic_never_blue_and_unshaded_and_uncounted_when_low_n(self):
        shades, eligible = sh.method_shades(self.methods)
        self.assertEqual((shades['E_901/A']['MR5.MAIN'].level, shades['E_901/A']['MR5.MAIN'].approximate), (3, True))
        self.assertTrue(shades['E_901/A']['MR11.MAIN'].blue)
        self.assertFalse(shades['E_901/B']['MR11.MAIN'].blue, 'selection unverified')
        self.assertEqual(shades['E_901/L']['MR10.MAIN'], sh.Shade(0, False, True))
        self.assertEqual(sorted((item.who, item.measure) for item in eligible),
                         [('E_901/A', 'MR11.MAIN'), ('E_901/A', 'MR5.MAIN'), ('E_901/B', 'MR11.MAIN')])
        self.assertEqual({item.kind for item in eligible}, {sh.APPROXIMATE, fl.EXACT})

    def test_the_counts_at_two_are_each_tracks_tests_by_their_conservative_end(self):
        counts = sh.counts_at_two(self.table)
        by_hand = {}
        for item in self.table.measured:
            bounds = [figure.tails.signed_z_bounds for measure, figure in item.figures.items()
                      if measure in {m.identity for m in ms.measures_of(POWERBALL) if m.tested}]
            by_hand[(item.row.identity, item.row.readout)] = (sum(1 for low, _ in bounds if low >= 2.0),
                                                              sum(1 for _, high in bounds if high <= -2.0))
        self.assertEqual(counts, by_hand)
        self.assertGreater(counts[('E_901/A', tt.TOP)][0], 0)
        self.assertEqual(counts[('E_901/C', tt.TOP)], (0, 0))
        # A bracket counts by its end nearer nought, and one across nought counts in neither direction.
        def figure(low, high):
            return SimpleNamespace(tails=SimpleNamespace(signed_z_bounds=(low, high)))
        brackets = SimpleNamespace(laws=POWERBALL, measured=[SimpleNamespace(
            row=SimpleNamespace(identity='E_1/A', readout=tt.TOP),
            figures={'MR1': figure(1.5, 2.5), 'MR7.MAIN': figure(2.1, 3.0), 'MR7.PB': figure(-3.0, -2.2),
                     'MR17.SUM': figure(-2.5, 2.5)})])
        self.assertEqual(sh.counts_at_two(brackets), {('E_1/A', tt.TOP): (1, 1)})

    def test_the_lines_under_a_table_count_beside_the_reference_and_name_the_strong_figures_strongest_first(self):
        _, eligible = sh.track_shades(self.table)
        lines = sh.summary_lines(eligible, 3.0, YARD, 'track')
        count = len(eligible)
        shaded = sum(1 for item in eligible if item.shade.level)
        self.assertIn(f'Figures eligible for shading in this table: {count}', lines[2])
        self.assertIn(f'Shaded (2 or more from nought): {shaded}; for scale, {count} ideal independent figures '
                      f'would give about {count * math.erfc(2 / math.sqrt(2)):.1f}.', lines)
        named = [line for line in lines if line.startswith(('BLUE: ', 'E_901/'))]
        self.assertTrue(named[0].startswith('BLUE: E_901/A TOP'), named[0])
        sizes = [abs(float(line.split('; Z ')[1].split(',')[0].lstrip('>=< '))) for line in named]
        self.assertEqual(sizes, sorted(sizes, reverse=True))
        self.assertEqual(lines[0], sh.KEY_WORDS)
        self.assertEqual(lines[-1], sh.MEANING_WORDS)
        self.assertIn(sh.SCALE_WORDS, lines)
        self.assertIn(sh.REFERENCE_WORDS, lines)
        blue_line = next(line for line in lines if line.startswith('Blue ('))
        self.assertTrue(blue_line.endswith(f'; for scale, about {count * math.erfc(YARD / math.sqrt(2)):.4f}.'),
                        blue_line)
        self.assertIn('not a calibrated expectation', sh.REFERENCE_WORDS)
        many = [eligible[0]] * (sh.LISTED_AT_MOST + 3)
        many = [replace_shade(item, sh.Shade(3, False, False)) for item in many]
        self.assertEqual(sh.summary_lines(many, 3.0, YARD, 'track')[-3], '... and 3 more.')
        self.assertIn('The bold and blue figures: none in this table.', sh.summary_lines([], None, None, 'track'))

    def test_the_words_follow_the_amendment_with_the_reviewers_correction(self):
        self.assertIn('The direction of a shaded figure depends on the measure concerned', sh.MEANING_WORDS)
        self.assertNotIn('favoured numbers are drawn more often', sh.MEANING_WORDS)


def replace_shade(item, shade):
    """A Shaded with another shade."""
    from dataclasses import replace
    return replace(item, shade=shade)


class TheSheets(unittest.TestCase):
    """The shading as written: Rankings, Methods and At a glance, and the Legends."""

    def setUp(self):
        self.table = table_of(POWERBALL, strong_tracks())
        self.methods = invented_methods(self.table)

    def test_both_z_cells_of_a_rankings_figure_take_its_one_shade(self):
        sheet = sheet_of(wb.write_rankings, self.table, name=wb.RANKINGS_SHEET)
        row = row_of(sheet, 'E_901/A', tt.TOP)
        for name in ('MR7.MAIN.Z_low', 'MR7.MAIN.Z_high'):
            column = column_of(sheet, name)
            self.assertEqual((sheet.fill(row, column), sheet.bold(row, column)), (sh.BLUE_FILL[1:], True), name)
        unverified = row_of(sheet, 'E_901/B', tt.TOP)
        self.assertEqual(sheet.fill(unverified, column_of(sheet, 'MR7.MAIN.Z_low')), sh.SHADE_FILLS[3][1:])
        plain = column_of(sheet, 'MR7.MAIN.observed')
        self.assertNotIn(sheet.fill(row, plain), (sh.BLUE_FILL[1:], *[fill[1:] for fill in sh.SHADE_FILLS.values()]),
                         'only Z cells are shaded')
        words = [sheet.value(r, 1) for r in range(1, sheet.height + 1)]
        self.assertIn(sh.KEY_WORDS, words)
        self.assertIn(sh.MEANING_WORDS, words)

    def test_the_methods_sheet_shades_its_z_cells_and_puts_approximate_ones_in_italics(self):
        sheet = sheet_of(wb.write_methods, self.methods, name=wb.METHODS_SHEET)
        a, low = row_of(sheet, 'E_901/A'), row_of(sheet, 'E_901/L')
        mr5 = column_of(sheet, 'MR5.MAIN.Z_low')
        self.assertEqual((sheet.fill(a, mr5), sheet.bold(a, mr5), sheet.italic(a, mr5)),
                         (sh.SHADE_FILLS[3][1:], True, True))
        mr11 = column_of(sheet, 'MR11.MAIN.Z_high')
        self.assertEqual((sheet.fill(a, mr11), sheet.italic(a, mr11)), (sh.BLUE_FILL[1:], False))
        mr10 = column_of(sheet, 'MR10.MAIN.Z_low')
        self.assertTrue(sheet.italic(low, mr10))
        self.assertNotIn(sheet.fill(low, mr10), [fill[1:] for fill in sh.SHADE_FILLS.values()], 'LOW_N: unshaded')
        words = [str(sheet.value(r, 1)) for r in range(1, sheet.height + 1)]
        self.assertIn('Figures eligible for shading in this table: 3 (each test of each method with a defined Z, '
                      'once).', words)
        self.assertTrue(any(word.startswith('BLUE: E_901/A: MR11.MAIN') for word in words))

    def test_at_a_glance_is_every_track_with_fixed_columns_copied_from_the_rankings_and_two_counts(self):
        for laws in (POWERBALL, OZLOTTO):
            hits = 10 if laws.powerball is not None else None
            rows = [a_row('E_901/A', tt.TOP, 200, 420, hits, wins_of(len(laws.division_chances))),
                    a_row('E_901/A', tt.WORST, 200, 280, hits, wins_of(len(laws.division_chances)))]
            table = table_of(laws, rows)
            sheet = sheet_of(wb.write_at_a_glance, table, name=wb.GLANCE_SHEET)
            top = wb.GLANCE_TOP + 1
            self.assertEqual(sheet.row(top), wb.glance_columns(laws))
            self.assertEqual(sheet.value(1, 1), f'AT A GLANCE - {laws.game_id} - through draw {table.draw}')
            self.assertEqual(sheet.value(2, 1), wb.GLANCE_WORDS)
            # The reviewer's P2-S4-C02: the words at the top are written after the columns are fitted, so the
            # frozen first column keeps the width of the track names, and the words wrap across the table.
            self.assertLess(sheet.column_widths.get(1, 0), 40, 'the first column is not widened by the words')
            self.assertTrue(any(ref.startswith('A2:') for ref in sheet.merged))
            self.assertGreater(sheet.heights.get(2, 0), 15, 'the words\' row is tall enough to read')
            header, values = rr.table_values(table)
            values = wb.opening_order(header, values)
            for offset, row in enumerate(values, start=top + 1):
                for name in wb.glance_columns(laws)[:-2]:
                    expected, found = wb.cell_value(row[header.index(name)]), sheet.value(offset,
                                                                                          column_of(sheet, name, top))
                    if isinstance(expected, float):     # XlsxWriter writes 16 significant digits
                        self.assertAlmostEqual(found, expected, delta=1e-14 * max(1.0, abs(expected)), msg=name)
                    else:
                        self.assertEqual(found, expected, name)
            counts = sh.counts_at_two(table)
            a = row_of(sheet, 'E_901/A', tt.TOP)
            self.assertEqual((sheet.value(a, column_of(sheet, 'tests_at_plus_2', top)),
                              sheet.value(a, column_of(sheet, 'tests_at_minus_2', top))),
                             counts[('E_901/A', tt.TOP)])
            self.assertEqual(sheet.fill(a, column_of(sheet, 'MR1-T.rank', top)), wb.OWNERS_FILL[1:])
            self.assertEqual(sheet.fill(a, column_of(sheet, 'MR7.MAIN.Z.rank', top)), wb.AGREED_FILLS[0][1:])
            self.assertTrue(sheet.bold(a, column_of(sheet, 'MR7.MAIN.Z_low', top)))
            words = [str(sheet.value(r, 1)) for r in range(1, sheet.height + 1)]
            self.assertTrue(any('concern the whole track table' in word for word in words))
            self.assertIn(sh.KEY_WORDS, words)
        self.assertIn('MR17.EQ.Z.rank', wb.glance_columns(POWERBALL))
        self.assertNotIn('pb_hits', wb.glance_columns(OZLOTTO))

    def test_the_legends_explain_the_shading_and_every_column_of_at_a_glance(self):
        sheet = sheet_of(wb.write_legends, self.table, self.methods, name=wb.LEGENDS_SHEET)
        said = {sheet.value(row, 1): sheet.value(row, 2) for row in range(1, sheet.height + 1)}
        self.assertEqual(said['The rule'], sh.KEY_WORDS)
        self.assertEqual(said['The counts under each table'], sh.SCALE_WORDS)
        for name in wb.glance_columns(POWERBALL):
            self.assertIn(f'{name} ({wb.GLANCE_SHEET})', said)
        self.assertIn('XY (scatter) chart', said['Charting a running total (Draw detail)'])
        self.assertIn('MR5 and MR5.FROZEN figure', said['Never average a Z, a rank or a chance (Draw detail)'])


if __name__ == '__main__':
    unittest.main()
