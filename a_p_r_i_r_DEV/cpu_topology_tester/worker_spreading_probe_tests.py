"""Offline tests of worker_spreading_probe.py's lifecycle: failures, stops, the ceiling, ending, and its refusals.

What this file is for
    The reviewer's R8-B06 asked that the probe carry no fault hook. Its failure paths are proved here instead, OFF
    the owner's PCs: this file refuses to run on Windows. It runs each case in a separate process of its own (so
    that a case may end the way the probe ends, os._exit included), in a new temporary folder; before importing
    anything else, that process (and every worker process the probe spawns from it, which imports this file again
    as its main module) replaces one function of the probe, chosen by the case's name in the variable
    PROBE_TEST_CASE. The probe's file is never changed: every record names its SHA-256.
    Written on Opus, 6 December 2026, with probe v0.2; cases added for the reviewer's R10-B01 and B02 (v0.3), and for
    v0.4's `core` mode: `plan_regression` (v0.4's `off` and `auto` plans equal to the frozen v0.3's, from the baseline
    made by make_v0_3_plan_baseline.py), `real_fixtures` (the `core` plans on the buffers P read on both PCs) and
    `core_linux` (a `core` run off Windows places nothing and completes).

How it is run
    python -I -B worker_spreading_probe_tests.py            every case; prints each case's evidence and PASS or FAIL
    python -I -B worker_spreading_probe_tests.py NAME ...    the cases named
    Exit code 0 only if every case passed.

What it does not prove
    On Linux the probe reads no layout and places nothing (it is not 64-bit Windows), and the workers take no
    samples: placement, the samples outside a mask and the Windows calls are proved by the probe's selftest (built
    buffers and readings) and, later, by the topology and smoke runs on the PCs. What it proves is the run's
    lifecycle, which is the same code on both systems: what is COMPLETE, FAILED, STOPPED, INCOMPLETE or UNPROVED
    END, that every started worker is dealt with, that only workers whose identity was proved are ended by force,
    and only after a worker failure or the owner's stop, and that compare refuses what it should. The waits after
    the stop (STOP_LIMIT and END_LIMIT) are shortened here to 4 and 2 seconds, to keep the cases short (one case
    sets STOP_LIMIT to 20 s, to show the owner's Ctrl+C shortening it); OWNER_STOP_GRACE keeps its real 5 s.
"""
from __future__ import annotations

import json
import multiprocessing
import multiprocessing.context
import os
import signal
import subprocess
import sys
import tempfile
import time
from pathlib import Path

if sys.platform == 'win32':
    print('REFUSED: these tests plant faults; they run off the owner\'s PCs only', flush=True)
    sys.exit(2)

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))                                 # -I leaves the script's folder off the path
CASE = os.environ.get('PROBE_TEST_CASE', '')
if CASE == 'selftest_partial':
    sys.modules['numpy'] = None                               # import numpy now raises ImportError

import worker_spreading_probe as probe                        # noqa: E402  (after the path and the case)

probe.STOP_LIMIT, probe.END_LIMIT = (20.0 if CASE == 'owner_stop_slow_ending' else 4.0), 2.0
IN_CASE_PROCESS = '--probe' in sys.argv                     # the probe's own process (not a worker, not the driver)
ORIGINAL_TASK, ORIGINAL_WORKER, ORIGINAL_MASK = probe.do_task, probe.worker_main, probe.own_mask_anywhere
ORIGINAL_IDENTITY, ORIGINAL_DRAIN = probe.prove_identity, probe.drain
ORIGINAL_START, ORIGINAL_TERMINATE = multiprocessing.context.SpawnProcess.start, \
    multiprocessing.context.SpawnProcess.terminate
MASK_CALLS = [0]
SIGNALLED = [False]


def task_dies(task, numpy):
    """Worker death: task 1 ends its process with exit code 7."""
    if task == 1:
        os._exit(7)
    return ORIGINAL_TASK(task, numpy)


def task_hangs(task, numpy):
    """A hung worker: task 1 never ends (until the worker is ended through its handle)."""
    if task == 1:
        time.sleep(600)
    return ORIGINAL_TASK(task, numpy)


def task_slow_zero(task, numpy):
    """A worker that cannot be ended: task 0 takes 12 s (its end through the handle is made to fail)."""
    if task == 0:
        time.sleep(12)
    return ORIGINAL_TASK(task, numpy)


def task_wrong(task, numpy):
    """A wrong known answer in task 2."""
    result = ORIGINAL_TASK(task, numpy)
    if task == 2:
        result['known'] = False
    return result


