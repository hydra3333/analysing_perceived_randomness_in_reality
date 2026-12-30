"""Tests of the delivery of the database facility's files (R-052, paper B sections 3.2, 6, 7, 9 and 13): DEV's approval
of DB, a release's two sets, the install, DB's own installed record, and a copy of software from a backup.

Each test is named for the rule it proves and plants the case that rule must meet. Everything runs in invented trees,
in this process, with the commands' own functions, as in test_research_release.py, whose case it shares. The project's
set is a small invented one, but in the last class, which delivers DEV's real database software and builds with it.
"""
import json
import os
import shutil
import sqlite3
import unittest
import zipfile
from datetime import timedelta
from pathlib import Path
from unittest import mock

import research_fixtures as fx
from test_research_release import (FAMILY, GAME, LATER, MOMENT, ReleaseCase)

import db_lists                                             # noqa: E402  (deploy/, on the path by the line above)
import dev_tools                                            # noqa: E402
import release_tools                                        # noqa: E402
import test_research_db_build as real                       # noqa: E402  (a worked tree; it puts DB/system on the path)
import db_software                                          # noqa: E402
from infrastructure.backup import backup  # noqa: E402
from infrastructure.shared import db_record, installed_record, settings  # noqa: E402
from installer import copying, db_delivery, layout, receiver, release_check       # noqa: E402
from research import method_flags  # noqa: E402

OWNER_LIST, PROJECT_LIST = db_lists.OWNER_LIST, db_lists.PROJECT_LIST
FLAG = layout.DB_FLAG
PROJECT_SET = ['DB_BUILD.bat', PROJECT_LIST, FLAG, 'system/db_build.py', 'system/tools/reader.sql']
BOX = '*' * db_delivery.BOX_WIDTH


class DeliveryCase(ReleaseCase):
    """An invented DEV with a DB folder, its releases, and trees that receive them."""

    def setUp(self):
        super().setUp()
        self.made = 0

    @staticmethod
    def put(tree: Path, name: str, text: str = '-- a file of the owner\'s\n') -> Path:
        """Write a file into a tree's DB folder, and return its path."""
        path = tree / 'DB' / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text.encode('utf-8'))
        return path

    def his_list(self, dev: Path, *files, folders=()) -> None:
        """Write the owner's list in DEV."""
        self.put(dev, OWNER_LIST, '\n'.join(['[Folders]', *folders, '[Files]', *files, '']))

    def approve(self, dev: Path) -> list:
        """Make_Installable.bat DB, which must succeed. Returns what it said."""
        said = []
        self.assertEqual(dev_tools.make_installable(settings.read_settings(dev), ['DB'], MOMENT, say=said.append), 0, said)
        return said

    def next_release(self, dev: Path) -> release_check.Release:
        """A release of DEV as it stands, a minute later than the one before."""
        self.made += 1
        return self.release(dev, moment=MOMENT + timedelta(minutes=self.made))

    def established(self, release, role: str = 'QA', name: str = 'tree') -> Path:
        """A tree made from a release, with results on file."""
        folder = self.fresh_tree(release, role=role, name=name)
        fx.write_results(folder, GAME, fx.LAST_AT_START)
        return folder

    def install(self, release, folder: Path, *words) -> str:
        """Install a release, which must succeed. Returns what was said, as one text."""
        code, said = self.receive(release, folder, *words)
        self.assertEqual(code, 0, said)
        return '\n'.join(said)

    @staticmethod
    def db(tree: Path) -> dict:
        """Every file of a tree's DB folder with its bytes."""
        return fx.files_under(tree, folder='DB', leave_out=())

    @staticmethod
    def bytes_of(tree: Path, name: str) -> bytes:
        return (tree / 'DB' / name).read_bytes()

    @staticmethod
    def write_raw(tree: Path, data: bytes) -> None:
        (tree / layout.DB_RECORD).write_bytes(data)

    def record(self, tree: Path) -> dict:
        """The tree's record of its DB files, which must be there, of its form and with no path in both sections."""
        record, why = db_delivery.read_record(tree)
        self.assertIsNotNone(record, why)
        return record

    def named(self, tree: Path) -> tuple:
        """The names in the two sections of a tree's record: (the project's or None, the owner's)."""
        record = self.record(tree)
        return (None if record['project'] is None else sorted(record['project']['files']),
                sorted(record['owner']['files']))

    def assert_refused(self, code_and_said: tuple, words: str) -> None:
        code, said = code_and_said
        self.assertEqual(code, receiver.EXIT_REFUSED, said)
        self.assertTrue(any(words in line for line in said), (words, said))


class DevsApprovalOfDb(DeliveryCase):
    """Paper B 6.2: an approval of DB's own, apart from INFRA, and what is said of the owner's list."""

    def states(self, dev: Path) -> tuple:
        """How the two flags stand now: (INFRA's, DB's)."""
        project, _ = db_lists.read_both(dev)
        return (method_flags.installable_state(dev / 'src', dev_tools.infrastructure_fingerprints(dev)),
                method_flags.installable_state(dev / 'DB' / 'system', {
                    'fingerprint': db_delivery.fingerprint_of(db_lists.digests_of(dev, project))}))

    def test_the_two_approvals_do_not_disturb_one_another(self):
        flagged, old, none = method_flags.FLAGGED, method_flags.FLAG_OUT_OF_DATE, method_flags.NOT_FLAGGED
        dev = self.dev()
        self.assertEqual(self.states(dev), (flagged, none), 'ALL INFRA does not approve DB')
        infra = (dev / 'src' / 'I_AM_INSTALLABLE').read_bytes()
        said = self.approve(dev)
        self.assertTrue(any(line.startswith('flagged: the database software (4 files, fingerprint') for line in said), said)
        self.assertEqual((dev / 'src' / 'I_AM_INSTALLABLE').read_bytes(), infra)
        self.assertEqual(self.states(dev), (flagged, flagged), 'the flag is not in its own fingerprint')
        self.assertTrue(any(line.startswith('already flagged, unchanged: the database') for line in self.approve(dev)))
        for name in ('system/db_build.py', 'system/a_new_file.sql', PROJECT_LIST):
            with open(dev / 'DB' / name, 'ab') as file:
                file.write(b'; a change\r\n')
            self.assertEqual(self.states(dev), (flagged, old), name)
            self.approve(dev)
        with open(dev / 'src' / 'toy_engine.py', 'ab') as file:
            file.write(b'# a change\r\n')
        self.assertEqual(self.states(dev), (old, flagged))
        self.flag(dev, ('INFRA',))
        self.put(dev, 'mine.sql')
        self.his_list(dev, 'mine.sql')
        (dev / 'DB' / 'DB_POWERBALL_d1_x.sqlite').write_bytes(b'x')
        self.assertEqual(self.states(dev), (flagged, flagged), 'his files, his list and a database touch neither')

    def test_one_command_may_ask_for_the_methods_the_infrastructure_and_the_database_together(self):
        # The owner's helper asks for all three in one line from decision log entry 1461: each flag stays its own.
        flagged, old = method_flags.FLAGGED, method_flags.FLAG_OUT_OF_DATE
        dev = self.dev()
        with open(dev / 'DB' / 'system' / 'db_build.py', 'ab') as file:
            file.write(b'# a change\r\n')
        infra, said = (dev / 'src' / 'I_AM_INSTALLABLE').read_bytes(), []
        code = dev_tools.make_installable(settings.read_settings(dev), ['ALL', 'INFRA', 'DB'], MOMENT, say=said.append)
        self.assertEqual(code, 0, said)
        self.assertTrue(any(line.startswith('already flagged, unchanged: the infrastructure') for line in said), said)
        self.assertTrue(any(line.startswith('flagged: the database software') for line in said), said)
        self.assertEqual(((dev / 'src' / 'I_AM_INSTALLABLE').read_bytes(), self.states(dev)), (infra, (flagged, flagged)))
        with open(dev / 'src' / 'toy_engine.py', 'ab') as file:
            file.write(b'# a change\r\n')
        self.assertEqual(self.states(dev), (old, flagged), 'and a change to one part still leaves the other approved')

    def test_the_projects_list_at_fault_writes_no_flag_and_the_owners_is_only_said(self):
        dev = self.dev()
        self.put(dev, 'mine.sql')
        self.his_list(dev, 'mine.sql')
        self.assertIn('the owner\'s own list would send now: mine.sql.', self.approve(dev)[1])
        self.his_list(dev, 'gone.sql')
        self.assertIn('"gone.sql": no such file is in the DB folder', self.approve(dev)[1])
        with open(dev / 'DB' / PROJECT_LIST, 'ab') as file:
            file.write(b'not_there.bat\r\n')
        flag, said = self.bytes_of(dev, FLAG), []
        self.assertEqual(dev_tools.make_installable(settings.read_settings(dev), ['DB'], MOMENT, say=said.append), 1)
        self.assertTrue(any(line.startswith('NOT FLAGGED: the database software: DB_INSTALL_PROJECT.ini, line 6, '
                                            '"not_there.bat"') for line in said), said)
        self.assertEqual(self.bytes_of(dev, FLAG), flag)
        (dev / 'DB' / FLAG).unlink()
        self.put(dev, PROJECT_LIST, f'[Files]\nDB_BUILD.bat\n{PROJECT_LIST}\nsystem/db_build.py\n')
        said = []
        self.assertEqual(dev_tools.make_installable(settings.read_settings(dev), ['DB'], MOMENT, say=said.append), 1)
        self.assertTrue(any(f'it does not name "{FLAG}"' in line for line in said), said)
        self.assertFalse((dev / 'DB' / FLAG).exists(), 'no flag is written where it would not travel')


