"""Tests of the start of every command (the integrated design, S1 section 2), steps 3 to 5.

Step 3 (the reviewer's B2-B01): the tree's lock is taken first and held while the software is checked and the
command works; a lock held by another is refused before any check; a job given --under-lock borrows that lock; a
command ending with EXIT_LOCK_KEPT leaves the lock.

Step 4: in a QA or a PROD, installed software that differs from its record (here: no record at all) is a STOP with
exit code 2 before any work of the command's own, while a backup still works. Step 5: each difference of the
environment from the list in the tree's own dependency script is a warning (W6), said at once and again at the end.
"""
import contextlib
import io
import sys
import unittest
from pathlib import Path
from unittest import mock

TREE_OF_THIS_FILE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(TREE_OF_THIS_FILE / 'src')]
import research_command                                     # noqa: E402  (after the path line above)
import research_fixtures as fx                              # noqa: E402
from research import package_list                           # noqa: E402

UPDATER_MAIN = 'updater.results_updater.main'


LOCK = ('records', 'TREE.lock')


class TheStart(fx.JobCase):

    def run_command(self, tree: Path, *arguments) -> tuple:
        """Run a command in a tree as its own Python would, the updater standing in for any command's work.
        Returns (exit code, lines printed, the times the updater was started)."""
        started, printed, path_before = [], io.StringIO(), list(sys.path)
        try:
            with mock.patch.object(research_command, 'TREE_ROOT', tree), \
                    mock.patch.object(research_command, 'IMPORT_FOLDERS', (TREE_OF_THIS_FILE / 'src',)), \
                    mock.patch.object(sys, 'prefix', str(tree / '.venv')), \
                    mock.patch(UPDATER_MAIN, lambda words, root: started.append(root) or 0), \
                    contextlib.redirect_stdout(printed):
                code = research_command.run_command(list(arguments))
        finally:
            sys.path[:] = path_before
        return code, printed.getvalue().splitlines(), started

    def test_a_qa_whose_software_has_no_record_stops_before_any_work_and_a_backup_still_works(self):
        tree = fx.make_tree(self.root / 'q', role='QA')
        code, said, started = self.run_command(tree, 'update')
        self.assertEqual(code, research_command.EXIT_BAD_COMMAND, said)
        self.assertEqual(started, [], 'no work of the command\'s own')
        self.assertTrue(said[-1].startswith('STOP: THE INSTALLED SOFTWARE DIFFERS FROM ITS RECORD'), said)
        self.assertIn('the installed record is missing', said[-1])
        self.assertFalse((tree / 'records' / 'TREE.lock').exists())
        code, said, started = self.run_command(tree, 'backup')
        self.assertEqual(code, 0, said)
        self.assertTrue(said[-1].startswith('Backup made of the QA tree'), said)

    def test_the_software_is_checked_and_the_command_works_under_the_lock_taken_first(self):
        tree = fx.make_tree(self.root / 'q', role='QA')
        lock, seen = tree.joinpath(*LOCK), []

        def check(role):
            seen.append(('check', lock.read_text(encoding='utf-8')))
            return None
        with mock.patch.object(research_command, 'installed_refusal', check), \
                mock.patch.object(research_command, 'the_command',
                                  lambda arguments, settings, key: seen.append(('command', key)) or 0):
            code, said, started = self.run_command(tree, 'update')
        self.assertEqual(code, 0, said)
        self.assertTrue(seen[0][1].startswith('results updater; started '), seen)
        self.assertTrue(seen[0][1].split()[-1] == seen[1][1], 'the command was given the key of the lock checked under')
        self.assertFalse(lock.exists(), 'released at the end')
        lock.write_text('another command; key 0123456789abcdef\n', encoding='utf-8')
        seen.clear()
        with mock.patch.object(research_command, 'installed_refusal', check):
            code, said, started = self.run_command(tree, 'update')
        self.assertEqual(code, research_command.EXIT_BAD_COMMAND, said)
        self.assertTrue(said[-1].startswith('REFUSED: a process of this tree is running'), said)
        self.assertEqual((seen, started), ([], []), 'refused before any check')
        self.assertTrue(lock.exists(), 'another\'s lock is never touched')

    def test_a_job_given_a_key_borrows_that_lock_and_a_kept_ending_keeps_the_lock(self):
        tree = fx.make_tree(self.root / 'b')
        lock, given = tree.joinpath(*LOCK), []
        lock.parent.mkdir(parents=True, exist_ok=True)
        lock.write_text('install; key 0123456789abcdef\n', encoding='utf-8')
        with mock.patch.object(research_command, 'the_command',
                               lambda arguments, settings, key: given.append(key) or 0):
            code, said, started = self.run_command(tree, 'research', '--no-update', '--under-lock', '0123456789abcdef')
        self.assertEqual((code, given), (0, ['0123456789abcdef']), said)
        self.assertTrue(lock.exists(), 'a borrowed lock is left for the command that holds it')
        lock.unlink()
        with mock.patch.object(research_command, 'the_command', lambda arguments, settings, key: 5):
            code, said, started = self.run_command(tree, 'research', '--no-update')
        self.assertEqual(code, 5, said)
        self.assertTrue(lock.exists(), 'EXIT_LOCK_KEPT keeps the lock even with no mark in it')

    def test_each_missing_required_package_is_warned_at_once_and_again_at_the_end_and_nothing_else_is(self):
        # S1 step 5 as RAT-170 made it: only a required package that is not installed is warned of; another Python,
        # another version and a package not on the list are not.
        tree = fx.make_tree(self.root / 'd')
        (tree / package_list.LIST_FILE_NAME).write_text(
            "THE_LIST = {'packages': ['no-such-package-zz']}\n", encoding='ascii')
        with mock.patch.object(package_list, 'installed', lambda: {'pip': '26.0'}):
            code, said, started = self.run_command(tree, 'update')
        self.assertEqual(code, 0, said)
        self.assertEqual(len(started), 1)
        warning = ('WARNING W6: a package the list in install_upgrade_dependencies_into_venv.py requires is missing: '
                   'no-such-package-zz: not installed. Install it with install_upgrade_dependencies_into_venv.bat.')
        self.assertEqual((said[0], said[-1]), (warning, warning), said)
        self.assertEqual(said.count(warning), 2)
        with mock.patch.object(package_list, 'installed', lambda: {'pip': '26.0', 'no-such-package-zz': '0.0.1',
                                                                    'pandas': '3.1.1'}):
            code, said, started = self.run_command(tree, 'update')
        self.assertEqual(code, 0, said)
        self.assertFalse(any('W6' in line for line in said), said)
        (tree / package_list.LIST_FILE_NAME).write_text(      # an older list: read as its names, its versions ignored
            "THE_LIST = {'python': '0.1.0', 'packages': {'no-such-package-zz': '9.9'}}\n", encoding='ascii')
        with mock.patch.object(package_list, 'installed', lambda: {'pip': '26.0', 'no-such-package-zz': '0.0.1'}):
            code, said, started = self.run_command(tree, 'update')
        self.assertEqual(code, 0, said)
        self.assertFalse(any('W6' in line for line in said), said)
        (tree / package_list.LIST_FILE_NAME).unlink()
        code, said, started = self.run_command(tree, 'update')
        self.assertEqual(code, 0, said)
        self.assertTrue(said[0].startswith('WARNING W6: the environment was not checked: '), said)

    def test_settings_written_for_another_pc_are_warned_of_at_once_and_at_the_end_never_refused(self):
        tree = fx.make_tree(self.root / 'p')
        (tree / 'ENVIRONMENT.ini').write_text(fx.settings_text('DEV', fx.backup_place(tree, 'DEV'), pc='OTHERPC'),
                                              encoding='utf-8')
        for command in ('update', 'backup'):
            with self.subTest(command):
                code, said, started = self.run_command(tree, command)
                self.assertEqual(code, 0, said)
                self.assertTrue(said[0].startswith('WARNING W6: this tree\'s ENVIRONMENT.ini was written for the PC '
                                                   '"OTHERPC"'), said)
                self.assertEqual(said.count(said[0]), 2, 'said at once and again at the end')


if __name__ == '__main__':
    unittest.main()
