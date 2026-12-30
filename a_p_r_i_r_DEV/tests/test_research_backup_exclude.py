"""Tests of what a tree's backups leave out (BACKUP_EXCLUDE.ini), of the words a backup says, and of the experiments'
folder (exchange/Claude_R064_Short_Design_v0_2_20261230.md, part A, RAT-200).

Each test is named for the rule it proves and plants the case that rule must meet. Everything runs in invented trees,
in this process; what a backup holds is read from the ZIP itself. The installs and copies are those of
test_research_db_delivery.py, whose case the later classes share. The one table of patterns here is also what holds
the backup's matching and the install lists' (infrastructure/deploy/db_lists.py) together.

Which of the project's own modules it uses
    infrastructure.backup.backup_exclude, infrastructure.backup.backup, infrastructure.shared.settings   what is tested
                                                                                                         db_lists
                                                                                                         (deploy/) its
                                                                                                         matching,
                                                                                                         against the
                                                                                                         same table
    installer.copying, installer.layout, installer.receiver                                              the installs
                                                                                                         and copies

What uses it
    The project's test suite.
"""
import json
import re
import unittest
import zipfile
from datetime import timedelta
from pathlib import Path
from unittest import mock

import research_fixtures as fx
from test_research_db_delivery import DeliveryCase
from test_research_release import GAME, LATER, MOMENT, TREE_OF_THIS_FILE

import db_lists                                             # noqa: E402  (deploy/, on the path by the line above)
from infrastructure.backup import backup, backup_exclude  # noqa: E402
from infrastructure.shared import db_record, name_patterns, settings  # noqa: E402
from installer import copying, db_delivery, layout, receiver                      # noqa: E402
from research import code_identity, method_status  # noqa: E402

LIST = backup_exclude.LIST_NAME
REPORTS = f'results/research/{GAME}/reports'
# The one table of patterns: (pattern, file name, whether it fits).
PATTERNS = (
    ('*.sql', 'a.sql', True), ('*.sql', 'A.SQL', True), ('*.SQL', 'a.sql', True), ('*.sql', '.sql', True),
    ('*.sql', 'a.sql.txt', False), ('*.sql', 'asql', False), ('a*.sql', 'a.sql', True), ('a*b*.sql', 'a_b_c.sql', True),
    ('*', 'anything', True), ('*.*', 'README', False), ('*.*', 'a.b', True), ('*', 'two\nlines', True),
    ('?.sql', 'a.sql', True), ('?.sql', 'ab.sql', False), ('?.sql', '.sql', False), ('a??', 'abc', True), ('a??', 'ab', False),
    ('[ab].sql', 'a.sql', False), ('[ab].sql', '[AB].sql', True), ('a(1)+$.sql', 'a(1)+$.sql', True), ('a+.sql', 'aa.sql', False),
    ('a.sql', 'axsql', False), ('d\u00e9j\u00e0*.txt', 'D\u00c9J\u00c0 vu.txt', True), ('exact.txt', 'Exact.TXT', True))


def held_in(path: Path) -> dict:
    """What a backup holds: {name: bytes}."""
    with zipfile.ZipFile(path) as archive:
        return {name: archive.read(name) for name in archive.namelist()}


class ThePatterns(unittest.TestCase):

    def test_the_one_matcher_goes_by_the_table_and_both_lists_use_it(self):
        for pattern, name, fits in PATTERNS:
            with self.subTest(pattern=pattern, name=name):
                self.assertIs(name_patterns.matches(pattern, name), fits)
        self.assertIs(backup_exclude.matches, name_patterns.matches)
        self.assertIs(db_lists.matches, name_patterns.matches)

    def test_a_companion_file_is_told_by_its_databases_name(self):
        for name, database in (('X.sqlite', 'x.sqlite'), ('x.SQLITE-wal', 'x.sqlite'), ('x.sqlite-shm', 'x.sqlite'),
                               ('x.sqlite-journal', 'x.sqlite'), ('notes.db', None), ('x-wal', None),
                               ('x.sqlite-old', None), ('x.sqlite.txt', None)):
            self.assertEqual(backup_exclude.database_of(name), database, name)
        self.assertEqual({backup_exclude.DATABASE_ENDING + ending for ending in ('', *backup_exclude.COMPANION_ENDINGS)},
                         set(db_lists.DATABASE_ENDINGS), 'what a database is, on both sides')
        self.assertEqual(backup_exclude.GAMES, tuple(game.lower() for game in method_status.GAMES))
        self.assertIs(backup_exclude.read_record, db_record.read_record, 'one reader of the installed record')
        self.assertIs(db_delivery.read_record, db_record.read_record)