def mask_missing_final(windows):
    """Missing final: at a worker's fourth reading (its final report) it exits with 0, sending nothing."""
    if multiprocessing.parent_process() is None:              # the probe's own process: unchanged
        return ORIGINAL_MASK(windows)
    MASK_CALLS[0] += 1
    if MASK_CALLS[0] == 4:
        os._exit(0)
    return ORIGINAL_MASK(windows)


def mask_changed_final(windows):
    """A changed final mask: a worker's fourth reading reports one processor fewer."""
    if multiprocessing.parent_process() is None:              # the probe's own process: unchanged
        return ORIGINAL_MASK(windows)
    MASK_CALLS[0] += 1
    mask = ORIGINAL_MASK(windows)
    return mask & (mask - 1) if MASK_CALLS[0] == 4 else mask


def worker_exits_3(pipe, index):
    """A non-zero exit after a well-formed final report."""
    ORIGINAL_WORKER(pipe, index)
    os._exit(3)


def worker_slow_start(pipe, index):
    """A worker whose first report comes after 3 s (beyond a 2 s ceiling)."""
    time.sleep(3)
    ORIGINAL_WORKER(pipe, index)


class WrongIdentity:
    """A pipe that reports a process ID not the worker's own in its 'ready' message."""

    def __init__(self, pipe) -> None:
        self.pipe = pipe

    def send(self, message) -> None:
        if message[0] == 'ready':
            message = ('ready', {**message[1], 'pid': message[1]['pid'] + 100000})
        self.pipe.send(message)

    def recv(self):
        return self.pipe.recv()


class DiesAtGo(WrongIdentity):
    """A pipe whose worker ends (exit code 9) when it is told to go on."""

    def send(self, message) -> None:
        self.pipe.send(message)

    def recv(self):
        message = self.pipe.recv()
        if message[0] == 'go':
            os._exit(9)
        return message


def worker_dies_at_go(pipe, index):
    """Worker 1 ends after its first report, before its numerical import."""
    ORIGINAL_WORKER(DiesAtGo(pipe) if index == 1 else pipe, index)


class IgnoresStop(WrongIdentity):
    """A pipe whose worker, told to stop, does not (it sleeps until it is ended)."""

    def send(self, message) -> None:
        self.pipe.send(message)

    def recv(self):
        message = self.pipe.recv()
        if message[0] == 'stop':
            time.sleep(600)
        return message


def worker_ignores_stop(pipe, index):
    """Worker 0 does not stop when asked."""
    ORIGINAL_WORKER(IgnoresStop(pipe) if index == 0 else pipe, index)


class BrokenOutput:
    """An output that cannot be written to (as a closed console or a broken pipe)."""

    def write(self, text):
        raise OSError('planted: the output is broken')

    def flush(self):
        pass


def identity_then_broken_output(windows, worker):
    """After the first identity proof, the probe's output breaks."""
    ORIGINAL_IDENTITY(windows, worker)
    sys.stdout = BrokenOutput()


def task_slow(task, numpy):
    """Every task takes 600 s (a genuinely slow task)."""
    time.sleep(600)
    return ORIGINAL_TASK(task, numpy)


def ctrl_c_after(seconds: float) -> None:
    """The owner's Ctrl+C, seconds after the probe starts (in the probe's own process only)."""
    import threading
    if IN_CASE_PROCESS:
        threading.Timer(seconds, lambda: os.kill(os.getpid(), signal.SIGINT)).start()


def start_raises_after(self):
    """The second worker's start raises after its process was launched."""
    ORIGINAL_START(self)
    if self.name == 'probe-worker-1':
        raise OSError('planted: start raised after the launch')


def worker_wrong_identity(pipe, index):
    """Worker 1 reports another process ID."""
    ORIGINAL_WORKER(WrongIdentity(pipe) if index == 1 else pipe, index)


def identity_then_ctrl_c(windows, worker):
    """The owner's Ctrl+C during startup (after the first identity proof)."""
    ORIGINAL_IDENTITY(windows, worker)
    os.kill(os.getpid(), signal.SIGINT)


def drain_then_ctrl_c(worker):
    """The owner's Ctrl+C while the workers are being ended."""
    if not SIGNALLED[0]:
        SIGNALLED[0] = True
        os.kill(os.getpid(), signal.SIGINT)
    ORIGINAL_DRAIN(worker)


def start_fails(self):
    """The second worker cannot be started."""
    if self.name == 'probe-worker-1':
        raise OSError('planted: the second worker could not be started')
    ORIGINAL_START(self)


