"""The program of TASK_T042: the checks around worker spreading's Windows qualification (RAT-154 section 8.3).

What this file is for
    TASK_T042 qualifies the worker-spreading build (RAT-154, build b133e8d, FINAL BUILD PASS in the reviewer's turn
    48) on the owner's Ryzen 9 3900X: part (a) the Windows gate of the changed worker mechanism (DEV's whole suite on
    Windows, then the named placement tests again under a strict harness), part (b) the real-data proof at 10 placed
    workers (a rebuild, the reports compared, all reports with all workbooks). The runs themselves use TASK_T035's
    reviewed program and REHEARSAL_HELPER unchanged; this program adds only the checks they do not make:
    - the before and after details (names, sizes, modification times; no contents) of what the task reads outside
      the scratch folder;
    - the four full fingerprints of the software copied;
    - the strict harness (the reviewer's R46-C01): the named equality tests run with placement REQUIRED at every
      count above one (whatever a fresh reading of the layout would say), with per-count evidence printed, and the
      every-worker test's 4 and 10 subtests and both of each one's mask rounds shown to have run;
    - the scratch tree's settings written again with the explicit line `spread = auto` (the owner's direction of
      turn 50, decision log entry 768), read back and read by the tree's own settings module;
    - the machine gate between parts (a) and (b), which checks the kept outputs line by line (the repository's
      blobs, the fingerprints, the suite's total, every line of the harness's evidence, no lock);
    - the start lines of each loaded run of part (b): this PC's layout, the 3900X's plan, and 10 of 10 workers
      VERIFIED on the planned cores, with 10 distinct worker process IDs (evidence only: never used to act on a
      process).
    It prints counts, names, process IDs and check lines only: never a draw's numbers, a forecast or a score. It
    writes only under D:\\DELETE_ME\\ (the snapshot file and the scratch tree's settings file; its other outputs are
    the runner's redirections).

How it is run (TASK_T042.md gives each command in full; always <DEV's python.exe> -I -B TASK_T042_gate.py ...)
    outside-snapshot <real DEV tree> <file>   the size and modification time of every file the task reads from the
                                              real DEV tree (rulebook v0.10 section 2A item 3: its source_data, its
                                              results\\research and its job log records\\JOB_LOG.jsonl; and the
                                              method flags under src\\methods, which the seed compares), and whether
                                              its REPORT_SETTINGS.ini exists (never opened); never its ENVIRONMENT.ini
                                              or another record. Kept in the scratch folder
    outside-compare <real DEV tree> <file>    the same, compared with that snapshot: OUTSIDE: UNCHANGED or CHANGED
    identity <software copy>                  the four full fingerprints of a scratch copy of DEV's software, by its
                                              own code (research.code_identity, deploy/tree_parts.py), against
                                              FINGERPRINTS
    strict-tests <software copy> <temporary folder>
                                              the named tests (NAMED_TESTS) under the strict harness
    gate-a <task folder>                      the gate between parts (a) and (b), from the kept outputs:
                                              repository.txt, identity.txt, suite.txt and strict.txt exactly as
                                              required, and no lock in any folder of the task folder
    settings <tree> --workers <n>             the scratch tree's ENVIRONMENT.ini (as the seed wrote it, checked)
                                              written again with `spread = auto` after `workers = <n>`; read back;
                                              read by the tree's own research.settings
    check-applied <run output> --workers <n>  a loaded run's start lines, one of each, in order: WORKERS for n
                                              workers and spread auto, both from ENVIRONMENT.ini, with the job's
                                              process ID; AVAILABLE, the whole 3900X (24 of 24); REQUESTED, the
                                              3900X's plan; APPLIED, n of n workers VERIFIED, with exactly n
                                              distinct worker process IDs, none the job's
    Exit code: 0 PASS or done; 1 not as expected; 2 refused, or an unexpected fault (its account in
    gate_errors.txt in the working folder).

Which part of the design it carries out
    doc/Predictive_Randomness_Worker_Spreading_Specification_v0_4.md (RAT-154) section 8.3 with the owner's entries
    757 and 768 and the reviewer's turns 44 to 50 (R46-C01, R50-B01 and R50-B02 above all), under the runner's
    rulebook v0.10 section 2A.

Which of the project's own modules it uses (all from the scratch copy, never from the real DEV tree)
    research.code_identity, deploy/tree_parts.py      `identity`
    research_fixtures (tests), research.work_pool      `strict-tests`: a wrapper of assert_applied, and a count of
                                                       Workers.run calls with the phase 'masks', in this process only;
                                                       the test sources are not changed
    research.settings (the scratch tree's)             `settings`: read_settings, as a job reads the file
    REHEARSAL_HELPER (beside this file)                inside_scratch, Refused, ROLES, BACKUPS_FOLDER

What uses it
    CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T042.md.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import tempfile
import traceback
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))    # -I leaves the script's folder off the path
import REHEARSAL_HELPER as helper                           # noqa: E402  (after the path line above)

# The files of the real DEV tree the task reads (rulebook v0.10 section 2A item 3), and the method flags the seed
# compares (TASK_T035_gate.py FLAG_NAMES and METHODS); REPORT_SETTINGS.ini is only looked for (the seed's check).
READ_FOLDERS = ('source_data', 'results/research')
JOB_LOG = 'records/JOB_LOG.jsonl'
METHODS = 'src/methods'
FLAG_NAMES = ('I_AM_INSTALLABLE', 'I_AM_RETIRED', 'IN_PLACE_SINCE')
REPORT_SETTINGS = 'REPORT_SETTINGS.ini'

# What step 4 keeps in repository.txt (`git rev-parse` of these, in this order, then `git log --format=%H -1 --
# a_p_r_i_r_DEV`): the blobs the reviewer passed. This program's own blob is not written here (a file cannot hold
# its own hash): gate-a computes it from the bytes of the file that runs.
EXPECTED_BLOBS = (('a_p_r_i_r_DEV/src/research/work_pool.py', '9e03b0a20dcb852bb9c364b5173b3bc55fe86808'),
                  ('a_p_r_i_r_DEV/src/research/tree_lock.py', 'f7414ab5adaf7f1556dd4eaa9e216d7e65bdaf60'),
                  ('a_p_r_i_r_DEV/src/research/processor_layout.py', '59374e3385c214e61eeb75114de0c29b2735ab14'),
                  ('a_p_r_i_r_DEV/src/research/research_job.py', 'ce5db0a886e753f60b6d9cf4b721298034ad7852'),
                  ('a_p_r_i_r_DEV/src/reporting/report_job.py', '4a95499c5e5156ca33daee40679ccc753d1f2ec5'),
                  ('a_p_r_i_r_DEV/src/research/settings.py', '9e60a7396627b27686f66e2aad1154ba4ce0895b'),
                  ('a_p_r_i_r_DEV/src/research/ov1_numeric.py', '8706e015809c35ed889a70247ad2ac065a509d40'),
                  ('a_p_r_i_r_DEV/src/updater', '6546fa94a3b0e31b68af227ac94618a83064d6c7'),
                  ('a_p_r_i_r_DEV/src/methods/_common/canonical_encoding.py',
                   '246a8a2db6214fffe3fa10a1793a21c3dc97e560'),
                  ('CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T035_gate.py',
                   '9b7dfc9dcb1631d23c0b416564a8b0e3fc985de0'),
                  ('CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/REHEARSAL_HELPER.py',
                   'cff66cf905ced8e8ecc011a8b870c1d39ef00b58'),
                  ('CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T042_gate.py', None))
DEV_COMMIT = 'b133e8d75bd1b6c491502dc6c61f03767793482c'     # the living system as the reviewer passed it (turn 48)

# The four full fingerprints of that software (RAT-154 build b133e8d).
FINGERPRINTS = {'engine': 'dd4a3727f37d790e832ff4a3d2376c46366438355df859c7efc4936c3a86a6d7',
                'reporting': 'db980cca4bebc1cadc28de233f90bb82aaaf12498e940268f8b72b9d82ab1cce',
                'updater': '69f204cea1c2cdf1ac81c94e12d6737db74cc86158e36dbe810bde5635a6512c',
                'launchers': 'd509ec38322be50a0a7ae2c9a61cdb7528f1def87a0c2fc3045711198d630871'}

# The suite's whole total at b133e8d (1203 ran in the cloud, where the four Windows-only tests were skipped).
SUITE_TOTAL = 1207

# The tests the strict harness runs (the reviewer's turn 48: each must run and pass, none skipped).
JOB_EQUALITY = 'test_research_job_workers.JobWithWorkersTests'
REPORT_EQUALITY = 'test_research_report_workers.ReportsWithWorkersTests'
PLACEMENT = 'test_research_worker_placement.WindowsPlacement'
NAMED_TESTS = (f'{JOB_EQUALITY}.test_one_two_and_four_workers_write_the_same',
               f'{JOB_EQUALITY}.test_eight_and_ten_placed_workers_write_the_same',
               f'{REPORT_EQUALITY}.test_one_two_and_four_workers_write_the_same_and_say_the_same',
               f'{REPORT_EQUALITY}.test_eight_and_ten_placed_workers_write_the_same_and_say_the_same',
               f'{PLACEMENT}.test_every_worker_reads_its_own_planned_core',
               f'{PLACEMENT}.test_a_small_pool_regression_placed')
EVERY_WORKER = f'{PLACEMENT}.test_every_worker_reads_its_own_planned_core'
PLACED_COUNTS = (2, 4, 8, 10)
EVERY_PID_COUNTS = (4, 10)

# The 3900X's start lines at 10 workers (RAT-154 section 2.4; tests/test_research_processor_layout.py
# test_start_lines, from the layout Windows gave on this PC in TASK_T040): the whole processor usable, and the plan.
AVAILABLE_24 = ('AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores '
                '(12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records')
PLAN_10 = ('REQUESTED: 10 workers on 10 physical cores: cores 0 6 3 9 1 7 4 10 2 8; per cache group 3 2 3 2; no '
           'die records; the split by die is UNVERIFIED')
# The WORKERS line when ENVIRONMENT.ini names both settings (the owner's direction, entry 768).
WORKERS_LINE = (r'WORKERS: {n} \(from ENVIRONMENT\.ini\); spread = auto \(from ENVIRONMENT\.ini\); '
                r'job process ([1-9][0-9]*)')


class NotAsExpected(Exception):
    """A check that did not hold: exit code 1."""


def snapshot(dev: Path) -> dict:
    """{relative path: [size, modification time in nanoseconds]} of the files the task reads from the real DEV tree
    (the method flags among them), and {REPORT_SETTINGS: 'present'} if that file exists. Reads names and file
    details only (no file is opened). Bounded evidence: it finds files added, removed or written in the ordinary
    way, not a change that keeps a file's size and puts its modification time back."""
    found = {}
    for folder in READ_FOLDERS:
        base = dev / folder
        if base.is_dir():
            for path in sorted(base.rglob('*')):
                if path.is_file():
                    status = path.stat()
                    found[path.relative_to(dev).as_posix()] = [status.st_size, status.st_mtime_ns]
    for path in sorted((dev / METHODS).rglob('*')):
        if path.is_file() and path.name in FLAG_NAMES:
            status = path.stat()
            found[path.relative_to(dev).as_posix()] = [status.st_size, status.st_mtime_ns]
    log = dev / JOB_LOG
    if log.is_file():
        status = log.stat()
        found[JOB_LOG] = [status.st_size, status.st_mtime_ns]
    if (dev / REPORT_SETTINGS).exists():
        found[REPORT_SETTINGS] = 'present'
    return found