class ExcludeCase(fx.JobCase):
    """An invented DEV with a DB folder and reports, and backups made of it."""

    def setUp(self):
        super().setUp()
        self.tree = self.tree_with('DB/DB_BUILD.bat', 'DB/notes.txt', 'DB/AV_POWERBALL_x.sqlite', 'DB/AV_POWERBALL_x.sqlite-wal',
                                   'DB/DB_POWERBALL_d1_x.sqlite', 'DB/mywork/deep/one.sql', 'DB/mywork/two.csv',
                                   f'{REPORTS}/ranking.txt', f'{REPORTS}/old/ranking.xlsx', 'source_data/results.csv',
                                   f'results/research/{GAME}/variants/x/forecasts.jsonl', 'records/JOB_LOG.jsonl')

    def tree_with(self, *names) -> Path:
        """An invented DEV that holds these files, each with its own name for its content."""
        tree = fx.make_tree(self.root / 'x', role='DEV')
        for name in names:
            self.put(tree, name)
        return tree

    @staticmethod
    def put(tree: Path, name: str, data: bytes | None = None) -> None:
        path = tree / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(name.encode('utf-8') if data is None else data)

    def backed_up(self, text: str | bytes | None, before_change: bool = False) -> tuple:
        """Make a backup under a list (None: no list). Returns (the names left out of it, the lines said)."""
        if text is None:
            (self.tree / LIST).unlink(missing_ok=True)
        else:
            self.put(self.tree, LIST, text if isinstance(text, bytes) else text.replace('\n', '\r\n').encode('utf-8'))
        said, whole = [], set(fx.files_under(self.tree, '.', leave_out=()))
        path = backup.backup_with_words(settings.read_settings(self.tree), 'on demand', MOMENT, said.append,
                                        before_change=before_change)
        return whole - set(held_in(path)), said


