"""Tests of the one reader of the two lists that say which files of DEV's DB folder are installed elsewhere.

Each test is named for the rule it proves and plants the fault that rule must catch
(doc/Predictive_Randomness_R052_Delivery_And_Working_Design_v0_8.md, RAT-193, section 3.2). Every tree here is
invented, in a temporary folder; no real tree, result or database is read.

Which of the project's own modules it uses
    db_lists (deploy/)      the reader under test
    file_form (deploy/)     the project's one checker of the form of a file, for the reader's own form
    research_fixtures       make_folder_link: a link to a folder, or a junction

What uses it
    The project's test suite.
"""
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
# The reader is imported from deploy/, as the tools that will use it import it.
if str(REPOSITORY_ROOT / 'infrastructure' / 'deploy') not in sys.path:
    sys.path.insert(0, str(REPOSITORY_ROOT / 'infrastructure' / 'deploy'))

import db_lists                                             # noqa: E402  (after the path line above)
import file_form                                            # noqa: E402
import research_fixtures as fx                              # noqa: E402  (beside this file)

PROJECT, OWNER = db_lists.PROJECT_LIST, db_lists.OWNER_LIST
DB_FLAG = 'system/I_AM_INSTALLABLE'
# A project's list like the design's own example, and the files it names, from the DB folder.
PROJECT_TEXT = '[Folders]\nsystem\nexamples\n\n[Files]\nDB_BUILD.bat\nDB_README.md\nDB_INSTALL_PROJECT.ini\n'
PROJECT_FILES = ('DB_BUILD.bat', 'DB_README.md', 'system/loader.py', 'system/archive/definition_POWERBALL_v0003.sql',
                 'system/tools/sqlite3.exe', 'examples/unique_picks.sql')


class InventedTree(unittest.TestCase):
    """A temporary tree with a DB folder, and the small helpers the tests share."""

    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.tree = Path(self.temporary.name)
        self.db = self.tree / db_lists.DB_FOLDER
        self.db.mkdir()

    def put(self, *paths: str) -> None:
        """Make each file, with its folders, from the DB folder; for example put('a/b/c.d.sql')."""
        for path in paths:
            place = self.db / path
            place.parent.mkdir(parents=True, exist_ok=True)
            place.write_bytes(b'x\r\n')

    def write_list(self, name: str, text: str) -> None:
        """Write a list as project text: UTF-8, lines ending CRLF."""
        (self.db / name).write_bytes(text.replace('\n', '\r\n').encode('utf-8'))

    def project(self) -> None:
        """Put a sound project's list and its files in place."""
        self.put(*PROJECT_FILES)
        self.write_list(PROJECT, PROJECT_TEXT)

    def owner_reading(self, text: str) -> db_lists.Reading:
        """Write the owner's list and read it alone."""
        self.write_list(OWNER, text)
        return db_lists.read_list(self.db, OWNER)


