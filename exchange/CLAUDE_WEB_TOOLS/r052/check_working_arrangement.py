"""R-052 stage 3, paper B: how the owner's own research database and the checked database work together in SQLite.

Run on invented rows in a temporary folder; it reads no tree and no result. It shows, by execution:
  1. his research database open as the main database, the checked database attached read-only beside it;
  2. a table name with no prefix finds the checked table, and his own new table goes to his own file;
  3. the checked database refuses every write while attached read-only;
  4. his table joins to the checked data; a foreign key from his table to a checked table does not work across two
     files (with foreign keys on, SQLite then refuses every row); a stored view of his cannot name a checked
     table, and a TEMP view can;
  5. the same in memory: the checked database copied into memory, his tables made there, saved to his own file
     alone, and found again in a new session;
  6. the whole-copy way (K-1): one file holding everything, with stored views and enforced foreign keys.
Run:  python -I -B exchange/CLAUDE_WEB_TOOLS/r052/check_working_arrangement.py
"""
import hashlib
import sqlite3
import sys
import tempfile
from pathlib import Path

CHECKED = """
CREATE TABLE draw (drw_number INTEGER NOT NULL PRIMARY KEY, drw_has_drawn_results INTEGER NOT NULL) STRICT;
INSERT INTO draw VALUES (1144, 1), (1145, 1), (1146, 0);
"""


def refused(connection, statement: str) -> str:
    """Run a statement that should fail. Returns SQLite's own words, or 'NOT REFUSED'."""
    try:
        with connection:
            connection.execute(statement)
        return 'NOT REFUSED'
    except sqlite3.Error as fault:
        return f'refused ({fault})'


