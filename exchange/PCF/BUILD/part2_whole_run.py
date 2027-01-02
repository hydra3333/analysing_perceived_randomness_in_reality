"""PCF (R-062), step 7a, part 2: A whole, as the command makes it, on an invented history, in the cloud.

The whole lists, the 200 test draws of both games, two later ones and the next: 1,380 combinations and the two controls. Three starts:
with one worker; the same again, which must find nothing new; and with two workers, in a tree of its own. Then every table of the two
trees' databases is compared, but for the run's own row and the times. Last, one more draw comes to the first tree's history, as in a
week's work. Its times are the cloud's and say nothing of his PC.
Run from anywhere, with 4 GB of disk to spare:   python3 -B part2_whole_run.py"""
import hashlib
import sqlite3
import subprocess
import sys
import tempfile
from itertools import zip_longest
from pathlib import Path

from part2_windows_rehearsal import TIMES, short, tree

HISTORY = '6202'
# The command again, for a history that goes on for one more draw.
ONE_MORE = ('import sys; sys.path.insert(0, sys.argv[1]); import pcf_run, pcf_source; pcf_source.INVENTED_LATER += 1; '
            'sys.exit(pcf_run.main(sys.argv[2:]))')
BUILD_C = 'import sys; sys.path.insert(0, "tests"); import pcf_fixtures'          # the tests' own way of building the C file


def fingerprints(path: Path) -> dict:
    """{table: (its rows, the first 16 characters of the SHA-256 of all but its real numbers, the sum of those to 6 places)} of a
    database, in the order of each table's key, without the table run and without the times. So the same work has the same fingerprint
    on another computer, whose real numbers may differ in the last digit."""
    base, found = sqlite3.connect(path), {}
    for name, in base.execute("SELECT name FROM sqlite_master WHERE type = 'table' AND name <> 'run' ORDER BY name").fetchall():
        columns = [one for one in base.execute(f'PRAGMA table_info({name})') if one[1] not in TIMES]
        key = [f'"{one[1]}"' for one in sorted(columns, key=lambda one: one[5]) if one[5]] or [f'"{one[1]}"' for one in columns]
        real = [f'"{one[1]}"' for one in columns if one[2] == 'REAL']
        other = [f'"{one[1]}"' for one in columns if one[2] != 'REAL']
        rows, its = 0, hashlib.sha256()
        for row in base.execute(f'SELECT {", ".join(other)} FROM "{name}" ORDER BY {", ".join(key)}'):
            rows += 1
            its.update(repr(row).encode() + b'\n')
        whole = base.execute(f'SELECT SUM({" + ".join(real)}) FROM "{name}"').fetchone()[0] if real else 0
        found[name] = rows, its.hexdigest()[:16], f'{whole:.6f}' if real else ''
    base.close()
    return found


def not_the_same(path: Path, other: Path) -> list:
    """The tables in which two databases made on one computer differ in any row, its real numbers to the last digit."""
    bases = [sqlite3.connect(one) for one in (path, other)]
    found = []
    for name, in bases[0].execute("SELECT name FROM sqlite_master WHERE type = 'table' AND name <> 'run' ORDER BY name").fetchall():
        columns = [one for one in bases[0].execute(f'PRAGMA table_info({name})') if one[1] not in TIMES]
        key = [f'"{one[1]}"' for one in sorted(columns, key=lambda one: one[5]) if one[5]] or [f'"{one[1]}"' for one in columns]
        asked = 'SELECT {} FROM "{}" ORDER BY {}'.format(', '.join(f'"{one[1]}"' for one in columns), name, ', '.join(key))
        if any(one != two for one, two in zip_longest(*(base.execute(asked) for base in bases))):
            found.append(name)
    for base in bases:
        base.close()
    return found


def start(made: Path, one_more: bool = False) -> str:
    """What one start of the command prints, in a tree. one_more: with one more draw."""
    program = ['-c', ONE_MORE, str(made / 'DB/PCF')] if one_more else [str(made / 'DB/PCF/pcf_run.py')]
    done = subprocess.run([sys.executable, '-I', '-B', *program, 'INVENTED', HISTORY], capture_output=True, text=True)
    return short(done.stdout + done.stderr).strip() + f'\nexit code {done.returncode}'


def main() -> None:
    with tempfile.TemporaryDirectory() as name:
        folder, its = Path(name), {}
        for workers, starts in ((1, 2), (2, 1)):
            made = tree(folder, f'workers_{workers}_DEV', workers)
            subprocess.run([sys.executable, '-B', '-c', BUILD_C], cwd=made, check=True)
            for _ in range(starts):
                print(f'> {workers} worker(s), in the folder {made.name}\n{start(made)}\n', flush=True)
            its[workers] = {path.name.split('_')[4]: path for path in (folder / f'{made.name} experiments').rglob('*.sqlite')}
        for game, path in its[1].items():
            tables = fingerprints(path)
            print(game + ''.join(f'\n    {table:14} {its[0]:>11,} {its[1]} {its[2]}' for table, its in tables.items()))
            assert tables['flight'][0] > 1_000_000
            print(f'{game}: every row of every table but run compared, one worker and two; not the same, the times left out: '
                  f'{not_the_same(path, its[2][game]) or "none"}')
        print(f'\n> one more draw in each game, 1 worker\n{start(folder / "workers_1_DEV", one_more=True)}')


if __name__ == '__main__':
    main()
