"""Tests of DB_SAVE (R-052): the schema, a table, everything, or the owner's own work, and that work in a newer build.

The tests hold the rules of doc/Predictive_Randomness_R052_Model_And_Loader_Design_v0_8.md (RAT-193), section 8, and of
the Delivery and Working design's section 4, command 3, on invented databases, through the commands themselves.

Which of the project's own modules it uses
    db_save, db_query, db_session (DB/system/)    the code under test, and the command that loads what it writes
    file_form (deploy/)                           the project's checker of a file's form
    db_fixtures (tests/)                          the invented databases

What uses it
    The project's test suite.
"""
import csv
import math
import random
import sqlite3
import struct
import sys
import unittest
from pathlib import Path
from unittest import mock

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
for _folder in ('src', 'src/methods', '.', 'DB/system', 'infrastructure/deploy', 'tests'):
    if str(REPOSITORY_ROOT / _folder) not in sys.path:
        sys.path.insert(0, str(REPOSITORY_ROOT / _folder))

import db_query                                             # noqa: E402  (after the path lines above)
import db_save                                              # noqa: E402
import file_form                                            # noqa: E402
from db_fixtures import LAST_DRAW, LATER_STAMP, DatabaseCase, everything_in, printed, small_database      # noqa: E402

DONE, REFUSED, FAILED = 0, 2, 3
NEW_FILES = ('DB/DB_SAVE.bat', 'DB/system/db_save.py', 'tests/test_research_db_save.py')
# The owner's own work: every kind of object, names that need quoting, keys to the data's tables and among his own (a
# table whose rows refer to one made after it, and one that refers to itself), and a trigger that must not fire while
# the rows go in.
HIS_OBJECTS = '''
CREATE TABLE child (id INTEGER PRIMARY KEY, parent_id INTEGER REFERENCES parent (id), draw INTEGER REFERENCES draw (drw_number));
CREATE TABLE parent (id INTEGER PRIMARY KEY, above INTEGER REFERENCES parent (id), note TEXT) STRICT;
CREATE TABLE "my ""odd"" table; --" ("a field", [select] ANY, "é" TEXT);
CREATE TABLE any_value (v ANY, w ANY) STRICT;
CREATE TABLE numbered (id INTEGER PRIMARY KEY AUTOINCREMENT, a TEXT);
CREATE TABLE made (a INTEGER, twice INTEGER GENERATED ALWAYS AS (a * 2) STORED, thrice INTEGER AS (a * 3));
CREATE TABLE by_key (k TEXT PRIMARY KEY, rowid TEXT) WITHOUT ROWID;
CREATE TABLE emptied (id INTEGER PRIMARY KEY AUTOINCREMENT);
CREATE TABLE plain (rowid TEXT, a);
CREATE TABLE trail (what TEXT);
CREATE UNIQUE INDEX parent_note ON parent (note) WHERE note IS NOT NULL;
CREATE INDEX on_a_supplied_table ON draw (drw_has_drawn_results);
CREATE VIEW drawn_parents AS SELECT p.id, d.drw_number FROM parent AS p JOIN child AS c ON c.parent_id = p.id
  JOIN draw AS d ON d.drw_number = c.draw WHERE d.drw_has_drawn_results = 1 -- the drawn ones only
;
CREATE VIEW over_a_view AS SELECT count(*) AS n FROM drawn_parents;
CREATE TRIGGER parent_added AFTER INSERT ON parent BEGIN INSERT INTO trail VALUES ('added ' || new.id); END;
INSERT INTO parent VALUES (2, NULL, 'top'), (1, 2, 'it''s "one"');
INSERT INTO child VALUES (1, 1, 1150), (2, 2, 1161), (3, NULL, NULL);
INSERT INTO numbered (a) VALUES ('x'), ('y'), ('z');
DELETE FROM numbered WHERE id = 3;
INSERT INTO emptied DEFAULT VALUES; DELETE FROM emptied;
INSERT INTO made (a) VALUES (5), (NULL);
INSERT INTO by_key VALUES ('b', 'one'), ('a', 'two');
INSERT INTO plain VALUES ('third', 3), ('first', 1), ('second', 2);
CREATE INDEX plain_covering ON plain (a, rowid);
'''
# The stamp of one more small database, in which none of his names has ever been.
FRESH_STAMP = '20261224_101500002'
VALUES = [None, '', 'plain', "it's; -- not a comment", 'line\r\nends\nand\ttabs\x01\x7f', 'back\\slash \\u0041', 'both \\u0041\n\\', 'a\0b',
          '\0', 'caf\u00e9 \U0001f30d \u2028', '\ufeffbegins', "NULL", '5', b'', b'\x00\xff', 0, -1, 2 ** 63 - 1, -2 ** 63, 0.1,
          -0.1, 5.0, 1e300, 5e-324, 1.7976931348623157e308, math.pi, math.inf, -math.inf, 1e16, 123456789012345680.0]


