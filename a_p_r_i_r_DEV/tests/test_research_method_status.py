"""Tests of retire and reinstate in one tree (Retire_Method.bat, Reinstate_Method.bat; research/method_status.py).

What this file is for
    Each test makes an invented tree and proves one rule of the integrated design's section S5 (RAT-163), on
    invented draws only: a retirement starts at the tree's own next draw in each game; a game without results
    gets its draw later; a game whose results cannot be read refuses the whole command; a valid boundary is never
    moved and a valid file keeps its own reason; a retirement is written even when no game has results; a garbled
    file is settled; a file that cannot be reached stops the command; a family is planned whole and refused
    whole, with one backup; reinstating removes the file, asks nothing of the results and keeps the start file;
    --show writes nothing; the commands take the tree's lock.

Which part of the design it tests
    exchange/Claude_Integrated_Design_S5_Retire_And_Reinstate_v0_4_20261211.md sections 1 and 2, and the tests
    S8 v0.5 gathers for S5.

Which of the project's own modules it uses
    infrastructure.shared.tree_lock   enter_tree: the settings of an invented tree; the lock's name
    research.method_flags             reading a retirement file, a method's status
    research.method_status            what is tested
    research_fixtures                 invented trees, results and toy methods

What uses it
    The test suite.
"""
import os
import unittest
from datetime import datetime
from pathlib import Path
from unittest import mock

import research_fixtures as fx
from infrastructure.shared.tree_lock import LOCK_NAME, RECORDS_FOLDER, enter_tree
from research import method_flags, method_status
from research.method_status import EXIT_DONE, EXIT_PART_WAY, EXIT_REFUSED

# The moment the commands are run at, in these tests.
MOMENT = datetime(2026, 12, 11, 9, 30, 0)
# The last draws the invented trees hold: Powerball as the fixtures give it, Oz Lotto a draw of its own era.
POWERBALL_LAST, OZLOTTO_LAST = fx.LAST_AT_START, 1500


class StatusCase(fx.JobCase):
    """An invented tree with two toy methods of family E_901, and helpers to run the commands in it."""

    def setUp(self):
        """Make the tree: Powerball's results, and Oz Lotto's unless a test removes them."""
        super().setUp()
        self.tree_root = self.tree(variants=('TOY_A_V1', 'TOY_B_V1'))
        fx.write_results(self.tree_root, 'OZLOTTO', OZLOTTO_LAST)
        self.backups = []

    def run_command(self, *arguments, retiring=True):
        """Run one command in the tree. Returns (exit code, the lines it said)."""
        said = []

        def backup(settings, why, moment, selection):
            """Record the backup asked for; write nothing."""
            self.backups.append(why)
            return Path(f'(a backup {why})')

        settings = enter_tree(self.tree_root)
        code = method_status.main(list(arguments), settings, retiring, MOMENT, say=said.append, backup=backup)
        return code, said

    def retired_file(self, name='TOY_A_V1') -> dict:
        """The retirement file of a toy method, as its key = value pairs ({} if there is none)."""
        return method_flags.read_flag(fx.method_folder(self.tree_root, 'E_901', name) / method_flags.RETIRED_NAME)

    def write_retired_file(self, text: str, name='TOY_A_V1') -> Path:
        """Write a retirement file by hand, as the owner might. Returns its path."""
        path = fx.method_folder(self.tree_root, 'E_901', name) / method_flags.RETIRED_NAME
        path.write_bytes(text.replace('\n', '\r\n').encode('utf-8'))
        return path


