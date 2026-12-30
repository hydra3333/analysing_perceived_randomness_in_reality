"""Tests of opening a results database (R-052): which file is meant, how it stands against its tree, the connection
on the file and in memory, the size check, and saving back.

The tests hold the rules of doc/Predictive_Randomness_R052_Delivery_And_Working_Design_v0_8.md (RAT-193), section 4,
and of the Model design's section 7.4, on invented databases (and, for "matches", one built by the real build from
an invented tree worked by the real job).

Which of the project's own modules it uses
    db_find, db_status, db_session, db_build (DB/system/)   the code under test, and the names
    file_form (deploy/)              the project's checker of a file's form
    db_fixtures, research_fixtures, test_research_db_build (tests/)   invented databases and trees

What uses it
    The project's test suite.
"""
import os
import shutil
import sqlite3
import sys
import unittest
from pathlib import Path
from unittest import mock

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
for _folder in ('src', 'src/methods', '.', 'DB/system', 'infrastructure/deploy', 'tests'):
    if str(REPOSITORY_ROOT / _folder) not in sys.path:
        sys.path.insert(0, str(REPOSITORY_ROOT / _folder))

import db_build                                             # noqa: E402  (after the path lines above)
import db_find                                              # noqa: E402
import db_session                                           # noqa: E402
import db_status                                            # noqa: E402
import file_form                                            # noqa: E402
import research_fixtures as fx                              # noqa: E402
from db_find import DatabaseRefused                         # noqa: E402
from db_fixtures import GAME, LAST_DRAW, LATER_STAMP, STAMP, DatabaseCase, everything_in, small_database  # noqa: E402
from infrastructure.shared.settings import read_settings  # noqa: E402
from test_research_db_build import build, give_installed_records, made, worked_tree      # noqa: E402

OTHER = 'OZLOTTO'
GIGABYTE = db_session.GIGABYTE
NAMES = ['accepted results', 'science identity', 'report inventory', 'reporting part', 'database software']
NEW_FILES = ('DB/system/db_find.py', 'DB/system/db_status.py', 'DB/system/db_session.py',
             'tests/db_fixtures.py', 'tests/test_research_db_session.py')


def words_of(found: list) -> list:
    """The five words of db_status.compare's result, in order."""
    return [word for _, word, _ in found]


