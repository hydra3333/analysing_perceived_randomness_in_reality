"""Tests of the headline Z of the At a glance and Rankings sheets: its text colours, its reading and the colour key.

Each test is named for the rule it proves and plants the fault that rule must catch. All on invented tracks; no test
lets the real updater run. (The owner's decision, decision log entry 505; agreed by the reviewer with two wording
qualifications, entry 506; its colours and its place on At a glance revised by the owner, entry 510. Presentation
only: no value, rank, CSV or text report changes.)
"""
import unittest
from unittest import mock

from reporting import ranking_reports as rr, shading as sh, track_table as tt, workbook as wb
from test_research_reporting_measures import a_row, wins_of
from test_research_reporting_reports import OZLOTTO, POWERBALL, table_of
from test_research_reporting_shading import column_of, invented_methods, row_of, sheet_of, strong_tracks

# Each sheet's table, by the row its headings stand in.
SHEETS = ((wb.write_at_a_glance, wb.GLANCE_SHEET, wb.GLANCE_TOP + 1), (wb.write_rankings, wb.RANKINGS_SHEET, 1))


def tracks_of(laws) -> list:
    """Invented tracks of a game: E_901/A TOP with far more main hits than luck over 200 draws (shaded blue), its
    WORST ticket a little below luck, and an ordinary track."""
    hits = 10 if laws.powerball is not None else None
    divisions = len(laws.division_chances)
    return [a_row('E_901/A', tt.TOP, 200, 420, hits, wins_of(divisions)),
            a_row('E_901/A', tt.WORST, 200, 280, hits, wins_of(divisions)),
            a_row('E_901/B', tt.TOP, 200, 301, hits, wins_of(divisions)),
            a_row('E_901/B', tt.WORST, 200, 299, hits, wins_of(divisions))]


def words_below(sheet) -> list:
    """(words, text colour) of every line in the first column of a sheet, top to bottom."""
    return [(sheet.value(row, 1), sheet.font_colour(row, 1)) for row in range(1, sheet.height + 1)
            if sheet.kind(row, 1) == 'words']


def luminance(colour: str) -> float:
    """The relative luminance of a colour '#RRGGBB' (WCAG 2)."""
    parts = []
    for place in (1, 3, 5):
        value = int(colour[place:place + 2], 16) / 255
        parts.append(value / 12.92 if value <= 0.04045 else ((value + 0.055) / 1.055) ** 2.4)
    return 0.2126 * parts[0] + 0.7152 * parts[1] + 0.0722 * parts[2]


def contrast(text: str, fill: str) -> float:
    """The contrast ratio of a text colour on a fill (WCAG 2)."""
    lighter, darker = sorted((luminance(text), luminance(fill)), reverse=True)
    return (lighter + 0.05) / (darker + 0.05)


