"""Tests of the job's own worker processes (research/work_pool.py) and the optional workers setting: slice S1 of
the multiprocessing design (doc/Predictive_Randomness_Multiprocessing_Design_v0_3.md, RAT-140; the amended hard
rule, RAT-141).

The task functions below are imported by name in the workers, so they live at the top of this module. Nothing here
reads a results file or a tree's data.
"""
from __future__ import annotations

import os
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


def tasks_of(function, values, *extra):
    return [Task(HERE, function, (value,) + extra, f'{function} {value}') for value in values]


class WorkersTests(unittest.TestCase):

    def assert_all_gone(self, workers: Workers, processes) -> None:
        for process in processes:
            self.assertIsNotNone(process.exitcode, 'a worker is still running')
        self.assertEqual(workers.workers, [])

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

    def test_two_workers_are_other_processes(self):
        with Workers(2) as workers:
            pids = {reply.value for _, reply in workers.run([Task(HERE, 'pid')] * 6, 'pids')}
        self.assertNotIn(os.getpid(), pids)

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
            self.assertEqual([len(value) for value in replies], [size] * 4)
            self.assertEqual([value[0] for value in replies], [0, 1, 2, 3])
            lengths = [reply.value for _, reply in
                       workers.run([Task(HERE, 'length_of', (b'x' * size,))] * 2, 'big arguments')]
        self.assertEqual(lengths, [size, size])

    def test_a_worker_that_dies_is_pool_fatal_and_every_worker_is_gone(self):
        workers = Workers(2)
        with self.assertRaises(PoolFatal):
            with workers:
                processes = [worker.process for worker in workers.workers]
                list(workers.run([Task(HERE, 'square', (1,)), Task(HERE, 'die'), Task(HERE, 'square', (2,))],
                                 'planted death'))
        self.assert_all_gone(workers, processes)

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
        self.assertTrue(any(f'of {len(tasks)} written' in line for line in lines), lines)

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
                processes = [worker.process for worker in workers.workers]
                for _ in workers.run(tasks_of('square', range(3)), 'parent fault'):
                    raise RuntimeError('planted parent-side fault')
        self.assert_all_gone(workers, processes)
        self.assertEqual([process.exitcode for process in processes], [0, 0])

    def test_the_owners_stop_while_a_task_runs(self):
        workers = Workers(2)
        started = time.monotonic()
        with self.assertRaises(KeyboardInterrupt):
            with workers:
                processes = [worker.process for worker in workers.workers]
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
        self.assert_all_gone(workers, processes)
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

    def test_other_values_are_refused(self):
        for value in ('0', '-1', 'two', '1.5', ''):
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
            (tree / settings.SETTINGS_FILE_NAME).write_text('\n'.join(lines) + '\n', encoding='utf-8')
            with self.assertRaises(settings.SettingsRefused) as refused:
                settings.read_settings(tree)
            self.assertIn('allows at most', str(refused.exception))


if __name__ == '__main__':
    unittest.main()