class WhichDatabase(DatabaseCase):
    """What <database> means."""

    def test_a_games_name_is_the_database_with_the_latest_stamp_in_its_name_among_the_built_names_only(self):
        later = small_database(self.db, last_draw=LAST_DRAW + 1, stamp=LATER_STAMP)
        for name in ('DB_POWERBALL_FAILED_20271231_000000000.build_report.txt', 'my_copy.sqlite',
                     'DB_POWERBALL_d1160_20271231_000000000_mine.sqlite', 'DB_POWERBALL_BUILDING_20271231_000000000.sqlite',
                     'DB_OZLOTTO_d1160_20271231_000000000.sqlite'):
            (self.db / name).write_bytes(b'x')
        (self.db / 'archived').mkdir()
        shutil.copy(later, self.db / 'archived' / 'DB_POWERBALL_d1160_20271231_000000000.sqlite')
        (self.db / 'DB_POWERBALL_d1160_20271231_000000001.sqlite').mkdir()
        for word in ('POWERBALL', 'powerball'):
            found = db_find.find(word, self.db)
            self.assertEqual((found.path, found.game_id, found.later), (later, GAME, None))
            self.assertIn('the latest POWERBALL database in DB, by the stamp in its name', found.how)

    def test_a_saved_copy_with_a_newer_stamp_is_chosen_and_a_later_draws_database_is_named(self):
        further = small_database(self.db, last_draw=LAST_DRAW + 2, stamp='20261223_120000000')
        saved = small_database(self.db, stamp='20261224_100000000')
        found = db_find.find(GAME, self.db)
        self.assertEqual(found.path, saved)
        self.assertIn(f'{further.name} (through draw {LAST_DRAW + 2})', found.later)
        lines = db_status.status_lines(read_settings(self.made), found, {'bld_gam_id': GAME, 'bld_stamp': STAMP,
                                       'bld_tree_role': 'DEV', 'bld_tree_root': 'x', 'bld_last_drw_number': 1160})
        self.assertIn('NOTE: a database through a later draw is there too', '\n'.join(lines))

    def test_none_and_a_name_that_does_not_exist_are_errors_and_nothing_is_made(self):
        before = self.files()
        for word, said in ((OTHER, 'there is no database of OZLOTTO'), ('absent.sqlite', 'there is no file'),
                           (str(self.db / 'archived'), 'there is no file')):
            with self.assertRaisesRegex(DatabaseRefused, said):
                db_session.connect(word, tree_folder=self.made, say=lambda line: None)
        with self.assertRaisesRegex(DatabaseRefused, 'cannot be'):
            db_session.open_file(self.db / 'absent.sqlite', readonly=False, isolation_level=None)
        self.assertEqual(self.files(), before, 'not even where the file goes between the finding and the opening')

    def test_a_file_is_reached_by_its_name_from_the_folder_the_command_is_in_and_then_from_db(self):
        mine = small_database(self.db, name='mine.sqlite')
        self.assertEqual(db_find.find('mine.sqlite', self.db).path, mine)
        nearer = small_database(self.root, name='mine.sqlite')
        there = os.getcwd()
        try:
            os.chdir(self.root)
            found = db_find.find('mine.sqlite', self.db)
        finally:
            os.chdir(there)
        self.assertEqual((os.path.realpath(found.path), found.game_id), (os.path.realpath(nearer), None))

    def test_a_file_whose_inside_says_another_game_and_one_that_is_no_results_database_are_refused(self):
        other = small_database(self.db, game_id=OTHER, last_draw=1480)
        self.path.unlink()
        other.rename(self.db / f'DB_POWERBALL_d1480_{STAMP}.sqlite')
        with self.assertRaisesRegex(DatabaseRefused, 'inside it says OZLOTTO. No other file was taken in its place'):
            db_session.connect(GAME, tree_folder=self.made, say=lambda line: None)
        plain = self.db / 'plain.sqlite'
        sqlite3.connect(plain).execute('CREATE TABLE build (a)').connection.close()
        (self.db / 'text.sqlite').write_bytes(b'this is not a database at all, but it is long enough to be read ' * 20)
        for name, said in (('plain.sqlite', 'it lacks the mark'), ('text.sqlite', 'file is not a database')):
            with self.assertRaisesRegex(DatabaseRefused, said):
                db_session.connect(name, tree_folder=self.made, say=lambda line: None)
        gone = small_database(self.db, name='gone.sqlite')
        with sqlite3.connect(gone) as database:
            database.execute('DELETE FROM build')
        database.close()
        with self.assertRaisesRegex(DatabaseRefused, 'its build table holds 0 rows'):
            db_session.connect('gone.sqlite', tree_folder=self.made, say=lambda line: None)


