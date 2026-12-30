"""Tests of the placement step, the suspect ending and the latch with real worker processes (research/work_pool.py,
infrastructure/shared/tree_lock.py, research/research_job.py, reporting/report_job.py): worker spreading, RAT-154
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
    research.processor_layout, research.work_pool, infrastructure.shared.tree_lock, research.research_job,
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
from infrastructure.shared import settings as settings_module
from infrastructure.shared import tree_lock
from reporting import report_job
from research import processor_layout as pl
from research import research_job, work_pool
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


class Planted:
    """Stand-in Windows calls for the pool, bound to the pool whose workers it maps (bind): each worker's handle
    names its own process unless told otherwise. Every worker process it sees is kept in `seen`, so that a test
    ends only the processes it started itself.

    contradict: the worker number whose handle names another (made-up) process; its process object is then
    watched: every method called through it, and its `_popen` (behind `exitcode`, `is_alive`, `join`), is recorded
    in suspect_calls and does nothing. fail: call names that raise OSError, at the worker numbers given
    ({'process_id': {2}}). bend: {worker number: the mask its read-back gives}. raise_at: {worker number: an
    exception (or 'SIGINT' for a real Ctrl+C) raised in its process_id call}."""

    def __init__(self, contradict=None, fail=None, bend=None, raise_at=None):
        self.errors = (OSError,)
        self.contradict, self.fail, self.bend = contradict, fail or {}, bend or {}
        self.raise_at = raise_at or {}
        self.pool = None
        self.calls, self.masks_now, self.suspect_calls, self.seen, self.pids = [], {}, [], {}, {}
        self.suspect, self.suspect_popen = None, None

    def bind(self, pool):
        """Bind to the pool and keep every worker it has started so far (the pool asks for its calls once all have
        started), so that the test's own clean-up covers all of them even if an assertion fails first."""
        self.pool = pool
        for worker in pool.workers:
            if worker.started:
                self.seen.setdefault(worker.index, worker.process)
                self.pids.setdefault(worker.index, worker.process.pid)     # kept: the pool closes ended ones
        return self

    def number(self, handle):
        for worker in self.pool.workers:
            if worker.process.sentinel == handle:
                self.seen[worker.index] = worker.process
                return worker.index, worker.process
        raise AssertionError(f'no worker of this pool has the handle {handle}')

    def _check(self, name, number):
        if number in self.fail.get(name, ()):
            raise OSError(5, f'{name} failed (planted)')

    def process_id(self, handle):
        number, process = self.number(handle)
        self.calls.append(('process_id', number, [worker.state for worker in self.pool.workers],
                           getattr(self.pool, 'sends', None)))
        planted = self.raise_at.get(number)
        if planted == 'SIGINT':
            signal.raise_signal(signal.SIGINT)
        elif planted is not None:
            raise planted
        self._check('process_id', number)
        if number == self.contradict:
            real_pid = process.pid
            self.watch(process)
            return real_pid + 1_000_000
        return process.pid

    def watch(self, process):
        """Record (and do nothing for) every call made through the suspect's process object from now on."""
        self.suspect, self.suspect_popen = process, process._popen
        for name in SUSPECT_CALLS:
            setattr(process, name, self.recorder(name))
        process._popen = Watched(self.suspect_calls, process.pid)

    def unwatch(self):
        """Give the suspect's process object back its own methods and _popen (the test's own clean-up)."""
        if self.suspect is not None:
            for name in SUSPECT_CALLS:
                self.suspect.__dict__.pop(name, None)
            self.suspect._popen = self.suspect_popen

    def recorder(self, name):
        def record(*arguments, **keywords):
            self.suspect_calls.append(name)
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


class Watched:
    """Stands for a suspect's Popen: any attribute read through it (poll for exitcode and is_alive, wait for join,
    terminate, kill, close) is recorded and does nothing."""

    def __init__(self, calls, pid):
        self._calls = calls
        self.pid = pid                      # the number recorded at its start: reading it touches no handle

    def __getattr__(self, name):
        self._calls.append(f'_popen.{name}')
        return lambda *arguments, **keywords: None


class CountingWorkers(Workers):
    """Workers whose Windows calls are planted and whose messages are counted."""

    def __init__(self, count, planted, **options):
        super().__init__(count, **options)
        self.planted = planted.bind(self)
        self.sends = 0

    def _calls(self):
        return self.planted.bind(self)

    def _send(self, worker, message, what, data=None):
        self.sends += 1
        return super()._send(worker, message, what, data)


def plan_of(workers: int) -> pl.Plan:
    return pl.plan(RYZEN, ALL24, workers, 'auto', True, 24)


