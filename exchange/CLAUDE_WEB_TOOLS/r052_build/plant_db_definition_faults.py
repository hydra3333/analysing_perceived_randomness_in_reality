"""R-052 stage 4, slice 2: plant faults in the definitions, their dictionary, the rule and the tool, and show that
the slice's tests catch each one.

What this file is for
    The coding practices ask that each rule has a test with a planted fault. This copies what the slice's tests
    read (DEV's src, deploy, DB/system and the one test file) to a temporary folder, changes one thing there at a
    time, runs tests/test_research_db_definitions.py in the copy, and prints whether the tests failed, as they
    must, and which of them did. Nothing in the repository is changed.
Which part of the specification it carries out
    doc/CODING_PRACTICES_v0_1.md, section 6; the rules are those of
    doc/Predictive_Randomness_R052_Model_And_Loader_Design_v0_8.md, sections 3, 4.6, 5 and 6, and of
    doc/Predictive_Randomness_R052_Delivery_And_Working_Design_v0_8.md, section 10.1.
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
TEST = 'tests/test_research_db_definitions.py'
RULE, TOOL, READER = 'DB/system/db_report_fields.py', 'deploy/db_definitions.py', 'DB/system/db_dictionary.py'
POWERBALL, OZLOTTO = 'DB/system/definition_POWERBALL.sql', 'DB/system/definition_OZLOTTO.sql'
WORDS = 'DB/system/dictionary_POWERBALL.txt'
# Each planted fault: what it breaks, the file, that file's own words (written once in it), and what they become.
# The words are given with line feeds; the files are CRLF, and are written CRLF again but where a fault says raw.
FAULTS = [
    ('a "-" of a heading is kept in the field\'s name', RULE,
     "    return identity.replace('.', '_').replace('-', '_')", "    return identity.replace('.', '_')"),
    ('a rank may be nought', RULE, "        return INTEGER, '>= 1'", "        return INTEGER, '>= 0'"),
    ('a yes or no is kept as words', RULE, '    if column.name in YES_NO_HEADINGS:', '    if False:'),
    ('a track\'s "observed" takes the type of a count', RULE,
     "    if kind == TRACKS and column.name == f'{column.group}.{OBSERVED_PART}':", '    if False:'),
    ('every field may be empty', RULE,
     "    return heading in NEVER_EMPTY[kind] or heading.startswith(NEVER_EMPTY_BEGINNINGS[kind] or ('\\x00',))",
     '    return False'),
    ('a heading that is there twice is accepted', RULE,
     '    twice = sorted({name for name in names if names.count(name) > 1})', '    twice = []'),
    ('a heading the rule names may be gone', RULE, '    absent = sorted(set(special) - set(names))',
     '    absent = []'),
    ('two fields alike but for case are accepted', RULE, '    if same:', '    if False:'),
    ('a tall view gives a part under another part\'s name', TOOL,
     "        wide = [fields.field_of(table_acronym, f'{name}.{part}') for part in parts]",
     "        wide = [fields.field_of(table_acronym, f'{name}.{part}') for part in parts[::-1]]"),
    ('a tall view leaves out its last measure or sort', TOOL, '    for place, name in enumerate(names):',
     '    for place, name in enumerate(names[:-1]):'),
    ('NOT NULL is not written', TOOL, '    if item.never_empty:', '    if False:'),
    ('a field\'s CHECK is not written', TOOL, '    if item.check:', '    if False:'),
    ('a made part that differs is not noticed', TOOL, '            elif held[part] != wanted:',
     '            elif False:'),
    ('a field that is never empty says what empty means', WORDS,
     '\ntrk_scored | IN | TRK: scored | its scored draws through that draw: the denominator of its rates | draws',
     '\ntrk_scored | IN | TRK: scored | its scored draws through that draw: the denominator of its rates | draws | '
     'none'),
    ('a new column with no entry and no pattern is passed over', TOOL,
     '        if key not in dictionary.patterns:', '        if key not in dictionary.patterns:\n'
     '            continue\n        if False:'),
    ('a field with two entries is accepted', READER, '        if name in target:', '        if False:'),
    ('a view\'s field need not state its type', READER,
     '    if origin not in ORIGINS or (origin == VIEW_ORIGIN) != (view_type in VIEW_TYPES):',
     '    if origin not in ORIGINS:'),
    ('a table or view described twice is accepted', READER, '            if name in objects:',
     '            if False:'),
    ('a table is not STRICT', POWERBALL,
     ' (hit_k_3 IS NULL) = (hit_power_2x IS NULL))\n) STRICT, WITHOUT ROWID;',
     ' (hit_k_3 IS NULL) = (hit_power_2x IS NULL))\n) WITHOUT ROWID;'),
    ('a field of the hit-rate table has another type than the rule gives', POWERBALL,
     '    hit_successes                 INTEGER,', '    hit_successes                 REAL,   '),
    ('a field of the hit-rate table that is never empty may be empty', OZLOTTO,
     '    hit_grid_tag                  TEXT    NOT NULL,', '    hit_grid_tag                  TEXT,'),
    ('a view selects a star', POWERBALL, 'PRAGMA application_id',
     'CREATE VIEW v_all_draws AS SELECT * FROM draw;\nPRAGMA application_id'),
    ('a text is in double quotes', POWERBALL, "FROM drawn_number WHERE dnm_role = 'MAIN';",
     'FROM drawn_number WHERE dnm_role = "MAIN";'),
    ('a keyword is in small letters', OZLOTTO, 'GROUP BY drw_number;', 'group by drw_number;'),
    ('the version in the header is not the version in the PRAGMA', POWERBALL, 'PRAGMA user_version = 4;',
     'PRAGMA user_version = 5;'),
    ('a header heading is missing', OZLOTTO, '-- WHAT RUNS IT, AND AFTER WHAT\n', '-- WHAT RUNS IT\n'),
    ('one game\'s hand-written part differs from the other\'s', OZLOTTO,
     "    hit_type                      TEXT    NOT NULL CHECK (hit_type IN ('TOP', 'WORST')),",
     "    hit_type                      TEXT    NOT NULL CHECK (hit_type IN ('TOP', 'WORST', 'BOTH')),"),
    ('a field has no entry in the dictionary', WORDS, '\ndrw_has_drawn_results | ', '\ndrw_has_results | '),
    ('a field that may be empty does not say what empty means', WORDS,
     'trk_first_scored | IN | TRK: first_scored | its first scored draw | a draw | no scored draw',
     'trk_first_scored | IN | TRK: first_scored | its first scored draw | a draw'),
    ('the dictionary says differently from the definition what one row is', WORDS, '\n@ draw | drw | a draw',
     '\n@ draw | drw | one draw'),
    ('a table is described that the definition has not', WORDS, '\n@ draw | drw | ',
     '\n@ drawing | dwg | a thing\n@ draw | drw | '),
    ('a view\'s field states another type than its values have', WORDS, '\nvtk_rank | VIEW INTEGER | ',
     '\nvtk_rank | VIEW REAL | '),
    ('a made entry is changed by hand', WORDS, '\ntrk_MR7_MAIN_Z_low | IN | TRK: MR7.MAIN.Z_low | ',
     '\ntrk_MR7_MAIN_Z_low | CALC | TRK: MR7.MAIN.Z_low | '),
    ('the known upper end of a chance is said to be empty where only a bound is known (G4)', WORDS,
     'and the end to go by | a chance | no scored draw; or the chance is too small to write as a number (its logarithm\n'
     '    holds it)\n% trk.log_P_up_low',
     'and the end to go by | a chance | no scored draw; or its lower end is not known; or the chance is too small to\n'
     '    write as a number (its logarithm holds it)\n% trk.log_P_up_low'),
    ('a tall view says that a logarithm is empty where the chance is too small', WORDS,
     'the value the reports hold |  | no\n    scored draw; or its lower end is not known\nvtm_log_P_up_high',
     'the value the reports hold |  | no\n    scored draw; or the chance is too small to write as a number\nvtm_log_P_up_high'),
    ('an approximate measure is not named where its cells are empty', WORDS,
     'reports hold |  | no\n    scored draw; or an approximate measure (empty by design); or its lower end is not known\nvmm_',
     'reports hold |  | no\n    scored draw; or its lower end is not known\nvmm_'),
    ('an empty note is said to mean only that there is a Z', WORDS,
     'look at Z\n    itself |  | no scored draw; or Z is defined\n% mth.rank',
     'look at Z\n    itself |  | Z is defined\n% mth.rank'),
    ('the reporting part leaves a cell empty that the dictionary does not say', 'src/reporting/method_reports.py',
     "cells += [None] * 8 + [figure.z, figure.z]", "cells += [None] * 9 + [figure.z]"),
    ('.sql is not a kind of project text', 'deploy/file_form.py',
     "    '.sql': CRLF,       # the results database's SQL: its definitions, checks and examples (R-052)\n", ''),
    ('a definition is saved with line feeds alone (raw)', OZLOTTO, '-- WHAT THIS FILE IS FOR\n',
     '-- WHAT THIS FILE IS FOR\n'),
    ('a line of a definition is longer than 120 characters', POWERBALL, '-- WHAT THIS FILE IS FOR\n',
     '-- WHAT THIS FILE IS FOR' + ' and more' * 12 + '\n'),
]


def run_tests(tree: Path) -> tuple:
    """Run the test module in the copy. Returns (exit code, the names of the tests that failed, the last line)."""
    run = subprocess.run([sys.executable, '-B', '-m', 'unittest', TEST], cwd=tree, capture_output=True,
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
        shutil.copy2(DEV / TEST, tree / TEST)
        code, failed, last = run_tests(tree)
        print(f'  the copy as it is: {last}')
        if code != 0:
            print('PLANTED FAULTS - END - STOP: the tests do not pass before any fault is planted')
            return 1
        for words, name, old, new in FAULTS:
            path = tree / name
            kept = path.read_bytes()
            text = kept.decode('utf-8').replace('\r\n', '\n')
            if text.count(old) != 1:
                print(f'  NOT PLANTED  {words}: the words to change are in {name} {text.count(old)} times, not once')
                results.append(False)
                continue
            if words.endswith('(raw)'):
                path.write_bytes(kept.replace(old.encode('utf-8').replace(b'\n', b'\r\n'), new.encode('utf-8')))
            else:
                path.write_bytes(text.replace(old, new).replace('\n', '\r\n').encode('utf-8'))
            code, failed, last = run_tests(tree)
            path.write_bytes(kept)
            caught = code != 0 and bool(failed)
            results.append(caught)
            print(f'  {"caught" if caught else "NOT CAUGHT"}  {words}')
            for test in failed:
                print(f'              by {test}'[:120])
    print(f'PLANTED FAULTS - END - {sum(results)} of {len(results)} caught'
          + ('' if all(results) else '; NOT every fault was caught'))
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main())
