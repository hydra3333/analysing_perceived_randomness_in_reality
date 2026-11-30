"""Tests of slice P2-S3 of the reporting work: the two Draw detail sheets, their block column and running totals.

Each test is named for the rule it proves and plants the fault that rule must catch. All on records made by hand
and invented trees; no test lets the real updater run.
(doc/Predictive_Randomness_Reporting_Phase_2_Addition_v0_3.md, RAT-92, sections 4 and 4.2; its amendment A1,
RAT-95, doc/Predictive_Randomness_Reporting_Phase_2_Amendment_A1_v0_2.md, section 4.)
"""
import tempfile
import unittest
from dataclasses import replace
from fractions import Fraction as F
from pathlib import Path

import research_fixtures as fx
import xlsx_read
from reporting import draw_detail as dd, fair_laws as fl, track_table as tt, workbook as wb
from test_research_reporting_measures import a_state, plain, some_records
from test_research_reporting_workbook import GAMES, LAST, tables_at

POWERBALL, OZLOTTO = fl.laws_of_game('POWERBALL'), fl.laws_of_game('OZLOTTO')


def gappy(game_id: str = 'POWERBALL'):
    """Records made by hand of one method with gaps: scored at 1150, 1154 and 1155 (made before its result) and
    1157; no forecast at 1151 (with a stray score line, which must not count); a forecast not scored at 1152; no
    line at 1153; retired from 1157, so 1157 is not counted. Results on file through 1158."""
    lines = {1150: plain(2, 1), 1151: ('no forecast', 'INSUFFICIENT_HISTORY'), 1152: ('not scored',),
             1154: ('scored', 3, 0, 1, 0, 0, 0, True), 1155: plain(0, 2, after=False), 1157: plain(7, 7)}
    state = a_state('E_901/A', 1150, lines, retired_from=1157, reason='a test', game_id=game_id)
    state.score_contents[1151] = dict(state.score_contents[1150], target=1151)
    if game_id == 'OZLOTTO':
        for draw, score in state.score_contents.items():
            score['supplementary_matches'] = {'top': draw % 2, 'worst': 1 - draw % 2}
    return some_records([state], 1158, game_id)


def detail_of(records, laws, draw: int = 1158) -> list:
    """The tracks' detail rows of records made by hand, as dictionaries by column name."""
    header, rows = dd.track_values(laws, records, tt.TrackTable(records).through(draw))
    return [dict(zip(header, row)) for row in rows]


class TheBlocks(unittest.TestCase):
    """RAT-92 4.2: a block of 50 draws, anchored at multiples of 50, named by its range."""

    def test_a_draw_falls_in_the_block_of_fifty_anchored_at_a_multiple_of_fifty(self):
        for draw, block in ((1550, '1550-1599'), (1599, '1550-1599'), (1600, '1600-1649'), (1593, '1550-1599'),
                            (1, '0-49'), (49, '0-49'), (50, '50-99')):
            self.assertEqual(dd.block_of(draw), block, draw)