def outside_snapshot(dev: Path, output: Path) -> None:
    output = helper.inside_scratch(output)
    found = snapshot(dev)
    output.write_text(json.dumps(found, sort_keys=True) + '\n', encoding='utf-8')
    counts = {folder: sum(1 for name in found if name.startswith(folder + '/')) for folder in READ_FOLDERS}
    flags = sum(1 for name in found if name.startswith(METHODS + '/'))
    print(f'the real DEV tree, read only: source_data {counts["source_data"]} files; results/research '
          f'{counts["results/research"]} files; method flags {flags}; job log '
          f'{"present" if JOB_LOG in found else "absent"}; {REPORT_SETTINGS} '
          f'{"present" if REPORT_SETTINGS in found else "absent"}')
    print(f'snapshot kept: {output}')
    print('SNAPSHOT MADE')


def outside_compare(dev: Path, before_file: Path) -> None:
    before = json.loads(helper.inside_scratch(before_file).read_text(encoding='utf-8'))
    now = snapshot(dev)
    added = sorted(set(now) - set(before))
    removed = sorted(set(before) - set(now))
    changed = sorted(name for name in set(now) & set(before) if now[name] != before[name])
    print(f'the real DEV tree against the snapshot: {len(before)} files then, {len(now)} now; added {len(added)}, '
          f'removed {len(removed)}, changed {len(changed)}')
    for words, names in (('added', added), ('removed', removed), ('changed', changed)):
        for name in names[:20]:
            print(f'  {words}: {name}')
    if added or removed or changed:
        print('OUTSIDE: CHANGED')
        raise NotAsExpected('the real DEV tree changed during the task')
    print('OUTSIDE: UNCHANGED')


