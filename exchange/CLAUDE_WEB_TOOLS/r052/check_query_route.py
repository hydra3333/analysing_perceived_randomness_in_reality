"""R-052 stage 3: three things paper B v0.4 says of SQLite and Python, tried before they are relied on.

What this file is for
    Paper B's section 4 defines how a file of the owner's SQL is run "all or nothing", what --readonly refuses, and
    how a save from memory tells whether the file on disk has changed. Each rests on something SQLite or Python
    does. This shows, on invented rows in a temporary folder: (1) Python's own "run a script" call commits what
    went before it, so it cannot be the all-or-nothing route; (2) SQLite's authoriser refuses a COMMIT, a
    SAVEPOINT and an ATTACH written inside such a file, before they act, and the tool's rollback then leaves
    nothing; (3) a database opened read-only refuses a change, and the same authoriser refuses an ATTACH there;
    (4) the change count in a database file's header rises at a change that leaves the file's size the same.
    It reads no tree and no result.
Which part of the design it carries out
    exchange/Claude_R052_Stage_3_Delivery_And_Working_Design_v0_4_20261223.md, section 4.
Which of the project's own modules it uses
    none.
What uses it
    Nothing: it is evidence for the design paper.   Run:  python -I -B <this file>
"""
import sqlite3
import sys
import tempfile
import textwrap
from pathlib import Path

# What the authoriser refuses while a file of his SQL runs inside the tool's one transaction.
REFUSED_ACTIONS = (sqlite3.SQLITE_TRANSACTION, sqlite3.SQLITE_SAVEPOINT, sqlite3.SQLITE_ATTACH, sqlite3.SQLITE_DETACH)
# Where a database file's header keeps its change counter: four bytes, most significant first.
CHANGE_COUNTER = slice(24, 28)


def refuse(action, *_details) -> int:
    """The authoriser: deny transaction control and attaching; allow everything else."""
    return sqlite3.SQLITE_DENY if action in REFUSED_ACTIONS else sqlite3.SQLITE_OK


def run_all_or_nothing(path: Path, statements: list) -> str:
    """Run statements as the design says: one transaction the tool begins and ends, the authoriser on while the
    file's statements run. Returns 'kept', or the words SQLite gave for the refusal (nothing is then kept)."""
    database = sqlite3.connect(path, isolation_level=None)
    database.execute('BEGIN')
    database.set_authorizer(refuse)
    try:
        for statement in statements:
            database.execute(statement)
    except sqlite3.Error as fault:
        database.set_authorizer(None)
        database.execute('ROLLBACK')
        database.close()
        return str(fault)
    database.set_authorizer(None)
    database.execute('COMMIT')
    database.close()
    return 'kept'


def tables_of(path: Path) -> list:
    """The names of the tables a database file holds."""
    database = sqlite3.connect(path)
    found = [row[0] for row in database.execute("SELECT name FROM sqlite_master WHERE type = 'table' ORDER BY name")]
    database.close()
    return found


