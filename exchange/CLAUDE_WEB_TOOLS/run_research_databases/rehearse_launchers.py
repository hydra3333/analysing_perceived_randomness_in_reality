"""Run_Research.bat and DB_BUILD_AND_RUN_AV.bat, every way they can go: which program each calls, how often, in what order, and
with which exit code.

The BATs are the tree's own: Run_Research.bat, DB\\DB_BUILD_AND_RUN_AV.bat, DB\\DB_BUILD.bat, DB\\AV\\AV_RUN.bat. The Python programs
behind them are stand-ins that say what words they were given and end with the exit code the case asks for; so are
Run_Studies.bat and DB_MOVIE.bat. The tree is only read. No draw, no database and nothing of a real tree is used.
On Windows, with the tree's own Python:
    python.exe -I -B rehearse_launchers.py <a_p_r_i_r_DEV> <a folder that is not there yet>
In the cloud, under Wine, two more words: <w.sh, which runs a .bat and prints EXIT n> <a Windows Python's folder>.
Wine is not Windows: its call makes any failing code a 1. The script finds out which it has, and says so."""
import os
import shutil
import subprocess
import sys
from pathlib import Path

dev, folder, wine = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), sys.argv[3:]
SAYS = 'import sys\nprint("  >> {0}", *sys.argv[1:])\nsys.exit({1})\n'
JOB, STUDIES, BUILD, MOVIE = 'JOB research', 'STUDIES', 'DB_BUILD BOTH --if-needed', 'MOVIE'
AV = 'AV_RUN REAL --if-needed'
# What is tried; the BAT; its words; the codes the job, the studies, DB_BUILD and AV_RUN end with (None: the file is not in the
# tree); the calls that must be made, in this order and no others; the BAT's own exit code; and what must be said.
RESEARCH, BOTH = 'Run_Research.bat', 'DB\\DB_BUILD_AND_RUN_AV.bat'
CASES = (
    ('all well', RESEARCH, '', (0, 0, 0, 0), (JOB, STUDIES, BUILD, MOVIE, AV), 0, ''),
    ('a study did not end well, all else did', RESEARCH, '', (0, 1, 0, 0), (JOB, STUDIES, BUILD, MOVIE, AV), 0, ''),
    ('the job was given words', RESEARCH, '--game OZLOTTO --no-update', (0, 0, 0, 0),
     (f'{JOB} --game OZLOTTO --no-update', STUDIES, BUILD, MOVIE, AV), 0, ''),
    ('the job did not end cleanly', RESEARCH, '', (3, 0, 0, 0), (JOB,), 3, 'the research job did not end cleanly (exit code 3)'),
    ('help', RESEARCH, '--help', (0, 0, 0, 0), (f'{JOB} --help',), 0, 'were skipped: help was asked for'),
    ('a database is not built', RESEARCH, '', (0, 0, 3, 0), (JOB, STUDIES, BUILD), 0, 'WARNING: a results database was not built'),
    ('the study AV is not done', RESEARCH, '', (0, 0, 0, 2), (JOB, STUDIES, BUILD, MOVIE, AV), 0, 'but the study AV was not done'),
    ('no Run_Studies.bat', RESEARCH, '', (0, None, 0, 0), (JOB, BUILD, MOVIE, AV), 0, 'WARNING: Run_Studies.bat is missing'),
    ('a tree without DB', RESEARCH, '', (0, 0, None, None), (JOB, STUDIES), 0, 'DB_BUILD_AND_RUN_AV.bat is not in this tree'),
    ('by hand', BOTH, '', (0, 0, 0, 0), ('DB_BUILD BOTH', MOVIE, 'AV_RUN REAL'), 0, ''),
    ('by hand, only if needed', BOTH, '--IF-NEEDED', (0, 0, 0, 0), ('DB_BUILD BOTH --IF-NEEDED', MOVIE, 'AV_RUN REAL --IF-NEEDED'), 0, ''),
    ('by hand, a database is not built', BOTH, '', (0, 0, 3, 0), ('DB_BUILD BOTH',), 3, 'WARNING: a results database was not built'),
    ('by hand, the study is not done', BOTH, '', (0, 0, 0, 2), ('DB_BUILD BOTH', MOVIE, 'AV_RUN REAL'), 2, 'but the study AV was not done'),
    ('by hand, a word it does not know', BOTH, '--maybe', (0, 0, 0, 0), (), 2, 'takes no word but --if-needed'))


