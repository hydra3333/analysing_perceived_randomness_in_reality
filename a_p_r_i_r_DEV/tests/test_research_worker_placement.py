"""Tests of the placement step, the suspect ending and the latch with real worker processes (research/work_pool.py,
research/tree_lock.py, research/research_job.py, reporting/report_job.py): worker spreading, RAT-154
(doc/Predictive_Randomness_Worker_Spreading_Specification_v0_4.md sections 4.2, 4.3 and 7).

What this file is for
    The pool's placement step runs on real spawned workers; the Windows calls are planted stand-ins (they map a
    worker's handle to its own process, record every call, and can refuse, bend a read-back, fail, or name another
    process to plant a contradicted handle). No real process outside the test's own workers is ever touched: a
    planted contradiction names a made-up process ID and the suspect's own process object is wrapped to record
    every call made through it. The test then ends its own worker itself. On Windows, the real calls place real
    workers (WindowsPlacement): every worker's process ID is covered exactly once by a barrier task that reads the
    worker's own mask from inside, twice, the second time after numerical work; and the equality tests run placed.

Which part of the design it tests
    RAT-154 sections 4.2 (the step, the identity rule, the narrow ending, the latch), 4.3 (the start lines, the
    job-log key), 5 (results the same placed and unplaced) and 7.

Which of the project's own modules it uses
    research.processor_layout, research.work_pool, research.tree_lock, research.research_job,
    reporting.report_job, and the fixtures.
"""
from __future__ import annotations

import json
import multiprocessing
import os
import shutil
import signal
import sys
import time
import unittest
from pathlib import Path
from unittest import mock

import research_fixtures as fx
from reporting import report_job
from research import processor_layout as pl
from research import research_job, tree_lock, work_pool
from research.work_pool import PoolFatal, Task, Workers, WorkersNotGone

HERE = 'test_research_worker_placement'
ALL24 = 0xFFFFFF
FROZEN = json.loads((Path(__file__).resolve().parent / 'processor_layout_frozen_plans.json')
                    .read_text(encoding='utf-8'))
RYZEN = pl.parse_layout(bytes.fromhex(next(entry for entry in FROZEN['fixtures']
                                           if entry['name'] == '3900X real (T040)')['buffer']))
SUSPECT_CALLS = ('is_alive', 'terminate', 'kill', 'join', 'close')


def square(n):
    return n * n


def own_mask():
    """This process's ID and its allowed processors, read from inside (Windows, or Linux for the stand-in runs)."""
    if pl.windows64():
        return os.getpid(), pl.WindowsCalls().own_masks()[0]
    return os.getpid(), sum(1 << number for number in os.sched_getaffinity(0))


def barrier_mask(folder, count, limit, numeric):
    """Hold until `count` workers have each taken one of these tasks (a marker file each in the test's own folder,
    with the test's own time limit), then return (process ID, own mask) read from inside. numeric: first import
    NumPy and use it, so that the second round is read after numerical work."""
    if numeric:
        import numpy
        numpy.dot(numpy.ones((64, 64)), numpy.ones((64, 64)))
    Path(folder, f'{os.getpid()}_{numeric}').write_text('here', encoding='ascii')
    ended = time.monotonic() + limit
    while sum(1 for name in os.listdir(folder) if name.endswith(f'_{numeric}')) < count:
        if time.monotonic() > ended:
            raise TimeoutError('the barrier was not reached by every worker')
        time.sleep(0.02)
    return own_mask()


def process_of(handle):
    """The test's own worker process whose handle (sentinel) this is."""
    for process in multiprocessing.active_children():
        if process.sentinel == handle:
            return process
    raise AssertionError(f'no worker of this test has the handle {handle}')


