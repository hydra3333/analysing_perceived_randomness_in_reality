"""PCF (R-062), step 7a, part 3: the report under Windows Python in the cloud.

As part2_windows_rehearsal.py, whose tree and DLL are used: Windows Python, under Wine, runs the tests of the report and of the command;
then PCF_A.bat makes a whole short run with its report, in a folder with a space in its name, and REPORT makes it again from one of the
databases, named by its whole path. Last, Linux Python makes the report of the same two databases: the page and the text must be the same,
letter for letter. IT IS A REHEARSAL AND NO WINDOWS EVIDENCE: that comes from the owner's PC.
Run:   python3 -B part3_windows_rehearsal.py"""
import re
import shutil
import sqlite3
import sys
import tempfile
import zipfile
from pathlib import Path

from part1_windows_rehearsal import DEV, WINE
from part2_windows_rehearsal import build_dll, short, shorten, tree, under_wine, windows

for _folder in ('tests', 'DB/PCF'):
    sys.path.insert(0, str(DEV / _folder))
import pcf_fixtures  # noqa: E402,F401  (it sets the import path)
import pcf_report  # noqa: E402
import pcf_run  # noqa: E402


def report_in(path: Path) -> dict:
    """{the ending of a file in a report's ZIP: its text}."""
    with zipfile.ZipFile(path) as its:
        return {name.rsplit('_', 1)[1]: its.read(name).decode('ascii') for name in its.namelist()}


def main() -> None:
    with tempfile.TemporaryDirectory(dir=WINE) as name:
        folder = Path(name)
        there = tree(folder, 'a tree_DEV', 2, windows)
        build_dll(there / 'DB/PCF/pcf_flight.dll', folder)
        print(under_wine(folder, 'set PYTHONPATH=Z:\\tmp\\w53\\site', f'cd /d "{windows(there)}"',
                         'python -B -c "import sys, numpy; print(sys.platform, sys.version.split()[0], numpy.__version__)"',
                         'python -B -m unittest discover -s tests -p "test_pcf_r*.py"'))
        under_wine(folder, f'python -m venv --without-pip "{windows(there)}\\.venv"')
        shutil.copytree(WINE / 'site', there / '.venv/Lib/site-packages', dirs_exist_ok=True)
        shorten(there)
        command, its = f'"{windows(there)}\\DB\\PCF\\PCF_A.bat"', folder / 'a tree_DEV experiments/R_062_PCF/R062A/INVENTED'
        print('\n> PCF_A.bat INVENTED 6202')
        print(short(under_wine(folder, f'{command} INVENTED 6202')))
        first, = (its / 'REPORTS').glob('*.zip')
        bases = [next(its.glob(f'*{game}*.sqlite')) for game in ('POWERBALL', 'OZLOTTO')]
        print('\n> PCF_A.bat REPORT and one of the databases')
        print(under_wine(folder, f'{command} REPORT "{windows(bases[1])}"'))
        again, = set((its / 'REPORTS').glob('*.zip')) - {first}
        print(f'\n{first.name}: {first.stat().st_size:,} bytes; {again.name}: {again.stat().st_size:,} bytes')
        opened = [(path, sqlite3.connect(path)) for path in bases]
        _, _, limits, _ = pcf_run.read_lists(there / 'DB/PCF/PCF_LISTS.ini')
        here = pcf_report.make(opened, folder, limits, lambda: [])
        for _, base in opened:
            base.close()
        one, other = report_in(first), report_in(here)
        for ending in ('report.html', 'report.txt') if 'report.html' in one else sorted(one):
            print(f'{ending}: made under Windows and under Linux: {"the same" if one[ending] == other[ending] else "NOT THE SAME"}'
                  + ('' if one[ending] != other[ending] else f', {len(one[ending]):,} letters'))
        print('What the screen said is in it: ' + str(bool(re.search(r'PCF_A - START', one.get('screen.txt', '')))))


if __name__ == '__main__':
    main()
