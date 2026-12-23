"""R-052 stage 4, slice 3: plant faults in the roster and the acceptance of a game's science, and show that their
tests catch each one.

What this file is for
    The coding practices ask that each rule has a test with a planted fault. This copies what the tests read
    (DEV's src, deploy, DB/system, the test file and the engine's fixtures) to a temporary folder, weakens one
    rule of DB/system/db_acceptance.py there at a time, runs tests/test_research_db_acceptance.py in the copy, and
    prints whether the tests failed, as they must, and which of them did. Nothing in the repository is changed.
Which part of the specification it carries out
    doc/CODING_PRACTICES_v0_1.md, section 6; the rules are those of
    doc/Predictive_Randomness_R052_Model_And_Loader_Design_v0_8.md, section 7.1 steps 2 and 3, and of the coverage
    paper v0.5, sections 2.0 and 6.
Which of the project's own modules it uses
    none: it runs the test module as a separate program.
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
TESTS = ('tests/test_research_db_acceptance.py', 'tests/research_fixtures.py')
MODULE = 'DB/system/db_acceptance.py'
# Each planted fault: what it breaks, the module's own words (written once in it), and what they become.
FAULTS = [
    ('a method folder that fails its checks is not a fault',
     "    faults = [f'the method folder {name} fails its checks: {why}' for name, why in refused]", '    faults = []'),
    ('a retirement file that cannot be read is taken as a retirement',
     '                method_flags.status_of(variant.folder, game)', '                pass'),
    ('a retired variant is included',
     '        if (variant.folder / method_flags.RETIRED_NAME).is_file():', '        if False:'),
    ('a variant that does not support the game is included',
     '        elif not variant.supports(game_id):', '        elif False:'),
    ('stored results with no software are not named',
     '    omitted += [(identity, NO_SOFTWARE) for identity in lists_of_variants_not_installed(tree_root, game_id, '
     'in_tree)]', '    omitted += []'),
    ('a QA or a PROD is not held to its installed record', '    if role in RECORDED_ROLES:', '    if False:'),
    ('an earlier success excuses a later attempt', '    entry = covering[-1]', '    entry = covering[0]'),
    ('any one ending of the game is taken as a clean finish at N',
     '    if len(mine) != 1 or not str(mine[0]).startswith(wanted):', '    if len(mine) != 1:'),
    ('a failure that names no game is passed over', '    for text in nameless:', '    for text in []:'),
    ('every failure of the game is set aside, as if all were reports not made',
     "        if words.startswith(f'{game_id}: {REPORTS_NOT_MADE}'):", '        if True:'),
    ('reports that were not made refuse the science',
     "        if words.startswith(f'{game_id}: {REPORTS_NOT_MADE}'):", '        if False:'),
    ('a recorded block of the prevailing series is not looked at',
     '    if found.records.blocked is not None:', '    if False:'),
    ('a fault in the roster does not stop the game', '    if found.roster.faults:', '    if False:'),
    ('a job log line that is cut short is passed over',
     "            raise ValueError(f'{path}: line {number} is not a record of a job (it may have been cut short)')",
     '            continue'),
    ('an entry that does not say how its games ended is read as if it did',
     '    if not isinstance(endings, list) or not isinstance(failed, list):',
     '    endings, failed = endings or [f"{game_id}: " + FINISHED_WORDS.format(draw=last_draw)], failed or []\n'
     '    if False:'),
    ('a failed backup after the job is not shown',
     "    shown += [f'Shown only, and not a fault of a game: {note}' for note in notes]", '    shown += []'),
]


def run_tests(tree: Path) -> tuple:
    """Run the test module in the copy. Returns (exit code, the names of the tests that failed, the last line)."""
    run = subprocess.run([sys.executable, '-B', '-m', 'unittest', TESTS[0]], cwd=tree, capture_output=True,
                         encoding='utf-8', errors='replace')
    failed = sorted(set(re.findall(r'^(?:FAIL|ERROR): (test_\w+)', run.stderr, re.MULTILINE)))
    return run.returncode, failed, run.stderr.strip().splitlines()[-1]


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
        path = tree / MODULE
        kept = path.read_bytes()
        text = kept.decode('utf-8').replace('\r\n', '\n')
        for words, old, new in FAULTS:
            if text.count(old) != 1:
                print(f'  NOT PLANTED  {words}: the words to change are in the module {text.count(old)} times')
                results.append(False)
                continue
            path.write_bytes(text.replace(old, new).replace('\n', '\r\n').encode('utf-8'))
            code, failed, _ = run_tests(tree)
            path.write_bytes(kept)
            results.append(code != 0 and bool(failed))
            print(f'  {"caught" if results[-1] else "NOT CAUGHT"}  {words}')
            for test in failed:
                print(f'              by {test}'[:120])
    print(f'PLANTED FAULTS - END - {sum(results)} of {len(results)} caught'
          + ('' if all(results) else '; NOT every fault was caught'))
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main())