def identity(software: Path) -> None:
    expected = FINGERPRINTS
    software = helper.inside_scratch(software)
    sys.path[:0] = [str(software / 'src'), str(software / 'src' / 'methods'), str(software / 'deploy')]
    from research import code_identity
    import tree_parts
    found = {'engine': code_identity.infrastructure_fingerprint(software),
             'reporting': code_identity.fingerprint_of_files(software, code_identity.reporting_files(software)),
             'updater': code_identity.fingerprint_of_files(software, code_identity.updater_files(software)),
             'launchers': tree_parts.launcher_fingerprint(software)}
    wrong = []
    for name in ('engine', 'reporting', 'updater', 'launchers'):
        same = found[name] == expected[name]
        print(f'{name}: {found[name]} ({"as expected" if same else "NOT the expected " + expected[name]})')
        if not same:
            wrong.append(name)
    if wrong:
        print('IDENTITY: DIFFERENT')
        raise NotAsExpected(f'fingerprints not as expected: {wrong}')
    print('IDENTITY: PASS')


class Recording(unittest.TextTestResult):
    """A test result that also keeps every subtest's outcome (unittest reports a passed subtest to addSubTest with
    no outcome) and every skip, with the test or subtest it belongs to."""

    def __init__(self, *arguments, **keywords):
        super().__init__(*arguments, **keywords)
        self.subtests = []                      # (test id, subtest parameters, passed)

    def addSubTest(self, test, subtest, outcome):
        self.subtests.append((test.id(), dict(subtest.params), outcome is None))
        super().addSubTest(test, subtest, outcome)


