"""Tests of DB_QUERY (R-052): a file of the owner's SQL run whole or not at all, its answer printed or saved.

The tests hold the rules of doc/Predictive_Randomness_R052_Delivery_And_Working_Design_v0_8.md (RAT-193), section 4,
command 2, on invented databases, through the command itself.

Which of the project's own modules it uses
    db_query, db_session (DB/system/)     the code under test
    file_form (deploy/)                   the project's checker of a file's form
    db_fixtures (tests/)                  the invented databases

What uses it
    The project's test suite.
"""
import contextlib
import csv
import io
import os
import re
import shutil
import signal
import sqlite3
import subprocess
import sys
import tempfile
import threading
import unittest
from pathlib import Path
from unittest import mock

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
for _folder in ('src', 'src/methods', '.', 'DB/system', 'infrastructure/deploy', 'tests'):
    if str(REPOSITORY_ROOT / _folder) not in sys.path:
        sys.path.insert(0, str(REPOSITORY_ROOT / _folder))

import db_query                                             # noqa: E402  (after the path lines above)
import db_session                                           # noqa: E402
from infrastructure.shared import command_times  # noqa: E402
import file_form                                            # noqa: E402
from db_fixtures import GAME, LAST_DRAW, DatabaseCase, everything_in, printed      # noqa: E402

DONE, REFUSED, FAILED, PART = 0, 2, 3, 4
NEW_FILES = ('DB/DB_QUERY.bat', 'DB/system/db_query.py', 'tests/test_research_db_query.py')
MAKE_MINE = 'CREATE TABLE mine (a INTEGER REFERENCES draw (drw_number), b TEXT) STRICT;\n'


class QueryCase(DatabaseCase):
    """A small database, and the command run on it."""

    def setUp(self):
        super().setUp()
        ram = mock.patch.object(db_session, 'installed_ram', return_value=db_session.GIGABYTE)
        ram.start()
        self.addCleanup(ram.stop)

    def run_sql(self, sql, *options, database=GAME, name='my_query.sql') -> tuple:
        """Write the SQL to a file of the owner's and run the command. Returns (exit code, what it printed, its
        wrapped lines joined as well)."""
        path = self.db / name
        path.write_bytes(sql if isinstance(sql, bytes) else sql.encode('utf-8'))
        code, said = printed(db_query.main, [database, str(path), *map(str, options)], self.made)
        return code, said + '\n' + ' '.join(said.split())

    def assert_as_it_was(self, before) -> None:
        """The database holds exactly what it held, and nothing of the command's own is left."""
        self.assertEqual(everything_in(self.path), before)
        self.assertEqual([name for name in self.files() if 'writing' in name or 'saving' in name], [])


class TheTimesShown(unittest.TestCase):

    def test_an_elapsed_time_is_days_hours_minutes_seconds_and_thousandths(self):
        for seconds, words in ((0, '000 00:00:00.000'), (0.0006, '000 00:00:00.001'), (431.412, '000 00:07:11.412'),
                               (59.9996, '000 00:01:00.000'), (3 * 86400 + 4 * 3600 + 5 * 60 + 6.789, '003 04:05:06.789')):
            self.assertEqual(command_times.elapsed(seconds), words)

    def test_it_is_measured_by_the_clock_that_only_runs_forward_whatever_the_pcs_own_clock_does(self):
        with mock.patch.object(command_times.time, 'monotonic', side_effect=[100.0, 162.5]), mock.patch.object(
                command_times, 'date_and_time', side_effect=['2026-12-25 10:00:00.000', '2026-12-25 09:00:00.000']):
            self.assertEqual(command_times.Clock().words(), 'Started 2026-12-25 10:00:00.000; ended 2026-12-25 '
                                                       '09:00:00.000; elapsed 000 00:01:02.500.')
        self.assertRegex(command_times.date_and_time(), r'^\d{4}-\d\d-\d\d \d\d:\d\d:\d\d\.\d{3}$')

    def test_a_launcher_gets_the_start_and_shows_the_times_beside_its_commands_print_out_never_in_it(self):
        # R-056: the launchers start command_times.py as a program, before and after their command
        def start(*words) -> tuple:
            done = subprocess.run([sys.executable, '-I', '-B', command_times.__file__, *words], capture_output=True,
                                  encoding='utf-8', timeout=60)
            return done.returncode, done.stdout, done.stderr
        code, given, shown = start('START', 'Backup')
        self.assertEqual((code, shown), (0, f'Backup - START\nStarted {given.strip()}.\n'))
        self.assertRegex(given, r'^\d{4}-\d\d-\d\d \d\d:\d\d:\d\d\.\d{3}\n$')
        code, given, shown = start('END', 'Backup', given.strip())
        self.assertEqual((code, given), (0, ''))
        self.assertRegex(shown, r'^Started .{23}; ended .{23}; elapsed 000 00:00:\d\d\.\d{3}\.\nBackup - END\n$')
        with mock.patch.object(command_times, 'date_and_time', return_value='2026-12-26 00:01:00.500'), \
                contextlib.redirect_stderr(io.StringIO()) as said:
            command_times.main(['END', 'Run_Research', '2026-12-25 22:59:59.750'])
        self.assertIn('elapsed 000 01:01:00.750.', said.getvalue(), 'over midnight')