class SaveCase(DatabaseCase):
    """A small database with the owner's work in it, and a newer build to carry it to."""

    def setUp(self):
        super().setUp()
        with sqlite3.connect(self.path) as database:
            database.executescript('PRAGMA foreign_keys = ON;' + HIS_OBJECTS)
            database.executemany('INSERT INTO any_value VALUES (?, ?)', [(value, value) for value in VALUES])
            database.executemany('INSERT INTO "my ""odd"" table; --" VALUES (?, ?, ?)', [(1, 2.5, 'x'), (None, b'y', None)])
            database.execute("INSERT INTO any_value VALUES (CAST(X'FFFE' AS TEXT), 'not UTF-8')")
        database.close()
        self.newer = small_database(self.db, last_draw=LAST_DRAW + 1, stamp=LATER_STAMP)

    def save(self, *words) -> tuple:
        """Run DB_SAVE on the older database. Returns (exit code, what it printed, its wrapped lines joined as well)."""
        code, said = printed(db_save.main, [str(self.path), *map(str, words)], self.made)
        return code, said + '\n' + ' '.join(said.split())

    def load(self, path: Path, into: Path) -> tuple:
        """Run DB_QUERY with a file on a database."""
        code, said = printed(db_query.main, [str(into), str(path)], self.made)
        return code, said + '\n' + ' '.join(said.split())


