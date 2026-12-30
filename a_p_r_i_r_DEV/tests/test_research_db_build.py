"""Tests of DB_BUILD (R-052): the project's database software of a tree, whether it fits, the writer, and the build.

Invented trees are worked by the real research job (no updater), given a copy of the project's DB folder, and built
from. The tests hold the rules of doc/Predictive_Randomness_R052_Model_And_Loader_Design_v0_8.md (RAT-193) section
7.1, 7.2 and 7.3 and of the Delivery design's sections 4 and 7: a build makes a new file and never touches another;
a build that fails leaves no database and a report of its own; each game of BOTH has its own outcome; the software
that built a database is recorded, and in a QA or a PROD it must be the set that was installed; the owner's own
files are never looked at; nothing outside the DB folder is changed.

Which of the project's own modules it uses
    db_build, db_software, db_fit, db_writer, db_rows, db_checks, db_dictionary, command_times (DB/system/)   the code
                                          under test
    infrastructure.shared.installed_record, research.research_job, research.science_identity   a QA tree's record; where files lie
    infrastructure.shared.tree_lock                    the tree's lock, taken by a test to show a build refused
    reporting.method_table, reporting.fair_laws    replaced in a test by code that answers otherwise
    file_form (deploy/)                   the project's checker of a file's form
    research_fixtures (tests/)            invented trees and the real job run in them
    test_research_db_definitions (tests/) the definition's text

What uses it
    The project's test suite.
"""
import contextlib
import csv
import dataclasses
import hashlib
import io
import json
import re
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
import db_checks                                            # noqa: E402
import db_dictionary                                        # noqa: E402
import db_fit                                               # noqa: E402
import db_report_fields as fields                           # noqa: E402
import db_rows                                              # noqa: E402
import db_software                                          # noqa: E402
from infrastructure.shared import command_times, db_record  # noqa: E402
import db_writer                                            # noqa: E402
import file_form                                            # noqa: E402
import research_fixtures as fx                              # noqa: E402
from infrastructure.shared import installed_record  # noqa: E402
from infrastructure.shared.tree_lock import tree_lock  # noqa: E402
from reporting import fair_laws, method_table               # noqa: E402
from research import research_job, science_identity  # noqa: E402
from research.windows_text import text_bytes                # noqa: E402
from test_research_db_definitions import GAMES, definition_text       # noqa: E402

GAME, OTHER = 'POWERBALL', 'OZLOTTO'
LAST = {GAME: fx.LAST_AT_START, OTHER: 1482}
REPO_DB = REPOSITORY_ROOT / 'DB'
RELEASE, DB_RELEASE = 'RELEASE_TEST_20261224_090000', 'RELEASE_TEST_20261224_100000'
NO_SHA = '0' * 64
# The files of this part of the build, for the test of their form.
NEW_FILES = ('DB/DB_BUILD.bat', 'DB/DB_BUILD_AND_RUN_AV.bat', 'DB/DB_INSTALL_PROJECT.ini', 'DB/system/db_build.py', 'DB/system/db_fit.py',
             'DB/system/db_software.py', 'DB/system/db_writer.py', 'DB/system/db_rows.py',
             'infrastructure/shared/command_times.py', 'tests/test_research_db_build.py')


def copy_db(tree: Path) -> None:
    """Give a tree the project's DB folder as it stands in the repository, without anything a build made."""
    shutil.copytree(REPO_DB, tree / 'DB', ignore=shutil.ignore_patterns('__pycache__', '*.sqlite', '*.txt.tmp',
                                                                        '*' + db_build.REPORT_ENDING))


def worked_tree(case, role: str = 'DEV', games=GAMES, name: str = 'tree') -> Path:
    """A tree with two toy methods whose research job has finished for the games, and the DB folder."""
    tree = fx.make_tree(case.root / name, role=role)
    for game in games:
        fx.write_results(tree, game, LAST[game], version=2)
    fx.add_toy_variant(tree, 'E_901', 'TOY_A_V1', minimum=3, behaviour={})
    fx.add_toy_variant(tree, 'E_901', 'TOY_B_V1', minimum=4, behaviour={'reverse': True})
    fx.set_in_place(tree, 'E_901', 'TOY_A_V1', LAST[GAME] - 4, GAME)
    code, said = fx.run_job(tree, games=games)
    case.assertEqual(code, 0, said[-4:])
    copy_db(tree)
    return tree


def build(tree: Path, *words) -> tuple:
    """Run the build in a tree as its launcher would, the Python running taken for the tree's own. Returns (the
    exit code, what it printed)."""
    printed = io.StringIO()
    with mock.patch.object(sys, 'prefix', str(tree / '.venv')), contextlib.redirect_stdout(printed):
        code = db_build.main(list(words), tree)
    return code, printed.getvalue()


def flowed(text: str) -> str:
    """A report's text with its wrapped lines joined: every run of spaces and line ends as one space."""
    return ' '.join(text.split())


def made(tree: Path) -> dict:
    """What builds have left in a tree's DB folder, by kind: {'databases': [...], 'reports': [...], 'failed':
    [...], 'working': [...]}, each a sorted list of names."""
    names = sorted(path.name for path in (tree / 'DB').iterdir() if path.is_file())
    reports = [name for name in names if name.endswith(db_build.REPORT_ENDING)]
    return {'databases': [name for name in names if name.endswith('.sqlite') and '_BUILDING_' not in name],
            'reports': [name for name in reports if '_FAILED_' not in name],
            'failed': [name for name in reports if '_FAILED_' in name],
            'working': [name for name in names if '_BUILDING_' in name]}


def opened(case, path: Path):
    """A database file opened read-only."""
    database = sqlite3.connect(f'{path.as_uri()}?mode=ro', uri=True)
    case.addCleanup(database.close)
    return database


def outside_db(tree: Path) -> dict:
    """Every file of a tree outside its DB folder, with its bytes."""
    return {name: data for name, data in fx.files_under(tree, folder='.', leave_out=()).items()
            if not name.startswith('DB/')}


def give_installed_records(tree: Path) -> None:
    """Give a QA or a PROD tree the two records an installer would have written: of its software, and of DB."""
    with fx.ImportPath(tree):
        installed_record.write_record(tree, installed_record.record_of(
            tree, RELEASE, NO_SHA, installed_record.methods_now(tree)))
    write_db_record(tree, db_software.in_dev(tree, REPOSITORY_ROOT))


def write_db_record(tree: Path, software, change=None) -> None:
    """Write DB's own installed record for a set of files as they stand; change is called with the record."""
    record = {'format': db_record.RECORD_FORM,
              'project': {'release': {'name': DB_RELEASE, 'time': '2026-12-24 10:00'},
                          'copied_from_backup': '', 'fingerprint': software.fingerprint,
                          'files': {path: db_software.sha256_of(tree / 'DB' / path) for path in software.files}},
              'owner': {'release': {'name': DB_RELEASE, 'time': '2026-12-24 10:00'}, 'copied_from_backup': '',
                        'files': {}}}
    if change is not None:
        change(record)
    path = tree / db_software.RECORD
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text_bytes(json.dumps(record, indent=1) + '\n'))


class OnlyWhatIsNeeded(fx.JobCase):
    """--if-needed, as Run_Research.bat gives it: a game is built only if its newest database no longer matches the tree."""

    def test_a_quiet_job_builds_nothing_and_a_new_draw_builds_its_game_alone(self):
        tree = worked_tree(self)
        self.assertEqual(build(tree, 'BOTH', db_build.IF_NEEDED)[0], 0, 'there was none, so both are built')
        first = made(tree)['databases']
        self.assertEqual(len(first), 2)
        self.assertEqual(fx.run_job(tree, games=GAMES)[0], 0)       # nothing new: no draw, no method, no report
        code, said = build(tree, 'both', '--IF-NEEDED')
        self.assertEqual((code, made(tree)['databases']), (0, first), said)
        for name in first:
            self.assertIn(f'no new database is needed: {name} matches this tree in all five comparisons', said)
        self.assertNotIn('START', said)
        fx.write_results(tree, OTHER, LAST[OTHER] + 1, version=3)
        self.assertEqual(fx.run_job(tree, games=GAMES)[0], 0)
        code, said = build(tree, 'BOTH', db_build.IF_NEEDED)
        new = [name for name in made(tree)['databases'] if name not in first]
        self.assertEqual((code, len(new), new[0].startswith(f'DB_{OTHER}_d{LAST[OTHER] + 1}_')), (0, 1, True), said)
        self.assertIn(f'{GAME}: no new database is needed', said)
        self.assertEqual(build(tree, GAME)[0], 0)
        self.assertEqual(len(made(tree)['databases']), 4, 'without the word it builds, as ever')

    def test_a_doubt_means_a_new_database(self):
        """A newest database that cannot be read, or a comparison that cannot be made, is never taken for a match."""
        tree = worked_tree(self, games=(GAME,))
        self.assertEqual(build(tree, GAME)[0], 0)
        settings = db_build.enter_tree(tree)
        self.assertIsNotNone(db_build.newest_that_matches(settings, GAME))
        self.assertIsNone(db_build.newest_that_matches(settings, OTHER))
        import db_status
        for word in (db_status.DIFFERS, db_status.NOT_CHECKED, db_status.NOT_LOADED):
            with mock.patch.object(db_status, 'compare', return_value=[('a', db_status.MATCHES, None), ('b', word, None)]):
                self.assertIsNone(db_build.newest_that_matches(settings, GAME), word)
        (tree / 'DB' / f'DB_{GAME}_d{LAST[GAME]}_20991231_000000000.sqlite').write_bytes(b'not a database')
        self.assertIsNone(db_build.newest_that_matches(settings, GAME))


