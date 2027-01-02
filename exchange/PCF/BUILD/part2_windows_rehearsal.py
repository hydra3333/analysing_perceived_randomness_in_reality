"""PCF (R-062), step 7a, part 2: the PCF tests, and the real command, under Windows Python in the cloud.

A copy of DEV is given pcf_flight.c as a Windows DLL, as part1_windows_rehearsal.py builds it. Then Windows Python, under Wine:
  1. runs every PCF test there is;
  2. is the .venv of a tree whose folder has a space in its name, in which PCF_A.bat itself is started twice, with two workers, on an
     invented history, with short lists: 200 test draws and two later ones in both games; and once with a wrong word.
Then the same start is made by Linux Python with gcc's C file and one worker, and every table of the two databases is compared, but for the
run's own row and the times: everything but the real numbers must be the same, and those to a thousand-millionth.
IT IS A REHEARSAL AND NO WINDOWS EVIDENCE: that comes from the owner's PC.
Needs what part1_windows_rehearsal.py needs.   Run:   python3 -B part2_windows_rehearsal.py"""
import re
import shutil
import socket
import sqlite3
import subprocess
import sys
import tempfile
from pathlib import Path

from part1_windows_rehearsal import DEV, START, WINE
from part2_planted_faults import copy_of_dev

# One recipe of each kind of launch is enough here: what the whole lists do is for the tests and for part 4.
FEW = {'SEED': '1, 4', 'STARTING_NUMBERS_TYPE': 'LAST_DRAW, MOST_DRAWN', 'PRIOR_HISTORY_LENGTH_CONSIDERED': 'RECENT',
       'INITIAL_VECTOR_TYPE': 'EXIT_PLACE_AVERAGE_REVERSED, ANY', 'RADIUS_SHARE': '20, 100'}
# The columns that hold a time.
TIMES = ('exp_begun', 'mad_at')


def windows(path: Path) -> str:
    """A path as Wine's programs know it."""
    return 'Z:' + str(path).replace('/', '\\')


def under_wine(folder: Path, *lines) -> str:
    """What some lines of a batch file print, run under Wine."""
    (folder / 'run.bat').write_text(''.join(line + '\r\n' for line in ('@echo off', *lines)), newline='')
    return subprocess.run([str(WINE / 'w.sh'), str(folder / 'run.bat')], capture_output=True, text=True).stdout.strip()


def build_dll(dll: Path, folder: Path) -> None:
    """pcf_flight.c as a 64-bit Windows DLL that needs no library."""
    (folder / 'start.c').write_text(START)
    subprocess.run([sys.executable, '-m', 'ziglang', 'cc', '-std=c11', '-target', 'x86_64-windows-gnu', '-mcpu=x86_64', '-O2', '-Wall',
                    '-Wextra', '-Werror', '-ffp-contract=off', '-shared', '-nostdlib', '-o', str(dll), str(DEV / 'DB/PCF/pcf_flight.c'),
                    str(folder / 'start.c')], check=True)


def shorten(made: Path) -> None:
    """Write the few values into the lists of a tree."""
    lists = made / 'DB/PCF/PCF_LISTS.ini'
    text = lists.read_bytes().decode('ascii')
    for one, values in FEW.items():
        text, many = re.subn(rf'(?m)^{one} = [^\r\n]*', f'{one} = {values}', text)
        assert many == 1, one
    lists.write_bytes(text.encode('ascii'))


def tree(folder: Path, name: str, workers: int, as_written=str) -> Path:
    """A copy of DEV as a tree of its own, with whole lists. as_written: how its settings file writes a path."""
    made = copy_of_dev(folder / name)
    (made / 'ENVIRONMENT.ini').write_text('\n'.join((
        '[environment]', 'role = DEV', f'pc = {socket.gethostname()}', f'backup_root = {as_written(folder / "backups")}',
        f'experiment_db_root = {as_written(folder / (name + " experiments"))}', f'workers = {workers}', 'spread = off')) + '\n')
    return made