def terminate_fails(self):
    """Worker 0 cannot be ended through its handle."""
    if self.name == 'probe-worker-0':
        raise OSError('planted: ending worker 0 failed')
    ORIGINAL_TERMINATE(self)


def place_fails(windows, worker, plan_mask):
    """A fault of the program itself (not of a worker)."""
    raise ZeroDivisionError('planted: a fault of the program itself')


def open_fails(*_, **__):
    """The record cannot be written."""
    raise PermissionError('planted: the record cannot be written')


PLANTS = {
    'worker_death': lambda: setattr(probe, 'do_task', task_dies),
    'worker_hang': lambda: setattr(probe, 'do_task', task_hangs),
    'terminate_fails': lambda: (setattr(probe, 'do_task', task_slow_zero),
                                setattr(multiprocessing.context.SpawnProcess, 'terminate', terminate_fails)),
    'known_wrong': lambda: setattr(probe, 'do_task', task_wrong),
    'missing_final': lambda: setattr(probe, 'own_mask_anywhere', mask_missing_final),
    'changed_final_mask': lambda: setattr(probe, 'own_mask_anywhere', mask_changed_final),
    'exit_after_final': lambda: setattr(probe, 'worker_main', worker_exits_3),
    'ceiling_startup': lambda: setattr(probe, 'worker_main', worker_slow_start),
    'identity_fault': lambda: setattr(probe, 'worker_main', worker_wrong_identity),
    'death_at_go': lambda: setattr(probe, 'worker_main', worker_dies_at_go),
    'owner_stop_startup': lambda: setattr(probe, 'prove_identity', identity_then_ctrl_c),
    'owner_stop_ending': lambda: setattr(probe, 'drain', drain_then_ctrl_c),
    'second_start_fails': lambda: setattr(multiprocessing.context.SpawnProcess, 'start', start_fails),
    'parent_fault': lambda: setattr(probe, 'place', place_fails),
    'record_write_fails': lambda: setattr(probe, 'open', open_fails),
    'output_fails': lambda: (setattr(probe, 'prove_identity', identity_then_broken_output),
                             setattr(probe, 'do_task', task_dies)),
    'owner_stop_slow': lambda: (setattr(probe, 'do_task', task_slow), ctrl_c_after(3.0)),
    'owner_stop_slow_ending': lambda: (setattr(probe, 'worker_main', worker_ignores_stop),
                                       setattr(probe, 'drain', drain_then_ctrl_c)),
    'start_raises_after_launch': lambda: setattr(multiprocessing.context.SpawnProcess, 'start', start_raises_after),
}
if CASE in PLANTS:
    PLANTS[CASE]()


# ----------------------------------------------------------------------------------------------------------------
# The driver
# ----------------------------------------------------------------------------------------------------------------

def run_args(out: str, workers: int = 2, tasks: int = 6, ceiling: float = 60, limit: float = 10,
             spread: str = 'auto') -> list:
    """A run command's arguments."""
    return ['run', '--workers', str(workers), '--spread', spread, '--tasks', str(tasks), '--ceiling', str(ceiling),
            '--task-limit', str(limit), '--out', out, '--label', out[:-5]]


def probe_step(folder: Path, case: str, arguments: list) -> tuple:
    """Run the probe with a case's plant in a new process in folder. Returns (exit code, output, seconds). The
    seconds are until the probe's own process exited (its output goes to a file beside the folder, so that a worker
    it left behind, which shares that file, does not hold the wait)."""
    output = folder.parent / f'{folder.name}_output.txt'
    with open(output, 'ab') as sink:
        start = sink.tell()
        started = time.monotonic()
        process = subprocess.Popen([sys.executable, '-I', '-B', str(Path(__file__).resolve()), '--probe', *arguments],
                                   cwd=folder, env={**os.environ, 'PROBE_TEST_CASE': case}, stdout=sink,
                                   stderr=subprocess.STDOUT)
        code = process.wait(timeout=180)
        seconds = time.monotonic() - started
    with open(output, 'rb') as source:
        source.seek(start)
        return code, source.read().decode('utf-8', 'replace'), seconds


def record_of(folder: Path, name: str) -> dict:
    """A record the probe wrote."""
    return json.loads((folder / name).read_text(encoding='ascii'))


def gone(pid: int) -> bool:
    """Whether a process no longer exists (or is only a zombie). Signal 0 ends nothing: it only asks."""
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return True
    try:
        return Path(f'/proc/{pid}/stat').read_text().split()[2] == 'Z'
    except OSError:
        return True