class TheDatabaseSoftwareOfATree(fx.JobCase):
    """Which files are the project's, their fingerprint, and a QA's or a PROD's set against its record."""

    def setUp(self):
        super().setUp()
        self.made = fx.make_tree(self.root / 'tree')
        copy_db(self.made)

    def test_devs_software_is_what_its_list_names_and_its_fingerprint_follows_every_byte_of_those_files_only(self):
        first = db_software.in_dev(self.made, REPOSITORY_ROOT)
        self.assertIsNone(first.release)
        self.assertIn('DB_BUILD.bat', first.files)
        self.assertIn('DB_INSTALL_PROJECT.ini', first.files, 'the list itself is among its files')
        self.assertIn('system/definition_POWERBALL.sql', first.files)
        db = self.made / 'DB'
        (db / 'my_query.sql').write_text('SELECT 1;\n', encoding='utf-8')
        (db / 'DB_POWERBALL_d1_20260101_000000000.sqlite').write_bytes(b'not a database')
        (db / 'system' / 'in_progress.sqlite').write_bytes(b'x')
        (db / 'DB_INSTALL_OWNER.ini').write_text('[Files]\nno_such_file.sql\n', encoding='utf-8')
        (db / 'system' / 'I_AM_INSTALLABLE').write_text('approved\n', encoding='utf-8')
        self.assertEqual(db_software.in_dev(self.made, REPOSITORY_ROOT), first,
                         'his files, his list (even at fault), a database and the approval flag are no part of it')
        with open(db / 'system' / 'db_checks.py', 'ab') as file:
            file.write(b'#\r\n')
        changed = db_software.in_dev(self.made, REPOSITORY_ROOT)
        self.assertEqual(changed.files, first.files)
        self.assertNotEqual(changed.fingerprint, first.fingerprint, 'a byte of a project file changed')
        (db / 'system' / 'archive').mkdir()
        (db / 'system' / 'archive' / 'definition_POWERBALL_v0003.sql').write_bytes(b'-- old\r\n')
        more = db_software.in_dev(self.made, REPOSITORY_ROOT)
        self.assertEqual(len(more.files), len(first.files) + 1, 'a new file in a listed folder is in the set')
        self.assertNotEqual(more.fingerprint, changed.fingerprint)

    def test_in_dev_a_list_at_fault_or_missing_refuses_and_so_does_devs_reader_missing(self):
        listed = self.made / 'DB' / 'DB_INSTALL_PROJECT.ini'
        with open(listed, 'ab') as file:
            file.write(b'NO_SUCH_FILE.bat\r\n')
        with self.assertRaises(db_software.SoftwareRefused) as refused:
            db_software.in_dev(self.made, REPOSITORY_ROOT)
        self.assertIn('NO_SUCH_FILE.bat', str(refused.exception))
        listed.unlink()
        with self.assertRaises(db_software.SoftwareRefused) as refused:
            db_software.in_dev(self.made, REPOSITORY_ROOT)
        self.assertIn('the list is not in', str(refused.exception))
        with self.assertRaises(db_software.SoftwareRefused) as refused:
            db_software.in_dev(self.made, self.made)
        self.assertIn('db_lists.py', str(refused.exception))

    def test_a_qa_trees_set_is_the_recorded_one_checked_whole_for_its_membership_and_its_bytes(self):
        software = db_software.in_dev(self.made, REPOSITORY_ROOT)
        write_db_record(self.made, software)
        found = db_software.of_tree(self.made, 'QA', REPOSITORY_ROOT)
        self.assertEqual((found.fingerprint, found.release, found.files),
                         (software.fingerprint, DB_RELEASE, software.files))
        db = self.made / 'DB'
        (db / 'my_query.sql').write_text('SELECT 1;\n', encoding='utf-8')
        (db / 'system' / 'not_recorded.py').write_text('# his\n', encoding='utf-8')
        self.assertEqual(db_software.installed(self.made), found, 'a file the record does not name is not looked at')
        original = (db / 'system' / 'db_rows.py').read_bytes()
        (db / 'system' / 'db_rows.py').write_bytes(original + b'#\r\n')
        with self.assertRaises(db_software.SoftwareRefused) as refused:
            db_software.installed(self.made)
        self.assertIn('system/db_rows.py is not the file that was installed', str(refused.exception))
        self.assertIn('Install a release that carries DB', str(refused.exception))
        (db / 'system' / 'db_rows.py').write_bytes(original)
        (db / 'DB_BUILD.bat').unlink()
        with self.assertRaises(db_software.SoftwareRefused) as refused:
            db_software.installed(self.made)
        self.assertIn('DB_BUILD.bat is missing', str(refused.exception))

    def test_a_record_missing_unreadable_of_another_form_with_no_set_or_a_wrong_fingerprint_refuses(self):
        software = db_software.in_dev(self.made, REPOSITORY_ROOT)
        for words, change in (
                ('no release has brought the database software', lambda record: record.update(project=None)),
                ('not a record of the form', lambda record: record.update(format='INSTALLED-1')),
                ('its section "project": it does not hold exactly', lambda record: record['project'].pop('fingerprint')),
                ('names no file of the database software', lambda record: record['project'].update(files={})),
                ('"x.py" has no SHA-256', lambda record: record['project']['files'].update({'x.py': 'abc'})),
                ('its section "owner"', lambda record: record.update(owner=None)),
                ('the record\'s fingerprint is not that of the files it names',
                 lambda record: record['project'].update(fingerprint=NO_SHA))):
            write_db_record(self.made, software, change)
            with self.subTest(words=words), self.assertRaises(db_software.SoftwareRefused) as refused:
                db_software.installed(self.made)
            self.assertIn(words, str(refused.exception))
        (self.made / db_software.RECORD).write_bytes(b'{ not json')
        with self.assertRaises(db_software.SoftwareRefused) as refused:
            db_software.installed(self.made)
        self.assertIn('cannot be read', str(refused.exception))
        (self.made / db_software.RECORD).unlink()
        with self.assertRaises(db_software.SoftwareRefused) as refused:
            db_software.installed(self.made)
        self.assertIn('has no record of installed database software', str(refused.exception))

    def test_the_flag_is_in_the_installed_set_and_out_of_its_fingerprint(self):
        (self.made / 'DB' / 'system' / 'I_AM_INSTALLABLE').write_bytes(b'approved\r\n')
        software = db_software.in_dev(self.made, REPOSITORY_ROOT)
        self.assertNotIn(db_software.FLAG, software.files)

        def with_flag(record):
            record['project']['files'][db_software.FLAG] = db_software.sha256_of(
                self.made / 'DB' / db_software.FLAG)
        write_db_record(self.made, software, with_flag)
        self.assertEqual(db_software.installed(self.made).fingerprint, software.fingerprint)
        (self.made / 'DB' / 'system' / 'I_AM_INSTALLABLE').write_bytes(b'altered\r\n')
        with self.assertRaises(db_software.SoftwareRefused) as refused:
            db_software.installed(self.made)
        self.assertIn('system/I_AM_INSTALLABLE is not the file that was installed', str(refused.exception))


class WhetherTheSoftwareFits(unittest.TestCase):
    """The reports' columns against the definition, and the reviewed functions against known answers."""

    def database(self, game: str):
        database = sqlite3.connect(':memory:')
        self.addCleanup(database.close)
        database.executescript(definition_text(game))
        return database

    def test_the_software_as_it_stands_fits_both_games(self):
        for game in GAMES:
            self.assertEqual(db_fit.faults(self.database(game), game), [], game)

    def test_a_column_the_definition_lacks_one_no_longer_given_and_one_of_another_type_are_each_named(self):
        database = self.database(GAME)
        real = fields.report_columns

        def fewer(laws, kind):
            return [column for column in real(laws, kind) if column.name != 'first_scored']

        def more(laws, kind):
            columns = real(laws, kind)
            return columns + [dataclasses.replace(columns[-1], name='a_new_column')] if kind == fields.TRACKS else columns
        with mock.patch.object(fields, 'report_columns', fewer):
            found = db_fit.faults(database, GAME)
        self.assertEqual(len(found), 3, found)       # the track table's, the method table's, and the remedy
        self.assertIn('the definition has fields the reporting part\'s columns no longer give', found[0])
        self.assertIn('trk_first_scored', found[0])
        self.assertEqual(found[-1], db_fit.REMEDY)
        with mock.patch.object(fields, 'report_columns', more):
            found = db_fit.column_faults(database, GAME)
        self.assertEqual(len(found), 1, found)
        self.assertIn('the reporting part gives columns whose fields the definition lacks (1: trk_a_new_column)',
                      found[0])
        database.execute('ALTER TABLE hit_rate DROP COLUMN hit_low_n')
        database.execute('ALTER TABLE hit_rate ADD COLUMN hit_low_n TEXT')
        found = db_fit.column_faults(database, GAME)
        self.assertEqual(len(found), 1, found)
        self.assertIn('hit_rate: fields whose type is not the one their column has now (1: hit_low_n)', found[0])

    def test_columns_the_rule_itself_refuses_are_a_misfit_and_not_a_crash(self):
        def twice(laws, kind):
            columns = fair = db_fit.fields.ranking_reports.column_definitions(laws)
            return columns + fair[:1]
        with mock.patch.object(fields, 'report_columns', twice):
            found = db_fit.column_faults(self.database(GAME), GAME)
        self.assertEqual(len(found), 1, found)
        self.assertIn('could not be read by the database\'s rule', found[0])

    def test_a_reviewed_function_that_answers_otherwise_or_in_another_shape_or_fails_is_named(self):
        self.assertEqual(db_fit.function_faults(GAME), [])
        real = method_table.barrel_draw

        def another_answer(*arguments):
            item = real(*arguments)
            return method_table.BarrelDraw(item.rank_total + 1, item.rank_variance, item.place_total, item.gains,
                                           item.difference)
        with mock.patch.object(method_table, 'barrel_draw', another_answer):
            found = db_fit.function_faults(GAME)
        self.assertEqual(len(found), 1, found)
        self.assertIn('the total of the mid-ranks drawn (it gave 11/2; the known answer is 9/2)', found[0])
        with mock.patch.object(method_table, 'barrel_draw', lambda *arguments: {'rank_total': 4.5}):
            found = db_fit.function_faults(GAME)
        self.assertIn('the reviewed code for the method figures failed, or answers in another shape', found[0])
        with mock.patch.object(fair_laws, 'laws_of_game', side_effect=KeyError('no such game')):
            found = db_fit.function_faults(GAME)
        self.assertIn('the reviewed code for the fair laws failed', found[0])

    def test_the_known_answers_are_the_games_own_rules(self):
        known = {what: answer for what, answer, _ in db_fit.law_trials(GAME)}
        self.assertEqual(str(known['the chance of division 1']), '1/134490400')
        self.assertEqual(str(known['luck\'s main hits a draw']), '7/5')
        known = {what: answer for what, answer, _ in db_fit.law_trials(OTHER)}
        self.assertEqual(str(known['the chance of division 1']), '1/62891499')
        self.assertEqual(str(db_fit.hypergeometric(35, 7, 7)), '1/6724520')