def strict_tests(software: Path, temporary: Path) -> None:
    """Run NAMED_TESTS from a scratch copy of DEV's software with placement required at every count above one, and
    print the evidence (the reviewer's R46-C01). The harness is this function only: the test sources run as
    committed."""
    software, temporary = helper.inside_scratch(software), helper.inside_scratch(temporary)
    temporary.mkdir(parents=True, exist_ok=True)
    os.environ['TMP'] = os.environ['TEMP'] = str(temporary)
    tempfile.tempdir = str(temporary)
    sys.path[:0] = [str(software / 'src'), str(software / 'src' / 'methods'), str(software / 'tests')]
    os.chdir(temporary)
    print('STRICT HARNESS (TASK_T042_gate.py, not the test sources): research_fixtures.assert_applied wrapped so '
          'that every count above one must be VERIFIED; Workers.run counted for the phase "masks"; this process only')
    print(f'Python: {sys.executable}; temporary folder: {tempfile.gettempdir()}')
    import research_fixtures as fx
    from research import work_pool
    evidence = []                               # (test id, count, the APPLIED lines without their process lists)
    original_assert = fx.assert_applied

    def strict_assert(case, said, count, spread='auto', require_placed=False):
        lines = [re.sub(r' \((?:processes [0-9 ]+)\)$', '', line) for line in fx.applied_lines(said)]
        evidence.append((case.id(), count, lines))
        original_assert(case, said, count, spread, require_placed=require_placed or count > 1)
    fx.assert_applied = strict_assert
    rounds = {}                                 # {worker count: Workers.run calls with the phase 'masks'}
    original_run = work_pool.Workers.run

    def counting_run(pool, tasks, phase, *arguments, **keywords):
        if phase == 'masks':
            rounds[pool.count] = rounds.get(pool.count, 0) + 1
        return original_run(pool, tasks, phase, *arguments, **keywords)
    work_pool.Workers.run = counting_run
    suite = unittest.defaultTestLoader.loadTestsFromNames(NAMED_TESTS)
    result = unittest.TextTestRunner(stream=sys.stdout, verbosity=2, resultclass=Recording).run(suite)
    problems = []
    failed = [test.id() for test, _ in result.failures + result.errors]      # a subtest's id begins with its test's
    skipped = [(test.id(), why) for test, why in result.skipped]
    for name in NAMED_TESTS:
        skips = [why for test_id, why in skipped if test_id.startswith(name)]
        state = ('FAILED' if any(test_id.startswith(name) for test_id in failed)
                 else 'SKIPPED: ' + '; '.join(skips) if skips else 'PASS')
        print(f'TEST {name}: {state}')
        if state != 'PASS':
            problems.append(f'{name}: {state}')
    if result.testsRun != len(NAMED_TESTS):
        problems.append(f'{result.testsRun} tests run, not {len(NAMED_TESTS)}')
    for label, family in (('research job equality', 'test_research_job_workers'),
                          ('reports equality', 'test_research_report_workers')):
        for count in (1, *PLACED_COUNTS):
            lines = [line for test_id, seen, found in evidence if family in test_id and seen == count
                     for line in found]
            runs = sum(1 for test_id, seen, _ in evidence if family in test_id and seen == count)
            want = ('APPLIED: inline: no worker processes' if count == 1 else
                    f'APPLIED: {count} of {count} workers VERIFIED on their planned cores')
            good = runs > 0 and lines and all(line == want for line in lines)
            print(f'{label}, {count} worker(s): {runs} run(s) asserted; every APPLIED line "{want}": '
                  f'{"yes" if good else "NO " + repr(sorted(set(lines)))}')
            if not good:
                problems.append(f'{label} at {count}: not shown')
    for count in EVERY_PID_COUNTS:
        passed = [ok for test_id, params, ok in result.subtests
                  if test_id.endswith(EVERY_WORKER) and params.get('workers') == count]
        ran = rounds.get(count, 0)
        good = passed == [True] and ran == 2
        state = 'passed' if passed == [True] else passed or 'not run'
        print(f'every worker\'s own core, {count} workers: subtest {state}; mask rounds run {ran} of 2: '
              f'{"yes" if good else "NO"}')
        if not good:
            problems.append(f'every worker\'s own core at {count}: not shown')
    print(f'TESTS RUN {result.testsRun}; FAILURES {len(result.failures)}; ERRORS {len(result.errors)}; '
          f'SKIPPED {len(result.skipped)}')
    if problems:
        for problem in problems:
            print(f'NOT SHOWN: {problem}')
        print('STRICT: FAIL')
        raise NotAsExpected('the strict harness did not show every required case')
    print('STRICT: PASS')