def worker_pids(record: dict) -> list:
    """The process IDs the parent recorded for its started workers."""
    return [worker['identity']['pid_recorded'] for worker in record['workers'] if 'identity' in worker]


class Case:
    """One case: its evidence lines and its checks."""

    def __init__(self, name: str) -> None:
        self.name, self.failures, self.lines = name, [], []
        self.folder = Path(tempfile.mkdtemp(prefix=f'probe_{name}_'))

    def step(self, arguments: list, expected: int, contains=(), absent=(), plant: str | None = None) -> str:
        """Run one probe command and check its exit code and output."""
        code, output, seconds = probe_step(self.folder, self.name if plant is None else plant, arguments)
        self.seconds = seconds
        self.lines.append(f'  $ probe {" ".join(arguments)}  ->  exit {code} ({seconds:.1f} s)')
        for line in output.splitlines():
            if line.startswith(('RESULT', 'FAILED', 'INCOMPLETE', 'CEILING', 'REFUSED', 'NOT COMPARABLE', 'SAME',
                                'DIFFERENT', 'SELFTEST', 'Ctrl+C', 'ended:', 'tasks given', 'worker ', 'RECORD',
                                'elapsed', 'record:')):
                self.lines.append('    ' + line)
        self.check(code == expected, f'exit code {code}, expected {expected}')
        for text in contains:
            self.check(text in output, f'the output says {text!r}')
        for text in absent:
            self.check(text not in output, f'the output does not say {text!r}')
        return output

    def check(self, condition: bool, words: str) -> None:
        """One check."""
        self.lines.append(f'    {"ok  " if condition else "FAIL"} {words}')
        if not condition:
            self.failures.append(words)


def case_normal(case: Case) -> None:
    """Two complete runs (spread auto and off), compare SAME; then compare refuses every damaged or unfit record,
    and finds a changed digest DIFFERENT; a record is never written over."""
    case.step(run_args('A.json'), 0, ['RESULT: COMPLETE', 'ended: worker 0 exit 0, worker 1 exit 0'])
    case.step(run_args('B.json', spread='off'), 0, ['RESULT: COMPLETE'])
    case.step(['compare', 'A.json', 'B.json'], 0, ['SAME'])
    first = record_of(case.folder, 'A.json')
    case.check(first['final_proof'] is True and all(len(worker['finals']) == 1 and worker['exit_code'] == 0
                                                    for worker in first['workers']),
               'record A: final proof, one final report and exit 0 per worker')
    case.check(all(gone(pid) for pid in worker_pids(first)), 'every worker of A is gone')

    def damaged(name: str, change) -> None:
        data = record_of(case.folder, 'A.json')
        change(data)
        (case.folder / name).write_text(json.dumps(data), encoding='ascii')

    def new_digest(data: dict) -> None:
        data['digests']['3'] = '00' * 32
        data['aggregate'] = probe.aggregate({int(task): digest for task, digest in data['digests'].items()})
    damaged('C.json', lambda data: data.update(aggregate='11' * 32))
    damaged('D.json', lambda data: data.update(program_sha256='22' * 32))
    damaged('E.json', new_digest)
    damaged('F.json', lambda data: data.update(outcome='FAILED', final_proof=False))
    damaged('G.json', lambda data: data['digests'].pop('5'))
    damaged('H.json', lambda data: data.update(final_proof=False))
    damaged('I.json', lambda data: data['digests'].update({'x': data['digests'].pop('0')}))
    damaged('J.json', lambda data: data['digests'].update({'0': 'ab'}))
    damaged('K.json', lambda data: (data['arguments'].update(tasks=0), data.update(digests={})))
    damaged('L.json', lambda data: data.update(arguments=None))
    case.step(['compare', 'A.json', 'C.json'], 2, ['NOT COMPARABLE', 'stored aggregate does not match'])
    case.step(['compare', 'A.json', 'D.json'], 2, ['NOT COMPARABLE', 'different programs'])
    case.step(['compare', 'A.json', 'E.json'], 1, ['different 1', 'DIFFERENT'])
    case.step(['compare', 'A.json', 'F.json'], 2, ['not a complete, passed run'])
    case.step(['compare', 'A.json', 'G.json'], 2, ['not exactly tasks 0 to'])
    case.step(['compare', 'A.json', 'H.json'], 2, ['not a complete, passed run'])
    case.step(['compare', 'A.json', 'I.json'], 2, ['not exactly tasks 0 to'], ['Traceback'])
    case.step(['compare', 'A.json', 'J.json'], 2, ['not 32 bytes'], ['Traceback'])
    case.step(['compare', 'A.json', 'K.json'], 2, ['not exactly tasks 0 to'], ['Traceback'])
    case.step(['compare', 'A.json', 'L.json'], 2, ['not exactly tasks 0 to'], ['Traceback'])
    case.step(['compare', 'A.json', 'missing.json'], 2, ['cannot be read'])
    case.step(run_args('A.json'), 2, ['exists already'], ['APPLIED'])