class TheWriter(fx.JobCase):
    """The new file, its rows, what the build made, SQLite's own checks, and the finish."""

    def new(self, name: str = 'DB_POWERBALL_BUILDING_x.sqlite'):
        database = db_writer.open_new(self.root / name, definition_text(GAME))
        self.addCleanup(database.close)
        return database

    def test_a_new_file_is_never_made_over_another_and_loads_with_the_owners_settings(self):
        path = self.root / 'DB_POWERBALL_BUILDING_x.sqlite'
        path.write_bytes(b'his')
        with self.assertRaises(FileExistsError):
            db_writer.open_new(path, definition_text(GAME))
        self.assertEqual(path.read_bytes(), b'his')
        database = self.new('new.sqlite')
        self.assertEqual(db_writer.settings_of(database), {'foreign_keys': 1, 'recursive_triggers': 1,
                                                           'journal_mode': 'off', 'synchronous': 0})
        self.assertEqual(database.execute('PRAGMA application_id').fetchone()[0], db_writer.APPLICATION_ID)
        self.assertEqual(db_writer.APPLICATION_ID.to_bytes(4, 'big'), b'R052')
        with self.assertRaises(sqlite3.OperationalError, msg='a double-quoted string is read as a name, and refused'):
            database.execute('SELECT "no such thing"')
        ordinary = sqlite3.connect(':memory:')
        self.addCleanup(ordinary.close)
        self.assertEqual(ordinary.execute('SELECT "no such thing"').fetchone()[0], 'no such thing',
                         'SQLite by itself would have taken it for text')

    def test_a_definition_sqlite_refuses_fails_the_build_in_plain_words(self):
        with self.assertRaises(db_writer.BuildFailed) as failed:
            db_writer.open_new(self.root / 'bad.sqlite', 'CREATE TABLE a (b INTEGER) STRICT; CREATE TABLE a (c TEXT);')
        self.assertIn('the definition could not be made into a database', str(failed.exception))

    def test_a_row_is_written_whole_or_refused_and_nothing_of_it_is_dropped_silently(self):
        database = self.new()
        self.assertEqual(db_writer.insert_rows(database, 'draw', []), 0)
        self.assertEqual(db_writer.insert_rows(database, 'draw', [{'drw_number': 1144, 'drw_has_drawn_results': 1},
                                                                  {'drw_number': 1145, 'drw_has_drawn_results': 0}]), 2)
        for rows, table, words in (
                ([{'drw_number': 1146, 'drw_has_drawn_results': 1, 'drw_date': '2026'}], 'draw',
                 'a value for a field the table lacks (drw_date)'),
                ([{'drw_number': 1146}], 'draw', 'SQLite refused a row'),
                ([{'drw_number': 'eleven', 'drw_has_drawn_results': 1}], 'draw', 'SQLite refused a row'),
                ([{'dnm_drw_number': 9999, 'dnm_role': 'MAIN', 'dnm_drawn_order': 1, 'dnm_is_supplementary': 0,
                  'dnm_is_powerball': 0, 'dnm_bar_id': 'MAIN', 'dnm_number': 3}], 'drawn_number',
                 'SQLite refused a row: "FOREIGN KEY constraint failed"'),
                ([{'a': 1}], 'no_such_table', 'a table the definition lacks')):
            with self.subTest(words=words, rows=rows), self.assertRaises(db_writer.BuildFailed) as failed:
                db_writer.insert_rows(database, table, rows)
            self.assertIn(words, str(failed.exception))
        self.assertEqual(database.execute('SELECT count(*) FROM draw').fetchone()[0], 2)

    def test_what_the_build_made_is_every_table_and_view_and_every_field_from_the_one_source(self):
        database = self.new()
        source = (REPO_DB / 'system' / 'dictionary_POWERBALL.txt').read_bytes().decode('utf-8')
        dictionary = db_dictionary.read_dictionary(source)
        db_writer.describe(database, dictionary)
        kinds = dict(database.execute('SELECT sob_type, count(*) FROM supplied_object GROUP BY sob_type'))
        self.assertEqual(kinds, {'table': 38, 'view': 17})
        self.assertEqual(database.execute('SELECT count(*) FROM dictionary').fetchone()[0], 1231)
        self.assertEqual(database.execute(
            "SELECT sob_acronym, sob_description FROM supplied_object WHERE sob_name = 'draw'").fetchone(),
            dictionary.objects['draw'])
        self.assertEqual(database.execute(
            "SELECT dic_position, dic_type, dic_origin FROM dictionary WHERE dic_field = 'bld_stamp'").fetchone(),
            (16, 'TEXT', 'LOADER'))
        views = database.execute("SELECT count(*), count(dic_type) FROM dictionary JOIN supplied_object ON sob_name "
                                 "= dic_table WHERE sob_type = 'view' AND dic_origin = 'VIEW'").fetchone()
        self.assertEqual(views[0], views[1])
        self.assertGreater(views[0], 100)
        held = database.execute("SELECT dic_field, dic_type FROM dictionary JOIN supplied_object ON sob_name = "
                                "dic_table WHERE sob_type = 'view'").fetchall()
        self.assertEqual([(field, kind) for field, kind in held if dictionary.entries[field].view_type != kind], [],
                         'a view\'s field has the type its entry of the source gives it, which SQLite cannot tell')
        self.assertGreater(len({kind for _, kind in held}), 1)
        self.assertEqual(database.execute('SELECT count(*) FROM dictionary WHERE dic_unit = \'\' OR dic_null_means '
                                          '= \'\'').fetchone()[0], 0, 'nothing to say is NULL, never empty text')
        self.assertEqual(database.execute('SELECT count(*) FROM v_dictionary_report').fetchone()[0], 1231)

    def test_a_table_or_a_field_the_source_does_not_describe_fails_the_build(self):
        database = self.new()
        source = (REPO_DB / 'system' / 'dictionary_POWERBALL.txt').read_bytes().decode('utf-8')
        lacking = '\r\n'.join(line for line in source.split('\r\n') if not line.startswith('drw_has_drawn_results'))
        with self.assertRaises(db_writer.BuildFailed) as failed:
            db_writer.describe(database, db_dictionary.read_dictionary(lacking))
        self.assertIn('does not describe 1 of', str(failed.exception))
        self.assertIn('draw.drw_has_drawn_results', str(failed.exception))

    def test_a_check_that_finds_rows_or_cannot_run_is_a_finding_with_its_own_words_and_rows(self):
        database = self.new()
        checks = db_checks.read_checks(
            '-- CHECK finds_one\n-- Must return no rows. A row is a planted fault.\nSELECT 7 AS chk_what;\n'
            '-- CHECK finds_none\n-- Must return no rows.\nSELECT 1 AS chk_what WHERE 0;\n'
            '-- CHECK cannot_run\n-- Must return no rows.\nSELECT chk_what FROM no_such_table;\n')
        found = db_writer.check_findings(database, checks)
        self.assertEqual(len(found), 2, found)
        self.assertIn('the check finds_one found rows at fault: chk_what 7. What it checks: Must return no rows. A '
                      'row is a planted fault.', found[0])
        self.assertIn('the check cannot_run could not be run', found[1])
        database.execute('PRAGMA foreign_keys = OFF')
        database.execute("INSERT INTO drawn_number VALUES (9999, 'MAIN', 1, 0, 0, 'MAIN', 3)")
        self.assertIn('foreign_key_check: a row refers to a parent that is not there (the first: table drawn_number',
                      db_writer.sqlite_findings(database)[0])

    def finished(self):
        """A complete small database under a working name: the game's own rows, described, with its build row."""
        import db_reference
        database = self.new()
        for table, rows in db_reference.reference_rows(GAME).items():
            db_writer.insert_rows(database, table, rows)
        db_writer.insert_rows(database, 'draw', [{'drw_number': 1144, 'drw_has_drawn_results': 0}])
        db_writer.insert_rows(database, 'build', [{
            'bld_id': 1, 'bld_gam_id': GAME, 'bld_tree_role': 'DEV', 'bld_tree_root': 'x', 'bld_pc': 'x',
            'bld_last_drw_number': 1144, 'bld_rsv_version': 1, 'bld_results_sha256': NO_SHA,
            'bld_science_identity_sha256': NO_SHA, 'bld_report_inventory_state': 'ABSENT',
            'bld_engine_fingerprint': 'e', 'bld_reporting_fingerprint': 'r', 'bld_definition_version': 4,
            'bld_loader_version': '1', 'bld_stamp': '20261224_101500123', 'bld_sqlite_version': '3',
            'bld_database_fingerprint': NO_SHA, 'bld_job_ending': 'finished'}])
        return database

    def test_the_finish_closes_confirms_the_closed_file_and_names_it_and_never_takes_a_name_in_use(self):
        working, final = self.root / 'DB_POWERBALL_BUILDING_x.sqlite', self.root / 'DB_POWERBALL_d1144_x.sqlite'
        settings = db_writer.finish(self.finished(), working, final, 4, '20261224_101500123')
        self.assertEqual((settings['journal_mode'], settings['synchronous']), ('delete', 2),
                         'the loading settings belong to the loading connection alone')
        self.assertFalse(working.exists())
        self.assertEqual(opened(self, final).execute('SELECT bld_stamp FROM build').fetchone()[0],
                         '20261224_101500123')
        kept = final.read_bytes()
        again = self.root / 'DB_POWERBALL_BUILDING_y.sqlite'
        database = db_writer.open_new(again, definition_text(GAME))
        database.close()
        shutil.copyfile(final, again)
        with self.assertRaises(db_writer.BuildFailed) as failed:
            db_writer.finish(sqlite3.connect(again), again, final, 4, '20261224_101500123')
        self.assertIn('is already there, and no build ever replaces a database', str(failed.exception))
        self.assertEqual(final.read_bytes(), kept)
        self.assertTrue(again.exists(), 'the working file is the caller\'s to remove')

    def test_a_closed_file_that_is_not_the_one_checked_is_refused(self):
        working, final = self.root / 'DB_POWERBALL_BUILDING_x.sqlite', self.root / 'DB_POWERBALL_d1144_x.sqlite'
        for version, stamp in ((5, '20261224_101500123'), (4, '20261224_101500999')):
            with self.subTest(version=version, stamp=stamp), self.assertRaises(db_writer.BuildFailed) as failed:
                database = self.finished()
                try:
                    db_writer.finish(database, working, final, version, stamp)
                finally:
                    working.unlink()
            self.assertIn('does not carry the facility\'s mark, the definition\'s version and this build\'s one row',
                          str(failed.exception))
            self.assertFalse(final.exists())
        for setting in ('user_version = 3', 'application_id = 7'):
            database = self.finished()
            database.execute(f'PRAGMA {setting}')
            with self.subTest(setting=setting), self.assertRaises(db_writer.BuildFailed) as failed:
                try:
                    db_writer.finish(database, working, final, 4, '20261224_101500123')
                finally:
                    working.unlink()
            self.assertIn('does not carry the facility\'s mark', str(failed.exception))
            self.assertFalse(final.exists())
        database = self.finished()
        database.execute('PRAGMA foreign_keys = OFF')
        database.execute("INSERT INTO drawn_number VALUES (9999, 'MAIN', 1, 0, 0, 'MAIN', 3)")
        with self.assertRaises(db_writer.BuildFailed) as failed:
            db_writer.finish(database, working, final, 4, '20261224_101500123')
        self.assertIn('foreign_key_check', str(failed.exception))
        self.assertFalse(final.exists())