def git_blob(data: bytes) -> str:
    """The Git blob name of a file's bytes (the repository converts no line ending: .gitattributes `* -text`)."""
    return hashlib.sha1(b'blob %d\0' % len(data) + data).hexdigest()


def exactly_one(lines: list, pattern: str, problems: list, what: str) -> re.Match | None:
    """The one line that matches the whole pattern; a problem if none or more than one does."""
    found = [match for match in (re.fullmatch(pattern, line) for line in lines) if match]
    if len(found) != 1:
        problems.append(f'{what}: {len(found)} matching lines, not 1')
        return None
    return found[0]


def strict_patterns() -> list:
    """(what, pattern) for every line of evidence strict_tests prints when it passes."""
    patterns = [(f'TEST {name}', re.escape(f'TEST {name}: PASS')) for name in NAMED_TESTS]
    for label in ('research job equality', 'reports equality'):
        for count in (1, *PLACED_COUNTS):
            want = ('APPLIED: inline: no worker processes' if count == 1 else
                    f'APPLIED: {count} of {count} workers VERIFIED on their planned cores')
            patterns.append((f'{label} at {count}', re.escape(f'{label}, {count} worker(s): ') + r'[1-9][0-9]*'
                             + re.escape(f' run(s) asserted; every APPLIED line "{want}": yes')))
    for count in EVERY_PID_COUNTS:
        patterns.append((f'every worker at {count}', re.escape(f'every worker\'s own core, {count} workers: subtest '
                                                               f'passed; mask rounds run 2 of 2: yes')))
    patterns.append(('the strict summary', re.escape(f'TESTS RUN {len(NAMED_TESTS)}; FAILURES 0; ERRORS 0; '
                                                     f'SKIPPED 0')))
    return patterns