class TheStatementsOfAFile(unittest.TestCase):

    def test_a_statement_ends_where_sqlite_says_and_knows_its_line(self):
        text = ("-- a comment; with a semicolon\n\nSELECT ';', 'it''s', \"a;b\", [c;d] -- one;\n;\r\n/* two;\nlines */ "
                "CREATE TRIGGER t AFTER INSERT ON x BEGIN\n  SELECT 1; SELECT CASE WHEN 1 THEN 2 END;\nEND;;\n"
                "INSERT INTO x VALUES ('line one\r\nline; two')\n  -- the last lacks its semicolon")
        found = db_query.statements_of(text)
        self.assertEqual([(statement.number, statement.line) for statement in found], [(1, 3), (2, 6), (3, 9)])
        self.assertTrue(found[1].text.startswith('CREATE TRIGGER') and found[1].text.endswith('END;'))
        self.assertIn("'line one\r\nline; two'", found[2].text)
        self.assertEqual(db_query.statements_of('  -- nothing\n/* at all */ ;\n'), [])

    def test_a_long_file_is_read_in_a_time_that_follows_its_length(self):
        text = ''.join(f"INSERT INTO mine VALUES ({number}, 'a;b');\n" for number in range(50_000))
        self.assertEqual(len(db_query.statements_of(text)), 50_000)