class ASoundList(InventedTree):

    def test_a_folder_entry_is_everything_under_it_and_a_file_entry_is_that_one_file(self):
        self.project()
        self.put('my_notes.txt', 'system/deep/er/more.py')              # one not listed; one new under a listed folder
        reading = db_lists.read_list(self.db, PROJECT)
        self.assertEqual(reading.faults, ())
        self.assertEqual(set(reading.files), set(PROJECT_FILES) | {'DB_INSTALL_PROJECT.ini', 'system/deep/er/more.py'})
        self.assertNotIn('my_notes.txt', reading.files, 'a file no list names is in no set')

    def test_either_slash_and_one_slash_at_the_end_mean_the_same_path(self):
        self.put('a/b/c.d.sql', 'tools/x.py')
        reading = self.owner_reading('[Files]\na\\b\\c.d.sql\n[Folders]\ntools\\\n')
        self.assertEqual((reading.faults, reading.files), ((), ('a/b/c.d.sql', 'tools/x.py')))
        self.assertEqual(db_lists.entry_path('a/b/c.d.sql'), db_lists.entry_path('a\\b\\c.d.sql'))

    def test_a_database_a_cache_and_a_file_still_being_written_under_a_listed_folder_are_not_carried(self):
        self.put('tools/keep.py', 'tools/DB_POWERBALL_d1596_20261223_025612347.sqlite', 'tools/x.sqlite-wal',
                 'tools/__pycache__/keep.cpython-315.pyc', 'tools/odd.pyc', 'tools/half.sql.writing')
        reading = self.owner_reading('[Folders]\ntools\n')
        self.assertEqual((reading.faults, reading.files), ((), ('tools/keep.py',)))

    def test_comments_and_blank_lines_are_passed_over_and_sections_are_read_in_any_case(self):
        self.put('q.sql', 'tools/x.py')
        reading = self.owner_reading('; mine\n\n# also a comment\n[FILES]\nq.sql\n\n[folders]\ntools\n')
        self.assertEqual((reading.faults, reading.files), ((), ('q.sql', 'tools/x.py')))

    def test_a_file_named_twice_over_by_a_file_entry_and_its_folder_is_given_once_and_in_order(self):
        self.put('tools/b.py', 'tools/A.py', 'z.sql')
        reading = self.owner_reading('[Folders]\ntools\n[Files]\nz.sql\ntools/b.py\n')
        self.assertEqual((reading.faults, reading.files), ((), ('tools/A.py', 'tools/b.py', 'z.sql')))


class ASelectionOfNone(InventedTree):

    def test_the_owners_list_absent_empty_or_naming_an_empty_folder_is_a_selection_of_none_and_no_fault(self):
        absent = db_lists.read_list(self.db, OWNER)
        self.assertEqual((absent.present, absent.sound, absent.files), (False, True, ()))
        empty = self.owner_reading('[Folders]\n\n[Files]\n')
        self.assertEqual((empty.present, empty.sound, empty.files), (True, True, ()))
        (self.db / 'nothing_yet').mkdir()
        self.assertEqual(self.owner_reading('[Folders]\nnothing_yet\n').files, ())
        # The planted fault: a folder that is not there is not "none", it is a fault.
        self.assertFalse(self.owner_reading('[Folders]\nnot_there\n').sound)

    def test_the_projects_list_absent_is_a_fault_and_never_a_selection_of_none(self):
        reading = db_lists.read_list(self.db, PROJECT)
        self.assertEqual((reading.present, reading.files), (False, ()))
        self.assertEqual(len(reading.faults), 1)
        self.assertIn('is not in', reading.faults[0])