def gate_a(task_folder: Path) -> None:
    """Part (a) passed, by machine, from the outputs kept in the task folder (the reviewer's R50-B02):
    repository.txt holds the twelve blobs and DEV's last commit as reviewed (the twelfth: this file's own bytes);
    identity.txt the four fingerprints as expected; suite.txt exactly one summary of SUITE_TOTAL tests with none
    failed, in error or skipped, and OK; strict.txt every line of the strict evidence and STRICT: PASS last; no
    TREE.lock in any folder of the task folder. Any line missing, wrong or doubled is a FAIL."""
    task_folder = helper.inside_scratch(task_folder)
    problems = []

    def kept(name: str) -> list:
        path = task_folder / name
        if not path.is_file():
            problems.append(f'{name}: not there')
            return []
        return path.read_text(encoding='utf-8', errors='replace').splitlines()
    lines = [line.strip() for line in kept('repository.txt') if line.strip()]
    want = [blob or git_blob(Path(__file__).read_bytes()) for _, blob in EXPECTED_BLOBS] + [DEV_COMMIT]
    wrong = [EXPECTED_BLOBS[index][0] if index < len(EXPECTED_BLOBS) else 'the last commit of a_p_r_i_r_DEV'
             for index, line in enumerate(want) if index >= len(lines) or lines[index] != line]
    print(f'repository.txt: {len(lines)} lines (want {len(want)}); not as reviewed: {wrong}')
    if len(lines) != len(want) or wrong:
        problems.append('repository.txt: the blobs or the commit are not as reviewed')
    lines = kept('identity.txt')
    for name, value in FINGERPRINTS.items():
        exactly_one(lines, re.escape(f'{name}: {value} (as expected)'), problems, f'identity.txt {name}')
    exactly_one(lines, 'IDENTITY: PASS', problems, 'identity.txt IDENTITY: PASS')
    print(f'identity.txt: the four fingerprints as expected and IDENTITY: PASS: '
          f'{"yes" if not any(p.startswith("identity") for p in problems) else "NO"}')
    suite = kept('suite.txt')
    totals = [line for line in suite if line.startswith('TESTS RUN ')]
    print(f'suite.txt: {totals}')
    exactly_one(suite, re.escape(f'TESTS RUN {SUITE_TOTAL}; FAILURES 0; ERRORS 0; SKIPPED 0'), problems,
                f'suite.txt TESTS RUN {SUITE_TOTAL} clean')
    if len(totals) != 1:
        problems.append(f'suite.txt: {len(totals)} TESTS RUN lines, not 1')
    exactly_one(suite, rf'Ran {SUITE_TOTAL} tests in [0-9.]+s', problems, f'suite.txt Ran {SUITE_TOTAL}')
    exactly_one(suite, 'OK', problems, 'suite.txt OK')
    bad = [line for line in suite if line.startswith(('SKIPPED:', 'FAIL:', 'ERROR:'))]
    if bad:
        problems.append(f'suite.txt: {len(bad)} SKIPPED, FAIL or ERROR lines')
    strict = kept('strict.txt')
    before = len(problems)
    for what, pattern in strict_patterns():
        exactly_one(strict, pattern, problems, f'strict.txt {what}')
    if any(line.startswith(('NOT SHOWN', 'STRICT: FAIL', 'STOP:')) for line in strict):
        problems.append('strict.txt: a NOT SHOWN, STRICT: FAIL or STOP: line')
    if not strict or strict[-1].strip() != 'STRICT: PASS':
        problems.append('strict.txt: the last line is not STRICT: PASS')
    print(f'strict.txt: {len(strict_patterns())} lines of evidence each exactly once, STRICT: PASS last: '
          f'{"yes" if len(problems) == before else "NO"}')
    locks = sorted(str(path) for path in task_folder.rglob('TREE.lock'))
    print(f'locks in the task folder: {locks}')
    if locks:
        problems.append('a lock was left')
    if problems:
        for problem in problems:
            print(f'NOT SHOWN: {problem}')
        print('GATE A: FAIL')
        raise NotAsExpected('part (a) did not pass')
    print('GATE A: PASS')