def short(said: str) -> str:
    """What a start printed, with the first and last of its progress lines alone."""
    lines = said.split('\n')
    steps = [place for place, line in enumerate(lines) if line.startswith('Completed=')]
    return '\n'.join(line for place, line in enumerate(lines) if place not in steps[1:-1])


def tables(folder: Path) -> dict:
    """{(game, table): its rows} of the databases in a folder, in the order of their keys, without run and without the times."""
    found = {}
    for path in sorted(folder.rglob('*.sqlite')):
        base = sqlite3.connect(path)
        for name, in base.execute("SELECT name FROM sqlite_master WHERE type = 'table' AND name <> 'run'").fetchall():
            columns = base.execute(f'PRAGMA table_info({name})').fetchall()
            key = [one[1] for one in sorted(columns, key=lambda one: one[5]) if one[5]] or [one[1] for one in columns]
            found['POWERBALL' if 'POWERBALL' in path.name else 'OZLOTTO', name] = base.execute('SELECT {} FROM "{}" ORDER BY {}'.format(
                ', '.join(f'"{one[1]}"' for one in columns if one[1] not in TIMES), name, ', '.join(f'"{one}"' for one in key))).fetchall()
        base.close()
    return found


def apart(its: list, other: list) -> float:
    """How far apart two tables are: 0.0 if they are the same to the last digit, else the largest difference between two real numbers;
    infinite if anything else differs."""
    if its == other:
        return 0.0
    if len(its) != len(other):
        return float('inf')
    return max(abs(a - b) if type(a) is type(b) is float else 0.0 if a == b else float('inf')
               for one, two in zip(its, other) for a, b in zip(one, two))


def main() -> None:
    with tempfile.TemporaryDirectory(dir=WINE) as name:
        folder = Path(name)
        there = tree(folder, 'a tree_DEV', 2, windows)
        build_dll(there / 'DB/PCF/pcf_flight.dll', folder)
        print(under_wine(folder, 'set PYTHONPATH=Z:\\tmp\\w53\\site', f'cd /d "{windows(there)}"',
                         'python -B -c "import sys, numpy; print(sys.platform, sys.version.split()[0], numpy.__version__)"',
                         'python -B -m unittest discover -s tests -p "test_pcf_*.py"'))
        print(under_wine(folder, f'python -m venv --without-pip "{windows(there)}\\.venv"'))
        shutil.copytree(WINE / 'site', there / '.venv/Lib/site-packages', dirs_exist_ok=True)
        shorten(there)
        for words in ('INVENTED 6202', 'INVENTED 6202', 'BOTH'):
            print(f'\n> PCF_A.bat {words}')
            print(short(under_wine(folder, f'"{windows(there)}\\DB\\PCF\\PCF_A.bat" {words}')))  # not by CALL: Wine loses the code there
        here = tree(folder, 'beside_DEV', 1)
        shorten(here)
        subprocess.run([sys.executable, '-B', '-c', 'import sys; sys.path.insert(0, "tests"); import pcf_fixtures'], cwd=here, check=True)
        done = subprocess.run([sys.executable, '-I', '-B', str(here / 'DB/PCF/pcf_run.py'), 'INVENTED', '6202'], capture_output=True,
                              text=True)
        print('\n> the same under Linux, with one worker\n' + short(done.stdout + done.stderr).strip())
        one, other = tables(folder / 'a tree_DEV experiments'), tables(folder / 'beside_DEV experiments')
        assert one.keys() == other.keys() and len(one) > 40, (len(one), len(other))
        far = {name: apart(one[name], other[name]) for name in one}
        print(f'\n{len(one)} tables of both databases compared, {sum(map(len, one.values())):,} rows. The same to the last digit: '
              f'{sum(not its for its in far.values())}. Not quite the same, and by how much at most:')
        for (game, name), its in far.items():
            if its:
                print(f'    {game} {name}: {its:.1e}' + ('  NOT THE SAME' if its > 1e-9 else ''))


if __name__ == '__main__':
    main()