class WhatTheListLeavesOut(ExcludeCase):
    """A1 to A3: only what lies in DB, and the reports; when in doubt a file goes in; the list never stops a backup."""

    DATABASE = {'DB/AV_POWERBALL_x.sqlite', 'DB/AV_POWERBALL_x.sqlite-wal'}

    def test_without_a_list_and_with_an_empty_one_nothing_is_left_out_and_the_backup_says_which(self):
        out, said = self.backed_up(None)
        self.assertEqual((out, said[1]), (set(), f'  no {LIST} in this tree: nothing is left out'))
        for text in ('', '; a remark\n\n# another\n[Folders]\n[Files]\n'):
            out, said = self.backed_up(text)
            self.assertEqual((out, said[1]), (set(), f'  left out by {LIST}: 0 file(s), 0 MB'))

    def test_files_by_name_and_by_pattern_and_folders_whole_in_any_case_and_with_either_slash(self):
        for text, left in (
                ('[Files]\nDB\\notes.txt\n', {'DB/notes.txt'}), ('[FILES]\ndb/NOTES.TXT\n', {'DB/notes.txt'}),
                ('[Files]\nDB\\AV_*.sqlite\n', self.DATABASE), ('[Files]\nDB\\mywork\\*.csv\n', {'DB/mywork/two.csv'}),
                ('[Files]\nDB\\*.csv\n', set()),                                # its own folder only, and never deeper
                ('[Files]\nDB\\*\n', {'DB/DB_BUILD.bat', 'DB/notes.txt', 'DB/DB_POWERBALL_d1_x.sqlite'} | self.DATABASE),
                ('[Folders]\nDB\\mywork\\\n', {'DB/mywork/deep/one.sql', 'DB/mywork/two.csv'}),
                (f'[Folders]\n{REPORTS}\n', {f'{REPORTS}/ranking.txt', f'{REPORTS}/old/ranking.xlsx'}),
                (f'[Files]\n{REPORTS}\\*.txt\n', {f'{REPORTS}/ranking.txt'}),
                ('[Folders]\nDB\\myw\n', set())):                               # a folder's whole name, not its beginning
            with self.subTest(text=text):
                out, said = self.backed_up(text)
                self.assertEqual(out, left)
                self.assertRegex(said[1], rf'^  left out by {re.escape(LIST)}: {len(left)} file\(s\), 0 MB$')
                self.assertRegex(said[2], rf'^    line 2, .*: {len(left)} file\(s\)$', 'one that fits nothing is said too')
        whole = {name for name in fx.files_under(self.tree, 'DB', leave_out=())}
        self.assertEqual(self.backed_up('[Folders]\nDB\n')[0], whole, 'DEV has no installed record: all of DB may stay out')

    def test_nothing_else_of_a_tree_can_be_left_out_whatever_the_list_says(self):
        self.put(self.tree, 'results/research/other/reports/private.txt')            # neither of the two games
        every = ('results\\research\\other\\reports', 'src', 'src\\methods', 'source_data', 'records', 'results', 'results\\research',
                 f'results\\research\\{GAME}', f'results\\research\\{GAME}\\variants', 'results\\studies', '.venv')
        text = '[Folders]\n' + '\n'.join(every) + '\n[Files]\nENVIRONMENT.ini\nBACKUP_EXCLUDE.ini\n*\nDB\nsource_data\\*.csv\n'
        out, said = self.backed_up(text)
        self.assertEqual(out, set())
        self.assertEqual(sum('NOT USED: line ' in line and 'a backup always holds this' in line for line in said),
                         len(every) + 5, said)

    def test_a_database_and_its_companion_files_go_or_stay_together(self):
        for text, left in (('[Files]\nDB\\AV_POWERBALL_x.sqlite\n', self.DATABASE), ('[Files]\nDB\\*-wal\n', set()),
                           ('[Files]\nDB\\AV_POWERBALL_x.sqlite-wal\n', set())):
            out, said = self.backed_up(text)
            self.assertEqual(out, left, text)

    def test_a_line_that_is_wrong_leaves_nothing_out_is_named_and_the_sound_ones_still_work(self):
        text = ('DB\\notes.txt\n[Files]\nC:\\x\\y.sql\n\\DB\\notes.txt\nDB\\..\\src\\x.py\nDB\\\\notes.txt\nDB\\*\\two.csv\n'
                'DB\\mywork\\two.csv\n[Folders]\nDB\\my*\n[Programs]\nDB\\notes.txt\n')
        out, said = self.backed_up(text)
        self.assertEqual(out, {'DB/mywork/two.csv'})
        faults = [line for line in said if 'NOT USED: ' in line]
        self.assertEqual([re.search(r'line (\d+)', line).group(1) for line in faults],
                         ['1', '3', '4', '5', '6', '7', '10', '11', '12'], faults)
        for number, words in ((0, 'neither [Folders] nor [Files]'), (1, 'not from a drive'), (3, '".."'),
                              (5, 'only a file\'s own name can have * or ?'), (7, 'the two headings are'),
                              (8, 'neither [Folders] nor [Files]')):
            self.assertIn(words, faults[number])

    def test_a_heading_that_is_not_whole_ends_the_section_before_and_the_next_sound_one_begins_afresh(self):
        for heading in ('[Files', '[Files] ; mine', '[', '[Folders'):
            with self.subTest(heading=heading):
                out, said = self.backed_up(f'[Folders]\n{heading}\nDB\\mywork\n[Files]\nDB\\notes.txt\nDB\\mywork\\\\\n')
                self.assertEqual(out, {'DB/notes.txt'}, 'the folder under the bad heading goes in whole')
                self.assertEqual([re.search(r'line (\d+)', line).group(1) for line in said if 'NOT USED' in line], ['2', '3', '6'])

    def test_a_list_that_cannot_be_read_leaves_nothing_out_and_the_backup_is_made(self):
        good = b'[Files]\r\nDB\\notes.txt\r\n'
        for data in (good + b'\xff\xfe\r\n', b'\xef\xbb\xbf' + good, good + b'\x00'):
            out, said = self.backed_up(data)
            self.assertEqual(out, set())
            self.assertIn('NOT USED: the list cannot be read (', said[2])
        (self.tree / LIST).unlink()
        (self.tree / LIST).mkdir()
        selection = backup.files_to_back_up(self.tree)
        self.assertEqual((selection.left_out, 'cannot be read' in selection.words[1]), ((), True))

    def test_the_install_lists_and_what_an_install_brought_always_go_in_and_a_damaged_record_keeps_all_but_databases(self):
        for name in (db_lists.PROJECT_LIST, db_lists.OWNER_LIST):
            self.put(self.tree, f'DB/{name}')
        every, record = '[Folders]\nDB\n' + REPORTS + '\n', self.tree / layout.DB_RECORD
        reports = {f'{REPORTS}/ranking.txt', f'{REPORTS}/old/ranking.xlsx'}
        databases = self.DATABASE | {'DB/DB_POWERBALL_d1_x.sqlite'}
        own = {'DB/DB_BUILD.bat', 'DB/notes.txt', 'DB/mywork/deep/one.sql', 'DB/mywork/two.csv'}
        self.assertEqual(self.backed_up(every)[0], reports | databases | own, 'the two lists stay in')
        section = {'release': {'name': 'R', 'time': 't'}, 'copied_from_backup': '', 'files': {}}
        project = {**section, 'fingerprint': 'c' * 64, 'files': {'db_build.BAT': 'a' * 64}}
        whole = {'format': 'INSTALLED-DB-1', 'project': project, 'owner': {**section, 'files': {'mywork/two.csv': 'b' * 64}}}
        record.write_text(json.dumps(whole), encoding='ascii')
        self.assertIsNone(db_delivery.read_record(self.tree)[1], 'a record as the installer writes it')
        out, said = self.backed_up(every)
        self.assertEqual(out, reports | databases | {'DB/notes.txt', 'DB/mywork/deep/one.sql'})
        self.assertIn('    4 more file(s) it names go in all the same: installed software, or the install lists', said)
        record.write_text(json.dumps({**whole, 'project': None, 'owner': section}), encoding='ascii')
        self.assertEqual(self.backed_up(every)[0], reports | databases | own, 'a record of none')
        for damaged in ('{"project": ', '[]', '{}', json.dumps({**whole, 'format': 'x'}), json.dumps({**whole, 'more': 1}),
                        json.dumps({**whole, 'owner': None}), json.dumps({**whole, 'project': {}}),
                        json.dumps({**whole, 'project': {**project, 'files': 'abc'}}),
                        json.dumps({**whole, 'owner': {**section, 'files': ['x.sql']}}),
                        json.dumps({**whole, 'owner': {**section, 'files': {'x.sql': 'short'}}}),
                        json.dumps({**whole, 'owner': {**section, 'files': {'x.sql': None}}}),
                        json.dumps({**whole, 'owner': {**section, 'files': {'a//x.sql': 'a' * 64}}}),
                        json.dumps({**whole, 'owner': {**section, 'files': {'mywork\\two.csv': 'b' * 64}}}),
                        *(json.dumps({**whole, 'owner': {**section, 'files': dict.fromkeys(paths, 'b' * 64)}}) for paths in (
                            ['mywork/two.csv.'], ['mywork/two.csv '], ['mywork./two.csv'], ['mywork/nul.csv'], ['x.sqlite'],
                            ['mywork/two.csv', 'MyWork/Two.csv'], ['mywork', 'mywork/two.csv'], ['DB_BUILD.BAT'])),
                        b'\xef\xbb\xbf'.decode('utf-8') + json.dumps(whole),
                        json.dumps({**whole, 'owner': {name: value for name, value in whole['owner'].items() if name != 'release'}}),
                        json.dumps({**whole, 'owner': {**whole['owner'], 'release': {'name': 'R', 'time': 7}}}),
                        json.dumps({**whole, 'owner': {**whole['owner'], 'copied_from_backup': None}}),
                        json.dumps({**whole, 'owner': {**whole['owner'], 'more': 1}}),
                        json.dumps({**whole, 'project': {**project, 'fingerprint': 'short'}}),
                        json.dumps({**whole, 'project': {name: value for name, value in project.items() if name != 'fingerprint'}}),
                        json.dumps(whole)[:-1] + ', "owner": ' + json.dumps(section) + '}'):
            record.write_text(damaged, encoding='utf-8')
            self.assertIsNotNone(db_delivery.read_record(self.tree)[1], damaged)
            out, said = self.backed_up(every)
            self.assertEqual(out, reports | databases, damaged)
            self.assertTrue(any('cannot be made out, so only databases and reports are left out' in line for line in said), said)

    def test_before_a_change_only_databases_and_reports_are_left_out(self):
        self.put(self.tree, 'DB/notes.db')
        out, said = self.backed_up(f'[Folders]\nDB\n{REPORTS}\n', before_change=True)
        self.assertEqual(out, self.DATABASE | {'DB/DB_POWERBALL_d1_x.sqlite', f'{REPORTS}/ranking.txt',
                                               f'{REPORTS}/old/ranking.xlsx'}, 'notes.db is an ordinary file')
        self.assertIn('before a change only databases and reports are left out', '\n'.join(said))

    def test_a_file_that_must_go_in_and_cannot_be_read_stops_the_backup_and_one_left_out_does_not(self):
        real = zipfile.ZipFile.write

        def notes_locked(archive, path, name, **options):
            """Write a file into the ZIP, but refuse DB/notes.txt."""
            if name == 'DB/notes.txt':
                raise PermissionError(13, 'The process cannot access the file')
            return real(archive, path, name, **options)
        with mock.patch.object(zipfile.ZipFile, 'write', notes_locked):
            self.assertEqual(self.backed_up('[Files]\nDB\\notes.txt\n')[0], {'DB/notes.txt'})
            place = settings.read_settings(self.tree).backup_root
            before = sorted(place.iterdir())
            with self.assertRaises(backup.BackupFailed):
                self.backed_up('[Files]\nDB\\mywork\\*\n')
            self.assertEqual(sorted(place.iterdir()), before, 'nothing that looks like a backup is left')

    def test_a_change_of_the_list_moves_no_fingerprint(self):
        def marks() -> tuple:
            return (code_identity.infrastructure_fingerprint(self.tree), layout.root_fingerprint(self.tree))
        before = marks()
        self.put(self.tree, LIST, b'[Folders]\r\nDB\r\n')
        self.assertEqual(marks(), before)

    def test_the_example_leaves_nothing_out_as_it_stands_and_each_of_its_lines_is_sound_once_used(self):
        text = (TREE_OF_THIS_FILE / 'BACKUP_EXCLUDE.example.ini').read_bytes().decode('ascii')
        self.assertEqual(backup_exclude.read_list(text), ([], []))
        used = re.sub(r'(?m)^; (?=(DB|results)\\\S+\r?$)', '', text)
        entries, faults = backup_exclude.read_list(used)
        self.assertEqual(([(entry.kind, entry.path) for entry in entries], faults), ([
            ('folder', 'results/research/powerball/reports'), ('folder', 'results/research/ozlotto/reports'),
            ('file', 'db/av_*.sqlite'), ('file', 'db/db_*.sqlite')], []))
        self.assertIn('BACKUP_EXCLUDE.example.ini', layout.ROOT_FILES)
        self.assertNotIn(LIST, layout.ROOT_FILES, 'the list itself is each tree\'s own, and in no release')