class Planted:
    """Stand-in Windows calls for the pool: each worker's handle names its own process unless told otherwise.

    contradict: the worker number whose handle names another (made-up) process; its process object is wrapped so
    that any call through it is recorded. fail: call names that raise OSError, at the worker numbers given
    ({'process_id': {2}}). bend: {worker number: the mask its read-back gives}. raise_at: {worker number: an
    exception (or 'SIGINT' for a real Ctrl+C) raised in its process_id call}. pool: the Workers whose states and
    messages are recorded at each call (None in a job)."""

    def __init__(self, contradict=None, fail=None, bend=None, raise_at=None, pool=None):
        self.errors = (OSError,)
        self.contradict, self.fail, self.bend = contradict, fail or {}, bend or {}
        self.raise_at = raise_at or {}
        self.pool = pool
        self.calls, self.masks_now, self.suspect_calls = [], {}, []

    def number(self, handle):
        process = process_of(handle)
        return int(process.name.split()[-1]), process

    def _check(self, name, number):
        if number in self.fail.get(name, ()):
            raise OSError(5, f'{name} failed (planted)')

    def process_id(self, handle):
        number, process = self.number(handle)
        states = [worker.state for worker in self.pool.workers] if self.pool else None
        sends = getattr(self.pool, 'sends', None)
        self.calls.append(('process_id', number, states, sends))
        planted = self.raise_at.get(number)
        if planted == 'SIGINT':
            signal.raise_signal(signal.SIGINT)
        elif planted is not None:
            raise planted
        self._check('process_id', number)
        if number == self.contradict:
            for name in SUSPECT_CALLS:
                setattr(process, name, self.recorder(name))
            return process.pid + 1_000_000
        return process.pid

    def recorder(self, name):
        def record(*arguments, **keywords):
            self.suspect_calls.append(name)
            raise AssertionError(f'{name} was called through the suspect worker\'s handle')
        return record

    def masks(self, handle):
        number, _ = self.number(handle)
        self.calls.append(('masks', number))
        self._check('masks', number)
        return self.masks_now.get(handle, ALL24), ALL24

    def own_masks(self):
        return ALL24, ALL24

    def set_mask(self, handle, mask):
        number, _ = self.number(handle)
        self.calls.append(('set_mask', number, mask))
        self._check('set_mask', number)
        self.masks_now[handle] = self.bend.get(number, mask)


class CountingWorkers(Workers):
    """Workers whose Windows calls are planted and whose messages are counted."""

    def __init__(self, count, planted, **options):
        super().__init__(count, **options)
        self.planted = planted
        planted.pool = self
        self.sends = 0

    def _calls(self):
        return self.planted

    def _send(self, worker, message, what, data=None):
        self.sends += 1
        return super()._send(worker, message, what, data)


def plan_of(workers: int) -> pl.Plan:
    return pl.plan(RYZEN, ALL24, workers, 'auto', True, 24)


def end_own_suspect(planted: Planted) -> int:
    """The test ends its own suspect worker: its pipe was closed, so it ends by itself; the original join (the
    class's, not the recording one) waits for it. Returns its exit code."""
    for process in multiprocessing.active_children():
        for name in SUSPECT_CALLS:
            process.__dict__.pop(name, None)
        process.join(10)
        if process.exitcode is None:
            process.terminate()                 # only the test's own process, after the assertions
            process.join(10)
    return planted


class InterruptsRestored(unittest.TestCase):
    """Every test here leaves Ctrl+C as it found it (a contradiction leaves it ignored in the process)."""

    def setUp(self):
        self._handler = signal.getsignal(signal.SIGINT)

    def tearDown(self):
        signal.signal(signal.SIGINT, self._handler)
        for process in multiprocessing.active_children():           # the test's own, should one be left
            for name in SUSPECT_CALLS:
                process.__dict__.pop(name, None)
            process.join(30)