class TheTracksSheet(unittest.TestCase):
    """One row for each scored draw of each track; the running totals at its own scored draws alone."""

    def test_a_track_has_a_row_at_each_counted_scored_draw_and_none_at_a_gap(self):
        rows = detail_of(gappy(), POWERBALL)
        self.assertEqual([(row['readout'], row['draw']) for row in rows],
                         [('TOP', 1150), ('TOP', 1154), ('TOP', 1155), ('WORST', 1150), ('WORST', 1154),
                          ('WORST', 1155)], 'no row for no forecast, a forecast not scored, no line or a retirement')
        self.assertEqual([row['made'] for row in rows[:3]], ['after', 'after', 'before'])
        self.assertEqual([row['block'] for row in rows[:3]], ['1150-1199'] * 3)
        self.assertEqual([(row['main_hits'], row['powerball_hit'], row['division']) for row in rows[:3]],
                         [(2, 0, 0), (3, 1, 0), (0, 0, 0)])

    def test_the_running_totals_are_hits_less_luck_over_the_tracks_own_scored_draws_barrels_apart(self):
        rows = detail_of(gappy(), POWERBALL)
        main, powerball = POWERBALL.main_mean, POWERBALL.powerball
        self.assertEqual([row['main_above_luck_so_far'] for row in rows[:3]],
                         [2 - main, 5 - 2 * main, 5 - 3 * main], 'the draws not scored add no expectation')
        self.assertEqual([row['powerball_above_luck_so_far'] for row in rows[:3]],
                         [0 - powerball, 1 - 2 * powerball, 1 - 3 * powerball])
        self.assertEqual(rows[5]['main_above_luck_so_far'], 3 - 3 * main)
        self.assertIsInstance(rows[0]['main_above_luck_so_far'], F, 'exact, not rounded')

    def test_oz_lotto_shows_the_supplementary_matches_and_no_powerball_columns(self):
        rows = detail_of(gappy('OZLOTTO'), OZLOTTO)
        self.assertNotIn('powerball_hit', rows[0])
        self.assertNotIn('powerball_above_luck_so_far', rows[0])
        self.assertEqual([row['supplementary_matches'] for row in rows], [0, 0, 1, 1, 1, 0], 'each ticket its own')
        self.assertEqual(rows[2]['main_above_luck_so_far'], 5 - 3 * OZLOTTO.main_mean)

    def test_detail_that_does_not_add_up_to_the_track_table_is_refused(self):
        records = gappy()
        rows = tt.TrackTable(records).through(1158)
        for planted in (replace(rows[0], scored_count=rows[0].scored_count + 1),
                        replace(rows[0], main_hits=rows[0].main_hits + 1),
                        replace(rows[0], powerball_hits=rows[0].powerball_hits + 1)):
            with self.assertRaises(tt.TableFault):
                dd.track_values(POWERBALL, records, [planted] + rows[1:])

    def test_a_report_at_an_earlier_draw_has_only_the_draws_up_to_it(self):
        rows = detail_of(gappy(), POWERBALL, 1154)
        self.assertEqual([row['draw'] for row in rows], [1150, 1154, 1150, 1154])


