"""R-052 stage 4, slice 4: plant faults in the reading and checking of a ranking CSV (the seven checks, the
loader's own count, the owner's rule, the fields), and show that their tests catch each one.

What this file is for
    The coding practices ask that each rule has a test with a planted fault. This copies what the tests read
    (DEV's src, deploy, DB/system and the test files) to a temporary folder, changes one rule of
    DB/system/db_report_files.py there at a time, runs tests/test_research_db_report_files.py in the copy, and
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
TESTS = ('tests/test_research_db_report_files.py', 'tests/test_research_db_definitions.py',
         'tests/research_fixtures.py')
MODULE = 'DB/system/db_report_files.py'
# Each planted fault: what it breaks, the module's own words (written once in it), and what they become.
FAULTS = [
    ('a heading that is missing or not known is let through',
     '    if len(set(header)) != len(header) or set(header) != set(expected):',
     '    if len(set(header)) != len(header):'),
    ('a heading there twice is let through',
     '    if len(set(header)) != len(header) or set(header) != set(expected):',
     '    if set(header) != set(expected):'),
    ('a row of another width is let through',
     '        if len(row) != len(header):',
     '        if False:'),
    ('a file with no row is let through',
     '    if len(table) < 2:',
     '    if len(table) < 1:'),
    ("the columns must stand in the reporting part's order",
     '    if len(set(header)) != len(header) or set(header) != set(expected):',
     '    if header != expected:'),
    ('a row of another game or draw is let through',
     '    if wrong:\n        raise FileFault', '    if False:\n        raise FileFault'),
    ('a key there twice is let through',
     '    if len(set(keys)) != len(keys):\n        twice',
     '    if False:\n        twice'),
    ('a missing key is let through',
     '    if set(keys) != due:',
     '    if set(keys) - due:'),
    ('an unexpected key is let through',
     '    if set(keys) != due:',
     '    if due - set(keys):'),
    ('a fact of the file may differ from row to row',
     '        if len({row[item.heading] for row in rows}) != 1:',
     '        if False:'),
    ("the file's count of its rows is not held against its rows",
     '    elif rows[0][ROWS_HEADING[kind]] != str(len(rows)):',
     '    elif False:'),
    ("an event's title and measure are not held against the game's",
     "            if (row['event_title'], row['same_test_as']) != by_event.get(row['event']):",
     '            if False:'),
    ('a rank beyond its population is let through',
     '            if heading.endswith(fields.RANK_ENDING) and not 1 <= int(cell) <= population:',
     '            if heading.endswith(fields.RANK_ENDING) and not 1 <= int(cell):'),
    ('a rank of nought is let through',
     '            if heading.endswith(fields.RANK_ENDING) and not 1 <= int(cell) <= population:',
     '            if heading.endswith(fields.RANK_ENDING) and not int(cell) <= population:'),
    ("a hit rate's rank is held against the file's rows, not its tracks",
     "    population = len(rows) if kind != HIT_RATES else len({(row['line'], row['readout']) for row in rows})",
     '    population = len(rows)'),
    ('a count that is not a whole number is let through',
     '                sound = is_whole(cell)',
     '                sound = NUMBER.fullmatch(cell) is not None or cell.isalpha()'),
    ("a number not of Python's form is let through",
     'sound = NUMBER.fullmatch(cell) is not None and (cell in INFINITE or math.isfinite(float(cell)))',
     'sound = True'),
    ('a number too great to hold is taken for one with no end',
     ' and (cell in INFINITE or math.isfinite(float(cell)))', ''),
    ('a whole number that no field can hold is let through',
     '            and LEAST_WHOLE <= int(cell) <= GREATEST_WHOLE)', '            )'),
    ('a very long number is turned into one to see',
     'is not None and len(cell) <= len(str(LEAST_WHOLE))', 'is not None'),
    ('a whole number may be written with noughts before it', "re.compile(r'0|-?[1-9][0-9]*')", "re.compile(r'-?[0-9]+')"),
    ("the names of methods are in what the database keeps of a fault",
     '        self.check = check\n', '        self.check = f"{check}: {words}"\n'),
    ('yes and no may be any word',
     '                sound = cell in YES_NO',
     '                sound = bool(cell)'),
    ('empty words are let through',
     '                sound = bool(cell)\n            elif kinds[heading] == ranking_reports.COUNT:',
     '                sound = True\n            elif kinds[heading] == ranking_reports.COUNT:'),
    ('a dash where the reporting part never writes one is let through',
     '                if fields.is_never_empty(kind, heading):',
     '                if False:'),
    ('not attainable in some of the five cells is let through',
     '        if any(not_attainable) and not all(not_attainable):',
     '        if False:'),
    ('an unscored track with a figure is let through',
     "        if kind == HIT_RATES and row[SCORED] == '0' and any(", '        if False and any('),
    ('a scored track with nothing in it passes for an unscored one',
     "        if kind == HIT_RATES and row[SCORED] != '0' and any(",
     "        if kind == HIT_RATES and row['successes'] != EMPTY and any("),
    ('a scored track with no fair rate is let through',
     "        if kind == HIT_RATES and row[SCORED] != '0' and any(", '        if False and any('),
    ('inf is not a number',
     "NUMBER = re.compile(r'-?(inf|[0-9]+(\\.[0-9]+)?(e[-+]?[0-9]+)?)')",
     "NUMBER = re.compile(r'-?([0-9]+(\\.[0-9]+)?(e[-+]?[0-9]+)?)')"),
    ('the counts are not held against the science',
     '            if whole(row[heading]) != value:',
     '            if False:'),
    ('the scored count is not checked',
     '        due = {SCORED: tally.scored}',
     '        due = {}'),
    ("the track file's hits are not checked",
     "            due.update({'main_hits': tally.hits[readout][0], 'made_before': tally.before, 'made_after': tal"
     'ly.after})',
     "            due.update({'made_before': tally.before, 'made_after': tally.after})"),
    ('the Powerball hits are not checked',
     "            if laws.powerball is not None:\n                due['pb_hits'] = tally.hits[readout][1]\n",
     ''),
    ('the wins of a division are not checked',
     "            due.update({f'MR0.W{place}': wins for place, wins in enumerate(tally.wins[readout], 1)})\n",
     ''),
    ("the method file's two tickets' hits are not checked",
     '        if kind == METHODS and tally.scored:',
     '        if False:'),
    ('the first and last scored draws and the expected targets are not checked',
     '            due.update({FIRST_SCORED: tally.first, LAST_SCORED: tally.last, EXPECTED: tally.expected})',
     '            due.update({})'),
    ('the tally counts a draw with no forecast as no expected target',
     '                counted.expected += 1\n                results = self.results.get((identity, at))\n        '
     '        if results is None:\n                    continue',
     '                results = self.results.get((identity, at))\n                if results is None:\n          '
     '          continue\n                counted.expected += 1'),
    ('the tally counts made-before as made-after',
     '                if self.on_file.get((identity, at)):',
     '                if not self.on_file.get((identity, at)):'),
    ('the tally counts a division of nought as a win',
     '                    if division:\n                        counted.wins[readout][division - 1] += 1',
     '                    counted.wins[readout][division - 1] += 1'),
    ('the tally counts a method before its first target',
     '                if at < first:\n                    continue\n                counted = self.counted',
     '                counted = self.counted'),
    ('the tally may be walked backwards',
     '        if self.walked_to is not None and draw < self.walked_to:',
     '        if False:'),
    ('the rows of an omitted variant are kept',
     "    kept = [row for row in rows if row['line'] in included]",
     '    kept = list(rows)'),
    ('a row of a variant neither included nor omitted is let through',
     '    if unknown:\n        raise FileFault', '    if False:\n        raise FileFault'),
    ('a kept variant the file calls retired is let through',
     '    if retired:\n        raise FileFault',
     '    if False:\n        raise FileFault'),
    ("the file's own count of tracks is replaced by the rows kept",
     '        found[RANKING_TABLE[kind]] = [{f\'{"trr" if kind == TRACKS else "mtr"}_drw_number\': draw, **facts}'
     ']',
     '        found[RANKING_TABLE[kind]] = [{f\'{"trr" if kind == TRACKS else "mtr"}_drw_number\': draw, **facts,'
     "\n                                       **({'trr_tracks': len(kept)} if kind == TRACKS else {})}]"),
    ('a dash is kept as text',
     '    if cell == EMPTY:\n        return None\n    if item.heading in fields.YES_NO_HEADINGS:',
     '    if item.heading in fields.YES_NO_HEADINGS:'),
    ('a number is kept as its text',
     '    return float(cell) if item.sql_type == fields.REAL else cell',
     '    return cell'),
    ('an unscored track is said to be unable to reach 3 sigma',
     "            attainable = None if row['successes'] == EMPTY else int(row['k_3'] != hit_rates.NOT_ATTAINABLE)",
     "            attainable = int(row['k_3'] not in (hit_rates.NOT_ATTAINABLE, EMPTY))"),
    ("not attainable is kept as words in a number's field",
     '            values[item.field] = (None if kind == HIT_RATES and item.heading in five\n                     '
     '             and cell == hit_rates.NOT_ATTAINABLE else value_of(item, cell))',
     '            values[item.field] = (cell if kind == HIT_RATES and item.heading in five\n                     '
     '             and cell == hit_rates.NOT_ATTAINABLE else value_of(item, cell))'),
    ('the role is taken from the tree, not from the file',
     "rows[0]['tree_role']",
     "'QA' if rows else None"),
    ("luck's Powerball hits are not held against the fair law",
     "            a_draw['pb_luck'] = laws.powerball", '            pass'),
    ("luck's main hits and prizes are left to the database's own checks",
     "        a_draw = {'main_luck': laws.main_mean, 'prize_luck': 1 - laws.no_prize}", '        a_draw = {}'),
    ("a hit rate's fair rate is left to the database's own checks",
     "{'fair_rate': chances[row['event']], 'expected'", "{'expected'"),
    ("a hit rate's expectation is left to the database's own checks",
     ", 'expected': draws * chances[row['event']]}", '}'),
    ('an unscored track may have a figure of luck',
     '            written = EMPTY if draws == 0 else ranking_reports.csv_cell(figure)',
     '            written = row[heading] if draws == 0 else ranking_reports.csv_cell(figure)'),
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