class HowItStands(fx.JobCase):
    """The five comparisons, each in each of the four words it can have."""

    def test_a_database_just_built_matches_in_all_and_each_marker_that_moves_is_the_one_that_differs(self):
        tree = worked_tree(self, games=(GAME,))
        code, _ = build(tree, GAME)
        self.assertEqual(code, 0)
        settings, path = read_settings(tree), tree / 'DB' / made(tree)['databases'][0]
        said = []
        with fx.ImportPath(tree):
            database = db_session.connect(GAME, tree_folder=tree, say=said.append)
            self.addCleanup(database.close)
            facts = database.facts
            self.assertEqual(facts['bld_report_inventory_state'], 'READ')
            self.assertEqual([name for name, _, _ in db_status.compare(settings, facts)], NAMES)
            self.assertEqual(words_of(db_status.compare(settings, facts)), ['matches'] * 5)
            text = '\n'.join(said)
            self.assertTrue(said[0].startswith(f'{path.name}   (the latest POWERBALL database in DB'), text)
            self.assertIn(f'built {facts["bld_stamp"]} in DEV at', text)
            self.assertIn(f'POWERBALL through draw {LAST_DRAW}', ' '.join(text.split()))
            for name in NAMES:
                self.assertRegex(text, rf'(?m)^    {name} +matches$')
            for place, change in enumerate((
                    {'bld_results_sha256': '0' * 64}, {'bld_science_identity_sha256': '0' * 64},
                    {'bld_report_inventory_sha256': '0' * 64}, {'bld_reporting_fingerprint': '0' * 64},
                    {'bld_database_fingerprint': '0' * 64})):
                self.assertEqual(words_of(db_status.compare(settings, facts | change)),
                                 ['matches'] * place + ['differs'] + ['matches'] * (4 - place))
            self.assertEqual(words_of(db_status.compare(settings, facts | {'bld_rsv_version': 9}))[0], 'differs',
                             'the version of the results is compared as well as their digest')
            self.the_tree_itself_moves(tree, settings, facts)

    def the_tree_itself_moves(self, tree, settings, facts):
        """The tree changes, not the row: a file of each marker, then evidence gone, then the tree busy."""
        with open(tree / 'DB' / 'system' / 'db_checks.py', 'ab') as file:
            file.write(b'#\r\n')
        (tree / 'src' / 'reporting').mkdir(parents=True, exist_ok=True)     # an invented tree has none of its own
        (tree / 'src' / 'reporting' / 'another.py').write_bytes(b'#\r\n')
        self.assertEqual(words_of(db_status.compare(settings, facts))[3:], ['differs', 'differs'])
        folder = tree / 'results' / 'research' / GAME
        inventory = next((folder / 'reports').glob('*INVENTORY*'), None) or next(
            path for path in (folder / 'reports').iterdir() if 'inventory' in path.name.lower())
        inventory.unlink()
        (folder / 'SCIENCE_IDENTITY.json').unlink()
        found = db_status.compare(settings, facts)
        self.assertEqual(words_of(found)[1:3], ['not checked', 'not checked'], 'missing evidence is never a match')
        self.assertIn('the evidence in this tree cannot be read', found[1][2])
        for state in ('ABSENT', 'UNREADABLE'):
            never = facts | {'bld_report_inventory_state': state, 'bld_report_inventory_sha256': None}
            self.assertEqual(words_of(db_status.compare(settings, never))[2], 'not loaded')
        lock = tree / 'records' / 'TREE.lock'
        lock.write_text('research job', encoding='utf-8')
        found = db_status.compare(settings, facts)
        self.assertEqual(words_of(found), ['not checked'] * 5)
        self.assertIn('the tree is busy', found[0][2])
        said = '\n'.join(db_status.status_lines(settings, db_find.find(GAME, tree / 'DB'), facts))
        self.assertRegex(said, r'accepted results +not checked \(the tree is busy', 'the word is said with its reason')
        self.assertTrue(lock.is_file(), 'the lock is another command\'s, and stays')

    def test_in_a_qa_tree_the_software_is_compared_as_it_lies_there_and_a_missing_record_or_file_is_not_checked(self):
        tree = fx.make_tree(self.root / 'tree', role='QA')
        from test_research_db_build import copy_db
        copy_db(tree)
        settings, facts = read_settings(tree), {'bld_gam_id': GAME, 'bld_database_fingerprint': 'e' * 64}
        self.assertEqual(db_status.compare(settings, facts)[4][1], 'not checked')
        give_installed_records(tree)
        import db_software
        facts['bld_database_fingerprint'] = db_software.read_record(tree)['fingerprint']
        self.assertEqual(db_status.compare(settings, facts)[4], ('database software', 'matches', None))
        with open(tree / 'DB' / 'system' / 'db_checks.py', 'ab') as file:
            file.write(b'#\r\n')
        self.assertEqual(db_status.compare(settings, facts)[4][1], 'differs')
        (tree / 'DB' / 'system' / 'db_checks.py').unlink()
        found = db_status.compare(settings, facts)[4]
        self.assertEqual(found[1], 'not checked')
        self.assertIn('system/db_checks.py of the installed database software is missing', found[2])