class ABuild(fx.JobCase):
    """DB_BUILD in an invented tree whose research job has finished."""

    def test_both_games_are_built_each_a_new_file_with_its_report_and_nothing_else_of_the_tree_is_changed(self):
        tree = worked_tree(self)
        before, db_before = outside_db(tree), fx.files_under(tree, folder='DB', leave_out=())
        code, said = build(tree, 'both')
        self.assertEqual(code, db_build.EXIT_BUILT, said[-600:])
        self.assertEqual(outside_db(tree), before, 'a build writes only inside the DB folder; the lock is gone')
        found = made(tree)
        self.assertEqual((len(found['databases']), len(found['reports']), found['failed'], found['working']),
                         (2, 2, [], []))
        after = fx.files_under(tree, folder='DB', leave_out=())
        self.assertEqual({name: data for name, data in after.items() if name in db_before}, db_before)
        software = db_software.in_dev(tree, REPOSITORY_ROOT)
        for game, name in zip(GAMES, sorted(found['databases'], reverse=True)):
            with self.subTest(game=game):
                self.assertRegex(name, rf'^DB_{game}_d{LAST[game]}_\d{{8}}_\d{{9}}\.sqlite$')
                self.assertIn(name[:-len('.sqlite')] + db_build.REPORT_ENDING, found['reports'])
                database = opened(self, tree / 'DB' / name)
                self.assertEqual(db_writer.sqlite_findings(database), [])
                self.assertEqual(database.execute('PRAGMA application_id').fetchone()[0], db_writer.APPLICATION_ID)
                self.assertEqual(database.execute('PRAGMA user_version').fetchone()[0], 4)
                names = [column[0] for column in database.execute('SELECT * FROM build').description]
                row = dict(zip(names, database.execute('SELECT * FROM build').fetchone()))
                self.assertEqual(
                    (row['bld_gam_id'], row['bld_tree_role'], row['bld_tree_root'], row['bld_last_drw_number'],
                     row['bld_rsv_version'], row['bld_definition_version'], row['bld_loader_version'],
                     row['bld_database_fingerprint'], row['bld_database_release'], row['bld_tree_release'],
                     row['bld_report_only_failure'], row['bld_sqlite_version']),
                    (game, 'DEV', str(tree), LAST[game], 2, 4, db_build.LOADER_VERSION, software.fingerprint, None,
                     None, None, sqlite3.sqlite_version))
                self.assertEqual(row['bld_stamp'], name[-len('yyyymmdd_hhmmssmmm.sqlite'):-len('.sqlite')])
                self.assertTrue(row['bld_job_ending'].startswith(f'{game}: finished. Results on file through draw '
                                                                 f'{LAST[game]};'))
                self.assertEqual(row['bld_science_identity_sha256'], db_software.sha256_of(
                    science_identity.identity_path(tree, game)))
                self.assertEqual(row['bld_report_inventory_state'], 'READ')
                checks = db_checks.read_checks((REPO_DB / 'system' / f'check_{game}.sql').read_bytes().decode('utf-8'))
                self.assertEqual(db_writer.check_findings(database, checks), [])
                counts = db_writer.row_counts(database)
                self.assertEqual((counts['build'], counts['game'], counts['variant'], counts['supplied_object']),
                                 (1, 1, 2, 55))
                self.assertGreater(min(counts[name] for name in ('forecast', 'scoring', 'ticket_result',
                                                                 'method_draw_figure', 'dictionary')), 0)
                self.assertEqual([counts[name] for name in ('track_ranking', 'track_result', 'method_ranking',
                                                            'method_result', 'hit_rate')],
                                 [1, 4, 1, 2, 4 * counts['event']], 'the latest draw\'s three CSVs are loaded')
                self.assertEqual(database.execute('SELECT sum(rcv_is_loaded), count(dic_report_words) FROM '
                                                  'report_coverage, (SELECT count(dic_report_words) AS '
                                                  'dic_report_words FROM dictionary WHERE dic_report_words IS NOT '
                                                  'NULL)').fetchone()[0], 3)
                self.assertGreater(database.execute('SELECT count(*) FROM dictionary WHERE dic_report_words IS NOT '
                                                    'NULL').fetchone()[0], 500)
                self.assertEqual((counts['report_inventory'], counts['report_endpoint'], counts['report_coverage']),
                                 (1, counts['draw'], counts['draw'] * 3), 'every draw of the database, each kind')
                self.assertEqual(database.execute('SELECT bld_report_inventory_sha256 FROM build').fetchone()[0],
                                 db_software.sha256_of(tree / 'results' / 'research' / game / 'reports'
                                                       / 'REPORT_INVENTORY.json'))
                self.assertEqual(database.execute(
                    'SELECT count(*), sum(rcv_file_is_present), sum(rcv_is_current) FROM report_coverage WHERE '
                    'rcv_drw_number = ?', (LAST[game],)).fetchone(), (3, 3, 3))
                kinds = [kind for kind, in database.execute('SELECT DISTINCT sfl_kind FROM source_file')]
                self.assertEqual(sorted(kinds), ['FORECASTS', 'JOB_LOG', 'LEDGER', 'OV1', 'RESULTS',
                                                 'SCIENCE_IDENTITY', 'SCORES'])
                self.assertEqual(database.execute(
                    "SELECT sfl_path, sfl_sha256 FROM source_file WHERE sfl_kind = 'JOB_LOG'").fetchone(),
                    (research_job.JOB_LOG, db_software.sha256_of(tree / research_job.JOB_LOG)))
                self.assertEqual(database.execute('SELECT var_identity, var_established_drw_number FROM variant '
                                                  'ORDER BY 1').fetchall()[0][0], 'E_901/TOY_A_V1')

    def test_every_view_runs_on_a_built_database_and_each_fields_values_are_of_the_dictionarys_type(self):
        tree = worked_tree(self)
        self.assertEqual(build(tree, 'BOTH')[0], db_build.EXIT_BUILT)
        for name in made(tree)['databases']:
            database = opened(self, tree / 'DB' / name)
            views = [view for view, in database.execute("SELECT sob_name FROM supplied_object WHERE sob_type = "
                                                        "'view' ORDER BY sob_name")]
            self.assertEqual(len(views), 17)
            empty, other = [], []
            for view in views:
                if not database.execute(f'SELECT count(*) FROM {view}').fetchone()[0]:
                    empty.append(view)
                for field, kind in database.execute('SELECT dic_field, dic_type FROM dictionary WHERE dic_table = ?',
                                                    (view,)).fetchall():
                    found = {word for word, in database.execute(f'SELECT DISTINCT typeof({field}) FROM {view}')}
                    if found - {'null', kind.lower()}:
                        other.append((view, field, kind, sorted(found)))
            with self.subTest(database=name):
                self.assertEqual(other, [], 'a view\'s field holds values of another type than its entry says')
                self.assertEqual(empty, ['v_results_version_unmatched'],
                                 'every view has rows to show but the one that lists what a sound tree lacks')

    def test_the_validation_report_says_what_the_design_asks_and_is_the_file_beside_the_database(self):
        tree = worked_tree(self, games=(GAME,))
        real = db_rows.in_place

        def not_known_for_b(folder, game_id):
            return (None, None) if folder.name == 'TOY_B_V1' else real(folder, game_id)
        with mock.patch.object(db_rows, 'in_place', not_known_for_b):
            code, said = build(tree, GAME)
        self.assertEqual(code, db_build.EXIT_BUILT, said[-600:])
        found = made(tree)
        raw = (tree / 'DB' / found['reports'][0]).read_bytes()
        self.assertEqual(raw.count(b'\n'), raw.count(b'\r\n'))
        text = raw.decode('utf-8')
        self.assertIn(text.replace('\r\n', '\n'), said, 'what is saved is what was printed')
        lines = text.split('\r\n')
        self.assertEqual([line for line in lines if len(line) > db_build.REPORT_WIDTH and ' ' in line.strip()], [])
        for words in ('DB_BUILD - POWERBALL - A NEW DATABASE WAS BUILT', f'through draw {LAST[GAME]}',
                      found['databases'][0], 'RANKING REPORTS LOADED: 3 files of 1 draws.',
                      'RANKING REPORTS NOT LOADED', 'why: none was kept', 'THE FIVE CONDITIONS OF ACCEPTANCE',
                      '  5. the checks during and after loading: passed. (31 check queries',
                      'INCLUDED: 2 variants', '  E_901/TOY_A_V1', 'LEFT OUT, AND WHY: 0', 'SET ASIDE OR ONLY SHOWN',
                      'WHERE E (THE DRAW A VARIANT WAS ESTABLISHED IN THIS TREE) IS NOT KNOWN', '  E_901/TOY_B_V1',
                      'DEV\'s working files as they stand, approved or not', 'journal_mode off, synchronous 0',
                      'journal_mode delete, synchronous 2', 'THE ROWS OF EACH TABLE',
                      'on the complete database. On the closed file, opened again: SQLite\'s own two once more',
                      'DB_SAVE.bat <the old database> MINE my_work.sql'):
            self.assertIn(words, text if words.startswith('  ') else flowed(text))
        self.assertEqual(flowed(text).count(': passed.'), 5)
        when, took = r'\d{4}-\d\d-\d\d \d\d:\d\d:\d\d\.\d{3}', r'\d{3} \d\d:\d\d:\d\d\.\d{3}'
        times = text.split('THE TIMES')[1].split('\r\n\r\n')[0].split('\r\n')[2:]
        self.assertEqual([re.sub(r'  +', '|', line.strip()).split('|')[0] for line in times],
                         [*db_build.STAGES, 'the whole'], 'each stage in its order, then the whole')
        for line in times:
            self.assertRegex(line, rf'  {when}  {when}  {took}$')
        for number, stage in enumerate(db_build.STAGES, 1):
            self.assertRegex(said, rf'POWERBALL: {number} of 8, {re.escape(stage)}: started {when}\n'
                                   rf'(?:POWERBALL: accepted .*\n)?    ended {when}; elapsed {took}\n')
        self.assertRegex(said, rf'\nStarted {when}\.\n')
        self.assertRegex(said, rf'\nStarted {when}; ended {when}; elapsed {took}\.\nDB_BUILD - END - every')
        self.assertIn('took about 5 minutes and OZLOTTO about 2', said, 'about how long, before it starts')
        not_known = text.split('IS NOT KNOWN')[1].split('THE DATABASE SOFTWARE')[0]
        self.assertNotIn('E_901/TOY_A_V1', not_known, 'E is known for the variant whose file says so')
        self.assertIn('  E_901/TOY_B_V1', not_known, 'and is said to be not known for the one with no such file')

    def test_a_method_with_no_forecast_due_yet_is_in_the_database_and_the_report_says_so(self):
        tree = worked_tree(self, games=(GAME,))
        first_draw = 1144
        for name, minimum in (('TOY_LONG_V1', LAST[GAME] - first_draw + 10), ('TOY_EDGE_V1', LAST[GAME] - first_draw + 1)):
            fx.add_toy_variant(tree, 'E_901', name, minimum=minimum, behaviour={})
        self.assertEqual(fx.run_job(tree, games=(GAME,))[0], 0)
        code, said = build(tree, GAME)
        self.assertEqual(code, db_build.EXIT_BUILT, said[-600:])
        due = LAST[GAME] + 10
        self.assertIn(f'  E_901/TOY_LONG_V1: no forecast yet; its first is due for draw {due}, when it has enough earlier '
                      f'draws', said)
        self.assertRegex(said, r'\n  E_901/TOY_EDGE_V1\n', 'the one due its first for the pending draw has it')
        database = opened(self, tree / 'DB' / made(tree)['databases'][0])
        states = 'SELECT vtc_state, count(*) FROM v_target_coverage WHERE vtc_var_identity = ? GROUP BY 1 ORDER BY 1'
        draws = LAST[GAME] - first_draw + 2
        self.assertEqual(database.execute(states, ('E_901/TOY_LONG_V1',)).fetchall(), [('not yet due', draws)])
        self.assertEqual(database.execute(states, ('E_901/TOY_EDGE_V1',)).fetchall(),
                         [('FORECAST, pending: the draw has no result yet', 1), ('not yet due', draws - 1)])
        self.assertEqual(database.execute(
            'SELECT var_first_target_drw_number, var_last_target_drw_number, var_list_format, (SELECT count(*) FROM '
            'source_file WHERE sfl_var_identity = var_identity) FROM variant WHERE var_identity = ?',
            ('E_901/TOY_LONG_V1',)).fetchone(), (due, None, 'RESEARCH_LIST_V2', 0))

    def test_a_list_file_with_no_complete_line_is_never_passed_over_as_not_due_yet(self):
        tree = worked_tree(self, games=(GAME,))
        fx.add_toy_variant(tree, 'E_901', 'TOY_LONG_V1', minimum=LAST[GAME] - 1144 + 10, behaviour={})
        self.assertEqual(fx.run_job(tree, games=(GAME,))[0], 0)
        paths = db_rows.lists.variant_list_paths(tree, GAME, 'E_901', 'TOY_LONG_V1')
        identity = science_identity.identity_path(tree, GAME)
        kept = identity.read_bytes()
        record = json.loads(kept)
        entry = next(method for method in record['methods'] if method['identity'] == 'E_901/TOY_LONG_V1')
        self.assertEqual((entry['forecasts'], entry['scores']), (None, None))
        for which, planted in (('scores', b''), ('scores', b'{"line":"HEAD'), ('forecasts', b'')):
            path = paths[which == 'scores']
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(planted)
            for recorded in (False, True):          # the file alone; then with the identity recording it, to match
                entry[which] = [len(planted), hashlib.sha256(planted).hexdigest()] if recorded else None
                identity.write_bytes(text_bytes(json.dumps(record, indent=1)) if recorded else kept)
                code, said = build(tree, GAME)
                with self.subTest(which=which, planted=planted, recorded=recorded):
                    self.assertEqual(code, db_build.EXIT_NOT_BUILT, 'built with a list file passed over')
                    self.assertIn('E_901/TOY_LONG_V1', said)
            entry[which] = None
            path.unlink()
        identity.write_bytes(kept)
        self.assertEqual(build(tree, GAME)[0], db_build.EXIT_BUILT, 'and with no such file it is built as before')

    def test_the_checks_run_with_sqlites_statistics_so_that_no_check_makes_an_index_of_its_own(self):
        tree = worked_tree(self, games=(GAME,))
        real, seen = db_checks.run_check, {}

        def looking(database, check, rows):
            seen.setdefault('statistics', database.execute('SELECT count(*) FROM sqlite_stat1').fetchone()[0])
            seen[check.name] = [row[3] for row in database.execute('EXPLAIN QUERY PLAN ' + check.sql)]
            return real(database, check, rows)
        with mock.patch.object(db_checks, 'run_check', looking):
            code, said = build(tree, GAME)
        self.assertEqual(code, db_build.EXIT_BUILT, said[-600:])
        self.assertGreater(seen['statistics'], 10, 'the statistics are there before the first check query')
        plan = seen['forecast_numbers_complete']
        self.assertTrue(any('forecast_number USING PRIMARY KEY' in step for step in plan), plan)
        self.assertEqual([step for step in plan if 'AUTOMATIC' in step], [], 'and it makes no index of its own')
        database = opened(self, tree / 'DB' / made(tree)['databases'][0])
        self.assertGreater(database.execute('SELECT count(*) FROM sqlite_stat1').fetchone()[0], 10, 'and they stay')
        with mock.patch.object(db_writer, 'STEPS_BETWEEN_WORDS', 50), mock.patch.object(command_times, 'QUIET_SECONDS', 0):
            said = build(tree, GAME)[1]
        self.assertRegex(said, r'\n    at check query \d+ of 31, \w+; \d{3} \d\d:\d\d:\d\d\.\d{3} so far\n',
                         'a long statement says where it is')

    def test_a_long_stage_says_now_and_then_how_far_it_has_come(self):
        tree = worked_tree(self, games=(GAME,))
        self.assertNotIn('so far', build(tree, GAME)[1], 'a stage of a moment says nothing between')
        with mock.patch.object(command_times, 'QUIET_SECONDS', 0):
            said = build(tree, GAME)[1]
        for words in ('1 of 2 variants', '0 of 1 draws', '0 of 31 check queries', '30 of 31 check queries'):
            self.assertRegex(said, rf'\n    {words}; \d{{3}} \d\d:\d\d:\d\d\.\d{{3}} so far\n')

    def test_a_second_build_is_a_second_file_and_the_first_stays_byte_for_byte_with_his_research_in_it(self):
        tree = worked_tree(self, games=(GAME,))
        self.assertEqual(build(tree, GAME)[0], db_build.EXIT_BUILT)
        first = tree / 'DB' / made(tree)['databases'][0]
        his = sqlite3.connect(first)
        his.execute('CREATE TABLE my_notes (drw_number INTEGER REFERENCES draw (drw_number), note TEXT) STRICT')
        his.execute('INSERT INTO my_notes VALUES (?, ?)', (LAST[GAME], 'mine'))
        his.commit()
        his.close()
        kept = first.read_bytes()
        self.assertEqual(build(tree, 'Powerball')[0], db_build.EXIT_BUILT)
        found = made(tree)
        self.assertEqual((len(found['databases']), len(found['reports'])), (2, 2))
        self.assertEqual(first.read_bytes(), kept)
        second = opened(self, tree / 'DB' / found['databases'][1])
        self.assertEqual(second.execute("SELECT count(*) FROM sqlite_master WHERE name = 'my_notes'").fetchone()[0], 0)
        mine = opened(self, first).execute(
            'SELECT name FROM sqlite_master WHERE name NOT IN (SELECT sob_name FROM supplied_object) AND name NOT '
            "LIKE 'sqlite\\_%' ESCAPE '\\'").fetchall()
        self.assertEqual(mine, [('my_notes',)], 'his own objects are told from the build\'s')

    def test_with_both_a_game_that_is_not_accepted_leaves_its_own_report_and_the_other_keeps_its_database(self):
        tree = worked_tree(self)
        science_identity.identity_path(tree, OTHER).unlink()
        before = outside_db(tree)
        code, said = build(tree, 'BOTH')
        self.assertEqual(code, db_build.EXIT_NOT_BUILT)
        found = made(tree)
        self.assertEqual((len(found['databases']), len(found['reports']), len(found['failed']), found['working']),
                         (1, 1, 1, []))
        self.assertIn(f'DB_{GAME}_d', found['databases'][0])
        self.assertRegex(found['failed'][0], rf'^DB_{OTHER}_FAILED_\d{{8}}_\d{{9}}\.build_report\.txt$')
        text = (tree / 'DB' / found['failed'][0]).read_bytes().decode('utf-8')
        for words in ('DB_BUILD - OZLOTTO - NO DATABASE WAS BUILT', 'WHAT WAS FOUND: 1',
                      '  1. the stored science is not accepted:', 'No database was made, and nothing was repaired'):
            self.assertIn(words, text)
        self.assertIn(f'{OTHER}: NOT BUILT; its report: {found["failed"][0]}', said)
        self.assertIn('a database was NOT built', said)
        self.assertEqual(outside_db(tree), before)
        self.assertEqual(build(tree, OTHER)[0], db_build.EXIT_NOT_BUILT)
        self.assertEqual(len(made(tree)['failed']), 2, 'each failure leaves a new report; none is written over')

    def test_a_source_at_fault_fails_the_build_with_its_kind_and_removes_only_its_own_working_file(self):
        tree = worked_tree(self, games=(GAME,))
        (tree / 'DB' / 'DB_POWERBALL_BUILDING_20200101_000000000.sqlite').write_bytes(b'left by an earlier attempt')
        real = db_rows.science_parts

        def at_fault(tree_root, acceptance):
            parts = real(tree_root, acceptance)
            yield next(parts)
            yield next(parts)
            raise db_rows.LoadRefused('POWERBALL E_901/TOY_B_V1 forecasts.jsonl line 3: a planted fault.',
                                      db_rows.CONTRADICTION)
        with mock.patch.object(db_rows, 'science_parts', at_fault):
            code, said = build(tree, GAME)
        self.assertEqual(code, db_build.EXIT_NOT_BUILT)
        found = made(tree)
        self.assertEqual((found['databases'], found['reports'], len(found['failed'])), ([], [], 1))
        self.assertEqual(found['working'], ['DB_POWERBALL_BUILDING_20200101_000000000.sqlite'],
                         'only this attempt\'s own working file is ever removed')
        text = (tree / 'DB' / found['failed'][0]).read_bytes().decode('utf-8')
        self.assertIn('1. a contradiction: POWERBALL E_901/TOY_B_V1 forecasts.jsonl line 3: a planted fault.',
                      flowed(text))
        times = text.split('THE TIMES')[1]
        self.assertIn(db_build.LISTS, times, 'the times to the fault, the stage it was found in the last of them')
        self.assertNotIn(db_build.FIGURES, times)

    def test_a_check_that_finds_rows_a_software_that_does_not_fit_and_a_file_of_its_own_missing_each_fail_it(self):
        tree = worked_tree(self, games=(GAME,))
        system = self.root / 'system'
        shutil.copytree(REPO_DB / 'system', system, ignore=shutil.ignore_patterns('__pycache__'))
        with open(system / 'check_POWERBALL.sql', 'ab') as file:
            file.write(b'-- CHECK planted\r\n-- Must return no rows. A row is a planted fault.\r\n'
                       b'SELECT drw_number AS chk_drw_number FROM draw WHERE drw_number = 1150;\r\n')
        with mock.patch.object(db_build, 'SYSTEM_FOLDER', system):
            code, said = build(tree, GAME)
        self.assertEqual(code, db_build.EXIT_NOT_BUILT)
        self.assertIn('  1. a check on the finished database:', said)
        self.assertIn('the check planted found rows at fault: chk_drw_number 1150.', flowed(said))
        with mock.patch.object(db_fit, 'column_faults', lambda database, game: ['the columns differ.']):
            code, said = build(tree, GAME)
        self.assertEqual(code, db_build.EXIT_NOT_BUILT)
        self.assertIn('WHAT WAS FOUND: 2', said)
        self.assertIn('1. the software does not fit this tree: the columns differ.', flowed(said))
        self.assertIn('Install a release that carries a matching DB', flowed(said))
        (system / 'dictionary_POWERBALL.txt').unlink()
        with mock.patch.object(db_build, 'SYSTEM_FOLDER', system):
            code, said = build(tree, GAME)
        self.assertEqual(code, db_build.EXIT_NOT_BUILT)
        self.assertIn('  1. the build itself:', said)
        self.assertIn('dictionary_POWERBALL.txt: the file cannot be read', flowed(said))
        found = made(tree)
        self.assertEqual((found['databases'], found['reports'], len(found['failed']), found['working']),
                         ([], [], 3, []))

    def test_an_unforeseen_fault_is_a_failed_build_said_as_what_it_is_and_ctrl_c_stops_it_cleanly(self):
        tree = worked_tree(self, games=(GAME,))
        with mock.patch.object(db_writer, 'describe', side_effect=RuntimeError('planted')):
            code, said = build(tree, GAME)
        self.assertEqual(code, db_build.EXIT_NOT_BUILT)
        self.assertIn('an unforeseen fault, to be reported: RuntimeError: planted', flowed(said))
        with mock.patch.object(db_writer, 'check_findings', side_effect=KeyboardInterrupt):
            try:
                code, said = build(tree, GAME)
            except KeyboardInterrupt:
                self.fail('Ctrl+C left the build by a traceback, with no plain word')
        self.assertEqual(code, db_build.EXIT_NOT_BUILT)
        self.assertIn('DB_BUILD - STOPPED by Ctrl+C', said)
        self.assertRegex(said, r'\nStarted .*; ended .*; elapsed \d{3} \d\d:\d\d:\d\d\.\d{3}\.\n$')
        found = made(tree)
        self.assertEqual((found['databases'], found['working'], len(found['failed'])), ([], [], 1))
        self.assertFalse((tree / 'records' / 'TREE.lock').exists(), 'the lock is released')

    def test_it_refuses_before_any_work_and_writes_nothing(self):
        tree = worked_tree(self, games=(GAME,))
        before = fx.files_under(tree, folder='.', leave_out=())
        for words in ((), ('POWERBALL', 'OZLOTTO'), ('LOTTO',), ('--help',)):
            code, said = build(tree, *words)
            self.assertEqual(code, db_build.EXIT_REFUSED, words)
            self.assertIn('REFUSED: say which game to build', said)
        printed = io.StringIO()
        with contextlib.redirect_stdout(printed):
            code = db_build.main([GAME], tree)
        self.assertEqual(code, db_build.EXIT_REFUSED)
        self.assertIn('REFUSED: the Python running is', printed.getvalue())
        with tree_lock(tree, 'research job', '2026-12-24 10:00'):
            code, said = build(tree, GAME)
            self.assertEqual(code, db_build.EXIT_REFUSED)
            self.assertIn('REFUSED: a process of this tree is running', said)
        listed = tree / 'DB' / 'DB_INSTALL_PROJECT.ini'
        kept = listed.read_bytes()
        listed.write_bytes(kept + b'no_such_file.py\r\n')
        code, said = build(tree, GAME)
        self.assertEqual(code, db_build.EXIT_REFUSED)
        self.assertIn('REFUSED:', said)
        self.assertIn('no_such_file.py', said)
        listed.write_bytes(kept)
        (tree / 'ENVIRONMENT.ini').rename(tree / 'ENVIRONMENT.away')
        code, said = build(tree, GAME)
        self.assertEqual(code, db_build.EXIT_REFUSED)
        (tree / 'ENVIRONMENT.away').rename(tree / 'ENVIRONMENT.ini')
        self.assertEqual(fx.files_under(tree, folder='.', leave_out=()), before, 'a refusal leaves nothing behind')

    def test_the_owners_own_files_and_his_list_are_never_looked_at_and_never_touched(self):
        tree = worked_tree(self, games=(GAME,))
        db = tree / 'DB'
        (db / 'archived').mkdir()
        (db / 'archived' / 'DB_POWERBALL_d1100_20250101_000000000.sqlite').write_bytes(b'his old database')
        (db / 'my_query.sql').write_bytes(b'SELECT "this is not project SQL";\n')
        (db / 'DB_INSTALL_OWNER.ini').write_bytes(b'\xff\xfe not even text')
        (db / 'DB_my_draft_notes.txt').write_bytes(b'notes')
        his = {name: (db / name).read_bytes() for name in ('archived/DB_POWERBALL_d1100_20250101_000000000.sqlite',
                                                           'my_query.sql', 'DB_INSTALL_OWNER.ini',
                                                           'DB_my_draft_notes.txt')}
        code, said = build(tree, GAME)
        self.assertEqual(code, db_build.EXIT_BUILT, said[-400:])
        self.assertEqual({name: (db / name).read_bytes() for name in his}, his)
        for name in ('my_query', 'DB_INSTALL_OWNER', 'archived', 'draft_notes'):
            self.assertNotIn(name, said)

    def test_a_qa_tree_builds_only_as_installed_and_says_the_two_releases(self):
        tree = worked_tree(self, role='QA', games=(GAME,))
        code, said = build(tree, GAME)
        self.assertEqual(code, db_build.EXIT_REFUSED)
        self.assertIn('STOP: THE INSTALLED SOFTWARE DIFFERS FROM ITS RECORD', said)
        with fx.ImportPath(tree):
            installed_record.write_record(tree, installed_record.record_of(
                tree, RELEASE, NO_SHA, installed_record.methods_now(tree)))
        code, said = build(tree, GAME)
        self.assertEqual(code, db_build.EXIT_REFUSED)
        self.assertIn('REFUSED:', said)
        self.assertIn('this tree has no record of installed database software', flowed(said))
        self.assertEqual(made(tree), {'databases': [], 'reports': [], 'failed': [], 'working': []})
        give_installed_records(tree)
        code, said = build(tree, GAME)
        self.assertEqual(code, db_build.EXIT_BUILT, said[-600:])
        self.assertIn(f'installed from the release {DB_RELEASE}, and checked against its record', flowed(said))
        database = opened(self, tree / 'DB' / made(tree)['databases'][0])
        self.assertEqual(database.execute('SELECT bld_tree_role, bld_database_release, bld_tree_release, '
                                          'bld_database_fingerprint FROM build').fetchone(),
                         ('QA', DB_RELEASE, RELEASE, db_software.installed(tree).fingerprint))
        with open(tree / 'DB' / 'system' / 'db_writer.py', 'ab') as file:
            file.write(b'# edited in the installed tree\r\n')
        code, said = build(tree, GAME)
        self.assertEqual(code, db_build.EXIT_REFUSED)
        self.assertIn('THE DATABASE SOFTWARE DIFFERS FROM ITS RECORD', said)
        self.assertIn('system/db_writer.py is not the file that was installed', flowed(said))
        self.assertEqual(len(made(tree)['databases']), 1)

    def test_a_csv_that_fails_a_check_is_left_out_with_its_reason_and_everything_else_is_loaded(self):
        tree = worked_tree(self, games=(GAME,))
        reports = tree / 'results' / 'research' / GAME / 'reports'
        methods = reports / 'rankings' / f'd{LAST[GAME]:05d}' / f'rank_{GAME}_d{LAST[GAME]:05d}_methods.csv'
        kept = methods.read_bytes()
        methods.write_bytes(kept.replace(b'grid as declared', b'grid as declared?', 1)[:-40])
        before = outside_db(tree)
        code, said = build(tree, GAME)
        self.assertEqual(code, db_build.EXIT_BUILT, said[-600:])
        self.assertEqual(outside_db(tree), before)
        text = flowed(said)
        self.assertIn('RANKING REPORTS LOADED: 2 files of 1 draws.', text)
        self.assertIn(f'{GAME} draw {LAST[GAME]}: methods where:', text)
        self.assertIn('why: the file failed a check: ', text)
        self.assertIn('to fix: Run_Reports.bat ALL --game POWERBALL makes every ranking report again', text)
        database = opened(self, tree / 'DB' / made(tree)['databases'][0])
        rows = dict(database.execute('SELECT rcv_kind, rcv_is_valid || \'/\' || rcv_is_loaded FROM report_coverage '
                                     'WHERE rcv_drw_number = ?', (LAST[GAME],)))
        self.assertEqual(rows, {'TRACKS': '1/1', 'METHODS': '0/0', 'HIT_RATES': '1/1'})
        counts = db_writer.row_counts(database)
        self.assertEqual((counts['method_ranking'], counts['method_result'], counts['track_result']), (0, 0, 4))
        self.assertEqual(database.execute("SELECT rcv_file_tree_role FROM report_coverage WHERE rcv_is_loaded = 1 "
                                          "GROUP BY 1").fetchall(), [('DEV',)])

    def test_each_kind_of_bad_csv_costs_that_one_file_and_neither_its_neighbours_nor_the_science(self):
        tree = worked_tree(self, games=(GAME,))
        folder = tree / 'results' / 'research' / GAME / 'reports' / 'rankings' / f'd{LAST[GAME]:05d}'
        stem = f'rank_{GAME}_d{LAST[GAME]:05d}'
        rename = lambda text: text.replace('E_901/TOY_B_V1', 'E_901/TOY_GONE_V1')
        for kind, name, heading, value in (
                ('TRACKS', '', 'tree_root', '-'), ('TRACKS', '', 'prizes', '9' * 30), ('METHODS', '_methods', 'missing', str(2 ** 64)),
                ('HIT_RATES', '_hit_rates', 'fair_rate', '0.5'), ('HIT_RATES', '_hit_rates', 'expected', 'inf'),
                ('TRACKS', '', 'main_luck', '1.0'), ('METHODS', '_methods', 'line', rename)):
            path = folder / f'{stem}{name}.csv'
            kept = path.read_bytes()
            table = list(csv.reader(io.StringIO(kept.decode('utf-8'), newline='')))
            at = table[0].index(heading)
            for row in table[1:]:
                row[at] = value(row[at]) if callable(value) else value
            out = io.StringIO()
            csv.writer(out, lineterminator='\r\n').writerows(table)
            path.write_bytes(out.getvalue().encode('utf-8'))
            before = made(tree)['databases']
            code, said = build(tree, GAME)
            path.write_bytes(kept)
            with self.subTest(kind=kind, heading=heading):
                self.assertEqual(code, db_build.EXIT_BUILT, said[-900:])
                new = next(name for name in made(tree)['databases'] if name not in before)
                database = opened(self, tree / 'DB' / new)
                loaded = dict(database.execute('SELECT rcv_kind, rcv_is_loaded FROM report_coverage WHERE rcv_drw_number = ?',
                                               (LAST[GAME],)))
                self.assertEqual(loaded, {other: int(other != kind) for other in loaded})
                self.assertGreater(database.execute('SELECT count(*) FROM ticket_result').fetchone()[0], 0)
                reason = database.execute('SELECT rcv_reason FROM report_coverage WHERE rcv_drw_number = ? AND rcv_kind = ?',
                                          (LAST[GAME], kind)).fetchone()[0]
                self.assertTrue(reason.startswith('the file failed a check: '))
                everything = '\n'.join(str(row) for table, in database.execute(
                    "SELECT name FROM sqlite_master WHERE type = 'table'").fetchall()
                    for row in database.execute(f'SELECT * FROM {table}'))
                self.assertNotIn('TOY_GONE', everything, 'a method that is not in the database is named nowhere in it')
                if callable(value):
                    self.assertIn('E_901/TOY_GONE_V1', said, 'and the validation report names it')

    def test_a_row_that_sqlite_refuses_from_a_file_that_passed_still_fails_the_build(self):
        import db_report_files
        tree = worked_tree(self, games=(GAME,))
        real = db_report_files.rows_of

        def another_rule(*arguments):
            found = real(*arguments)
            for table, rows in found.items():
                if table == 'track_result':
                    rows[0]['trk_scored'] = 'twelve'
            return found
        with mock.patch.object(db_report_files, 'rows_of', another_rule):
            code, said = build(tree, GAME)
        self.assertEqual(code, db_build.EXIT_NOT_BUILT)
        self.assertIn('track_result: SQLite refused a row', flowed(said))
        self.assertEqual(made(tree)['databases'], [])

    def test_a_working_name_that_another_took_is_not_touched_and_nor_are_companions_that_lie_there(self):
        tree = worked_tree(self, games=(GAME,))
        stamp = '20261224_235959999'
        working = tree / 'DB' / db_build.WORKING_NAME.format(game=GAME, stamp=stamp)
        real = db_writer.is_free
        working.write_bytes(b'another program\'s')
        with mock.patch.object(db_build, 'stamp_now', return_value=stamp):
            code, said = build(tree, GAME)
            self.assertEqual(code, db_build.EXIT_NOT_BUILT)
            self.assertIn('no free name was found', flowed(said))
            self.assertEqual(working.read_bytes(), b'another program\'s')
            for free in (2, 3):         # free at the first looks (at the last too); taken by the time it is made
                looks = iter([True] * free)
                with mock.patch.object(db_writer, 'is_free', lambda path: next(looks, None) or real(path)):
                    code, said = build(tree, GAME)
                self.assertEqual(code, db_build.EXIT_NOT_BUILT)
                self.assertIn('the new file could not be made (FileExistsError', flowed(said))
                self.assertEqual(working.read_bytes(), b'another program\'s')
        working.unlink()

        def stopped(path):
            """In place of the claim: another program takes the name, and then Ctrl+C arrives."""
            path.write_bytes(b'another program\'s')
            raise KeyboardInterrupt
        with mock.patch.object(db_build, 'stamp_now', return_value=stamp), \
                mock.patch.object(db_writer, 'claim', stopped):
            try:
                code = build(tree, GAME)[0]
            except KeyboardInterrupt:
                self.fail('Ctrl+C is not met with a plain word')
        self.assertNotEqual(code, db_build.EXIT_BUILT)
        self.assertEqual(working.read_bytes(), b'another program\'s', 'only what was claimed is cleaned up')
        final = tree / 'DB' / db_build.DATABASE_NAME.format(game=GAME, draw=LAST[GAME], stamp='20261224_000000000')
        left = Path(f'{final}-wal')
        left.write_bytes(b'left')
        with mock.patch.object(db_build, 'stamp_now', return_value='20261224_000000000'):
            self.assertEqual(build(tree, GAME)[0], db_build.EXIT_NOT_BUILT, 'nor is a database put beside a companion')
        self.assertEqual((left.read_bytes(), final.exists()), (b'left', False))

    def test_a_report_is_a_new_file_and_one_of_its_name_is_never_written_over(self):
        path = self.root / ('DB_POWERBALL_FAILED_20261224_101500123' + db_build.REPORT_ENDING)
        printed = io.StringIO()
        with contextlib.redirect_stdout(printed):
            self.assertEqual(db_build.write_report(path, ['one', 'two']), path)
            self.assertEqual(path.read_bytes(), b'one\r\ntwo\r\n')
            self.assertIsNone(db_build.write_report(path, ['another']))
        self.assertEqual(path.read_bytes(), b'one\r\ntwo\r\n')
        self.assertIn('WARNING: the report could not be written', printed.getvalue())

    def test_a_report_only_failure_is_set_aside_in_the_loaders_own_words_and_shown(self):
        tree = worked_tree(self, games=(GAME,))
        path = tree / research_job.JOB_LOG
        records = [json.loads(line) for line in path.read_bytes().decode('utf-8').split('\r\n') if line]
        records[-1]['failed'] = [f'{GAME}: the reports were not made (the workbook of E_777/GONE_V1 was open)']
        from research import variant_lists as lists
        path.write_bytes(b''.join(lists.record_bytes(record) for record in records))
        code, said = build(tree, GAME)
        self.assertEqual(code, db_build.EXIT_BUILT, said[-600:])
        self.assertIn('Set aside, and not a fault of the science', said)
        database = opened(self, tree / 'DB' / made(tree)['databases'][0])
        self.assertEqual(database.execute('SELECT bld_report_only_failure FROM build').fetchone()[0],
                         db_build.REPORT_ONLY_NOTE)
        dump = '\n'.join(str(row) for row in database.execute('SELECT * FROM build'))
        self.assertNotIn('E_777', dump, 'the job\'s free text is never stored')

    def test_reports_that_are_not_in_it_are_said_in_a_box_at_the_very_end_and_at_every_opening(self):
        # The owner's S6-1 (decision log entry 1461): a smaller database says loudly why, where it is seen.
        import db_session
        from reporting import report_job
        tree = worked_tree(self, games=(GAME,))
        code, said = build(tree, GAME)
        self.assertEqual(code, db_build.EXIT_BUILT, said[-600:])
        first = made(tree)['databases'][0]
        eligible = opened(self, tree / 'DB' / first).execute(
            'SELECT rep_drw_number FROM report_endpoint WHERE rep_is_eligible = 1 ORDER BY 1').fetchall()
        lacks = [draw for (draw,) in eligible if draw != LAST[GAME]]
        self.assertGreater(len(lacks), 1)
        head = (f'{GAME}: RANKING REPORTS ARE MISSING OR INCOMPLETE IN THIS DATABASE FOR {len(lacks)} OF THE '
                f'{len(eligible)} DRAWS THAT CAN HAVE THEM.')
        to_do = (f'WHAT TO DO: draws {lacks[0]} to {lacks[-1]} ({len(lacks)} draws): Run_Reports.bat ALL --game {GAME} '
                 f'makes every ranking report, then DB_BUILD.bat {GAME}')

        def box_of(lines: list) -> str:
            box = [line for line in lines if line.startswith('*')]
            self.assertGreater(len(box), 6, lines[-12:])
            self.assertEqual({len(line) for line in box}, {len(box[0])}, 'a box with straight sides')
            self.assertEqual((set(box[0]), set(box[-1]), box[1].strip('*').strip()), ({'*'}, {'*'}, ''))
            self.assertLessEqual(len(box[0]), max(db_build.REPORT_WIDTH, len(str(tree)) + 6))
            self.assertTrue(all(line.endswith('*') for line in box))
            return flowed(' '.join(line[1:-1] for line in box[1:-1]))
        end = said.split(f'{GAME}: built: {first}')[1]
        at_build = box_of(end.split('\n'))
        for words in (head, to_do, f'in the tree\'s own folder, {tree}; DB_BUILD.bat is in its DB folder',
                      'The science is whole.', 'under RANKING REPORTS NOT LOADED in this build\'s report'):
            self.assertIn(words, at_build)
        self.assertRegex(end, r'\*\n\nStarted .*\nDB_BUILD - END - every database asked for was built\.\n$',
                         'the box is the last thing said before the two closing lines')
        report = (tree / 'DB' / made(tree)['reports'][0]).read_bytes().decode('utf-8')
        self.assertNotIn('*****', report, 'the report\'s own file is as the design has it')
        heard = []
        db_session.connect(GAME, readonly=True, say=heard.append, tree_folder=tree).close()
        at_opening = box_of(heard)
        already = (f'If you have already made the missing reports since this database was built, simply run DB_BUILD.bat '
                   f'{GAME} again. Otherwise: ')
        self.assertIn(f'WHAT TO DO: {already}draws ', at_opening)
        self.assertNotIn('already made', at_build, 'a database just built has no since')
        self.assertEqual(at_opening.replace(already, '').split(' Why, draw by draw')[0],
                         at_build.split(' Why, draw by draw')[0], 'and all else is the same')
        self.assertIn('the field rcv_reason of the table report_coverage', at_opening)
        self.assertTrue(heard[-1].startswith('*'), 'and it is the last thing said at an opening')
        # a database whose two tables are no longer as the build left them still opens, and that is said
        changed = sqlite3.connect(tree / 'DB' / first)
        changed.execute('DROP TABLE report_coverage')
        changed.commit()
        changed.close()
        heard = []
        db_session.connect(first, readonly=True, say=heard.append, tree_folder=tree).close()
        self.assertIn('whether every ranking report is in it: not checked (OperationalError: no such table', heard[-1])
        # with every ranking report made, neither says anything of it
        with fx.ImportPath(tree), contextlib.redirect_stdout(io.StringIO()):
            report_job.run_reports(tree, (GAME,), report_job.Request(mode=report_job.ALL), now=lambda: fx.FIXED_TIME,
                                   say=lambda words: None)
        code, said = build(tree, GAME)
        self.assertEqual(code, db_build.EXIT_BUILT, said[-600:])
        self.assertIn('RANKING REPORTS NOT LOADED: 0 files of 0 draws', said)
        self.assertNotIn('***', said)
        heard = []
        db_session.connect(GAME, readonly=True, say=heard.append, tree_folder=tree).close()
        self.assertEqual([line for line in heard if '*' in line or 'not checked' in line], [])


