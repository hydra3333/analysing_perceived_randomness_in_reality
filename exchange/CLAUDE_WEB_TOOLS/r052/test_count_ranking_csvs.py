"""Tests of count_ranking_csvs.py, on an invented tree in a temporary folder (no real file or result is read).

Each test is named for the rule it proves. The last checks the file names and the inventory's form against DEV's own
reporting modules, which need numpy and scipy; it is said to be skipped, not passed, where they are absent.
Run from the repository root:  python -I -B exchange/CLAUDE_WEB_TOOLS/r052/test_count_ranking_csvs.py
To see what the count prints for the invented tree:  ... test_count_ranking_csvs.py --sample
"""
import contextlib
import hashlib
import io
import json
import os
import stat
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
DEV_SOURCE = HERE.parents[2] / 'a_p_r_i_r_DEV' / 'src'
sys.path.insert(0, str(HERE))
import count_ranking_csvs as count

ENDINGS = tuple(count.CSV_KINDS)
SECRET = 'NEVER-TO-BE-PRINTED'
# Audit events of Python that change the file system; none may be raised while the count runs.
WRITING_EVENTS = ('os.remove', 'os.rename', 'os.mkdir', 'os.rmdir', 'os.truncate', 'os.chmod', 'os.chown',
                  'os.utime', 'os.link', 'os.symlink', 'shutil.', 'tempfile.')
# The flags of an open that could change a file; an open for reading alone has none of them.
CHANGING_FLAGS = os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND
# What the audit hook has seen: (event, its arguments), while WATCHING holds True. One hook serves every test,
# since a hook, once added, cannot be removed.
SEEN, WATCHING = [], [False]
sys.addaudithook(lambda event, details: SEEN.append((event, details)) if WATCHING[0] else None)


