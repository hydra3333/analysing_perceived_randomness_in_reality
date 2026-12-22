"""Tests of count_ranking_csvs.py, on an invented tree in a temporary folder (no real file or result is read).

Each test is named for the rule it proves. The last checks the file names and the inventory's form against DEV's own
reporting modules, which need numpy and scipy; it is said to be skipped, not passed, where they are absent.
Run from the repository root:  python -I -B exchange/CLAUDE_WEB_TOOLS/r052/test_count_ranking_csvs.py
"""
import contextlib
import hashlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEV_SOURCE = HERE.parents[2] / 'a_p_r_i_r_DEV' / 'src'
sys.path.insert(0, str(HERE))
import count_ranking_csvs as count

ENDINGS = tuple(count.CSV_KINDS)
SECRET = 'NEVER-TO-BE-PRINTED'


class TestCount(unittest.TestCase):
    """The invented tree: Powerball due 1150 to 1160, Oz Lotto due 1480 to 1482, every CSV present."""

    def setUp(self):
        """Make the tree; every file but the inventories holds text that is not JSON and must never be printed."""
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name) / 'toy_DEV'
        for game_id, first, last in (('POWERBALL', 1150, 1160), ('OZLOTTO', 1480, 1482)):
            draws = list(range(first, last + 1))
            self.inventory(game_id, draws, first, last)
            for draw in draws:
                for ending in ENDINGS:
                    self.put(game_id, f'reports/rankings/d{draw:05d}/rank_{game_id}_d{draw:05d}{ending}')
            self.put(game_id, 'variants/E_901/TOY_V1/forecasts.jsonl')
            self.put(game_id, 'variants/E_901/TOY_V1/scores.jsonl')
            self.put(game_id, 'ov1/prevailing.jsonl')

    def path(self, game_id, name):
        """A file of a game's results in the invented tree."""
        return self.root / 'results' / 'research' / game_id / name

    def put(self, game_id, name, text=SECRET):
        """Write one invented file."""
        path = self.path(game_id, name)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding='ascii')

    def inventory(self, game_id, held, first, last, **changes):
        """Write one invented inventory in the form reporting/inventory.py gives it."""
        document = {'format': 'REPORT_INVENTORY_V1', 'held': held, 'pending': [], 'reported_to': last,
                    'complete': True, 'workbooks_asked': [], 'lists': {}, 'results': [1, 'x'], 'text_sorts': 'x',
                    'made_from': {'methods': [{'identity': SECRET, 'first_target': first + 5},
                                              {'identity': SECRET, 'first_target': first}]}}
        self.put(game_id, 'reports/REPORT_INVENTORY.json', json.dumps({**document, **changes}))

    def run_count(self, *arguments):
        """(exit code, everything printed)."""
        said = io.StringIO()
        with contextlib.redirect_stdout(said):
            code = count.main(list(arguments) or [str(self.root)])
        return code, said.getvalue()

    def test_a_complete_tree_has_nothing_missing(self):
        code, said = self.run_count()
        self.assertEqual(code, 0, said)
        self.assertEqual(said.count('due, but no file: 0: none'), 6, said)
        self.assertIn('draws due a report: 11: 1150 to 1160', said)
        self.assertIn('draws with all three CSVs: 11;', said)

    def test_a_missing_csv_is_named_by_its_kind_and_draw(self):
        for draw in (1153, 1154, 1158):
            self.path('POWERBALL', f'reports/rankings/d{draw:05d}/rank_POWERBALL_d{draw:05d}_methods.csv').unlink()
        _, said = self.run_count()
        self.assertEqual(said.count('due, but no file: 3: 1153 to 1154, 1158'), 1, said)
        self.assertEqual(said.count('held by the inventory, but no file: 3: 1153 to 1154, 1158'), 1, said)
        self.assertIn('draws with all three CSVs: 8;', said)

    def test_a_draw_never_asked_for_is_due_but_not_held(self):
        self.inventory('OZLOTTO', [1482], 1480, 1482, complete=False)
        for draw in (1480, 1481):
            for ending in ENDINGS:
                self.path('OZLOTTO', f'reports/rankings/d{draw:05d}/rank_OZLOTTO_d{draw:05d}{ending}').unlink()
        _, said = self.run_count()
        self.assertEqual(said.count('due, but no file: 2: 1480 to 1481'), 3, said)
        self.assertNotIn('held by the inventory, but no file', said)
        self.assertIn('every draw asked for (ALL): no', said)

    def test_a_workbook_without_a_csv_is_named(self):
        for ending in ENDINGS:
            self.path('POWERBALL', f'reports/rankings/d01155/rank_POWERBALL_d01155{ending}').unlink()
        self.put('POWERBALL', 'reports/rankings/d01155/rank_POWERBALL_d01155.xlsx')
        self.assertIn('with none of them, but a workbook: 1155', self.run_count()[1])

    def test_an_empty_file_is_said(self):
        self.put('POWERBALL', 'reports/rankings/d01151/rank_POWERBALL_d01151.csv', '')
        self.assertIn('EMPTY FILES: 1: 1151', self.run_count()[1])

    def test_a_misplaced_file_is_never_counted_as_a_csv(self):
        for name in ('d01170/rank_POWERBALL_d01171.csv', 'd01170/rank_OZLOTTO_d01170.csv', 'd01170/copy.csv'):
            self.put('POWERBALL', f'reports/rankings/{name}')
        _, said = self.run_count()
        self.assertIn('other files in the rankings folder: 3, for example d01170/copy.csv', said)
        self.assertNotIn('outside the draws due', said)

    def test_a_missing_inventory_is_said_and_nothing_is_guessed(self):
        self.path('POWERBALL', 'reports/REPORT_INVENTORY.json').unlink()
        code, said = self.run_count()
        self.assertEqual(code, 0, said)
        self.assertIn('NOT THERE, so the draws due cannot be said', said)
        self.assertEqual(said.count('due, but no file'), 3, 'Oz Lotto only')

    def test_a_damaged_inventory_stops_that_game_alone(self):
        for damage in ('{', '[]', '{"format": "OTHER"}'):
            with self.subTest(damage=damage):
                self.put('POWERBALL', 'reports/REPORT_INVENTORY.json', damage)
                code, said = self.run_count()
                self.assertEqual(code, 1, said)
                self.assertIn('POWERBALL: NOT COUNTED', said)
                self.assertIn('NOT COMPLETE: POWERBALL', said)
                self.assertIn('OZLOTTO\n', said)
        self.inventory('POWERBALL', ['1150'], 1150, 1160)
        self.assertIn('not a whole number', self.run_count()[1])

    def test_a_working_command_a_wrong_folder_and_no_folder_are_refused(self):
        self.assertEqual(self.run_count(str(self.root / 'src'))[0], 2)
        self.assertEqual(self.run_count('a', 'b')[0], 2)
        (self.root / 'records').mkdir()
        (self.root / 'records' / 'TREE.lock').write_text('x', encoding='ascii')
        code, said = self.run_count()
        self.assertEqual(code, 2)
        self.assertIn('a command is at work', said)

    def test_only_the_inventories_are_opened_and_nothing_is_written(self):
        """An audit hook sees every file opened in this process; the tree is the same, byte for byte, afterwards."""
        def picture():
            return {path: (path.stat().st_mtime_ns, hashlib.sha256(path.read_bytes()).hexdigest())
                    for path in self.root.rglob('*') if path.is_file()}
        before, opened, watching = picture(), [], [True]

        def hook(event, details):
            if watching[0] and event == 'open' and str(self.root) in str(details[0]):
                opened.append((Path(str(details[0])).name, details[1]))
        sys.addaudithook(hook)
        _, said = self.run_count()
        watching[0] = False
        self.assertEqual({name for name, _ in opened}, {'REPORT_INVENTORY.json'})
        self.assertTrue(all(mode is None or 'r' in mode for _, mode in opened), opened)
        self.assertEqual(picture(), before)
        self.assertNotIn(SECRET, said)

    def test_the_names_and_the_form_are_those_of_the_reporting_part(self):
        sys.path[:0] = [str(DEV_SOURCE), str(DEV_SOURCE / 'methods')]
        try:
            from reporting import hit_rates, inventory, method_reports, printouts, ranking_reports
        except ModuleNotFoundError as fault:
            self.skipTest(f'the reporting part needs a package that is not here: {fault}')
        for game_id in count.GAMES:
            names = {ranking_reports.csv_name(game_id, 1593): '.csv',
                     method_reports.file_name(game_id, 1593): '_methods.csv',
                     hit_rates.file_name(game_id, 1593): '_hit_rates.csv',
                     ranking_reports.workbook_name(game_id, 1593): '.xlsx'}
            files = {name.removeprefix('rankings/'): 1 for name in names}
            by_kind, texts, strays = count.sort_ranking_files(game_id, files)
            self.assertEqual({ending: list(found) for ending, found in by_kind.items()},
                             {ending: [1593] for ending in names.values()})
            self.assertEqual((texts, strays), ([], []))
            self.assertEqual(printouts.reports_root(self.root, game_id), self.path(game_id, 'reports'))
        self.assertEqual((inventory.INVENTORY_NAME, inventory.INVENTORY_FORMAT),
                         (count.INVENTORY_NAME, count.INVENTORY_FORMAT))
        self.assertEqual(inventory.read_inventory(self.path('POWERBALL', 'reports')).held, set(range(1150, 1161)))


if __name__ == '__main__':
    unittest.main(verbosity=2)