class TheWordsOfABackup(ExcludeCase):
    """A5: every backup says how much there is, what is left out and how far it has come, and each thing once."""

    def test_a_job_and_backup_bat_and_the_words_themselves_say_each_thing_once(self):
        tree = fx.make_tree(self.root / 'job')
        fx.write_results(tree, GAME, fx.LAST_AT_START)
        code, said = fx.run_job(tree, backup=backup.make_backup)
        self.assertEqual(code, 0, said)
        for words in ('Making the backup of the DEV tree', f'  no {LIST} in this tree', 'Backup made: ', '    it took '):
            self.assertEqual(sum(line.startswith(words) for line in said), 1, (words, said))
        out, said = self.backed_up('[Files]\nDB\\AV_*.sqlite\n')
        self.assertRegex(said[0], r'^Making the backup of the DEV tree: \d+ files, 0 MB before compression, of which '
                                  r'1 database\(s\) in DB are 0 MB\.$', 'the database that is left out is not counted')
        self.assertEqual(len(said), 5, said)

    def test_what_is_said_is_what_is_written_though_the_list_changes_in_between(self):
        self.put(self.tree, LIST, b'[Files]\r\nDB\\notes.txt\r\n')
        said = []

        def say(line):
            """The owner saves a wider list as the first words appear."""
            self.put(self.tree, LIST, b'[Folders]\r\nDB\r\n')
            said.append(line)
        whole = set(fx.files_under(self.tree, '.', leave_out=()))
        path = backup.backup_with_words(settings.read_settings(self.tree), 'on demand', MOMENT, say)
        self.assertEqual(whole - set(held_in(path)), {'DB/notes.txt'})
        self.assertIn(f'  left out by {LIST}: 1 file(s), 0 MB', said)

    def test_a_tree_that_cannot_be_listed_makes_no_backup_and_says_why(self):
        said, away = [], settings.TreeSettings('DEV', self.root / 'no_such_tree_DEV', self.root / 'backups')
        with self.assertRaisesRegex(backup.BackupFailed, 'was not made: FileNotFoundError'):
            backup.backup_with_words(away, 'on demand', MOMENT, said.append)
        self.assertEqual((said, (self.root / 'backups').exists()), ([], False))