class WhatAReleaseCarriesOfDb(DeliveryCase):
    """Paper B 3.2 and 6.3: each set optional, a list at fault a refusal, and the release's own check."""

    def refused_release(self, dev: Path) -> list:
        """Make_Release.bat, which must refuse and leave nothing. Returns what it said."""
        folder, said = self.root / 'refused', []
        folder.mkdir(exist_ok=True)
        code = release_tools.make_release(settings.read_settings(dev), [str(folder)], LATER, say=said.append)
        self.assertEqual((code, os.listdir(folder)), (release_tools.EXIT_REFUSED, []), said)
        return said

    def test_an_unapproved_db_is_left_out_and_said_and_the_release_with_the_owners_files_is_still_made(self):
        dev = self.dev()
        self.put(dev, 'mine.sql')
        self.his_list(dev, 'mine.sql')
        said = []
        with mock.patch.object(release_tools, 'say_line', said.append):
            sets = release_tools.database_sets(dev)
        self.assertIn('  left out: the database software (not approved as it stands; Make_Installable.bat DB)', sets.said)
        release = self.next_release(dev)
        self.assertIsNone(release.document['database']['project'])
        self.assertEqual(self.db(release.tree), {'DB/mine.sql': self.bytes_of(dev, 'mine.sql')})
        self.assertEqual(release.included(), [f'{FAMILY}/TOY_A_V1', f'{FAMILY}/TOY_B_V1'], 'every other part ships')
        self.approve(dev)
        self.put(dev, 'system/db_build.py', '# changed after the approval\r\n')
        self.assertIsNone(self.next_release(dev).document['database']['project'])

    def test_both_sets_go_by_the_lists_as_the_files_stand_and_never_a_database_or_a_cache(self):
        dev = self.dev()
        for name in ('mine.sql', 'a/b/c.d.sql', 'tools of mine/deep/x.y.z.py', 'tools of mine/one.sqlite',
                     'tools of mine/one.sqlite-wal', 'tools of mine/__pycache__/x.pyc', 'tools of mine/x.sql.writing',
                     'not_listed.sql', 'system/new_one.sql'):
            self.put(dev, name)
        self.his_list(dev, 'mine.sql', 'a\\b\\c.d.sql', folders=['tools of mine'])
        self.approve(dev)
        self.put(dev, 'mine.sql', 'edited after everything\n')
        release = self.next_release(dev)
        part = release.document['database']
        self.assertEqual(sorted(part['project']['files']), sorted(PROJECT_SET + ['system/new_one.sql']))
        self.assertEqual(sorted(part['owner']['files']), ['a/b/c.d.sql', 'mine.sql', 'tools of mine/deep/x.y.z.py'])
        self.assertEqual(self.bytes_of(release.tree, 'mine.sql'), b'edited after everything\n')
        self.assertNotIn(f'DB/{OWNER_LIST}', self.db(release.tree), 'his list stays in DEV')
        said = '\n'.join(release_check.describe(release))
        self.assertIn('DB, the project\'s software: 6 files, fingerprint', said)
        self.assertIn('DB, the owner\'s files: a/b/c.d.sql, mine.sql, tools of mine/deep/x.y.z.py', said)

    def test_a_pattern_of_his_sends_the_files_that_fit_it_named_alike_at_the_approval_and_in_the_release(self):
        dev = self.dev()
        for name in ('work/a.sql', 'work/B.SQL', 'work/c.txt', 'work/deeper/d.sql', 'mine.bat', 'x.sqlite', 'half.bat.writing'):
            self.put(dev, name)
        self.his_list(dev, 'work\\*.sql', '*.bat', 'work/none_*.py')
        said = self.approve(dev)
        self.assertIn('  For information, nothing of it approved: the owner\'s own list would send now: mine.bat, work/a.sql, '
                      'work/B.SQL.', said)
        warned = [f'  WARNING: {OWNER_LIST}, line 4, "*.bat": 1 file(s) that fit it are the project\'s own, and are passed over',
                  f'  WARNING: {OWNER_LIST}, line 5, "work/none_*.py": no file fits it now, so it sends nothing']
        self.assertEqual([line for line in said if 'WARNING' in line], warned)
        for state in ('approved', 'not approved'):          # DB_BUILD.bat is the project's, whether or not it may travel now
            with self.subTest(state=state):
                if state == 'not approved':
                    self.put(dev, 'system/db_build.py', '# changed after the approval\r\n')
                sets, release = release_tools.database_sets(dev), self.next_release(dev)
                self.assertEqual([line for line in sets.said if 'WARNING' in line], warned)
                part = release.document['database']
                self.assertEqual(part['project'] is None, state == 'not approved')
                self.assertEqual(sorted(part['owner']['files']), ['mine.bat', 'work/B.SQL', 'work/a.sql'])
                self.assertFalse(any(mark in path for path in part['owner']['files'] for mark in '*?'), 'names, never patterns')
                self.assertIn('  DB, the owner\'s files: mine.bat, work/B.SQL, work/a.sql', release_check.describe(release))

    def test_a_list_at_fault_refuses_the_release_naming_the_list_and_the_entry_and_nothing_is_made(self):
        dev = self.dev()
        self.approve(dev)
        theirs = self.bytes_of(dev, PROJECT_LIST)
        (dev / 'DB' / 'empty').mkdir()
        for name, text, words in (
                (OWNER_LIST, '[Files]\n..\\x.sql\n', f'{OWNER_LIST}, line 2, "..\\x.sql": it climbs out'),
                (OWNER_LIST, '[Files]\nsystem\\db_build.py\n', 'one path cannot be on both lists'),
                (OWNER_LIST, '[Files]\ngone.sql\n', f'{OWNER_LIST}, line 2, "gone.sql": no such file'),
                (OWNER_LIST, '[Folders]\nempty\ngone\n', f'{OWNER_LIST}, line 3, "gone": no such folder'),
                (OWNER_LIST, b'[Files]\n\xff\xfe\n', f'{OWNER_LIST}: it cannot be read as UTF-8'),
                (PROJECT_LIST, '[Files]\nDB_BUILD.bat\ngone.bat\n', f'{PROJECT_LIST}, line 3, "gone.bat": no such'),
                (PROJECT_LIST, '[Folders]\nsystem\n[Files]\nDB_BUILD.bat\n', f'it does not name "{PROJECT_LIST}"'),
                (PROJECT_LIST, f'[Files]\nDB_BUILD.bat\n{PROJECT_LIST}\nsystem/db_build.py\n', f'it does not name "{FLAG}"'),
                (PROJECT_LIST, None, f'{PROJECT_LIST}: the list is not in')):
            with self.subTest(list=name, words=words):
                (dev / 'DB' / name).unlink(missing_ok=True)
                if text is not None:
                    (dev / 'DB' / name).write_bytes(text if isinstance(text, bytes) else text.encode())
                said = self.refused_release(dev)
                self.assertTrue(any(line.startswith('REFUSED: ') and words in line for line in said), said)
                (dev / 'DB' / OWNER_LIST).unlink(missing_ok=True)
                (dev / 'DB' / PROJECT_LIST).write_bytes(theirs)

    def test_a_list_absent_empty_or_naming_an_empty_folder_is_a_selection_of_none_and_is_delivered_as_one(self):
        dev = self.dev()
        (dev / 'DB' / 'empty').mkdir()
        for text in (None, '; nothing yet\n', '[Folders]\nempty\n'):
            if text is not None:
                self.put(dev, OWNER_LIST, text)
            release = self.next_release(dev)
            self.assertEqual(release.document['database']['owner'], {'files': {}}, text)
            self.assertIn('  DB, the owner\'s files: none selected', release_check.describe(release))

    def test_the_releases_own_check_refuses_db_files_that_are_not_its_lists_or_not_approved(self):
        dev = self.dev()
        self.put(dev, 'mine.sql')
        self.his_list(dev, 'mine.sql')
        self.approve(dev)
        release = self.next_release(dev)
        listed = release.root / 'RELEASE.json'
        whole = listed.read_bytes()

        def refused(words: str) -> None:
            with self.assertRaises(release_check.ReleaseRefused) as caught:
                release_check.check_release(release.root)
            self.assertIn(words, str(caught.exception))
        for name in ('mine.sql', 'system/db_build.py', FLAG):
            kept = self.bytes_of(release.tree, name)
            self.put(release.tree, name, 'altered\r\n')
            refused(f'the DB file "{name}" is not the one RELEASE.json gives')
            (release.tree / 'DB' / name).unlink()
            refused(f'listed file(s) missing, for example "tree/DB/{name}"')
            (release.tree / 'DB' / name).write_bytes(kept)
        extra = self.put(release.tree, 'unlisted.sql')
        refused('for example "tree/DB/unlisted.sql"')
        extra.unlink()

        def altered(change) -> None:
            document = json.loads(whole)
            change(document['database'])
            listed.write_bytes(json.dumps(document).encode())
        other = db_software.sha256_of(self.put(release.tree, 'system/db_build.py', '# not approved\r\n'))
        altered(lambda part: part['project']['files'].update({'system/db_build.py': other}))
        refused('the DB software\'s fingerprint is not the one RELEASE.json gives')
        altered(lambda part: part['project'].update(
            files=part['project']['files'] | {'system/db_build.py': other},
            fingerprint=db_delivery.fingerprint_of(part['project']['files'] | {'system/db_build.py': other})))
        refused('DEV\'s approval of the DB software (system/I_AM_INSTALLABLE) does not vouch')
        for change in (lambda part: part.pop('owner'), lambda part: part.update(more=1),
                       lambda part: part['owner'].update(files=['mine.sql']),
                       lambda part: part['project'].update(files={}), lambda part: part['project']['files'].pop(FLAG),
                       lambda part: part['owner']['files'].update({'SYSTEM/DB_build.py': 'a' * 64}),
                       lambda part: part['owner']['files'].update({'../src/toy_engine.py': 'a' * 64}),
                       lambda part: part['owner']['files'].update({'x.sql': 'short'})):
            altered(change)
            refused('RELEASE.json is not of the release\'s form: "database"')
        listed.write_bytes(whole.replace(b'RELEASE-3', b'RELEASE-2'))
        refused('"format" is not RELEASE-3')


