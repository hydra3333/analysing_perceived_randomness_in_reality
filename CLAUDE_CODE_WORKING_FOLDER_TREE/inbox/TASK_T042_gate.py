"""The program of TASK_T042: the checks around worker spreading's Windows qualification (RAT-154 section 8.3).

What this file is for
    TASK_T042 qualifies the worker-spreading build (RAT-154, build b133e8d, FINAL BUILD PASS in the reviewer's turn
    48) on the owner's Ryzen 9 3900X: part (a) the Windows gate of the changed worker mechanism (DEV's whole suite on
    Windows, then the named placement tests again under a strict harness), part (b) the real-data proof at 10 placed
    workers (a rebuild, the reports compared, all reports with all workbooks). The runs themselves use TASK_T035's
    reviewed program and REHEARSAL_HELPER unchanged; this program adds only the checks they do not make:
    - the before and after state of what the task reads outside the scratch folder;
    - the four full fingerprints of the software copied;
    - the strict harness (the reviewer's R46-C01): the named equality tests run with placement REQUIRED at every
      count above one (whatever a fresh reading of the layout would say), with per-count evidence printed, and the
      every-worker test's 4 and 10 subtests and both of each one's mask rounds shown to have run;
    - the machine gate between parts (a) and (b);
    - the start lines of each loaded run of part (b): 10 of 10 workers VERIFIED on the planned cores.
    It prints counts, names, process IDs and check lines only: never a draw's numbers, a forecast or a score. It
    writes only under D:\\DELETE_ME\\ (its outputs are the runner's redirections and the snapshot file).

How it is run (TASK_T042.md gives each command in full; always <DEV's python.exe> -I -B TASK_T042_gate.py ...)
    outside-snapshot <real DEV tree> <file>   the size and modification time of every file the task reads from the
                                              real DEV tree (its source_data, its results\\research and its job log
                                              records\\JOB_LOG.jsonl only: rulebook v0.10 section 2A item 3; never
                                              its ENVIRONMENT.ini or another record), kept in the scratch folder
    outside-compare <real DEV tree> <file>    the same, compared with that snapshot: OUTSIDE: UNCHANGED or CHANGED
    identity <software copy> --engine <sha> --reporting <sha> --updater <sha> --launchers <sha>
                                              the four full fingerprints of a scratch copy of DEV's software, by its
                                              own code (research.code_identity, deploy/tree_parts.py)
    strict-tests <software copy> <temporary folder>
                                              the named tests (NAMED_TESTS) under the strict harness
    gate-a <task folder>                      the gate between parts (a) and (b): the suite's and the harness's
                                              outputs as required, and no lock in any scratch tree of the task folder
    check-applied <run output> --workers <n>  a loaded run's start lines: one WORKERS line for n workers from
                                              ENVIRONMENT.ini with spread auto; the 3900X's plan; one APPLIED line,
                                              n of n workers VERIFIED, with n distinct process IDs
    Exit code: 0 PASS or done; 1 not as expected; 2 refused, or an unexpected fault (its account in
    gate_errors.txt in the working folder).

Which part of the design it carries out
    doc/Predictive_Randomness_Worker_Spreading_Specification_v0_4.md (RAT-154) section 8.3 with the owner's entry 757
    and the reviewer's turns 44 to 48 (R46-C01 above all), under the runner's rulebook v0.10 section 2A.

Which of the project's own modules it uses (all from the scratch copy, never from the real DEV tree)
    research.code_identity, deploy/tree_parts.py      `identity`
    research_fixtures (tests), research.work_pool      `strict-tests`: a wrapper of assert_applied, and a count of
                                                       Workers.run calls with the phase 'masks', in this process only;
                                                       the test sources are not changed
    REHEARSAL_HELPER (beside this file)                inside_scratch, Refused

What uses it
    CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T042.md.
"""
from __future__ import annotations

import argparse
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

# The files of the real DEV tree the task reads (rulebook v0.10 section 2A item 3).
READ_FOLDERS = ('source_data', 'results/research')
JOB_LOG = 'records/JOB_LOG.jsonl'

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

# The 3900X's plan at 10 workers (RAT-154 section 2.4).
PLAN_10 = ('REQUESTED: 10 workers on 10 physical cores: cores 0 6 3 9 1 7 4 10 2 8; per cache group 3 2 3 2; no '
           'die records; the split by die is UNVERIFIED')


class NotAsExpected(Exception):
    """A check that did not hold: exit code 1."""


def snapshot(dev: Path) -> dict:
    """{relative path: [size, modification time in nanoseconds]} of the files the task reads from the real DEV tree.
    Reads names and file details only (no contents)."""
    found = {}
    for folder in READ_FOLDERS:
        base = dev / folder
        if base.is_dir():
            for path in sorted(base.rglob('*')):
                if path.is_file():
                    status = path.stat()
                    found[path.relative_to(dev).as_posix()] = [status.st_size, status.st_mtime_ns]
    log = dev / JOB_LOG
    if log.is_file():
        status = log.stat()
        found[JOB_LOG] = [status.st_size, status.st_mtime_ns]
    return found


