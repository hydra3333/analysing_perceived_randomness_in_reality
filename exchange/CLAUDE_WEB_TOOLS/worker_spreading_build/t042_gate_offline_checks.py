"""Offline checks of TASK_T042_gate.py r1 (the reviewer's turn 50, R50-B02): its gate-a, check-applied, settings and
outside commands on invented text and invented folders only, in a temporary folder that stands for D:\\DELETE_ME\\
(REHEARSAL_HELPER.SCRATCH_ROOT pointed there for this process). No real data, no project run, no PC.

Run: python -B t042_gate_offline_checks.py <repository>. Prints one line per case: PASS when the gate gave the
exit code the case expects (0 for a good case, 1 for a bad one), and a last line ALL CASES AS EXPECTED or not.
"""
import contextlib
import importlib.util
import io
import shutil
import sys
import tempfile
from pathlib import Path

REPOSITORY = Path(sys.argv[1]).resolve()
INBOX = REPOSITORY / 'CLAUDE_CODE_WORKING_FOLDER_TREE' / 'inbox'
sys.path.insert(0, str(INBOX))
spec = importlib.util.spec_from_file_location('gate', INBOX / 'TASK_T042_gate.py')
gate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gate)
helper = gate.helper
base = Path(tempfile.mkdtemp(prefix='t042_offline_')).resolve()
helper.SCRATCH_ROOT = base / 'DELETE_ME'
TASK = helper.SCRATCH_ROOT / 'a_p_r_i_r' / 'T042'
TASK.mkdir(parents=True)
results = []


def case(name, expect, arguments):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = gate.main(arguments)
    good = code == expect
    results.append(good)
    said = [line for line in out.getvalue().splitlines() if line]
    why = [line for line in said if line.startswith('NOT SHOWN')] or said[-2:]
    print(f'{"PASS" if good else "WRONG"}: {name}: exit {code} (expected {expect}); {" | ".join(why)}')


# ---- gate-a: invented kept outputs ----
def repository_text(**change):
    lines = [blob or gate.git_blob((INBOX / 'TASK_T042_gate.py').read_bytes()) for _, blob in gate.EXPECTED_BLOBS]
    lines.append(gate.DEV_COMMIT)
    for index, value in change.items():
        lines[int(index[1:])] = value
    return '\n'.join(lines) + '\n'


IDENTITY = ''.join(f'{name}: {value} (as expected)\n' for name, value in gate.FINGERPRINTS.items()) + \
    'IDENTITY: PASS\n'
SUITE = ('Python: x; temporary folder: y\n' + '.' * 70 + '\n' + '-' * 70 + '\nRan 1207 tests in 812.5s\n\nOK\n'
         'TESTS RUN 1207; FAILURES 0; ERRORS 0; SKIPPED 0\n')


def strict_text(drop=None, swap=None):
    lines = ['STRICT HARNESS (TASK_T042_gate.py, ...)', 'Python: x; temporary folder: y', 'test output ...']
    lines += [f'TEST {name}: PASS' for name in gate.NAMED_TESTS]
    for label in ('research job equality', 'reports equality'):
        for count in (1, 2, 4, 8, 10):
            want = ('APPLIED: inline: no worker processes' if count == 1 else
                    f'APPLIED: {count} of {count} workers VERIFIED on their planned cores')
            lines.append(f'{label}, {count} worker(s): 3 run(s) asserted; every APPLIED line "{want}": yes')
    for count in (4, 10):
        lines.append(f'every worker\'s own core, {count} workers: subtest passed; mask rounds run 2 of 2: yes')
    lines += ['TESTS RUN 6; FAILURES 0; ERRORS 0; SKIPPED 0', 'STRICT: PASS']
    if drop:
        lines = [line for line in lines if not line.startswith(drop)]
    if swap:
        lines = [line.replace(*swap) for line in lines]
    return '\n'.join(lines) + '\n'


def gate_case(name, expect, repository=None, identity=IDENTITY, suite=SUITE, strict=None, lock=False):
    (TASK / 'repository.txt').write_text(repository or repository_text())
    (TASK / 'identity.txt').write_text(identity)
    (TASK / 'suite.txt').write_text(suite)
    (TASK / 'strict.txt').write_text(strict or strict_text())
    lock_file = TASK / 'q10_DEV' / 'records' / 'TREE.lock'
    if lock:
        lock_file.parent.mkdir(parents=True, exist_ok=True)
        lock_file.write_text('x')
    case(name, expect, ['gate-a', str(TASK)])
    if lock:
        shutil.rmtree(TASK / 'q10_DEV')


