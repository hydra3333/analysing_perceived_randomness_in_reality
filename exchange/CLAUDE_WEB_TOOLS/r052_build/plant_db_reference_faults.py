"""R-052 stage 4, slice 3: plant faults in the game's own rows (its definition, the fair reference, the registry),
and show that their tests catch each one.

What this file is for
    The coding practices ask that each rule has a test with a planted fault. This copies what the tests read
    (DEV's src, deploy, DB/system and the test files) to a temporary folder, changes one rule of
    DB/system/db_reference.py there at a time, runs tests/test_research_db_reference.py in the copy, and prints
    whether the tests failed, as they must, and which of them did. Nothing in the repository is changed.
Which part of the specification it carries out
    doc/CODING_PRACTICES_v0_1.md, section 6; the rules are those of the coverage paper v0.5, section 2.1.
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
TESTS = ('tests/test_research_db_reference.py', 'tests/test_research_db_definitions.py')
MODULE = 'DB/system/db_reference.py'
# Each planted fault: what it breaks, the module's own words (written once in it), and what they become.
FAULTS = [
    ('the Powerball barrel is given the main barrel\'s hits a draw',
     '        hits = laws.main_mean if barrel.barrel_id == MAIN else laws.powerball', '        hits = laws.main_mean'),
    ('an exact fraction is kept as a decimal', "    return f'{chance.numerator}/{chance.denominator}'",
     '    return str(float(chance))'),
    ('the chance of no prize is stored as the chance of any prize', '    any_prize = 1 - laws.no_prize',
     '    any_prize = laws.no_prize'),
    ('the count of supplementaries is lost',
     "                      'gam_supplementary_count': profile.raw_supplementary_count,",
     "                      'gam_supplementary_count': 0,"),
    ('each barrel is given the other barrel\'s mean rank',
     "MEAN_RANK_MEASURE = {MAIN: 'MR5.MAIN', POWERBALL: 'MR5.PB'}",
     "MEAN_RANK_MEASURE = {MAIN: 'MR5.PB', POWERBALL: 'MR5.MAIN'}"),
    ('no method measure is marked approximate',
     '                                                   in measures.APPROXIMATE_METHOD_MEASURES),',
     '                                                   in ()),'),
    ('the method measures are left out of the registry', "    rows['measure'] += [{", "    rows['unused'] = [{"),
    ('the methods\' sorts are left out of the registry',
     '                    for sort in tuple(measures.sorts_of(laws)) + tuple(measures.method_sorts_of(laws))]',
     '                    for sort in tuple(measures.sorts_of(laws))]'),
    ('a main-hit chance is left out',
     "'mhc_fair_chance_FRACTION': exact(chance)} for hits, chance in enumerate(laws.main)]",
     "'mhc_fair_chance_FRACTION': exact(chance)} for hits, chance in enumerate(laws.main[:-1])]"),
    ('an event is given the fair rate of any prize',
     '        chance = measures.binomial_chance(laws, event.measure)',
     "        chance = measures.binomial_chance(laws, 'MR4.ANY')"),
    ('a measure\'s stem keeps its dots', "                        'mea_field_stem': db_report_fields.stem_of(measure."
     "identity)}\n                       for measure in measures.measures_of(laws)]",
     "                        'mea_field_stem': measure.identity}\n"
     '                       for measure in measures.measures_of(laws)]'),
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
