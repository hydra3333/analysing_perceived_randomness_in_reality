"""Tests of the job's own worker processes (research/work_pool.py) and the optional workers setting: slice S1 of
the multiprocessing design (doc/Predictive_Randomness_Multiprocessing_Design_v0_3.md, RAT-140; the amended hard
rule, RAT-141).

The task functions below are imported by name in the workers, so they live at the top of this module. Nothing here
reads a results file or a tree's data.
"""
from __future__ import annotations

import hashlib
import os
import signal
import sys
import tempfile
import time
import unittest
from pathlib import Path

from research import settings, work_pool
from research.work_pool import PoolFatal, Task, Workers

HERE = 'test_research_work_pool'


def square(n):
    return n * n


def slow_square(n, seconds):
    time.sleep(seconds)
    return n * n


def fail_on(n, bad):
    if n == bad:
        raise ValueError(f'planted failure at {n}')
    return n


def big(n, size):
    return bytes([n % 256]) * size


def length_of(data):
    return len(data)


def die():
    os._exit(7)


def read_shared(key):
    return work_pool.shared(key)


def pid():
    return os.getpid()


def slow_pid(seconds):
    time.sleep(seconds)
    return os.getpid()


def die_after(seconds):
    time.sleep(seconds)
    os._exit(7)


def unpicklable():
    return lambda: None


def _hello(pipe):
    pipe.send(('hello', os.getpid(), work_pool._research_folder()))


def worker_bad_hello(pipe):
    pipe.send(('hello', 'not a number'))
    pipe.recv()


def worker_ends_after_hello(pipe):
    _hello(pipe)


def worker_ends_after_first_reply(pipe):
    _hello(pipe)
    message = pipe.recv()
    pipe.send(('reply', message[1], work_pool._call(message[2])))


def worker_wrong_number(pipe):
    _hello(pipe)
    message = pipe.recv()
    pipe.send(('reply', message[1] + 1, work_pool.Reply(True, 1)))
    pipe.recv()


def worker_malformed_reply(pipe):
    _hello(pipe)
    pipe.recv()
    pipe.send(('reply',))
    pipe.recv()


def worker_bad_reply_shape(pipe):
    _hello(pipe)
    message = pipe.recv()
    pipe.send(('reply', message[1], 'not a Reply'))
    pipe.recv()


def worker_wrong_ack(pipe):
    _hello(pipe)
    message = pipe.recv()
    pipe.send(('shared', 'another key'))
    pipe.recv()


def worker_bad_exit_on_stop(pipe):
    _hello(pipe)
    while True:
        message = pipe.recv()
        if message[0] == 'stop':
            pipe.send(('stopping',))
            sys.exit(5)
        pipe.send(('reply', message[1], work_pool._call(message[2])))


def worker_stop_without_ack(pipe):
    _hello(pipe)
    pipe.recv()


def _acks_with(pipe, answer):
    _hello(pipe)
    pipe.recv()
    pipe.send(answer)
    pipe.recv()


def worker_ack_none(pipe):
    _acks_with(pipe, None)


def worker_ack_int(pipe):
    _acks_with(pipe, 7)


def worker_ack_list(pipe):
    _acks_with(pipe, ['shared', 'snapshot'])


def worker_hello_wrong_pid(pipe):
    pipe.send(('hello', os.getpid() + 100000, work_pool._research_folder()))
    pipe.recv()


def _replies_with(pipe, make):
    _hello(pipe)
    message = pipe.recv()
    pipe.send(make(message[1]))
    pipe.recv()


def worker_reply_number_true(pipe):
    _replies_with(pipe, lambda number: ('reply', True, work_pool.Reply(True, 1)))


def worker_reply_inconsistent(pipe):
    _replies_with(pipe, lambda number: ('reply', number, work_pool.Reply(True, 1, error_type='ValueError')))


def worker_reply_list(pipe):
    _replies_with(pipe, lambda number: ['reply', number, work_pool.Reply(True, 1)])


def worker_reply_kind_not_text(pipe):
    _replies_with(pipe, lambda number: (b'reply', number, work_pool.Reply(True, 1)))