class AllOrNothing(QueryCase):

    def test_a_sound_file_is_kept_whole_and_says_the_database_first(self):
        code, said = self.run_sql(MAKE_MINE + "INSERT INTO mine VALUES (1150, 'x'), (1151, NULL);\n"
                                  'CREATE VIEW my_view AS SELECT * FROM mine JOIN draw ON drw_number = a;\n'
                                  'SELECT * FROM my_view ORDER BY a;')
        self.assertEqual(code, DONE, said)
        self.assertEqual(self.query(self.path, 'SELECT * FROM mine ORDER BY a'), [(1150, 'x'), (1151, None)])
        self.assertLess(said.index(self.path.name), said.index('DB_QUERY - START'))
        self.assertIn('4 statements run whole; rows added, changed or removed: 2; tables, views or other objects made', said)

    def test_the_screen_shows_the_times_of_the_run_and_of_each_statement_and_a_saved_answer_does_not(self):
        took = r'elapsed \d{3} \d\d:\d\d:\d\d\.\d{3}'
        code, said = self.run_sql(MAKE_MINE + 'SELECT 1;')
        self.assertEqual(code, DONE, said)
        self.assertRegex(said, rf'(?s)DB_QUERY - START - .*?\nStarted \d{{4}}-.*?\n  statement 1: {took}\n.*?1 row\n'
                               rf'  statement 2: {took}\n.*?\nStarted .*?; ended .*?; {took}\.\nDB_QUERY - END - done')
        code, said = self.run_sql('SELECT 7 AS seven;', '--csv', self.db / 'out.csv')
        self.assertRegex(said, rf'\n  statement 1: {took}\n')
        self.assertEqual((self.db / 'out.csv').read_bytes(), b'"seven"\r\n7\r\n')
        code, said = self.run_sql('SELECT nothing_there;')
        self.assertRegex(said, rf'as it was before\.\nStarted .*; ended .*; {took}\.\n')
        # one that fails, is refused or is one answer too many for --csv has its own time too, and says it did not finish
        for sql, words in (('SELECT nothing_there;', ()), ('COMMIT;', ()), ('SELECT 2;', ('--csv', self.db / 'two.csv'))):
            code, said = self.run_sql('SELECT 1;' + sql + 'SELECT 3;', *words)
            self.assertEqual(code, FAILED, said)
            self.assertRegex(said, rf'(?s)\n  statement 1: {took}\n.*  statement 2: NOT FINISHED; {took}\n.*END - NOT DONE')
            self.assertNotIn('statement 3', said, 'nothing is run after it')

    def test_a_file_of_very_many_statements_shows_the_time_of_every_one(self):
        many = MAKE_MINE + 'INSERT INTO mine VALUES (1150, NULL);\n' * 300 + 'SELECT count(*) FROM mine;'
        code, said = self.run_sql(many)
        self.assertEqual(code, DONE, said[-400:])
        shown = re.findall(r'\n  statement (\d+): elapsed', said.split('\nStarted')[1])
        self.assertEqual(shown, [str(number) for number in range(1, 303)])

    def test_a_file_that_fails_part_way_leaves_the_database_as_it_was_and_names_the_statement_and_its_line(self):
        before = everything_in(self.path)
        for last, words in (('INSERT INTO nowhere VALUES (1);', 'no such table: nowhere'),
                            ("INSERT INTO mine VALUES ('text', 'x');", 'cannot store TEXT value in INTEGER column'),
                            ('INSERT INTO mine VALUES (77, NULL);', 'FOREIGN KEY constraint failed'),
                            ('CREATE TABLE draw (a);', 'table draw already exists'), ('SELEC 1;', 'syntax error'),
                            ("SELECT 'never closed", 'unrecognized token')):
            code, said = self.run_sql(MAKE_MINE + "INSERT INTO mine VALUES (1150, 'x');\n\n" + last)
            self.assertEqual(code, FAILED, said)
            self.assertIn('statement 3 (line 4: "', said)
            self.assertIn(words, said)
            self.assertIn('the database is as it was before', said)
            self.assert_as_it_was(before)

    def test_a_file_with_transaction_control_an_attach_or_a_fixed_setting_is_refused_there_and_nothing_is_kept(self):
        before = everything_in(self.path)
        for statement in ('BEGIN', 'COMMIT', 'END', 'ROLLBACK', 'SAVEPOINT s', 'RELEASE s',
                          f"ATTACH '{self.db / 'other.sqlite'}' AS other", 'DETACH main', 'PRAGMA foreign_keys = OFF',
                          'PRAGMA journal_mode = WAL', 'PRAGMA main.Journal_Mode(DELETE)', 'PRAGMA synchronous = OFF'):
            code, said = self.run_sql(MAKE_MINE + statement + ';\nCREATE TABLE after (a);')
            self.assertEqual(code, FAILED, statement + said)
            self.assertIn('statement 2 (line 2:', said)
            self.assertIn('in one transaction of its own', said)
            self.assert_as_it_was(before)
        self.assertFalse((self.db / 'other.sqlite').exists())
        code, said = self.run_sql(MAKE_MINE + 'VACUUM;')
        self.assertEqual(code, FAILED, said)
        self.assert_as_it_was(before)

    def test_a_triggers_own_begin_and_end_and_a_setting_read_or_free_to_change_are_not_refused(self):
        code, said = self.run_sql(MAKE_MINE + 'CREATE TRIGGER mine_after AFTER INSERT ON mine BEGIN SELECT 1; END;\n'
                                  'PRAGMA foreign_keys;\nPRAGMA defer_foreign_keys = ON;\n'
                                  'INSERT INTO mine VALUES (9999, NULL);\nDELETE FROM mine;')
        self.assertEqual(code, DONE, said)

    def test_a_reference_left_without_its_parent_at_the_end_stops_it_and_the_table_is_named(self):
        before = everything_in(self.path)
        code, said = self.run_sql(MAKE_MINE + 'PRAGMA defer_foreign_keys = ON;\nINSERT INTO mine VALUES (9999, NULL);')
        self.assertEqual(code, FAILED, said)
        self.assertIn('a row of the table mine (rowid 1) refers to a row of draw that is not there', said)
        self.assert_as_it_was(before)

    def test_a_view_the_file_makes_must_work_here_and_an_unfinished_one_elsewhere_stops_nothing(self):
        before = everything_in(self.path)
        code, said = self.run_sql('CREATE VIEW carried AS SELECT no_such_field FROM draw;')
        self.assertEqual(code, FAILED, said)
        self.assertIn('the view carried, which the file makes, cannot be used', said)
        self.assert_as_it_was(before)
        with sqlite3.connect(self.path) as other:
            other.execute('CREATE VIEW unfinished AS SELECT * FROM not_yet_made')
        other.close()
        code, said = self.run_sql(MAKE_MINE + 'CREATE VIEW fine AS SELECT * FROM mine;')
        self.assertEqual(code, DONE, said)
        code, said = self.run_sql('DROP VIEW fine; CREATE VIEW fine AS SELECT nothing_here FROM mine;')
        self.assertEqual(code, FAILED, 'a view made again is one the file made: ' + said)

    def test_a_view_made_again_word_for_word_is_tried_for_what_it_reads_may_have_changed(self):
        view = 'CREATE VIEW v AS SELECT a FROM t'
        with sqlite3.connect(self.path) as other:
            other.execute('CREATE TABLE t (a INTEGER)')
            other.execute(view)
            other.execute('CREATE VIEW unfinished AS SELECT * FROM not_yet_made')
        other.close()
        before = everything_in(self.path)
        again = f'DROP VIEW v; DROP TABLE t; CREATE TABLE t (b INTEGER); {view};'
        for shadow in ('', ' CREATE TEMP VIEW V AS SELECT 1 AS a; CREATE TEMP TABLE u (a);'):
            code, said = self.run_sql(again + shadow)
            self.assertEqual(code, FAILED, said)
            self.assertIn('the view v, which the file makes, cannot be used', said)
            self.assert_as_it_was(before)
        self.assertEqual(self.run_sql(again.replace('(b INTEGER)', '(a INTEGER)'))[0], DONE)
        self.assertEqual(self.run_sql('CREATE VIEW w AS SELECT * FROM nowhere; DROP VIEW w;')[0], DONE,
                         'a view the file made and did not leave there is not tried')
        self.assertEqual(self.run_sql('CREATE TEMP VIEW unfinished AS SELECT * FROM t; CREATE TABLE x (a);')[0], DONE,
                         'his unfinished view of that name in the database is not one the file made')

    def test_a_reference_broken_before_the_file_ran_stops_a_change_and_lets_a_repair_through(self):
        self.assertEqual(self.run_sql(MAKE_MINE)[0], DONE)
        with sqlite3.connect(self.path) as other:           # another program, with foreign keys off
            other.execute("INSERT INTO mine VALUES (9999, 'broken')")
        other.close()
        code, said = self.run_sql('CREATE TABLE more (a);')
        self.assertEqual(code, FAILED)
        self.assertIn('a row of the table mine (rowid 1) refers to a row of draw that is not there', said)
        self.assertEqual(self.run_sql('SELECT * FROM mine;')[0], DONE, 'a question repairs nothing and is not stopped')
        self.assertEqual(self.run_sql('DELETE FROM mine WHERE a = 9999; CREATE TABLE more (a);')[0], DONE)

    def test_a_commit_that_fails_keeps_nothing(self):
        other = sqlite3.connect(self.path, isolation_level=None)
        self.addCleanup(other.close)
        before = everything_in(self.path)
        other.execute('BEGIN')
        other.execute('SELECT * FROM draw').fetchone()             # a reader holds the file: the commit cannot be made
        real = db_session.open_file

        def impatient(*arguments):
            """The connection as made, but giving up at once rather than after Python's five seconds."""
            database = real(*arguments)
            database.execute('PRAGMA busy_timeout = 0')
            return database
        with mock.patch.object(db_session, 'open_file', side_effect=impatient):
            code, said = self.run_sql(MAKE_MINE + 'SELECT a FROM mine;', '--csv', self.db / 'out.csv')
        self.assertEqual(code, FAILED, said)
        self.assertIn('database is locked', said)
        other.execute('COMMIT')
        self.assert_as_it_was(before)
        self.assertFalse((self.db / 'out.csv').exists(), 'and no CSV is made')

    @unittest.skipIf(sys.platform == 'win32', 'the signal is sent as Linux sends it; on Windows it is pressed by hand')
    def test_ctrl_c_in_a_long_statement_stops_it_and_keeps_nothing(self):
        before = everything_in(self.path)
        kept = signal.signal(signal.SIGINT, signal.default_int_handler)     # a run in the background has it ignored
        self.addCleanup(signal.signal, signal.SIGINT, kept)
        timer = threading.Timer(0.5, os.kill, (os.getpid(), signal.SIGINT))
        timer.start()
        code, said = self.run_sql(MAKE_MINE + 'WITH RECURSIVE n(i) AS (SELECT 1 UNION ALL SELECT i + 1 FROM n) '
                                  'SELECT max(i) FROM n WHERE i < 0;')
        timer.cancel()
        self.assertEqual(code, FAILED)
        self.assertIn('STOPPED by Ctrl+C', said)
        self.assertIn('\n  statement 2: NOT FINISHED; elapsed 000 00:00:0', said, 'and how long it had run')
        self.assert_as_it_was(before)