class TheBackupBeforeAChange(DeliveryCase):
    """A2 with an install and a copy: a file about to be replaced is in the backup made just before."""

    EVERYTHING = f'[Folders]\r\nDB\r\n{REPORTS}\r\n'.encode('ascii')

    def wide(self, tree: Path) -> None:
        """Give a tree a list that leaves out as much as a list can, and a database and a report for it to leave out."""
        (tree / LIST).write_bytes(self.EVERYTHING)
        self.put(tree, 'DB_POWERBALL_d1160_x.sqlite', 'a database')
        self.put(tree, 'DB_POWERBALL_d1160_x.sqlite-wal', 'its companion')
        report = tree / REPORTS / 'ranking.txt'
        report.parent.mkdir(parents=True, exist_ok=True)
        report.write_bytes(b'a report')

    def backup_said(self, said: str) -> dict:
        """What the backup that an install or a copy said it had made holds."""
        return held_in(Path(next(line for line in said.split('\n') if line.startswith('Backup made of')).split(': ', 1)[1]))

    def a_release_with_his_file(self) -> tuple:
        """(A tree without DB software, a release that brings the project's and mine.sql, DEV)."""
        dev = self.dev()
        folder = self.established(self.next_release(dev))
        self.approve(dev)
        self.put(dev, 'mine.sql')
        self.his_list(dev, 'mine.sql')
        return folder, self.next_release(dev), dev

    def test_a_file_no_record_names_that_an_install_replaces_is_in_the_backup_before_though_the_list_leaves_it_out(self):
        folder, release, _ = self.a_release_with_his_file()
        self.wide(folder)
        self.put(folder, 'mine.sql', 'a local one\n')
        self.put(folder, 'notes.db', 'an ordinary file\n')
        said = self.install(release, folder)                        # nothing but DB changes
        self.assertIn('software: nothing to install', said)
        held = self.backup_said(said)
        self.assertEqual((held['DB/mine.sql'], held['DB/notes.db']), (b'a local one\n', b'an ordinary file\n'))
        self.assertFalse([name for name in held if '.sqlite' in name or 'reports/' in name], 'these no install touches')
        self.assertEqual((folder / LIST).read_bytes(), self.EVERYTHING, 'an install leaves the list alone')
        self.assertEqual(said.count('Making the backup of'), 1)
        later = held_in(backup.make_backup(settings.read_settings(folder), 'after job', LATER))
        self.assertIn('DB/mine.sql', later, 'installed software now, which the record names')
        self.assertNotIn('DB/notes.db', later)

    def test_a_copy_of_software_backs_up_what_it_replaces_in_the_same_way(self):
        qa, release, _ = self.a_release_with_his_file()
        prod, zip_path = self.prod_with_work(release)
        self.wide(qa)
        for name in ('mine.sql', 'DB_BUILD.bat'):
            self.put(qa, name, f'QA\'s own {name}\n')
        code, said = self.copy(release, zip_path, qa, 'software')
        self.assertEqual(code, 0, said)
        held = self.backup_said('\n'.join(said))
        self.assertEqual((held['DB/mine.sql'], held['DB/DB_BUILD.bat']), (b"QA's own mine.sql\n", b"QA's own DB_BUILD.bat\n"))
        self.assertFalse([name for name in held if '.sqlite' in name or 'reports/' in name])
        self.assertEqual(self.bytes_of(qa, 'mine.sql'), self.bytes_of(prod, 'mine.sql'))

    def test_a_backup_made_under_the_widest_list_is_still_a_sound_source_of_a_copy(self):
        qa, release, dev = self.a_release_with_his_file()
        prod, _ = self.prod_with_work(release)
        self.wide(prod)
        self.put(prod, 'mine.sql', 'worked on in PROD\n')
        self.put(prod, 'off_the_list.sql')
        zip_path = backup.make_backup(settings.read_settings(prod), 'after job', LATER)
        self.assertEqual(sorted(name for name in held_in(zip_path) if name.startswith('DB/')),
                         sorted(name for name in self.db(release.tree)), 'what was installed, and no more')
        for scope, folder in (('software', qa), ('both', self.established(self.next_release(dev), name='other'))):
            with self.subTest(scope=scope):
                code, said = self.copy(release, zip_path, folder, scope, '--older')
                self.assertEqual(code, 0, said)
                self.assertNotIn('NOT A COMPLETE CLONE', '\n'.join(said))
                self.assertEqual(self.bytes_of(folder, 'mine.sql'), b'worked on in PROD\n')
                self.assertEqual(self.named(folder), self.named(prod))
        self.write_raw(prod, b'{"damaged')
        held = held_in(backup.make_backup(settings.read_settings(prod), 'after job', LATER + timedelta(minutes=1)))
        self.assertTrue({'DB/mine.sql', 'DB/off_the_list.sql', 'DB/DB_BUILD.bat'} <= set(held), 'all but databases stay in')


