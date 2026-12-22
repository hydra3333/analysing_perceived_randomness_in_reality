"""R-052 stage 3: one database for each game with everything in it, the owner's research included (his direction).

Run on invented rows in a temporary folder; it reads no tree and no result. It shows, by execution:
  1. his tables in the data database: foreign keys to its tables enforced, and stored views over them;
  2. the schema alone written out as SQL; one table written out as a CSV;
  3. the whole database backed up to another file;
  4. his own objects alone (everything the supplied definition does not name) written out as SQL, structure and rows,
     and put into a newer build, where his keys and view work again;
  5. the one database copied into memory, worked in, and saved back whole.
Run:  python -I -B exchange/CLAUDE_WEB_TOOLS/r052/check_single_database.py
"""
import csv
import sqlite3
import sys
import tempfile
from pathlib import Path

SUPPLIED = """
CREATE TABLE draw (drw_number INTEGER NOT NULL PRIMARY KEY, drw_has_drawn_results INTEGER NOT NULL) STRICT;
CREATE VIEW v_drawn AS SELECT drw_number FROM draw WHERE drw_has_drawn_results = 1;
"""
HIS = """
CREATE TABLE shortlist (drw_number INTEGER PRIMARY KEY REFERENCES draw (drw_number), score REAL, note TEXT) STRICT;
CREATE INDEX shortlist_by_score ON shortlist (score);
CREATE VIEW shortlist_drawn AS SELECT s.* FROM shortlist AS s JOIN draw AS d USING (drw_number)
 WHERE d.drw_has_drawn_results = 1;
INSERT INTO shortlist VALUES (1144, 0.1, 'it''s one'), (1145, NULL, NULL);
"""
OBJECTS = "SELECT type, name, sql FROM sqlite_master WHERE sql IS NOT NULL ORDER BY rowid"


def build(path: Path, last_drawn: int) -> None:
    """Make an invented data database through a draw, with the next draw pending."""
    database = sqlite3.connect(path)
    database.executescript(SUPPLIED)
    database.executemany('INSERT INTO draw VALUES (?, ?)',
                         [(draw, int(draw <= last_drawn)) for draw in range(1144, last_drawn + 2)])
    database.commit()
    database.close()


def supplied_names() -> set:
    """The names the supplied definition makes; everything else in a database is the owner's."""
    empty = sqlite3.connect(':memory:')
    empty.executescript(SUPPLIED)
    names = {row[1] for row in empty.execute(OBJECTS)}
    empty.close()
    return names


def write_his_work(database, path: Path) -> list:
    """Write the owner's own objects, structure then rows, as SQL. Returns their names."""
    supplied = supplied_names()
    his = [row for row in database.execute(OBJECTS) if row[1] not in supplied]
    order = {'table': 0, 'index': 2, 'view': 2, 'trigger': 3}
    lines = [(order[kind], f'{sql};') for kind, _, sql in his]
    for name in (name for kind, name, _ in his if kind == 'table'):
        fields = [row[1] for row in database.execute(f'PRAGMA table_info("{name}")')]
        quoted = " || ', ' || ".join(f'quote("{field}")' for field in fields)
        lines += [(1, f'INSERT INTO "{name}" VALUES ({row[0]});')
                  for row in database.execute(f'SELECT {quoted} FROM "{name}"')]
    path.write_text('\n'.join(line for _, line in sorted(lines, key=lambda item: item[0])) + '\n', encoding='utf-8')
    return [name for _, name, _ in his]