class InstallingDbFiles(DeliveryCase):
    """Paper B 6.4 and 7: named files only, one rule for what arrives, one owner for each path, and the record."""

    def test_a_fresh_tree_holds_nothing_of_db_at_its_pause_and_both_sets_after_stage_two(self):
        dev = self.dev()
        self.put(dev, 'mine.sql')
        self.his_list(dev, 'mine.sql')
        self.approve(dev)
        release, folder = self.next_release(dev), self.root / 'fresh_QA'
        folder.mkdir()
        self.assertEqual(self.receive(release, folder)[0], receiver.EXIT_PAUSED)
        self.assertEqual(((folder / 'DB').exists(), (folder / layout.DB_RECORD).exists()), (False, False))
        self.write_settings_and_venv(folder, 'QA')
        said = self.install(release, folder)
        self.assertIn('DB, the project\'s files: 5 files from ' + release.name + ': 5 new, 0 replaced', said)
        self.assertIn('DB, the owner\'s files: 1 file from ' + release.name + ': 1 new, 0 replaced, 0 already in place; '
                      'new: mine.sql', said)
        self.assertNotIn(BOX, said)
        self.assertEqual(self.db(folder), self.db(release.tree))
        self.assertEqual(self.named(folder), (PROJECT_SET, ['mine.sql']))
        record = self.record(folder)
        for section in (record['project'], record['owner']):
            self.assertEqual((section['release'], section['copied_from_backup']),
                             ({'name': release.name, 'time': release.time}, ''))
        software = db_software.installed(folder)
        self.assertEqual((software.release, software.fingerprint), (release.name, record['project']['fingerprint']),
                         'the build reads the record that a real install writes')

    def test_a_tree_without_the_facility_first_receives_it_and_a_repeat_changes_nothing(self):
        dev = self.dev()
        folder = self.established(self.next_release(dev))
        self.assertFalse((folder / layout.DB_RECORD).exists(), 'an ordinary release leaves no record')
        self.assertFalse((folder / 'DB').exists())
        self.approve(dev)
        release = self.next_release(dev)
        said = self.install(release, folder)
        self.assertIn('Backup made of the QA tree', said)
        self.assertIn('this tree\'s record of DB files does not exist yet', said)
        self.assertEqual(self.named(folder), (PROJECT_SET, []))
        before = (self.db(folder), (folder / layout.DB_RECORD).read_bytes())
        said = self.install(release, folder)
        self.assertNotIn('Backup made', said)
        self.assertIn('5 files from ' + release.name + ': 0 new, 0 replaced, 5 already in place', said)
        self.assertEqual((self.db(folder), (folder / layout.DB_RECORD).read_bytes()), before)
        (folder / layout.DB_RECORD).unlink()
        self.assertIn('Backup made', self.install(release, folder), 'DB\'s record alone is a change worth a backup')
        self.assertEqual((self.db(folder), (folder / layout.DB_RECORD).read_bytes()), before)

    def test_a_project_file_goes_only_when_the_record_names_it_and_a_project_set_arrives_without_it(self):
        dev = self.dev()
        self.put(dev, 'system/old.sql')
        self.put(dev, 'system/older.sql')
        self.approve(dev)
        folder = self.established(self.next_release(dev))
        self.put(folder, 'system/local.sql', 'his own, in the reserved folder\n')
        self.put(folder, 'system/older.sql', 'edited here\n')
        (dev / 'DB' / 'system' / 'old.sql').unlink()
        (dev / 'DB' / 'system' / 'older.sql').unlink()
        said = self.install(self.next_release(dev), folder)         # not approved: no project set
        self.assertIn('DB, the project\'s files: none in this release; this tree keeps what it has', said)
        self.assertTrue((folder / 'DB/system/old.sql').is_file(), 'absence is never read as removal')
        self.assertIn('system/old.sql', self.named(folder)[0])
        self.approve(dev)
        said = self.install(self.next_release(dev), folder)
        self.assertIn('    remove: system/old.sql (the project no longer supplies it)', said)
        self.assertIn('    remove: system/older.sql (the project no longer supplies it; the file there was changed', said)
        self.assertEqual(((folder / 'DB/system/old.sql').exists(), (folder / 'DB/system/older.sql').exists()),
                         (False, False))
        self.assertTrue((folder / 'DB/system/local.sql').is_file(), 'a file no record names stays')
        self.assertEqual(self.named(folder)[0], PROJECT_SET)

    def test_a_project_file_no_longer_supplied_is_never_removed_through_a_link(self):
        dev = self.dev()
        self.put(dev, 'system/kit/old.sql')
        self.approve(dev)
        folder = self.established(self.next_release(dev))
        outside = self.root / 'outside'
        shutil.move(folder / 'DB/system/kit', outside)      # the very file the record gives, now outside DB
        if fx.make_folder_link(folder / 'DB/system/kit', outside) is None:
            self.skipTest('this machine makes no links')
        shutil.rmtree(dev / 'DB/system/kit')
        self.approve(dev)
        said = self.install(self.next_release(dev), folder)
        self.assertIn('left alone: system/kit/old.sql (no longer supplied; what lies there is not an ordinary file)', said)
        self.assertEqual([path.name for path in outside.iterdir()], ['old.sql'])
        self.assertEqual(self.named(folder)[0], PROJECT_SET)

    def test_whatever_lies_at_an_arriving_path_is_replaced_and_marked_and_is_in_the_backup(self):
        dev = self.dev()
        folder = self.established(self.next_release(dev))
        self.approve(dev)
        self.put(dev, 'mine.sql')
        self.his_list(dev, 'mine.sql')
        self.put(folder, 'system/db_build.py', 'something else\n')
        self.put(folder, 'mine.sql', 'a local one\n')
        (folder / 'DB' / 'DB_BUILD.bat').write_bytes(self.bytes_of(dev, 'DB_BUILD.bat'))
        said = self.install(self.next_release(dev), folder)
        for name in ('system/db_build.py', 'mine.sql'):
            self.assertIn(f'    replace: {name} (this tree\'s record does not name the file there)', said)
        self.assertIn(': 3 new, 1 replaced, 1 already in place', said)
        self.assertEqual(self.named(folder), (PROJECT_SET, ['mine.sql']))
        zip_path = next(line for line in said.split('\n') if line.startswith('Backup made')).split(': ', 1)[1]
        with zipfile.ZipFile(zip_path) as archive:
            self.assertEqual([archive.read(name) for name in archive.namelist() if name.endswith('DB/mine.sql')],
                             [b'a local one\n'])
        self.put(folder, 'mine.sql', 'edited after its install\n')
        self.assertIn('    replace: mine.sql (the file there was changed since it was installed)',
                      self.install(self.next_release(dev), folder))
        self.assertEqual(self.bytes_of(folder, 'mine.sql'), self.bytes_of(dev, 'mine.sql'))

    def test_his_files_off_the_list_stay_unlisted_ones_and_databases_are_never_touched_and_listed_again_replaces(self):
        dev = self.dev()
        for name in ('mine.sql', 'kit/one.py'):
            self.put(dev, name)
        self.his_list(dev, 'mine.sql', folders=['kit'])
        self.approve(dev)
        folder = self.established(self.next_release(dev))
        own = {name: self.put(folder, name, f'only here: {name}\n').read_bytes() for name in (
            'DB_POWERBALL_d1160_20261224_010101001.sqlite', 'archived/x.sql', 'mine.sql.writing', 'kit/two.py', 'notes.txt')}
        flags = (self.bytes_of(dev, FLAG), (dev / 'src/I_AM_INSTALLABLE').read_bytes())
        self.his_list(dev, 'mine.sql')
        said = self.install(self.next_release(dev), folder)
        self.assertIn('    no longer named: kit/one.py (the file itself stays)', said)
        self.assertIn('Backup made', said, 'a change of the names alone is worth a backup')
        self.assertEqual(self.named(folder), (PROJECT_SET, ['mine.sql']))
        (dev / 'DB' / OWNER_LIST).unlink()
        said = self.install(self.next_release(dev), folder)
        self.assertIn('DB, the owner\'s files: none in this release (a selection of none)', said)
        self.assertEqual(self.named(folder), (PROJECT_SET, []), 'the last one withdrawn')
        self.assertTrue((folder / 'DB/mine.sql').is_file() and (folder / 'DB/kit/one.py').is_file())
        self.put(folder, 'kit/one.py', 'worked on since\n')
        self.his_list(dev, 'kit/one.py')
        self.assertIn('    replace: kit/one.py (this tree\'s record does not name', self.install(self.next_release(dev), folder))
        self.assertEqual(self.bytes_of(folder, 'kit/one.py'), self.bytes_of(dev, 'kit/one.py'))
        self.assertEqual({name: self.bytes_of(folder, name) for name in own}, own)
        self.assertEqual((self.bytes_of(dev, FLAG), (dev / 'src/I_AM_INSTALLABLE').read_bytes()), flags)

    def test_a_path_passed_to_him_with_no_project_set_is_his_the_set_is_broken_and_a_project_set_puts_it_right(self):
        for same_bytes in (False, True):
            with self.subTest(same_bytes=same_bytes):
                dev = self.dev(name=f'work_{same_bytes}')
                self.put(dev, 'moving.sql', 'the project\'s\r\n')
                listed = self.bytes_of(dev, PROJECT_LIST)
                (dev / 'DB' / PROJECT_LIST).write_bytes(listed + b'moving.sql\r\n')
                self.approve(dev)
                folder = self.established(self.next_release(dev), name=f'tree_{same_bytes}')
                approved = self.record(folder)['project']['fingerprint']
                (dev / 'DB' / PROJECT_LIST).write_bytes(listed)
                if not same_bytes:
                    self.put(dev, 'moving.sql', 'his now\n')
                self.his_list(dev, 'moving.sql')
                release = self.next_release(dev)
                before = self.db(folder)
                said = self.install(release, folder, '--show')
                self.assertEqual((said.count(BOX), self.db(folder)), (2, before))
                said = self.install(release, folder)
                self.assertIn('    moving.sql: now the owner\'s; was the project\'s', said)
                self.assertIn('THE DB SOFTWARE OF THIS TREE IS NO LONGER THE APPROVED SET', said)
                self.assertIn('DB_BUILD.bat refuses in this tree', said.replace('\n    ', ' '))
                self.assertEqual(said.count(BOX), 4, 'in the plan and at the end')
                self.assertEqual(self.named(folder), (PROJECT_SET, ['moving.sql']))
                self.assertEqual(self.record(folder)['project']['fingerprint'], approved, 'no new one is worked out')
                self.assertEqual(self.bytes_of(folder, 'moving.sql'), self.bytes_of(dev, 'moving.sql'))
                with self.assertRaisesRegex(db_software.SoftwareRefused, 'fingerprint is not that of the files'):
                    db_software.installed(folder)
                self.assertNotIn(BOX, self.install(self.next_release(dev), folder), 'said when it happens')
                self.approve(dev)
                said = self.install(self.next_release(dev), folder)
                self.assertNotIn('remove:', said)
                self.assertNotIn(BOX, said)
                self.assertEqual(self.named(folder), (PROJECT_SET, ['moving.sql']))
                self.assertTrue((folder / 'DB/moving.sql').is_file(), 'a later project set leaves his file')
                db_software.installed(folder)

    def test_a_path_passed_to_the_project_is_the_projects_and_his_and_the_projects_change_places_in_one_release(self):
        dev = self.dev()
        self.put(dev, 'his_first.sql')
        self.put(dev, 'theirs_first.sql')
        listed = self.bytes_of(dev, PROJECT_LIST)
        (dev / 'DB' / PROJECT_LIST).write_bytes(listed + b'theirs_first.sql\r\n')
        self.his_list(dev, 'his_first.sql')
        self.approve(dev)
        folder = self.established(self.next_release(dev))
        (dev / 'DB' / PROJECT_LIST).write_bytes(listed + b'his_first.sql\r\n')
        self.his_list(dev, 'theirs_first.sql')
        self.approve(dev)
        said = self.install(self.next_release(dev), folder)
        self.assertIn('    his_first.sql: now the project\'s; was the owner\'s', said)
        self.assertIn('    theirs_first.sql: now the owner\'s; was the project\'s', said)
        self.assertNotIn('remove:', said)
        self.assertNotIn(BOX, said, 'the arriving set is whole')
        project, his = self.named(folder)
        self.assertEqual(('his_first.sql' in project, 'theirs_first.sql' in project, his),
                         (True, False, ['theirs_first.sql']))
        db_software.installed(folder)

    def test_a_missing_or_damaged_record_stops_nothing_removes_nothing_and_is_written_afresh(self):
        dev = self.dev()
        self.put(dev, 'system/old.sql')
        self.approve(dev)
        folder = self.established(self.next_release(dev))
        good = (folder / layout.DB_RECORD).read_bytes()
        (dev / 'DB/system/old.sql').unlink()
        self.approve(dev)
        climbing = good.replace(b'system/old.sql', b'../src/toy_engine.py')
        database = good.replace(b'system/old.sql', b'x.sqlite')
        self.assertTrue(climbing != good != database)
        (folder / 'DB/x.sqlite').write_bytes(b'his database')
        for damaged in (None, b'{ not json', b'{}\r\n', climbing, database):
            if damaged is None:
                (folder / layout.DB_RECORD).unlink()
            else:
                self.write_raw(folder, damaged)
            said = self.install(self.next_release(dev), folder)
            self.assertIn('it is written afresh, and nothing could be told to be removed', said)
            self.assertIn('does not exist yet' if damaged is None else 'cannot be read (', said)
            self.assertEqual(self.named(folder), (PROJECT_SET, []))
            self.assertTrue((folder / 'DB/system/old.sql').is_file() and (folder / 'src/toy_engine.py').is_file()
                            and (folder / 'DB/x.sqlite').is_file())
        self.write_raw(folder, b'damaged')
        (dev / 'DB' / FLAG).unlink()
        self.install(self.next_release(dev), folder)        # nothing arrives; the record still becomes a sound one
        self.assertEqual(self.named(folder), (None, []))

    def test_a_record_in_doubt_removes_only_a_file_that_is_byte_for_byte_the_one_it_gives(self):
        dev = self.dev()
        for name in ('system/old.sql', 'system/older.sql', 'moving.sql'):
            self.put(dev, name, f'the project\'s {name}\r\n')
        listed = self.bytes_of(dev, PROJECT_LIST)
        (dev / 'DB' / PROJECT_LIST).write_bytes(listed + b'moving.sql\r\n')
        self.approve(dev)
        first = self.next_release(dev)
        damaged, taken = (self.established(first, name=name) for name in ('damaged', 'taken'))
        # One tree's record is damaged: a name in it has become that of an unlisted file of the owner's.
        good = (damaged / layout.DB_RECORD).read_bytes()
        self.write_raw(damaged, good.replace(b'system/old.sql', b'system/his.sql'))
        self.put(damaged, 'system/his.sql', 'his own work\n')
        # In the other a path really passed to him, and he has edited one of the two files that are to go.
        (dev / 'DB' / PROJECT_LIST).write_bytes(listed)
        self.his_list(dev, 'moving.sql')
        self.install(self.next_release(dev), taken)
        self.put(taken, 'system/older.sql', 'edited here\n')
        for name in ('system/old.sql', 'system/older.sql'):
            (dev / 'DB' / name).unlink()
        self.approve(dev)
        release = self.next_release(dev)
        said = self.install(release, damaged)
        self.assertIn('    left alone: system/his.sql (no longer supplied, and the file there is not the one', said)
        self.assertEqual(self.bytes_of(damaged, 'system/his.sql'), b'his own work\n')
        self.assertTrue((damaged / 'DB/system/old.sql').is_file(), 'no record names it now')
        self.assertFalse((damaged / 'DB/system/older.sql').exists(), 'the very file the record gives')
        said = self.install(release, taken)
        self.assertIn('    remove: system/old.sql (the project no longer supplies it)', said)
        self.assertIn('    left alone: system/older.sql (no longer supplied, and the file there is not the one', said)
        self.assertEqual(((taken / 'DB/system/old.sql').exists(), self.bytes_of(taken, 'system/older.sql')),
                         (False, b'edited here\n'))
        for folder in (damaged, taken):
            self.assertEqual(self.named(folder), (PROJECT_SET, ['moving.sql']))
            db_software.installed(folder)
            self.assertNotIn('left alone', self.install(release, folder), 'the file is a local one from then on')

    def test_a_file_of_his_that_needs_the_place_of_a_project_file_that_is_gone_leaves_a_record_that_reads_back(self):
        for theirs, his in (('x.sql', 'x.sql/note.sql'), ('x.sql/note.sql', 'x.sql')):
            with self.subTest(theirs=theirs):
                word = theirs.count('/')
                dev = self.dev(name=f'work_{word}')
                self.put(dev, theirs, 'the project\'s\r\n')
                listed = self.bytes_of(dev, PROJECT_LIST)
                (dev / 'DB' / PROJECT_LIST).write_bytes(listed + theirs.encode() + b'\r\n')
                self.approve(dev)
                first = self.next_release(dev)
                gone, there = (self.established(first, name=f'{name}_{word}') for name in ('gone', 'there'))
                approved = self.record(gone)['project']['fingerprint']
                for tree in (dev, gone):
                    (tree / 'DB' / theirs).unlink()
                    if word:
                        (tree / 'DB' / theirs).parent.rmdir()
                (dev / 'DB' / PROJECT_LIST).write_bytes(listed)
                self.put(dev, his)
                self.put(dev, 'other.sql')
                self.his_list(dev, his, 'other.sql')
                release, before = self.next_release(dev), self.db(there)
                self.assert_refused(self.receive(release, there), 'where a folder must be' if not word else 'is a folder, and')
                self.assertEqual(self.db(there), before, 'what really lies in the way still refuses')
                said = self.install(release, gone)
                self.assertIn(f'    {theirs}: no longer named as the project\'s (it is not there', said)
                self.assertEqual(said.count(BOX), 4)
                self.assertIn('NO LONGER THE APPROVED SET', said)
                self.assertEqual(self.named(gone), (PROJECT_SET, sorted([his, 'other.sql'])), 'it reads back')
                self.assertEqual(self.record(gone)['project']['fingerprint'], approved)
                self.assertNotIn(BOX, self.install(release, gone))
                self.approve(dev)
                self.assertNotIn(BOX, self.install(self.next_release(dev), gone))
                db_software.installed(gone)

    def test_a_record_that_would_not_read_back_is_never_written(self):
        dev = self.dev()
        self.put(dev, 'x.sql/note.sql')
        self.approve(dev)
        folder = self.established(self.next_release(dev))
        with open(folder / layout.DB_RECORD, 'rb') as file:
            good = file.read()
        self.write_raw(folder, good.replace(b'"DB_BUILD.bat"', b'"x.sql"'))
        self.his_list(dev, 'x.sql/note.sql')
        (dev / 'DB' / FLAG).unlink()
        before = (self.db(folder), (folder / layout.DB_RECORD).read_bytes())
        with mock.patch.object(db_delivery, 'meet', lambda one, other: False):
            self.assert_refused(self.receive(self.next_release(dev), folder), 'the record this tree would then have is not sound')
        self.assertEqual((self.db(folder), (folder / layout.DB_RECORD).read_bytes()), before)

    def test_an_install_that_takes_the_db_software_back_to_an_older_release_says_so_and_a_later_one_does_not(self):
        dev = self.dev()
        first = self.next_release(dev)
        self.approve(dev)
        middle, last = self.next_release(dev), self.next_release(dev)
        folder = self.established(last)
        self.install(first, folder, '--older')                  # the main software goes back; the DB software stays
        self.assertEqual(self.record(folder)['project']['release']['name'], last.name)
        words = f'this tree\'s DB software is of a later release ({last.name}): it goes back to that of {middle.name}'
        self.assertIn(words, self.install(middle, folder))
        self.assertNotIn('goes back to that of', self.install(last, folder))
        self.assertNotIn('goes back to that of', self.install(last, folder))

    def test_a_folder_in_a_files_way_a_file_in_a_folders_and_a_link_are_refused_at_the_plan(self):
        dev = self.dev()
        self.put(dev, 'kit/one.sql')
        self.his_list(dev, 'kit/one.sql')
        folder = self.established(self.next_release(dev))
        self.approve(dev)
        (folder / 'DB/kit/one.sql').unlink()
        (folder / 'DB/kit').rmdir()
        elsewhere = self.root / 'elsewhere'
        elsewhere.mkdir()

        def folder_there():
            (folder / 'DB/system/db_build.py').mkdir(parents=True)
            self.put(folder, 'system/db_build.py/his.sql')
        for words, plant in (('"DB/system/db_build.py" is a folder, and a file of that name arrives', folder_there),
                             ('"DB/kit" is a file where a folder must be', lambda: self.put(folder, 'kit', 'a file\n')),
                             ('"DB/kit" is a link or a junction where a folder must be',
                              lambda: fx.make_folder_link(folder / 'DB/kit', elsewhere))):
            for name in ('system', 'kit'):
                place = folder / 'DB' / name
                if place.is_symlink() or place.is_file():
                    place.unlink()
                elif place.is_dir():
                    shutil.rmtree(place)
            if plant() is None and 'link' in words and not (folder / 'DB/kit').exists():
                continue                        # this machine makes no links
            before = fx.files_under(folder, folder='.', leave_out=())
            code_and_said = self.receive(self.next_release(dev), folder)
            self.assert_refused(code_and_said, words)
            self.assertEqual(fx.files_under(folder, folder='.', leave_out=()), before)
        self.assertEqual(list(elsewhere.iterdir()), [], 'no path leaves the tree\'s DB')

    def test_an_install_stopped_between_its_files_and_its_record_is_finished_by_the_same_command(self):
        dev = self.dev()
        self.put(dev, 'moving.sql', 'the project\'s\r\n')
        listed = self.bytes_of(dev, PROJECT_LIST)
        (dev / 'DB' / PROJECT_LIST).write_bytes(listed + b'moving.sql\r\n')
        self.approve(dev)
        folder = self.established(self.next_release(dev))
        (dev / 'DB' / PROJECT_LIST).write_bytes(listed)
        self.put(dev, 'moving.sql', 'his now\n')
        self.his_list(dev, 'moving.sql')
        release, before = self.next_release(dev), (folder / layout.DB_RECORD).read_bytes()
        with mock.patch.object(db_delivery, 'write_record', side_effect=OSError('the disk is full')):
            code, said = self.receive(release, folder)
        self.assertEqual(code, receiver.EXIT_FAILED, said)
        self.assertEqual(((folder / layout.DB_RECORD).read_bytes(), self.bytes_of(folder, 'moving.sql')),
                         (before, b'his now\n'), 'the files, and not yet the record')
        self.assertTrue((folder / 'records/TREE.lock').exists())
        (folder / 'records/TREE.lock').unlink()
        said = self.install(release, folder)
        self.assertIn('moving.sql: now the owner\'s; was the project\'s', said)
        self.assertEqual(self.named(folder), (PROJECT_SET, ['moving.sql']))

    def test_the_backup_comes_before_any_change_and_the_check_of_the_files_before_the_record(self):
        dev = self.dev()
        folder = self.established(self.next_release(dev))
        self.approve(dev)
        release, seen = self.next_release(dev), []

        def failing(*given):
            seen.append((folder / 'DB').exists())
            raise backup.BackupFailed('no room')
        said = []
        code = receiver.install(release, folder, False, False, MOMENT, say=said.append, ask=lambda python: (
            '3', {name.lower(): '1' for name in ('numpy', 'scipy', 'pandas')} | real_environment()), backup=failing)
        self.assertEqual((code, seen, (folder / 'DB').exists()), (receiver.EXIT_REFUSED, [False], False), said)
        write = db_delivery.put_in_place

        def wrongly(target, content):
            write(target, b'half' if target.name == 'db_build.py' else content)
        with mock.patch.object(db_delivery, 'put_in_place', wrongly):
            code, said = self.receive(release, folder)
        self.assertEqual(code, receiver.EXIT_FAILED, said)
        self.assertTrue(any('the DB file system/db_build.py is not the one delivered' in line for line in said), said)
        self.assertFalse((folder / layout.DB_RECORD).exists())

    def test_a_db_folder_that_changes_between_the_plan_and_the_lock_is_refused(self):
        dev = self.dev()
        folder = self.established(self.next_release(dev))
        self.approve(dev)
        lock = receiver.tree_lock

        def he_saves_a_file(*given):
            self.put(folder, 'DB_BUILD.bat', 'his\n')
            return lock(*given)
        with mock.patch.object(receiver, 'tree_lock', he_saves_a_file):
            self.assert_refused(self.receive(self.next_release(dev), folder), 'the plan differs')
        self.assertEqual(self.db(folder), {'DB/DB_BUILD.bat': b'his\n'})
        self.put(folder, 'DB_BUILD.bat', self.bytes_of(dev, 'DB_BUILD.bat').decode())

        def one_file_goes_and_another_comes(*given):        # the plan's lines, which count them, stay the same
            (folder / 'DB/DB_BUILD.bat').unlink()
            self.put(folder, 'system/db_build.py', self.bytes_of(dev, 'system/db_build.py').decode())
            return lock(*given)
        with mock.patch.object(receiver, 'tree_lock', one_file_goes_and_another_comes):
            self.assert_refused(self.receive(self.next_release(dev), folder), 'the plan differs')
        self.assertEqual(list(self.db(folder)), ['DB/system/db_build.py'])

    def test_a_file_is_written_through_a_fresh_name_and_a_failure_leaves_none_behind(self):
        place = self.root / 'a' / 'x.sql'
        db_delivery.put_in_place(place, b'one')
        (place.with_name('x.sql.writing')).write_bytes(b'his own')
        with mock.patch.object(db_delivery.os, 'replace', side_effect=OSError('held open')):
            with self.assertRaises(OSError):
                db_delivery.put_in_place(place, b'two')
        self.assertEqual({path.name: path.read_bytes() for path in place.parent.iterdir()},
                         {'x.sql': b'one', 'x.sql.writing': b'his own'})

    def test_nothing_of_the_engine_a_method_or_the_reports_moves_and_a_job_after_it_finds_nothing_owed(self):
        dev = self.dev()
        folder = self.established(self.next_release(dev))
        fx.write_results(folder, 'OZLOTTO', fx.get_profile('OZLOTTO').first_draw + 12)
        self.assertEqual(fx.run_job(folder, games=('POWERBALL', 'OZLOTTO'))[0], 0)
        before = (installed_record.parts_now(folder), installed_record.methods_now(folder), fx.files_under(folder))
        self.put(dev, 'mine.sql')
        self.his_list(dev, 'mine.sql')
        self.approve(dev)
        said = self.install(self.next_release(dev), folder)
        self.assertIn('software: nothing to install', said)
        self.assertIn('Calculated again: nothing, unless the job finds owed work.', said)
        for name in ('mine.sql', 'x.sqlite', 'deep/er/z.py'):
            self.put(folder, name, 'anything at all\n')
        installed_record.check(folder)
        self.assertEqual(fx.run_job(folder, games=('POWERBALL', 'OZLOTTO'))[0], 0)
        self.assertEqual((installed_record.parts_now(folder), installed_record.methods_now(folder),
                          fx.files_under(folder)), before)
        self.assertEqual(set(json.loads((folder / 'records/INSTALLED.json').read_bytes())),
                         {'format', 'release', 'copied_from_backup', 'parts', 'methods'}, 'the main record keeps its form')