class ThePoolStep(InterruptsRestored):
    """4.2: once per worker, after every greeting, before any message; verdicts; the narrow ending."""

    def test_placed_once_each_after_the_greetings_and_before_any_message(self):
        planted, record = Planted(), []
        with CountingWorkers(2, planted, placement=plan_of(2), record=record) as workers:
            sends_at_placement = [call[3] for call in planted.calls if call[0] == 'process_id']
            answers = [reply.value for _, reply in workers.run([Task(HERE, 'square', (n,)) for n in range(6)],
                                                               'squares')]
        self.assertEqual(answers, [n * n for n in range(6)])
        states = [call[2] for call in planted.calls if call[0] == 'process_id']
        self.assertEqual(states, [['idle', 'idle'], ['idle', 'idle']], 'every worker had greeted')
        self.assertEqual(sends_at_placement, [0, 0], 'nothing was sent before placement')
        self.assertEqual([call for call in planted.calls if call[0] == 'set_mask'],
                         [('set_mask', 1, 0x3), ('set_mask', 2, 0x3000)])
        self.assertEqual([entry.verdict for entry in record], [pl.VERIFIED, pl.VERIFIED])
        self.assertEqual(sorted(code for _, code in workers.ended), [0, 0])

    def test_the_verdicts_and_unchanged_answers(self):
        planted, record = Planted(fail={'set_mask': {1}}, bend={2: 0xF}), []
        with CountingWorkers(2, planted, placement=plan_of(2), record=record) as workers:
            answers = [reply.value for _, reply in workers.run([Task(HERE, 'square', (n,)) for n in range(6)],
                                                               'squares')]
        self.assertEqual(answers, [n * n for n in range(6)])
        self.assertEqual([(entry.verdict, entry.set_outcome) for entry in record],
                         [(pl.NOT_PLACED, 'refused'), (pl.UNVERIFIED, 'accepted')])

    def test_a_handle_id_that_cannot_be_read_is_not_placed(self):
        planted, record = Planted(fail={'process_id': {1}}), []
        with CountingWorkers(2, planted, placement=plan_of(2), record=record):
            pass
        self.assertEqual([entry.verdict for entry in record], [pl.NOT_PLACED, pl.VERIFIED])
        self.assertIn('could not be read', record[0].why)

    def test_no_plan_and_an_unplaced_plan(self):
        planted, record = Planted(), []
        with CountingWorkers(2, planted, record=record):
            pass
        self.assertEqual((planted.calls, record), ([], []))
        with CountingWorkers(2, planted, placement=pl.plan(RYZEN, ALL24, 2, 'off', True, 24), record=record):
            pass
        self.assertEqual(planted.calls, [])
        self.assertEqual([entry.verdict for entry in record], [pl.NOT_PLACED, pl.NOT_PLACED])
        self.assertIn('as planned: spread = off', record[0].why)

    def contradiction(self, **planted_options) -> tuple:
        planted, record, latched, said = Planted(contradict=2, **planted_options), [], [], []
        pool = CountingWorkers(2, planted, placement=plan_of(2), record=record, on_unproved=latched.append,
                               say=said.append)
        with self.assertRaises(WorkersNotGone) as raised:
            with pool:
                self.fail('the block must not be entered')
        return planted, record, latched, pool, str(raised.exception), said

    def test_a_contradicted_handle(self):
        planted, record, latched, pool, words, _ = self.contradiction()
        self.assertEqual(planted.suspect_calls, [], 'nothing was called through the suspect\'s handle')
        self.assertEqual([call for call in planted.calls if call[0] == 'set_mask'], [('set_mask', 1, 0x3)])
        self.assertEqual(pool.sends, 0, 'nothing was sent to any worker')
        self.assertEqual(len(latched), 1)
        self.assertIn('names process', latched[0])
        self.assertIn('worker 2', words)
        self.assertEqual([index for index, _ in pool.ended], [1], 'the other worker was ended and proved gone')
        self.assertEqual(signal.getsignal(signal.SIGINT), signal.SIG_IGN, 'Ctrl+C stays off after it')
        self.assertEqual([entry.verdict for entry in record], [pl.VERIFIED, pl.NOT_PLACED])
        end_own_suspect(planted)

    def test_a_contradicted_handle_with_a_ctrl_c(self):
        planted, _, latched, pool, words, _ = self.contradiction(raise_at={2: 'SIGINT'})
        self.assertEqual(planted.suspect_calls, [])
        self.assertEqual(len(latched), 1)
        self.assertIn('worker 2', words)
        end_own_suspect(planted)

    def test_a_latch_that_fails_is_said_and_the_ending_stands(self):
        planted, record, said = Planted(contradict=1), [], []

        def failing(words):
            raise OSError(28, 'no space left (planted)')
        with self.assertRaises(WorkersNotGone):
            with CountingWorkers(2, planted, placement=plan_of(2), record=record, on_unproved=failing,
                                 say=said.append):
                pass
        self.assertTrue(any('Keeping the tree\'s lock for a contradicted worker handle failed' in line
                            for line in said))
        self.assertEqual(planted.suspect_calls, [])
        end_own_suspect(planted)

    def test_a_ctrl_c_during_an_ordinary_placement(self):
        planted, record = Planted(raise_at={1: 'SIGINT'}), []
        pool = CountingWorkers(2, planted, placement=plan_of(2), record=record)
        with self.assertRaises(KeyboardInterrupt):
            with pool:
                pass
        self.assertEqual(sorted(index for index, _ in pool.ended), [1, 2], 'every worker proved gone')
        self.assertNotEqual(signal.getsignal(signal.SIGINT), signal.SIG_IGN)

    def test_a_pool_fatal_or_keyboard_interrupt_in_the_step_is_never_swallowed(self):
        for planted_error, expected in ((PoolFatal('planted'), PoolFatal), (KeyboardInterrupt(), KeyboardInterrupt)):
            with self.subTest(expected.__name__):
                planted, record = Planted(raise_at={2: planted_error}), []
                pool = CountingWorkers(2, planted, placement=plan_of(2), record=record)
                with self.assertRaises(expected):
                    with pool:
                        pass
                self.assertEqual([entry.verdict for entry in record], [pl.VERIFIED, pl.NOT_REACHED])
                self.assertEqual(sorted(index for index, _ in pool.ended), [1, 2])

    def test_a_fault_of_the_program_takes_the_natural_ending(self):
        planted, record = Planted(raise_at={1: ValueError('planted program fault')}), []
        pool = CountingWorkers(2, planted, placement=plan_of(2), record=record)
        with self.assertRaises(ValueError):
            with pool:
                pass
        self.assertEqual(sorted(pool.ended), [(1, 0), (2, 0)], 'told to stop and proved gone, not forced')