class TheConnection(DatabaseCase):
    """The connection on the file and in memory, read-only, and the size check."""

    def connect(self, word=GAME, **options):
        """Open quietly and close at the test's end."""
        options.setdefault('say', lambda line: None)
        database = db_session.connect(word, tree_folder=self.made, **options)
        self.addCleanup(database.close)
        return database

    def test_the_owners_settings_are_on_in_every_route_and_sqlites_own_for_the_rest(self):
        with mock.patch.object(db_session, 'installed_ram', return_value=GIGABYTE):
            for options, journal in (({}, 'delete'), ({'readonly': True}, 'delete'), ({'memory': True}, 'memory'),
                                     ({'memory': True, 'readonly': True}, 'memory')):
                database = self.connect(**options)
                found = [database.execute(f'PRAGMA {name}').fetchone()[0]
                         for name in ('foreign_keys', 'recursive_triggers', 'journal_mode', 'synchronous')]
                self.assertEqual(found, [1, 1, journal, 2], options)
                self.assertEqual(database.execute('SELECT "no such field"').fetchone(), ('no such field',),
                                 'his SQL keeps SQLite\'s default on double-quoted strings')

    def test_read_only_refuses_every_change_on_the_file_and_in_memory(self):
        before = self.path.read_bytes()
        with mock.patch.object(db_session, 'installed_ram', return_value=GIGABYTE):
            for memory in (False, True):
                database = self.connect(memory=memory, readonly=True)
                for statement in ('CREATE TABLE mine (a)', 'DELETE FROM draw', 'UPDATE draw SET drw_has_drawn_results = 0',
                                  'DROP TABLE build', 'INSERT INTO draw VALUES (9999, 0)'):
                    with self.assertRaisesRegex(sqlite3.Error, 'readonly'):
                        database.execute(statement)
                self.assertGreater(database.execute('SELECT count(*) FROM draw').fetchone()[0], 0)
                for save in (db_session.save_as, ):
                    with self.assertRaisesRegex(DatabaseRefused, 'read-only'):
                        save(database, self.db / 'new.sqlite')
        self.assertEqual(self.path.read_bytes(), before)

    def test_the_size_check_below_at_and_above_the_limit_and_which_figure_of_ram_it_used(self):
        with mock.patch.object(db_session, 'installed_ram', return_value=4 * GIGABYTE):
            for size in (1, 3 * GIGABYTE - 1, 3 * GIGABYTE):
                self.assertIn('within 75 per cent of the installed RAM (4.0 GB)', db_session.size_check(size))
            with self.assertRaisesRegex(DatabaseRefused, 'too large .* more than 75 per cent of the installed RAM'):
                db_session.size_check(3 * GIGABYTE + 1)
        with mock.patch.object(db_session, 'installed_ram', return_value=None):
            with mock.patch.object(db_session, 'usable_ram', return_value=4 * GIGABYTE):
                self.assertIn('the RAM Windows reports as usable', db_session.size_check(1))
                with self.assertRaisesRegex(DatabaseRefused, 'the RAM Windows reports as usable'):
                    db_session.size_check(3 * GIGABYTE + 1)
            with mock.patch.object(db_session, 'usable_ram', return_value=None):
                with self.assertRaisesRegex(DatabaseRefused, 'cannot be read from Windows'):
                    self.connect(memory=True)
        self.connect().execute('SELECT 1')

    def test_the_size_is_the_larger_of_the_files_and_its_pages(self):
        said = []
        with mock.patch.object(db_session, 'installed_ram', return_value=GIGABYTE), \
                mock.patch.object(db_session, 'size_check', side_effect=lambda size: said.append(size) or 'x') as check:
            self.connect(memory=True)
        self.assertEqual(said, [self.path.stat().st_size])
        self.assertEqual(check.call_count, 1)

    @unittest.skipUnless(sys.platform == 'win32', 'the PC\'s RAM is read from Windows')
    def test_windows_gives_both_figures_of_ram_and_the_usable_is_not_the_larger(self):
        installed, usable = db_session.installed_ram(), db_session.usable_ram()
        self.assertGreater(usable, GIGABYTE)
        self.assertGreaterEqual(installed, usable)