def case_worker_death(case: Case) -> None:
    """A worker that dies during a task: FAILED, every worker dealt with."""
    case.step(run_args('R.json'), 3, ['exit code 7', 'RESULT: FAILED'])
    record = record_of(case.folder, 'R.json')
    case.check(record['outcome'] == 'FAILED' and record['final_proof'] is False, 'the record: FAILED, no final '
                                                                                'proof')
    case.check(all(gone(pid) for pid in worker_pids(record)), 'every worker is gone')


def case_worker_hang(case: Case) -> None:
    """A worker that never finishes its task: FAILED after the task limit, ended through its own handle (its
    identity proved), proved gone."""
    output = case.step(run_args('R.json', limit=2, ceiling=30), 3, ['held task 1 longer than 2 s',
                                                                    'ended through its own handle (a worker failed)',
                                                                    'RESULT: FAILED'])
    record = record_of(case.folder, 'R.json')
    forced = [worker['index'] for worker in record['workers'] if worker['forced']]
    case.check(len(forced) == 1 and record['workers'][forced[0]]['identity_proved'] is True,
               f'exactly one worker ended by force ({forced}), one whose identity was proved')
    case.check(all(gone(pid) for pid in worker_pids(record)), 'every worker is gone')
    case.check('NOT PROVED GONE' not in output, 'no worker left unproved')


def case_terminate_fails(case: Case) -> None:
    """A worker that cannot be ended: the other is still dealt with; UNPROVED END (6), the record written, and the
    program leaves at once. The leftover worker ends by itself when its sleep ends (it finds the parent gone)."""
    case.step(run_args('R.json', limit=2, ceiling=30), 6, ['ending it failed', 'NOT PROVED GONE',
                                                          'RESULT: UNPROVED END', 'worker 1 exit 0'])
    case.check(case.seconds < 11, f'the probe left after {case.seconds:.1f} s, before the leftover worker\'s 12 s '
                                  f'task ended (it did not wait for it)')
    record = record_of(case.folder, 'R.json')
    case.check(record['outcome'] == 'UNPROVED END', 'the record says UNPROVED END')
    leftover = record['workers'][0]['identity']['pid_recorded']
    case.check(not gone(leftover), f'worker 0 (process {leftover}) was indeed still running when the probe left')
    waited = time.monotonic()
    while not gone(leftover) and time.monotonic() - waited < 30:
        time.sleep(0.5)
    case.check(gone(leftover), f'worker 0 ended by itself {time.monotonic() - waited:.0f} s later (nothing ended it)')


def case_known_wrong(case: Case) -> None:
    """A wrong known answer: FAILED, and no task is given out after it."""
    case.step(run_args('R.json', tasks=40), 3, ['known-answer check failed in task 2', 'RESULT: FAILED'])
    record = record_of(case.folder, 'R.json')
    received = len(record['tasks'])                           # every result received, the wrong one included
    case.check(record['tasks_given'] <= received + 1, f'tasks given out {record["tasks_given"]} of 40: no more than '
               f'the {received} results received and the one other worker\'s task in hand (no task after the wrong '
               f'answer)')


def case_death_at_go(case: Case) -> None:
    """A worker that dies between its first report and its import: a worker failure (not a fault of the program),
    found before any task is given out."""
    case.step(run_args('R.json'), 3, ['worker 1', 'exit code 9', 'RESULT: FAILED'], ['a fault of this program',
                                                                                     'TASKS: given out'])
    record = record_of(case.folder, 'R.json')
    case.check(all(gone(pid) for pid in worker_pids(record)), 'every worker is gone')


def case_missing_final(case: Case) -> None:
    """A worker that exits 0 without its final report: FAILED."""
    case.step(run_args('R.json'), 3, ['sent 0 final reports, not 1', 'RESULT: FAILED'])


def case_changed_final_mask(case: Case) -> None:
    """A final report with other allowed processors: FAILED."""
    case.step(run_args('R.json'), 3, ['its allowed processors after the work were', 'RESULT: FAILED'])


def case_exit_after_final(case: Case) -> None:
    """A non-zero exit after a well-formed final report: FAILED."""
    case.step(run_args('R.json'), 3, ['exited with code 3, not 0', 'RESULT: FAILED'])


