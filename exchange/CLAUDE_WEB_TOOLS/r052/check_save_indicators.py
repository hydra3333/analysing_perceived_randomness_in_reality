"""R-052 stage 3: what a database file's size, time and change count can and cannot show, tried (paper B v0.5).

What this file is for
    Paper B's section 4 lets a session worked in memory be saved back over the file it came from only when that
    file is "an ordinary closed file, shown unchanged". The reviewer pointed out (its focused check, finding 3)
    that in SQLite's WAL mode a committed change can live in a companion file while the main file's size, time
    and header change count stay as they were. This shows it, on invented rows in a temporary folder, and shows
    the signs the design uses instead: (1) an ordinary file's header says so, and a WAL file's says WAL; (2) in
    WAL mode a committed change leaves the main file's bytes exactly as they were, with the change in the -wal
    companion; (3) a write in progress in the ordinary mode leaves a -journal companion; (4) a database in
    memory reports the journal mode "memory". It reads no tree and no result.
Which part of the design it carries out
    exchange/Claude_R052_Stage_3_Delivery_And_Working_Design_v0_5_20261223.md, section 4 (saving back from memory);
    exchange/Claude_R052_Stage_3_Model_And_Loader_Design_v0_5_20261223.md, section 4.5 (the settings on each route).
Which of the project's own modules it uses
    none.
What uses it
    Nothing: it is evidence for the design papers.   Run:  python -I -B <this file>
"""
import hashlib
import sqlite3
import sys
import tempfile
import textwrap
from pathlib import Path

# Where a database file's header keeps its two format-version bytes (1 ordinary, 2 WAL) and its change counter.
VERSION_BYTES = slice(18, 20)
CHANGE_COUNTER = slice(24, 28)
# The companion files SQLite keeps beside a database while a change is outstanding.
COMPANIONS = ('-journal', '-wal', '-shm')


def signs_of(path: Path) -> dict:
    """What can be seen of a database file without opening it as a database: its size, its header's two version
    bytes and change count, a digest of its bytes, and which companion files lie beside it."""
    data = path.read_bytes()
    return {'size': len(data), 'versions': tuple(data[VERSION_BYTES]),
            'count': int.from_bytes(data[CHANGE_COUNTER], 'big'), 'digest': hashlib.sha256(data).hexdigest(),
            'companions': [suffix for suffix in COMPANIONS if Path(str(path) + suffix).exists()]}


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
        database = sqlite3.connect(path, isolation_level=None)
        database.execute('CREATE TABLE mine (a INTEGER)')
        database.execute('INSERT INTO mine (a) VALUES (1)')
        database.close()

        print('\n1. An ordinary closed file')
        ordinary = signs_of(path)
        show(f'its header says the ordinary mode (version bytes {ordinary["versions"]}), and no companion file lies '
             f'beside it', ordinary['versions'] == (1, 1) and not ordinary['companions'])

        print('\n2. A write in progress in the ordinary mode')
        writer = sqlite3.connect(path, isolation_level=None)
        writer.execute('BEGIN IMMEDIATE')
        writer.execute('UPDATE mine SET a = 2')
        during = signs_of(path)
        writer.execute('COMMIT')
        writer.close()
        after = signs_of(path)
        show(f'while it is open a -journal companion lies beside the file ({during["companions"]}); once committed '
             f'and closed it is gone and the change count has risen ({ordinary["count"]}, then {after["count"]})',
             during['companions'] == ['-journal'] and not after['companions'] and after['count'] > ordinary['count'])

        print('\n3. The same file put into WAL mode by another program, and changed there')
        other = sqlite3.connect(path, isolation_level=None)
        mode = other.execute('PRAGMA journal_mode = WAL').fetchone()[0]
        before = signs_of(path)
        other.execute('UPDATE mine SET a = 3')                    # committed at once: no transaction is open
        changed = signs_of(path)
        seen = sqlite3.connect(path).execute('SELECT a FROM mine').fetchall()
        show(f'the header now says WAL (journal mode "{mode}", version bytes {before["versions"]})',
             mode == 'wal' and before['versions'] == (2, 2))
        show(f'a second connection sees the committed change ({seen}), yet the main file is byte for byte what it '
             f'was: the same size ({before["size"]}, {changed["size"]}), the same change count ({before["count"]}, '
             f'{changed["count"]}), the same digest', seen == [(3,)] and before['size'] == changed['size']
             and before['count'] == changed['count'] and before['digest'] == changed['digest'])
        show(f'what gives it away is beside the file, not in it: the companions {changed["companions"]}',
             '-wal' in changed['companions'])
        other.close()

        print('\n4. A database in memory')
        memory = sqlite3.connect(':memory:')
        show(f'it reports the journal mode "{memory.execute("PRAGMA journal_mode").fetchone()[0]}": its rollback '
             f'journal is kept in memory, not absent',
             memory.execute('PRAGMA journal_mode').fetchone()[0] == 'memory')
        source = sqlite3.connect(path)
        source.backup(memory)
        source.close()
        show('loaded by SQLite\'s own copy route it holds the committed change, whichever file that change lay in',
             memory.execute('SELECT a FROM mine').fetchall() == [(3,)])

    print('\nSAVE INDICATORS - END - ' + ('every line yes' if all(results) else 'NOT every line yes'))
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main())