class TestCount(unittest.TestCase):
    """The invented tree: Powerball's span 1150 to 1160, Oz Lotto's 1480 to 1482, every CSV present."""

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
                    self.put(game_id, self.ranking(game_id, draw, ending))
            self.put(game_id, 'variants/E_901/TOY_V1/forecasts.jsonl')
            self.put(game_id, 'variants/E_901/TOY_V1/scores.jsonl')
            self.put(game_id, 'ov1/prevailing.jsonl')

    @staticmethod
    def ranking(game_id, draw, ending):
        """A ranking file's name from the game's folder, as the reports spell it."""
        return f'reports/rankings/d{draw:05d}/rank_{game_id}_d{draw:05d}{ending}'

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
        """(exit code, everything printed) of the count given exactly these arguments."""
        said = io.StringIO()
        with contextlib.redirect_stdout(said):
            code = count.main(list(arguments))
        return code, said.getvalue()

    def count_tree(self):
        """(exit code, everything printed) of the count of the invented tree."""
        return self.run_count(str(self.root))

    def game_part(self, said, game_id):
        """The part of what was printed that is one game's."""
        return said.split(f'\n{game_id}', 1)[1].split('\n\n', 1)[0]

    def assert_not_counted(self, game_id, words):
        """The game is not counted, for a reason holding these words; the other game is; the exit code is 1."""
        code, said = self.count_tree()
        other = 'OZLOTTO' if game_id == 'POWERBALL' else 'POWERBALL'
        self.assertEqual(code, 1, said)
        self.assertIn(f'{game_id}: NOT COUNTED', said)
        self.assertIn(words, said.split(f'{game_id}: NOT COUNTED', 1)[1].split('\n', 1)[0])
        self.assertIn(f'NOT COMPLETE: {game_id}\n', said)
        self.assertIn('draws with a file', self.game_part(said, other))

    def test_a_complete_tree_has_no_file_absent(self):
        code, said = self.count_tree()
        self.assertEqual(code, 0, said)
        self.assertEqual(said.count('in the comparison span, no file: 0: none'), 6, said)
        self.assertEqual(said.count('held by the inventory, no file: 0: none'), 6, said)
        self.assertIn('through reported_to): 1150 through 1160, 11 draws', said)
        self.assertIn('with all three CSVs present and not empty (presence only): 11 of 11', said)
        self.assertIn('with all three CSVs present and not empty (presence only): 3 of 3', said)

    def test_the_span_is_a_comparison_and_claims_nothing_of_what_should_exist(self):
        _, said = self.count_tree()
        self.assertNotIn('due', said)
        self.assertNotIn('should have', said)
        self.assertIn('comparison span only', said)
        self.assertIn('it does not say which draws qualified for a report, or which CSVs should exist', said)
        self.assertIn('Not checked here: the actual scored endpoints, the CSV settings, and whether any file is '
                      'current or valid.', said)
        self.assertIn('An absent file is an observation, not an instruction to run anything.', said)
        self.assertIn('its "complete" flag: true', said)

    def test_an_absent_csv_is_named_under_its_own_kind_only(self):
        for draw in (1153, 1154, 1158):
            self.path('POWERBALL', self.ranking('POWERBALL', draw, '_methods.csv')).unlink()
        part = self.game_part(self.count_tree()[1], 'POWERBALL')
        tracks, methods, hits = [part.split(f'  {words} (rank')[1].split('\n  ', 6) for words in
                                 ('tracks (TOP and WORST)', 'whole methods', 'hit rates')]
        self.assertIn('in the comparison span, no file: 3: 1153 to 1154, 1158', methods[2])
        self.assertIn('held by the inventory, no file: 3: 1153 to 1154, 1158', methods[3])
        for other in (tracks, hits):
            self.assertIn('in the comparison span, no file: 0: none', other[2])
            self.assertIn('held by the inventory, no file: 0: none', other[3])
        self.assertIn('with all three CSVs present and not empty (presence only): 8 of 11', part)

    def test_a_first_draw_request_gives_held_draws_and_no_span(self):
        """DRAW n as a tree's first request: a draw held, reported_to null. Held is still compared; the span is not."""
        self.inventory('OZLOTTO', [1481], 1480, None, complete=False)
        self.path('OZLOTTO', self.ranking('OZLOTTO', 1481, '.csv')).unlink()
        part = self.game_part(self.count_tree()[1], 'OZLOTTO')
        self.assertIn('UNAVAILABLE: the inventory notes no reported_to', part)
        self.assertNotIn('in the comparison span, no file', part)
        self.assertEqual(part.count('held by the inventory, no file: 1: 1481'), 1, part)
        self.assertEqual(part.count('held by the inventory, no file: 0: none'), 2, part)
        self.assertIn('its "complete" flag: false', part)
        self.assertIn('(presence only): 0 of 1', part)

    def test_a_span_that_is_reversed_or_has_no_first_target_is_unavailable(self):
        self.inventory('POWERBALL', [1150], 1170, 1160)
        self.assertIn('UNAVAILABLE: the earliest first target, 1170, is after reported_to, 1160',
                      self.count_tree()[1])
        self.inventory('POWERBALL', [1150], 1150, 1160, made_from={'methods': []})
        self.assertIn('UNAVAILABLE: no method has a first target noted', self.count_tree()[1])

    def test_a_draw_held_and_pending_are_shown_independently(self):
        self.inventory('POWERBALL', [1150, 1151, 1160], 1150, 1160, pending=[1155, 1156])
        part = self.game_part(self.count_tree()[1], 'POWERBALL')
        self.assertIn('draws held 3: 1150 to 1151, 1160', part)
        self.assertIn('draws pending 2: 1155 to 1156', part)

    def test_a_workbook_without_a_csv_is_named(self):
        for ending in ENDINGS:
            self.path('POWERBALL', self.ranking('POWERBALL', 1155, ending)).unlink()
        self.put('POWERBALL', self.ranking('POWERBALL', 1155, '.xlsx'))
        self.assertIn('draws with a workbook and none of the three CSVs: 1155\n', self.count_tree()[1])

    def test_an_empty_file_is_said_and_does_not_count_as_a_whole_draw(self):
        self.put('POWERBALL', self.ranking('POWERBALL', 1151, '.csv'), '')
        part = self.game_part(self.count_tree()[1], 'POWERBALL')
        self.assertIn('EMPTY FILES: 1: 1151', part)
        self.assertIn('draws with all three CSVs present and not empty: 10\n', part)
        self.assertIn('(presence only): 10 of 11', part)

    def test_sizes_are_totalled_for_each_kind(self):
        """Known sizes, different for each kind, large enough to show in the totals."""
        for index, ending in enumerate(ENDINGS, start=1):
            for draw in (1480, 1481, 1482):
                self.put('OZLOTTO', self.ranking('OZLOTTO', draw, ending), 'x' * (index * 450_000))
        self.put('OZLOTTO', 'variants/E_901/TOY_V1/forecasts.jsonl', 'x' * 2_260_000)
        self.put('OZLOTTO', 'variants/E_902/TOY_V1/forecasts.jsonl', 'x' * 1_000_000)
        part = self.game_part(self.count_tree()[1], 'OZLOTTO')
        self.assertIn('d<draw>.csv): 3 files, 1.4 MB', part)
        self.assertIn('d<draw>_methods.csv): 3 files, 2.7 MB', part)
        self.assertIn('d<draw>_hit_rates.csv): 3 files, 4.0 MB', part)
        self.assertIn('forecast lists: 2 files, 3.3 MB', part)
        self.assertIn('score lists: 1 file, 0.0 MB', part)
        self.assertIn('give neither row counts nor the size of a database', self.count_tree()[1])

    def test_only_the_exact_spelling_is_counted_and_other_names_are_shown(self):
        """An alias of a draw (a sixth digit; another kind of digit; capitals) never replaces or adds to a count."""
        aliases = ('d001150/rank_POWERBALL_d001150.csv', 'd01150/rank_POWERBALL_d001150.csv',
                   'D01150/rank_POWERBALL_d01150.csv', 'd01150/RANK_POWERBALL_d01150.csv',
                   'd0115\u0660/rank_POWERBALL_d0115\u0660.csv', 'd01170/rank_OZLOTTO_d01170.csv',
                   'd01170/rank_POWERBALL_d01171.csv', 'd01170/copy.csv', 'rank_POWERBALL_d01150.csv',
                   'd01150/deeper/rank_POWERBALL_d01150.csv')
        files = {name: 999 for name in aliases}
        files['d01150/rank_POWERBALL_d01150.csv'] = 7
        by_kind, texts, strays = count.sort_ranking_files('POWERBALL', files)
        self.assertEqual(by_kind['.csv'], {1150: 7})
        self.assertEqual((texts, strays), ([], sorted(aliases)))
        self.put('POWERBALL', 'reports/rankings/d001150/rank_POWERBALL_d001150.csv')
        part = self.game_part(self.count_tree()[1], 'POWERBALL')
        self.assertIn('NAMES NOT RECOGNISED in the rankings folder (not counted above): 1: '
                      'd001150/rank_POWERBALL_d001150.csv', part)
        self.assertIn('d<draw>.csv): 11 files', part)

    def test_a_long_list_of_draws_says_that_it_is_cut_short(self):
        words = count.draws_in_words(range(1, 60, 2))
        self.assertIn('THIS LIST IS CUT SHORT: 18 more runs of draws are not shown', words)
        self.assertEqual(count.draws_in_words([3, 4, 5, 9]), '3 to 5, 9')

    def test_a_missing_inventory_is_said_and_nothing_is_compared(self):
        self.path('POWERBALL', 'reports/REPORT_INVENTORY.json').unlink()
        code, said = self.count_tree()
        part = self.game_part(said, 'POWERBALL')
        self.assertEqual(code, 0, said)
        self.assertIn('NOT THERE; nothing is compared with it', part)
        self.assertNotIn('no file:', part)
        self.assertIn('(presence only): unknown (no inventory)', part)
        self.assertIn('d<draw>.csv): 11 files', part)

    def test_an_inventory_that_is_not_one_stops_that_game_alone(self):
        for damage in ('{', '[]', '{"format": "OTHER"}'):
            with self.subTest(damage=damage):
                self.put('POWERBALL', 'reports/REPORT_INVENTORY.json', damage)
                self.assert_not_counted('POWERBALL', 'is not an inventory this count can read')
        self.assertNotIn('OTHER', self.count_tree()[1], 'a damaged file\'s own words are not printed')

    def test_a_field_of_the_wrong_kind_is_refused_before_it_can_miscount(self):
        """Each would otherwise be read as fewer draws than it holds, or as none."""
        for changes in ({'held': {}}, {'held': '1150'}, {'held': [1150, 1150.0]}, {'held': [1150, 1150]},
                        {'held': [True]}, {'pending': [None]}, {'reported_to': 1160.0}, {'reported_to': '1160'},
                        {'complete': 1}, {'made_from': {'methods': {}}}, {'made_from': {'methods': [[]]}},
                        {'made_from': {'methods': [{'first_target': 1150.0}]}}, {'made_from': {'methods': [{}]}}):
            with self.subTest(changes=changes):
                rest = dict(changes)
                self.inventory('POWERBALL', rest.pop('held', [1150]), 1150, 1160, **rest)
                self.assert_not_counted('POWERBALL', 'is not an inventory this count can read')

    def test_a_span_too_long_for_any_game_is_refused_at_once(self):
        for last in (1150 + count.MOST_DRAWS_IN_SPAN, 10 ** 15):
            self.inventory('POWERBALL', [1150], 1150, last)
            self.assert_not_counted('POWERBALL', 'it is taken as damaged')
        self.inventory('POWERBALL', [1150], 1150, 1150 + count.MOST_DRAWS_IN_SPAN - 1)
        self.assertEqual(self.count_tree()[0], 0, 'the longest span allowed')

    def test_no_argument_two_arguments_and_a_folder_that_is_no_tree_are_refused(self):
        for arguments in ((), ('a', 'b'), (str(self.root / 'src'),), (str(self.root / 'results'),)):
            code, said = self.run_count(*arguments)
            self.assertEqual(code, 2, said)
            self.assertIn('REFUSED', said)

    def test_a_working_command_stops_the_count(self):
        (self.root / 'records').mkdir()
        (self.root / 'records' / 'TREE.lock').write_text('x', encoding='ascii')
        code, said = self.count_tree()
        self.assertEqual(code, 2)
        self.assertIn('a command is at work', said)
        self.assertNotIn('POWERBALL\n', said)

    def denied(self, *names):
        """A stand-in for os.lstat or os.scandir that is refused access to any path ending in one of the names."""
        def stand_in(path, real=None):
            if str(path).replace('\\', '/').endswith(names):
                raise PermissionError(13, 'Access is denied', str(path))
            return real(path)
        return stand_in

    def test_a_lock_that_cannot_be_looked_at_stops_the_count(self):
        """Not being able to look is never taken as there being no lock."""
        real = os.lstat
        with mock.patch.object(count.os, 'lstat', lambda path: self.denied('records/TREE.lock')(path, real)):
            code, said = self.count_tree()
        self.assertEqual(code, 2, said)
        self.assertIn('it cannot be told whether a command is at work', said)

    def test_a_folder_that_cannot_be_looked_at_or_listed_is_never_counted_as_empty(self):
        real_lstat, real_scandir = os.lstat, os.scandir
        for name in ('POWERBALL/reports/rankings', 'POWERBALL/variants', 'POWERBALL/reports', 'research/POWERBALL'):
            with self.subTest(looked_at=name):
                with mock.patch.object(count.os, 'lstat', lambda path, name=name: self.denied(name)(path, real_lstat)):
                    self.assert_not_counted('POWERBALL', 'cannot be looked at (PermissionError')
        for name in ('POWERBALL/reports/rankings', 'rankings/d01155', 'POWERBALL/ov1'):
            with self.subTest(listed=name):
                with mock.patch.object(count.os, 'scandir',
                                       lambda path, name=name: self.denied(name)(path, real_scandir)):
                    self.assert_not_counted('POWERBALL', 'cannot be listed (PermissionError')
        with mock.patch.object(count.os, 'lstat', lambda path: self.denied('results/research')(path, real_lstat)):
            self.assertEqual(self.count_tree()[0], 2)

    def test_an_inventory_that_cannot_be_opened_stops_that_game(self):
        def refuse(path, mode):
            raise PermissionError(13, 'Access is denied', str(path))
        self.path('OZLOTTO', 'reports/REPORT_INVENTORY.json').unlink()
        with mock.patch.object(count, 'open', refuse, create=True):
            self.assert_not_counted('POWERBALL', 'cannot be read (PermissionError')

    def test_a_link_is_refused_and_neither_followed_nor_passed_over(self):
        """Real symbolic links, on a system that can make them; a broken one is not taken as a missing file."""
        elsewhere = self.root / 'elsewhere'
        elsewhere.mkdir()
        (elsewhere / 'REPORT_INVENTORY.json').write_bytes(self.path('POWERBALL', 'reports/REPORT_INVENTORY.json')
                                                          .read_bytes())
        cases = {'reports/REPORT_INVENTORY.json': elsewhere / 'REPORT_INVENTORY.json',
                 'reports/rankings/d01170': elsewhere, 'variants/E_902': elsewhere, 'reports/rankings/d01171':
                 self.root / 'not_there'}
        for name, target in cases.items():
            with self.subTest(link=name):
                link = self.path('POWERBALL', name)
                if os.path.lexists(link):
                    link.unlink()
                try:
                    os.symlink(target, link)
                except (OSError, NotImplementedError) as fault:
                    self.skipTest(f'this system cannot make a symbolic link here: {fault}')
                self.assert_not_counted('POWERBALL', 'is a link or a junction')
                link.unlink()
                if name == 'reports/REPORT_INVENTORY.json':
                    self.inventory('POWERBALL', list(range(1150, 1161)), 1150, 1160)

    def test_a_windows_junction_or_other_reparse_point_is_seen_as_redirected(self):
        """Windows marks one in the file attributes; an invented status stands in for it here."""
        ordinary = types.SimpleNamespace(st_mode=stat.S_IFDIR | 0o755, st_file_attributes=stat.FILE_ATTRIBUTE_DIRECTORY)
        junction = types.SimpleNamespace(st_mode=stat.S_IFDIR | 0o755, st_file_attributes=(
            stat.FILE_ATTRIBUTE_DIRECTORY | stat.FILE_ATTRIBUTE_REPARSE_POINT))
        self.assertFalse(count.redirected(ordinary))
        self.assertTrue(count.redirected(junction))
        self.assertFalse(count.redirected(os.lstat(self.root)))
        with mock.patch.object(count.os, 'lstat', lambda path: junction):
            code, said = self.count_tree()
        self.assertEqual(code, 2, said)
        self.assertIn('is a link or a junction', said)

    def test_the_count_opens_the_two_inventories_to_read_and_changes_nothing(self):
        """What is shown: of the file opens Python's audit hook reports in this process while the count runs, the
        only ones are the two inventories, each once, for reading alone; no audited event that changes the file system
        is raised; and every file of the tree has the same bytes and time afterwards. It does not show what the
        operating system or Python's own start-up do."""
        def picture():
            return {path: (path.stat().st_mtime_ns, hashlib.sha256(path.read_bytes()).hexdigest())
                    for path in self.root.rglob('*') if path.is_file()}
        before = picture()
        del SEEN[:]
        WATCHING[0] = True
        try:
            code, said = self.count_tree()
        finally:
            WATCHING[0] = False
        opened = sorted((str(details[0]), details[1], details[2] & CHANGING_FLAGS)
                        for event, details in SEEN if event == 'open')
        self.assertEqual(code, 0, said)
        self.assertEqual(opened, sorted((str(self.path(game_id, 'reports/REPORT_INVENTORY.json')), 'r', 0)
                                        for game_id in count.GAMES))
        self.assertEqual([event for event, _ in SEEN if event.startswith(WRITING_EVENTS)], [])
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
            text = ranking_reports.text_name(game_id, 1593, types.SimpleNamespace(identity='MR7.MAIN-Z',
                                                                                 file_title='main_hits'))
            files = {name.removeprefix('rankings/'): 1 for name in (*names, text)}
            by_kind, texts, strays = count.sort_ranking_files(game_id, files)
            self.assertEqual({ending: list(found) for ending, found in by_kind.items()},
                             {ending: [1593] for ending in names.values()})
            self.assertEqual((texts, strays), ([1], []))
            self.assertEqual(printouts.reports_root(self.root, game_id), self.path(game_id, 'reports'))
        self.assertEqual((inventory.INVENTORY_NAME, inventory.INVENTORY_FORMAT),
                         (count.INVENTORY_NAME, count.INVENTORY_FORMAT))
        self.assertEqual(ranking_reports.RANKINGS_FOLDER, count.RANKINGS_FOLDER)
        self.assertEqual(inventory.read_inventory(self.path('POWERBALL', 'reports')).held, set(range(1150, 1161)))


def sample() -> None:
    """Print what the count says of the invented tree, with one CSV absent and one workbook alone."""
    case = TestCount()
    case.setUp()
    try:
        case.path('POWERBALL', case.ranking('POWERBALL', 1155, '_methods.csv')).unlink()
        case.put('POWERBALL', case.ranking('POWERBALL', 1161, '.xlsx'))
        said = case.count_tree()[1]
        print(said.replace(str(case.root), '<the invented tree>'))
    finally:
        case.doCleanups()


if __name__ == '__main__':
    if sys.argv[1:] == ['--sample']:
        sample()
    else:
        unittest.main(verbosity=2)