def tasks_of(function, values, *extra):
    return [Task(HERE, function, (value,) + extra, f'{function} {value}') for value in values]


# How a send to a worker whose process has ended fails: a broken or reset pipe (here), or the pipe being closed
# (Windows: errors 232 and 109).
CLOSED_PIPE_WORDS = ('BrokenPipeError', 'ConnectionResetError', 'ConnectionAbortedError', 'pipe is being closed',
                     'pipe has been ended', 'WinError 232', 'WinError 109')


class WorkersTests(unittest.TestCase):

    def assert_all_gone(self, workers: Workers, started: int) -> None:
        self.assertEqual(workers.workers, [], 'a worker was not proved gone')
        self.assertEqual(len(workers.ended), started)
        self.assertTrue(all(code is not None for _, code in workers.ended))

    def fatal(self, target, body) -> tuple:
        """Run body(workers) inside Workers(2, _target=target); return the PoolFatal raised and the workers."""
        workers = Workers(2, _target=target)
        with self.assertRaises(PoolFatal) as raised:
            with workers:
                body(workers)
        self.assert_all_gone(workers, 2)
        return raised.exception, workers

    def test_the_same_answers_in_the_same_order_at_one_and_two_workers(self):
        values = list(range(40))
        results = {}
        for count in (1, 2):
            with Workers(count) as workers:
                results[count] = [(task.args[0], reply.ok, reply.value)
                                  for task, reply in workers.run(tasks_of('square', values), 'squares')]
        self.assertEqual(results[1], results[2])
        self.assertEqual([value for value, _, _ in results[2]], values)

    def test_one_worker_starts_no_process(self):
        with Workers(1) as workers:
            pids = {reply.value for _, reply in workers.run([Task(HERE, 'pid')] * 3, 'pids')}
        self.assertEqual(pids, {os.getpid()})

    def test_two_workers_are_two_other_processes_and_both_work(self):
        with Workers(2) as workers:
            owned = {worker.process.pid for worker in workers.workers}
            pids = [reply.value for _, reply in workers.run([Task(HERE, 'slow_pid', (0.3,))] * 4, 'pids')]
        self.assertEqual(set(pids), owned)
        self.assertNotIn(os.getpid(), owned)
        self.assertEqual(len(owned), 2)

    def test_an_ordinary_failure_is_described_and_the_worker_goes_on(self):
        for count in (1, 2):
            with Workers(count) as workers:
                replies = [reply for _, reply in workers.run(tasks_of('fail_on', range(6), 3), 'planted')]
            self.assertEqual([reply.ok for reply in replies], [True, True, True, False, True, True])
            self.assertEqual(replies[3].error_type, 'ValueError')
            self.assertIn('planted failure at 3', replies[3].error_text)
            self.assertIn('Traceback', replies[3].error_trace)

    def test_large_arguments_and_replies_cross_whole(self):
        size = 40 * 1024 * 1024
        with Workers(2) as workers:
            replies = [reply.value for _, reply in workers.run(tasks_of('big', range(4), size), 'big replies')]
            for n, value in enumerate(replies):
                self.assertEqual(hashlib.sha256(value).digest(), hashlib.sha256(big(n, size)).digest())
            lengths = [reply.value for _, reply in
                       workers.run([Task(HERE, 'length_of', (b'x' * size,))] * 2, 'big arguments')]
        self.assertEqual(lengths, [size, size])

    def test_a_worker_that_dies_is_pool_fatal_and_every_worker_is_gone(self):
        error, _ = self.fatal(None, lambda workers: list(workers.run(
            [Task(HERE, 'square', (1,)), Task(HERE, 'die'), Task(HERE, 'square', (2,))], 'planted death')))
        self.assertIn('exit code', str(error))

    def test_an_idle_worker_that_ends_after_a_good_reply_is_pool_fatal(self):
        def body(workers):
            list(workers.run([Task(HERE, 'slow_square', (1, 3)), Task(HERE, 'square', (2,)),
                              Task(HERE, 'square', (3,))], 'idle death'))
        error, _ = self.fatal(worker_ends_after_first_reply, body)
        self.assertIn('without being told to stop', str(error))

    def test_a_worker_that_ends_unasked_after_greeting_is_pool_fatal(self):
        error, _ = self.fatal(worker_ends_after_hello,
                              lambda workers: list(workers.run(tasks_of('slow_square', range(3), 1), 'idle')))
        # Two correct findings, by the timing of the run (the reviewer, S6 focused recheck): the worker's exit is
        # seen first, or the job's next send finds its pipe closed first. Both are PoolFatal; fatal() has already
        # required that and that every worker is proved gone.
        words = str(error)
        self.assertTrue('without being told to stop' in words or (
            'could not be sent its message' in words
            and any(closed in words for closed in CLOSED_PIPE_WORDS)), words)

    def test_a_given_up_task_whose_worker_dies_is_pool_fatal_on_the_next_phase(self):
        def body(workers):
            phase = workers.run([Task(HERE, 'square', (0,)), Task(HERE, 'die_after', (0.5,))], 'given up')
            next(phase)
            phase.close()
            list(workers.run(tasks_of('square', range(3)), 'next'))
        self.fatal(None, body)

    def test_a_worker_with_a_bad_exit_after_stop_is_pool_fatal_at_the_end(self):
        error, _ = self.fatal(worker_bad_exit_on_stop,
                              lambda workers: list(workers.run(tasks_of('square', range(4)), 'fine')))
        self.assertIn('exit code 5', str(error))

    def test_bad_greetings_acknowledgements_and_replies_are_pool_fatal(self):
        for target in (worker_bad_hello, worker_hello_wrong_pid):
            with self.subTest(target=target.__name__):
                error, _ = self.fatal(target, lambda workers: None)
                self.assertIn('did not greet', str(error))
        for target in (worker_ack_none, worker_ack_int, worker_ack_list):
            with self.subTest(target=target.__name__):
                error, _ = self.fatal(target, lambda workers: workers.share('snapshot', 1))
                self.assertIn('did not acknowledge', str(error))
        for target in (worker_wrong_number, worker_malformed_reply, worker_bad_reply_shape, worker_reply_number_true,
                       worker_reply_inconsistent, worker_reply_list):
            with self.subTest(target=target.__name__):
                error, _ = self.fatal(target, lambda workers: list(workers.run(tasks_of('square', range(3)), 'r')))
                self.assertIn('not the answer to its task', str(error))
        error, _ = self.fatal(worker_wrong_ack, lambda workers: workers.share('snapshot', 1))
        self.assertIn('did not acknowledge', str(error))

    def test_a_stop_acknowledged_after_the_waits_snapshot_is_a_normal_stop(self):
        original = work_pool.connection.wait
        stale = []

        def stale_snapshot(objects, timeout=None):
            if not stale:
                stale.append(1)
                for sentinel in [item for item in objects if isinstance(item, int)]:
                    self.assertTrue(original([sentinel], timeout=10), 'a worker did not end on its stop')
                return []                       # the snapshot was taken before either worker acknowledged and ended
            return original(objects, timeout=timeout)
        workers = Workers(2)
        try:
            with workers:
                list(workers.run(tasks_of('square', range(4)), 'before the end'))
                work_pool.connection.wait = stale_snapshot
        finally:
            work_pool.connection.wait = original
        self.assertEqual(stale, [1])
        self.assert_all_gone(workers, 2)
        self.assertEqual(sorted(workers.ended), [(1, 0), (2, 0)])

    def test_a_message_whose_kind_is_not_text_is_pool_fatal(self):
        self.assertFalse(work_pool._is((['reply'], 1, 2), 'reply', 3))
        error, _ = self.fatal(worker_reply_kind_not_text,
                              lambda workers: list(workers.run(tasks_of('square', range(3)), 'r')))
        self.assertIn('not the answer to its task', str(error))

    def test_a_worker_that_ends_on_stop_without_acknowledging_it_is_pool_fatal(self):
        error, _ = self.fatal(worker_stop_without_ack, lambda workers: None)
        self.assertIn('before acknowledging its stop', str(error))

    def test_a_task_or_value_that_cannot_be_pickled_is_the_callers_error_and_the_end_is_natural(self):
        for body in (lambda workers: list(workers.run([Task(HERE, 'square', (lambda: 1,))], 'unpicklable task')),
                     lambda workers: workers.share('snapshot', lambda: 1)):
            workers = Workers(2)
            with self.assertRaises(Exception):
                with workers:
                    body(workers)
            self.assert_all_gone(workers, 2)
            self.assertEqual(sorted(workers.ended), [(1, 0), (2, 0)])

    def test_a_wait_that_fails_is_pool_fatal_during_a_phase_and_during_the_natural_end(self):
        def broken(objects, timeout=None):
            raise OSError('planted wait failure')
        original = work_pool.connection.wait
        for during_end in (False, True):
            with self.subTest(during_end=during_end):
                workers = Workers(2)
                try:
                    with self.assertRaises(PoolFatal) as raised:
                        with workers:
                            if during_end:
                                phase = workers.run([Task(HERE, 'square', (0,)), Task(HERE, 'slow_square', (1, 2))],
                                                    'end')
                                next(phase)
                                phase.close()
                                work_pool.connection.wait = broken
                                raise RuntimeError('planted parent-side fault')
                            work_pool.connection.wait = broken
                            list(workers.run(tasks_of('square', range(3)), 'run'))
                finally:
                    work_pool.connection.wait = original
                self.assertIn('waiting on the workers failed', str(raised.exception))
                self.assert_all_gone(workers, 2)

    def test_a_failing_output_never_interrupts_the_end(self):
        def no_output(line):
            raise OSError('planted closed output')
        workers = Workers(2, say=no_output, progress_seconds=0.0, long_task_seconds=0.0)
        with self.assertRaises(RuntimeError):
            with workers:
                for _ in workers.run([Task(HERE, 'square', (0,)), Task(HERE, 'slow_square', (1, 1.5))], 'quiet'):
                    raise RuntimeError('planted parent-side fault')
        self.assertEqual(sorted(workers.ended), [(1, 0), (2, 0)])
        workers = Workers(2, say=no_output)
        with self.assertRaises(KeyboardInterrupt):
            with workers:
                def refuse():
                    raise OSError('planted terminate failure')
                workers.workers[0].process.terminate = refuse
                raise KeyboardInterrupt
        self.assert_all_gone(workers, 2)

    def test_a_program_fault_while_starting_ends_the_started_workers_naturally(self):
        original, calls = work_pool._start_process, []

        def start(process):
            calls.append(process)
            if len(calls) == 2:
                raise RuntimeError('planted program fault')
            original(process)
        work_pool._start_process = start
        workers = Workers(2)
        try:
            with self.assertRaises(RuntimeError):
                with workers:
                    pass
        finally:
            work_pool._start_process = original
        self.assertEqual(workers.workers, [])
        self.assertEqual(workers.ended, [(1, 0)])

    def test_ctrl_c_during_a_start_is_acted_on_once_the_worker_is_registered(self):
        original = work_pool._start_process
        for before in (True, False):
            with self.subTest(pressed_before_the_start_returns=before):
                def start(process):
                    if before:
                        signal.raise_signal(signal.SIGINT)
                    original(process)
                    if not before:
                        signal.raise_signal(signal.SIGINT)
                work_pool._start_process = start
                workers = Workers(2)
                try:
                    with self.assertRaises(KeyboardInterrupt):
                        with workers:
                            pass
                finally:
                    work_pool._start_process = original
                self.assertEqual(workers.workers, [])
                self.assertEqual([index for index, _ in workers.ended], [1])

    def test_workers_not_gone_reaches_an_outer_lock_as_itself(self):
        seen = []

        class LockLike:
            def __enter__(self):
                return self

            def __exit__(self, kind, error, trace):
                seen.append(kind)
                return False
        workers = Workers(2)
        with self.assertRaises(work_pool.WorkersNotGone):
            with LockLike():
                try:
                    with workers:
                        process = workers.workers[0].process
                        real_join = process.join

                        def failing_join(*args):
                            raise OSError('planted join failure')
                        process.join = failing_join
                except Exception:
                    self.fail('WorkersNotGone was caught as an ordinary failure')
        real_join()
        self.assertEqual(seen, [work_pool.WorkersNotGone])

    def test_an_answer_that_cannot_be_passed_back_is_pool_fatal(self):
        error, _ = self.fatal(None, lambda workers: list(workers.run([Task(HERE, 'unpicklable')], 'unpicklable')))
        self.assertIn('not picklable', str(error))

    def test_a_worker_running_other_software_is_pool_fatal(self):
        original = work_pool._research_folder
        work_pool._research_folder = lambda: '/somewhere/else/research'
        try:
            self.fatal(None, lambda workers: None)
        finally:
            work_pool._research_folder = original

    def test_a_start_that_fails_after_the_first_worker_started(self):
        original, calls = work_pool._start_process, []

        def start(process):
            calls.append(process)
            if len(calls) == 2:
                raise OSError('planted start failure')
            original(process)
        work_pool._start_process = start
        workers = Workers(2)
        try:
            with self.assertRaises(PoolFatal) as raised:
                with workers:
                    pass
        finally:
            work_pool._start_process = original
        self.assertIn('could not be started', str(raised.exception))
        self.assertEqual(workers.workers, [])
        self.assertEqual([index for index, _ in workers.ended], [1])

    def test_the_owners_stop_just_after_a_worker_started(self):
        original = work_pool._start_process

        def start(process):
            original(process)
            raise KeyboardInterrupt
        work_pool._start_process = start
        workers = Workers(2)
        try:
            with self.assertRaises(KeyboardInterrupt):
                with workers:
                    pass
        finally:
            work_pool._start_process = original
        self.assertEqual(workers.workers, [])
        self.assertEqual([index for index, _ in workers.ended], [1])

    def test_a_failure_to_end_one_worker_by_force_still_ends_both(self):
        lines = []
        workers = Workers(2, say=lines.append)
        with self.assertRaises(KeyboardInterrupt):
            with workers:
                def refuse():
                    raise OSError('planted terminate failure')
                workers.workers[0].process.terminate = refuse
                raise KeyboardInterrupt
        self.assert_all_gone(workers, 2)
        self.assertTrue(any('ending it by force failed' in line for line in lines), lines)

    def test_a_worker_not_proved_gone_keeps_its_handle(self):
        workers = Workers(2)
        with self.assertRaises(work_pool.WorkersNotGone):
            with workers:
                process = workers.workers[0].process
                real_join = process.join

                def failing_join(*args):
                    raise OSError('planted join failure')
                process.join = failing_join
        self.assertEqual([worker.process for worker in workers.workers], [process])
        real_join()
        self.assertIsNotNone(process.exitcode)

    def test_pool_fatal_is_not_caught_by_an_ordinary_scope(self):
        self.assertFalse(issubclass(PoolFatal, Exception))
        caught = False
        try:
            try:
                raise PoolFatal('planted')
            except Exception:
                caught = True
        except PoolFatal:
            pass
        self.assertFalse(caught)

    def test_more_tasks_than_the_bound_with_a_slow_head(self):
        lines = []
        values = list(range(30))
        tasks = [Task(HERE, 'slow_square', (0, 1.5), 'slow head')] + tasks_of('slow_square', values[1:], 0.01)
        with Workers(2, say=lines.append, progress_seconds=0.5) as workers:
            got = [reply.value for _, reply in workers.run(tasks, 'bounded', exact_total=len(tasks))]
        self.assertEqual(got, [value * value for value in values])
        self.assertTrue(any('slow head' in line and 'since handed out' in line for line in lines), lines)
        self.assertTrue(any(f'of {len(tasks)} delivered' in line for line in lines), lines)

    def test_a_long_task_is_said_once_and_never_ended(self):
        lines = []
        with Workers(2, say=lines.append, long_task_seconds=0.5) as workers:
            got = [reply.value for _, reply in workers.run([Task(HERE, 'slow_square', (3, 1.5), 'long one')],
                                                           'long')]
        self.assertEqual(got, [9])
        self.assertEqual(sum('long one' in line and 'still running' in line for line in lines), 1)

    def test_a_phase_given_up_early_leaves_the_workers_ready_for_the_next(self):
        with Workers(2) as workers:
            phase = workers.run(tasks_of('slow_square', range(10), 0.05), 'given up')
            first = next(phase)
            phase.close()
            again = [reply.value for _, reply in workers.run(tasks_of('square', range(5)), 'next phase')]
        self.assertEqual(first[1].value, 0)
        self.assertEqual(again, [0, 1, 4, 9, 16])

    def test_repeated_phases_given_up_keep_no_growing_state(self):
        with Workers(2) as workers:
            for _ in range(5):
                phase = workers.run([Task(HERE, 'slow_square', (0, 0.3))] + tasks_of('square', range(30)), 'abandon')
                next(phase)
                phase.close()
                self.assertLessEqual(len(workers.discard), workers.count)
            again = [reply.value for _, reply in workers.run(tasks_of('square', range(4)), 'after')]
            self.assertEqual(workers.discard, set())
        self.assertEqual(again, [0, 1, 4, 9])

    def test_only_one_phase_at_a_time_and_nothing_shared_during_one(self):
        for count in (1, 2):
            with Workers(count) as workers:
                workers.share('snapshot', 'before')
                first = workers.run(tasks_of('square', range(3)), 'first')
                next(first)
                with self.assertRaises(RuntimeError):
                    next(workers.run(tasks_of('square', range(3)), 'second'))
                for change in (lambda: workers.share('snapshot', 'during'), lambda: workers.drop('snapshot')):
                    with self.assertRaises(RuntimeError):
                        change()
                first.close()
                got = [reply.value for _, reply in workers.run([Task(HERE, 'read_shared', ('snapshot',))], 'after')]
            self.assertEqual(got, ['before'])

    def test_shared_values_reach_every_worker_and_can_be_dropped(self):
        for count in (1, 2):
            with Workers(count) as workers:
                workers.share('snapshot', {'game': 'POWERBALL', 'draws': 1593})
                got = [reply.value for _, reply in workers.run([Task(HERE, 'read_shared', ('snapshot',))] * 4,
                                                               'shared')]
                workers.drop('snapshot')
                after = [reply for _, reply in workers.run([Task(HERE, 'read_shared', ('snapshot',))] * 2,
                                                           'dropped')]
            self.assertEqual(got, [{'game': 'POWERBALL', 'draws': 1593}] * 4)
            self.assertEqual([reply.error_type for reply in after], ['KeyError', 'KeyError'])

    def test_a_parent_side_error_ends_the_workers_naturally(self):
        workers = Workers(2)
        with self.assertRaises(RuntimeError):
            with workers:
                for _ in workers.run(tasks_of('slow_square', range(3), 0.5), 'parent fault'):
                    raise RuntimeError('planted parent-side fault')
        self.assert_all_gone(workers, 2)
        self.assertEqual(sorted(workers.ended), [(1, 0), (2, 0)])

    def test_the_owners_stop_during_a_natural_end_ends_the_workers_by_force(self):
        workers = Workers(2)
        started = time.monotonic()
        original, calls = work_pool.connection.wait, []

        def wait_then_interrupt(objects, timeout=None):
            calls.append(1)
            if len(calls) == 2:
                raise KeyboardInterrupt
            return original(objects, timeout=timeout)
        try:
            with self.assertRaises(KeyboardInterrupt):
                with workers:
                    phase = workers.run([Task(HERE, 'square', (0,)), Task(HERE, 'slow_square', (1, 30))], 'long')
                    next(phase)
                    phase.close()
                    work_pool.connection.wait = wait_then_interrupt
                    raise RuntimeError('planted parent-side fault; the owner then presses Ctrl+C while it waits')
        finally:
            work_pool.connection.wait = original
        self.assertEqual(len(calls), 2)
        self.assert_all_gone(workers, 2)
        self.assertLess(time.monotonic() - started, 25, 'the stop waited for the task instead of ending it')

    def test_the_owners_stop_while_a_task_runs(self):
        workers = Workers(2)
        started = time.monotonic()
        with self.assertRaises(KeyboardInterrupt):
            with workers:
                phase = workers.run(tasks_of('slow_square', range(4), 30), 'stopped')
                original = work_pool.connection.wait
                calls = []

                def wait_then_interrupt(objects, timeout=None):
                    calls.append(1)
                    if len(calls) == 2:
                        raise KeyboardInterrupt
                    return original(objects, timeout=timeout)
                work_pool.connection.wait = wait_then_interrupt
                try:
                    for _ in phase:
                        pass
                finally:
                    work_pool.connection.wait = original
        self.assert_all_gone(workers, 2)
        self.assertLess(time.monotonic() - started, 25, 'the stop waited for the tasks instead of ending them')

    def test_the_number_of_workers_is_checked(self):
        self.assertEqual(work_pool.check_workers(1), '')
        self.assertNotEqual(work_pool.check_workers(0), '')
        self.assertNotEqual(work_pool.check_workers(True), '')
        self.assertNotEqual(work_pool.check_workers(work_pool.MOST_WORKERS + 1), '')
        self.assertNotEqual(work_pool.check_workers(work_pool.usable_processors() + 1), '')
        self.assertIn(work_pool.default_workers(), (1, 2))
        with self.assertRaises(ValueError):
            Workers(0)