class TheForm(unittest.TestCase):

    def test_the_new_files_are_in_their_form_and_name_every_encoding_and_the_launcher_is_plain(self):
        faults = file_form.faults_of_files(REPOSITORY_ROOT, list(NEW_FILES))
        self.assertEqual(faults, [], '\n' + file_form.describe(faults))
        for path in NEW_FILES:
            limit = 140 if path.startswith('tests/') else 120
            lines = (REPOSITORY_ROOT / path).read_bytes().decode('utf-8').split('\r\n')
            self.assertEqual([number for number, line in enumerate(lines, 1) if len(line) > limit], [], path)
        bat = (REPO_DB / 'DB_BUILD.bat').read_bytes()
        self.assertTrue(bat.isascii())
        self.assertIn(b'"%PY%" -I -B -u "%TOOL%" %*\r\nif not "%ERRORLEVEL%"=="0" exit /b %ERRORLEVEL%\r\n'
                      b'call "%HERE%DB_MOVIE.bat"\r\nif "%ERRORLEVEL%"=="0" exit /b 0\r\necho.\r\necho THE DATABASES ARE BUILT, BUT '
                      b'THE PAGE DB_MOVIE.html WAS NOT MADE AGAIN', bat)
        self.assertEqual(GAMES, db_build.GAMES)

    def test_the_projects_list_is_sound_and_names_the_launcher_itself_and_the_reserved_folder(self):
        import db_lists
        reading = db_lists.read_list(REPO_DB, db_lists.PROJECT_LIST)
        self.assertEqual(reading.faults, ())
        self.assertEqual([(entry.kind, entry.path) for entry in reading.entries],
                         [('folder', 'AV'), ('folder', 'examples'), ('folder', 'system')]
                         + [('file', name) for name in (
                             'DB_BUILD.bat', 'DB_BUILD_AND_RUN_AV.bat', 'DB_DIAGRAMS_OZLOTTO.md', 'DB_DIAGRAMS_POWERBALL.md',
                             'DB_FIELD_REPORT_OZLOTTO.md', 'DB_FIELD_REPORT_POWERBALL.md', 'DB_INSTALL_PROJECT.ini',
                             'DB_MOVIE.bat', 'DB_OPEN.bat', 'DB_PYTHON.bat', 'DB_QUERY.bat', 'DB_README.md', 'DB_SAVE.bat')])
        self.assertEqual([path for path in reading.files if path.endswith(('.sqlite', db_build.REPORT_ENDING))], [])


if __name__ == '__main__':
    unittest.main()