class InTheJobs(InterruptsRestored, fx.JobCase):
    """4.2 and 4.3 in both jobs: the start lines, the log key, the same bytes, and the latch's endings."""

    def setUp(self):
        InterruptsRestored.setUp(self)
        fx.JobCase.setUp(self)
        self.place = self.tree(variants=('TOY_A_V1', 'TOY_B_V1'), name='placed')
        fx.with_workers(self.place, 2)
        self.backups = []

    def tearDown(self):
        fx.JobCase.tearDown(self)
        InterruptsRestored.tearDown(self)

    def backup(self, settings, why, moment):
        self.backups.append(why)
        return Path('(no backup)')

    def planted_run(self, planted, job='research', **options):
        """Run a job with the 3900X's plan for 2 workers and the planted calls. Returns (code, said)."""
        lock = self.place / 'records' / 'TREE.lock'
        with mock.patch.object(pl, 'plan_for', lambda calls, workers, spread, usable: (RYZEN, '', plan_of(2))), \
                mock.patch.object(work_pool.Workers, '_calls', lambda pool: planted):
            if job == 'research':
                code, said = fx.run_job(self.place, backup=self.backup, **options)
            else:
                said = []
                with fx.ImportPath(self.place):
                    code = report_job.run_reports(self.place, (fx.GAME,), report_job.Request(),
                                                  now=lambda: fx.FIXED_TIME, say=said.append)
        self.lock_after = lock.read_bytes() if lock.is_file() else None
        return code, said

    def log_lines(self) -> list:
        path = self.place / research_job.JOB_LOG
        return path.read_text(encoding='utf-8').splitlines() if path.is_file() else []

    def test_a_placed_job_says_its_lines_logs_them_and_writes_the_same_bytes(self):
        pristine = self.root / 'pristine'
        shutil.copytree(self.place, pristine)
        code, said = self.planted_run(Planted())
        self.assertEqual(code, 0)
        starts = [line for line in said if line.split(':')[0] in ('WORKERS', 'AVAILABLE', 'REQUESTED', 'APPLIED')]
        self.assertEqual([line.split(':')[0] for line in starts], ['WORKERS', 'AVAILABLE', 'REQUESTED', 'APPLIED'])
        self.assertIn('2 of 2 workers VERIFIED on their planned cores', starts[3])
        self.assertLess(said.index(starts[3]), min(index for index, line in enumerate(said)
                                                   if 'calculation time' in line), 'before the work')
        record = json.loads(self.log_lines()[-1])['workers_placement']
        self.assertTrue(record['complete'] and record['placed'])
        self.assertEqual([entry['verdict'] for entry in record['entries']], ['VERIFIED', 'VERIFIED'])
        placed_files = fx.files_under(self.place)
        shutil.rmtree(self.place)
        shutil.copytree(pristine, self.place)
        self.assertEqual(fx.run_job(self.place)[0], 0)                  # unplaced (not 64-bit Windows here)
        self.assertEqual(fx.files_under(self.place), placed_files, 'the same bytes placed and unplaced')

    def assert_unproved_ending(self, code, said, planted):
        self.assertEqual(code, tree_lock.EXIT_LOCK_KEPT)
        self.assertIsNotNone(self.lock_after, 'the lock is kept')
        self.assertIn(tree_lock.KEPT_MARK.encode('ascii'), self.lock_after)
        self.assertEqual(self.log_lines(), [], 'no job log line')
        self.assertEqual(self.backups, [], 'no backup')
        self.assertIn('THE TREE\'S LOCK IS KEPT', said[-1])
        self.assertIn('names process', said[-1])
        self.assertEqual(planted.suspect_calls, [])
        end_own_suspect(planted)

    def test_a_contradiction_in_the_research_job(self):
        planted = Planted(contradict=2)
        self.assert_unproved_ending(*self.planted_run(planted), planted)

    def test_a_contradiction_under_an_inherited_lock(self):
        lock = self.place / 'records' / 'TREE.lock'
        lock.parent.mkdir(parents=True, exist_ok=True)
        lock.write_bytes(b'install; started now; process 1; key 0123abcd\r\n')
        planted = Planted(contradict=1)
        code, said = self.planted_run(planted, under_lock='0123abcd')
        self.assert_unproved_ending(code, said, planted)

    def test_a_mark_that_cannot_be_written(self):
        planted = Planted(contradict=2)
        with mock.patch.object(tree_lock, 'append_kept_mark', lambda path: 'the mark could not be written (planted)'):
            code, said = self.planted_run(planted)
        self.assertEqual(code, tree_lock.EXIT_LOCK_KEPT)
        self.assertIsNotNone(self.lock_after, 'the own lock is kept without its mark')
        self.assertIn('but the mark could not be written', said[-1])
        end_own_suspect(planted)

    def test_a_second_interrupt_at_each_seam(self):
        original_force_end, original_run_locked = Workers._force_end, research_job.run_locked

        def interrupted_before(pool):
            raise KeyboardInterrupt                                 # at the entry of the clean-up, synthetic

        def interrupted_after(pool):
            signal.raise_signal(signal.SIGINT)                      # a real Ctrl+C: ignored after the latch
            try:
                original_force_end(pool)
            finally:
                raise KeyboardInterrupt                             # and a synthetic one that replaces the ending

        def interrupted_between(*arguments, **keywords):
            try:
                return original_run_locked(*arguments, **keywords)
            except WorkersNotGone:
                signal.raise_signal(signal.SIGINT)
                raise KeyboardInterrupt from None                   # between the pool and the lock's exit

        for name, patch in (('before the clean-up', mock.patch.object(Workers, '_force_end', interrupted_before)),
                            ('after the clean-up', mock.patch.object(Workers, '_force_end', interrupted_after)),
                            ('between the pool and the lock', mock.patch.object(research_job, 'run_locked',
                                                                                interrupted_between))):
            with self.subTest(name):
                lock = self.place / 'records' / 'TREE.lock'
                if lock.exists():
                    lock.unlink()
                self.backups.clear()
                planted = Planted(contradict=2)
                with patch:
                    code, said = self.planted_run(planted)
                self.assert_unproved_ending(code, said, planted)
                for process in multiprocessing.active_children():   # the other worker, left by the first case
                    process.terminate()
                    process.join(30)

    def test_a_ctrl_c_before_any_contradiction_is_an_ordinary_stop(self):
        code, said = self.planted_run(Planted(raise_at={1: 'SIGINT'}))
        self.assertEqual(code, research_job.EXIT_STOPPED_BY_OWNER)
        self.assertIsNone(self.lock_after, 'the lock is released')
        self.assertEqual(multiprocessing.active_children(), [])

    def test_a_start_that_fails_part_way(self):
        code, said = self.planted_run(Planted(raise_at={2: PoolFatal('planted failure at the start')}))
        self.assertEqual(code, research_job.EXIT_WORKERS_FAILED)
        self.assertTrue(any(line.startswith('APPLIED: 1 of 2 workers VERIFIED') and 'the start did not complete'
                            in line for line in said))
        record = json.loads(self.log_lines()[-1])['workers_placement']
        self.assertFalse(record['complete'])
        self.assertEqual([entry['verdict'] for entry in record['entries']], ['VERIFIED', 'NOT REACHED'])
        self.assertEqual(self.backups, [])

    def test_the_reports_job(self):
        self.assertEqual(fx.run_job(self.place)[0], 0)
        code, said = self.planted_run(Planted(), job='reports')
        self.assertEqual(code, report_job.EXIT_DONE)
        self.assertTrue(any(line.startswith('APPLIED: 2 of 2 workers VERIFIED') for line in said))
        original_force_end = Workers._force_end

        def interrupted_after(pool):
            try:
                original_force_end(pool)
            finally:
                raise KeyboardInterrupt                             # a synthetic Ctrl+C that replaces the ending
        for name, patch in (('plain', mock.patch.object(Workers, 'say', Workers.say)),
                            ('a second interrupt', mock.patch.object(Workers, '_force_end', interrupted_after))):
            with self.subTest(name):
                lock = self.place / 'records' / 'TREE.lock'
                if lock.exists():
                    lock.unlink()
                planted = Planted(contradict=1)
                with patch:
                    code, said = self.planted_run(planted, job='reports')
                self.assertEqual(code, tree_lock.EXIT_LOCK_KEPT)
                self.assertIn(tree_lock.KEPT_MARK.encode('ascii'), self.lock_after)
                self.assertIn('THE TREE\'S LOCK IS KEPT', said[-1])
                self.assertEqual(planted.suspect_calls, [])
                end_own_suspect(planted)

    def test_the_log_and_the_backup_check_the_latch(self):
        settings = research_job.enter_tree(self.place)
        job = research_job.Job(settings=settings, variants=(), rebuild=frozenset(), no_update=True, update=None,
                               backup=self.backup, now=lambda: fx.FIXED_TIME, say=lambda line: None,
                               unproved=tree_lock.Unproved())
        job.unproved.words = 'worker 1\'s process handle names process 9'
        research_job.write_job_log(job, (fx.GAME,), 'now', [], 'test')
        self.assertEqual(self.log_lines(), [])
        self.assertFalse(research_job.back_up_after_the_job(job, 'now'))
        self.assertEqual(self.backups, [])


