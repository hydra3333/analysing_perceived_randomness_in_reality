"""R-052 stage 4, slice 7 and the answers to the review of slice 6: run the checks, one after another, and print them.

What this file is for
    The project's rule is that a check called executed comes with its script and its printed output. This runs the
    checks as separate programs and prints each command, its exit code and the end of its output. It changes nothing:
    every program it starts only reads, or works in a temporary folder.
    The checks: pyflakes; both DEV tools' CHECK; the tests of what changed; DEV's ignore lines tried in Git itself, in a
    new repository, on the names that a build and a save really give; the replay behind S6-4 in plain SQLite; the form
    of every file of a_p_r_i_r_DEV. The whole DEV suite, the planted faults and the drawing of the diagrams are run by
    themselves: their outputs are beside this file.
Which part of the specification it carries out
    doc/CODING_PRACTICES_v0_1.md, section 6 (proving a change); paper B, section 10.2 (the ignore lines).
Which of the project's own modules it uses
    db_build, db_session, db_find (DB/system/), for the names they give files
What uses it
    Nothing: it is evidence.   Run from the repository root, in an environment with the tree's packages and
    pyflakes:  python -B <this file>
"""
import os
import sqlite3
import subprocess
import sys
import tempfile
from pathlib import Path

DEV = Path('a_p_r_i_r_DEV')
HERE = 'exchange/CLAUDE_WEB_TOOLS/r052_build'
PYTHON = ['installer/db_delivery.py', 'deploy/db_lists.py', 'deploy/db_documents.py', 'DB/system/db_dictionary.py',
          'tests/test_research_db_documents.py', 'tests/test_research_db_delivery.py', 'tests/test_research_db_lists.py',
          'tests/test_research_db_save.py', 'tests/test_research_db_build.py']
TESTS = ['test_research_db_documents.py', 'test_research_db_definitions.py', 'test_research_db_delivery.py',
         'test_research_db_lists.py', 'test_research_db_save.py', 'test_research_db_build.py',
         'test_research_release.py', 'test_research_file_form.py', 'test_research_file_form_utf8.py']
WIDTH, KEPT = 120, 40
FORM_CHECK = ('import subprocess, sys; sys.path.insert(0, "deploy"); import file_form; '
              'names = subprocess.run(["git", "ls-files", "-c", "-o", "--exclude-standard", "."], '
              'capture_output=True, text=True, check=True).stdout.split("\\n"); '
              'names = [name for name in names if name]; '
              'faults = file_form.faults_of_files(".", names); '
              'print(f"{len(names)} files of a_p_r_i_r_DEV checked; {len(faults)} not in their form"); '
              'print(file_form.describe(faults) if faults else "FILE FORM - END - every file is in its form"); '
              'sys.exit(1 if faults else 0)')


def run(words: str, command: list, folder: Path, environment: dict | None = None) -> bool:
    """Run one check and print its command, its exit code and the end of what it printed. True if it ended with 0."""
    done = subprocess.run(command, cwd=folder, env=environment, capture_output=True, encoding='utf-8', errors='replace')
    lines = (done.stdout + done.stderr).rstrip('\n').split('\n')
    shown = ' '.join(command[1:])
    print(f'\n== {words}')
    print(f'   python {shown if len(shown) < 80 else shown[:77] + "..."}    (in {folder.as_posix()})')
    print(f'   exit code {done.returncode}')
    for line in lines[-KEPT:]:
        print('   ' + (line if len(line) <= WIDTH - 3 else line[:WIDTH - 6] + '...'))
    return done.returncode == 0