class HisOwnWork(SaveCase):

    def test_a_save_that_was_begun_and_fails_shows_its_times_and_one_refused_before_it_began_does_not(self):
        with mock.patch.object(db_save, 'save_schema', side_effect=sqlite3.OperationalError('planted')):
            code, said = self.save('SCHEMA', self.db / 's.sql')
        self.assertEqual(code, REFUSED, said)
        self.assertRegex(said, r'REFUSED: SQLite says "planted".*\nStarted .*; ended .*; elapsed \d{3} ')
        code, said = self.save('NOTHING')
        self.assertEqual(code, REFUSED, said)
        self.assertNotIn('elapsed', said)

    def test_his_work_arrives_in_a_newer_build_exactly_every_object_and_every_value_by_its_kind(self):
        before = self.path.read_bytes()
        work = self.db / 'my_work.sql'
        code, said = self.save('MINE', work)
        self.assertEqual(code, DONE, said)
        self.assertEqual(self.path.read_bytes(), before, 'and the older database is not changed')
        rows = [line for line in work.read_bytes().decode('utf-8').split('\r\n') if line.startswith('INSERT INTO')]
        self.assertEqual([row for row in rows if not row.endswith(');') or min(row) < ' ' or '\x7f' in row], [],
                         'every row is one line, with no control character in it')
        self.assertEqual(sum('any_value' in row for row in rows), len(VALUES) + 1)
        code, said = self.load(work, self.newer)
        self.assertEqual(code, DONE, said)
        his = "name NOT IN (SELECT sob_name FROM supplied_object) AND sql IS NOT NULL AND name NOT LIKE 'sqlite%'"
        objects = f'SELECT type, name, tbl_name, sql FROM sqlite_master WHERE {his} ORDER BY type, name'
        self.assertEqual(self.query(self.newer, objects), self.query(self.path, objects))
        tables = [name for kind, name, _, _ in self.query(self.path, objects) if kind == 'table']
        self.assertEqual(len(tables), 10)
        for table in tables:
            name = db_query.quoted_name(table)
            for ask in (f'SELECT count(*) FROM {name}', f'SELECT * FROM {name}'):
                if table != 'any_value':
                    self.assertEqual(self.query(self.newer, ask), self.query(self.path, ask), table)
        exact = "SELECT typeof(v), hex(v), CASE typeof(v) WHEN 'real' THEN v END, length(v) FROM any_value ORDER BY rowid"
        self.assertEqual(self.query(self.newer, exact), self.query(self.path, exact))
        self.assertEqual(len(self.query(self.newer, exact)), len(VALUES) + 1)
        numbers = 'SELECT name, seq FROM sqlite_sequence ORDER BY name'
        self.assertEqual(self.query(self.newer, numbers), [('emptied', 1), ('numbered', 3)])
        self.assertEqual(self.query(self.newer, numbers), self.query(self.path, numbers))
        self.assertEqual(self.query(self.newer, 'SELECT count(*) FROM trail'), [(2,)], 'the trigger did not fire again')
        self.assertEqual(self.query(self.newer, 'SELECT * FROM drawn_parents ORDER BY 1'), [(1, 1150), (2, 1161)],
                         'a carried view reads the new data: draw 1161 is drawn there')
        self.assertEqual(self.query(self.path, 'SELECT * FROM drawn_parents'), [(1, 1150)])
        self.assertEqual(self.query(self.newer, 'PRAGMA foreign_key_check'), [])
        self.assertEqual(self.query(self.newer, 'PRAGMA integrity_check'), [('ok',)])

    def test_every_decimal_is_written_so_that_sqlite_reads_the_very_same_back(self):
        chance = random.Random(20261224)
        values = [value for value in (struct.unpack('<d', chance.randbytes(8))[0] for _ in range(4000)) if value == value]
        with sqlite3.connect(self.path) as database:
            database.execute('CREATE TABLE decimals (a REAL)')
            database.executemany('INSERT INTO decimals VALUES (?)', [(value,) for value in values])
        database.close()
        self.assertEqual(self.save('MINE', self.db / 'w.sql')[0], DONE)
        self.assertEqual(self.load(self.db / 'w.sql', self.newer)[0], DONE)
        found = [value for value, in self.query(self.newer, 'SELECT a FROM decimals ORDER BY rowid')]
        self.assertEqual([struct.pack('<d', value) for value in found], [struct.pack('<d', value) for value in values])

    def test_the_rows_are_in_the_order_of_their_hidden_numbers_whatever_order_sqlite_would_read_them_in(self):
        with sqlite3.connect(self.path) as database:
            database.execute('PRAGMA reverse_unordered_selects = ON')
            found = [row for row in db_save.row_statements(database, 'plain')]
        database.close()
        self.assertEqual([row[row.index('VALUES'):] for row in found],
                         ["VALUES ('third', 3);", "VALUES ('first', 1);", "VALUES ('second', 2);"])

    def test_a_table_as_wide_as_the_reports_is_carried(self):
        with sqlite3.connect(self.path) as database:
            database.execute(f'CREATE TABLE wide ({", ".join(f"field_{number} REAL" for number in range(700))})')
            database.execute(f'INSERT INTO wide VALUES ({", ".join("0.5" for _ in range(700))})')
        database.close()
        self.assertEqual(self.save('MINE', self.db / 'w.sql')[0], DONE)
        self.assertEqual(self.load(self.db / 'w.sql', self.newer)[0], DONE)
        self.assertEqual(self.query(self.newer, 'SELECT * FROM wide'), [(0.5,) * 700])

    def test_it_says_which_is_history_which_reads_new_data_and_what_is_not_carried_on_the_screen_and_in_the_file(self):
        code, said = self.save('MINE', self.db / 'w.sql')
        head = ' '.join(line.lstrip('- ') for line in (self.db / 'w.sql').read_text(encoding='utf-8').split('\n')
                        if line.startswith('--'))
        for words in ('Tables, which are HISTORY', 'Views, which read the NEW data', 'over_a_view',
                      'Triggers, carried as written and not tried: parent_added', 'rows you added or changed in supplied tables',
                      'any change to a supplied table\'s or view\'s own definition'):
            self.assertIn(words, said)
            self.assertIn(words, ' '.join(head.split()))
        self.assertIn('Your own work: 16 objects', said)
        self.assertIn(self.path.name, head)

    def test_a_name_taken_or_a_parent_gone_stops_the_load_by_name_and_the_newer_build_is_as_it_was(self):
        self.save('MINE', self.db / 'w.sql')
        before = everything_in(self.newer)
        text = (self.db / 'w.sql').read_bytes()
        for change, words in ((lambda: b'CREATE VIEW parent AS SELECT 1;' + text, 'already'),
                              (lambda: text.replace(b'(1, 1, 1150)', b'(1, 1, 99)'), 'a row of the table child'),
                              (lambda: text.replace(b'd.drw_number FROM', b'd.gone FROM'), 'no such column: d.gone')):
            (self.db / 'changed.sql').write_bytes(change())
            code, said = self.load(self.db / 'changed.sql', self.newer)
            self.assertEqual(code, FAILED, said)
            self.assertIn(words, said)
            self.assertEqual(everything_in(self.newer), before)
        self.assertEqual(self.load(self.db / 'w.sql', self.newer)[0], DONE)
        self.assertEqual(self.load(self.db / 'w.sql', self.newer)[0], FAILED, 'a second time his own names are taken')

    def test_what_cannot_be_carried_is_said_and_all_offered_and_nothing_is_written(self):
        database = sqlite3.connect(self.path)
        try:
            database.execute('CREATE VIRTUAL TABLE searched USING fts5 (words)')
        except sqlite3.OperationalError:
            self.skipTest('this SQLite has no virtual table to try')
        finally:
            database.close()
        code, said = self.save('MINE', self.db / 'w.sql')
        self.assertEqual(code, REFUSED)
        self.assertIn('searched: a virtual table cannot be carried faithfully', said)
        self.assertIn('ALL', said)
        self.assertFalse((self.db / 'w.sql').exists())
        code, said = self.save('SCHEMA', self.db / 's.sql')
        self.assertEqual(code, DONE)
        self.assertNotIn('searched_content', (self.db / 's.sql').read_text(encoding='utf-8'), 'SQLite makes its own')
        with mock.patch.object(db_save, 'DECIMAL_FORMS', (lambda value: '0.25',)):
            memory = sqlite3.connect(':memory:')
            self.addCleanup(memory.close)
            with self.assertRaisesRegex(db_save.DatabaseRefused, 'cannot be written so that SQLite reads the same back'):
                db_save.literal(memory, 0.1)

    def test_an_object_of_his_that_has_a_supplied_objects_name_but_is_of_another_kind_is_carried(self):
        with sqlite3.connect(self.path) as database:
            database.execute('CREATE TRIGGER draw AFTER INSERT ON child BEGIN INSERT INTO trail VALUES (new.id); END')
        database.close()
        self.assertEqual(self.save('MINE', self.db / 'w.sql')[0], DONE)
        self.assertEqual(self.load(self.db / 'w.sql', self.newer)[0], DONE)
        ask = "SELECT type, tbl_name, sql FROM sqlite_master WHERE name = 'draw' ORDER BY type"
        self.assertEqual(self.query(self.newer, ask), self.query(self.path, ask))
        self.assertEqual(len(self.query(self.newer, ask)), 2, 'the supplied table, and his trigger')

    def test_a_reference_that_only_a_separate_index_makes_possible_is_refused_by_name_and_all_offered(self):
        cases = (('CREATE TABLE p (a, b)', 'CREATE TABLE k (x REFERENCES p (a))', 'CREATE UNIQUE INDEX i ON p (a)', True),
                 ('CREATE TABLE p (a INTEGER PRIMARY KEY, b)', 'CREATE TABLE k (x REFERENCES p (b))',
                  'CREATE UNIQUE INDEX i ON p (b)', True),
                 ('CREATE TABLE p (a UNIQUE, b)', 'CREATE TABLE k (x REFERENCES p (A))', 'CREATE INDEX i ON p (b)', False),
                 ('CREATE TABLE p (a, b, PRIMARY KEY (b, a))', 'CREATE TABLE k (x, y, FOREIGN KEY (x, y) REFERENCES p (a, b))',
                  'CREATE INDEX i ON p (b)', False),
                 ('CREATE TABLE p (a INTEGER PRIMARY KEY)', 'CREATE TABLE k (x REFERENCES p)', 'CREATE INDEX i ON p (a)', False))
        for number, (parent, child, index, refused) in enumerate(cases):
            database = sqlite3.connect(self.path)
            for sql in ('DROP TABLE IF EXISTS k', 'DROP TABLE IF EXISTS p', parent, child, index,
                        'INSERT INTO p (a) VALUES (1)', 'INSERT INTO k (x) VALUES (NULL)'):
                database.execute(sql)
            database.commit()
            database.close()
            code, said = self.save('MINE', self.db / f'w{number}.sql')
            with self.subTest(child=child):
                self.assertEqual(code, REFUSED if refused else DONE, said)
                self.assertEqual((self.db / f'w{number}.sql').exists(), not refused)
                if refused:
                    self.assertIn('k: a FOREIGN KEY refers to fields that are unique only by a separate CREATE UNIQUE INDEX',
                                  said)
                    self.assertIn('ALL', said)

    def test_an_empty_table_with_such_a_reference_is_carried_and_works_and_one_with_no_key_behind_it_is_refused(self):
        with sqlite3.connect(self.path) as database:
            for sql in ('CREATE TABLE p (a, b)', 'CREATE TABLE k (x REFERENCES p (a))', 'CREATE UNIQUE INDEX i ON p (a)',
                        'CREATE TABLE full (z)', 'INSERT INTO full VALUES (5)'):
                database.execute(sql)
        database.close()
        self.assertEqual(self.save('MINE', self.db / 'w.sql')[0], DONE)
        code, said = self.load(self.db / 'w.sql', self.newer)       # with the check of every reference at its end
        self.assertEqual(code, DONE, said)
        with sqlite3.connect(self.newer) as database:
            database.execute('PRAGMA foreign_keys = ON')
            database.execute("INSERT INTO p VALUES (1, 'one')")
            database.execute('INSERT INTO k VALUES (1)')
            with self.assertRaisesRegex(sqlite3.IntegrityError, 'FOREIGN KEY'):
                database.execute('INSERT INTO k VALUES (2)')
            self.assertEqual(database.execute('SELECT * FROM full').fetchall(), [(5,)])
        database.close()
        with sqlite3.connect(self.path) as database:                # the parent's rows alone: SQLite takes none of them
            database.execute("INSERT INTO p VALUES (1, 'one')")     # while the checks are deferred and no index is there
        database.close()
        code, said = self.save('MINE', self.db / 'parent.sql')
        self.assertEqual(code, REFUSED, said)
        self.assertIn('k: a FOREIGN KEY refers to fields that are unique only by a separate CREATE UNIQUE INDEX', said)
        with mock.patch.object(db_save, 'has_rows', return_value=False):
            self.assertEqual(self.save('MINE', self.db / 'parent.sql')[0], DONE)
        # What the refusal spares him, shown on a build that has never had these names, so that nothing else can stop it.
        fresh = small_database(self.db, last_draw=LAST_DRAW + 1, stamp=FRESH_STAMP)
        before, text = everything_in(fresh), (self.db / 'parent.sql').read_bytes().decode('utf-8')
        code, said = self.load(self.db / 'parent.sql', fresh)
        self.assertEqual(code, FAILED, said)
        self.assertRegex(' '.join(said.split()), r'statement \d+ \(line \d+: "INSERT INTO "p".*foreign key mismatch - "k" referencing "p"')
        self.assertEqual(everything_in(fresh), before, 'and nothing of the file was kept')
        index = 'CREATE UNIQUE INDEX i ON p (a);'
        first = text.index('INSERT INTO "p"')
        self.assertEqual((text.count(index), text.index(index) > first), (1, True))
        control = text[:first] + index + '\r\n' + text[first:].replace(index, '')
        (self.db / 'control.sql').write_bytes(control.encode('utf-8'))
        code, said = self.load(self.db / 'control.sql', fresh)
        self.assertEqual(code, DONE, 'the same file with the index first goes in: the missing index is the whole cause\n' + said)
        for wrong in ('CREATE TABLE bad (x REFERENCES draw (drw_has_drawn_results))', 'CREATE TABLE bad (x REFERENCES p (b))'):
            with sqlite3.connect(self.path) as database:
                database.execute('DROP TABLE IF EXISTS bad')
                database.execute(wrong)
            database.close()
            code, said = self.save('MINE', self.db / 'bad.sql')
            self.assertEqual((code, (self.db / 'bad.sql').exists()), (REFUSED, False), said)
            self.assertIn('bad: a FOREIGN KEY refers to fields that nothing makes unique', ' '.join(said.split()))
            self.assertNotIn('separate CREATE UNIQUE INDEX', said)

    def test_a_working_file_that_another_made_is_never_removed(self):
        with mock.patch.object(db_save.db_build, 'stamp_now', return_value='X'):
            other = self.db / 'w.sql.X.writing'
            other.write_bytes(b'another program\'s')
            code, said = self.save('MINE', self.db / 'w.sql')
        self.assertEqual((code, other.read_bytes()), (REFUSED, b'another program\'s'), said)
        self.assertFalse((self.db / 'w.sql').exists())

    def test_a_database_with_nothing_of_his_and_one_without_the_builds_list_are_refused(self):
        code, said = printed(db_save.main, [str(self.newer), 'MINE', str(self.db / 'w.sql')], self.made)
        self.assertEqual(code, REFUSED)
        self.assertIn('there is nothing of yours', ' '.join(said.split()))
        with sqlite3.connect(self.newer) as database:
            database.execute('DROP TABLE supplied_object')
        database.close()
        code, said = printed(db_save.main, [str(self.newer), 'MINE', str(self.db / 'w.sql')], self.made)
        self.assertIn('cannot be told from the supplied', ' '.join(said.split()))
        self.assertFalse((self.db / 'w.sql').exists())


