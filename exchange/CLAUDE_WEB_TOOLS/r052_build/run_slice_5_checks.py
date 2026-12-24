"""R-052 stage 4, slice 5: run every check of the slice so far, one after another, and print what each printed.

What this file is for
    The project's rule is that a check called executed comes with its script and its printed output. This runs
    the slice's checks as separate programs and prints each command, its exit code and the end of its output, so
    that one output file shows them all. It changes nothing: every program it starts only reads, or works in a
    temporary folder.
    The checks: pyflakes on the slice's Python and on the evidence scripts; DEV's tool
    (deploy/db_definitions.py CHECK); the slice's tests and the tests of the earlier slices of the database
    (which read the same folder); the form checker over every file of a_p_r_i_r_DEV that Git tracks or would
    track; and the slice's planted faults. It grows with the slice: each part adds its files here.
    The whole DEV suite is NOT run here: the slice so far adds and changes files in the database's own folder and
    among its tests, and one line of DEV's form checker (whose own tests are run here).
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
NEW_PYTHON = ['DB/system/db_find.py', 'DB/system/db_status.py', 'DB/system/db_session.py', 'DB/system/db_query.py',
              'DB/system/db_save.py', 'DB/system/db_open.py', 'DB/system/db_python.py', 'DB/system/db_software.py',
              'DB/system/db_build.py', 'DB/system/db_writer.py', 'DB/system/db_rows.py',
              'DB/system/db_report_files.py', 'DB/system/db_report_fields.py', 'DB/system/db_report_state.py',
              'DB/examples/10_one_row_of_everything.py', 'DB/examples/11_work_in_memory.py', 'deploy/file_form.py',
              'deploy/db_lists.py', 'tests/db_fixtures.py', 'tests/test_research_db_lists.py',
              'tests/test_research_db_report_files.py', 'tests/test_research_db_report_state.py',
              'tests/test_research_db_checks.py', 'tests/test_research_db_rows.py', 'tests/test_research_file_form.py',
              'tests/test_research_db_session.py', 'tests/test_research_db_query.py', 'tests/test_research_db_save.py',
              'tests/test_research_db_open.py', 'tests/test_research_db_examples.py', 'tests/test_research_db_build.py']
TESTS = ['test_research_db_session.py', 'test_research_db_query.py', 'test_research_db_save.py',
         'test_research_db_open.py', 'test_research_db_examples.py', 'test_research_db_build.py',
         'test_research_db_report_state.py', 'test_research_db_report_files.py', 'test_research_db_checks.py',
         'test_research_db_acceptance.py', 'test_research_db_rows.py', 'test_research_db_reference.py',
         'test_research_db_definitions.py', 'test_research_db_lists.py', 'test_research_file_form.py',
         'test_research_file_form_utf8.py']
# The planted faults that take minutes are run when their own part is built, and their outputs are kept beside
# this file; --quick leaves them out of a later run.
QUICK = '--quick' in sys.argv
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
    results.append(run('the settings read back on each way to a database (the review, finding R10)',
                       [python, '-B', f'../{HERE}/show_the_settings_on_each_route.py'], DEV,
                       dict(os.environ, PYTHONPATH=os.pathsep.join([paths, 'DB/system']))))
    results.append(run('the form checker over every tracked or new file of a_p_r_i_r_DEV',
                       [python, '-B', '-c', FORM_CHECK], DEV))
    if not QUICK:
        results += [run('the planted faults: the tools that work in a database',
                        [python, '-I', '-B', f'{HERE}/plant_db_working_faults.py'], Path('.')),
                    run('the planted faults: the build (the software, the fit, the writer, the command)',
                        [python, '-I', '-B', f'{HERE}/plant_db_build_faults.py'], Path('.'))]
    print(f'\nSLICE 5 CHECKS - END - {sum(results)} of {len(results)} ended with exit code 0'
          + ('' if all(results) else '; NOT every check passed'))
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main())