class CopyingDbFiles(DeliveryCase):
    """Paper B 9: a copy of software carries what the backup's own record names, and says when it is no whole clone."""

    def a_prod(self, dev: Path) -> Path:
        """A PROD with work of both games, made from DEV as it stands."""
        prod, _ = self.prod_with_work(self.next_release(dev))
        return prod

    def zipped(self, prod: Path) -> Path:
        """A backup of a PROD as it stands."""
        self.made += 1
        return backup.make_backup(settings.read_settings(prod), 'for a copy', LATER + timedelta(minutes=self.made))

    def copied(self, zip_path: Path, folder: Path, scope: str = 'software', *words) -> str:
        """Copy_From_Backup with the last release made, which must succeed. Returns what was said, as one text."""
        code, said = self.copy(self.last, zip_path, folder, scope, *words)
        self.assertEqual(code, 0, said)
        return '\n'.join(said)

    def next_release(self, dev):
        self.last = super().next_release(dev)
        return self.last

    def everything(self) -> tuple:
        """A DEV whose release carries the project's set and two files of the owner's, one under archived."""
        dev = self.dev()
        for name in ('mine.sql', 'archived/old query.sql'):
            self.put(dev, name)
        self.his_list(dev, 'mine.sql', 'archived/old query.sql')
        bare = self.next_release(self.dev(name='bare'))
        self.approve(dev)
        return dev, bare

    HIS = ['archived/old query.sql', 'mine.sql']

    def test_software_carries_both_sets_as_the_record_names_them_with_the_delivered_bytes_and_the_backups_name(self):
        dev, bare = self.everything()
        prod, qa = self.a_prod(dev), self.established(bare)
        self.put(prod, 'mine.sql', 'edited in PROD\n')
        for name in ('local.sql', 'DB_POWERBALL_d1160_x.sqlite', 'x.build_report.txt'):
            self.put(prod, name)
        zip_path = self.zipped(prod)
        before = self.db(qa)
        self.assertIn('DB, the project\'s files: 5 files', self.copied(zip_path, qa, 'software', '--show'))
        self.assertEqual(self.db(qa), before)
        said = self.copied(zip_path, qa)
        self.assertNotIn(BOX, said)
        self.assertIn('edited in the backup\'s tree since it was installed there: mine.sql', said)
        self.assertEqual(self.named(qa), (PROJECT_SET, self.HIS))
        self.assertEqual(sorted(self.db(qa)), sorted(f'DB/{name}' for name in PROJECT_SET + self.HIS),
                         'its local files, databases and reports stay in PROD')
        self.assertEqual(self.bytes_of(qa, 'mine.sql'), b'edited in PROD\n')
        record, source = self.record(qa), self.record(prod)
        self.assertEqual(record['owner']['files']['mine.sql'], db_software.sha256_of(qa / 'DB/mine.sql'))
        for whose in ('project', 'owner'):
            self.assertEqual((record[whose]['copied_from_backup'], record[whose]['release']),
                             (zip_path.name, source[whose]['release']))
        db_software.installed(qa)
        self.assertNotEqual(record['owner']['files']['mine.sql'], source['owner']['files']['mine.sql'])

    def test_data_touches_nothing_of_db_and_both_brings_it_into_an_empty_prod(self):
        dev, bare = self.everything()
        prod = self.a_prod(dev)
        zip_path, qa = self.zipped(prod), self.established(bare)
        self.put(qa, 'local.sql')
        self.assertNotIn('DB', '\n'.join(line for line in self.copied(zip_path, qa, 'data').split('\n')
                                         if line.startswith('  DB')))
        self.assertEqual((list(self.db(qa)), (qa / layout.DB_RECORD).exists()), (['DB/local.sql'], False))
        new = self.root / 'new_PROD'
        new.mkdir()
        self.assertEqual(self.copy(self.last, zip_path, new, 'both')[0], receiver.EXIT_PAUSED)
        self.assertFalse((new / 'DB').exists())
        self.write_settings_and_venv(new, 'PROD')
        self.copied(zip_path, new, 'both')
        self.assertEqual(self.named(new), (PROJECT_SET, self.HIS))

    def test_a_file_of_his_that_the_backup_lacks_is_skipped_the_others_go_and_the_box_says_so_twice(self):
        dev, _ = self.everything()
        prod, qa = self.a_prod(dev), self.established(self.last)
        self.put(qa, 'mine.sql', 'the copy already here\n')
        (prod / 'DB/mine.sql').unlink()
        said = self.copied(self.zipped(prod), qa)
        self.assertEqual(said.count(BOX), 4, 'the plan and the end')
        flat = ' '.join(said.split())
        self.assertIn('NOT A COMPLETE CLONE of the DB software in this backup', said)
        self.assertIn('1 file of the owner\'s named by the backup\'s record and not in it: mine.sql.', flat)
        self.assertIn('Everything else its record names is copied.', flat)
        self.assertEqual(self.named(qa), (PROJECT_SET, ['archived/old query.sql']))
        self.assertEqual(self.bytes_of(qa, 'mine.sql'), b'the copy already here\n')
        (prod / 'DB/archived/old query.sql').unlink()
        self.copied(self.zipped(prod), qa)
        self.assertEqual(self.named(qa), (PROJECT_SET, []), 'a copy that skips every file brings the section up to date')

    def copy_over_a_lost_project_file(self, theirs: str, his: str) -> None:
        """Copy a PROD that holds his file into a QA whose project file is gone and lay where his needs a place."""
        dev = self.dev()
        self.put(dev, theirs, 'the project\'s\r\n')
        with open(dev / 'DB' / PROJECT_LIST, 'ab') as file:
            file.write(theirs.encode() + b'\r\n')
        self.approve(dev)
        qa = self.established(self.next_release(dev))
        (qa / 'DB' / theirs).unlink()
        if '/' in theirs:
            (qa / 'DB' / theirs).parent.rmdir()
        other = self.dev(name='other')                          # a DEV whose release carries his files alone
        for name in (his, 'other.sql'):
            self.put(other, name)
        self.his_list(other, his, 'other.sql')
        said = self.copied(self.zipped(self.a_prod(other)), qa)
        self.assertIn(f'    {theirs}: no longer named as the project\'s', said)
        self.assertEqual(self.named(qa), (PROJECT_SET, sorted([his, 'other.sql'])))
        delivery = db_delivery.delivery_of_backup(qa, 'a backup of it')
        self.assertEqual((delivery.project, delivery.withheld, sorted(delivery.owner['files'])),
                         (None, True, sorted([his, 'other.sql'])), 'his files go onward; the broken set does not')

    def test_a_copy_whose_file_of_his_needs_a_folder_where_a_lost_project_file_was_reads_back_and_goes_onward(self):
        self.copy_over_a_lost_project_file('x.sql', 'x.sql/note.sql')

    def test_a_copy_whose_file_of_his_takes_the_name_of_a_lost_project_folder_reads_back_and_goes_onward(self):
        self.copy_over_a_lost_project_file('x.sql/note.sql', 'x.sql')

    def test_a_skipped_path_that_was_the_projects_here_is_left_alone_and_named_by_neither_and_goes_no_further(self):
        dev = self.dev()
        listed = self.bytes_of(dev, PROJECT_LIST)
        (dev / 'DB' / PROJECT_LIST).write_bytes(listed + b'passing.sql\r\n')
        self.put(dev, 'passing.sql', 'the project\'s\r\n')
        self.approve(dev)
        first = self.next_release(dev)                          # in these two passing.sql is the project's
        qa, second = self.established(first), self.established(first, role='PROD', name='second')
        (dev / 'DB' / PROJECT_LIST).write_bytes(listed)
        self.his_list(dev, 'passing.sql')
        self.approve(dev)
        prod = self.a_prod(dev)                                 # there it is his, and then it is gone
        (prod / 'DB/passing.sql').unlink()
        zip_path = self.zipped(prod)
        for tree, scope in ((qa, 'software'), (second, 'both')):
            said = self.copied(zip_path, tree, scope)
            self.assertNotIn('remove: passing.sql', said)
            self.assertEqual(self.bytes_of(tree, 'passing.sql'), b'the project\'s\r\n')
            self.assertEqual(self.named(tree), (PROJECT_SET, []), scope)
        onward = self.established(self.next_release(self.dev(name='bare')), name='onward')
        self.assertNotIn(BOX, self.copied(self.zipped(second), onward, 'software', '--older'))
        self.assertEqual((self.named(onward), (onward / 'DB/passing.sql').exists()), ((PROJECT_SET, []), False))

    def test_the_projects_set_changed_missing_or_incomplete_in_the_backup_is_not_carried_and_the_tree_keeps_its_own(self):
        dev, bare = self.everything()
        prod = self.a_prod(dev)
        whole = self.bytes_of(prod, 'system/db_build.py')
        self.put(dev, 'system/db_build.py', '# a later one\r\n')
        self.approve(dev)
        qa = self.established(self.next_release(dev))
        kept, its_record = self.bytes_of(qa, 'system/db_build.py'), self.record(qa)['project']

        def edited():
            self.put(prod, 'system/db_build.py', 'edited\n')

        def missing():
            (prod / 'DB/system/db_build.py').unlink()

        def passed_to_him():
            (prod / 'DB/system/db_build.py').write_bytes(whole)
            record = json.loads((prod / layout.DB_RECORD).read_bytes())
            record['owner']['files']['system/db_build.py'] = record['project']['files'].pop('system/db_build.py')
            self.write_raw(prod, json.dumps(record).encode())
        for plant, words in ((edited, 'system/db_build.py (changed)'), (missing, 'system/db_build.py (missing)')):
            plant()
            said = self.copied(self.zipped(prod), qa, 'software', '--older')
            flat = ' '.join(said.split())
            self.assertIn(words, flat)
            self.assertIn('This tree keeps the DB software it has.', flat)
            self.assertNotIn('Everything else', flat)
            self.assertEqual((self.bytes_of(qa, 'system/db_build.py'), self.record(qa)['project']), (kept, its_record))
            self.assertEqual(self.named(qa)[1], self.HIS, 'his travel throughout')
        passed_to_him()
        said = self.copied(self.zipped(prod), qa, 'software', '--older')
        flat = ' '.join(said.split())
        self.assertIn('the set its record names is not the approved one: a path of it has passed', flat)
        self.assertIn('1 file of the project\'s approved DB set in this tree passed, or gave way, to the owner\'s: '
                      'system/db_build.py', flat)
        self.assertEqual(said.count(BOX), 4, 'both reasons in the one box, in the plan and at the end')
        self.assertEqual(self.bytes_of(qa, 'system/db_build.py'), whole)
        self.assertIn('system/db_build.py', self.named(qa)[1])
        with self.assertRaises(db_software.SoftwareRefused):
            db_software.installed(qa)
        empty = self.established(bare, name='bare_tree')
        self.copied(self.zipped(prod), empty, 'software', '--older')
        self.assertEqual(self.named(empty)[0], None, 'delivered into a tree that has none')

    def test_a_backup_without_a_record_or_with_a_damaged_one_moves_nothing_of_db(self):
        dev, bare = self.everything()
        prod = self.a_prod(dev)
        holding, empty = self.established(self.last), self.established(bare, name='bare_tree')
        before = (self.db(holding), (holding / layout.DB_RECORD).read_bytes())
        (prod / layout.DB_RECORD).unlink()
        zip_path = self.zipped(prod)
        said = self.copied(zip_path, empty)
        self.assertIn('DB: no record of DB software was found in this backup', said)
        self.assertIn('Make_Installable.bat DB, then Make_Release.bat', said)
        self.assertNotIn(BOX, said)
        self.assertFalse((empty / layout.DB_RECORD).exists() or (empty / 'DB').exists())
        self.assertIn('It keeps what it has.', self.copied(zip_path, holding))
        self.write_raw(prod, b'{"format": "INSTALLED-DB-1"}\r\n')
        for tree in (holding, empty):
            said = self.copied(self.zipped(prod), tree)
            self.assertEqual(said.count(BOX), 4)
            self.assertIn('The backup\'s record of its DB software cannot be read (', ' '.join(said.split()))
            installed_record.check(tree)
            self.assertEqual(installed_record.read_record(tree)['copied_from_backup'][:4], 'PROD', 'the main software went')
        self.assertEqual((self.db(holding), (holding / layout.DB_RECORD).read_bytes()), before)
        self.assertFalse((empty / layout.DB_RECORD).exists())

    def test_a_selection_of_none_travels_and_the_databases_of_the_tree_stay(self):
        dev, _ = self.everything()
        qa = self.established(self.next_release(dev))
        (dev / 'DB' / OWNER_LIST).unlink()
        prod = self.a_prod(dev)
        self.put(qa, 'DB_POWERBALL_d1_x.sqlite', 'his research')
        self.copied(self.zipped(prod), qa)
        self.assertEqual(self.named(qa), (PROJECT_SET, []))
        self.assertTrue(all((qa / 'DB' / name).is_file() for name in self.HIS + ['DB_POWERBALL_d1_x.sqlite']))

    def test_an_older_db_software_needs_the_owners_word_even_under_a_newer_main_software(self):
        dev, _ = self.everything()
        prod = self.a_prod(dev)
        (dev / 'DB' / FLAG).unlink()                        # the PROD's next release brings no project set
        self.install(self.next_release(dev), prod)
        self.approve(dev)
        qa = self.established(self.next_release(dev))
        record = installed_record.read_record(qa)           # the QA's main software is the older of the two
        record['release']['name'] = record['release']['name'].replace('20261212', '20261101')
        installed_record.write_record(qa, record)
        zip_path, before = self.zipped(prod), self.db(qa)
        handed = len(self.handed_over)
        self.assert_refused(self.copy(self.last, zip_path, qa, 'software'), 'the DB software: the tree last applied')
        self.assertEqual((len(self.handed_over), self.db(qa)), (handed, before), 'stage 1 refuses it')
        self.assertIn('may lack definitions archived since', self.copied(zip_path, qa, 'software', '--older'))
        self.assertEqual(self.record(qa)['project']['release'], self.record(prod)['project']['release'])

    def test_a_db_that_changes_between_the_plan_of_a_copy_and_the_lock_is_refused(self):
        dev, bare = self.everything()
        prod, qa = self.a_prod(dev), self.established(bare)
        lock = copying.tree_lock

        def he_saves_a_file(*given):
            self.put(qa, 'mine.sql', 'just saved\n')
            return lock(*given)
        with mock.patch.object(copying, 'tree_lock', he_saves_a_file):
            self.assert_refused(self.copy(self.last, self.zipped(prod), qa, 'software'), 'the plan differs')
        self.assertEqual(self.db(qa), {'DB/mine.sql': b'just saved\n'})