class RetireTest(StatusCase):
    """Retire_Method.bat."""

    def test_retires_from_each_games_next_draw_with_the_reason(self):
        """A retirement starts at the draw after the last one held, in each game; the reason is written."""
        code, said = self.run_command('E_901/TOY_A_V1', 'superseded', 'by', 'V2')
        self.assertEqual(code, EXIT_DONE, said)
        self.assertEqual(self.retired_file(), {'retired_from_POWERBALL': str(POWERBALL_LAST + 1),
                                               'retired_from_OZLOTTO': str(OZLOTTO_LAST + 1),
                                               'reason': 'superseded by V2'})
        self.assertEqual(self.backups, ['before retire'], 'one backup before the change')
        self.assertTrue(any(method_status.THIS_TREE_ONLY in line for line in said))
        self.assertIn('In DEV, commit the change, so that the next release carries it.', said)
        self.assertEqual(self.status(self.tree_root, 'TOY_A_V1').withdrawn_from, POWERBALL_LAST + 1)

    def test_a_game_without_results_gets_its_draw_later(self):
        """A game whose results file and ledger are both absent gets no draw now; the other game does."""
        for path in (self.tree_root / 'source_data').glob('OZLOTTO_*'):
            path.unlink()
        code, said = self.run_command('E_901/TOY_A_V1')
        self.assertEqual(code, EXIT_DONE, said)
        self.assertEqual(self.retired_file(), {'retired_from_POWERBALL': str(POWERBALL_LAST + 1)})
        self.assertTrue(any('OZLOTTO has no results yet' in line for line in said), said)

    def test_written_even_when_no_game_has_results(self):
        """In a tree with no results at all, the retirement is still made: a file with no draw (WD-B09)."""
        for path in (self.tree_root / 'source_data').glob('*_results_master*'):
            path.unlink()
        code, said = self.run_command('E_901/TOY_A_V1')
        self.assertEqual(code, EXIT_DONE, said)
        path = fx.method_folder(self.tree_root, 'E_901', 'TOY_A_V1') / method_flags.RETIRED_NAME
        self.assertTrue(path.is_file(), 'the retirement itself is the change')
        self.assertEqual(self.retired_file(), {})
        self.assertTrue(method_flags.settle_retired(path.parent, 'POWERBALL', 1600), 'the job gives the draw later')

    def test_unreadable_results_refuse_the_whole_command(self):
        """A game whose results are there but are not an accepted pair: refused, nothing written (planted fault)."""
        ledger = self.tree_root / 'source_data' / 'OZLOTTO_results_master_ledger.csv'
        ledger.write_bytes(ledger.read_bytes()[:-7])
        code, said = self.run_command('E_901/TOY_A_V1')
        self.assertEqual(code, EXIT_REFUSED, said)
        self.assertIn('never guessed', said[-1])
        self.assertEqual(self.retired_file(), {})
        self.assertEqual(self.backups, [], 'nothing changed, no backup')

    def test_a_valid_boundary_and_reason_are_never_moved(self):
        """A valid file whose other game has no draw yet: that game's draw is added; the kept draw and the file's
        own reason stay, whatever reason is typed now (WD-B03, WD-B11)."""
        self.write_retired_file('; retired\nretired_from_POWERBALL = 1150\nreason = the first reason\n')
        code, said = self.run_command('E_901/TOY_A_V1', 'another', 'reason')
        self.assertEqual(code, EXIT_DONE, said)
        self.assertEqual(self.retired_file(), {'retired_from_POWERBALL': '1150',
                                               'retired_from_OZLOTTO': str(OZLOTTO_LAST + 1),
                                               'reason': 'the first reason'})

    def test_a_valid_file_without_a_reason_stays_without_one(self):
        """A valid file with no reason, or an empty one, keeps exactly that when its other game's draw is added: the
        reason typed now is for a new retirement only (B1-B02, WD-B11, entry 913)."""
        for own, expected in (('', None), ('reason = \n', '')):
            with self.subTest(own=own):
                self.write_retired_file(f'; retired\nretired_from_POWERBALL = 1150\n{own}')
                code, said = self.run_command('E_901/TOY_A_V1', 'a', 'new', 'reason')
                self.assertEqual(code, EXIT_DONE, said)
                found = self.retired_file()
                self.assertEqual(found['retired_from_POWERBALL'], '1150')
                self.assertEqual(found['retired_from_OZLOTTO'], str(OZLOTTO_LAST + 1))
                self.assertEqual(found.get('reason'), expected)

    def test_a_repeat_changes_nothing(self):
        """Retiring a method already validly retired in every game changes nothing and makes no backup."""
        self.run_command('E_901/TOY_A_V1', 'old')
        before = self.retired_file()
        self.backups.clear()
        code, said = self.run_command('E_901/TOY_A_V1', 'new')
        self.assertEqual(code, EXIT_DONE, said)
        self.assertEqual(self.retired_file(), before)
        self.assertEqual(self.backups, [])
        self.assertTrue(any('already retired' in line for line in said), said)

    def test_a_garbled_file_is_settled(self):
        """A file that is read but is not a valid retirement file is written afresh from the draws known now."""
        self.write_retired_file('; retired\nretired_from_POWERBALL = soon\n')
        code, said = self.run_command('E_901/TOY_A_V1', 'settled')
        self.assertEqual(code, EXIT_DONE, said)
        self.assertEqual(self.retired_file()['retired_from_POWERBALL'], str(POWERBALL_LAST + 1))
        self.assertTrue(any('unreadable retirement file is settled' in line for line in said), said)

    @unittest.skipIf(os.name == 'nt' or os.geteuid() == 0, 'needs a file that cannot be read (POSIX, not root)')
    def test_a_file_that_cannot_be_reached_stops(self):
        """A retirement file that is there but cannot be read is neither missing nor garbled: refused."""
        path = self.write_retired_file('; retired\nretired_from_POWERBALL = 1150\n')
        path.chmod(0)
        try:
            code, said = self.run_command('E_901/TOY_A_V1')
        finally:
            path.chmod(0o644)
        self.assertEqual(code, EXIT_REFUSED, said)
        self.assertIn('cannot be read', said[-1])

    def test_a_file_that_cannot_be_reached_is_never_taken_as_absent(self):
        """A retirement file whose reading fails with a permission fault (mocked, on any system) is refused before
        anything is changed, by retire and by reinstate; a folder where the file should be is refused too (B1-B01:
        from Python 3.14 exists and is_file answer False for such a file)."""
        path = self.write_retired_file('; retired\nretired_from_POWERBALL = 1150\n')
        real_lstat = os.lstat

        def lstat(target, *arguments, **keywords):
            """The real lstat, except for the retirement file, which cannot be reached."""
            if Path(target) == path:
                raise PermissionError(13, 'Permission denied', str(target))
            return real_lstat(target, *arguments, **keywords)

        for retiring in (True, False):
            with self.subTest(retiring=retiring), mock.patch.object(method_status.os, 'lstat', lstat):
                code, said = self.run_command('E_901/TOY_A_V1', retiring=retiring)
                self.assertEqual(code, EXIT_REFUSED, said)
                self.assertIn('cannot be reached', said[-1])
        self.assertEqual(self.retired_file(), {'retired_from_POWERBALL': '1150'}, 'left as it was')
        self.assertEqual(self.backups, [])
        path.unlink()
        path.mkdir()
        code, said = self.run_command('E_901/TOY_A_V1')
        self.assertEqual(code, EXIT_REFUSED, said)
        self.assertIn('not an ordinary file', said[-1])
        self.assertTrue(path.is_dir(), 'left as it was')

    def test_results_that_cannot_be_reached_are_never_taken_as_absent(self):
        """A game whose results cannot be read, and whose files cannot even be looked at (mocked permission fault),
        is refused, not taken as a game with no results yet (B1-B01)."""
        master = self.tree_root / 'source_data' / 'OZLOTTO_results_master.csv'
        real_lstat = os.lstat

        def lstat(target, *arguments, **keywords):
            """The real lstat, except for Oz Lotto's results file, which cannot be reached."""
            if Path(target) == master:
                raise PermissionError(13, 'Permission denied', str(target))
            return real_lstat(target, *arguments, **keywords)

        (self.tree_root / 'source_data' / 'OZLOTTO_results_master_ledger.csv').unlink()
        with mock.patch.object(method_status.os, 'lstat', lstat):
            code, said = self.run_command('E_901/TOY_A_V1')
        self.assertEqual(code, EXIT_REFUSED, said)
        self.assertIn('cannot be reached', said[-1])
        self.assertEqual(self.retired_file(), {})

    def test_a_family_is_planned_whole_with_one_backup(self):
        """Every method of a family is retired, with one backup; a family with a refused member is refused whole."""
        code, said = self.run_command('E_901', 'family retired')
        self.assertEqual(code, EXIT_DONE, said)
        self.assertEqual(self.backups, ['before retire'])
        for name in ('TOY_A_V1', 'TOY_B_V1'):
            self.assertEqual(self.retired_file(name)['reason'], 'family retired')

    def test_a_family_with_a_refused_member_is_refused_whole(self):
        """One member whose retirement file cannot be decided refuses the family: nothing written (planted)."""
        ledger = self.tree_root / 'source_data' / 'POWERBALL_results_master_ledger.csv'
        self.write_retired_file('; retired\nretired_from_OZLOTTO = 1400\n', name='TOY_B_V1')
        ledger.write_bytes(ledger.read_bytes()[:-7])
        code, said = self.run_command('E_901')
        self.assertEqual(code, EXIT_REFUSED, said)
        self.assertEqual(self.retired_file('TOY_A_V1'), {})
        self.assertEqual(self.retired_file('TOY_B_V1'), {'retired_from_OZLOTTO': '1400'})

    def test_a_family_with_a_member_that_fails_its_checks_is_refused_whole(self):
        """A family whose one member is valid and whose other fails its checks (its declaration is not readable)
        is refused whole, naming the broken member, for retire and reinstate: never the valid member alone (B1-B01).
        Naming the valid member alone still works: a broken variant outside the request is no gate."""
        declaration = fx.method_folder(self.tree_root, 'E_901', 'TOY_B_V1') / 'VARIANT.json'
        declaration.write_bytes(b'not a declaration')
        for retiring in (True, False):
            with self.subTest(retiring=retiring):
                code, said = self.run_command('E_901', retiring=retiring)
                self.assertEqual(code, EXIT_REFUSED, said)
                self.assertIn('E_901/TOY_B_V1 fails its checks', said[-1])
                self.assertEqual(self.retired_file('TOY_A_V1'), {})
        self.assertEqual(self.backups, [])
        code, said = self.run_command('E_901/TOY_A_V1', 'alone')
        self.assertEqual(code, EXIT_DONE, said)
        self.assertEqual(self.retired_file('TOY_A_V1')['reason'], 'alone')

    def test_show_writes_nothing(self):
        """--show says what would be done and writes nothing."""
        code, said = self.run_command('E_901/TOY_A_V1', '--show')
        self.assertEqual(code, EXIT_DONE, said)
        self.assertEqual(self.retired_file(), {})
        self.assertEqual(self.backups, [])
        self.assertIn('nothing was written', said[-1])

    def test_a_method_not_held_is_refused(self):
        """A method this tree does not hold, or a name of neither form: refused."""
        for name in ('E_901/NOT_HERE_V1', 'E_999', 'TOY_A_V1'):
            code, said = self.run_command(name)
            self.assertEqual(code, EXIT_REFUSED, (name, said))
        self.assertEqual(self.backups, [])

    def test_the_lock_is_taken(self):
        """While another command holds the tree's lock, the command refuses and changes nothing."""
        lock = self.tree_root / RECORDS_FOLDER / LOCK_NAME
        lock.parent.mkdir(parents=True, exist_ok=True)
        lock.write_text('another command\n', encoding='ascii')
        code, said = self.run_command('E_901/TOY_A_V1')
        self.assertEqual(code, EXIT_REFUSED, said)
        self.assertEqual(self.retired_file(), {})

    def test_a_write_that_fails_part_way_names_what_was_done(self):
        """If a file cannot be written part-way, the command stops, names what was and was not changed, exit 1."""
        blocked = fx.method_folder(self.tree_root, 'E_901', 'TOY_B_V1') / (method_flags.RETIRED_NAME
                                                                           + method_flags.STAGED_SUFFIX)
        blocked.mkdir()                                     # a folder where the staged file must be written
        code, said = self.run_command('E_901', 'gone')
        self.assertEqual(code, EXIT_PART_WAY, said)
        self.assertIn('Changed: E_901/TOY_A_V1. Not changed: E_901/TOY_B_V1.', said[-1])