def main() -> int:
    """Run the six demonstrations. Returns 0 if each went as the paper says, else 1."""
    wrong = 0
    with tempfile.TemporaryDirectory() as folder:
        checked, mine, whole = (Path(folder) / name for name in ('checked.sqlite', 'mine.sqlite', 'whole.sqlite'))
        built = sqlite3.connect(checked)
        built.executescript(CHECKED)
        built.close()
        print(f'SQLite {sqlite3.sqlite_version}')
        before = hashlib.sha256(checked.read_bytes()).hexdigest()

        print('\n1 to 4. His database is main; the checked one is attached read-only.')
        session = sqlite3.connect(f'{mine.as_uri()}?mode=rwc', uri=True)     # uri=True lets ATTACH take mode=ro
        session.execute('PRAGMA foreign_keys = ON')
        session.execute('ATTACH DATABASE ? AS checked', (f'{checked.as_uri()}?mode=ro',))
        found = session.execute('SELECT count(*) FROM draw').fetchone()[0]
        print(f'  a name with no prefix finds the checked table: {found} draws')
        session.execute('CREATE TABLE my_note (drw_number INTEGER PRIMARY KEY, note TEXT) STRICT')
        where = session.execute("SELECT name FROM main.sqlite_master WHERE name = 'my_note'").fetchone()
        there = session.execute("SELECT name FROM checked.sqlite_master WHERE name = 'my_note'").fetchone()
        print(f'  his new table is in his own file: {where is not None}; in the checked file: {there is not None}')
        for statement in ('INSERT INTO draw VALUES (9999, 0)', 'DELETE FROM checked.draw',
                          'CREATE TABLE checked.sneak (a INTEGER)', 'DROP TABLE checked.draw'):
            words = refused(session, statement)
            print(f'  a write to the checked database, {statement!r}:\n    {words}')
            wrong += words == 'NOT REFUSED'
        with session:
            session.execute("INSERT INTO my_note VALUES (1145, 'look again')")
        joined = session.execute('SELECT d.drw_number, d.drw_has_drawn_results, n.note FROM draw AS d '
                                 'JOIN my_note AS n USING (drw_number)').fetchall()
        print(f'  his table joined to the checked data: {joined}')
        session.execute('CREATE TABLE my_keyed (drw_number INTEGER PRIMARY KEY REFERENCES draw (drw_number)) STRICT')
        words = refused(session, 'INSERT INTO my_keyed VALUES (1145)')
        print(f'  a table of his with a foreign key to a checked table, given a draw that exists: {words}')
        print('    (SQLite looks for the parent in his own file only: no foreign key works across two files)')
        wrong += words == 'NOT REFUSED'
        session.execute('DROP TABLE my_keyed')
        words = refused(session, 'CREATE VIEW my_view AS SELECT * FROM checked.draw')
        print(f'  a stored view of his that names a checked table: {words}')
        wrong += words == 'NOT REFUSED'
        session.execute('CREATE TEMP VIEW my_view AS SELECT d.drw_number, n.note FROM checked.draw AS d '
                        'LEFT JOIN main.my_note AS n USING (drw_number)')
        print(f'  a TEMP view that does the same: {session.execute("SELECT count(*) FROM my_view").fetchone()[0]} '
              f'rows (it lasts for the session; his own .sql file makes it again)')
        session.close()

        print('\n5. In memory: the checked database copied in, his tables made there, his file alone saved.')
        memory = sqlite3.connect('file::memory:', uri=True)
        memory.execute("ATTACH DATABASE ':memory:' AS checked")
        memory.deserialize(checked.read_bytes(), name='checked')     # Python's backup() can fill main only
        same = memory.execute('SELECT count(*) FROM checked.draw').fetchone()[0]
        print(f'  the copy in memory holds {same} draws')
        old = sqlite3.connect(mine)
        old.backup(memory, name='main')
        old.close()
        with memory:
            memory.execute("INSERT INTO my_note VALUES (1144, 'made in memory')")
            memory.execute('CREATE TABLE my_result (drw_number INTEGER PRIMARY KEY, score REAL) STRICT')
            memory.execute('INSERT INTO my_result SELECT drw_number, 0.5 FROM draw WHERE drw_has_drawn_results = 1')
        words = refused(memory, 'INSERT INTO checked.draw VALUES (9999, 0)')
        print(f'  a write to the copy in memory: {words}')
        print('    (the copy in memory can be changed; the checked file cannot, and no supplied tool saves the copy)')
        saved = sqlite3.connect(mine)
        memory.backup(saved, name='main')
        saved.close()
        memory.close()
        again = sqlite3.connect(mine)
        notes = again.execute('SELECT count(*) FROM my_note').fetchone()[0]
        results = again.execute('SELECT count(*) FROM my_result').fetchone()[0]
        tables = [row[0] for row in again.execute("SELECT name FROM sqlite_master WHERE type = 'table' ORDER BY 1")]
        again.close()
        print(f'  saved and opened again: {notes} notes, {results} results; his file holds only {tables}')
        wrong += not (same == 3 and notes == 2 and results == 2 and tables == ['my_note', 'my_result'])

        print('\n6. The whole-copy way (K-1): everything in one file of his.')
        source = sqlite3.connect(f'{checked.as_uri()}?mode=ro', uri=True)
        copy = sqlite3.connect(whole)
        source.backup(copy)
        source.close()
        copy.execute('PRAGMA foreign_keys = ON')
        copy.execute('CREATE TABLE my_note (drw_number INTEGER PRIMARY KEY REFERENCES draw (drw_number), '
                     'note TEXT) STRICT')
        copy.execute('CREATE VIEW my_view AS SELECT * FROM draw')
        words = refused(copy, "INSERT INTO my_note VALUES (7777, 'no such draw')")
        print('  a stored view of his over the copied tables: made')
        print(f'  his foreign key, given a draw that does not exist: {words}')
        wrong += words == 'NOT REFUSED'
        copy.close()
        unchanged = hashlib.sha256(checked.read_bytes()).hexdigest() == before
        print(f'\nThe checked file has the same SHA-256 after all of this as before it: {unchanged}')
        wrong += not unchanged
    print('\nWORKING ARRANGEMENT - END - ' + ('as the paper says' if not wrong else f'{wrong} NOT as the paper says'))
    return 1 if wrong else 0


if __name__ == '__main__':
    sys.exit(main())