def case_identity_fault(case: Case) -> None:
    """A worker whose reported process ID is not its own: FAILED before any placement, then UNPROVED END (its
    recorded process exits, but that it was the worker is not proved); never ended by force."""
    case.step(run_args('R.json'), 6, ['IDENTITY FAULT', 'that it was the worker is NOT PROVED', 'RESULT: UNPROVED END'],
              ['ended through its own handle', 'TASKS: given out'])
    record = record_of(case.folder, 'R.json')
    case.check(not any(worker['forced'] for worker in record['workers']), 'no worker ended by force')
    case.check(record['workers'][1]['identity_fault'] is True and record['workers'][0]['identity_fault'] is False,
               'the record names worker 1\'s identity fault')
    case.check(all(worker.get('exit_code') == 0 for worker in record['workers']), 'both recorded processes asked, '
                                                                                 'both exit 0')


def case_output_fails(case: Case) -> None:
    """The probe's output breaks, then a worker dies: the workers are still ended (R10-B01), the record says it."""
    case.step(run_args('R.json'), 3, [], ['Traceback'])
    record = record_of(case.folder, 'R.json')
    case.check(record['outcome'] == 'FAILED' and 'exit code 7' in ' '.join(record['reasons']),
               f'the record: {record["outcome"]}, {record["reasons"]}')
    case.check(all(worker.get('exit_code') is not None for worker in record['workers']), 'both workers ended: '
               + ', '.join(str(worker.get('exit_code')) for worker in record['workers']))
    case.check(all(gone(pid) for pid in worker_pids(record)), 'every worker is gone')


def case_owner_stop_slow(case: Case) -> None:
    """Ctrl+C at 3 s while both workers are in slow (600 s) tasks: dispatch stops at once, a 5 s grace, both forced
    at once (the owner's stop, RAT-141), one collective wait; the probe ends within about 3 + 5 + 2 s (R10-B02)."""
    forced_words = 'ended through its own handle (the owner stopped the run)'
    case.step(run_args('R.json', limit=60, ceiling=120), 4, ['Ctrl+C', 'RESULT: STOPPED', forced_words])
    case.check(case.seconds < 11, f'the probe ended {case.seconds:.1f} s after it started (Ctrl+C at 3 s)')
    record = record_of(case.folder, 'R.json')
    case.check(all(worker['forced_because'] == 'the owner stopped the run' for worker in record['workers']),
               'both workers forced, each recorded as the owner\'s stop')
    case.check(all(gone(pid) for pid in worker_pids(record)), 'every worker is gone')


def case_owner_stop_slow_ending(case: Case) -> None:
    """A worker that does not stop when asked at the natural end, with a 20 s grace; the owner's Ctrl+C during the
    ending cuts the grace to 5 s and gives grounds to force it."""
    case.step(run_args('R.json'), 4, ['ended through its own handle (the owner stopped the run)', 'RESULT: STOPPED'])
    case.check(case.seconds < 12, f'the probe ended {case.seconds:.1f} s after it started (not after the 20 s grace)')


def case_start_raises_after_launch(case: Case) -> None:
    """The second worker's start raises after its process was launched: it counts as started and is asked to stop
    like the first (a fault of the program: no force)."""
    case.step(run_args('R.json'), 3, ['a fault of this program', 'ended: worker 0 exit 0, worker 1 exit 0'],
              ['ended through its own handle'])
    record = record_of(case.folder, 'R.json')
    case.check(record['workers'][1]['started'] is True, 'worker 1 recorded as started')
    case.check(all(gone(pid) for pid in worker_pids(record) if pid), 'every worker is gone')


def case_owner_stop_startup(case: Case) -> None:
    """Ctrl+C during startup: STOPPED; the workers asked to stop; no task given out."""
    case.step(run_args('R.json'), 4, ['Ctrl+C', 'RESULT: STOPPED'], ['TASKS: given out'])
    record = record_of(case.folder, 'R.json')
    case.check(all(gone(pid) for pid in worker_pids(record)), 'every worker is gone')


def case_owner_stop_ending(case: Case) -> None:
    """Ctrl+C while the workers are being ended after a run whose tasks were all done: STOPPED, not COMPLETE."""
    case.step(run_args('R.json'), 4, ['while it was ending', 'RESULT: STOPPED'])