def outside_snapshot(dev: Path, output: Path) -> None:
    output = helper.inside_scratch(output)
    found = snapshot(dev)
    output.write_text(json.dumps(found, sort_keys=True) + '\n', encoding='utf-8')
    counts = {folder: sum(1 for name in found if name.startswith(folder + '/')) for folder in READ_FOLDERS}
    print(f'the real DEV tree, read only: source_data {counts["source_data"]} files; results/research '
          f'{counts["results/research"]} files; job log {"present" if JOB_LOG in found else "absent"}')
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


def identity(software: Path, expected: dict) -> None:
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


def gate_a(task_folder: Path) -> None:
    """Part (a) passed, by machine: suite.txt says every test ran and none failed or was skipped; strict.txt ends
    STRICT: PASS; no TREE.lock in any folder of the task folder."""
    task_folder = helper.inside_scratch(task_folder)
    problems = []
    suite = (task_folder / 'suite.txt').read_text(encoding='utf-8', errors='replace').splitlines()
    totals = [line for line in suite if line.startswith('TESTS RUN ')]
    print(f'suite.txt: {totals[-1] if totals else "no TESTS RUN line"}')
    if not totals or not re.fullmatch(r'TESTS RUN \d+; FAILURES 0; ERRORS 0; SKIPPED 0', totals[-1]):
        problems.append('the suite did not run every test cleanly (failures, errors or skips)')
    if not any(line.strip() == 'OK' for line in suite[-3:]):
        problems.append('the suite did not end OK')
    strict = (task_folder / 'strict.txt').read_text(encoding='utf-8', errors='replace').splitlines()
    print(f'strict.txt: {strict[-1] if strict else "empty"}')
    if not strict or strict[-1].strip() != 'STRICT: PASS':
        problems.append('the strict harness did not pass')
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


def check_applied(output: Path, workers: int) -> None:
    """A loaded run's start lines, from its kept output: n workers from ENVIRONMENT.ini, spread auto, the 3900X's
    plan (for 10), and n of n VERIFIED with n distinct process IDs."""
    lines = helper.inside_scratch(output).read_text(encoding='utf-8', errors='replace').splitlines()
    problems = []
    heads = [line for line in lines if line.startswith('WORKERS: ')]
    print(heads[0] if heads else 'no WORKERS line')
    if len(heads) != 1 or not heads[0].startswith(f'WORKERS: {workers} (from ENVIRONMENT.ini); spread = auto ('):
        problems.append('the WORKERS line')
    available = [line for line in lines if line.startswith('AVAILABLE: ')]
    print(available[0] if available else 'no AVAILABLE line')
    if len(available) != 1 or 'NOT CONSISTENT' in available[0] or 'disagree' in available[0]:
        problems.append('the AVAILABLE line')
    requested = [line for line in lines if line.startswith('REQUESTED: ')]
    print(requested[0] if requested else 'no REQUESTED line')
    if len(requested) != 1 or (workers == 10 and requested[0] != PLAN_10) or 'not placed' in requested[0]:
        problems.append('the REQUESTED line (the plan)')
    applied = [line for line in lines if line.startswith('APPLIED: ')]
    for line in applied:
        print(line)
    match = re.fullmatch(rf'APPLIED: {workers} of {workers} workers VERIFIED on their planned cores '
                         r'\(processes ([0-9 ]+)\)', applied[0]) if len(applied) == 1 else None
    pids = match.group(1).split() if match else []
    print(f'worker process IDs: {len(pids)}, distinct {len(set(pids))}')
    if not match or len(set(pids)) != workers:
        problems.append('the APPLIED line')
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
    command = commands.add_parser('identity')
    command.add_argument('software', type=Path)
    for name in ('engine', 'reporting', 'updater', 'launchers'):
        command.add_argument(f'--{name}', required=True)
    command = commands.add_parser('strict-tests')
    command.add_argument('software', type=Path)
    command.add_argument('temporary', type=Path)
    commands.add_parser('gate-a').add_argument('task_folder', type=Path)
    command = commands.add_parser('check-applied')
    command.add_argument('output', type=Path)
    command.add_argument('--workers', type=int, required=True)
    given = parser.parse_args(arguments)
    try:
        if given.command == 'outside-snapshot':
            outside_snapshot(given.dev, given.file)
        elif given.command == 'outside-compare':
            outside_compare(given.dev, given.file)
        elif given.command == 'identity':
            identity(given.software, {name: getattr(given, name) for name in ('engine', 'reporting', 'updater',
                                                                                 'launchers')})
        elif given.command == 'strict-tests':
            strict_tests(given.software, given.temporary)
        elif given.command == 'gate-a':
            gate_a(given.task_folder)
        else:
            check_applied(given.output, given.workers)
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
