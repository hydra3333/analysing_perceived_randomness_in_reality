"""TASK_T032's Windows qualification of the worker mechanism (slice S1), run on a scratch copy of DEV's software.

What this file is for
    The S1 gate of the multiprocessing design (RAT-140; the reviews of S1, entries 666 to 668): what the cloud
    cannot show about src/research/work_pool.py is shown here, on the owner's Windows PC, on a copy of DEV's
    software under D:\\DELETE_ME\\. It prints counts, timings and check lines only; it reads no draw and no data
    file, and writes only under D:\\DELETE_ME\\.

How it is run (TASK_T032.md gives each command in full)
    <DEV's python.exe> -I -B TASK_T032_gate.py pool-tests <scratch software folder> <scratch temporary folder>
    <DEV's python.exe> -I -B TASK_T032_gate.py scenarios  <scratch software folder> <scratch temporary folder>
    <DEV's python.exe> -I -B TASK_T032_gate.py owner      <scratch software folder> <scratch temporary folder>
    <DEV's python.exe> -I -B TASK_T032_gate.py folder-check <scratch software folder> <scratch temporary folder>
    folder-check (TASK_T034) checks that an earlier task's scratch folder is still ordinary folders on D: and that its
    copy of work_pool.py is the committed one; it writes nothing.
    pool-tests runs tests/test_research_work_pool.py three times. scenarios runs G0 to G6 below. owner is typed by
    the owner in his own window, because only he presses Ctrl+C (the runner never does): round 1, Ctrl+C twice
    while two tasks run; round 2, Ctrl+C once while the job waits for a long task to finish.

The scenarios
    G0 how long starting the workers takes on this PC (2, and up to 8).
    G1 256 MB in each direction for each of four tasks, compared by SHA-256.
    G2 a worker that dies while its 512 MB answer is half sent (the parent is busy, so the pipe is full).
    G3 the owner's stop while a worker is blocked on a full pipe: ended by force, promptly.
    G4 a parent-side error while a 512 MB answer is outstanding: the natural end reads and drops it; exit 0, 0.
    G5 progress lines during long transfers: the longest gap between two lines is measured.
    G6 a worker that answers and then ends unasked: its answer is still read on Windows before it is judged
       (what _last_words relies on), so the failure is reported as "while idle".
Exit code: 0 if every check passed, 1 if any did not, 2 if refused (a path not under D:\\DELETE_ME\\).
"""
from __future__ import annotations

import faulthandler
import hashlib
import os
import signal
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path

SCRATCH_ROOT = Path(r'D:\DELETE_ME')
HERE = 'TASK_T032_gate'
MB = 1024 * 1024
WATCHDOG_SECONDS = 900          # this program ends itself (only itself) if a scenario hangs; its workers then
                                # find their pipe closed and end by themselves


# ---------------------------------------------------------------------------------- the workers' functions

def echo(data):
    return data


def make(size, seed):
    return bytes([seed % 256]) * size


def quick(value):
    return value


def sleep_for(seconds):
    time.sleep(seconds)
    return seconds


def big_then_die(size, delay):
    """Return size bytes, and end this process with exit code 9 after delay seconds, while the answer is being
    sent (the parent is not reading then, so the pipe is full and the send is blocked)."""
    data = bytes(size)
    threading.Timer(delay, os._exit, (9,)).start()
    return data


def worker_answers_then_ends(pipe):
    """A planted worker: greets, answers its first task with 8 MB, then ends unasked with exit code 0."""
    from research import work_pool
    pipe.send(('hello', os.getpid(), work_pool._research_folder()))
    message = pipe.recv()
    pipe.send(('reply', message[1], work_pool.Reply(True, bytes(8 * MB))))
    pipe.close()
    os._exit(0)


# ---------------------------------------------------------------------------------- the parent's side

def inside_scratch(path: str) -> Path:
    path = Path(os.path.abspath(path))
    if not os.path.normcase(str(path)).startswith(os.path.normcase(str(SCRATCH_ROOT)) + os.sep):
        raise SystemExit(f'REFUSED: {path} is not under {SCRATCH_ROOT}.') from None
    return path


