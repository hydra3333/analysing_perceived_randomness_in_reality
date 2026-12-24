"""R-052 stage 4, slice 6: run the checks of the delivery, one after another, and print what each printed.

What this file is for
    The project's rule is that a check called executed comes with its script and its printed output. This runs
    the slice's checks as separate programs and prints each command, its exit code and the end of its output. It
    changes nothing: every program it starts only reads, or works in a temporary folder.
    The checks: pyflakes on the Python that changed and on the evidence scripts; the tests of the delivery, of the
    release and its receiver, of the tree commands, of the installed record and of the database; the form checker
    over every file of a_p_r_i_r_DEV; and what the owner sees at each command. The whole DEV suite and the planted
    faults take longer and are run by themselves: their outputs are beside this file.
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
NEW_PYTHON = [f'installer/{name}.py' for name in ('db_delivery', 'layout', 'planner', 'receiver', 'copying',
                                                  'release_check')]
NEW_PYTHON += ['deploy/db_lists.py', 'deploy/release_tools.py', 'DB/system/db_software.py', 'DB/system/db_build.py',
               'DB/system/db_query.py', 'DB/system/db_report_files.py', 'DB/system/db_save.py',
               'DB/system/db_session.py', 'DB/system/db_writer.py', 'tests/research_fixtures.py',
               'tests/test_research_db_delivery.py', 'tests/test_research_db_build.py',
               'tests/test_research_db_query.py', 'tests/test_research_db_save.py']
TESTS = ['test_research_db_delivery.py', 'test_research_release.py', 'test_research_tree_commands.py',
         'test_research_installed_record.py', 'test_research_db_lists.py', 'test_research_db_build.py',
         'test_research_db_session.py', 'test_research_db_query.py', 'test_research_db_save.py',
         'test_research_db_open.py', 'test_research_db_examples.py', 'test_research_db_report_files.py',
         'test_research_file_form.py', 'test_research_file_form_utf8.py']
# The widest line printed, and how many of a check's last lines are kept.
WIDTH, KEPT = 120, 90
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
    results.append(run('what the owner sees at each command of the delivery',
                       [python, '-B', f'../{HERE}/show_what_the_delivery_says.py'], DEV,
                       dict(os.environ, PYTHONPATH=os.pathsep.join([paths, 'DB/system']))))
    results.append(run('the form checker over every tracked or new file of a_p_r_i_r_DEV',
                       [python, '-B', '-c', FORM_CHECK], DEV))
    print(f'\nSLICE 6 CHECKS - END - {sum(results)} of {len(results)} ended with exit code 0'
          + ('' if all(results) else '; NOT every check passed'))
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main())