class TheAnswer(QueryCase):

    def test_an_answer_is_a_table_with_null_a_word_numbers_to_the_right_and_every_row_one_line(self):
        code, said = self.run_sql("SELECT 5 AS n, NULL AS none, '' AS empty, 'a\nb\\\t' AS t, x'00FF' AS b "
                                  "UNION ALL SELECT 1234567, 2.5, 'x', 'y', 'z';")
        self.assertEqual(code, DONE)
        self.assertIn("| n       | none | empty | t       | b       |\n", said)
        self.assertIn("|       5 | NULL |       | a\\nb\\\\t | X'00FF' |\n", said)
        self.assertIn('| 1234567 |  2.5 | x     | y       | z       |\n', said)
        self.assertIn('\n2 rows\n', said)
        self.assertIn('nothing in the database was changed', said)

    def test_an_answer_of_no_rows_and_one_longer_than_a_part_are_whole(self):
        code, said = self.run_sql('SELECT 1 AS a WHERE 0;')
        self.assertIn('| a |', said)
        self.assertIn('\n0 rows\n', said)
        code, said = self.run_sql('WITH RECURSIVE n(i) AS (SELECT 1 UNION ALL SELECT i + 1 FROM n LIMIT 2500) '
                                  'SELECT i FROM n;')
        self.assertIn('2,500 rows', said)
        self.assertEqual(len(re.findall(r'(?m)^\| +\d+ \|$', said)), 2500)

    def test_a_csv_quotes_text_not_numbers_and_tells_null_from_empty(self):
        out = self.db / 'out.csv'
        code, said = self.run_sql("CREATE TABLE t (a, b);\nSELECT 5 AS n, NULL AS \"a \"\"name\", '' AS e, 'it''s \"q\", "
                                  "x' AS t, 0.1 AS r, x'0A' AS b, 'a\nb' AS l;", '--csv', out)
        self.assertEqual(code, DONE, said)
        self.assertEqual(out.read_bytes(), b'"n","a ""name","e","t","r","b","l"\r\n'
                                           b'5,,"","it\'s ""q"", x",0.1,"X\'0A\'","a\nb"\r\n')
        with open(out, newline='', encoding='utf-8') as file:
            self.assertEqual(list(csv.reader(file))[1], ['5', '', '', 'it\'s "q", x', '0.1', "X'0A'", 'a\nb'])
        self.assertIn('1 rows for the CSV file', said)

    def test_a_csv_takes_exactly_one_answer_and_an_earlier_csv_stays_whole_when_nothing_is_kept(self):
        out = self.db / 'out.csv'
        out.write_bytes(b'the earlier one')
        before = everything_in(self.path)
        for sql, words in ((MAKE_MINE + 'SELECT 1; SELECT 2;', 'is a second statement that returns rows'),
                           (MAKE_MINE, 'no statement of the file returned any'),
                           (MAKE_MINE + 'SELECT 1; SELECT * FROM nowhere;', 'no such table')):
            code, said = self.run_sql(sql, '--csv', out)
            self.assertEqual(code, FAILED, said)
            self.assertIn(words, said)
            self.assertEqual(out.read_bytes(), b'the earlier one')
            self.assert_as_it_was(before)
        with mock.patch.object(db_query, 'csv_line', side_effect=OSError('disk full')):
            code, said = self.run_sql(MAKE_MINE + 'SELECT 1;', '--csv', out)
        self.assertEqual(code, FAILED, said)
        self.assertIn('the answer could not be written', said)
        self.assertEqual(out.read_bytes(), b'the earlier one')
        self.assert_as_it_was(before)
        self.assertEqual(self.run_sql('SELECT 1 AS a;', '--csv', out)[0], DONE)
        self.assertEqual(out.read_bytes(), b'"a"\r\n1\r\n', 'an earlier CSV he names is his to replace')

    def test_a_csv_never_replaces_anything_but_a_csv_nor_the_database_nor_the_sql_file_under_any_name(self):
        (self.db / 'my_work.sql').write_bytes(b'saved work')
        (self.db / 'folder.csv').mkdir()
        os.link(self.path, self.db / 'another_name.csv')
        os.link(self.db / 'my_work.sql', self.db / 'innocent.csv')
        before = self.files()
        for name, words in (('my_work.sql', 'is the SQL file itself'), ('innocent.csv', 'is the SQL file itself'),
                            (self.path.name, 'is the database itself'), ('another_name.csv', 'is the database itself'),
                            ('folder.csv', 'not a file whose name ends .csv'), ('nowhere/out.csv', 'there is no folder')):
            code, said = self.run_sql(b'saved work', '--csv', self.db / name, name='my_work.sql')
            self.assertEqual(code, REFUSED, said)
            self.assertIn(words, said)
        (self.db / 'notes.txt').write_bytes(b'his')
        code, said = self.run_sql('SELECT 1;', '--csv', self.db / 'notes.txt')
        self.assertEqual((code, (self.db / 'notes.txt').read_bytes()), (REFUSED, b'his'), said)
        after = self.files()
        self.assertEqual({name: after[name] for name in before}, before)

    def test_an_answer_that_cannot_be_given_its_name_is_left_whole_and_named_and_the_change_is_kept(self):
        out = self.db / 'out.csv'
        with mock.patch.object(db_query.os, 'replace', side_effect=PermissionError('open in another program')):
            code, said = self.run_sql(MAKE_MINE + 'SELECT 7 AS a;', '--csv', out)
        self.assertEqual(code, PART, said)
        left = [name for name in self.files() if name.endswith('.writing')]
        self.assertEqual(len(left), 1)
        self.assertEqual((self.db / left[0]).read_bytes(), b'"a"\r\n7\r\n')
        self.assertIn(left[0], said)
        self.assertEqual(self.query(self.path, 'SELECT count(*) FROM mine'), [(0,)])
        self.assertIn('NOT ALL DONE', said)