def prepare(software: str, temporary: str) -> None:
    """Point this process (and so its spawned workers) at the scratch copy's software, and keep every temporary
    file in the scratch temporary folder."""
    software, temporary = inside_scratch(software), inside_scratch(temporary)
    temporary.mkdir(parents=True, exist_ok=True)
    os.environ['TMP'] = os.environ['TEMP'] = str(temporary)
    tempfile.tempdir = str(temporary)
    os.chdir(temporary)
    sys.path[:0] = [str(software / 'src'), str(software / 'src' / 'methods'), str(software / 'tests'),
                    str(Path(__file__).resolve().parent)]
    import research
    found = Path(research.__file__).resolve()
    print(f'Python {sys.version.split()[0]} at {sys.executable}; research from {found.parent}')
    if not os.path.normcase(str(found)).startswith(os.path.normcase(str(software))):
        raise SystemExit('REFUSED: the package research was not taken from the scratch copy.')


class Checks:
    def __init__(self):
        self.failed = []

    def check(self, name: str, ok: bool, detail: str) -> None:
        print(f'{name}: {"PASS" if ok else "FAIL"}: {detail}', flush=True)
        if not ok:
            self.failed.append(name)


def run_pool_tests() -> int:
    passed = 0
    for round_number in (1, 2, 3):
        suite = unittest.defaultTestLoader.loadTestsFromName('test_research_work_pool')
        started = time.monotonic()
        result = unittest.TextTestRunner(stream=sys.stdout, verbosity=1).run(suite)
        print(f'POOL TESTS ROUND {round_number}: RUN {result.testsRun}; FAILURES {len(result.failures)}; '
              f'ERRORS {len(result.errors)}; SKIPPED {len(result.skipped)}; {time.monotonic() - started:.1f} s',
              flush=True)
        passed += result.wasSuccessful()
    print('POOL TESTS PASS' if passed == 3 else 'POOL TESTS FAIL')
    return 0 if passed == 3 else 1