class ARefusedEntry(InventedTree):

    def test_each_entry_the_design_refuses_is_a_fault_that_names_its_line(self):
        self.put('good.sql')
        refused = {'a*/x.sql': 'only a file\'s own name', '?/*.sql': 'only a file\'s own name', '*.sqlite': 'database',
                   '__pycache__/x.sql': 'no backup holds', 'tools\\__PyCache__\\*.sql': 'no backup holds',
                   '__pycache__': 'no backup holds', 'C:\\x\\y.sql': 'absolute', '/x/y.sql': 'absolute',
                   '\\\\server\\share\\y.sql': 'absolute', '..\\src\\x.py': 'climbs out', 'a/../../x.py': 'climbs out',
                   '.': 'DB folder itself', 'a//b.sql': 'empty or a dot part', './a.sql': 'empty or a dot part',
                   'CON': 'keeps for a device', 'tools/nul.txt': 'keeps for a device', 'a|b.sql': 'does not allow',
                   'ends_with_dot.': 'ambiguously', 'DB_X_d1_20261223_000000000.sqlite': 'database',
                   'a/x.SQLITE-WAL': 'database', 'tools/x.pyc': 'never part of a set',
                   'DB_INSTALL_OWNER.ini': 'stays in DEV'}
        for written, words in refused.items():
            with self.subTest(entry=written):
                reading = self.owner_reading(f'[Files]\ngood.sql\n{written}\n')
                self.assertEqual(len(reading.faults), 1, reading.faults)
                self.assertIn(f'line 3, "{written}"', reading.faults[0])
                self.assertIn(words, reading.faults[0])
                self.assertEqual(reading.files, (), 'a list at fault resolves to no file at all, the sound one included')
        self.assertEqual(self.owner_reading('[Files]\ngood.sql\n').files, ('good.sql',), 'and without the fault it is sound')

    def test_a_folder_is_named_outright_and_never_inside_pythons_caches(self):
        self.put('tools/x.py', 'tools/__pycache__/notes.sql')
        for written, words in (('too*', 'only a file\'s own name'), ('tools\\__pycache__', 'no backup holds')):
            reading = self.owner_reading(f'[Folders]\n{written}\n')
            self.assertEqual((len(reading.faults), reading.files), (1, ()))
            self.assertIn(words, reading.faults[0])

    def test_pythons_cache_folder_is_passed_over_in_any_case_below_a_folder_of_either_list(self):
        self.put(*PROJECT_FILES, 'Kit/__PYCACHE__/notes.sql', 'Kit/sibling.sql', 'system/__PyCache__/theirs.sql')
        self.write_list(PROJECT, PROJECT_TEXT)
        self.write_list(OWNER, '[Folders]\nKit\n')
        project, owner = db_lists.read_both(self.tree)
        self.assertEqual((owner.files, set(project.files) - {PROJECT}), (('Kit/sibling.sql',), set(PROJECT_FILES)))

    def test_an_entry_that_is_another_again_apart_from_case_and_slashes_is_a_fault(self):
        self.put('tools/x.py')
        reading = self.owner_reading('[Files]\ntools/x.py\nTOOLS\\X.py\n')
        self.assertEqual(len(reading.faults), 1)
        self.assertIn('the entry of line 2 again', reading.faults[0])

    def test_a_line_under_no_section_and_a_section_that_is_neither_are_faults(self):
        self.put('q.sql')
        self.assertIn('under no section', self.owner_reading('q.sql\n[Files]\n').faults[0])
        reading = self.owner_reading('[Programs]\nq.sql\n')
        self.assertEqual(len(reading.faults), 2, 'the unknown section, and the entry left under no section')
        self.assertIn('this is neither', reading.faults[0])

    def test_a_named_file_or_folder_that_is_not_there_is_a_fault(self):
        self.put('here.sql')
        reading = self.owner_reading('[Files]\nhere.sql\nprize_anlysis.py\n[Folders]\nmy_tools\n')
        self.assertEqual([('no such file' in fault, 'no such folder' in fault) for fault in reading.faults],
                         [(True, False), (False, True)])
        self.assertEqual(reading.files, ())

    def test_a_folder_under_files_and_a_file_under_folders_are_faults(self):
        self.put('tools/x.py', 'q.sql')
        reading = self.owner_reading('[Files]\ntools\n[Folders]\nq.sql\n')
        self.assertEqual(len(reading.faults), 2)
        self.assertIn('is a folder', reading.faults[0])
        self.assertIn('is a file', reading.faults[1])

    def test_an_entry_through_a_link_and_a_link_inside_a_listed_folder_are_faults(self):
        self.put('real/x.py', 'tools/y.py')
        # a symbolic link, or a junction where the account may make no link
        if None in [fx.make_folder_link(self.db / place, self.db / 'real') for place in ('linked', 'tools/linked')]:
            self.skipTest('this machine makes no link to a folder')
        for text in ('[Files]\nlinked/x.py\n', '[Folders]\nlinked\n', '[Folders]\ntools\n'):
            with self.subTest(list=text):
                reading = self.owner_reading(text)
                self.assertEqual(len(reading.faults), 1, reading.faults)
                self.assertIn('link or a junction', reading.faults[0])
        self.assertEqual(self.owner_reading('[Folders]\nreal\n').files, ('real/x.py',), 'the folder itself is sound')

    def test_a_link_to_a_file_is_a_fault_named_by_itself_or_inside_a_listed_folder(self):
        self.put('real/x.py', 'tools/y.py')
        try:
            os.symlink(self.db / 'real' / 'x.py', self.db / 'tools' / 'link.py')
        except (OSError, NotImplementedError):
            self.skipTest('this machine cannot make a symbolic link to a file')
        for text in ('[Files]\ntools/link.py\n', '[Folders]\ntools\n'):
            with self.subTest(list=text):
                reading = self.owner_reading(text)
                self.assertEqual(len(reading.faults), 1, reading.faults)
                self.assertIn('"tools/link.py" is a link or a junction', reading.faults[0])

    def test_a_folder_that_cannot_be_listed_fails_the_whole_list_and_is_never_left_out_without_a_word(self):
        self.put('tools/a.py', 'tools/deep/closed/b.py', 'tools/z.py')
        whole = self.owner_reading('[Folders]\ntools\n')
        self.assertEqual(whole.files, ('tools/a.py', 'tools/deep/closed/b.py', 'tools/z.py'))
        real = os.scandir

        def closed(path='.'):
            """os.scandir, but that one nested folder may not be listed."""
            if str(path).endswith('closed'):
                raise PermissionError(13, 'Access is denied', str(path))
            return real(path)
        with mock.patch.object(os, 'scandir', closed):
            reading = db_lists.read_list(self.db, OWNER)
        self.assertEqual(reading.files, (), 'nothing of the set is given')
        self.assertIn('not everything under it can be listed (PermissionError', reading.faults[0])
        self.assertIn('line 2, "tools"', reading.faults[0])
        with mock.patch.object(db_lists.os, 'lstat', side_effect=PermissionError(13, 'Access is denied')):
            found, why = db_lists.files_of_entry(self.db, whole.entries[0])
        self.assertEqual((found, 'can be listed (PermissionError' in why), (None, True), 'a file that cannot be looked at')

    def test_only_a_list_that_is_not_there_is_absent_and_anything_else_in_its_place_is_a_fault(self):
        self.project()
        self.assertEqual(db_lists.read_list(self.db, OWNER), db_lists.Reading(OWNER, False, (), (), ()))
        for name in (OWNER, PROJECT):
            place = self.db / name
            place.unlink(missing_ok=True)
            place.mkdir()
            reading = db_lists.read_list(self.db, name)
            self.assertEqual((reading.present, reading.files, reading.sound), (True, (), False), name)
            self.assertIn('not an ordinary file', reading.faults[0])
            place.rmdir()
            self.write_list(name, '[Files]\nDB_BUILD.bat\n')
            with mock.patch.object(db_lists.os, 'lstat', side_effect=PermissionError(13, 'Access is denied')):
                reading = db_lists.read_list(self.db, name)
            self.assertIn('it cannot be looked at', reading.faults[0], name)
            with mock.patch.object(file_form, 'is_link', return_value=True):
                self.assertIn('a link or a junction', db_lists.read_list(self.db, name).faults[0], name)

    def test_a_list_that_is_not_utf8_text_or_holds_a_nul_is_a_fault(self):
        (self.db / OWNER).write_bytes(b'[Files]\r\n\xff\xfe.sql\r\n')
        self.assertIn('cannot be read as UTF-8', db_lists.read_list(self.db, OWNER).faults[0])
        (self.db / OWNER).write_bytes(b'[Files]\r\na\x00.sql\r\n')
        self.assertIn('NUL', db_lists.read_list(self.db, OWNER).faults[0])

    def test_the_projects_list_may_not_begin_with_the_signature_and_the_owners_own_file_may(self):
        self.put('q.sql')
        signed = b'\xef\xbb\xbf[Files]\r\nq.sql\r\n'
        (self.db / OWNER).write_bytes(signed)
        self.assertEqual(db_lists.read_list(self.db, OWNER).files, ('q.sql',))
        (self.db / PROJECT).write_bytes(signed)
        self.assertIn('signature', db_lists.read_list(self.db, PROJECT).faults[0])

    def test_every_fault_says_what_to_do(self):
        self.project()
        self.put('system/x.py')
        self.write_list(OWNER, 'loose.sql\n[Files]\nno_folder/*.sql\nnot_there.py\nsystem/x.py\n')
        project, owner = db_lists.read_both(self.tree)
        self.assertEqual(len(owner.faults), 4)
        for fault in owner.faults + db_lists.read_list(self.tree / 'no_such_DB', PROJECT).faults:
            self.assertTrue(fault.endswith(db_lists.WHAT_TO_DO), fault)