def settings_lines(tree: Path, workers: int, spread: bool) -> list:
    """The scratch tree's settings, as TASK_T035_gate.py's seed writes them (spread False), or with the line
    `spread = auto` after the workers line (spread True)."""
    role = 'DEV'
    stem, folder = tree.name[:-len(role) - 1], tree.parent
    lines = ['[environment]', f'role = {role}', f'workers = {workers}'] + (['spread = auto'] if spread else [])
    for name in helper.ROLES:
        lines += [f'[{name}]', f'tree_root = {helper.inside_scratch(folder / f"{stem}_{name}")}',
                  f'backup_root = {helper.inside_scratch(folder / helper.BACKUPS_FOLDER / name)}']
    return lines


def settings(tree: Path, workers: int) -> None:
    """Write the scratch tree's ENVIRONMENT.ini again with `spread = auto` (the owner's direction, entry 768): only
    if it is exactly what the seed wrote; read it back; read it as a job does (the tree's own research.settings):
    role DEV, this folder, the workers and the spread both from the file. Every path lies under D:\\DELETE_ME\\."""
    tree = helper.inside_scratch(tree)
    if not tree.name.endswith('_DEV'):
        raise helper.Refused(f'{tree}: the scratch tree\'s folder name must end _DEV.')
    file = tree / 'ENVIRONMENT.ini'
    seeded = ('\r\n'.join(settings_lines(tree, workers, False)) + '\r\n').encode('ascii')
    if not file.is_file() or file.read_bytes() != seeded:
        raise NotAsExpected(f'{file} is not the twelve lines the seed writes for {workers} workers: nothing written')
    lines = settings_lines(tree, workers, True)
    data = ('\r\n'.join(lines) + '\r\n').encode('ascii')
    file.write_bytes(data)
    if file.read_bytes() != data:
        raise NotAsExpected(f'{file} does not read back as written')
    print('\n'.join(lines))
    print(f'{len(lines)} lines, CRLF, read back the same; every path above lies under {helper.SCRATCH_ROOT}')
    sys.path[:0] = [str(tree / 'src'), str(tree / 'src' / 'methods')]
    from research import settings as tree_settings
    read = tree_settings.read_settings(tree, 'DEV')
    print(f'read by the tree\'s own settings module: role {read.role}; workers {read.workers}; spread '
          f'{read.spread}; origins {read.origins()}')
    if (read.role, read.workers, read.spread, read.origins()) != ('DEV', workers, 'auto', ('from ENVIRONMENT.ini',
                                                                                         'from ENVIRONMENT.ini')):
        raise NotAsExpected('the tree does not read the settings as written')
    print('SETTINGS PASS')