gate_case('gate-a good', 0)
gate_case('gate-a suite total 1206', 1, suite=SUITE.replace('1207', '1206'))
gate_case('gate-a suite total 0', 1, suite=SUITE.replace('1207', '0'))
gate_case('gate-a suite one skipped', 1, suite=SUITE.replace('SKIPPED 0', 'SKIPPED 1').replace('\nOK\n',
                                                                                              '\nOK (skipped=1)\n'))
gate_case('gate-a suite two summaries', 1, suite=SUITE + 'TESTS RUN 1207; FAILURES 0; ERRORS 0; SKIPPED 0\n')
gate_case('gate-a suite no OK', 1, suite=SUITE.replace('\nOK\n', '\nFAILED (failures=1)\n'))
gate_case('gate-a strict missing a named test', 1, strict=strict_text(drop=f'TEST {gate.NAMED_TESTS[4]}'))
gate_case('gate-a strict missing reports at 8', 1, strict=strict_text(drop='reports equality, 8 worker'))
gate_case('gate-a strict 0 runs asserted', 1, strict=strict_text(swap=('10 worker(s): 3 run', '10 worker(s): 0 run')))
gate_case('gate-a strict one mask round at 10', 1,
          strict=strict_text(swap=('10 workers: subtest passed; mask rounds run 2 of 2',
                                   '10 workers: subtest passed; mask rounds run 1 of 2')))
gate_case('gate-a strict summary 5 tests', 1, strict=strict_text(swap=('TESTS RUN 6', 'TESTS RUN 5')))
gate_case('gate-a strict last line not PASS', 1, strict=strict_text() + 'STRICT: FAIL\n')
gate_case('gate-a wrong fingerprint', 1, identity=IDENTITY.replace(gate.FINGERPRINTS['engine'], 'f' * 64))
gate_case('gate-a identity not PASS', 1, identity=IDENTITY.replace('IDENTITY: PASS', 'IDENTITY: DIFFERENT'))
gate_case('gate-a wrong blob (work_pool)', 1, repository=repository_text(n0='0' * 40))
gate_case('gate-a wrong blob (this program)', 1, repository=repository_text(n11='1' * 40))
gate_case('gate-a wrong DEV commit', 1, repository=repository_text(n12='2' * 40))
gate_case('gate-a lock left', 1, lock=True)

# ---- check-applied: invented start lines ----
PIDS = [4100 + 4 * index for index in range(10)]


def run_text(workers_line=None, available=gate.AVAILABLE_24, requested=gate.PLAN_10, pids=PIDS, applied=None,
             order=None, extra=()):
    lines = {'W': workers_line or 'WORKERS: 10 (from ENVIRONMENT.ini); spread = auto (from ENVIRONMENT.ini); '
                                  'job process 3900',
             'A': available, 'R': requested,
             'P': applied or ('APPLIED: 10 of 10 workers VERIFIED on their planned cores (processes '
                              + ' '.join(str(pid) for pid in pids) + ')')}
    body = ['RUN header', 'RESEARCH JOB - START - x'] + [lines[key] for key in (order or 'WARP')] + list(extra)
    return '\n'.join(body + ['The job finished.']) + '\n'


def applied_case(name, expect, text):
    (TASK / 'run.txt').write_text(text)
    case(name, expect, ['check-applied', str(TASK / 'run.txt'), '--workers', '10'])


applied_case('check-applied good', 0, run_text())
applied_case('check-applied 11 entries, one duplicate', 1, run_text(pids=PIDS + [PIDS[0]]))
applied_case('check-applied 10 entries, one duplicate', 1, run_text(pids=PIDS[:9] + [PIDS[0]]))
applied_case('check-applied 9 entries', 1, run_text(pids=PIDS[:9]))
applied_case('check-applied a zero process ID', 1, run_text(pids=PIDS[:9] + [0]))
applied_case('check-applied the job among the workers', 1, run_text(pids=PIDS[:9] + [3900]))
applied_case('check-applied spread by default', 1, run_text(
    workers_line='WORKERS: 10 (from ENVIRONMENT.ini); spread = auto (the default: ENVIRONMENT.ini names none); '
                 'job process 3900'))
