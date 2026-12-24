"""R-052 stage 4, slice 3: plant faults in the reading of a game's stored science into rows, and show that its
tests catch each one.

What this file is for
    The coding practices ask that each rule has a test with a planted fault. This copies what the tests read
    (DEV's src, deploy, DB/system, the test files and the engine's fixtures) to a temporary folder, weakens one
    rule of DB/system/db_rows.py there at a time, runs tests/test_research_db_rows.py in the copy, and prints
    whether the tests failed, as they must, and which of them did. Nothing in the repository is changed.
Which part of the specification it carries out
    doc/CODING_PRACTICES_v0_1.md, section 6; the rules are those of
    doc/Predictive_Randomness_R052_Model_And_Loader_Design_v0_8.md, sections 7.1 and 7.2, and of the coverage
    paper v0.5, sections 2.2 to 2.6.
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
TESTS = ('tests/test_research_db_rows.py', 'tests/test_research_db_definitions.py', 'tests/research_fixtures.py')
MODULE = 'DB/system/db_rows.py'
# Each planted fault: what it breaks, the module's own words (written once in it), and what they become.
FAULTS = [
    ('a SHA-256 is taken as it comes', "    if type(text) is not str or reader.SHA256_FORM.fullmatch(text) is None:",
     '    if False:'),
    ("an earlier ledger line's SHA-256 is not looked at", "sha256_text(line['master_sha256'], f'{where}, master_sha256')",
     "line['master_sha256']"),
    ("a forecast's digests are not looked at", "sha256_text(content['permitted_view_digest'], f'{here}, "
     "permitted_view_digest')", "content['permitted_view_digest']"),
    ('a key the loader does not know is passed over', '    if missing or unknown:', '    if missing:'),
    ('a line that lacks a key it must hold is not refused by the loader\'s own words', '    if missing or unknown:',
     '    if unknown:'),
    ('a TARGET line\'s digest is not worked out afresh',
     "        if forecast_engine.content_digest(content) != line['content_digest']:", '        if False:'),
    ('the mains are stored sorted, not in their published order', '        kinds = [(MAIN, MAIN, drawn[:7])]',
     '        kinds = [(MAIN, MAIN, sorted(drawn[:7]))]'),
    ('the pending draw N + 1 is not made',
     "    draws.append({'drw_number': results.last_draw + 1, 'drw_has_drawn_results': 0})", '    pass'),
    ('a score is given to the number in its place, not to its own number',
     "            score_of = dict(zip(every, record['scores']))",
     "            score_of = dict(zip(record['ranking'], record['scores']))"),
    ('WORST is stored in another order than recorded',
     "            for kind, ticket in ((TOP, record['top']), (WORST, record['worst'])):",
     "            for kind, ticket in ((TOP, record['top']), (WORST, record['worst'][::-1])):"),
    ('a score line\'s copy of the draw is not held against the accepted results',
     '        accepted = outcomes.get(draw)',
     "        accepted = None if draw not in outcomes else {b: list(n) for b, n in content['drawn'].items()}"),
    ('an older line with no PC is refused', "COMPUTED_IN = (('role', 'tree_root'), ('pc',))",
     "COMPUTED_IN = (('role', 'tree_root', 'pc'), ())"),
    ('only the last line of the ledger is kept', '    for number, row in enumerate(rows[1:], start=2):',
     '    for number, row in enumerate(rows[-1:], start=len(rows)):'),
    ('every ledger line is called the latest', "                      'rsv_is_latest': int(number == len(rows))})",
     "                      'rsv_is_latest': 1})"),
    ('a version given twice in the ledger is accepted', '        if version in versions:', '        if False:'),
    ('an IN_PLACE_SINCE that cannot be read stops the build',
     '    except method_flags.FlagFault:\n        return None, None',
     '    except method_flags.FlagFault:\n        raise'),
    ('a mean is stored as its total', "                    'mdf_mean_mid_rank': float(item.rank_total / picked), ",
     "                    'mdf_mean_mid_rank': float(item.rank_total), "),
    ('an OV-1 text is turned into a number', "'ovl_z_text': content['z'],",
     "'ovl_z_text': None if content['z'] is None else str(float(content['z'])),"),
    ('an OV-1 line with too few log entries or weights is accepted',
     "            if (len(content['log_factors']), len(content['running_logs'])) != (LAMBDAS, LAMBDAS) or len(",
     '            if False and len('),
    ('an OV-1 header of another game is accepted',
     "        if header['game'] != game_id or len(header['lambdas']) != LAMBDAS:", '        if False:'),
    ('a science that was not accepted is read all the same', '    if not acceptance.accepted:', '    if False:'),
    ('a draw out of its order is stored', '        if draw != results.first_draw + offset:', '        if False:'),
    ('a barrel that is not the game\'s is stored',
     "            if barrel is None or (record['label_low'], record['label_high'], record['selected_count']) != (",
     "            if barrel is None or False and (record['label_low'], record['label_high'], "
     "record['selected_count']) != ("),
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