class APattern(InventedTree):
    """exchange/Claude_R064_Short_Design_v0_2_20261230.md, part B (RAT-201). How a name fits a pattern is held by the
    table of test_research_backup_exclude.py."""

    def test_it_names_the_files_of_its_own_folder_that_fit_it_and_never_what_no_list_carries(self):
        self.put('kit/One.SQL', 'kit/two.sql', 'kit/three.txt', 'kit/deeper/four.sql', 'kit/DB_X.sqlite', 'kit/DB_X.sqlite-wal',
                 'kit/half.sql.writing', 'kit/__pycache__/x.pyc', 'kit/a_folder.sql/inside.txt', 'top.sql')
        for text, files in (('kit\\*.sql', ('kit/One.SQL', 'kit/two.sql')), ('kit/*', ('kit/One.SQL', 'kit/three.txt', 'kit/two.sql')),
                            ('kit/t??.sql', ('kit/two.sql',)), ('*', ('top.sql',)), ('*.sql', ('top.sql',))):
            with self.subTest(pattern=text):
                reading = self.owner_reading(f'[Files]\n{text}\n')
                self.assertEqual((reading.faults, reading.files, reading.warnings), ((), files, ()), 'his own list among them')
        reading = self.owner_reading('[Files]\nkit/*.sql\nkit/two.sql\n[Folders]\nkit\n')
        self.assertEqual((reading.faults, reading.files.count('kit/two.sql')), ((), 1), 'named three times over, given once')

    def test_one_that_finds_nothing_is_a_warning_and_one_whose_folder_is_missing_or_cannot_be_listed_is_a_fault(self):
        self.put('kit/one.txt', 'top.sql')
        reading = self.owner_reading('[Files]\ntop.sql\nkit/*.sql\nkit/*.sqlite*\n')
        self.assertEqual((reading.faults, reading.files), ((), ('top.sql',)))
        self.assertEqual(reading.warnings, tuple(f'{OWNER}, line {line}, "{pattern}": no file fits it now, so it sends nothing'
                                                 for line, pattern in ((3, 'kit/*.sql'), (4, 'kit/*.sqlite*'))))
        reading = self.owner_reading('[Files]\ntop.sql\ngone/*.sql\nkit/one.txt/*.sql\n')
        self.assertEqual(([words in fault for words, fault in zip(('no folder "gone"', 'no folder "kit/one.txt"'),
                                                                  reading.faults)], reading.files), ([True, True], ()))
        self.write_list(OWNER, '[Files]\nkit/*.txt\n')
        for what in ('listdir', 'lstat'):
            real = getattr(os, what)

            def closed(path, *more, **options):
                """The kit folder, or what lies in it, may not be looked at."""
                if 'kit' in Path(path).parts:
                    raise PermissionError(13, 'Access is denied', str(path))
                return real(path, *more, **options)
            with mock.patch.object(db_lists.os, what, closed), mock.patch.object(file_form, 'is_link', return_value=False):
                reading = db_lists.read_list(self.db, OWNER)
            self.assertEqual((reading.files, 'cannot be listed whole (PermissionError' in reading.faults[0]), ((), True), what)

    def test_a_link_on_the_way_or_among_the_files_that_fit_is_a_fault(self):
        self.put('real/x.sql', 'kit/y.sql')
        if None in [fx.make_folder_link(self.db / place, self.db / 'real') for place in ('linked', 'kit/z.sql')]:
            self.skipTest('this machine makes no link to a folder')
        for text in ('linked/*.sql', 'kit/*.sql'):
            reading = self.owner_reading(f'[Files]\n{text}\n')
            self.assertEqual((len(reading.faults), 'link or a junction' in reading.faults[0]), (1, True), text)
        self.assertEqual(self.owner_reading('[Files]\nkit/y*.sql\n').files, ('kit/y.sql',), 'a link that does not fit is no matter')

    def test_his_passes_over_whatever_the_projects_list_covers_by_name_folder_or_pattern_and_says_how_many(self):
        self.put(*PROJECT_FILES, 'system/mine.py', 'mine.bat', 'kit/theirs_1.sql', 'kit/theirs_2.sql', 'kit/mine.sql')
        self.write_list(PROJECT, PROJECT_TEXT + 'kit/theirs_*.sql\n')
        self.write_list(OWNER, '[Files]\n*.bat\nsystem/*.py\nkit/*.sql\n')
        project, owner = db_lists.read_both(self.tree)
        self.assertEqual((project.faults, owner.faults, owner.files), ((), (), ('kit/mine.sql', 'mine.bat')))
        self.assertTrue({'kit/theirs_1.sql', 'kit/theirs_2.sql'} <= set(project.files))
        self.assertEqual([warning.split(': ')[1] for warning in owner.warnings],
                         [f'{number} file(s) that fit it are the project\'s own, and are passed over' for number in (1, 2, 2)])

    def test_an_outright_entry_of_his_that_a_pattern_of_the_projects_fits_is_still_an_overlap(self):
        self.put(*PROJECT_FILES, 'kit/theirs_1.sql', 'kit/theirs_folder.sql/x.txt')
        self.write_list(PROJECT, PROJECT_TEXT + 'kit/theirs_*.sql\n')
        for text, overlaps in (('[Files]\nKIT/Theirs_1.sql\n', True), ('[Files]\nkit/theirs_not_there.sql\n', True),
                               ('[Folders]\nkit\n', True), ('[Folders]\nkit/theirs_folder.sql\n', False)):
            with self.subTest(list=text):
                self.write_list(OWNER, text)
                _, owner = db_lists.read_both(self.tree)
                self.assertEqual(any('one path cannot be on both lists' in fault for fault in owner.faults), overlaps, owner)

    def test_the_projects_own_list_names_every_file_outright(self):
        text = (REPOSITORY_ROOT / 'DB' / PROJECT).read_bytes().decode('utf-8')
        entries, faults = db_lists.parse_list(text, PROJECT)
        self.assertEqual((faults, [entry.written for entry in entries if entry.is_pattern]), ([], []))