class OnAnInventedTree(unittest.TestCase):
    """The two sheets made from an invented tree's stored lists, read back from the workbook."""

    @classmethod
    def setUpClass(cls):
        cls._temporary = tempfile.TemporaryDirectory()
        tree = fx.make_tree(Path(cls._temporary.name).resolve() / 'both')
        for game_id in GAMES:
            fx.write_results(tree, game_id, LAST[game_id])
        fx.add_toy_variant(tree, 'E_901', 'TOY_A_V1')
        fx.add_toy_variant(tree, 'E_901', 'TOY_B_V1', behaviour={'reverse': True})
        code, said = fx.run_job(tree, games=GAMES)
        assert code == 0, said
        cls.tree = tree
        cls.tables = {game_id: tables_at(tree, LAST[game_id], game_id) for game_id in GAMES}
        cls.books = {game_id: xlsx_read.Book(wb.workbook_bytes(*cls.tables[game_id])) for game_id in GAMES}

    @classmethod
    def tearDownClass(cls):
        cls._temporary.cleanup()

    def test_the_methods_rows_are_its_scored_draws_and_give_back_its_figures(self):
        for game_id in GAMES:
            _, methods = self.tables[game_id]
            header, rows = dd.method_values(methods)
            for method in methods.methods:
                mine = [dict(zip(header, row)) for row in rows if row[2] == method.top.identity]
                self.assertEqual(len(mine), method.top.scored_count)
                self.assertEqual([row['draw'] for row in mine], sorted(row['draw'] for row in mine))
                figures = method.figures
                for channel in ('MAIN', 'PB') if game_id == 'POWERBALL' else ('MAIN',):
                    self.assertEqual(sum(row[f'{channel}.mean_mid_rank'] for row in mine) / len(mine),
                                     figures[f'MR5.{channel}'].observed, 'MR5 is the mean of the draws\' mean ranks')
                    self.assertEqual(sum(row[f'{channel}.mean_frozen_place'] for row in mine) / len(mine),
                                     figures[f'MR5.FROZEN.{channel}'].observed)
                self.assertEqual(sum(row['MAIN.mean_frozen_place'] for row in mine) / len(mine),
                                 figures['MR5.FROZEN.MAIN'].observed)
                self.assertEqual(F(sum(row['MAIN.D'] for row in mine), len(mine)), figures['MR11.MAIN'].observed)
                self.assertAlmostEqual(sum(row['MAIN.MR10_gain'] for row in mine) / len(mine),
                                       figures['MR10.MAIN'].observed, places=12)
                self.assertAlmostEqual(sum(row['MAIN.MR10_BOTTOM_luck'] for row in mine) / len(mine),
                                       figures['MR10.BOTTOM.MAIN'].expected, places=12)
            self.assertEqual(any(name.startswith('PB.') for name in header), game_id == 'POWERBALL')

    def test_a_report_at_an_earlier_draw_has_each_methods_rows_only_up_to_that_draw(self):
        for game_id in GAMES:
            earlier = LAST[game_id] - 3
            table, methods = tables_at(self.tree, earlier, game_id)
            header, rows = dd.method_values(methods)
            self.assertTrue(rows)
            self.assertLessEqual(max(row[0] for row in rows), earlier)
            for method in methods.methods:
                self.assertEqual(sum(1 for row in rows if row[2] == method.top.identity), method.top.scored_count)
            header, rows = dd.track_values(table.laws, table.records, [item.row for item in table.measured])
            self.assertLessEqual(max(row[0] for row in rows), earlier)

    def test_the_sheets_hold_the_values_numbers_as_numbers_after_the_numbers_sheet(self):
        for game_id in GAMES:
            book = self.books[game_id]
            self.assertEqual(book.sheet_names[-2:], [wb.TRACK_DETAIL_SHEET, wb.METHOD_DETAIL_SHEET])
            table, methods = self.tables[game_id]
            for name, (header, rows) in ((wb.TRACK_DETAIL_SHEET, dd.track_values(
                    table.laws, table.records, [item.row for item in table.measured])),
                    (wb.METHOD_DETAIL_SHEET, dd.method_values(methods))):
                sheet = book.sheet(name)
                self.assertEqual(sheet.row(1), header)
                self.assertEqual(sheet.height, len(rows) + 1)
                for number, row in enumerate(rows, start=2):
                    for column, value in enumerate(row, start=1):
                        if isinstance(value, str):
                            self.assertEqual(sheet.value(number, column), value)
                        else:
                            self.assertAlmostEqual(sheet.value(number, column), float(value), places=12)

    def test_each_tracks_last_running_total_is_its_rankings_total_above_luck(self):
        table, _ = self.tables['POWERBALL']
        header, rows = dd.track_values(table.laws, table.records, [item.row for item in table.measured])
        for item in table.measured:
            row = item.row
            mine = [dict(zip(header, r)) for r in rows if (r[2], r[3]) == (row.identity, row.readout)]
            self.assertEqual(mine[-1]['main_above_luck_so_far'],
                             row.main_hits - row.scored_count * table.laws.main_mean)
            self.assertEqual(mine[-1]['powerball_above_luck_so_far'],
                             row.powerball_hits - row.scored_count * table.laws.powerball)

    def test_the_legends_explain_every_column_of_both_sheets_and_the_worked_examples(self):
        for game_id in GAMES:
            sheet = self.books[game_id].sheet(wb.LEGENDS_SHEET)
            said = {sheet.value(row, 1): sheet.value(row, 2) for row in range(1, sheet.height + 1)}
            laws = self.tables[game_id][0].laws
            for name, columns in ((wb.TRACK_DETAIL_SHEET, dd.track_columns(laws)),
                                  (wb.METHOD_DETAIL_SHEET, dd.method_columns(laws))):
                for column in columns:
                    self.assertIn(f'{column.name} ({name})', said)
            for title, _ in dd.WORKED_EXAMPLES:
                self.assertIn(f'{title} (Draw detail)', said)
            self.assertIn('nothing is filled in between them', said['Charting a running total (Draw detail)'])


if __name__ == '__main__':
    unittest.main()