def run_scenarios() -> int:
    from research import work_pool
    from research.work_pool import PoolFatal, Task, Workers
    checks = Checks()
    print(f'usable processors: {work_pool.usable_processors()}; default workers: {work_pool.default_workers()}')

    # G0 starting
    for count in sorted({2, min(8, work_pool.usable_processors())}):
        if count < 2:
            continue
        started = time.monotonic()
        with Workers(count) as workers:
            up = time.monotonic() - started
        down = time.monotonic() - started - up
        checks.check(f'G0 start {count}', workers.workers == [] and all(code == 0 for _, code in workers.ended),
                     f'{count} workers started in {up:.2f} s and ended in {down:.2f} s; exit codes '
                     f'{[code for _, code in workers.ended]}')

    # G1 large both ways
    size = 256 * MB
    started = time.monotonic()
    with Workers(2) as workers:
        tasks = [Task(HERE, 'echo', (make(size, n),), f'echo {n}') for n in range(4)]
        same = [hashlib.sha256(reply.value).digest() == hashlib.sha256(make(size, n)).digest() and reply.ok
                for n, (_, reply) in enumerate(workers.run(tasks, 'G1'))]
        del tasks
    took = time.monotonic() - started
    checks.check('G1 large both ways', same == [True] * 4,
                 f'4 tasks of {size // MB} MB each way, all equal by SHA-256: {same}; {took:.1f} s '
                 f'({8 * size / MB / took:.0f} MB/s)')

    # G2 death mid-message
    workers = Workers(2)
    started = time.monotonic()
    error = None
    try:
        with workers:
            phase = workers.run([Task(HERE, 'quick', (0,)), Task(HERE, 'big_then_die', (512 * MB, 1.5), 'big')],
                                'G2')
            next(phase)
            time.sleep(4)                       # busy in the caller: nobody reads, the worker is mid-send
            list(phase)
    except PoolFatal as fatal:
        error = str(fatal)
    took = time.monotonic() - started
    checks.check('G2 death mid-message', error is not None and 'exit code 9' in error and workers.workers == [],
                 f'{error}; all ended: {workers.workers == []}; codes {[code for _, code in workers.ended]}; '
                 f'{took:.1f} s')

    # G3 owner stop with a full pipe
    workers = Workers(2)
    stopped_at = None
    try:
        with workers:
            phase = workers.run([Task(HERE, 'quick', (0,)), Task(HERE, 'make', (512 * MB, 3), 'big')], 'G3')
            next(phase)
            time.sleep(2)                       # the worker is now blocked writing into a full pipe
            stopped_at = time.monotonic()
            raise KeyboardInterrupt             # planted: what the owner's Ctrl+C raises here
    except KeyboardInterrupt:
        pass
    took = time.monotonic() - stopped_at
    checks.check('G3 stop with a full pipe', workers.workers == [] and len(workers.ended) == 2 and took < 15,
                 f'both ended by force in {took:.2f} s; codes {[code for _, code in workers.ended]}')

    # G4 natural end with a large answer outstanding
    workers = Workers(2)
    started = None
    try:
        with workers:
            phase = workers.run([Task(HERE, 'quick', (0,)), Task(HERE, 'make', (512 * MB, 4), 'big')], 'G4')
            next(phase)
            time.sleep(2)
            started = time.monotonic()
            raise RuntimeError('planted parent-side fault')
    except RuntimeError:
        pass
    took = time.monotonic() - started
    checks.check('G4 natural end, large answer outstanding', sorted(workers.ended) == [(1, 0), (2, 0)],
                 f'the answer read and dropped, both stopped; codes {sorted(workers.ended)}; {took:.2f} s')

    # G5 progress during long transfers
    times = []
    started = time.monotonic()
    with Workers(2, say=lambda line: times.append(time.monotonic()), progress_seconds=0.5) as workers:
        count = sum(len(reply.value) == 512 * MB
                    for _, reply in workers.run([Task(HERE, 'make', (512 * MB, n)) for n in range(6)], 'G5'))
    marks = [started] + times + [time.monotonic()]
    gap = max(b - a for a, b in zip(marks, marks[1:]))
    checks.check('G5 progress during transfers', count == 6 and gap < 30,
                 f'6 answers of 512 MB; {len(times)} progress lines; longest time without one {gap:.1f} s')

    # G6 an answer read after its worker has ended
    workers = Workers(2, _target=worker_answers_then_ends)
    error = None
    try:
        with workers:
            list(workers.run([Task(HERE, 'quick', (1,)), Task(HERE, 'sleep_for', (3,))], 'G6'))
    except PoolFatal as fatal:
        error = str(fatal)
    checks.check('G6 last words read on Windows', error is not None and 'while idle' in error
                 and workers.workers == [], f'{error}')

    print('SCENARIOS PASS' if not checks.failed else f'SCENARIOS FAIL: {checks.failed}')
    return 0 if not checks.failed else 1


