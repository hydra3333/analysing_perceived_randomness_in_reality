"""Tests of the start of every command (the integrated design, S1 section 2), steps 4 and 5.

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

    def test_each_environment_difference_is_warned_at_once_and_again_at_the_end(self):
        tree = fx.make_tree(self.root / 'd')
        (tree / package_list.LIST_FILE_NAME).write_text(
            f"THE_LIST = {{'python': '{sys.version.split()[0]}', 'packages': {{'no-such-package-zz': '1.0'}}}}\n",
            encoding='ascii')
        code, said, started = self.run_command(tree, 'update')
        self.assertEqual(code, 0, said)
        self.assertEqual(len(started), 1)
        warning = ('WARNING W6: the environment differs from the list in install_upgrade_dependencies_into_venv.py: '
                   'no-such-package-zz 1.0: not installed. Bring it to the list with '
                   'install_upgrade_dependencies_into_venv.bat.')
        self.assertEqual((said[0], said[-1]), (warning, warning), said)
        self.assertEqual(said.count(warning), 2)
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