class WhatIsSaidAfterTheCommit(QueryCase):
    """Whatever ends a run, what is said is what is so. The file adds a row each time it is run, so a message that
    wrongly called for another run would do harm."""

    ADD = 'INSERT INTO mine VALUES (1150, NULL);'

    def setUp(self):
        super().setUp()
        self.assertEqual(self.run_sql(MAKE_MINE)[0], DONE)

    def rows(self, path=None) -> int:
        """How many rows the owner's table has in the file."""
        return self.query(path or self.path, 'SELECT count(*) FROM mine')[0][0]

    def ended_at(self, words: str, ending: BaseException, *options, sql=ADD) -> tuple:
        """Run the file with a fault raised as the line that holds some words is printed."""
        due = [ending]

        def print_or_end(*what, **more):
            line = ' '.join(map(str, what))
            if words in line and due:
                raise due.pop()
            sys.stdout.write(line + '\n')
        with mock.patch.object(db_query, 'print', print_or_end, create=True):
            return self.run_sql(sql, *options)

    def test_ctrl_c_or_a_fault_after_the_commit_says_that_the_work_is_kept_and_not_to_run_it_again(self):
        for count, ending in enumerate((KeyboardInterrupt(), OSError('the screen is gone')), 1):
            code, said = self.ended_at('run whole', ending)
            self.assertEqual((code, self.rows()), (PART, count), said)
            self.assertIn('its changes ARE KEPT in the database. Do not run the file again before you have looked', said)
            self.assertNotIn('Nothing of the file was kept', said)
        code, said = self.ended_at('nothing in the database was changed', KeyboardInterrupt(), sql='SELECT 1;')
        self.assertEqual(code, PART)
        self.assertIn('It changed nothing in the database.', said)
        self.assertNotIn('Do not run', said)

    def test_ctrl_c_as_the_commit_is_made_says_that_it_cannot_tell(self):
        real = sqlite3.Connection.execute

        class Interrupted(db_session.Session):
            """A connection on which Ctrl+C arrives in the moment after SQLite has made the commit."""
            def execute(self, sql, *more):
                answer = real(self, sql, *more)
                if sql == 'COMMIT':
                    raise KeyboardInterrupt
                return answer
        with mock.patch.object(db_session, 'Session', Interrupted):
            code, said = self.run_sql(self.ADD)
            self.assertEqual((code, self.rows()), (PART, 1), said)
            self.assertIn('cannot tell whether it was. Look in the database before you run the file again', said)
            code, said = self.run_sql(self.ADD, '--memory', '--save')
        self.assertEqual((code, self.rows()), (FAILED, 1), 'in memory it is certain: nothing reached the file')
        self.assertIn('Nothing of the file was kept', said)

    def test_a_csv_is_closed_before_the_commit_so_that_what_closing_finds_wrong_undoes_everything(self):
        before = everything_in(self.path)
        real = open

        def failing(path, mode='r', *more, **options):
            """open, but the new CSV's file cannot be closed once: a full disk seen at the last moment."""
            file = real(path, mode, *more, **options)
            if mode != 'xb':
                return file
            closing = mock.Mock(wraps=file)
            closing.close.side_effect = lambda: (file.close(), (_ for _ in ()).throw(OSError('disk full')))[0]
            closing.__enter__ = lambda _: closing
            closing.__exit__ = lambda *_: file.close()
            return closing
        with mock.patch.object(db_query, 'open', failing, create=True):
            code, said = self.run_sql(self.ADD + ' SELECT 1 AS a;', '--csv', self.db / 'out.csv')
        self.assertEqual(code, FAILED, said)
        self.assertIn('disk full', said)
        self.assertIn('Nothing of the file was kept', said)
        self.assert_as_it_was(before)
        self.assertFalse((self.db / 'out.csv').exists())

    def test_a_csv_that_cannot_be_named_says_where_the_change_is_on_disk_and_in_memory(self):
        sql = self.ADD + ' SELECT 7 AS a;'
        with mock.patch.object(db_query.os, 'replace', side_effect=PermissionError('open elsewhere')):
            code, said = self.run_sql(sql, '--csv', self.db / 'out.csv')
            self.assertEqual((code, self.rows()), (PART, 1), said)
            self.assertIn('What the file changed in the database IS KEPT, so do not run it again', said)
            code, said = self.run_sql(sql, '--csv', self.db / 'out.csv', '--memory')
            self.assertEqual((code, self.rows()), (PART, 1), said)
            self.assertIn('is in memory still, and is kept only by a save below', said)
            self.assertIn('was NOT KEPT: neither --save nor --save-as was given', said)
            self.assertNotIn('IS KEPT', said)
            code, said = self.run_sql('SELECT 7 AS a;', '--csv', self.db / 'out.csv')
            self.assertNotIn('KEPT', said, 'nothing was changed, so nothing is said of it')
        code, said = self.ended_at('SAVED: the answer', KeyboardInterrupt(), '--csv', self.db / 'out.csv', sql=sql)
        self.assertEqual((code, self.rows()), (PART, 2), said)
        self.assertIn('its changes ARE KEPT', said)

    def test_ctrl_c_around_a_save_from_memory_says_what_was_saved(self):
        real = db_session.save
        code, said = self.ended_at('run whole', KeyboardInterrupt(), '--memory', '--save')
        self.assertEqual((code, self.rows()), (PART, 0), said)
        self.assertIn('run whole in memory, and nothing was saved: the database file is as it was before', said)
        with mock.patch.object(db_session, 'save', side_effect=KeyboardInterrupt):
            code, said = self.run_sql(self.ADD, '--memory', '--save')
        self.assertEqual((code, self.rows()), (PART, 0), said)
        self.assertIn('stopped while it was being saved', said)
        self.assertIn('Look there, and for a new file beside it, before you run the file again', ' '.join(said.split()))
        with mock.patch.object(db_session, 'save_as', side_effect=KeyboardInterrupt):
            said = self.run_sql(self.ADD, '--memory', '--save-as', str(self.db / 'new.sqlite'))[1]
        self.assertIn(f'Look there, and for {self.db / "new.sqlite"}, before', ' '.join(said.split()))
        with mock.patch.object(db_session, 'save', side_effect=lambda *_: (real(*_), (_ for _ in ()).throw(KeyboardInterrupt))):
            code, said = self.run_sql(self.ADD, '--memory', '--save')
        self.assertEqual((code, self.rows()), (PART, 1), said)
        self.assertIn(f'the work is SAVED in {self.path}', said)
        code, said = self.ended_at('DB_QUERY - END - done', KeyboardInterrupt(), '--memory', '--save')
        self.assertEqual((code, self.rows()), (PART, 2), said)
        self.assertIn(f'the work is SAVED in {self.path}', said)


    def test_a_save_that_is_made_and_cannot_be_announced_is_said_to_be_saved_and_is_not_made_again(self):
        new = self.db / 'new.sqlite'
        real = {name: getattr(db_session, name) for name in ('save', 'save_as')}
        files = sorted(path.name for path in self.db.iterdir())
        for name, options, kept in (('save', ('--save',), self.path), ('save_as', ('--save-as', str(new)), new)):
            for ending in (OSError('the screen is gone'), KeyboardInterrupt()):
                new.unlink(missing_ok=True)
                before, due = self.rows(), [ending]

                def say(line):
                    if 'SAVED' in line and due:
                        raise due.pop()
                    sys.stdout.write(line + '\n')
                with mock.patch.object(db_session, name, lambda *given: real[name](*given, say=say)):
                    code, said = self.run_sql(self.ADD, '--memory', *options)
                with self.subTest(name=name, ending=ending):
                    self.assertEqual((code, due), (PART, []), said)
                    flat = ' '.join(said.split())
                    self.assertIn(f'the work is SAVED in {kept}. Do not run the file again before you have looked', flat)
                    self.assertNotIn('NOTHING WAS SAVED', flat)
                    self.assertNotIn('NOT SAVED', flat)
                    self.assertEqual(self.rows(), before + (kept == self.path), 'one insertion, made once')
                    with contextlib.closing(sqlite3.connect(kept)) as database:
                        self.assertEqual(database.execute('SELECT count(*) FROM mine').fetchone()[0], before + 1)
                    self.assertEqual(sorted(path.name for path in self.db.iterdir()),
                                     sorted(set(files) | {kept.name}), 'no other file is made, and none is left')

    def test_a_companion_beside_the_name_to_save_as_is_refused_before_anything_is_run(self):
        left = self.db / 'new.sqlite-wal'
        left.write_bytes(b'another\'s')
        code, said = self.run_sql(self.ADD, '--memory', '--save-as', str(self.db / 'new.sqlite'))
        self.assertEqual(code, REFUSED, said)
        self.assertIn('lies a companion file', said)
        self.assertNotIn('DB_QUERY - START', said)
        self.assertEqual(left.read_bytes(), b'another\'s')