class WhatTheTwoSidesShare(DeliveryCase):
    """The names, rules and fingerprints that DEV's tools, the installer and the build each hold, held together."""

    def test_the_record_and_the_flag_have_one_name_and_a_set_one_fingerprint_on_every_side(self):
        self.assertEqual((layout.DB_RECORD, layout.DB_FLAG, layout.DB_FOLDER),
                         (db_software.RECORD.as_posix(), db_software.FLAG, db_software.DB_FOLDER))
        self.assertEqual((db_record.DATABASE_ENDINGS, db_record.WINDOWS_DEVICE_NAMES, layout.DB_FOLDER),
                         (db_lists.DATABASE_ENDINGS, db_lists.WINDOWS_DEVICE_NAMES, db_lists.DB_FOLDER))
        self.assertTrue(db_lists.never_carried('x' + db_delivery.UNFINISHED_SUFFIX))
        digests = {'b/x.sql': 'a' * 64, 'A.bat': 'b' * 64}
        self.assertEqual(db_delivery.fingerprint_of(digests | {FLAG: 'c' * 64}), db_software.fingerprint_of(digests))

    def test_what_a_list_refuses_as_a_path_a_record_and_a_release_refuse_too(self):
        for written in ('../x.sql', 'a/../x', '/x', 'c:/x', 'a//b', 'a/./b', 'a\\b', 'x?', 'a/*.sql', 'x.', 'x ', 'nul.txt',
                        'a/CON', 'x.sqlite', 'x.SQLITE-wal', '', 'a\tb'):
            self.assertIsNotNone(db_record.name_problem(written), written)
            if '\\' not in written and '?' not in written and '*' not in written:   # DEV's reader takes either slash,
                self.assertIsNotNone(db_lists.entry_path(written)[1], written)     # and a pattern; a release never does
        self.assertEqual(db_record.name_problem('a/../../x.sql'), 'it climbs out of the DB folder')
        for written in ('x.sql', 'a/b/c.d.sql', 'tools of mine/x', '.gitignore', 'd\u00e9j\u00e0.sql'):
            self.assertEqual((db_record.name_problem(written), db_lists.entry_path(written)), (None, (written, None)))

    def test_two_paths_meet_when_they_cannot_both_be_files(self):
        found = {(one, other): db_delivery.meet(one, other) for one, other in (
            ('a', 'a'), ('a', 'a/b'), ('a/b/c', 'a'), ('a', 'ab'), ('a/b', 'a/c'), ('a.sql', 'a'))}
        self.assertEqual(list(found.values()), [True, True, True, False, False, False])

    def test_a_record_is_read_whole_or_not_at_all(self):
        release = {'name': 'R', 'time': 'T'}
        digest = 'a' * 64
        project = {'release': release, 'copied_from_backup': '', 'fingerprint': digest, 'files': {'x.py': digest}}
        his = {'release': release, 'copied_from_backup': 'B.zip', 'files': {'y.sql': digest}}
        good = {'format': db_delivery.RECORD_FORM, 'project': project, 'owner': his}
        db_delivery.write_record(self.root, good)
        self.assertEqual(db_delivery.read_record(self.root), (good, None))
        for bad in ({**good, 'format': 'INSTALLED-DB-0'}, {**good, 'more': 1}, {**good, 'owner': None}, [],
                    {**good, 'project': {**project, 'fingerprint': 'x'}}, {**good, 'owner': {**his, 'release': 'R'}},
                    {**good, 'owner': {**his, 'files': {'X.PY': digest}}},          # one path in both sections
                    {**good, 'owner': {**his, 'files': {'x.py/deeper.sql': digest}}},
                    {**good, 'owner': {**his, 'files': {'y.sql': digest, 'Y.sql': digest}}},
                    {**good, 'owner': {**his, 'files': {'y.sql': digest[:-1]}}},
                    {**good, 'owner': {**his, 'copied_from_backup': None}}):
            db_delivery.write_record(self.root, bad)
            record, why = db_delivery.read_record(self.root)
            self.assertEqual((record, bool(why)), (None, True), bad)
        db_delivery.write_record(self.root, good)
        text = (self.root / layout.DB_RECORD).read_bytes()
        for once, twice in ((b' "owner": {', b' "owner": {}, "owner": {'),
                            (b'"x.py":', b'"x.py": "' + b'b' * 64 + b'", "x.py":')):
            self.assertEqual(text.count(once), 1)
            self.write_raw(self.root, text.replace(once, twice))
            record, why = db_delivery.read_record(self.root)
            self.assertEqual((record, why), (None, 'ValueError: it gives one name twice'))