def ignore_lines() -> bool:
    """DEV's own .gitignore, tried by Git in a new repository on files with the names the software gives, and on names
    of the project's and of the owner's that must stay eligible."""
    sys.path[:0] = [str((DEV / 'DB/system').resolve())]
    import db_build
    import db_session
    stamp = db_build.stamp_now()
    built = db_build.DATABASE_NAME.format(game='POWERBALL', draw=1596, stamp=stamp)
    ignored = [built, db_build.WORKING_NAME.format(game='OZLOTTO', stamp=stamp),
               db_session.SAVING_NAME.format(game='OZLOTTO', stamp=stamp),
               db_build.FAILED_NAME.format(game='POWERBALL', stamp=stamp), Path(built).stem + db_build.REPORT_ENDING,
               'my_copy.sqlite', 'mine/old.sqlite', built + '-journal', built + '-wal', built + '-shm']
    kept = [path.relative_to(DEV / 'DB').as_posix() for path in sorted((DEV / 'DB').rglob('*'))
            if path.is_file() and '__pycache__' not in path.parts and path.suffix != '.sqlite']
    kept += ['DB_INSTALL_OWNER.ini', 'my_work.sql', 'my_answers.csv', 'DB_POWERBALL_notes.txt', 'build_report.txt',
             'archived/x.sql', 'mine/a.build_report.txt', 'MY_WORK_POWERBALL_d1596_' + stamp + '.sql']
    with tempfile.TemporaryDirectory() as folder:
        root = Path(folder)
        subprocess.run(['git', 'init', '-q', '.'], cwd=root, check=True)
        (root / '.gitignore').write_bytes((DEV / '.gitignore').read_bytes())
        for name in ignored + kept:
            place = root / 'DB' / name
            place.parent.mkdir(parents=True, exist_ok=True)
            place.write_bytes(b'x')
        found = set(subprocess.run(['git', 'ls-files', '-o', '--exclude-standard', 'DB'], cwd=root, check=True,
                                   capture_output=True, text=True).stdout.split('\n')) - {''}
    right = found == {f'DB/{name}' for name in kept}
    print('\n== DEV\'s ignore lines, tried in Git')
    print(f'   {len(ignored)} names of databases, companions and reports ignored; {len(kept)} other names of DB eligible: '
          + ('as they should be' if right else f'WRONG: {sorted(found ^ {f"DB/{name}" for name in kept})}'))
    return right


def replay() -> bool:
    """S6-4 in plain SQLite: a parent's row put in before the only index that makes its field unique, on a new database
    each time: with the checks deferred, as DB_QUERY runs a file, and not; and with the index made first."""
    print(f'\n== S6-4: the parent\'s row alone, in plain SQLite {sqlite3.sqlite_version}, each on a new database')
    answers = []
    for index_first in (False, True):
        for deferred in (True, False):
            database = sqlite3.connect(':memory:', isolation_level=None)
            database.execute('PRAGMA foreign_keys = ON')
            database.execute('BEGIN')
            database.execute(f'PRAGMA defer_foreign_keys = {"ON" if deferred else "OFF"}')
            index = 'CREATE UNIQUE INDEX i ON p (a)'
            try:
                for sql in ['CREATE TABLE p (a, b)', 'CREATE TABLE k (x REFERENCES p (a))', *([index] if index_first else []),
                            "INSERT INTO p VALUES (1, 'one')", *([] if index_first else [index]), 'COMMIT']:
                    database.execute(sql)
                answer = 'goes in'
            except sqlite3.OperationalError as fault:
                answer = f'refused at "{sql}": {fault}'
            database.close()
            answers.append(answer)
            print(f'   index {"first" if index_first else "last "}, checks {"deferred" if deferred else "at once "}: {answer}')
    return 'foreign key mismatch' in answers[0] and answers[1:] == ['goes in'] * 3


def main() -> int:
    """Run every check. Returns 0 if each was as it should be, else 1."""
    python = sys.executable
    paths = os.pathsep.join(['src', 'src/methods', 'tests', 'deploy', '.'])
    with_paths = dict(os.environ, PYTHONPATH=paths)
    results = [run('pyflakes on the Python', [python, '-m', 'pyflakes'] + PYTHON, DEV),
               run('pyflakes on the evidence scripts', [python, '-m', 'pyflakes', HERE], Path('.')),
               run('the made parts of the definitions', [python, '-I', '-B', 'deploy/db_definitions.py', 'CHECK'], DEV),
               run('the documents', [python, '-I', '-B', 'deploy/db_documents.py', 'CHECK'], DEV)]
    for name in TESTS:
        results.append(run(f'the tests of {name}',
                           [python, '-B', '-m', 'unittest', 'discover', '-s', 'tests', '-p', name], DEV, with_paths))
    results += [ignore_lines(), replay(), run('the form of every file of a_p_r_i_r_DEV', [python, '-c', FORM_CHECK], DEV)]
    print(f'\nSLICE 7 CHECKS - END - {sum(results)} of {len(results)} as they should be')
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main())
