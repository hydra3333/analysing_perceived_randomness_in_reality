"""R-052 stage 4, slice 4: plant faults in the loader's reading of the state of the ranking reports (the
inventory, the settings, the endpoints, what is current), and show that their tests catch each one.

What this file is for
    The coding practices ask that each rule has a test with a planted fault. This copies what the tests read
    (DEV's src, deploy, DB/system and the test files) to a temporary folder, changes one rule of
    DB/system/db_report_state.py there at a time, runs tests/test_research_db_report_state.py in the copy, and
    prints whether the tests failed, as they must, and which of them did. Nothing in the repository is changed.
Which part of the specification it carries out
    doc/CODING_PRACTICES_v0_1.md, section 6; the rules are those of the Model and Loader design v0.8, 7.2A.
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
TESTS = ('tests/test_research_db_report_state.py', 'tests/test_research_db_definitions.py',
         'tests/research_fixtures.py')
MODULE = 'DB/system/db_report_state.py'
# Each planted fault: what it breaks, the module's own words (written once in it), and what they become.
FAULTS = [
    ('a file with no inventory behind it is called current',
     '        return None, (NO_INVENTORY[state.inventory_state] if present else NONE_KEPT)',
     '        return (True, None) if present else (None, NONE_KEPT)'),
    ('a file the inventory does not hold is called current',
     '        return None, (STRAY if present else NONE_KEPT)',
     '        return (True, None) if present else (None, NONE_KEPT)'),
    ("a pending draw's CSV is called current",
     '    if draw in noted.pending:\n        return None, PENDING\n',
     ''),
    ('the CSV format switched off is no reason',
     '    if not state.settings.wants(report_settings.CSV):\n        return None, CSV_OFF\n',
     ''),
    ('unreadable settings are taken for the defaults',
     '        settings, settings_fault = None, str(refusal)',
     '        settings, settings_fault = report_settings.defaults(), str(refusal)'),
    ('the stale rule is not asked',
     '    if state.stale.is_stale(inventory.TABLES, draw):',
     '    if False:'),
    ('the stale rule is asked about the workbooks, not the tables',
     '    if state.stale.is_stale(inventory.TABLES, draw):',
     '    if state.stale.is_stale(inventory.WORKBOOKS, draw) and not state.stale.reasons:'),
    ('a file held and missing is to be examined',
     '    if not present:\n        return True, HELD_MISSING\n',
     ''),
    ('a draw that cannot have a report is judged like any other',
     '            current, reason = reason_of(state, draw, present) if draw in eligible else (None, NOT_ELIGIBLE)',
     '            current, reason = reason_of(state, draw, present)'),
    ('an unreadable inventory is taken for an absent one',
     '    except (inventory.InventoryFault, OSError):\n        return UNREADABLE, None, None',
     '    except (inventory.InventoryFault, OSError):\n        return ABSENT, None, None'),
    ('with no inventory, held is said to be no',
     "            'rep_is_held': int(draw in noted.held) if known else None,",
     "            'rep_is_held': int(draw in noted.held) if known else 0,"),
    ('pending is read from the draws held',
     "            'rep_is_pending': int(draw in noted.pending) if known else None,",
     "            'rep_is_pending': int(draw in noted.held) if known else None,"),
    ('the workbooks asked are not read',
     "            'rep_workbook_was_asked': int(draw in noted.workbooks_asked) if known else None})",
     "            'rep_workbook_was_asked': 0 if known else None})"),
    ('eligible is read from the inventory, not from the scored draws',
     "            'rep_drw_number': draw, 'rep_is_eligible': int(draw in eligible),",
     "            'rep_drw_number': draw, 'rep_is_eligible': int(noted is not None and draw in noted.held),"),
    ("the status file's time of making is kept as its status",
     "        return {row[0]: row[2] for row in csv.reader(io.StringIO(text)) if len(row) == 3 and row[0] != 'fil"
     "e'}",
     "        return {row[0]: row[1] for row in csv.reader(io.StringIO(text)) if len(row) == 3 and row[0] != 'fil"
     "e'}"),
    ('a file that failed its checks is loaded',
     '            elif not valid:\n                reason, item.detail', '            elif False:\n                reason, item.detail'),
    ('a file not examined is loaded',
     '                reason = NOT_EXAMINED\n', '                reason = None\n'),
    ('what was found, with its names, is kept in the database',
     "'rcv_reason': None if reason is None else reason[0]})",
     "'rcv_reason': None if reason is None else reason[0] + item.detail})"),
    ('what was found is not said in the validation report either',
     '{why}{f" ({detail})" if detail else ""}', '{why}'),
    ('draws that lack different kinds are put together',
     "groups.setdefault((reason, detail, ', '.join(kinds)), [])", "groups.setdefault((reason, detail, 'tracks'), [])"),
    ('the role a file says is kept though the file is not loaded',
     "'rcv_file_tree_role': role if reason is None else None,",
     "'rcv_file_tree_role': role,"),
    ('a file of no draw of the database is not named',
     "    state.elsewhere = sorted(name for name in on_disk - expected if name.endswith('.csv'))",
     '    state.elsewhere = []'),
    ('a file for a draw that cannot have a report is not named',
     '    strays = sorted(item.name for item in state.coverage.values() if item.present and not item.eligible)',
     '    strays = []'),
    ('a draw that cannot have a report is listed as a report not loaded',
     '    items = [item for item in state.coverage.values() if item.eligible]',
     '    items = list(state.coverage.values())'),
    ('what current rests on is not said',
     "             + (f' {CURRENT_WORDS}' if loaded else '')]",
     '             ]'),
    ("the tree's folder is given as the role the reports were made in",
     '        role, root = made_in if isinstance(made_in, list) and len(made_in) == 2 else (None, None)',
     '        root, role = made_in if isinstance(made_in, list) and len(made_in) == 2 else (None, None)'),
    ('complete coverage is not read',
     "'rin_reported_to_drw_number': noted.reported_to, 'rin_is_complete': int(noted.complete)})",
     "'rin_reported_to_drw_number': noted.reported_to, 'rin_is_complete': 0})"),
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