class SavingBack(DatabaseCase):
    """What is done in memory is kept only by a save, and a save never harms the original."""

    def setUp(self):
        super().setUp()
        ram = mock.patch.object(db_session, 'installed_ram', return_value=GIGABYTE)
        ram.start()
        self.addCleanup(ram.stop)
        self.said = []

    def worked(self):
        """The database opened in memory with a table of the owner's made in it and committed."""
        database = db_session.connect(GAME, memory=True, tree_folder=self.made, say=self.said.append)
        self.addCleanup(database.close)
        database.execute('CREATE TABLE mine (a INTEGER REFERENCES draw (drw_number))')
        database.execute('INSERT INTO mine VALUES (1150)')
        database.commit()
        return database

    def holds_the_work(self, path: Path) -> bool:
        """True if a file, reopened, is sound, in the ordinary mode, and holds the table and its row."""
        return (self.query(path, 'SELECT a FROM mine') == [(1150,)] and self.query(path, 'PRAGMA integrity_check') ==
                [('ok',)] and self.query(path, 'PRAGMA journal_mode') == [('delete',)])

    def test_without_a_save_the_file_is_untouched_byte_for_byte(self):
        before = self.files()
        self.worked().close()
        self.assertEqual(self.files(), before)

    def test_an_unchanged_ordinary_file_is_replaced_in_one_step_and_a_second_save_of_the_session_too(self):
        database = self.worked()
        self.assertEqual(db_session.save(database, say=self.said.append), self.path)
        self.assertTrue(self.holds_the_work(self.path))
        self.assertEqual(self.query(self.path, 'SELECT bld_stamp FROM build'), [(STAMP,)], 'the build\'s own stamp')
        database.execute('INSERT INTO mine VALUES (1151)')
        database.commit()
        self.assertEqual(db_session.save(database, say=self.said.append), self.path)
        self.assertEqual(self.query(self.path, 'SELECT count(*) FROM mine'), [(2,)])
        self.assertEqual(list(self.files()), [self.path.name], 'and no working file is left')

    def test_a_file_changed_since_even_at_the_same_size_or_with_a_companion_file_is_left_and_a_new_one_made(self):
        def longer():
            with sqlite3.connect(self.path) as other:
                other.execute('CREATE TABLE elsewhere (a)')
            other.close()

        def same_size():
            size, about = self.path.stat().st_size, self.path.stat()
            with sqlite3.connect(self.path) as other:
                other.execute("UPDATE build SET bld_pc = 'ANOTHER!'")
            other.close()
            os.utime(self.path, ns=(about.st_atime_ns, about.st_mtime_ns))      # only the change count now tells
            self.assertEqual(self.path.stat().st_size, size)

        def companion():
            Path(f'{self.path}-wal').write_bytes(b'')

        for change in (longer, same_size, companion):
            with self.subTest(change.__name__):
                database = self.worked()
                change()
                before = self.files()
                path = db_session.save(database, say=self.said.append)
                self.assertRegex(path.name, rf'^DB_POWERBALL_d{LAST_DRAW}_\d{{8}}_\d{{9}}\.sqlite$')
                self.assertNotEqual(path, self.path)
                self.assertTrue(self.holds_the_work(path))
                after = self.files()
                after.pop(path.name)
                self.assertEqual(after, before, 'the original and its companions are byte for byte as they were')
                self.assertIn(f'{self.path.name} was NOT replaced', ' '.join('\n'.join(self.said).split()))
                path.unlink()

    def test_a_file_in_wal_mode_goes_to_a_new_name_and_a_change_still_in_its_companion_is_in_the_copy(self):
        writer = sqlite3.connect(self.path, isolation_level=None)
        self.addCleanup(writer.close)
        writer.execute('PRAGMA journal_mode = WAL')
        writer.execute('PRAGMA wal_autocheckpoint = 0')
        writer.execute('CREATE TABLE in_the_companion (a)')
        self.assertGreater(Path(f'{self.path}-wal').stat().st_size, 0)
        database = self.worked()
        before = {name: data for name, data in self.files().items() if not name.endswith('-shm')}
        path = db_session.save(database, say=self.said.append)
        self.assertNotEqual(path, self.path)
        self.assertTrue(self.holds_the_work(path), 'and the new file is an ordinary one')
        self.assertEqual(self.query(path, 'SELECT count(*) FROM in_the_companion'), [(0,)])
        self.assertEqual({name: data for name, data in self.files().items()
                          if name != path.name and not name.endswith('-shm')}, before)

    def test_a_file_held_by_another_program_goes_to_a_new_name(self):
        database = self.worked()
        before = self.path.read_bytes()
        with mock.patch.object(os, 'replace', side_effect=PermissionError('held open')):
            path = db_session.save(database, say=self.said.append)
        self.assertNotEqual(path, self.path)
        self.assertTrue(self.holds_the_work(path))
        self.assertEqual(self.path.read_bytes(), before)

    def test_a_save_that_fails_leaves_the_original_whole_no_working_file_and_the_work_in_memory(self):
        database = self.worked()
        before = self.files()
        with mock.patch.object(db_session.sqlite3, 'connect', side_effect=sqlite3.OperationalError('disk is full')):
            for save in (lambda: db_session.save(database), lambda: db_session.save_as(database, self.db / 'n.sqlite')):
                with self.assertRaisesRegex(DatabaseRefused, 'NOTHING WAS SAVED'):
                    save()
        self.assertEqual(self.files(), before)
        self.assertEqual(database.execute('SELECT a FROM mine').fetchall(), [(1150,)])
        path = db_session.save_as(database, self.root / 'elsewhere.sqlite', say=self.said.append)
        self.assertTrue(self.holds_the_work(path), 'and it can still be saved elsewhere')

    def test_a_copy_that_is_not_sound_is_never_put_in_place(self):
        database = self.worked()
        database.facts['bld_stamp'] = '19990101_000000000'
        before = self.files()
        with self.assertRaisesRegex(DatabaseRefused, 'not sound'):
            db_session.save(database)
        self.assertEqual(self.files(), before)

    def test_a_copy_being_saved_ends_as_a_database_does_so_that_no_release_and_no_git_takes_it(self):
        import db_lists
        database = self.worked()
        listed = self.db / 'his_folder'
        listed.mkdir()
        (listed / 'a.sql').write_bytes(b'SELECT 1;')
        (self.db / db_lists.OWNER_LIST).write_bytes(b'[Folders]\r\nhis_folder\r\n')
        found = []

        def cut_off(working, final):
            """In place of the naming: what lies in the folder at that moment, and what the list then gives."""
            for ending in db_session.COMPANIONS:
                Path(f'{working}{ending}').write_bytes(b'x')
            found.append((working.name, db_lists.read_list(self.db, db_lists.OWNER_LIST).files,
                          db_find.BUILT_FORM.fullmatch(working.name)))
            raise OSError('cut off')
        with mock.patch.object(db_session.db_writer, 'name_it', cut_off):
            with self.assertRaisesRegex(DatabaseRefused, 'NOTHING WAS SAVED'):
                db_session.save_as(database, listed / 'copy.sqlite')
        self.assertRegex(found[0][0], r'^DB_POWERBALL_SAVING_\d{8}_\d{9}\.sqlite$')
        self.assertEqual(found[0][1:], (('his_folder/a.sql',), None), 'not carried, and never "the latest"')
        self.assertEqual([path.name for path in listed.iterdir()], ['a.sql'], 'and all of it is cleaned up')

    def test_a_working_name_that_another_took_and_its_companions_are_never_touched(self):
        database = self.worked()
        taken = self.db / db_session.SAVING_NAME.format(game=GAME, stamp=STAMP)
        for ending in ('', '-wal', '-journal'):
            Path(f'{taken}{ending}').write_bytes(b'another program\'s')
            with mock.patch.object(db_build, 'stamp_now', side_effect=[STAMP, LATER_STAMP]):
                path = db_session.save_as(database, self.db / 'new.sqlite', say=self.said.append)
            self.assertTrue(self.holds_the_work(path))
            with mock.patch.object(db_build, 'stamp_now', return_value=STAMP):
                with self.assertRaisesRegex(DatabaseRefused, 'no free working name'):
                    db_session.save_as(database, self.db / 'other.sqlite')
            with mock.patch.object(db_session.db_writer, 'is_free', return_value=True), \
                    mock.patch.object(db_build, 'stamp_now', return_value=STAMP):
                if ending == '':            # the name is taken between the look and the making
                    with self.assertRaisesRegex(DatabaseRefused, 'no free working name'):
                        db_session.save_as(database, self.db / 'other.sqlite')
            self.assertEqual(Path(f'{taken}{ending}').read_bytes(), b'another program\'s')
            Path(f'{taken}{ending}').unlink()
            path.unlink()

    def test_a_session_says_where_the_last_save_lies_before_it_announces_it_and_never_where_an_earlier_one_does(self):
        database, asked = self.worked(), []

        def say(line):
            asked.append((database.saved, line))
        for made in (lambda: db_session.save(database, say=say),
                     lambda: db_session.save_as(database, self.db / 'new.sqlite', say=say)):
            asked.clear()
            path = made()
            self.assertEqual({saved for saved, _ in asked}, {path})
        with self.assertRaisesRegex(DatabaseRefused, 'already there'):
            db_session.save_as(database, self.db / 'new.sqlite')
        self.assertIsNone(database.saved)

    def test_a_new_database_is_never_given_a_name_beside_which_anothers_companion_lies(self):
        database = self.worked()
        for ending in db_session.COMPANIONS:
            left = Path(f'{self.db / "new.sqlite"}{ending}')
            left.write_bytes(b'left behind')
            with self.assertRaisesRegex(DatabaseRefused, 'a companion file'):
                db_session.save_as(database, self.db / 'new.sqlite')
            self.assertEqual(left.read_bytes(), b'left behind')
            left.unlink()
        with mock.patch.object(db_build, 'stamp_now', side_effect=[STAMP, LATER_STAMP]):
            Path(f'{self.path}-shm').write_bytes(b'x')
            self.path.rename(self.db / 'moved.sqlite')
            path = db_find.new_database_path(self.db, database.facts)
        self.assertIn(LATER_STAMP, path.name, 'nor by the tool itself')

    def test_save_as_makes_a_new_file_and_never_writes_over_one(self):
        database = self.worked()
        new = self.db / 'new.sqlite'
        self.assertEqual(db_session.save_as(database, new, say=self.said.append), new)
        self.assertTrue(self.holds_the_work(new))
        held = new.read_bytes()
        with self.assertRaisesRegex(DatabaseRefused, 'already there'):
            db_session.save_as(database, new)
        self.assertEqual(new.read_bytes(), held)
        with self.assertRaisesRegex(DatabaseRefused, 'there is no folder'):
            db_session.save_as(database, self.db / 'nowhere' / 'new.sqlite')

    def test_uncommitted_work_and_a_database_on_the_file_are_not_saved_back(self):
        database = self.worked()
        database.execute('DELETE FROM mine')
        for save in (lambda: db_session.save(database), lambda: db_session.save_as(database, self.db / 'n.sqlite')):
            with self.assertRaisesRegex(DatabaseRefused, 'has not been committed'):
                save()
        on_file = db_session.connect(GAME, tree_folder=self.made, say=self.said.append)
        self.addCleanup(on_file.close)
        with self.assertRaisesRegex(DatabaseRefused, 'worked in on the file itself'):
            db_session.save(on_file)
        copy = db_session.save_as(on_file, self.db / 'whole.sqlite', say=self.said.append)
        self.assertEqual(everything_in(copy), everything_in(self.path), 'a whole copy of a file can be made')


class TheForm(unittest.TestCase):

    def test_the_new_files_are_in_their_form_and_within_their_widths(self):
        faults = file_form.faults_of_files(REPOSITORY_ROOT, list(NEW_FILES))
        self.assertEqual(faults, [], '\n' + file_form.describe(faults))
        for path in NEW_FILES:
            limit = 140 if path.startswith('tests/') else 120
            lines = (REPOSITORY_ROOT / path).read_bytes().decode('utf-8').split('\r\n')
            self.assertEqual([number for number, line in enumerate(lines, 1) if len(line) > limit], [], path)
        self.assertEqual(db_find.BUILT_FORM.fullmatch(db_build.DATABASE_NAME.format(
            game=GAME, draw=1596, stamp=db_build.stamp_now()))[1], GAME, 'the form is that of the names a build gives')


if __name__ == '__main__':
    unittest.main()
