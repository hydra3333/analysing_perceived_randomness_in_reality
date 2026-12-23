"""R-052 stage 4, slice 2: run every check of the slice, one after another, and print what each printed.

What this file is for
    The project's rule is that a check called executed comes with its script and its printed output. This runs
    the slice's checks as separate programs and prints each command, its exit code and the end of its output, so
    that one output file shows them all. It changes nothing: every program it starts only reads, or works in a
    temporary folder.
    The checks: pyflakes on the slice's Python; DEV's tool (deploy/db_definitions.py CHECK); the slice's tests and
    the tests of what the slice touches (the reader of the two lists, the file form twice, the game definitions,
    which use the form checker); the form checker over every file of a_p_r_i_r_DEV that Git tracks or would
    track; the built definitions against the design's sketch; and the planted faults, of both parts of the slice
    (the second part added the check queries, their reader and their tests).
    The whole DEV suite is NOT run here: the slice adds files in a new folder that no engine, method, reporting
    or installer program reads, and changes one shared line (the kind '.sql' in the form checker's table).
Which part of the specification it carries out
    doc/CODING_PRACTICES_v0_1.md, section 6 (proving a change).
Which of the project's own modules it uses
    none: each check is run as a separate program.
What uses it
    Nothing: it is evidence.   Run from the repository root, in an environment with the tree's packages and
    pyflakes:  python -B <this file>
"""
import os
import subprocess
import sys
from pathlib import Path

DEV = Path('a_p_r_i_r_DEV')
HERE = 'exchange/CLAUDE_WEB_TOOLS/r052_build'
NEW_PYTHON = ['DB/system/db_report_fields.py', 'DB/system/db_dictionary.py', 'DB/system/db_checks.py',
              'deploy/db_definitions.py', 'tests/test_research_db_definitions.py', 'tests/test_research_db_checks.py']
TESTS = ['test_research_db_definitions.py', 'test_research_db_checks.py', 'test_research_db_lists.py',
         'test_research_file_form.py', 'test_research_file_form_utf8.py', 'test_research_game_definitions.py']
# The widest line printed, and how many of a check's last lines are kept.
WIDTH, KEPT = 120, 60
FORM_CHECK = ('import subprocess, sys; sys.path.insert(0, "deploy"); import file_form; '
              'names = subprocess.run(["git", "ls-files", "-c", "-o", "--exclude-standard", "."], '
              'capture_output=True, text=True, check=True).stdout.split("\\n"); '
              'names = [name for name in names if name]; '
              'faults = file_form.faults_of_files(".", names); '
              'print(f"{len(names)} files of a_p_r_i_r_DEV checked; {len(faults)} not in their form"); '
              'print(file_form.describe(faults) if faults else "FILE FORM - END - every file is in its form"); '
              'sys.exit(1 if faults else 0)')


def run(words: str, command: list, folder: Path, environment: dict | None = None) -> bool:
    """Run one check and print its command, its exit code and the end of what it printed. Returns True if it
    ended with exit code 0."""
    done = subprocess.run(command, cwd=folder, env=environment, capture_output=True, encoding='utf-8',
                          errors='replace')
    lines = (done.stdout + done.stderr).rstrip('\n').split('\n')
    shown = ' '.join(command[1:])
    print(f'\n== {words}')
    print(f'   python {shown if len(shown) < 80 else shown[:77] + "..."}    (in {folder.as_posix()})')
    print(f'   exit code {done.returncode}')
    if len(lines) > KEPT:
        print(f'   ... ({len(lines) - KEPT} earlier lines not shown)')
    for line in lines[-KEPT:]:
        print('   ' + (line if len(line) <= WIDTH - 3 else line[:WIDTH - 6] + '...'))
    return done.returncode == 0


def main() -> int:
    """Run every check. Returns 0 if each ended with exit code 0, else 1."""
    python = sys.executable
    paths = os.pathsep.join(['src', 'src/methods', 'tests', 'deploy', '.'])
    with_paths = dict(os.environ, PYTHONPATH=paths)
    results = [run('pyflakes on the slice\'s Python', [python, '-m', 'pyflakes'] + NEW_PYTHON, DEV),
               run('pyflakes on the evidence scripts', [python, '-m', 'pyflakes', HERE], Path('.')),
               run('DEV\'s tool: the made parts against the reporting part',
                   [python, '-I', '-B', 'deploy/db_definitions.py', 'CHECK'], DEV)]
    for name in TESTS:
        results.append(run(f'the tests of {name}',
                           [python, '-B', '-m', 'unittest', 'discover', '-s', 'tests', '-p', name], DEV, with_paths))
    results += [run('the form checker over every tracked or new file of a_p_r_i_r_DEV',
                    [python, '-B', '-c', FORM_CHECK], DEV),
                run('the built definitions against the design\'s sketch',
                    [python, '-I', '-B', f'{HERE}/check_definition_against_sketch.py'], Path('.')),
                run('the planted faults: the definitions, the dictionary, the rule and the tool',
                    [python, '-I', '-B', f'{HERE}/plant_db_definition_faults.py'], Path('.')),
                run('the planted faults: the check queries and their reader',
                    [python, '-I', '-B', f'{HERE}/plant_db_check_faults.py'], Path('.'))]
    print(f'\nSLICE 2 CHECKS - END - {sum(results)} of {len(results)} ended with exit code 0'
          + ('' if all(results) else '; NOT every check passed'))
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main())