class ReinstateTest(StatusCase):
    """Reinstate_Method.bat."""

    def test_removes_the_file_and_keeps_the_start(self):
        """Reinstating removes the retirement file, with a backup first, and leaves IN_PLACE_SINCE alone."""
        self.run_command('E_901/TOY_A_V1', 'old')
        fx.set_in_place(self.tree_root, 'E_901', 'TOY_A_V1', 1155)
        start = (fx.method_folder(self.tree_root, 'E_901', 'TOY_A_V1') / method_flags.IN_PLACE_NAME).read_bytes()
        self.backups.clear()
        code, said = self.run_command('E_901/TOY_A_V1', retiring=False)
        self.assertEqual(code, EXIT_DONE, said)
        self.assertEqual(self.retired_file(), {})
        self.assertEqual(self.backups, ['before reinstate'])
        self.assertEqual((fx.method_folder(self.tree_root, 'E_901', 'TOY_A_V1')
                          / method_flags.IN_PLACE_NAME).read_bytes(), start)
        self.assertIsNone(self.status(self.tree_root, 'TOY_A_V1').withdrawn_from)

    def test_asks_nothing_of_the_results(self):
        """Unreadable results do not refuse a reinstatement: it needs no draw."""
        self.write_retired_file('; retired\nretired_from_POWERBALL = 1150\n')
        ledger = self.tree_root / 'source_data' / 'POWERBALL_results_master_ledger.csv'
        ledger.write_bytes(ledger.read_bytes()[:-7])
        code, said = self.run_command('E_901/TOY_A_V1', retiring=False)
        self.assertEqual(code, EXIT_DONE, said)
        self.assertEqual(self.retired_file(), {})

    def test_a_garbled_file_is_removed(self):
        """A garbled retirement file is settled by reinstating too."""
        self.write_retired_file('not a retirement file at all\n')
        code, said = self.run_command('E_901/TOY_A_V1', retiring=False)
        self.assertEqual(code, EXIT_DONE, said)
        self.assertEqual(self.retired_file(), {})

    def test_not_retired_changes_nothing(self):
        """A method that is not retired: nothing to do, no backup."""
        code, said = self.run_command('E_901/TOY_A_V1', retiring=False)
        self.assertEqual(code, EXIT_DONE, said)
        self.assertEqual(self.backups, [])
        self.assertIn('nothing to do', said[-1])

    def test_takes_one_name_only(self):
        """Reinstate takes one method or family; extra words are refused."""
        code, said = self.run_command('E_901/TOY_A_V1', 'please', retiring=False)
        self.assertEqual(code, EXIT_REFUSED, said)


if __name__ == '__main__':
    unittest.main()
