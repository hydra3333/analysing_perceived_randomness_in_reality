"""Tests of slice S4 of the reporting work: the workbook of a draw and the game's numbers worksheet.

Each test is named for the rule it proves and plants the fault that rule must catch. All on invented draws; no
test lets the real updater run. Workbooks are read back with the standard library alone (tests/xlsx_read.py): no
test needs Excel.
(doc/Predictive_Randomness_Reporting_Design_And_Specification_Amendment_A1_v0_5.md, RAT-74, A8.3, A10 and A15;
doc/Predictive_Randomness_Reporting_Numbers_Worksheets_Addition_v0_4.md, RAT-80, sections 3 to 8 and the readings
of section 10; the code plan v0.2 section 7.)
"""
import csv
import hashlib
import io
import json
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

import research_fixtures as fx
import xlsx_read
from reporting import fair_laws as fl, inventory, measures as ms, printouts, ranking_reports as rr, report_job
from reporting import track_table as tt, workbook as wb
from reporting.report_inputs import load_game
from research import method_flags
from test_research_reporting_job import command, held, ranked_draws, reports_folder, run_reports

GAMES = ('POWERBALL', 'OZLOTTO')
LAST = {'POWERBALL': 1160, 'OZLOTTO': 1490}
# The fills a cell can have in the numbers worksheet, as the reader gives them.
ACTUAL, FORECAST, NEXT = wb.ACTUAL_FILL[1:], wb.FORECAST_FILL[1:], wb.NEXT_FILL[1:]
GREEN, BLUE = wb.MAIN_MATCH_FILL[1:], wb.SUPPLEMENTARY_MATCH_FILL[1:]


def table_at(tree: Path, draw: int, game_id: str = fx.GAME) -> rr.Table:
    """The ranking table of a game of an invented tree through a draw, from its stored science (a coarse MR1
    grid, which changes only how tight MR1's bracket is)."""
    records, _ = load_game(tree, game_id)
    records.role = 'DEV'
    laws = fl.laws_of_game(game_id)
    rows = tt.TrackTable(records).through(draw)
    answers = fl.answer(laws, ms.requests_of(laws, rows), steps_per_bit=200)
    return rr.make_table(laws, records, draw, rows, answers)


def book_at(tree: Path, draw: int, game_id: str = fx.GAME) -> xlsx_read.Book:
    """The workbook of a draw, made and read back."""
    return xlsx_read.Book(wb.workbook_bytes(table_at(tree, draw, game_id)))


def drawn(tree: Path, game_id: str, draw: int) -> list:
    """The numbers of a draw as the accepted results file holds them, read here apart from the code under test."""
    text = (tree / 'source_data' / f'{game_id}_results_master.csv').read_text(encoding='ascii')
    row = next(row for row in csv.reader(io.StringIO(text)) if row[0] == str(draw))
    return [int(field) for field in row[2:]]


def close(value, wanted) -> bool:
    """Whether a number read back from a workbook is the wanted number to the 16 significant digits a workbook
    holds (XlsxWriter writes '%.16G'; the CSV holds every digit)."""
    return isinstance(value, float) and abs(value - wanted) <= 1e-15 * abs(wanted)


def columns_of(sheet) -> dict:
    """{heading: column} of the numbers worksheet, from its second heading row."""
    return {sheet.value(2, column): column for column in range(1, sheet.width + 1) if sheet.value(2, column)}


def rows_of(sheet) -> dict:
    """{(method, readout): row} of the numbers worksheet."""
    columns = columns_of(sheet)
    found = {}
    for row in range(3, sheet.height + 1):
        if sheet.value(row, columns['Readout']) in tt.READOUTS:
            found[(sheet.value(row, columns['Method ID']), sheet.value(row, columns['Readout']))] = row
    return found


def stored(tree: Path, variant: str, which: str, target: int, game_id: str = fx.GAME) -> dict:
    """The content of a method's stored forecast or score line for a target."""
    return next(line['content'] for line in fx.list_lines(tree, 'E_901', variant, which, game_id=game_id)
                if line['content']['target'] == target)


class BothGames(fx.JobCase):
    """A tree with both games, two toy methods, and one job run."""

    def both(self) -> Path:
        """The tree, after its job."""
        tree = fx.make_tree(self.root / 'both')
        for game_id in GAMES:
            fx.write_results(tree, game_id, LAST[game_id])
        fx.add_toy_variant(tree, 'E_901', 'TOY_A_V1')
        fx.add_toy_variant(tree, 'E_901', 'TOY_B_V1', behaviour={'reverse': True})
        code, said = fx.run_job(tree, games=GAMES)
        self.assertEqual(code, 0, said)
        return tree


