"""Run_Research.bat's new steps (28 December 2026), every way they can go, by the real BATs under Wine in the cloud.

The BATs are the tree's own: Run_Research.bat, DB\\DB_BUILD_AND_RUN_AV.bat, DB\\DB_BUILD.bat, DB\\AV\\AV_RUN.bat. The Python programs behind them are stand-ins
that say what words they were given and end with the exit code the case asks for; so are Run_Studies.bat and DB_MOVIE.bat. Nothing
of a real tree, and no draw, is used. Wine is not Windows: this shows the paths through the BAT, not the owner's PC.
Run: python3 rehearse_under_wine.py <a_p_r_i_r_DEV> <an empty folder> <a script that runs a .bat under Wine and prints EXIT n>"""
import subprocess
import sys
from pathlib import Path

dev, folder, wine = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), sys.argv[3]
SAYS = 'import sys\nprint("  >> {0} was given:", " ".join(sys.argv[1:]))\nsys.exit({1})\n'
CASES = (       # (what is tried, the words, the job's code, DB_BUILD's or None for no DB folder, AV_RUN's or None for no AV, must be said)
    ('all well', '', 0, 0, 0, ('BOTH --if-needed', 'REAL --if-needed')),
    ('the job was given words', '--game OZLOTTO --no-update', 0, 0, 0, ('research --game OZLOTTO --no-update', 'BOTH --if-needed', 'REAL --if-needed')),
    ('the job did not end cleanly', '', 1, 0, 0, ('The studies and the databases were skipped: the research job did not end cleanly (exit code 1)',)),
    ('help', '--help', 0, 0, 0, ('The studies and the databases were skipped: help was asked for',)),
    ('a database is not built', '', 0, 3, 0, ('WARNING: a results database was not built, so the study AV was not run',)),
    ('the study is not done', '', 0, 0, 2, ('WARNING: the databases are whole, but the study AV was not done',)),
    ('a tree without DB', '', 0, None, None, ('DB_BUILD_AND_RUN_AV.bat is not in this tree',)),
    ('by hand, the new BAT alone', 'ALONE', 0, 0, 0, ('DB_BUILD was given: BOTH\n', 'AV_RUN was given: REAL\n')),
    ('by hand, a word it does not know', 'ALONE --maybe', 2, 0, 0, ('REFUSED: DB_BUILD_AND_RUN_AV.bat takes no word but --if-needed',)),
    ('by hand, a database is not built', 'ALONE', 3, 3, 0, ('WARNING: a results database was not built',)))
wrong = 0
for number, (what, words, job, database, study, due) in enumerate(CASES, 1):
    tree = folder / f'case {number}' / 'a tree_DEV'                      # a space in the path, as a tree may have
    (tree / 'src').mkdir(parents=True)
    (tree / 'ENVIRONMENT.ini').write_text('')
    (tree / 'Run_Research.bat').write_bytes((dev / 'Run_Research.bat').read_bytes())
    (tree / 'Run_Studies.bat').write_bytes(b'@echo off\r\necho   ^>^> the studies ran\r\nexit /b 1\r\n')        # their code changes nothing
    (tree / 'src' / 'research_command.py').write_text(SAYS.format('the job', job))
    scripts = tree / '.venv' / 'Scripts'
    scripts.mkdir(parents=True)
    subprocess.run(['cp', '-r', *map(str, Path(sys.argv[4]).iterdir()), str(scripts)], check=True)
    if database is not None:
        (tree / 'DB' / 'system').mkdir(parents=True)
        (tree / 'DB' / 'DB_BUILD.bat').write_bytes((dev / 'DB' / 'DB_BUILD.bat').read_bytes())
        (tree / 'DB' / 'DB_BUILD_AND_RUN_AV.bat').write_bytes((dev / 'DB' / 'DB_BUILD_AND_RUN_AV.bat').read_bytes())
        (tree / 'DB' / 'DB_MOVIE.bat').write_bytes(b'@echo off\r\necho   ^>^> the movie page was made\r\nexit /b 0\r\n')
        (tree / 'DB' / 'system' / 'db_build.py').write_text(SAYS.format('DB_BUILD', database))
    if study is not None:
        (tree / 'DB' / 'AV').mkdir()
        (tree / 'DB' / 'AV' / 'AV_RUN.bat').write_bytes((dev / 'DB' / 'AV' / 'AV_RUN.bat').read_bytes())
        (tree / 'DB' / 'AV' / 'av_run.py').write_text(SAYS.format('AV_RUN', study))
    start = folder / f'start_{number}.bat'
    alone = words.startswith('ALONE')
    called = 'DB\\DB_BUILD_AND_RUN_AV.bat' if alone else 'Run_Research.bat'
    start.write_bytes(f'@echo off\r\ncall "Z:{str(tree).replace("/", chr(92))}\\{called}" {words.removeprefix("ALONE")}\r\nexit /b %ERRORLEVEL%\r\n'.encode())
    said = subprocess.run(['bash', wine, str(start)], capture_output=True, text=True, timeout=120).stdout
    clean = '--maybe' not in words and (alone or job == 0 and '--help' not in words)
    # Wine's call makes any code but 0 a 1, where Windows hands it on as it is: so here only whether it failed can be seen
    checks = {'its own exit code': (said.rstrip().endswith('EXIT 0')) == (job == 0), 'what is due is said': all(words in said for words in due),
              'the studies': ('the studies ran' in said) == (clean and not alone), 'the databases': ('DB_BUILD was given' in said) == (clean and database is not None),
              'the study': ('AV_RUN was given' in said) == (clean and database == 0 and study is not None)}
    bad = [name for name, right in checks.items() if not right]
    wrong += bool(bad)
    print(f'=== {number}. {what}: {"AS IT SHOULD BE" if not bad else "WRONG: " + ", ".join(bad)}')
    print(said.rstrip().replace(str(folder), '<folder>'))
print(f'\n{len(CASES)} cases, {wrong} wrong')
sys.exit(bool(wrong))