def case_second_start_fails(case: Case) -> None:
    """The second worker cannot start: a fault of the program; the started worker is asked, not forced."""
    case.step(run_args('R.json'), 3, ['a fault of this program', 'planted: the second worker',
                                      'not ended by force', 'ended: worker 0 exit 0'], ['ended through its own handle'])
    record = record_of(case.folder, 'R.json')
    case.check(len(record['workers']) == 2 and 'exit_code' not in record['workers'][1],
               'worker 1 is registered, never started, and not waited for')


def case_parent_fault(case: Case) -> None:
    """A fault of the program itself after the workers started: FAILED; workers asked to stop, never forced."""
    case.step(run_args('R.json'), 3, ['a fault of this program: ZeroDivisionError', 'not ended by force'],
              ['ended through its own handle'])
    record = record_of(case.folder, 'R.json')
    case.check('program_fault' in record and not any(worker['forced'] for worker in record['workers']),
               'the fault recorded; no worker forced')
    case.check(all(gone(pid) for pid in worker_pids(record)), 'every worker is gone')


def case_ceiling_startup(case: Case) -> None:
    """The ceiling comes while the workers are starting: INCOMPLETE; nothing given out."""
    case.step(run_args('R.json', ceiling=2, limit=1), 5, ['INCOMPLETE: the ceiling came', 'RESULT: INCOMPLETE'],
              ['TASKS: given out'])


def case_ceiling_in_flight(case: Case) -> None:
    """The ceiling during the work: no task given out once less than the task limit is left; the tasks in hand
    finish by the ceiling; INCOMPLETE."""
    case.step(run_args('R.json', tasks=1000, ceiling=5, limit=2), 5, ['CEILING: no task was given out',
                                                                       'RESULT: INCOMPLETE'])
    record = record_of(case.folder, 'R.json')
    case.check(record['tasks_given'] == len(record['tasks']), f'every task given out finished '
                                                              f'({record["tasks_given"]})')
    case.check(record['elapsed'] < 5 + 1.0, f'elapsed {record["elapsed"]:.2f} s with a 5 s ceiling (the ending '
                                            f'included; beyond the ceiling {record["beyond_ceiling"]:.2f} s)')


def case_refusals(case: Case) -> None:
    """Every refusal before any worker starts."""
    for arguments, words in ((run_args('R.json', workers=1), 'a run needs 2 to'),
                             (run_args('R.json', workers=os.cpu_count() + 1), 'a run needs 2 to'),
                             (run_args('sub/R.json'), 'must be a plain file name'),
                             (run_args('R.txt'), 'must be a plain file name'),
                             (run_args('R.json', ceiling=721), '--ceiling must be'),
                             (run_args('R.json', limit=61, ceiling=100), '--ceiling must be'),
                             (run_args('R.json', limit=10, ceiling=10), '--ceiling must be'),
                             (run_args('R.json', tasks=0), '--ceiling must be'),
                             (run_args('R.json', tasks=50001), '--ceiling must be'),
                             (['topology', '--out', 'T.json'], 'not 64-bit Windows'),
                             (['run', '--workers', '2'], 'required')):
        case.step(arguments, 2, [words], ['APPLIED'])
    case.check(not any(case.folder.iterdir()), 'no record written by any refusal')


def case_record_write_fails(case: Case) -> None:
    """The record cannot be written: a run whose checks all passed is FAILED."""
    case.step(run_args('R.json'), 3, ['RECORD NOT WRITTEN', 'the record could not be written', 'RESULT: FAILED'])


def case_plan_regression(case: Case) -> None:
    """v0.4's `off` and `auto` plans are exactly v0.3's, for every fixture, allowed mask, count and system in the
    baseline made from the frozen v0.3 (make_v0_3_plan_baseline.py)."""
    baseline = json.loads((HERE / 'worker_spreading_probe_v0_3_plan_baseline.json').read_text(encoding='ascii'))
    case.check(baseline['v03_sha256'] == '049d4f4e154089fac0f3587eccbd67aa1c77b64645eea7e6da66642be04dd400',
               'the baseline was made from probe v0.3 (its SHA-256 recorded)')
    layouts = {name: probe.parse_layout(bytes.fromhex(text)) for name, text in baseline['buffers'].items()}
    differ = []
    for entry in baseline['plans']:
        plan = probe.make_plan(layouts[entry['fixture']], entry['usable'], entry['workers'], entry['spread'],
                               entry['windows64'])
        now = {'placed': plan.placed, 'masks': plan.masks, 'domains': plan.domains, 'counts': plan.counts,
               'die_counts': plan.die_counts, 'words': plan.words}
        if any(now[key] != entry[key] for key in now):
            differ.append((entry['fixture'], entry['usable'], entry['workers'], entry['spread']))
    case.check(not differ, f'{len(baseline["plans"])} plans of {len(layouts)} buffers equal to v0.3\'s '
                           f'({len(differ)} differ: {differ[:3]})')