class ReadOnlyAndMemory(QueryCase):

    def test_readonly_refuses_every_change_an_attach_and_the_way_out_of_it_on_the_file_and_in_memory(self):
        before = self.path.read_bytes()
        for extra in ((), ('--memory',)):
            for statement in ('CREATE TABLE mine (a)', 'INSERT INTO draw VALUES (9999, 0)', 'DELETE FROM build',
                              'UPDATE draw SET drw_has_drawn_results = 0', 'DROP TABLE dictionary',
                              f"ATTACH '{self.db / 'other.sqlite'}' AS other", 'PRAGMA query_only = OFF',
                              "SELECT load_extension('x')"):
                code, said = self.run_sql(statement + '; CREATE TABLE after (a);', '--readonly', *extra)
                self.assertEqual(code, FAILED, statement + said)
                self.assertIn('statement 1 ', said)
            code, said = self.run_sql('SELECT max(drw_number) AS last FROM draw;', '--readonly', *extra)
            self.assertEqual(code, DONE, said)
            self.assertIn(str(LAST_DRAW + 1), said)
        self.assertEqual(self.path.read_bytes(), before)
        self.assertFalse((self.db / 'other.sqlite').exists())

    def test_options_that_do_not_go_together_and_words_it_does_not_know_are_refused_before_anything(self):
        before = self.path.read_bytes()
        new = str(self.db / 'new.sqlite')
        for options, words in ((('--readonly', '--memory', '--save'), 'refused with --readonly'),
                               (('--readonly', '--memory', '--save-as', new), 'refused with --readonly'),
                               (('--save',), 'give --memory with it'), (('--save-as', new), 'give --memory with it'),
                               (('--memory', '--save', '--save-as', new), 'choose one'), (('--sav',), 'Usage:'),
                               (('--csv',), 'Usage:'), (('another',), 'Usage:'),
                               (('--memory', '--save-as', str(self.path)), 'already there'),
                               (('--memory', '--save-as', new, '--csv', new), 'both name')):
            code, said = self.run_sql(MAKE_MINE, *options)
            self.assertEqual(code, REFUSED, said)
            self.assertIn(words, said)
        for words in ([], [GAME]):
            self.assertEqual(printed(db_query.main, words, self.made)[0], REFUSED)
        for sql, words in (('-- only words\n', 'holds no SQL statement'), (b'SELECT \xff;', 'not UTF-8 text at byte 8'),
                           ("SELECT 1;\nSELECT 'a\0b';", 'holds a NUL character on line 2')):
            code, said = self.run_sql(sql)
            self.assertEqual(code, REFUSED)
            self.assertIn(words, said)
        code, said = printed(db_query.main, [GAME, str(self.db / 'absent.sql')], self.made)
        self.assertEqual(code, REFUSED)
        self.assertIn('cannot be read', said)
        self.assertEqual(self.path.read_bytes(), before)

    def test_memory_is_kept_only_with_a_save_and_never_after_an_error(self):
        before = self.path.read_bytes()
        code, said = self.run_sql(MAKE_MINE, '--memory')
        self.assertEqual((code, self.path.read_bytes()), (DONE, before))
        self.assertIn('was NOT KEPT: neither --save nor --save-as was given', said)
        self.assertNotIn('NOT KEPT', self.run_sql('SELECT 1;', '--memory')[1])
        for save in (('--save',), ('--save-as', self.db / 'new.sqlite')):
            code, said = self.run_sql(MAKE_MINE + 'SELECT * FROM nowhere;', '--memory', *save)
            self.assertEqual((code, self.path.read_bytes()), (FAILED, before), said)
        self.assertFalse((self.db / 'new.sqlite').exists())
        code, said = self.run_sql(MAKE_MINE, '--memory', '--save-as', self.db / 'new.sqlite')
        self.assertEqual((code, self.path.read_bytes()), (DONE, before), said)
        self.assertEqual(self.query(self.db / 'new.sqlite', 'SELECT count(*) FROM mine'), [(0,)])
        self.assertEqual(self.run_sql(MAKE_MINE, '--memory', '--save')[0], DONE)
        self.assertEqual(self.query(self.path, 'SELECT count(*) FROM mine'), [(0,)])

    def test_a_save_that_fails_after_the_file_ran_is_said_plainly_with_its_own_exit_code(self):
        before = self.path.read_bytes()
        with mock.patch.object(db_session, 'sound_copy', side_effect=db_session.DatabaseRefused('the disk is full')):
            code, said = self.run_sql(MAKE_MINE, '--memory', '--save')
        self.assertEqual((code, self.path.read_bytes()), (PART, before))
        self.assertIn('NOT SAVED: the disk is full', said)
        self.assertIn('The work done in memory is gone with this command', said)