class TheOtherThree(SaveCase):

    def test_the_schema_alone_makes_the_same_empty_database(self):
        self.assertEqual(self.save('SCHEMA', self.db / 's.sql')[0], DONE)
        with sqlite3.connect(self.path) as database:
            database.execute('VACUUM')                          # which puts the objects in the order of their kinds
        blank = sqlite3.connect(':memory:')
        self.addCleanup(blank.close)
        blank.executescript((self.db / 's.sql').read_bytes().decode('utf-8'))
        ask = "SELECT type, name, sql FROM sqlite_master WHERE name NOT LIKE 'sqlite%' ORDER BY type, name"
        self.assertEqual(blank.execute(ask).fetchall(), database.execute(ask).fetchall())
        for setting in ('application_id', 'user_version'):
            self.assertEqual(blank.execute(f'PRAGMA {setting}').fetchone(), database.execute(f'PRAGMA {setting}').fetchone())
        self.assertEqual(blank.execute('SELECT count(*) FROM draw').fetchone(), (0,))
        database.close()

    def test_a_table_or_a_view_is_a_csv_with_its_headings_in_any_case_of_its_name(self):
        for name, headings, rows in (('PARENT', ['id', 'above', 'note'], 2), ('drawn_parents', ['id', 'drw_number'], 1),
                                     ('my "odd" table; --', ['a field', 'select', '\u00e9'], 2),
                                     ('draw', ['drw_number', 'drw_has_drawn_results'], 18)):
            out = self.db / 'out.csv'
            code, said = self.save('table', name, out)
            self.assertEqual(code, DONE, said)
            with open(out, newline='', encoding='utf-8') as file:
                found = list(csv.reader(file))
            self.assertEqual((found[0], len(found) - 1), (headings, rows))
            out.unlink()
        self.save('TABLE', 'parent', self.db / 'p.csv')
        self.assertEqual((self.db / 'p.csv').read_bytes(), b'"id","above","note"\r\n1,2,"it\'s ""one"""\r\n2,,"top"\r\n')
        code, said = self.save('TABLE', 'nowhere', self.db / 'n.csv')
        self.assertEqual(code, REFUSED)
        self.assertIn('has no table or view named nowhere', said)
        self.assertFalse((self.db / 'n.csv').exists())

    def test_all_is_a_sound_second_file_even_while_the_first_is_in_use(self):
        writer = sqlite3.connect(self.path, isolation_level=None)
        self.addCleanup(writer.close)
        writer.execute('BEGIN IMMEDIATE')
        writer.execute("INSERT INTO trail VALUES ('not committed')")
        code, said = self.save('ALL', self.db / 'whole.sqlite')
        self.assertEqual(code, DONE, said)
        writer.execute('ROLLBACK')
        self.assertEqual(everything_in(self.db / 'whole.sqlite'), everything_in(self.path))
        self.assertEqual(self.query(self.db / 'whole.sqlite', 'PRAGMA integrity_check'), [('ok',)])

    def test_with_no_name_given_a_new_one_is_made_in_db_and_no_file_is_ever_written_over(self):
        before = self.files()
        for words, form in ((('SCHEMA',), r'SCHEMA_POWERBALL_d1160_\d{8}_\d{9}\.sql'),
                            (('ALL',), r'DB_POWERBALL_d1160_\d{8}_\d{9}\.sqlite'),
                            (('MINE',), r'MY_WORK_POWERBALL_d1160_\d{8}_\d{9}\.sql'),
                            (('TABLE', 'my "odd" table; --'), r'TABLE_my__odd__table_+POWERBALL_d1160_\d{8}_\d{9}\.csv')):
            code, said = self.save(*words)
            self.assertEqual(code, DONE, said)
            new = [name for name in self.files() if name not in before]
            self.assertEqual(len(new), 1, new)
            self.assertRegex(new[0], f'^{form}$')
            self.assertIn(new[0], said)
            (self.db / new[0]).unlink()
        (self.db / 'kept.sql').write_bytes(b'his')
        for words in (('SCHEMA',), ('ALL',), ('MINE',), ('TABLE', 'draw')):
            code, said = self.save(*words, self.db / 'kept.sql')
            self.assertEqual((code, (self.db / 'kept.sql').read_bytes()), (REFUSED, b'his'), said)
            self.assertIn('never written over', said)
        self.assertEqual(sorted(self.files()), sorted([*before, 'kept.sql']))

    def test_words_that_do_not_say_one_of_the_four_and_a_write_that_fails_leave_no_file(self):
        before = self.files()
        for words in ((), ('EVERYTHING',), ('TABLE',), ('ALL', 'one', 'two'), ('TABLE', 'draw', 'a.csv', 'b.csv')):
            code, said = self.save(*words)
            self.assertEqual(code, REFUSED)
            self.assertIn('Usage:', said)
        self.assertEqual(printed(db_save.main, [], self.made)[0], REFUSED)
        for words in (('MINE',), ('SCHEMA',), ('TABLE', 'draw')):
            with mock.patch.object(db_save.db_writer, 'name_it', side_effect=OSError('disk full')):
                code, said = self.save(*words, self.db / 'w.out')
            self.assertEqual(code, REFUSED)
            self.assertIn('nothing was saved', said)
        self.assertEqual(self.files(), before)


class TheForm(unittest.TestCase):

    def test_the_new_files_are_in_their_form_and_within_their_widths_and_the_launcher_is_plain(self):
        faults = file_form.faults_of_files(REPOSITORY_ROOT, list(NEW_FILES))
        self.assertEqual(faults, [], '\n' + file_form.describe(faults))
        for path in NEW_FILES:
            limit = 140 if path.startswith('tests/') else 120
            lines = (REPOSITORY_ROOT / path).read_bytes().decode('utf-8').split('\r\n')
            self.assertEqual([number for number, line in enumerate(lines, 1) if len(line) > limit], [], path)
        bat = (REPOSITORY_ROOT / 'DB' / 'DB_SAVE.bat').read_bytes()
        self.assertTrue(bat.isascii())
        self.assertIn(b'"%PY%" -I -B -u "%TOOL%" %*\r\nexit /b %ERRORLEVEL%\r\n', bat)


if __name__ == '__main__':
    unittest.main()