class TheWorkbookOfADraw(BothGames):
    """A8.3: Rankings, Legends, Fair reference and the numbers worksheet; values, never formulas."""

    def test_it_has_the_four_sheets_one_table_and_no_formula_in_either_game(self):
        tree = self.both()
        for game_id in GAMES:
            book = book_at(tree, LAST[game_id], game_id)
            self.assertEqual(book.sheet_names, [wb.RANKINGS_SHEET, wb.LEGENDS_SHEET, wb.FAIR_SHEET,
                                                wb.NUMBERS_SHEET[game_id]])
            self.assertEqual(book.tables, 1)
            self.assertEqual(sum(book.sheet(name).formulas for name in book.sheet_names), 0)
        self.assertEqual(wb.NUMBERS_SHEET, {'POWERBALL': 'Powerball Numbers', 'OZLOTTO': 'OZLOTTO Numbers'})

    def test_the_rankings_sheet_holds_the_csvs_values_numbers_as_numbers_with_the_identity_columns_first(self):
        tree = self.both()
        for game_id in GAMES:
            table = table_at(tree, LAST[game_id], game_id)
            sheet = xlsx_read.Book(wb.workbook_bytes(table)).sheet(wb.RANKINGS_SHEET)
            rows = list(csv.DictReader(io.StringIO(rr.csv_report(table))))
            header = sheet.row(1)
            self.assertEqual(header[:2], ['line', 'readout'])
            self.assertEqual(sorted(header), sorted(rows[0]))
            self.assertEqual(sheet.frozen, (1, 2), 'the heading row and the two identity columns')
            self.assertEqual(sheet.height, len(rows) + 1)
            for number, row in enumerate(rows, start=2):
                for column, name in enumerate(header, start=1):
                    value, kind, text = sheet.value(number, column), sheet.kind(number, column), row[name]
                    try:
                        wanted = float(text)
                    except ValueError:
                        wanted = None
                    if wanted is not None and text not in ('inf', '-inf') and name != 'last_ten':
                        self.assertTrue(kind == 'number' and close(value, wanted), (game_id, name, value, wanted))
                    else:
                        self.assertEqual((kind, value), ('words', text), (game_id, name))

    def test_a_chance_no_number_can_hold_is_undefined_in_the_workbook_as_in_the_csv_with_its_logarithm(self):
        # The reviewer's item for S4 (H-2 v17): Excel and the CSV agree, and the logarithm is kept.
        import xlsxwriter
        from test_research_reporting_reports import POWERBALL, table_of
        from test_research_reporting_measures import a_row, wins_of
        table = table_of(POWERBALL, [a_row('E_901/A', tt.TOP, 60, 420, 60, wins_of(9, d1=60))])
        buffer = io.BytesIO()
        book = xlsxwriter.Workbook(buffer, {'in_memory': True})
        wb.write_rankings(book, table)
        book.close()
        sheet = xlsx_read.Book(buffer.getvalue()).sheet(wb.RANKINGS_SHEET)
        header = sheet.row(1)
        record = next(csv.DictReader(io.StringIO(rr.csv_report(table))))
        for name in ('MR4.C.1.P_up_low', 'MR4.C.1.P_up_high'):
            column = header.index(name) + 1
            self.assertEqual((sheet.kind(2, column), sheet.value(2, column), record[name]), ('words', '-', '-'))
        column = header.index('MR4.C.1.log_P_up_low') + 1
        self.assertEqual(sheet.kind(2, column), 'number')
        self.assertTrue(close(sheet.value(2, column), float(record['MR4.C.1.log_P_up_low'])))
        self.assertLess(sheet.value(2, column), -1000.0)
        column = header.index('MR4.C.1.Z_low') + 1
        self.assertTrue(close(sheet.value(2, column), float(record['MR4.C.1.Z_low'])), 'Z is kept')

    def test_the_legends_explain_every_column_measure_and_sort_each_sort_with_a_worked_example(self):
        tree = self.both()
        for game_id in GAMES:
            laws = fl.laws_of_game(game_id)
            sheet = book_at(tree, LAST[game_id], game_id).sheet(wb.LEGENDS_SHEET)
            pairs = [(sheet.value(row, 1), sheet.value(row, 2)) for row in range(1, sheet.height + 1)]
            explained = dict(pairs)
            for name, words in rr.fixed_columns(laws) + list(rr.TAIL_PARTS) + list(rr.RANK_PARTS):
                self.assertIn((name, words + '.'), pairs, name)
            said = explained['Numbers in this workbook']       # the reviewer's S4-C01
            for wanted in ('16 significant digits', 'Excel itself works with and shows about 15',
                           'sorting a value column yourself is not the same thing', 'a second key', 'MR0 is ordered by',
                           'provisional key', 'made from two columns', 'an exact tie'):
                self.assertIn(wanted, said)
            self.assertNotIn('only where two values agree', said)
            for measure in ms.measures_of(laws):        # MR0 and MR1-T name a measure and a sort: both are there
                self.assertTrue(any(name == measure.identity and measure.meaning in words for name, words in pairs),
                                measure.identity)
            for sort in ms.sorts_of(laws):
                self.assertTrue(any(name == sort.identity and 'Worked example: ' in words for name, words in pairs),
                                sort.identity)
            everything = ' '.join(str(words) for _, words in pairs)
            self.assertIn('Never average sigmas, ranks or chances', everything)
            for line in wb.numbers_key(game_id, laws.powerball is not None):
                self.assertIn(line, everything)

    def test_the_fair_reference_gives_the_divisions_luck_and_the_yardsticks_as_numbers(self):
        tree = self.both()
        for game_id in GAMES:
            laws = fl.laws_of_game(game_id)
            table = table_at(tree, LAST[game_id], game_id)
            sheet = xlsx_read.Book(wb.workbook_bytes(table)).sheet(wb.FAIR_SHEET)
            found = {sheet.value(row, 1): (sheet.value(row, 2), sheet.kind(row, 2)) for row in range(1, sheet.height + 1)}
            for number, chance in enumerate(laws.division_chances, start=1):
                for name, wanted in ((f'Division {number}: chance a draw', float(chance)),
                                     (f'Division {number}: one in', float(1 / chance))):
                    self.assertTrue(found[name][1] == 'number' and close(found[name][0], wanted), name)
            self.assertTrue(close(found['Main hits'][0], float(laws.main_mean)))
            self.assertEqual('Powerball hits' in found, laws.powerball is not None)
            yard = ms.yardsticks(table.tracks_with_scores, table.tests_in_scope)
            self.assertTrue(any(kind == 'number' and close(value, yard['game_both_ends'])
                                for value, kind in found.values()))
            self.assertIn('not error bounds', found['What they are'][0])

    def test_the_fair_reference_states_the_games_rules_from_the_engines_own_rule_and_no_table_of_its_own(self):
        # The reviewer's S4-C02 (A8.3: "the game's rules"). The expected words are written here by hand from the
        # operators' rules; the code under test derives them from evaluation.divisions.
        wanted = {
            'POWERBALL': ['Division 1: 7 main numbers and the Powerball',
                          'Division 2: 7 main numbers without the Powerball',
                          'Division 3: 6 main numbers and the Powerball',
                          'Division 4: 6 main numbers without the Powerball',
                          'Division 5: 5 main numbers and the Powerball',
                          'Division 6: 4 main numbers and the Powerball',
                          'Division 7: 5 main numbers without the Powerball',
                          'Division 8: 3 main numbers and the Powerball',
                          'Division 9: 2 main numbers and the Powerball'],
            'OZLOTTO': ['Division 1: 7 main numbers',
                        'Division 2: 6 main numbers and at least 1 supplementary number',
                        'Division 3: 6 main numbers and no supplementary number',
                        'Division 4: 5 main numbers and at least 1 supplementary number',
                        'Division 5: 5 main numbers and no supplementary number',
                        'Division 6: 4 main numbers',
                        'Division 7: 3 main numbers and at least 1 supplementary number']}
        tree = self.both()
        for game_id in GAMES:
            self.assertEqual([wb.qualification_words(game_id, number) for number in range(1, len(wanted[game_id]) + 1)],
                             wanted[game_id])
            sheet = book_at(tree, LAST[game_id], game_id).sheet(wb.FAIR_SHEET)
            pairs = [(sheet.value(row, 1), sheet.value(row, 2)) for row in range(1, sheet.height + 1)]
            self.assertEqual([words for name, words in pairs if name == 'Wins'], wanted[game_id])
            found = dict(pairs)
            self.assertIn('at most one division', found['A prize'])
        self.assertIn('drawn from a barrel of 35 (1 to 35), and 1 Powerball from a separate barrel of 20',
                      dict(wb.rule_lines('POWERBALL'))['A draw'])
        self.assertIn('drawn from a barrel of 47 (1 to 47), and then 3 supplementary numbers from the 40 that remain',
                      dict(wb.rule_lines('OZLOTTO'))['A draw'])
        self.assertIn('no supplementary numbers of its own', dict(wb.rule_lines('OZLOTTO'))['A ticket'])

    def test_the_same_records_give_the_same_bytes_with_a_fixed_creation_time_and_no_time_of_making(self):
        tree = self.both()
        first, second = (wb.workbook_bytes(table_at(tree, LAST['POWERBALL'])) for _ in range(2))
        self.assertEqual(hashlib.sha256(first).hexdigest(), hashlib.sha256(second).hexdigest())
        self.assertIn('2026-01-01T00:00:00Z', xlsx_read.Book(first).created)
        self.assertEqual(xlsx_read.Book(first).created.count('2026-01-01T00:00:00Z'), 2, 'created and modified')