def case_real_fixtures(case: Case) -> None:
    """The `core` plans on the raw buffers P read on the 3900X and the i5 (from the baseline file, which holds them)."""
    baseline = json.loads((HERE / 'worker_spreading_probe_v0_3_plan_baseline.json').read_text(encoding='ascii'))
    ryzen = probe.parse_layout(bytes.fromhex(baseline['buffers']['real_3900X_P']))
    i5 = probe.parse_layout(bytes.fromhex(baseline['buffers']['real_i5_P']))
    case.check(not ryzen.problems and not i5.problems and ryzen.notes == [] and len(i5.notes) == 1,
               'both real layouts parse as P found them (the i5 with its one older-form note)')
    eight = [0x3, 0x3000, 0xC0, 0xC0000, 0xC, 0xC000, 0x300, 0x300000]
    for count, masks in ((8, eight), (10, eight + [0x30, 0x30000]),
                         (12, eight + [0x30, 0x30000, 0xC00, 0xC00000])):
        plan = probe.make_plan(ryzen, 0xFFFFFF, count, 'core', True)
        case.check(plan.masks == masks, f'3900X {count}: {[hex(mask) for mask in plan.masks]}')
        case.lines.append(f'    plan: {plan.words}')
    for usable in (0xFFFFFF, 0x555555, 0x3F | 0x3F000):
        problems = []
        for count in range(1, probe.worker_cap(usable) + 1):
            problems += probe.core_plan_problems(ryzen, usable, count)
        case.check(not problems, f'3900X allowed {hex(usable)}: every count checked ({problems[:3]})')
    case.check(all(not probe.make_plan(i5, 0xF, count, 'core', True).placed for count in range(1, 5)),
               'i5: core places nothing at 1 to 4 workers (one cache group)')
    case.lines.append(f'    plan: {probe.make_plan(i5, 0xF, 4, "core", True).words}')


def case_core_linux(case: Case) -> None:
    """A `core` run off Windows: nothing placed (not 64-bit Windows), COMPLETE, the same answers as `off`."""
    case.step(run_args('C.json', spread='core'), 0, ['PLAN: workers 2: not placed: not 64-bit Windows',
                                                     'RESULT: COMPLETE'])
    case.step(run_args('O.json', spread='off'), 0, ['RESULT: COMPLETE'])
    case.step(['compare', 'C.json', 'O.json'], 0, ['SAME'])


def case_selftest(case: Case) -> None:
    """The probe's selftest passes here (with NumPy)."""
    case.step(['selftest'], 0, ['SELFTEST: PASS'])


def case_selftest_partial(case: Case) -> None:
    """Without NumPy the selftest is PARTIAL, exit 1, not PASS."""
    case.step(['selftest'], 1, ['SELFTEST: PARTIAL'], ['SELFTEST: PASS'])


CASES = {name[5:]: function for name, function in globals().items() if name.startswith('case_')}


def main(argv: list) -> int:
    """Run the cases named (or all), print the evidence, and return 0 only if all passed."""
    if argv[:1] == ['--probe']:
        return probe.main(argv[1:])
    chosen = argv or list(CASES)
    unknown = [name for name in chosen if name not in CASES]
    if unknown:
        print(f'REFUSED: unknown cases {unknown}; known: {list(CASES)}', flush=True)
        return 2
    print(f'{probe.PROGRAM_VERSION}; probe SHA-256 {probe.program_digest()}', flush=True)
    print(f'python {sys.version.split()[0]} on {sys.platform}; {os.cpu_count()} processors', flush=True)
    failed = []
    for name in chosen:
        case = Case(name)
        print(f'CASE {name}: {CASES[name].__doc__.split(chr(10))[0]}', flush=True)
        try:
            CASES[name](case)
        except Exception as fault:                             # noqa: BLE001  (a harness fault fails the case)
            case.failures.append(f'harness fault: {type(fault).__name__}: {fault}')
            case.lines.append(f'    FAIL harness fault: {type(fault).__name__}: {fault}')
        for line in case.lines:
            print(line, flush=True)
        print(f'  {name}: {"PASS" if not case.failures else "FAIL"}', flush=True)
        if case.failures:
            failed.append(name)
    print(f'TESTS: {len(chosen) - len(failed)} of {len(chosen)} cases passed' + (f'; failed {failed}' if failed
                                                                                  else ''), flush=True)
    return 0 if not failed else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