class TheColours(unittest.TestCase):
    """The headline Z's cells and headings, both ends, in their text colours on At a glance and Rankings only."""

    def test_each_game_names_its_headline_and_powerball_its_cross_check(self):
        self.assertEqual(wb.headline_fonts(POWERBALL), {'MR17.EQ.Z_low': '#AA2200', 'MR17.EQ.Z_high': '#AA2200',
                                                        'MR7.MAIN.Z_low': '#005B94', 'MR7.MAIN.Z_high': '#005B94'})
        self.assertEqual(wb.headline_fonts(OZLOTTO), {'MR7.MAIN.Z_low': '#AA2200', 'MR7.MAIN.Z_high': '#AA2200'})
        self.assertEqual(wb.HEADLINE_COLOUR_NAMES, ('dark red', 'dark blue'))

    def test_at_a_glance_puts_the_headline_z_together_just_before_the_divisions_and_keeps_each_rank(self):
        for laws, expected in ((POWERBALL, ['MR17.EQ.Z_low', 'MR17.EQ.Z_high', 'MR7.MAIN.Z_low', 'MR7.MAIN.Z_high']),
                               (OZLOTTO, ['MR7.MAIN.Z_low', 'MR7.MAIN.Z_high'])):
            names = wb.glance_columns(laws)
            first = names.index('MR0.W1')
            self.assertEqual(names[first - len(expected):first], expected, laws.game_id)
            self.assertEqual(names[first - len(expected) - 1], 'prize_luck', laws.game_id)
            self.assertEqual(len(names), len(set(names)), 'each column once')
            self.assertGreater(names.index('MR7.MAIN.Z.rank'), names.index('MR1-T.rank'), 'the rank stays')
            for name in ('MR1.Z_low', 'MR1.Z_high'):
                self.assertEqual(names.index(name), names.index('MR1.Z.rank') + 1 + name.endswith('high'))
        self.assertGreater(wb.glance_columns(POWERBALL).index('MR17.EQ.Z.rank'),
                           wb.glance_columns(POWERBALL).index('MR7.PB.Z_high'))
        rankings = [column.name for column in rr.column_definitions(POWERBALL)]
        self.assertLess(rankings.index('MR7.MAIN.Z_high'), rankings.index('MR7.MAIN.Z.rank'),
                        'Rankings keeps its order')

    def test_the_headline_cells_and_headings_take_their_colour_and_no_other_cell_does(self):
        for laws in (POWERBALL, OZLOTTO):
            table = table_of(laws, tracks_of(laws))
            fonts = wb.headline_fonts(laws)
            for writer, name, top in SHEETS:
                sheet = sheet_of(writer, table, name=name)
                headings = sheet.row(top)
                for column, heading in enumerate(headings, start=1):
                    expected = fonts[heading][1:] if heading in fonts else None
                    for row in range(top, top + 1 + len(table.measured)):
                        self.assertEqual(sheet.font_colour(row, column), expected, (laws.game_id, name, heading, row))

    def test_the_colour_leaves_each_fill_and_bold_as_the_shading_has_them(self):
        table = table_of(POWERBALL, tracks_of(POWERBALL))
        shades, _ = sh.track_shades(table)
        for writer, name, top in SHEETS:
            sheet = sheet_of(writer, table, name=name)
            for track, readout in (('E_901/A', tt.TOP), ('E_901/B', tt.TOP)):
                row = row_of(sheet, track, readout)
                for heading in wb.headline_fonts(POWERBALL):
                    column = column_of(sheet, heading, top)
                    shade = shades[(track, readout)].get(wb.z_measure(heading))
                    found = shade.properties() if shade is not None else {}
                    fill = found.get('bg_color')
                    if fill is None and name == wb.RANKINGS_SHEET:
                        fill = wb.column_fills(POWERBALL)[heading]
                    self.assertEqual(sheet.fill(row, column), fill[1:] if fill else None, (name, track, heading))
                    self.assertEqual(sheet.bold(row, column), found.get('bold', False), (name, track, heading))
            strong = row_of(sheet, 'E_901/A', tt.TOP)
            column = column_of(sheet, 'MR7.MAIN.Z_low', top)
            self.assertEqual((sheet.fill(strong, column), sheet.font_colour(strong, column)),
                             (sh.BLUE_FILL[1:], wb.HEADLINE_COLOURS[1][1:]), name)

    def test_the_methods_sheet_has_no_headline_colour(self):
        table = table_of(POWERBALL, strong_tracks())
        sheet = sheet_of(wb.write_methods, invented_methods(table), name=wb.METHODS_SHEET)
        for row in range(1, sheet.height + 1):
            for column in range(1, sheet.width + 1):
                self.assertNotIn(sheet.font_colour(row, column), [colour[1:] for colour in wb.HEADLINE_COLOURS])

    def test_a_headline_measure_with_no_z_columns_is_refused(self):
        with mock.patch.dict(wb.HEADLINE_Z, {'OZLOTTO': ('MR7.PB',)}):
            with self.assertRaises(wb.WorkbookFault):
                wb.headline_fonts(OZLOTTO)

    def test_the_colours_can_be_read_on_every_fill_a_z_cell_can_have(self):
        fills = ['#FFFFFF', '#D9D9D9', *wb.GROUP_FILLS, *sh.SHADE_FILLS.values(), sh.BLUE_FILL]
        for colour in wb.HEADLINE_COLOURS:
            for fill in fills:
                self.assertGreaterEqual(contrast(colour, fill), 3.3, (colour, fill))
            self.assertGreaterEqual(contrast(colour, '#FFFFFF'), 7.0, colour)
            self.assertGreaterEqual(contrast(colour, '#000000'), 2.9, (colour, 'stands apart from black text'))