class TheNumbersWorksheet(BothGames):
    """RAT-80: the numbers drawn beside each method's stored forecast, its stored division, and its next forecast."""

    def test_two_bold_heading_rows_each_groups_draw_number_above_it_and_won_above_division(self):
        tree = self.both()
        wanted = {'POWERBALL': (['Method ID', 'Method name', 'Readout'] + [f'Actual {n}' for n in range(1, 8)]
                                + ['Actual PB'] + [f'Forecast {n}' for n in range(1, 8)] + ['Forecast PB', 'Division']
                                + [f'Next {n}' for n in range(1, 8)] + ['Next PB', 'Current status', 'Next status']),
                  'OZLOTTO': (['Method ID', 'Method name', 'Readout'] + [f'Actual {n}' for n in range(1, 8)]
                              + ['Supp 1', 'Supp 2', 'Supp 3'] + [f'Forecast {n}' for n in range(1, 8)] + ['Division']
                              + [f'Next {n}' for n in range(1, 8)] + ['Current status', 'Next status'])}
        for game_id in GAMES:
            draw = LAST[game_id]
            sheet = book_at(tree, draw, game_id).sheet(wb.NUMBERS_SHEET[game_id])
            columns = columns_of(sheet)
            self.assertEqual([name for name in sheet.row(2) if name], wanted[game_id])
            self.assertIsNone(sheet.value(2, 1), 'a separator column comes first')
            self.assertEqual(sheet.value(1, columns['Method ID']),
                             f'{game_id} Current Draw: {draw}    {game_id} Next Draw: {draw + 1}')
            self.assertEqual((sheet.value(1, columns['Actual 1']), sheet.value(1, columns['Forecast 1']),
                              sheet.value(1, columns['Division']), sheet.value(1, columns['Next 1'])),
                             (draw, draw, 'Won', draw + 1))
            self.assertEqual(len(sheet.merged), 4, 'the identifying text and the three groups of numbers')
            last_actual = 'Actual PB' if game_id == 'POWERBALL' else 'Supp 3'
            spans = {xlsx_read.place_of(merge.split(':')[0])[1]: xlsx_read.place_of(merge.split(':')[1])[1]
                     for merge in sheet.merged}
            self.assertEqual(spans[columns['Actual 1']], columns[last_actual])
            self.assertEqual(spans[columns['Method ID']], columns['Readout'])
            for column in columns.values():
                self.assertTrue(sheet.bold(2, column), column)
            self.assertTrue(sheet.bold(1, columns['Method ID']) and sheet.bold(1, columns['Division']))
            self.assertEqual(sheet.frozen, (2, columns['Readout']), 'both heading rows and the method\'s columns')
            under = [sheet.value(row, columns['Method ID']) for row in range(3, sheet.height + 1)]
            for line in wb.numbers_key(game_id, game_id == 'POWERBALL'):
                self.assertIn(line, under, 'the key is under the rows')

    def test_the_actual_numbers_are_in_the_files_own_order_on_every_row_never_sorted(self):
        tree = self.both()
        for game_id in GAMES:
            draw = LAST[game_id]
            numbers = drawn(tree, game_id, draw)
            self.assertNotEqual(numbers[:7], sorted(numbers[:7]), 'the invented draw is not in rising order')
            sheet = book_at(tree, draw, game_id).sheet(wb.NUMBERS_SHEET[game_id])
            columns = columns_of(sheet)
            first = columns['Actual 1']
            for row in rows_of(sheet).values():
                self.assertEqual([sheet.value(row, first + place) for place in range(len(numbers))], numbers)
                self.assertTrue(all(sheet.kind(row, first + place) == 'number' for place in range(len(numbers))))
                self.assertTrue(all(sheet.fill(row, first + place) == ACTUAL for place in range(len(numbers))))
            self.assertEqual(len(numbers), 8 if game_id == 'POWERBALL' else 10)

    def test_the_forecasts_are_the_stored_readouts_in_stored_order_for_this_draw_and_the_next(self):
        tree = self.both()
        for game_id in GAMES:
            draw = LAST[game_id] - 3
            sheet = book_at(tree, draw, game_id).sheet(wb.NUMBERS_SHEET[game_id])
            columns, rows = columns_of(sheet), rows_of(sheet)
            self.assertEqual(list(rows), [('E_901/TOY_A_V1', 'TOP'), ('E_901/TOY_A_V1', 'WORST'),
                                          ('E_901/TOY_B_V1', 'TOP'), ('E_901/TOY_B_V1', 'WORST')])
            for (identity, readout), row in rows.items():
                key = tt.SCORE_KEY[readout]
                for heading, target in (('Forecast', draw), ('Next', draw + 1)):
                    barrels = stored(tree, identity.split('/')[1], 'forecasts', target, game_id)['barrels']
                    shown = [sheet.value(row, columns[f'{heading} 1'] + place) for place in range(7)]
                    self.assertEqual(shown, barrels['MAIN'][key], 'as stored, not sorted')
                    if game_id == 'POWERBALL':
                        self.assertEqual([sheet.value(row, columns[f'{heading} PB'])], barrels['POWERBALL'][key])
                self.assertEqual(sheet.value(row, columns['Method name']), 'E_901 - a toy method')
            self.assertNotIn('Forecast PB', columns_of(book_at(tree, LAST['OZLOTTO'], 'OZLOTTO').sheet('OZLOTTO Numbers')))

    def test_the_division_is_the_stored_one_and_nought_is_a_scored_forecast_without_a_prize(self):
        tree = self.both()
        seen = set()
        for draw in range(LAST['POWERBALL'] - 10, LAST['POWERBALL'] + 1):
            sheet = book_at(tree, draw).sheet('Powerball Numbers')
            columns = columns_of(sheet)
            for (identity, readout), row in rows_of(sheet).items():
                division = stored(tree, identity.split('/')[1], 'scores', draw)['divisions'][tt.SCORE_KEY[readout]]
                self.assertEqual((sheet.value(row, columns['Division']), sheet.kind(row, columns['Division'])),
                                 (division, 'number'))
                seen.add(division)
        self.assertIn(0, seen, 'nought is written as the number 0, not left empty')

    def test_a_forecast_number_that_was_drawn_is_highlighted_wherever_it_stands_and_a_next_number_never(self):
        tree = self.both()
        highlighted = next_matches = 0
        for game_id in GAMES:
            for draw in range(LAST[game_id] - 8, LAST[game_id]):
                numbers, after = drawn(tree, game_id, draw), drawn(tree, game_id, draw + 1)
                sheet = book_at(tree, draw, game_id).sheet(wb.NUMBERS_SHEET[game_id])
                columns = columns_of(sheet)
                for row in rows_of(sheet).values():
                    for place in range(7):
                        column = columns['Forecast 1'] + place
                        number = sheet.value(row, column)
                        if number in numbers[:7]:
                            wanted = GREEN
                        elif game_id == 'OZLOTTO' and number in numbers[7:]:
                            wanted = BLUE
                        else:
                            wanted = FORECAST
                        self.assertEqual(sheet.fill(row, column), wanted, (game_id, draw, number))
                        highlighted += wanted != FORECAST
                        self.assertEqual(sheet.fill(row, columns['Next 1'] + place), NEXT)
                        next_matches += sheet.value(row, columns['Next 1'] + place) in after[:7]
                    if game_id == 'POWERBALL':
                        pick = sheet.value(row, columns['Forecast PB'])
                        self.assertEqual(sheet.fill(row, columns['Forecast PB']),
                                         GREEN if pick == numbers[7] else FORECAST)
                        self.assertEqual(sheet.fill(row, columns['Next PB']), NEXT)
        self.assertGreater(highlighted, 20, 'the invented draws must hold matches')
        self.assertGreater(next_matches, 20, 'next numbers that were then drawn exist, and none is highlighted')

    def test_a_match_across_barrels_is_no_match_and_a_supplementary_match_is_its_own_kind(self):
        main, powerball, supplementaries = [31, 4, 17, 22, 9, 35, 12], [6], [6, 40, 41]
        self.assertEqual(wb.match_kind('MAIN', 12, main, powerball, True), wb.MAIN_MATCH, 'the seventh place')
        self.assertIsNone(wb.match_kind('MAIN', 6, main, powerball, True), 'a main number equal to the Powerball')
        self.assertIsNone(wb.match_kind('POWERBALL', 4, main, powerball, True), 'a Powerball equal to a main number')
        self.assertEqual(wb.match_kind('POWERBALL', 6, main, powerball, True), wb.MAIN_MATCH)
        self.assertEqual(wb.match_kind('MAIN', 40, main, supplementaries, False), wb.SUPPLEMENTARY_MATCH)
        self.assertEqual(wb.match_kind('MAIN', 4, main, supplementaries, False), wb.MAIN_MATCH)
        self.assertIsNone(wb.match_kind('MAIN', 7, main, supplementaries, False))

    def test_a_method_with_no_forecast_a_retired_one_and_one_that_starts_next_draw_have_empty_cells_and_say_why(self):
        draw = 1158
        tree = self.tree(variants=('TOY_A_V1', ('TOY_F_V1', {'fail_at': [draw]}), ('TOY_R_V1', {'rotate': 2})))
        self.add_variant(tree, 'TOY_N_V1', behaviour={'rotate': 4}, minimum=draw + 1 - 1144)
        method_flags.write_retired(fx.method_folder(tree, 'E_901', 'TOY_R_V1'), {fx.GAME: draw - 1}, 'invented')
        code, said = fx.run_job(tree)
        self.assertEqual(code, 0, said)
        sheet = book_at(tree, draw).sheet('Powerball Numbers')
        columns, rows = columns_of(sheet), rows_of(sheet)

        def shown(variant: str, heading: str) -> list:
            """The kinds of a row's eight cells of one group, for the method's TOP row."""
            row = rows[(f'E_901/{variant}', 'TOP')]
            return [sheet.kind(row, columns[f'{heading} 1'] + place) for place in range(8)]

        def said_of(variant: str) -> tuple:
            """(current status, next status, the division cell's kind) of the method's TOP row."""
            row = rows[(f'E_901/{variant}', 'TOP')]
            return (sheet.value(row, columns['Current status']), sheet.value(row, columns['Next status']),
                    sheet.kind(row, columns['Division']))

        self.assertEqual(said_of('TOY_A_V1'), (wb.MADE_AFTER, wb.MADE_AFTER, 'number'))
        self.assertEqual((shown('TOY_F_V1', 'Forecast'), shown('TOY_F_V1', 'Next')), (['blank'] * 8, ['number'] * 8))
        self.assertEqual(said_of('TOY_F_V1'), ('no forecast: method failed', wb.MADE_AFTER, 'blank'))
        self.assertEqual((shown('TOY_R_V1', 'Forecast'), shown('TOY_R_V1', 'Next')), (['blank'] * 8, ['blank'] * 8))
        self.assertEqual(said_of('TOY_R_V1'), (f'retired from draw {draw - 1}', f'retired from draw {draw - 1}', 'blank'))
        self.assertEqual((shown('TOY_N_V1', 'Forecast'), shown('TOY_N_V1', 'Next')), (['blank'] * 8, ['number'] * 8))
        self.assertEqual(said_of('TOY_N_V1'), (f'first target is draw {draw + 1}', wb.MADE_AFTER, 'blank'))
        self.assertEqual(sheet.fill(rows[('E_901/TOY_F_V1', 'TOP')], columns['Forecast 1']), FORECAST,
                         'an empty cell keeps its group\'s colour')
        rankings = xlsx_read.Book(wb.workbook_bytes(table_at(tree, draw))).sheet(wb.RANKINGS_SHEET)
        self.assertNotIn('E_901/TOY_N_V1', [rankings.value(row, 1) for row in range(2, rankings.height + 1)],
                         'a method whose first target is the next draw is in the numbers sheet only')
        latest = book_at(tree, fx.LAST_AT_START).sheet('Powerball Numbers')
        row = rows_of(latest)[('E_901/TOY_A_V1', 'TOP')]
        self.assertEqual(latest.value(row, columns_of(latest)['Next status']), wb.MADE_BEFORE)

    def test_the_status_says_a_forecast_not_scored_and_one_not_yet_made(self):
        facts = SimpleNamespace(status='FORECAST', reason=None, result_on_file=False, sets=None)
        state = SimpleNamespace(status=SimpleNamespace(withdrawn_from=None), first_target=1147,
                                targets={1160: facts}, score_contents={})
        self.assertEqual(wb.status_of(state, 1160, True), f'{wb.MADE_BEFORE}; {wb.NOT_SCORED}')
        self.assertEqual(wb.status_of(state, 1160, False), wb.MADE_BEFORE)
        self.assertEqual(wb.status_of(state, 1161, False), wb.NOT_YET_MADE)
        # A forecast still held for a draw the method is retired from is not shown (RAT-80 section 6).
        facts.sets = {'MAIN': {'top': (3, 1, 2, 4, 5, 6, 7)}, 'POWERBALL': {'top': (9,)}}
        self.assertEqual(wb.forecast_of(state, 1160, 'TOP', True), ([3, 1, 2, 4, 5, 6, 7], 9))
        state.status.withdrawn_from = 1160
        self.assertEqual(wb.forecast_of(state, 1160, 'TOP', True), (None, None))
        self.assertEqual(wb.status_of(state, 1160, True), 'retired from draw 1160')
        state.status.withdrawn_from = None
        short = SimpleNamespace(status='NO_FORECAST', reason='INSUFFICIENT_HISTORY', result_on_file=True, sets=None)
        state.targets[1161] = short
        self.assertEqual(wb.status_of(state, 1161, False), 'no forecast: too little history')

    def test_a_draw_that_is_not_on_file_or_a_line_that_is_not_numbers_is_refused(self):
        tree = self.both()
        records, _ = load_game(tree, 'POWERBALL')
        with self.assertRaises(wb.WorkbookFault):
            wb.actual_numbers(records.results, LAST['POWERBALL'] + 1)
        lines = records.results.raw.split(b'\n')
        lines[-2] = lines[-2].replace(b',', b',x', 3)
        broken = SimpleNamespace(game_id='POWERBALL', first_draw=records.results.first_draw,
                                 last_draw=records.results.last_draw, raw=b'\n'.join(lines))
        with self.assertRaises(wb.WorkbookFault) as refused:
            wb.actual_numbers(broken, LAST['POWERBALL'])
        self.assertIn('cannot be read as numbers', str(refused.exception))