@unittest.skipUnless(pl.windows64(), 'real placement needs 64-bit Windows (the qualification task runs it)')
class WindowsPlacement(unittest.TestCase):
    """On the owner's PC: real calls, real masks, every worker covered exactly once, before and after numerical
    work; and the pool's answers the same placed as in one process."""

    def test_every_worker_reads_its_own_planned_core(self):
        import tempfile
        calls = pl.WindowsCalls()
        layout, why = pl.read_layout(calls)
        count = min(4, pl.usable_count())
        made = pl.plan(layout, layout.process_mask if layout else 0, count, 'auto', True, pl.usable_count())
        if not made.placed:
            self.skipTest(f'this PC places nothing: {made.why}')
        record = []
        with tempfile.TemporaryDirectory() as folder:
            with Workers(count, placement=made, record=record) as workers:
                for numeric in (False, True):
                    tasks = [Task(HERE, 'barrier_mask', (folder, count, 60.0, numeric))] * count
                    seen = [reply.value for _, reply in workers.run(tasks, 'masks')]
                    pids = [pid for pid, _ in seen]
                    self.assertEqual(sorted(pids), sorted(entry.pid for entry in record), 'each worker once')
                    planned = {entry.pid: entry.planned for entry in record}
                    for pid, mask in seen:
                        self.assertEqual(mask, planned[pid], f'worker process {pid}')
        self.assertEqual([entry.verdict for entry in record], [pl.VERIFIED] * count)
        self.assertTrue(all(entry.mask_after == entry.planned for entry in record))

    def test_the_answers_are_the_same_placed(self):
        calls = pl.WindowsCalls()
        layout, _ = pl.read_layout(calls)
        for count in sorted({2, min(4, pl.usable_count()), min(8, pl.usable_count()), min(10, pl.usable_count())}):
            made = pl.plan(layout, layout.process_mask if layout else 0, count, 'auto', True, pl.usable_count())
            with Workers(count, placement=made) as workers:
                answers = [reply.value for _, reply in workers.run([Task(HERE, 'square', (n,)) for n in range(40)],
                                                                   'squares')]
            self.assertEqual(answers, [n * n for n in range(40)], count)


if __name__ == '__main__':
    if sys.platform == 'win32':
        multiprocessing.freeze_support()
    unittest.main()