class TheWords(unittest.TestCase):
    """How to read the headline Z, under both tables in its colours; the colour key under At a glance; the
    Legends."""

    def test_under_both_tables_how_to_read_the_headline_z_in_its_colours(self):
        for laws in (POWERBALL, OZLOTTO):
            table = table_of(laws, tracks_of(laws))
            lines = wb.headline_lines(laws, table.tracks_with_scores)
            for writer, name, _ in SHEETS:
                below = words_below(sheet_of(writer, table, name=name))
                expected = [(words, colour[1:]) for words, colour in lines]
                start = below.index(expected[0])
                self.assertEqual(below[start:start + len(expected)], expected, (laws.game_id, name))
                self.assertIn((sh.KEY_WORDS, None), below, 'the shading lines follow')
                self.assertLess(start, below.index((sh.KEY_WORDS, None)))

    def test_the_words_carry_the_reviewers_qualifications(self):
        for laws, headline in ((POWERBALL, 'MR17.EQ.Z'), (OZLOTTO, 'MR7.MAIN.Z')):
            said = ' '.join(words for words, _ in wb.headline_lines(laws, 80))
            self.assertIn(f'THE HEADLINE Z (dark red text): {headline}', said)
            self.assertIn('A blue fill is the rare alarm', said)
            self.assertIn('about 1 time in 22 (about 3.6 of the 80 tracks with scores here)', said)
            self.assertIn('about 1 time in 370', said)
            self.assertIn('ideal references for scale, not calibrated expectations', said)
            self.assertIn('a particularly interesting potential predictive pattern; the reverse, a potential '
                          'inverse-predictive pattern', said)
            self.assertIn('not a finding', said)
        checks = [line for line in wb.headline_lines(POWERBALL, 80)
                  if line[0].startswith('THE MAIN-BARREL CROSS-CHECK (dark blue text): MR7.MAIN.Z')]
        self.assertEqual(len(checks), 1)
        self.assertEqual(checks[0][1], wb.HEADLINE_COLOURS[1])
        self.assertIn('contributes equally to the fair-draw variance of MR17.EQ', checks[0][0])
        self.assertIn('may appear weaker there than in MR7.MAIN.Z', checks[0][0])
        self.assertFalse(any('CROSS-CHECK' in words for words, _ in wb.headline_lines(OZLOTTO, 80)))
        self.assertTrue(all(colour == wb.HEADLINE_COLOURS[0] for words, colour in wb.headline_lines(OZLOTTO, 80)))

    def test_the_scale_figures_are_those_of_an_ideal_normal_figure_and_none_without_tracks(self):
        self.assertEqual((wb.one_in(sh.REFERENCE_CHANCES[0]), wb.one_in(sh.REFERENCE_CHANCES[-1])), (22, 370))
        said = ' '.join(words for words, _ in wb.headline_lines(POWERBALL, 0))
        self.assertNotIn('tracks with scores here', said)
        self.assertIn('about 1 time in 22, and beyond 3', said)

    def test_the_colour_key_stands_under_at_a_glance_only(self):
        for laws in (POWERBALL, OZLOTTO):
            table = table_of(laws, tracks_of(laws))
            key = wb.colour_key_lines(laws)
            glance = [words for words, _ in words_below(sheet_of(wb.write_at_a_glance, table, name=wb.GLANCE_SHEET))]
            start = glance.index(key[0])
            self.assertEqual(glance[start:start + len(key)], key)
            rankings = [words for words, _ in words_below(sheet_of(wb.write_rankings, table, name=wb.RANKINGS_SHEET))]
            self.assertNotIn(key[0], rankings)
            said = ' '.join(key)
            for words in ('Yellow: MR1-T.rank', 'Orange', 'Dark red TEXT: the headline Z',
                          'Dark red text does not mean an adverse result', 'Blue FILL of a Z cell: the rare '
                          'statistical alarm', 'They are not findings and select nothing'):
                self.assertIn(words, said)
        self.assertIn('Pink: MR17.EQ.Z.rank', ' '.join(wb.colour_key_lines(POWERBALL)))
        self.assertIn('Dark blue TEXT: the main-barrel cross-check, MR7.MAIN.Z',
                      ' '.join(wb.colour_key_lines(POWERBALL)))
        self.assertNotIn('Pink', ' '.join(wb.colour_key_lines(OZLOTTO)))
        self.assertNotIn('Dark blue', ' '.join(wb.colour_key_lines(OZLOTTO)))
        self.assertNotIn('orange and pink are the agreed sorts', wb.GLANCE_WORDS)
        self.assertIn(f'the headline Z ({wb.HEADLINE_COLOUR_NAMES[0]} text)', wb.GLANCE_WORDS,
                      'the words at the top name the headline\'s colour')

    def test_the_legends_explain_the_headline_z_and_its_colours(self):
        for laws in (POWERBALL, OZLOTTO):
            table = table_of(laws, tracks_of(laws))
            sheet = sheet_of(wb.write_legends, table, invented_methods_of(table), name=wb.LEGENDS_SHEET)
            said = {sheet.value(row, 1): sheet.value(row, 2) for row in range(1, sheet.height + 1)}
            self.assertEqual(said['The headline Z'],
                             ' '.join(words for words, _ in wb.headline_lines(laws, table.tracks_with_scores)))
            self.assertIn(f'Dark red text (At a glance and Rankings): the Z_low and Z_high cells, and their '
                          f'headings, of {wb.HEADLINE_Z[laws.game_id][0]}.Z, the headline Z', said['The colours'])
            self.assertEqual('Dark blue text (At a glance' in said['The colours'], laws is POWERBALL)
            self.assertIn(wb.NOT_ADVERSE_WORDS, said['The colours'])
            self.assertIn('Blue text is not the blue fill', said['The colours'])


def invented_methods_of(table):
    """Invented methods for the Legends: one for each TOP track of the table, with no figures."""
    from reporting import method_table as mt
    rows = [item.row for item in table.measured if item.row.readout == tt.TOP]
    methods = [mt.MethodRow(top=row, worst_main_hits=0, figures={}) for row in rows]
    return mt.MethodTable(laws=table.laws, records=table.records, draw=table.draw, methods=methods,
                          placings=mt.rank_all(table.laws, methods), tests_in_scope=table.tests_in_scope)


if __name__ == '__main__':
    unittest.main()