class WorkersSettingTests(unittest.TestCase):

    def settings_with(self, extra: str) -> str:
        root = Path(tempfile.gettempdir()).resolve()
        lines = ['[environment]', 'role = DEV'] + ([extra] if extra else [])
        for role in settings.ROLES:
            lines += [f'[{role}]', f'tree_root = {root / ("t_" + role)}', f'backup_root = {root / ("b_" + role)}']
        return '\n'.join(lines) + '\n'

    def test_absent_means_the_default(self):
        read = settings.settings_from_text(self.settings_with(''), 'ENVIRONMENT.ini')
        self.assertIsNone(read.workers)
        self.assertEqual(read.worker_count, work_pool.default_workers())

    def test_a_whole_number_is_read(self):
        read = settings.settings_from_text(self.settings_with('workers = 1'), 'ENVIRONMENT.ini')
        self.assertEqual((read.workers, read.worker_count), (1, 1))

    def test_the_default_on_a_pc_with_one_processor_is_one(self):
        original = work_pool.usable_processors
        work_pool.usable_processors = lambda: 1
        try:
            read = settings.settings_from_text(self.settings_with(''), 'ENVIRONMENT.ini')
            self.assertEqual(read.worker_count, 1)
            self.assertNotEqual(work_pool.check_workers(2), '')
        finally:
            work_pool.usable_processors = original

    def test_other_values_are_refused(self):
        for value in ('0', '-1', 'two', '1.5', '', '9' * 5000):
            with self.subTest(value=value), self.assertRaises(settings.SettingsRefused) as refused:
                settings.settings_from_text(self.settings_with(f'workers = {value}'), 'ENVIRONMENT.ini')
            self.assertIn('[environment] workers', str(refused.exception))

    def test_the_setting_does_not_change_where_trees_lie(self):
        one = settings.settings_from_text(self.settings_with('workers = 1'), 'a')
        two = settings.settings_from_text(self.settings_with(''), 'b')
        self.assertTrue(settings.same_places(one, two))

    def test_too_many_for_this_pc_is_refused_on_entering_the_tree(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            tree = root / 'x_DEV'
            tree.mkdir()
            lines = ['[environment]', 'role = DEV', f'workers = {work_pool.MOST_WORKERS + 1}']
            for role in settings.ROLES:
                place = tree if role == 'DEV' else root / f'x_{role}'
                lines += [f'[{role}]', f'tree_root = {place}', f'backup_root = {root / ("b_" + role)}']
            (tree / settings.SETTINGS_FILE_NAME).write_text('\n'.join(lines) + '\n', encoding='utf-8', newline='\r\n')
            with self.assertRaises(settings.SettingsRefused) as refused:
                settings.read_settings(tree)
            self.assertIn('allows at most', str(refused.exception))


if __name__ == '__main__':
    unittest.main()