def check_applied(output: Path, workers: int) -> None:
    """A loaded run's start lines, from its kept output (the reviewer's R50-B02 and C01): exactly one each of
    WORKERS, AVAILABLE, REQUESTED and APPLIED, in that order; WORKERS for n workers and spread auto, both from
    ENVIRONMENT.ini, with the job's process ID; AVAILABLE, the whole 3900X; REQUESTED, its plan (for 10); APPLIED,
    n of n VERIFIED with exactly n worker process IDs, each a positive whole number, all distinct, none the job's.
    The process IDs are evidence only: nothing here acts on a process."""
    lines = helper.inside_scratch(output).read_text(encoding='utf-8', errors='replace').splitlines()
    problems = []
    places = {}
    for head in ('WORKERS: ', 'AVAILABLE: ', 'REQUESTED: ', 'APPLIED: '):
        found = [index for index, line in enumerate(lines) if line.startswith(head)]
        for index in found:
            print(lines[index])
        if len(found) != 1:
            problems.append(f'{len(found)} {head.strip()} lines, not 1')
        else:
            places[head] = found[0]
    if len(places) == 4 and list(places.values()) != sorted(places.values()):
        problems.append('the start lines are not in the order WORKERS, AVAILABLE, REQUESTED, APPLIED')
    job = None
    if 'WORKERS: ' in places:
        match = re.fullmatch(WORKERS_LINE.format(n=workers), lines[places['WORKERS: ']])
        job = match.group(1) if match else None
        if not match:
            problems.append(f'the WORKERS line (want {workers} workers and spread auto, both from ENVIRONMENT.ini, '
                            f'and the job\'s process ID)')
    if 'AVAILABLE: ' in places and lines[places['AVAILABLE: ']] != AVAILABLE_24:
        problems.append('the AVAILABLE line (want the whole 3900X: 24 of 24, 12 cores, 4 cache groups)')
    if 'REQUESTED: ' in places and (workers != 10 or lines[places['REQUESTED: ']] != PLAN_10):
        problems.append('the REQUESTED line (want the 3900X\'s plan for 10 workers)')
    pids = []
    if 'APPLIED: ' in places:
        match = re.fullmatch(rf'APPLIED: {workers} of {workers} workers VERIFIED on their planned cores '
                             r'\(processes ([0-9]+(?: [0-9]+)*)\)', lines[places['APPLIED: ']])
        pids = match.group(1).split() if match else []
        if not match:
            problems.append(f'the APPLIED line (want {workers} of {workers} workers VERIFIED, with their processes)')
    good = [pid for pid in pids if not pid.startswith('0')]
    print(f'job process: {job}; worker process IDs: {len(pids)}, positive {len(good)}, distinct {len(set(pids))}, '
          f'the job\'s among them {pids.count(job) if job else "-"}')
    if pids and (len(pids) != workers or len(good) != workers or len(set(pids)) != workers or job in pids):
        problems.append(f'the worker process IDs (want exactly {workers}, positive, distinct, none the job\'s)')
    if problems:
        for problem in problems:
            print(f'NOT SHOWN: {problem}')
        print('APPLIED CHECK: FAIL')
        raise NotAsExpected('the start lines are not as required')
    print('APPLIED CHECK: PASS')


def main(arguments) -> int:
    parser = argparse.ArgumentParser(prog='TASK_T042_gate.py')
    commands = parser.add_subparsers(dest='command', required=True)
    for name in ('outside-snapshot', 'outside-compare'):
        command = commands.add_parser(name)
        command.add_argument('dev', type=Path)
        command.add_argument('file', type=Path)
    commands.add_parser('identity').add_argument('software', type=Path)
    command = commands.add_parser('strict-tests')
    command.add_argument('software', type=Path)
    command.add_argument('temporary', type=Path)
    commands.add_parser('gate-a').add_argument('task_folder', type=Path)
    for name in ('settings', 'check-applied'):
        command = commands.add_parser(name)
        command.add_argument('path', type=Path)
        command.add_argument('--workers', type=int, required=True)
    given = parser.parse_args(arguments)
    try:
        if given.command == 'outside-snapshot':
            outside_snapshot(given.dev, given.file)
        elif given.command == 'outside-compare':
            outside_compare(given.dev, given.file)
        elif given.command == 'identity':
            identity(given.software)
        elif given.command == 'strict-tests':
            strict_tests(given.software, given.temporary)
        elif given.command == 'gate-a':
            gate_a(given.task_folder)
        elif given.command == 'settings':
            settings(given.path, given.workers)
        else:
            check_applied(given.path, given.workers)
    except NotAsExpected as reason:
        print(f'STOP: {reason}')
        return 1
    except helper.Refused as refusal:
        print(f'STOP: refused: {refusal}')
        return 2
    except Exception:
        with open('gate_errors.txt', 'a', encoding='utf-8') as stream:
            stream.write(traceback.format_exc())
        print('STOP: an unexpected fault: its account is in gate_errors.txt in the working folder')
        return 2
    return 0


if __name__ == '__main__':
    import multiprocessing
    multiprocessing.freeze_support()
    sys.exit(main(sys.argv[1:]))
