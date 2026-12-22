"""Plant faults in a copy of count_ranking_csvs.py, one at a time, and show that its tests then fail.

Each fault undoes one of the corrections the reviewer asked for (C1 to C3 of its stage 2 review). The copy is made in
a temporary folder and loaded before the committed tests run, so that they test the copy; no committed file is
touched.
Run from the repository root:  python -I -B exchange/CLAUDE_WEB_TOOLS/r052/planted_faults_count_ranking_csvs.py
"""
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT, TESTS = 'count_ranking_csvs.py', 'test_count_ranking_csvs.py'
# Run the committed tests on the copy: the copy is imported first, so the tests' own import finds it already loaded.
RUN_TESTS_ON_COPY = ('import runpy, sys; sys.path.insert(0, sys.argv[1]); import count_ranking_csvs; '
                     'sys.argv = sys.argv[2:]; runpy.run_path(sys.argv[0], run_name="__main__")')
# Each fault: what it undoes, the text replaced, and what replaces it.
FAULTS = (
    ('C2: failing to look at a path is taken as nothing being there',
     "    except OSError as fault:\n        raise CountFault(f'{path} cannot be looked at ({type(fault).__name__}: "
     "{fault}).') from None\n    if redirected(status):",
     "    except OSError:\n        return None\n    if redirected(status):"),
     ('C2: a lock that cannot be looked at lets the count start',
     "        return (f'it cannot be told whether a command is at work in this tree: {path} cannot be looked at '\n"
     "                f'({type(fault).__name__}: {fault}).')",
     "        return None"),
    ('C2: a link or junction is no longer refused',
     "    return stat.S_ISLNK(status.st_mode) or bool(", "    return False and bool("),
    ('C3: a list of draws is no longer checked before it becomes a set',
     "    if type(value) is not list or any(type(draw) is not int for draw in value) or len(set(value)) != "
     "len(value):", "    if False:"),
    ('C3: a span of any length is walked through',
     "    if last - first + 1 > MOST_DRAWS_IN_SPAN:", "    if False:"),
    ('C3: a draw folder spelt another way is counted',
     "        if draw is None or folder != f'd{draw:05d}' or not file_name.startswith(start):",
     "        if draw is None or not file_name.startswith(f'rank_{game_id}_d'):"),
    ('C1: a reversed span is used as if it were a span',
     "    if first > last:\n        return None, f'the earliest first target, {first}, is after reported_to, {last}'\n",
     ""),
)


def main() -> int:
    """Returns 0 if the unchanged copy passes and every planted fault makes the tests fail; 1 otherwise."""
    source = (HERE / SCRIPT).read_text(encoding='utf-8').replace('\r\n', '\n')
    escaped = 0
    with tempfile.TemporaryDirectory() as scratch:
        for words, old, new in (('no fault planted', '', ''), *FAULTS):
            if old and source.count(old) != 1:
                print(f'NOT PLANTED (the text is not there exactly once): {words}')
                escaped += 1
                continue
            (Path(scratch) / SCRIPT).write_text(source.replace(old, new) if old else source, encoding='utf-8')
            ran = subprocess.run([sys.executable, '-I', '-B', '-c', RUN_TESTS_ON_COPY, scratch, str(HERE / TESTS)],
                                 capture_output=True, text=True, timeout=300)
            failed = sorted({line.split(' (')[0].split(': ', 1)[1] for line in ran.stderr.splitlines()
                             if line.startswith(('FAIL: ', 'ERROR: '))})
            passed = ran.returncode == 0 and not failed and 'Ran 24 tests' in ran.stderr
            as_expected = passed if not old else not passed
            escaped += not as_expected
            print(f'{"as expected" if as_expected else "NOT AS EXPECTED"}: {words}: '
                  + (f'{len(failed)} test(s) failed: {", ".join(failed)}' if failed else
                     'every test passed' if passed else f'the tests did not finish (exit code {ran.returncode})'))
    print('PLANTED FAULTS - END - ' + ('every fault was caught' if not escaped else f'{escaped} NOT AS EXPECTED'))
    return 1 if escaped else 0


if __name__ == '__main__':
    sys.exit(main())