class TheRealDatabaseSoftwareDelivered(DeliveryCase):
    """DEV's real DB folder through a release into a QA, and a database built there by what was installed."""

    def test_a_qa_builds_with_the_installed_set_refuses_once_it_is_broken_and_builds_again_once_put_right(self):
        dev = self.dev()
        shutil.rmtree(dev / 'DB')
        real.copy_db(dev)
        self.approve(dev)
        release = self.next_release(dev)
        qa = real.worked_tree(self, role='QA', games=(GAME,), name='worked_QA')
        shutil.rmtree(qa / 'DB')
        with fx.ImportPath(qa):
            installed_record.write_record(qa, installed_record.record_of(qa, real.RELEASE, real.NO_SHA,
                                                                         installed_record.methods_now(qa)))

        def deliver(from_release) -> None:
            plan = db_delivery.plan_delivery(db_delivery.delivery_of_release(from_release), qa)
            self.assertEqual(plan.problems, ())
            db_delivery.apply_plan(plan, qa)
            self.assertEqual(db_delivery.differences(plan, qa), [])
            db_delivery.write_record(qa, plan.record)
        deliver(release)
        self.assertEqual(self.db(qa), self.db(release.tree))
        code, said = real.build(qa, GAME)
        self.assertEqual(code, 0, said[-900:])
        name, = real.made(qa)['databases']
        with sqlite3.connect(qa / 'DB' / name) as database:
            self.assertEqual(database.execute('SELECT bld_database_release FROM build').fetchone()[0], release.name)
        database.close()
        self.put(dev, 'DB_BUILD.bat', 'rem his own now\r\n')
        text = self.bytes_of(dev, PROJECT_LIST).replace(b'DB_BUILD.bat\r\n', b'')
        (dev / 'DB' / PROJECT_LIST).write_bytes(text)
        self.his_list(dev, 'DB_BUILD.bat')
        deliver(self.next_release(dev))
        code, said = real.build(qa, GAME)
        self.assertNotEqual(code, 0)
        self.assertIn('THE DATABASE SOFTWARE DIFFERS FROM ITS RECORD', real.flowed(said))
        self.assertEqual(real.made(qa)['databases'], [name], 'and the earlier database is as it was')
        self.approve(dev)
        deliver(self.next_release(dev))
        self.assertEqual(real.build(qa, GAME)[0], 0)
        self.assertTrue((qa / 'DB' / name).is_file())


def real_environment() -> dict:
    """Every package the release's list requires, as a .venv that is ready would answer."""
    from test_research_release import environment_as_listed
    return environment_as_listed(None)[1]


if __name__ == '__main__':
    unittest.main()