class TheForm(unittest.TestCase):

    def test_the_new_files_are_in_their_form_and_within_their_widths_and_the_launcher_is_plain(self):
        faults = file_form.faults_of_files(REPOSITORY_ROOT, list(NEW_FILES))
        self.assertEqual(faults, [], '\n' + file_form.describe(faults))
        for path in NEW_FILES:
            limit = 140 if path.startswith('tests/') else 120
            lines = (REPOSITORY_ROOT / path).read_bytes().decode('utf-8').split('\r\n')
            self.assertEqual([number for number, line in enumerate(lines, 1) if len(line) > limit], [], path)
        bat = (REPOSITORY_ROOT / 'DB' / 'DB_QUERY.bat').read_bytes()
        self.assertTrue(bat.isascii())
        self.assertIn(b'"%PY%" -I -B -u "%TOOL%" %*\r\nexit /b %ERRORLEVEL%\r\n', bat)

    def test_started_as_its_launcher_starts_it_the_program_finds_its_own_modules_and_refuses_a_folder_not_a_tree(self):
        with tempfile.TemporaryDirectory() as folder:
            for name in ('src/research', 'src/methods/_common', 'infrastructure', 'DB/system'):
                shutil.copytree(REPOSITORY_ROOT / name, Path(folder) / name, ignore=shutil.ignore_patterns('__pycache__'))
            sql = Path(folder) / 'my.sql'
            sql.write_bytes(b'SELECT 1;')
            done = subprocess.run([sys.executable, '-I', '-B', '-u', str(Path(folder) / 'DB/system/db_query.py'), GAME, str(sql)],
                                  capture_output=True, cwd=folder, encoding='utf-8')
            self.assertEqual((done.returncode, done.stderr), (REFUSED, ''), done.stdout)
            self.assertIn('there is no settings file here, so this folder is not a tree', done.stdout)
            self.assertEqual([path for path in Path(folder).rglob('__pycache__')], [], 'no cache is written')


if __name__ == '__main__':
    unittest.main()
