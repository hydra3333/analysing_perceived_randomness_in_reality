"""R-052 stage 4, slice 2: plant faults in the check queries and in their reader, and show that the tests catch
each one.

What this file is for
    The tests of the checks plant faults in a sound database and ask that each check finds its own. This plants
    faults one level up, in the checks themselves: each check in turn is replaced by a query that never returns a
    row (a check that has gone blind), one check is made to speak on a sound database, and the reader's rules are
    weakened one at a time. After each, tests/test_research_db_checks.py is run in a temporary copy and must
    fail. Nothing in the repository is changed.
Which part of the specification it carries out
    doc/CODING_PRACTICES_v0_1.md, section 6; the rules are those of
    doc/Predictive_Randomness_R052_Model_And_Loader_Design_v0_8.md, section 7.2.
Which of the project's own modules it uses
    none: it runs the test module as a separate program, and reads the check file as text.
What uses it
    Nothing: it is evidence.   Run from the repository root:  python -I -B <this file>
"""
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

DEV = Path('a_p_r_i_r_DEV')
TESTS = ('tests/test_research_db_checks.py', 'tests/test_research_db_definitions.py')
READER = 'DB/system/db_checks.py'
CHECKS = ('DB/system/check_POWERBALL.sql', 'DB/system/check_OZLOTTO.sql')
BLIND = 'SELECT 1 AS chk_nothing WHERE 0;'
# Faults in the reader and the runner: what each breaks, the reader's own words, and what they become.
READER_FAULTS = [
    ('SQL that belongs to no check is passed over', '            if _sql_of(line):', '            if False:'),
    ('a check named twice is accepted', '            if name in names:', '            if False:'),
    ('a check need not say what it must return', '                if not said.startswith(FIRST_WORDS):',
     '                if False:'),
    ('a check may be a statement that changes the database',
     '                if not line.startswith(STATEMENT_BEGINNINGS):', '                if False:'),
    ('a check that never ends is dropped without a word',
     "    if name is not None:\n        raise ChecksRefused(f'line {begun_at}: the check \"{name}\" has no statement "
     "that ends with \";\". Complete it.')", '    if False:\n        pass'),
    ('a file with no check is accepted', '    if not checks:', '    if False:'),
    ('the runner says there are no more rows when there are',
     '    return Finding(columns, tuple(rows[:rows_shown]), len(rows) > rows_shown)',
     '    return Finding(columns, tuple(rows[:rows_shown]), False)'),
    ('the runner returns every row, however many', '    rows = cursor.fetchmany(rows_shown + 1)',
     '    rows = cursor.fetchall()\n    rows_shown = len(rows)'),
]


def run_tests(tree: Path) -> tuple:
    """Run the checks' test module in the copy. Returns (exit code, the names of the tests that failed, the last
    line printed)."""
    run = subprocess.run([sys.executable, '-B', '-m', 'unittest', TESTS[0]], cwd=tree, capture_output=True,
                         encoding='utf-8', errors='replace')
    failed = sorted(set(re.findall(r'^(?:FAIL|ERROR): (test_\w+)', run.stderr, re.MULTILINE)))
    return run.returncode, failed, run.stderr.strip().splitlines()[-1]


def statement_of(text: str, name: str) -> str:
    """The statement of one check in a check file's text (line feeds), from its first line to its ';' line."""
    lines = text.split('\n')
    start = lines.index(f'-- CHECK {name}') + 1
    while lines[start].startswith('--'):
        start += 1
    end = start
    while not lines[end].split('--')[0].rstrip().endswith(';'):
        end += 1
    return '\n'.join(lines[start:end + 1])


def main() -> int:
    """Plant each fault and print whether the tests caught it. Returns 0 if every one was caught, else 1."""
    results = []
    with tempfile.TemporaryDirectory() as folder:
        tree = Path(folder)
        for name in ('src', 'deploy', 'DB/system'):
            shutil.copytree(DEV / name, tree / name, ignore=shutil.ignore_patterns('__pycache__', '*.sqlite'))
        (tree / 'tests').mkdir()
        for name in TESTS:
            shutil.copy2(DEV / name, tree / name)
        code, failed, last = run_tests(tree)
        print(f'  the copy as it is: {last}')
        if code != 0:
            print('PLANTED FAULTS - END - STOP: the tests do not pass before any fault is planted')
            return 1

        def plant(words: str, changes: dict) -> None:
            """Write the changed files, run the tests, put the files back, and print what happened."""
            kept = {name: (tree / name).read_bytes() for name in changes}
            for name, text in changes.items():
                (tree / name).write_bytes(text.replace('\n', '\r\n').encode('utf-8'))
            code, failed, _ = run_tests(tree)
            for name, data in kept.items():
                (tree / name).write_bytes(data)
            results.append(code != 0 and bool(failed))
            print(f'  {"caught" if results[-1] else "NOT CAUGHT"}  {words}')
            for test in failed:
                print(f'              by {test}'[:120])

        texts = {name: (tree / name).read_bytes().decode('utf-8').replace('\r\n', '\n') for name in CHECKS + (READER,)}
        names = re.findall(r'^-- CHECK ([a-z0-9_]+)$', texts[CHECKS[0]], re.MULTILINE)
        for name in names:
            plant(f'the check {name} has gone blind (both games)',
                  {path: texts[path].replace(statement_of(texts[path], name), BLIND) for path in CHECKS})
        loud = statement_of(texts[CHECKS[0]], 'pending_draw_has_no_number')
        plant('a check speaks on a sound database (pending_draw_has_no_number reads the drawn draws too)',
              {path: texts[path].replace(loud, loud.replace('drw_has_drawn_results = 0', 'drw_has_drawn_results = 1'))
               for path in CHECKS})
        plant('the two games\' check files differ below the header',
              {CHECKS[1]: texts[CHECKS[1]].replace('HAVING count(ovg_ovd_index) <> 6;',
                                                   'HAVING count(ovg_ovd_index) <> 6 ;')})
        plant('a column of a check does not begin chk_',
              {path: texts[path].replace('count(tkr_type) AS chk_results', 'count(tkr_type) AS results')
               for path in CHECKS})
        for words, old, new in READER_FAULTS:
            if texts[READER].count(old) != 1:
                print(f'  NOT PLANTED  {words}: the words to change are in the reader {texts[READER].count(old)} times')
                results.append(False)
                continue
            plant(words, {READER: texts[READER].replace(old, new)})
    print(f'PLANTED FAULTS - END - {sum(results)} of {len(results)} caught'
          + ('' if all(results) else '; NOT every fault was caught'))
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main())