def end_own(planted: Planted, limit: float = 10.0) -> dict:
    """The test ends the worker processes it started itself (those the planted calls saw), after its assertions:
    the suspect is given back its own methods first and joined; a process still alive after the limit is ended
    through the test's own handle (never on a contradicted route's evidence). Returns {worker number: exit code}."""
    planted.unwatch()
    codes = {}
    for number, process in planted.seen.items():
        try:
            process.join(limit)
        except ValueError:                  # closed by the pool, which proved it gone: nothing to do
            continue
        if process.exitcode is None:
            process.terminate()
            process.join(limit)
        codes[number] = process.exitcode
    return codes


class InterruptsRestored(unittest.TestCase):
    """Every test here leaves Ctrl+C as it found it (a contradiction leaves it ignored in the process)."""

    def setUp(self):
        self._handler = signal.getsignal(signal.SIGINT)
        self.planted_calls = []

    def tearDown(self):
        signal.signal(signal.SIGINT, self._handler)
        for planted in self.planted_calls:                          # only the processes this test started
            end_own(planted)

    def planted(self, **options) -> Planted:
        made = Planted(**options)
        self.planted_calls.append(made)
        return made


class ThePoolStep(InterruptsRestored):
    """4.2: once per worker, after every greeting, before any message; verdicts; the narrow ending."""

    def test_placed_once_each_after_the_greetings_and_before_any_message(self):
        planted, record = self.planted(), []
        with CountingWorkers(2, planted, placement=plan_of(2), record=record) as workers:
            sends_at_placement = [call[3] for call in planted.calls if call[0] == 'process_id']
            pids = [worker.process.pid for worker in workers.workers]
            answers = [reply.value for _, reply in workers.run([Task(HERE, 'square', (n,)) for n in range(6)],
                                                               'squares')]
        self.assertEqual(answers, [n * n for n in range(6)])
        states = [call[2] for call in planted.calls if call[0] == 'process_id']
        self.assertEqual(states, [['idle', 'idle'], ['idle', 'idle']], 'every worker had greeted')
        self.assertEqual(sends_at_placement, [0, 0], 'nothing was sent before placement')
        self.assertEqual([call for call in planted.calls if call[0] == 'set_mask'],
                         [('set_mask', 1, 0x3), ('set_mask', 2, 0x3000)])
        self.assertEqual([entry.verdict for entry in record], [pl.VERIFIED, pl.VERIFIED])
        self.assertEqual([entry.pid for entry in record], pids)
        self.assertEqual(sorted(code for _, code in workers.ended), [0, 0])

    def test_the_record_holds_every_planned_worker_before_the_start(self):
        record = []
        Workers(2, placement=plan_of(2), record=record)               # made, not entered: nothing started
        self.assertEqual([(entry.worker, entry.pid, entry.planned, entry.verdict) for entry in record],
                         [(1, None, 0x3, pl.NOT_REACHED), (2, None, 0x3000, pl.NOT_REACHED)])
        record = []
        Workers(1, placement=plan_of(1), record=record)
        self.assertEqual(record, [], 'one worker: no worker process, no entry')

    def test_a_greeting_that_fails_leaves_the_started_pids_and_not_reached(self):
        record = []
        pool = Workers(2, placement=plan_of(2), record=record, _target=work_pool._worker_main)
        with mock.patch.object(Workers, '_settle_all', side_effect=PoolFatal('planted: no greeting')):
            with self.assertRaises(PoolFatal):
                with pool:
                    pass
        self.assertTrue(all(entry.pid is not None for entry in record), 'both had started')
        self.assertEqual([entry.verdict for entry in record], [pl.NOT_REACHED, pl.NOT_REACHED])
        self.assertEqual(sorted(index for index, _ in pool.ended), [1, 2])

    def test_the_verdicts_and_unchanged_answers(self):
        planted, record = self.planted(fail={'set_mask': {1}}, bend={2: 0xF}), []
        with CountingWorkers(2, planted, placement=plan_of(2), record=record) as workers:
            answers = [reply.value for _, reply in workers.run([Task(HERE, 'square', (n,)) for n in range(6)],
                                                               'squares')]
        self.assertEqual(answers, [n * n for n in range(6)])
        self.assertEqual([(entry.verdict, entry.set_outcome) for entry in record],
                         [(pl.NOT_PLACED, 'refused'), (pl.UNVERIFIED, 'accepted')])

    def test_a_handle_id_that_cannot_be_read_is_not_placed(self):
        planted, record = self.planted(fail={'process_id': {1}}), []
        with CountingWorkers(2, planted, placement=plan_of(2), record=record):
            pass
        self.assertEqual([entry.verdict for entry in record], [pl.NOT_PLACED, pl.VERIFIED])
        self.assertIn('could not be read', record[0].why)

    def test_no_plan_and_an_unplaced_plan(self):
        planted, record = self.planted(), []
        with CountingWorkers(2, planted, record=record):
            pass
        self.assertEqual((planted.calls, record), ([], []))
        with CountingWorkers(2, planted, placement=pl.plan(RYZEN, ALL24, 2, 'off', True, 24), record=record):
            pass
        self.assertEqual(planted.calls, [])
        self.assertEqual([entry.verdict for entry in record], [pl.NOT_PLACED, pl.NOT_PLACED])
        self.assertIn('as planned: spread = off', record[0].why)

    def contradiction(self, force_end=None, **planted_options) -> tuple:
        """A pool of two whose worker 2's handle names another process. force_end: a planted replacement of
        Workers._force_end (or None). Returns (planted, record, latched, pool, words, said)."""
        planted, record, latched, said = self.planted(contradict=2, **planted_options), [], [], []
        pool = CountingWorkers(2, planted, placement=plan_of(2), record=record, on_unproved=latched.append,
                               say=said.append)
        patch = mock.patch.object(Workers, '_force_end', force_end) if force_end else mock.patch.object(
            Workers, 'say', Workers.say)
        with patch:
            with self.assertRaises(WorkersNotGone) as raised:
                with pool:
                    self.fail('the block must not be entered')
        return planted, record, latched, pool, str(raised.exception), said

    def assert_suspect_route(self, planted, latched, pool, words):
        self.assertEqual(planted.suspect_calls, [], 'nothing was called or read through the suspect\'s handle')
        self.assertEqual([call for call in planted.calls if call[0] == 'set_mask'], [('set_mask', 1, 0x3)])
        self.assertEqual(pool.sends, 0, 'nothing was sent to any worker')
        self.assertEqual(len(latched), 1)
        self.assertIn('names process', latched[0])
        self.assertIn('worker 2', words)
        self.assertEqual([index for index, _ in pool.ended], [1], 'the other worker was ended and proved gone')
        self.assertTrue(planted.seen[2] is pool.workers[0].process and pool.workers[0].pipe.closed,
                        'the suspect stays unproved, and the parent\'s own end of its pipe is closed')
        self.assertEqual(signal.getsignal(signal.SIGINT), signal.SIG_IGN, 'Ctrl+C stays off after it')
        self.assertEqual(end_own(planted)[2], work_pool.EXIT_PIPE_CLOSED, 'the suspect ended by itself')

    def test_a_contradicted_handle(self):
        planted, record, latched, pool, words, _ = self.contradiction()
        self.assertEqual([entry.verdict for entry in record], [pl.VERIFIED, pl.NOT_PLACED])
        self.assert_suspect_route(planted, latched, pool, words)

    def test_a_contradicted_handle_with_a_ctrl_c_during_its_step(self):
        planted, _, latched, pool, words, _ = self.contradiction(raise_at={2: 'SIGINT'})
        self.assert_suspect_route(planted, latched, pool, words)

    def test_a_real_ctrl_c_at_the_entry_of_the_actual_clean_up(self):
        original = Workers._force_end

        def at_entry(pool):
            signal.raise_signal(signal.SIGINT)                      # a real Ctrl+C, at the clean-up's entry
            return original(pool)
        planted, _, latched, pool, words, _ = self.contradiction(force_end=at_entry)
        self.assert_suspect_route(planted, latched, pool, words)

    def test_a_latch_that_fails_is_said_and_the_ending_stands(self):
        planted, record, said = self.planted(contradict=1), [], []

        def failing(words):
            raise OSError(28, 'no space left (planted)')
        with self.assertRaises(WorkersNotGone):
            with CountingWorkers(2, planted, placement=plan_of(2), record=record, on_unproved=failing,
                                 say=said.append):
                pass
        self.assertTrue(any('Keeping the tree\'s lock for a contradicted worker handle failed' in line
                            for line in said))
        self.assertEqual(planted.suspect_calls, [])

    def test_a_ctrl_c_during_an_ordinary_placement(self):
        planted, record = self.planted(raise_at={1: 'SIGINT'}), []
        pool = CountingWorkers(2, planted, placement=plan_of(2), record=record)
        with self.assertRaises(KeyboardInterrupt):
            with pool:
                pass
        self.assertEqual(sorted(index for index, _ in pool.ended), [1, 2], 'every worker proved gone')
        self.assertNotEqual(signal.getsignal(signal.SIGINT), signal.SIG_IGN)

    def test_a_pool_fatal_or_keyboard_interrupt_in_the_step_is_never_swallowed(self):
        for planted_error, expected in ((PoolFatal('planted'), PoolFatal), (KeyboardInterrupt(), KeyboardInterrupt)):
            with self.subTest(expected.__name__):
                planted, record = self.planted(raise_at={2: planted_error}), []
                pool = CountingWorkers(2, planted, placement=plan_of(2), record=record)
                with self.assertRaises(expected):
                    with pool:
                        pass
                self.assertEqual([entry.verdict for entry in record], [pl.VERIFIED, pl.NOT_REACHED])
                self.assertEqual(sorted(index for index, _ in pool.ended), [1, 2])

    def test_a_fault_of_the_program_takes_the_natural_ending(self):
        planted, record = self.planted(raise_at={1: ValueError('planted program fault')}), []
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
        InterruptsRestored.tearDown(self)
        fx.JobCase.tearDown(self)

    def backup(self, settings, why, moment, selection):
        self.backups.append(why)
        return Path('(no backup)')

    @property
    def lock(self) -> Path:
        return self.place / 'records' / 'TREE.lock'

    def planted_run(self, planted, job='research', say=None, **options):
        """Run a job with the 3900X's plan for 2 workers and the planted calls. Returns (code, said)."""
        said = [] if say is None else say
        original_send = Workers._send

        def counting_send(pool, *arguments, **keywords):
            pool.sends = getattr(pool, 'sends', 0) + 1
            return original_send(pool, *arguments, **keywords)
        with mock.patch.object(pl, 'plan_for', lambda calls, workers, spread, usable: (RYZEN, '', plan_of(2))), \
                mock.patch.object(work_pool.Workers, '_calls', lambda pool: planted.bind(pool)), \
                mock.patch.object(Workers, '_send', counting_send):
            with fx.ImportPath(self.place):
                if job == 'research':
                    code = research_job.run(self.place, (fx.GAME,), now=lambda: fx.FIXED_TIME, say=said.append,
                                            **{'no_update': True, 'update': fx.never_the_real_updater,
                                               'backup': self.backup, **options})
                else:
                    code = report_job.run_reports(self.place, (fx.GAME,), report_job.Request(),
                                                  now=lambda: fx.FIXED_TIME, say=said.append)
        self.lock_after = self.lock.read_bytes() if self.lock.is_file() else None
        return code, said

    def log_bytes(self) -> bytes:
        path = self.place / research_job.JOB_LOG
        return path.read_bytes() if path.is_file() else b''

    def test_a_placed_job_says_its_lines_first_logs_them_and_writes_the_same_bytes(self):
        pristine = self.root / 'pristine'
        shutil.copytree(self.place, pristine)
        said, original_send, original_flush = [], Workers._send, pl.flush_output

        def marking_send(pool, *arguments, **keywords):
            if '<<first message>>' not in said:
                said.append('<<first message>>')
            return original_send(pool, *arguments, **keywords)

        def marking_flush():
            said.append('<<flush>>')
            original_flush()
        with mock.patch.object(Workers, '_send', marking_send), mock.patch.object(pl, 'flush_output', marking_flush):
            code, said = self.planted_run(self.planted(), say=said)
        self.assertEqual(code, 0)
        heads = [line.split(':')[0] for line in said if line.split(':')[0] in ('WORKERS', 'AVAILABLE', 'REQUESTED',
                                                                               'APPLIED')]
        self.assertEqual(heads, ['WORKERS', 'AVAILABLE', 'REQUESTED', 'APPLIED'])
        applied = next(index for index, line in enumerate(said) if line.startswith('APPLIED: '))
        self.assertIn('2 of 2 workers VERIFIED on their planned cores', said[applied])
        self.assertEqual(said[applied + 1], '<<flush>>', 'flushed at once')
        self.assertLess(applied, said.index('<<first message>>'), 'before the first task or shared value')
        record = json.loads(self.log_bytes().decode('utf-8').splitlines()[-1])['workers_placement']
        self.assertTrue(record['complete'] and record['placed'])
        self.assertEqual([entry['verdict'] for entry in record['entries']], ['VERIFIED', 'VERIFIED'])
        placed_files = fx.files_under(self.place)
        shutil.rmtree(self.place)
        shutil.copytree(pristine, self.place)
        fx.with_spread(self.place, 'off')                               # the reference: explicitly unplaced
        code, said = fx.run_job(self.place)
        self.assertEqual(code, 0)
        fx.assert_applied(self, said, 2, spread='off')
        self.assertEqual(fx.files_under(self.place), placed_files, 'the same bytes placed and unplaced')

    def test_the_count_is_read_once(self):
        reads = []
        original = settings_module.TreeSettings.worker_count

        def counted(tree_settings):
            reads.append(1)
            return original.fget(tree_settings)
        with mock.patch.object(settings_module.TreeSettings, 'worker_count', property(counted)):
            self.assertEqual(self.planted_run(self.planted())[0], 0)
            self.assertEqual(len(reads), 1, 'the research job')
            reads.clear()
            self.assertEqual(self.planted_run(self.planted(), job='reports')[0], report_job.EXIT_DONE)
            self.assertEqual(len(reads), 1, 'the reports')

    def test_a_bad_spread_word_is_refused_before_anything_is_written(self):
        fx.with_spread(self.place, 'core')
        before = fx.files_under(self.place, folder='.')
        for job in ('research', 'reports'):
            with self.subTest(job):
                code, said = self.planted_run(self.planted(), job=job)
                self.assertEqual(code, 2)
                self.assertIn('[environment] spread: "core" is not one of auto or off', '\n'.join(said))
                self.assertIsNone(self.lock_after)
                self.assertEqual(fx.files_under(self.place, folder='.'), before, 'nothing was written')

    def assert_startup_applied(self, said, planted, suspect=2):
        """R46-B01: an incomplete start's APPLIED lines, said from the record: the partial verdicts and the exact
        started process IDs (the test's own workers), and the suspect's own recorded ID, never the number its handle
        named."""
        pids = [planted.pids[number] for number in sorted(planted.pids)]
        applied = [line for line in said if line.startswith('APPLIED: ')]
        named = (f'APPLIED: worker {suspect} (process {planted.pids[suspect]}): NOT PLACED: its process handle '
                 f'names another process')
        if suspect == 2:                                    # worker 1 was placed before the contradiction
            head, rest = '1 of 2 workers VERIFIED (1 NOT PLACED, 1 VERIFIED', [named]
        else:                                               # worker 2 was never reached
            head, rest = '0 of 2 workers VERIFIED (1 NOT PLACED, 1 NOT REACHED', [
                named, f'APPLIED: worker 2 (process {planted.pids[2]}): NOT REACHED']
        self.assertEqual(len(applied), 1 + len(rest), said)
        self.assertIn(f'{head}; 2 started: processes {" ".join(str(pid) for pid in pids)})', applied[0])
        self.assertIn('the start did not complete', applied[0])
        self.assertEqual(applied[1:], rest)
        self.assertNotIn(str(planted.pids[suspect] + 1_000_000), ' '.join(applied))
        self.assertLess(said.index(applied[-1]), len(said) - 1, 'said before the ending')

    def assert_unproved_ending(self, code, said, planted, log_before=b'', marked=True, suspect=2):
        self.assertEqual(code, tree_lock.EXIT_LOCK_KEPT)
        self.assertIsNotNone(self.lock_after, 'the lock is kept')
        self.assertEqual(tree_lock.KEPT_MARK.encode('ascii') in self.lock_after, marked)
        self.assertEqual(self.log_bytes(), log_before, 'no job log line; the earlier lines unchanged')
        self.assertEqual(self.backups, [], 'no backup')
        self.assertIn('THE TREE\'S LOCK IS KEPT', said[-1])
        self.assertIn('names process', said[-1])
        self.assertEqual(planted.suspect_calls, [], 'nothing called or read through the suspect\'s handle')
        self.assertEqual(getattr(planted.pool, 'sends', 0), 0, 'no task or shared value sent')
        self.assert_startup_applied(said, planted, suspect)

    def assert_cleaned_up(self, planted):
        self.assertEqual([index for index, _ in planted.pool.ended], [1], 'the other worker proved gone')
        self.assertTrue(planted.pool.workers[0].pipe.closed)
        self.assertEqual(end_own(planted)[2], work_pool.EXIT_PIPE_CLOSED, 'the suspect ended by itself')

    def test_a_contradiction_in_the_research_job(self):
        fx.with_spread(self.place, 'off')
        self.assertEqual(fx.run_job(self.place)[0], 0)                  # a line already in the job log
        before = self.log_bytes()
        self.assertTrue(before)
        planted = self.planted(contradict=2)
        self.assert_unproved_ending(*self.planted_run(planted), planted, log_before=before)
        self.assert_cleaned_up(planted)

    def make_inherited_lock(self):
        self.lock.parent.mkdir(parents=True, exist_ok=True)
        self.lock.write_bytes(b'install; started now; process 1; key 0123abcd\r\n')

    def test_a_contradiction_under_an_inherited_lock(self):
        original = Workers._force_end

        def at_entry(pool):
            signal.raise_signal(signal.SIGINT)
            return original(pool)

        def after_it(pool):
            try:
                original(pool)
            finally:
                signal.raise_signal(signal.SIGINT)                  # real, after the clean-up restored its handler
                raise KeyboardInterrupt                             # and a synthetic one that replaces the ending
        for name, patch in (('plain', mock.patch.object(Workers, 'say', Workers.say)),
                            ('a real Ctrl+C at the clean-up\'s entry', mock.patch.object(Workers, '_force_end',
                                                                                          at_entry)),
                            ('after the clean-up', mock.patch.object(Workers, '_force_end', after_it))):
            with self.subTest(name):
                self.make_inherited_lock()
                planted = self.planted(contradict=1)
                with patch:
                    code, said = self.planted_run(planted, under_lock='0123abcd')
                self.assert_unproved_ending(code, said, planted, suspect=1)
                self.assertEqual([index for index, _ in planted.pool.ended], [2])
                self.assertTrue(planted.pool.workers[0].pipe.closed, 'the suspect\'s own pipe end closed')
                self.assertEqual(end_own(planted)[1], work_pool.EXIT_PIPE_CLOSED)
                self.lock.unlink()

    def test_a_mark_that_cannot_be_written(self):
        """Own lock: kept without its mark. Inherited lock: left without its mark, and the job ends with exit 5,
        on which the installing command keeps its own lock (proved by test_research_install's
        ASharedHelper.test_a_job_that_kept_its_lock_leaves_the_installs_lock_on_that_tree, whose planted job
        returns EXIT_LOCK_KEPT and writes no mark)."""
        for inherited in (False, True):
            with self.subTest(inherited=inherited):
                if inherited:
                    self.make_inherited_lock()
                planted = self.planted(contradict=2)
                with mock.patch.object(tree_lock, 'append_kept_mark',
                                       lambda path: 'the mark could not be written (planted)'):
                    code, said = self.planted_run(planted, **({'under_lock': '0123abcd'} if inherited else {}))
                self.assert_unproved_ending(code, said, planted, marked=False)
                self.assertIn('but the mark could not be written', said[-1])
                self.assert_cleaned_up(planted)
                self.lock.unlink()

    def test_a_second_interrupt_at_each_real_seam(self):
        original_force_end, original_run_locked = Workers._force_end, research_job.run_locked

        def at_entry(pool):
            signal.raise_signal(signal.SIGINT)                      # real: ignored after the latch
            return original_force_end(pool)

        def after_it(pool):
            try:
                original_force_end(pool)
            finally:
                signal.raise_signal(signal.SIGINT)                  # real, after the clean-up restored its handler
                raise KeyboardInterrupt                             # and a synthetic one that replaces the ending

        def between(*arguments, **keywords):
            try:
                return original_run_locked(*arguments, **keywords)
            except WorkersNotGone:
                signal.raise_signal(signal.SIGINT)
                raise KeyboardInterrupt from None                   # between the pool and the lock's exit
        for name, patch in (('at the clean-up\'s entry', mock.patch.object(Workers, '_force_end', at_entry)),
                            ('after the clean-up', mock.patch.object(Workers, '_force_end', after_it)),
                            ('between the pool and the lock', mock.patch.object(research_job, 'run_locked',
                                                                                between))):
            with self.subTest(name):
                if self.lock.exists():
                    self.lock.unlink()
                self.backups.clear()
                planted = self.planted(contradict=2)
                with patch:
                    code, said = self.planted_run(planted)
                self.assert_unproved_ending(code, said, planted)
                self.assert_cleaned_up(planted)

    def test_an_artificial_interruption_before_the_clean_up(self):
        """Not an OS Ctrl+C (none can arrive: it is ignored from the contradiction on). An exception planted in
        place of the whole clean-up shows only that the latch still holds the lock and gives exit 5; it proves
        nothing about the clean-up, which did not run. The test then ends its own workers itself."""
        def instead(pool):
            raise KeyboardInterrupt
        planted = self.planted(contradict=2)
        with mock.patch.object(Workers, '_force_end', instead):
            code, said = self.planted_run(planted)
        self.assert_unproved_ending(code, said, planted)

    def test_a_diagnostic_that_cannot_be_said_does_not_divert_exit_5(self):
        """The incomplete start's APPLIED lines are a diagnostic: an output that fails (an error, or an interruption
        while they are said) never changes an exit 5, after a contradiction or after an ordinary worker that could
        not be proved gone."""
        cases = (('a contradiction, the output broken', OSError(32, 'the output pipe broke (planted)'),
                  {'contradict': 2}),
                 ('a worker not proved gone, interrupted while said', KeyboardInterrupt(),
                  {'raise_at': {2: WorkersNotGone('planted: not proved gone')}}))
        for name, failure, options in cases:
            with self.subTest(name):
                if self.lock.exists():
                    self.lock.unlink()

                def broken(line):
                    if line.startswith('APPLIED: '):
                        raise failure
                planted = self.planted(**options)
                with mock.patch.object(pl, 'plan_for',
                                       lambda calls, workers, spread, usable: (RYZEN, '', plan_of(2))), \
                        mock.patch.object(work_pool.Workers, '_calls', lambda pool: planted.bind(pool)):
                    with fx.ImportPath(self.place):
                        code = research_job.run(self.place, (fx.GAME,), now=lambda: fx.FIXED_TIME, say=broken,
                                                no_update=True, update=fx.never_the_real_updater,
                                                backup=self.backup)
                self.assertEqual(code, tree_lock.EXIT_LOCK_KEPT)
                self.assertTrue(self.lock.is_file(), 'the lock is kept')
                self.assertEqual((self.log_bytes(), self.backups), (b'', []))
                self.assertEqual(planted.suspect_calls, [])

    def test_a_ctrl_c_before_any_contradiction_is_an_ordinary_stop(self):
        planted = self.planted(raise_at={1: 'SIGINT'})
        code, said = self.planted_run(planted)
        self.assertEqual(code, research_job.EXIT_STOPPED_BY_OWNER)
        self.assertIsNone(self.lock_after, 'the lock is released')
        applied = [line for line in said if line.startswith('APPLIED: ')]
        self.assertTrue(applied and 'the start did not complete' in applied[0], 'the stop says what was recorded')
        self.assertEqual(sorted(index for index, _ in planted.pool.ended), [1, 2])

    def test_a_start_that_fails_part_way(self):
        code, said = self.planted_run(self.planted(raise_at={2: PoolFatal('planted failure at the start')}))
        self.assertEqual(code, research_job.EXIT_WORKERS_FAILED)
        self.assertTrue(any(line.startswith('APPLIED: 1 of 2 workers VERIFIED') and 'the start did not complete'
                            in line and '2 started: processes' in line for line in said))
        record = json.loads(self.log_bytes().decode('utf-8').splitlines()[-1])['workers_placement']
        self.assertFalse(record['complete'])
        self.assertEqual([entry['verdict'] for entry in record['entries']], ['VERIFIED', 'NOT REACHED'])
        self.assertTrue(all(entry['pid'] for entry in record['entries']))
        self.assertEqual(self.backups, [])

    def test_a_start_that_fails_with_a_broken_output_keeps_its_exit_and_log(self):
        def broken(line):
            if line.startswith('APPLIED: '):
                raise OSError(32, 'the output pipe broke (planted)')
        planted = self.planted(raise_at={2: PoolFatal('planted failure at the start')})
        with mock.patch.object(pl, 'plan_for', lambda calls, workers, spread, usable: (RYZEN, '', plan_of(2))), \
                mock.patch.object(work_pool.Workers, '_calls', lambda pool: planted.bind(pool)):
            with fx.ImportPath(self.place):
                code = research_job.run(self.place, (fx.GAME,), now=lambda: fx.FIXED_TIME, say=broken,
                                        no_update=True, update=fx.never_the_real_updater, backup=self.backup)
        self.assertEqual(code, research_job.EXIT_WORKERS_FAILED)
        record = json.loads(self.log_bytes().decode('utf-8').splitlines()[-1])['workers_placement']
        self.assertFalse(record['complete'])
        self.assertIn('the start did not complete', record['applied'][0])

    def test_the_reports_job(self):
        self.assertEqual(fx.run_job(self.place)[0], 0)
        log_before = self.log_bytes()
        code, said = self.planted_run(self.planted(), job='reports')
        self.assertEqual(code, report_job.EXIT_DONE)
        self.assertTrue(any(line.startswith('APPLIED: 2 of 2 workers VERIFIED') for line in said))
        original_force_end = Workers._force_end

        def at_entry(pool):
            signal.raise_signal(signal.SIGINT)
            return original_force_end(pool)

        def after_it(pool):
            try:
                original_force_end(pool)
            finally:
                signal.raise_signal(signal.SIGINT)                  # real, after the clean-up restored its handler
                raise KeyboardInterrupt
        for name, patch in (('plain', mock.patch.object(Workers, 'say', Workers.say)),
                            ('a real Ctrl+C at the clean-up\'s entry', mock.patch.object(Workers, '_force_end',
                                                                                          at_entry)),
                            ('after the clean-up', mock.patch.object(Workers, '_force_end', after_it))):
            with self.subTest(name):
                if self.lock.exists():
                    self.lock.unlink()
                planted = self.planted(contradict=1)
                with patch:
                    code, said = self.planted_run(planted, job='reports')
                self.assertEqual(code, tree_lock.EXIT_LOCK_KEPT)
                self.assertIn(tree_lock.KEPT_MARK.encode('ascii'), self.lock_after)
                self.assertIn('THE TREE\'S LOCK IS KEPT', said[-1])
                self.assertEqual(planted.suspect_calls, [])
                self.assertEqual(getattr(planted.pool, 'sends', 0), 0, 'no task or shared value sent')
                self.assertEqual(self.log_bytes(), log_before, 'the reports write no job log')
                self.assertEqual([index for index, _ in planted.pool.ended], [2])
                self.assertTrue(planted.pool.workers[0].pipe.closed, 'the suspect\'s own pipe end closed')
                self.assert_startup_applied(said, planted, suspect=1)
                self.assertEqual(end_own(planted)[1], work_pool.EXIT_PIPE_CLOSED)

    def test_the_log_and_the_backup_check_the_latch(self):
        tree_settings = research_job.enter_tree(self.place)
        job = research_job.Job(settings=tree_settings, variants=(), rebuild=frozenset(), no_update=True, update=None,
                               backup=self.backup, now=lambda: fx.FIXED_TIME, say=lambda line: None,
                               unproved=tree_lock.Unproved())
        job.unproved.words = 'worker 1\'s process handle names process 9'
        research_job.write_job_log(job, (fx.GAME,), 'now', [], 'test')
        self.assertEqual(self.log_bytes(), b'')
        self.assertFalse(research_job.back_up_after_the_job(job, 'now'))
        self.assertEqual(self.backups, [])