class TheListTravelsIntoQa(DeliveryCase):
    """A4: PROD's list goes with a copy of software into a QA, an empty one too; every other route leaves a tree its own."""

    PRODS, QAS = b'[Files]\r\nDB\\DB_*.sqlite\r\n', b'[Files]\r\nDB\\AV_*.sqlite\r\n'

    def setUp(self):
        super().setUp()
        self.shipped = self.next_release(self.dev())
        self.prod, _ = self.prod_with_work(self.shipped)

    def zipped(self, content: bytes | None) -> Path:
        """A backup of the PROD with this list, or with none."""
        (self.prod / LIST).unlink(missing_ok=True)
        if content is not None:
            (self.prod / LIST).write_bytes(content)
        self.made += 1
        return backup.make_backup(settings.read_settings(self.prod), 'for a copy', LATER + timedelta(minutes=self.made))

    def copied(self, content: bytes | None, scope: str, mine: bytes | None, role: str = 'QA', *words) -> tuple:
        """Copy the PROD with this list into a tree with that one. Returns (the tree, the tree's list after, the plan's
        line of it, all that was said)."""
        zip_path, name = self.zipped(content), f'tree{self.made}'
        folder = self.established(self.shipped, role=role, name=name)
        if mine is not None:
            (folder / LIST).write_bytes(mine)
        code, said = self.copy(self.shipped, zip_path, folder, scope, *words)
        self.assertEqual(code, 0, said)
        lines = [line for line in said if line.startswith(f'  {LIST} (what a backup leaves out): ')]
        return folder, (folder / LIST).read_bytes() if (folder / LIST).is_file() else None, lines, said

    def test_prods_list_replaces_qas_with_software_and_with_both_an_empty_one_too_and_the_plan_says_so_beforehand(self):
        for scope, content in (('software', self.PRODS), ('both', self.PRODS), ('software', b'')):
            with self.subTest(scope=scope, content=content):
                folder, after, lines, said = self.copied(content, scope, self.QAS)
                self.assertEqual(after, content)
                self.assertIn('this tree\'s own is replaced; the backup made before the copy obeys it and holds it', lines[0])
                made = next(line for line in said if line.startswith('Backup made of')).split(': ', 1)[1]
                self.assertEqual(held_in(Path(made))[LIST], self.QAS)
                self.assertLess(said.index(lines[0]), next(n for n, line in enumerate(said) if 'Making the backup' in line))
        folder, after, lines, _ = self.copied(self.PRODS, 'software', None)
        self.assertEqual((after, 'this tree has none now' in lines[0]), (self.PRODS, True))
        self.assertIn('the two are the same', self.copied(self.PRODS, 'software', self.PRODS)[2][0])

    def test_only_shown_it_changes_nothing(self):
        folder, after, lines, _ = self.copied(self.PRODS, 'software', self.QAS, 'QA', '--show')
        self.assertEqual((after, len(lines)), (self.QAS, 1))

    def test_a_backup_without_a_list_a_copy_of_data_and_a_copy_into_a_prod_leave_a_tree_its_own(self):
        _, after, lines, _ = self.copied(None, 'software', self.QAS)
        self.assertEqual((after, 'the backup holds none, so this tree keeps its own' in lines[0]), (self.QAS, True))
        _, after, lines, _ = self.copied(self.PRODS, 'data', self.QAS)
        self.assertEqual((after, lines), (self.QAS, []), 'data has nothing to do with it')
        _, after, lines, _ = self.copied(self.PRODS, 'both', self.QAS, 'PROD')
        self.assertEqual((after, 'the backup\'s is not copied' in lines[0]), (self.QAS, True))

    def test_a_list_that_did_not_arrive_whole_is_a_failure_and_never_a_copy_completed(self):
        zip_path, folder, real = self.zipped(self.PRODS), self.established(self.shipped), copying.planner.copy_file

        def half(source, target, relative):
            real(source, target, relative)
            if relative == LIST:
                (target / LIST).write_bytes(b'half')
        with mock.patch.object(copying.planner, 'copy_file', half):
            code, said = self.copy(self.shipped, zip_path, folder, 'software')
        self.assertEqual(code, receiver.EXIT_FAILED, said)
        self.assertTrue(any(f'after the copy {LIST} differs' in line for line in said), said)

    def test_a_list_that_appears_between_the_plan_and_the_lock_refuses_and_nothing_is_changed(self):
        zip_path, folder = self.zipped(self.PRODS), self.established(self.shipped)
        real = copying.carry_out_copy

        def he_writes_one(*given, **options):
            (folder / LIST).write_bytes(self.QAS)
            return real(*given, **options)
        with mock.patch.object(copying, 'carry_out_copy', he_writes_one):
            code, said = self.copy(self.shipped, zip_path, folder, 'software')
        self.assert_refused((code, said), 'the tree changed while the plan was shown')
        self.assertEqual((folder / LIST).read_bytes(), self.QAS)

    def test_a_fresh_folders_pause_gives_the_example_takes_his_list_and_does_without_the_example_of_an_older_backup(self):
        folder = self.root / 'new_QA'
        folder.mkdir()
        self.assertEqual(self.receive(self.shipped, folder)[0], receiver.EXIT_PAUSED)
        self.assertTrue((folder / 'BACKUP_EXCLUDE.example.ini').is_file())
        (folder / LIST).write_bytes(self.QAS)
        self.write_settings_and_venv(folder, 'QA')
        self.assertEqual(self.receive(self.shipped, folder)[0], 0)
        self.assertEqual((folder / LIST).read_bytes(), self.QAS)
        older, empty = self.root / 'older', self.root / 'empty_PROD'
        empty.mkdir()
        older.mkdir()
        names = [name for name in layout.ENVIRONMENT_FILES + layout.EXAMPLE_SETTINGS if not name.startswith('BACKUP')]
        for name in names:
            (older / name).write_bytes(b'x\r\n')
        self.assertEqual(receiver.put_in_environment(receiver.Target(empty, 'PROD', receiver.EMPTY), older), names)