def main() -> int:
    """Run the five demonstrations. Returns 0 if each went as expected, else 1."""
    results = []

    def show(words: str, right: bool) -> None:
        results.append(right)
        print(f'  {"yes" if right else "NO "}  {words}')

    with tempfile.TemporaryDirectory() as folder:
        folder = Path(folder)
        older, newer = folder / 'POWERBALL_d1145.sqlite', folder / 'POWERBALL_d1146.sqlite'
        build(older, 1145)
        build(newer, 1146)
        print(f'SQLite {sqlite3.sqlite_version}, Python {sys.version.split()[0]}')

        print('\n1. His tables and view inside the data database')
        database = sqlite3.connect(older)
        database.execute('PRAGMA foreign_keys = ON')
        database.executescript(HIS)
        rows = database.execute('SELECT * FROM shortlist ORDER BY 1').fetchall()
        show('a stored view of his over a data table works',
             database.execute('SELECT count(*) FROM shortlist_drawn').fetchone()[0] == 2)
        try:
            database.execute("INSERT INTO shortlist VALUES (7777, 1.0, 'no such draw')")
            show('his foreign key to a data table is enforced', False)
        except sqlite3.IntegrityError as fault:
            show(f'his foreign key to a data table is enforced ({fault})', True)
        database.rollback()

        print('\n2. The schema, and a table, written out')
        schema = folder / 'schema.sql'
        schema.write_text(''.join(f'{sql};\n' for _, _, sql in database.execute(OBJECTS)), encoding='utf-8')
        blank = sqlite3.connect(':memory:')
        blank.executescript(schema.read_text(encoding='utf-8'))
        show('the schema file alone makes the same empty database',
             blank.execute(OBJECTS).fetchall() == database.execute(OBJECTS).fetchall())
        blank.close()
        with open(folder / 'shortlist.csv', 'w', newline='', encoding='utf-8') as handle:
            found = database.execute('SELECT * FROM shortlist')
            csv.writer(handle).writerows([[column[0] for column in found.description], *found])
        show('a table is written out as a CSV with its headings',
             len((folder / 'shortlist.csv').read_text(encoding='utf-8').splitlines()) == 3)

        print('\n3. The whole database backed up')
        database.execute('VACUUM INTO ?', (str(folder / 'backup.sqlite'),))
        backup = sqlite3.connect(folder / 'backup.sqlite')
        show('the backup is sound and holds everything',
             backup.execute('PRAGMA integrity_check').fetchone()[0] == 'ok'
             and sorted(backup.iterdump()) == sorted(database.iterdump()))     # VACUUM INTO reorders objects
        backup.close()

        print('\n4. His work alone, taken to a newer build')
        names = write_his_work(database, folder / 'my_work.sql')
        show(f'only his objects are written out: {names}',
             names == ['shortlist', 'shortlist_by_score', 'shortlist_drawn'])
        database.close()
        database = sqlite3.connect(newer)
        database.execute('PRAGMA foreign_keys = ON')
        database.executescript((folder / 'my_work.sql').read_text(encoding='utf-8'))
        show('the newer database holds his rows exactly, empty values and quotes included',
             database.execute('SELECT * FROM shortlist ORDER BY 1').fetchall() == rows)
        show('his view works there, and no foreign key is broken',
             database.execute('SELECT count(*) FROM shortlist_drawn').fetchone()[0] == 2
             and not database.execute('PRAGMA foreign_key_check').fetchall())
        database.close()

        print('\n5. One database in memory, saved back whole')
        disk, memory = sqlite3.connect(newer), sqlite3.connect(':memory:')
        disk.backup(memory)
        memory.execute("INSERT INTO shortlist VALUES (1146, 0.9, 'made in memory')")
        memory.commit()
        memory.backup(disk)
        memory.close()
        disk.close()
        disk = sqlite3.connect(newer)
        show('work done in memory is in the file afterwards, beside the data',
             disk.execute('SELECT count(*) FROM shortlist').fetchone()[0] == 3
             and disk.execute('SELECT count(*) FROM draw').fetchone()[0] == 4
             and disk.execute('PRAGMA integrity_check').fetchone()[0] == 'ok')
        disk.close()
    print('\nSINGLE DATABASE - END - ' + ('all as expected' if all(results) else 'NOT as expected'))
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main())