@unittest.skipUnless(pl.windows64(), 'real placement needs 64-bit Windows (the qualification task runs it)')
class WindowsPlacement(unittest.TestCase):
    """On the owner's PC: real calls, real masks, every worker covered exactly once, before and after numerical
    work; and the pool's answers the same placed as in one process."""

    def test_every_worker_reads_its_own_planned_core(self):
        """At 4 and 10 workers (where this PC allows), every worker's process ID exactly once, twice: a barrier task
        reads each worker's own mask from inside, then again after numerical work."""
        import tempfile
        layout, _ = pl.read_layout(pl.WindowsCalls())
        for count in (4, 10):
            with self.subTest(workers=count):
                if count > pl.usable_count():
                    self.skipTest(f'only {pl.usable_count()} usable processors: {count} workers not covered')
                made = pl.plan(layout, layout.process_mask if layout else 0, count, 'auto', True, pl.usable_count())
                if not made.placed:
                    self.skipTest(f'this PC places nothing: {made.why}')
                record = []
                with tempfile.TemporaryDirectory() as folder:
                    with Workers(count, placement=made, record=record) as workers:
                        for numeric in (False, True):
                            tasks = [Task(HERE, 'barrier_mask', (folder, count, 120.0, numeric))] * count
                            seen = [reply.value for _, reply in workers.run(tasks, 'masks')]
                            self.assertEqual(sorted(pid for pid, _ in seen), sorted(entry.pid for entry in record),
                                             'each worker exactly once')
                            planned = {entry.pid: entry.planned for entry in record}
                            for pid, mask in seen:
                                self.assertEqual(mask, planned[pid], f'worker process {pid}')
                self.assertEqual([entry.verdict for entry in record], [pl.VERIFIED] * count)
                self.assertTrue(all(entry.mask_after == entry.planned for entry in record))

    def test_a_small_pool_regression_placed(self):
        """A small regression of the pool itself, placed (the science and reports equality at 8 and 10 placed is in
        test_research_job_workers and test_research_report_workers)."""
        layout, _ = pl.read_layout(pl.WindowsCalls())
        for count in sorted({2, min(4, pl.usable_count()), min(8, pl.usable_count()), min(10, pl.usable_count())}):
            made = pl.plan(layout, layout.process_mask if layout else 0, count, 'auto', True, pl.usable_count())
            record = []
            with Workers(count, placement=made, record=record) as workers:
                answers = [reply.value for _, reply in workers.run([Task(HERE, 'square', (n,)) for n in range(40)],
                                                                   'squares')]
            self.assertEqual(answers, [n * n for n in range(40)], count)
            if made.placed:
                self.assertEqual([entry.verdict for entry in record], [pl.VERIFIED] * count)


if __name__ == '__main__':
    if sys.platform == 'win32':
        multiprocessing.freeze_support()
    unittest.main()