applied_case('check-applied workers by default', 1, run_text(
    workers_line='WORKERS: 10 (the default: ENVIRONMENT.ini names none); spread = auto (from ENVIRONMENT.ini); '
                 'job process 3900'))
applied_case('check-applied no job process ID', 1, run_text(
    workers_line='WORKERS: 10 (from ENVIRONMENT.ini); spread = auto (from ENVIRONMENT.ini); job process 0'))
applied_case('check-applied 8 workers', 1, run_text(
    workers_line='WORKERS: 8 (from ENVIRONMENT.ini); spread = auto (from ENVIRONMENT.ini); job process 3900'))
applied_case('check-applied UNVERIFIED', 1, run_text(
    applied='APPLIED: 10 of 10 workers placed; 1 UNVERIFIED (processes ' + ' '.join(map(str, PIDS)) + ')'))
applied_case('check-applied 22 of 24 usable', 1, run_text(available=gate.AVAILABLE_24.replace('24 of 24', '22 of 24')))
applied_case('check-applied another plan', 1, run_text(requested=gate.PLAN_10.replace('0 6 3 9', '0 3 6 9')))
applied_case('check-applied two APPLIED lines', 1, run_text(extra=[run_text().splitlines()[5]]))
applied_case('check-applied out of order', 1, run_text(order='WRAP'))
applied_case('check-applied no AVAILABLE line', 1, run_text(order='WRP'))

# ---- settings: an invented scratch tree with the seed's twelve lines ----
tree = TASK / 'q10_DEV'
shutil.copytree(REPOSITORY / 'a_p_r_i_r_DEV' / 'src', tree / 'src')
seeded = ('\r\n'.join(gate.settings_lines(tree, 2, False)) + '\r\n').encode('ascii')
(tree / 'ENVIRONMENT.ini').write_bytes(seeded)
case('settings good (2 workers: the cloud has 2 processors)', 0, ['settings', str(tree), '--workers', '2'])
written = (tree / 'ENVIRONMENT.ini').read_bytes()
results.append(written.count(b'\r\n') == 13 and b'workers = 2\r\nspread = auto\r\n[DEV]' in written)
print(f'{"PASS" if results[-1] else "WRONG"}: the file written has 13 CRLF lines, spread after workers')
case('settings again (the file is no longer the seed\'s)', 1, ['settings', str(tree), '--workers', '2'])
(tree / 'ENVIRONMENT.ini').write_bytes(seeded)
case('settings with another workers count than the seed\'s', 1, ['settings', str(tree), '--workers', '10'])
outside_tree = base / 'elsewhere' / 'q10_DEV'
case('settings outside the scratch folder', 2, ['settings', str(outside_tree), '--workers', '2'])

# ---- outside-snapshot and outside-compare: an invented DEV tree outside the scratch folder ----
dev = base / 'invented_DEV'
for name in ('source_data/Powerball_results_master.csv', 'results/research/x/list.csv',
             'src/methods/m1/I_AM_INSTALLABLE', 'records/JOB_LOG.jsonl', 'records/TREE.lock'):
    (dev / name).parent.mkdir(parents=True, exist_ok=True)
    (dev / name).write_text('invented')
snap = TASK / 'outside_before.json'
case('outside-snapshot', 0, ['outside-snapshot', str(dev), str(snap)])
case('outside-compare unchanged', 0, ['outside-compare', str(dev), str(snap)])
(dev / 'records' / 'TREE.lock').write_text('another lock: not in the read scope')
case('outside-compare, a lock written (outside the scope: not seen)', 0, ['outside-compare', str(dev), str(snap)])
(dev / 'src/methods/m1/I_AM_INSTALLABLE').write_text('changed!')
case('outside-compare, a method flag changed', 1, ['outside-compare', str(dev), str(snap)])
case('outside-snapshot again', 0, ['outside-snapshot', str(dev), str(snap)])
(dev / 'REPORT_SETTINGS.ini').write_text('x')
case('outside-compare, REPORT_SETTINGS.ini appeared', 1, ['outside-compare', str(dev), str(snap)])

shutil.rmtree(base)
print('ALL CASES AS EXPECTED' if all(results) else f'NOT ALL AS EXPECTED: {results.count(False)} wrong')