class TheExperimentsFolder(fx.JobCase):
    """A6: optional, kept as written, checked and made only by the experiment that needs it."""

    def tree_naming(self, value: str | None) -> settings.TreeSettings:
        """The settings of a tree whose file names this experiments' folder (None: no line)."""
        tree = fx.make_tree(self.root / 'x')
        if value is not None:
            with open(tree / 'ENVIRONMENT.ini', 'a', encoding='utf-8') as file:
                file.write(f'experiment_db_root = {value}\n')
        return settings.read_settings(tree)

    def test_a_sound_one_gives_each_experiment_its_own_folder_made_when_first_needed(self):
        place = self.root / 'fast disk' / 'EXPERIMENT_DB' / 'DEV'
        read = self.tree_naming(str(place))
        self.assertEqual((read.experiment_db_root, place.exists()), (str(place), False), 'reading the settings makes nothing')
        for _ in range(2):
            self.assertEqual(settings.experiment_folder(read, 'R_062_PCF'), place / 'R_062_PCF')
        self.assertEqual([path.name for path in place.iterdir()], ['R_062_PCF'])

    def test_a_missing_or_wrong_one_refuses_only_the_experiment_and_says_what_to_write(self):
        tree = fx.make_tree(self.root / 'x')
        backups = fx.backup_place(tree, 'DEV')
        (self.root / 'a_file').write_bytes(b'x')
        for value, words in ((None, 'this setting is missing'), ('', 'is not an absolute path'), ('EXPERIMENT_DB', 'absolute'),
                             (str(tree / 'DB' / 'PCF'), 'is the tree'), (str(tree.parent), 'is the tree'),
                             (str(backups), 'is the backup folder'), (str(backups / 'deeper'), 'is the backup folder'),
                             (str(self.root / 'a_file'), 'is a file, not a folder'),
                             (str(self.root / 'a_file' / 'under'), 'cannot be'), ('//server/share', 'network location')):
            with self.subTest(value=value):
                (tree / 'ENVIRONMENT.ini').write_text(fx.settings_text('DEV', backups) + (
                    '' if value is None else f'experiment_db_root = {value}\n'), encoding='utf-8')
                read = settings.read_settings(tree)                 # every ordinary command goes on
                with self.assertRaisesRegex(settings.SettingsRefused, re.escape('[environment] experiment_db_root')) as caught:
                    settings.experiment_folder(read, 'R_062_PCF')
                self.assertIn(words, str(caught.exception))
        self.assertFalse((tree / 'DB').exists())
        fx.write_results(tree, GAME, fx.LAST_AT_START)
        code, said = fx.run_job(tree)
        self.assertEqual(code, 0, f'the weekly job runs, whatever that line says: {said}')

    def test_a_link_on_the_way_or_in_the_experiments_place_is_refused(self):
        real, root = self.root / 'real', self.root / 'EXPERIMENT_DB'
        real.mkdir()
        root.mkdir()
        if fx.make_folder_link(self.root / 'linked', real) is None or fx.make_folder_link(root / 'R_062_PCF', real) is None:
            self.skipTest('this machine makes no link to a folder')
        for value in (self.root / 'linked', root):
            read = settings.TreeSettings('DEV', self.root / 'x_DEV', self.root / 'backups', experiment_db_root=str(value))
            with self.assertRaisesRegex(settings.SettingsRefused, 'is not its own real path'):
                settings.experiment_folder(read, 'R_062_PCF')
        self.assertEqual(list(real.iterdir()), [])


if __name__ == '__main__':
    unittest.main()