class WhichWorkbooksAreKept(fx.JobCase):
    """A8.3 and A10: the latest draw's workbook and those asked for; currency; the workbook that is held open."""

    def workbooks(self, tree: Path) -> list:
        """The draws that have a workbook on disk."""
        folder = reports_folder(tree) / rr.RANKINGS_FOLDER
        return sorted(int(path.parent.name[1:]) for path in folder.rglob('*.xlsx'))

    def test_a_job_that_catches_up_several_draws_keeps_one_workbook_the_latest_draws(self):
        tree = self.tree()
        fx.run_job(tree)
        self.assertEqual(self.workbooks(tree), [fx.LAST_AT_START])
        fx.write_results(tree, fx.GAME, fx.LAST_AFTER_NEW)
        code, said = fx.run_job(tree)
        self.assertEqual(code, 0, said)
        self.assertEqual(self.workbooks(tree), [fx.LAST_AFTER_NEW], 'the earlier latest draw\'s workbook is removed')
        self.assertEqual(ranked_draws(tree), list(range(fx.LAST_AT_START, fx.LAST_AFTER_NEW + 1)))

    def test_a_workbook_asked_for_by_draw_n_is_kept_when_a_newer_draw_arrives(self):
        tree = self.tree()
        fx.run_job(tree)
        command(tree, 'DRAW', '1152', '--game', fx.GAME)
        command(tree, 'DRAW', str(fx.LAST_AT_START), '--game', fx.GAME)
        fx.write_results(tree, fx.GAME, fx.LAST_AT_START + 1)
        fx.run_job(tree)
        self.assertEqual(self.workbooks(tree), [1152, fx.LAST_AT_START, fx.LAST_AT_START + 1])

    def test_all_with_workbooks_makes_one_for_every_scored_draw_and_all_alone_keeps_those_asked_for(self):
        tree = self.tree()
        fx.run_job(tree)
        command(tree, 'DRAW', '1152', '--game', fx.GAME)
        code, said = command(tree, 'ALL', '--game', fx.GAME)
        self.assertEqual(code, report_job.EXIT_DONE, said)
        self.assertEqual(self.workbooks(tree), [1152, fx.LAST_AT_START], 'ALL alone makes no other workbook')
        code, said = command(tree, 'ALL', '--workbooks', '--game', fx.GAME)
        self.assertEqual(code, report_job.EXIT_DONE, said)
        self.assertEqual(self.workbooks(tree), list(range(fx.FIRST_TOY_TARGET, fx.LAST_AT_START + 1)))

    def test_a_forecast_added_for_the_next_draw_makes_that_workbook_again_and_leaves_the_text_and_csv(self):
        # RAT-80 reading 7: the inventory is put back to before the forecast for the next draw was added.
        from research import variant_lists
        tree = self.tree()
        fx.run_job(tree)
        command(tree, 'DRAW', '1152', '--game', fx.GAME)
        forecasts, _ = variant_lists.variant_list_paths(tree, fx.GAME, 'E_901', 'TOY_A_V1')
        data = forecasts.read_bytes()
        before = data[:data.rindex(b'\r\n', 0, len(data) - 2) + 2]
        path = inventory.inventory_path(reports_folder(tree))
        document = json.loads(path.read_bytes())
        document['lists']['E_901/TOY_A_V1']['forecasts'] = [len(before), hashlib.sha256(before).hexdigest()]
        path.write_bytes(json.dumps(document).encode('ascii'))
        with mock.patch.object(wb, 'workbook_bytes', wraps=wb.workbook_bytes) as books, \
                mock.patch.object(rr, 'csv_report', wraps=rr.csv_report) as tables, \
                mock.patch.object(rr, 'text_report', wraps=rr.text_report) as texts:
            code, said = run_reports(tree, (fx.GAME,))
        self.assertEqual(code, report_job.EXIT_DONE, said)
        self.assertEqual([call.args[0].draw for call in books.call_args_list], [fx.LAST_AT_START],
                         'the workbook through the draw before the added forecast, and no other')
        self.assertEqual((tables.call_count, texts.call_count), (0, 0))

    def test_a_workbook_excel_holds_open_is_left_listed_not_current_named_and_put_right_at_the_next_run(self):
        tree = self.tree()
        fx.run_job(tree)
        name = rr.workbook_name(fx.GAME, fx.LAST_AT_START)
        held_open = (reports_folder(tree) / name).read_bytes()
        method_flags.write_retired(fx.method_folder(tree, 'E_901', 'TOY_B_V1'), {fx.GAME: 1159}, 'invented')
        real = report_job.remove_file

        def refusing(folder, file_name):
            """Windows, while Excel holds the workbook open."""
            if file_name.endswith('.xlsx'):
                raise PermissionError(13, 'The process cannot access the file because it is being used')
            real(folder, file_name)

        with mock.patch.object(report_job, 'remove_file', side_effect=refusing):
            code, said = fx.run_job(tree)
        self.assertEqual(code, 1, 'the science stands; the job ends not clean')
        self.assertEqual((reports_folder(tree) / name).read_bytes(), held_open, 'it is left as it is')
        times = fx.report_text(tree, printouts.MADE_TIMES_NAME)
        self.assertIn(f'{name},', times)
        self.assertIn(f'NOT CURRENT: {report_job.HELD_OPEN}', next(line for line in times.split('\n') if name in line))
        self.assertEqual(sum('NOT CURRENT' in line for line in times.split('\n')), 1)
        csv_text = (reports_folder(tree) / rr.csv_name(fx.GAME, fx.LAST_AT_START)).read_text()
        self.assertIn('RETIRED from draw 1159', csv_text, 'the other reports of that draw are still made')
        self.assertEqual(held(tree).pending, {fx.LAST_AT_START})
        with mock.patch.object(report_job, 'remove_file', side_effect=refusing):
            code, said = run_reports(tree, (fx.GAME,))
        self.assertEqual(code, report_job.EXIT_INCOMPLETE, said)
        line = next(line for line in said if 'INCOMPLETE' in line)
        for wanted in (f'draw {fx.LAST_AT_START}, workbook', name, 'could not be removed', 'open in Excel',
                       'NOT CURRENT in made_times.csv'):
            self.assertIn(wanted, line)
        code, said = run_reports(tree, (fx.GAME,))
        self.assertEqual(code, report_job.EXIT_DONE, said)
        self.assertNotEqual((reports_folder(tree) / name).read_bytes(), held_open)
        self.assertNotIn('NOT CURRENT', fx.report_text(tree, printouts.MADE_TIMES_NAME))
        self.assertEqual(held(tree).pending, set())

    def test_an_earlier_latest_workbook_held_open_is_left_and_listed_and_removed_once_it_is_let_go(self):
        tree = self.tree()
        fx.run_job(tree)
        obsolete = rr.workbook_name(fx.GAME, fx.LAST_AT_START)
        fx.write_results(tree, fx.GAME, fx.LAST_AT_START + 1)
        real = report_job.remove_file

        def refusing(folder, file_name):
            """Windows, while Excel holds the workbook open."""
            if file_name.endswith('.xlsx'):
                raise PermissionError(13, 'The process cannot access the file because it is being used')
            real(folder, file_name)

        with mock.patch.object(report_job, 'remove_file', side_effect=refusing):
            code, said = fx.run_job(tree)
        self.assertEqual(code, 1, said)
        self.assertEqual(self.workbooks(tree), [fx.LAST_AT_START, fx.LAST_AT_START + 1],
                         'the new latest draw\'s workbook is made; the one held open stays')
        times = fx.report_text(tree, printouts.MADE_TIMES_NAME)
        self.assertIn('NOT CURRENT', next(line for line in times.split('\n') if obsolete in line))
        code, said = run_reports(tree, (fx.GAME,))
        self.assertEqual(code, report_job.EXIT_DONE, said)
        self.assertEqual(self.workbooks(tree), [fx.LAST_AT_START + 1])
        self.assertNotIn(obsolete, fx.report_text(tree, printouts.MADE_TIMES_NAME))

    def test_a_workbook_that_cannot_be_put_in_place_leaves_the_old_one_and_no_temporary_file(self):
        tree = self.tree()
        fx.run_job(tree)
        name = rr.workbook_name(fx.GAME, fx.LAST_AT_START)
        path = reports_folder(tree) / name
        path.write_bytes(b'an older workbook')
        counts = report_job.ReportCounts()
        writer = printouts.ReportWriter(tree, fx.GAME, '2026-12-01 20:10')
        with mock.patch.object(printouts.os, 'replace', side_effect=PermissionError(13, 'in use')):
            failure = report_job.make_workbook(fx.GAME, fx.LAST_AT_START, table_at(tree, fx.LAST_AT_START), writer, counts)
        self.assertIn('could not be replaced', failure)
        self.assertEqual(counts.not_current, {name: report_job.HELD_OPEN})
        self.assertEqual(path.read_bytes(), b'an older workbook')
        self.assertEqual([p.name for p in path.parent.iterdir() if p.name.endswith('.writing')], [])
        self.assertIsNone(report_job.make_workbook(fx.GAME, fx.LAST_AT_START, None, writer, counts),
                          'a workbook already found held open is not tried again in the same run')

    def test_a_workbook_that_cannot_be_written_is_named_kept_pending_and_the_other_reports_are_still_made(self):
        # The reviewer's S4-C03: an ordinary failure of the file system, not a workbook held open.
        tree = self.tree()
        real = printouts.os.replace

        def full_disk(source, target):
            """The disk is full when the workbook is put in place; every other file is written."""
            if str(target).endswith('.xlsx'):
                raise OSError(28, 'No space left on device')
            real(source, target)

        with mock.patch.object(printouts.os, 'replace', side_effect=full_disk):
            code, said = fx.run_job(tree)
        self.assertEqual(code, 1, 'the science stands; the job ends not clean')
        folder = reports_folder(tree) / rr.draw_folder(fx.LAST_AT_START)
        self.assertEqual(sorted(path.suffix for path in folder.iterdir()), ['.csv'] + ['.txt'] * 16,
                         'the text and the CSV are made; no workbook and no part of one is left')
        self.assertTrue((reports_folder(tree) / f'ov1/ov1_prevailing_{fx.GAME}.txt').is_file())
        self.assertEqual(held(tree).pending, {fx.LAST_AT_START})
        with mock.patch.object(printouts.os, 'replace', side_effect=full_disk):
            code, said = run_reports(tree, (fx.GAME,))
        self.assertEqual(code, report_job.EXIT_INCOMPLETE, said)
        line = next(line for line in said if 'INCOMPLETE' in line)
        for wanted in (f'{fx.GAME} draw {fx.LAST_AT_START}, workbook', rr.workbook_name(fx.GAME, fx.LAST_AT_START),
                       'could not be written', 'No space left on device', 'Each is made at the next run'):
            self.assertIn(wanted, line)
        self.assertNotIn('NOT CURRENT', fx.report_text(tree, printouts.MADE_TIMES_NAME), 'nothing stale is on disk')
        code, said = run_reports(tree, (fx.GAME,))
        self.assertEqual(code, report_job.EXIT_DONE, said)
        self.assertEqual((self.workbooks(tree), held(tree).pending), ([fx.LAST_AT_START], set()))

    def test_without_xlsxwriter_the_workbook_is_named_as_not_made_and_every_other_report_is_made(self):
        tree = self.tree()
        with mock.patch.object(wb, 'workbook_bytes', side_effect=ImportError('No module named \'xlsxwriter\'')):
            code, said = fx.run_job(tree)
        self.assertEqual(code, 1, said)
        self.assertEqual(self.workbooks(tree), [])
        self.assertTrue((reports_folder(tree) / rr.csv_name(fx.GAME, fx.LAST_AT_START)).is_file())
        with mock.patch.object(wb, 'workbook_bytes', side_effect=ImportError('No module named \'xlsxwriter\'')):
            code, said = run_reports(tree, (fx.GAME,))
        self.assertEqual(code, report_job.EXIT_INCOMPLETE, said)
        self.assertTrue(any('XlsxWriter is not in this tree\'s Python' in line
                            and 'install_upgrade_dependencies_into_venv.bat' in line for line in said), said)
        code, said = run_reports(tree, (fx.GAME,))
        self.assertEqual(code, report_job.EXIT_DONE, said)
        self.assertEqual(self.workbooks(tree), [fx.LAST_AT_START])

    def test_with_the_workbook_off_none_is_made_a_request_for_one_is_said_and_the_other_reports_do_not_change(self):
        # RAT-80 reading 10: the worksheet changes nothing of the text reports and the CSV.
        tree = self.tree()
        fx.run_job(tree)
        folder = reports_folder(tree) / rr.draw_folder(fx.LAST_AT_START)
        with_workbook = {path.name: path.read_bytes() for path in folder.iterdir() if path.suffix != '.xlsx'}
        (tree / 'REPORT_SETTINGS.ini').write_bytes(b'[formats]\r\nworkbook = off\r\n')
        code, said = command(tree, 'DRAW', '1152', '--game', fx.GAME)
        self.assertEqual(code, report_job.EXIT_DONE, said)
        self.assertEqual(self.workbooks(tree), [], 'a format switched off has its files removed')
        self.assertTrue(any('a workbook was asked for, but the workbook format is switched off' in line
                            for line in said), said)
        self.assertEqual(held(tree).workbooks_asked, {1152}, 'the draw stays noted as asked for')
        self.assertEqual({path.name: path.read_bytes() for path in folder.iterdir()}, with_workbook)
        (tree / 'REPORT_SETTINGS.ini').unlink()
        code, said = run_reports(tree, (fx.GAME,))
        self.assertEqual(self.workbooks(tree), [1152, fx.LAST_AT_START])


if __name__ == '__main__':
    unittest.main()