class TheTwoListsApart(InventedTree):

    def test_an_entry_of_his_that_is_lies_inside_or_holds_one_of_the_projects_is_a_fault_of_his_list(self):
        self.project()
        self.put('system/mine.py', 'examples/mine.sql', 'mine/ok.sql')
        overlapping = {'[Files]\nDB_README.md\n': 'DB_README.md', '[Files]\ndb_build.BAT\n': 'DB_BUILD.bat',
                       '[Files]\nsystem/mine.py\n': 'system', '[Folders]\nEXAMPLES\n': 'examples',
                       '[Folders]\nsystem/tools\n': 'system'}
        for text, theirs in overlapping.items():
            with self.subTest(list=text):
                self.write_list(OWNER, text)
                project, owner = db_lists.read_both(self.tree)
                self.assertEqual(project.faults, ())
                overlaps = [fault for fault in owner.faults if f'"{theirs}" of the project\'s list' in fault]
                self.assertEqual(len(overlaps), 1, owner.faults)
                # Names are compared without regard to case, as Windows does. Where the disk itself tells the two
                # cases apart (the cloud's Linux), an entry in another case is also "not there": one more fault.
                same_case = theirs in text or theirs == 'system'
                self.assertEqual(len(owner.faults), 1 if same_case else len(owner.faults), owner.faults)
                self.assertEqual(owner.files, ())
        self.write_list(OWNER, '[Folders]\nmine\n')
        project, owner = db_lists.read_both(self.tree)
        self.assertEqual((owner.faults, owner.files), ((), ('mine/ok.sql',)), 'and a path of his own is sound')
        self.assertFalse(set(owner.files) & set(project.files))

    def test_his_folder_that_holds_a_file_of_the_projects_is_an_overlap(self):
        self.put(*PROJECT_FILES, 'shared/theirs.sql', 'shared/mine.sql')
        self.write_list(PROJECT, PROJECT_TEXT + 'shared/theirs.sql\n')
        self.write_list(OWNER, '[Folders]\nshared\n')
        project, owner = db_lists.read_both(self.tree)
        self.assertEqual(([path for path in project.files if path.startswith('shared')], project.faults),
                         (['shared/theirs.sql'], ()))
        self.assertIn('lies inside or holds', owner.faults[0])

    def test_an_overlap_does_not_hide_a_fault_of_the_projects_own_list(self):
        self.put(*PROJECT_FILES, 'q.sql')
        self.write_list(PROJECT, PROJECT_TEXT + 'q.sql\nnot_there.bat\n')
        self.write_list(OWNER, '[Files]\nq.sql\n')
        project, owner = db_lists.read_both(self.tree)
        self.assertEqual(len(project.faults), 1)
        self.assertIn('no such file', project.faults[0])
        self.assertEqual(len(owner.faults), 1, 'the overlap is still found among the entries that could be read')


    def test_the_projects_list_must_cover_itself_and_the_place_of_its_approval_and_the_owners_need_not(self):
        self.assertEqual(db_lists.ALWAYS_THE_PROJECTS, (PROJECT, DB_FLAG))
        self.put(*PROJECT_FILES)
        self.write_list(PROJECT, PROJECT_TEXT)
        self.assertFalse((self.db / DB_FLAG).exists(), 'before the first approval there is no flag, and that is no fault')
        self.assertEqual(db_lists.read_list(self.db, PROJECT).faults, ())
        for text, lacking in ((PROJECT_TEXT.replace(f'{PROJECT}\n', ''), [PROJECT]),
                              (PROJECT_TEXT.replace('[Folders]\nsystem\n', '[Folders]\n'), [DB_FLAG]),
                              ('[Files]\nDB_BUILD.bat\n', [PROJECT, DB_FLAG])):
            self.write_list(PROJECT, text)
            reading = db_lists.read_list(self.db, PROJECT)
            self.assertEqual(reading.files, ())
            self.assertEqual([path for path in (PROJECT, DB_FLAG) if any(
                f'it does not name "{path}"' in fault for fault in reading.faults)], lacking, text)
            self.assertEqual(len(reading.faults), len(lacking))
        self.put('q.sql')
        self.write_list(OWNER, '[Files]\nq.sql\n')
        self.assertEqual(db_lists.read_list(self.db, OWNER).faults, ())

    def test_two_files_whose_names_differ_only_in_case_are_a_fault_and_one_file_named_twice_is_not(self):
        self.put('kit/one.sql')
        self.write_list(OWNER, '[Folders]\nkit\n[Files]\nkit/one.sql\n')
        self.assertEqual(db_lists.read_list(self.db, OWNER).files, ('kit/one.sql',))
        self.put('kit/ONE.sql')
        if len(list((self.db / 'kit').iterdir())) == 1:
            self.skipTest('this disk does not tell the two names apart, so there can be no two')
        self.write_list(OWNER, '[Folders]\nkit\n')
        reading = db_lists.read_list(self.db, OWNER)
        self.assertEqual((len(reading.faults), reading.files), (1, ()))
        self.assertIn('Windows cannot hold two names that differ only in case', reading.faults[0])


class TheReadersOwnForm(unittest.TestCase):

    def test_the_reader_and_these_tests_pass_the_file_form_check_and_the_reader_writes_nothing(self):
        paths = ['infrastructure/deploy/db_lists.py', 'tests/test_research_db_lists.py']
        faults = file_form.faults_of_files(REPOSITORY_ROOT, paths)
        self.assertEqual(faults, [], '\n' + file_form.describe(faults))
        source = (REPOSITORY_ROOT / 'infrastructure' / 'deploy' / 'db_lists.py').read_bytes().decode('utf-8')
        self.assertEqual(file_form.writes_without_a_named_line_ending(source), [])
        self.assertNotIn('write', source.replace('written', '').replace('being writ', ''),
                         'the reader changes nothing on disk')


if __name__ == '__main__':
    unittest.main()