def run_owner(temporary: str) -> int:
    from research.work_pool import Task, Workers
    out = open(inside_scratch(os.path.join(temporary, '..', 'owner_stop.txt')), 'w', encoding='ascii',
               newline='\r\n')

    def say(line: str) -> None:
        print(line, flush=True)
        out.write(line + '\n')
        out.flush()
    pressed = []

    def note_press(number, frame):
        pressed.append(time.monotonic())
        raise KeyboardInterrupt
    checks = Checks()
    original_check = checks.check
    checks.check = lambda name, ok, detail: (original_check(name, ok, detail),
                                             out.write(f'{name}: {"PASS" if ok else "FAIL"}: {detail}\n'))

    say('ROUND 1: two workers each run a two-minute task.')
    signal.signal(signal.SIGINT, note_press)
    workers = Workers(2, say=say)
    try:
        with workers:
            say('ROUND 1 READY: press Ctrl+C now, then press it again at once.')
            list(workers.run([Task(HERE, 'sleep_for', (120,), 'two minutes')] * 2, 'round 1'))
    except KeyboardInterrupt:
        pass
    late = []
    signal.signal(signal.SIGINT, lambda number, frame: late.append(1))      # counted, never acted on
    done = time.monotonic()
    first = pressed[0] if pressed else done
    say('Round 1 is over. Round 2 starts in 10 seconds: do not press anything until it says READY.')
    time.sleep(10)
    signal.signal(signal.SIGINT, signal.SIG_IGN)
    checks.check('OWNER ROUND 1', bool(pressed) and workers.workers == [] and len(workers.ended) == 2,
                 f'Ctrl+C acted on {len(pressed)} time(s); both workers ended {done - first:.2f} s after the first; '
                 f'presses after the end (counted, not acted on): {len(late)}; exit codes '
                 f'{[code for _, code in workers.ended]}')

    say('ROUND 2: a task of two minutes runs; the job then has a fault and waits for that task to finish.')
    pressed.clear()
    signal.signal(signal.SIGINT, note_press)
    workers = Workers(2, say=say, progress_seconds=3.0)
    try:
        with workers:
            for _ in workers.run([Task(HERE, 'quick', (0,)), Task(HERE, 'sleep_for', (120,), 'two minutes')],
                                 'round 2'):
                say('ROUND 2 READY: when a line "Waiting for the workers to finish" appears, press Ctrl+C once.')
                raise RuntimeError('planted parent-side fault')
    except (KeyboardInterrupt, RuntimeError) as ending:
        kind = type(ending).__name__
    signal.signal(signal.SIGINT, signal.SIG_IGN)
    done = time.monotonic()
    first = pressed[0] if pressed else done
    checks.check('OWNER ROUND 2', kind == 'KeyboardInterrupt' and workers.workers == [] and len(workers.ended) == 2,
                 f'the job ended by {kind}; both workers ended {done - first:.2f} s after Ctrl+C; exit codes '
                 f'{[code for _, code in workers.ended]}')
    say('OWNER CHECKS PASS' if not checks.failed else f'OWNER CHECKS FAIL: {checks.failed}')
    out.close()
    return 0 if not checks.failed else 1


def folder_check(software: str) -> int:
    """Check, writing nothing, that every folder from D:\\DELETE_ME down to the software copy is an ordinary folder
    (no link, junction or substituted drive), and that the copy's work_pool.py is the one committed in this
    repository's DEV tree."""
    software = inside_scratch(software)
    folders = [folder for folder in [software, *software.parents] if len(folder.parts) >= len(SCRATCH_ROOT.parts)]
    odd = [str(folder) for folder in folders if not folder.is_dir() or folder.is_symlink()
           or os.path.normcase(os.path.realpath(folder)) != os.path.normcase(str(folder))]
    print(f'folders checked: {[str(folder) for folder in folders]}')
    print(f'folders that are missing, links or junctions: {odd}')
    committed = Path(__file__).resolve().parents[2] / 'a_p_r_i_r_DEV' / 'src' / 'research' / 'work_pool.py'
    copy = software / 'src' / 'research' / 'work_pool.py'
    same = copy.is_file() and copy.read_bytes() == committed.read_bytes()
    print(f'{copy} is the committed {committed}: {same}')
    ok = not odd and same
    print('FOLDER CHECK PASS' if ok else 'FOLDER CHECK FAIL')
    return 0 if ok else 1


def main(arguments) -> int:
    if len(arguments) != 3 or arguments[0] not in ('pool-tests', 'scenarios', 'owner', 'folder-check'):
        print('use: TASK_T032_gate.py pool-tests|scenarios|owner|folder-check <software folder> <temporary folder>')
        return 2
    if arguments[0] == 'folder-check':
        return folder_check(arguments[1])
    faulthandler.dump_traceback_later(WATCHDOG_SECONDS, exit=True)
    prepare(arguments[1], arguments[2])
    if arguments[0] == 'pool-tests':
        return run_pool_tests()
    if arguments[0] == 'scenarios':
        return run_scenarios()
    return run_owner(arguments[2])


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