def run_bat(path: Path, words: str = '') -> tuple:
    """Run a .bat by another that calls it, as a person's window would. Returns (its exit code, what it said)."""
    start, windows = folder / 'start.bat', f'Z:{path}'.replace('/', '\\') if wine else str(path)
    start.write_bytes(f'@echo off\r\ncall "{windows}" {words}\r\nexit /b %ERRORLEVEL%\r\n'.encode())
    asked = ['bash', wine[0], str(start)] if wine else ['cmd', '/d', '/c', str(start)]
    done = subprocess.run(asked, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=300)
    said = done.stdout.decode('utf-8', 'replace').replace('\r\n', '\n').rstrip()
    if wine:
        said, _, code = said.rpartition('EXIT ')
        return int(code), said.rstrip()
    return done.returncode, said


folder.mkdir(parents=True)
if wine:
    shutil.copytree(wine[1], folder / 'venv' / 'Scripts', ignore_dangling_symlinks=True)
else:
    subprocess.run([sys.executable, '-I', '-m', 'venv', '--without-pip', str(folder / 'venv')], check=True)
(folder / 'three.bat').write_bytes(b'@echo off\r\nexit /b 3\r\n')
exact = run_bat(folder / 'three.bat')[0] == 3
print('exit codes: ' + ('each is checked exactly' if exact else 'this call makes every failing code a 1, so only failed or not is checked'))
wrong = 0
for number, (what, bat, words, codes, calls, own, due) in enumerate(CASES, 1):
    tree, (job, studies, build, study) = folder / f'case {number}' / 'a tree_DEV', codes          # a space in the path, on purpose
    for name in ('src', 'DB/system', 'DB/AV') if build is not None else ('src',):
        (tree / name).mkdir(parents=True)
    shutil.copytree(folder / 'venv', tree / '.venv')
    files = {'ENVIRONMENT.ini': b'', 'Run_Research.bat': (dev / 'Run_Research.bat').read_bytes(),
             'src/research_command.py': SAYS.format('JOB', job).encode()}
    if studies is not None:
        files['Run_Studies.bat'] = f'@echo off\r\necho   ^>^> STUDIES\r\nexit /b {studies}\r\n'.encode()
    if build is not None:
        files |= {name: (dev / name).read_bytes() for name in ('DB/DB_BUILD_AND_RUN_AV.bat', 'DB/DB_BUILD.bat', 'DB/AV/AV_RUN.bat')}
        files |= {'DB/DB_MOVIE.bat': b'@echo off\r\necho   ^>^> MOVIE\r\nexit /b 0\r\n',
                  'DB/system/db_build.py': SAYS.format('DB_BUILD', build).encode(),
                  'DB/AV/av_run.py': SAYS.format('AV_RUN', study).encode()}
    for name, content in files.items():
        (tree / name).write_bytes(content)
    code, said = run_bat(tree / bat.replace('\\', os.sep), words)
    made = tuple(line.removeprefix('  >> ').rstrip() for line in said.split('\n') if line.startswith('  >> '))
    warned, must_warn = 'WARNING' in said, 'WARNING' in due or 'not done' in due
    held = {'the calls': made == calls, 'the exit code': code == own if exact else (code == 0) == (own == 0),
            'what is said': due in said and warned == must_warn}
    bad = [name for name, right in held.items() if not right]
    wrong += bool(bad)
    verdict = 'WRONG: ' + ', '.join(bad) if bad else 'AS IT SHOULD BE'
    print(f'\n=== {number}. {what}: {verdict}   (exit code {code}; calls: {"; ".join(made) or "none"})')
    print(said)
print(f'\n{len(CASES)} cases, {wrong} wrong')
sys.exit(bool(wrong))