def main() -> int:
    """Run every check and print each as yes or NO. Returns 0 if all are yes, else 1."""
    results = []

    def show(words: str, right: bool) -> None:
        results.append(right)
        print(textwrap.fill(f'  {"yes" if right else "NO "}  {words}', 118, subsequent_indent='       ',
                            break_long_words=False, break_on_hyphens=False))

    print(f'SQLite {sqlite3.sqlite_version}; Python {sys.version.split()[0]}')
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / 'a.sqlite'
        sqlite3.connect(path).close()

        print('\n1. Python\'s own "run a script" call is not all or nothing')
        database = sqlite3.connect(path)
        database.execute('CREATE TABLE first (a INTEGER)')
        database.execute('INSERT INTO first (a) VALUES (1)')            # an open transaction, not yet committed
        try:
            database.executescript('CREATE TABLE second (a INTEGER); THIS IS NOT SQL;')
        except sqlite3.Error:
            pass
        database.rollback()
        kept = database.execute('SELECT count(*) FROM first').fetchone()[0]
        database.close()
        show(f'a script that fails part way has already kept what went before it ({kept} row; table "second" '
             f'made: {"second" in tables_of(path)})', kept == 1 and 'second' in tables_of(path))

        print('\n2. The design\'s route: one transaction, the file\'s own transaction control refused')
        path = Path(folder) / 'b.sqlite'
        sqlite3.connect(path).close()
        show('a sound file is kept whole',
             run_all_or_nothing(path, ['CREATE TABLE mine (a INTEGER)', 'INSERT INTO mine (a) VALUES (1)']) == 'kept'
             and tables_of(path) == ['mine'])
        for words, statement in (('COMMIT', 'COMMIT'), ('SAVEPOINT', 'SAVEPOINT s'), ('BEGIN', 'BEGIN'),
                                 ('ATTACH', f"ATTACH '{Path(folder) / 'other.sqlite'}' AS other")):
            said = run_all_or_nothing(path, ['CREATE TABLE more (a INTEGER)', statement,
                                             'CREATE TABLE after (a INTEGER)'])
            show(f'a file with its own {words} is refused at that statement, and nothing of it is kept ("{said}")',
                 said == 'not authorized' and tables_of(path) == ['mine'])
        said = run_all_or_nothing(path, ['CREATE TABLE more (a INTEGER)', 'INSERT INTO nowhere (a) VALUES (1)'])
        show(f'a file that fails part way leaves the database as it was ("{said}")',
             'no such table' in said and tables_of(path) == ['mine'])
        show('a trigger\'s own BEGIN ... END is not transaction control, and is kept',
             run_all_or_nothing(path, ['CREATE TRIGGER mine_after AFTER INSERT ON mine BEGIN SELECT 1; END']) == 'kept')
        show('the other database named in the refused ATTACH was never made',
             not (Path(folder) / 'other.sqlite').exists())

        print('\n3. Read-only')
        # Python must begin no transaction of its own here (isolation_level=None): its hidden BEGIN before an
        # INSERT would meet the authoriser first, and the refusal would then give the wrong reason.
        reading = sqlite3.connect(f'file:{path.as_posix()}?mode=ro', uri=True, isolation_level=None)
        reading.set_authorizer(refuse)
        refused = []
        for statement in ('INSERT INTO mine (a) VALUES (2)', 'CREATE TABLE sneaked (a INTEGER)', 'DELETE FROM mine',
                          f"ATTACH '{Path(folder) / 'other.sqlite'}' AS other"):
            try:
                reading.execute(statement)
                refused.append('NOT REFUSED')
            except sqlite3.Error as fault:
                refused.append(str(fault))
        rows = reading.execute('SELECT a FROM mine').fetchall()
        reading.close()
        show('an insert, a new table and a delete are each refused by SQLite itself ("attempt to write a readonly '
             'database"), and an attach by the authoriser ("not authorized")',
             refused == ['attempt to write a readonly database'] * 3 + ['not authorized'])
        show('and the query still answers', rows == [(1,)])
        try:
            sqlite3.connect(f'file:{(Path(folder) / "absent.sqlite").as_posix()}?mode=ro', uri=True)
            made = True
        except sqlite3.Error:
            made = False
        show('a name that does not exist is an error, and no empty database is made by opening it',
             not made and not (Path(folder) / 'absent.sqlite').exists())

        print('\n4. The file\'s own change count')
        before = (path.stat().st_size, int.from_bytes(path.read_bytes()[CHANGE_COUNTER], 'big'))
        database = sqlite3.connect(path)
        database.execute('UPDATE mine SET a = 5')
        database.commit()
        database.close()
        after = (path.stat().st_size, int.from_bytes(path.read_bytes()[CHANGE_COUNTER], 'big'))
        show(f'a change that leaves the size the same ({before[0]} bytes, then {after[0]}) raises the count in the '
             f'header ({before[1]}, then {after[1]})', before[0] == after[0] and after[1] > before[1])

    print('\nQUERY ROUTE - END - ' + ('every line yes' if all(results) else 'NOT every line yes'))
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main())
