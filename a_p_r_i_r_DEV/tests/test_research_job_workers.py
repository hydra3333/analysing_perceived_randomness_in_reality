"""Tests of the research job with its own worker processes (the multiprocessing design, RAT-140, slice S2: Part A).

What this file is for
    The forecasts calculated by the job's workers must be written exactly as the job writes them with one worker
    (the reference path, which starts no process): every list, series and report file byte for byte, the same
    warnings, failures and endings, at 1, 2 and 4 workers, through a first fill, a catch-up and a second job that
    writes nothing. And the endings of section 6: a worker's death, a wrong answer or a worker that cannot load
    a method stop the whole job (exit 3, a job-log line, no backup, the lock released, nothing left running) and
    the next job completes it; the owner's Ctrl+C (exit 4, no job-log line, no backup); a worker that cannot be
    proved to have ended keeps the tree's lock (exit 5), also an installing command's lock on that tree.

Which part of the design it tests
    doc/Predictive_Randomness_Multiprocessing_Design_v0_3.md sections 2.1 to 2.7, 6.2 to 6.5 and 8.1 to 8.2 (for
    Part A); the reviewer's S1-R03 (the lock).

Which of the project's own modules it uses
    research.research_job, research.work_pool, research.tree_lock, and the fixtures (tests/research_fixtures.py).
"""
from __future__ import annotations

import json
import shutil
import unittest
from pathlib import Path

import research_fixtures as fx
from research import research_job, tree_lock, work_pool
from research_fixtures import GAME, LAST_AFTER_NEW

# The worker counts compared with one: 2 and 4, or as many as this PC allows (a settings file naming more is refused).
MORE_WORKERS = sorted({2, min(4, work_pool.usable_processors())})
# Ten toy methods, more than the hand-out bound of two workers (four each), with every planted behaviour.
VARIANTS = ('TOY_A_V1', 'TOY_B_V1', ('TOY_C_V1', {'crash_at': [1150]}), ('TOY_D_V1', {'fail_at': [1149, 1152]}),
            ('TOY_E_V1', {'short_below': 6}), ('TOY_F_V1', {'verify_fail_at': [1151]}), ('TOY_G_V1', {'scale': 2}),
            ('TOY_H_V1', {'rotate': 3}), ('TOY_I_V1', {'bad_output_at': [1153]}), 'TOY_J_V1')
# Said lines that differ between runs by their nature: timings, progress and the workers' waiting lines.
VARYING = ("calculation time", " calculated, ", "Waiting for the workers")
# Job-log fields that differ between runs by their nature.
LOG_VARYING = ('started', 'ended', 'time_utc', 'method_seconds', 'workers', 'python', 'packages')
# Appended to a toy method.py: it ends its own process at a target, but only in a worker.
DIES_IN_A_WORKER = '''
import multiprocessing as _multiprocessing
import os as _os
_toy_compute = compute


def compute(task, view):
    """The toy forecast; a worker process running it for the planted target ends at once."""
    if _multiprocessing.parent_process() is not None and task.target_draw_number == @@AT@@:
        _os._exit(7)
    return _toy_compute(task, view)
'''
# Appended to a toy method.py: it cannot be imported in a worker process (the job itself imports it).
NOT_IN_A_WORKER = '''
import multiprocessing as _multiprocessing
if _multiprocessing.parent_process() is not None:
    raise ImportError('planted: this method cannot be imported in a worker')
'''
# Appended to a toy method.py: the job itself cannot import it (an ordinary failure of the method, as today).
NOT_AT_ALL = '''
raise ImportError('planted: this method cannot be imported')
'''


def recorder():
    """A stand-in for the backup at the job's end that notes each call."""
    calls = []

    def backup(settings, why, moment):
        calls.append(why)
        return Path('(no backup is made in this test)')
    return backup, calls


class JobWithWorkersTests(fx.JobCase):

    def plant(self, tree: Path, name: str, code: str) -> None:
        """Append code to a toy method's method.py."""
        path = fx.method_folder(tree, 'E_901', name) / 'method.py'
        path.write_text(path.read_text(encoding='ascii') + code, encoding='ascii')

    def run_counts(self, workers: int, pristine: Path, tree: Path) -> dict:
        """Put the pristine tree back at its place, set the workers, then: a first fill, a catch-up after new
        results, and a job that has nothing to do. Returns what each wrote and said, and the job log."""
        if tree.exists():
            shutil.rmtree(tree)
        shutil.copytree(pristine, tree)
        fx.with_workers(tree, workers)
        runs = []
        for step in ('fill', 'catch-up', 'again'):
            if step == 'catch-up':
                fx.write_results(tree, GAME, LAST_AFTER_NEW, version=2)
            code, said = fx.run_job(tree)
            runs.append((code, [line for line in said if not any(word in line for word in VARYING)],
                         fx.files_under(tree)))
        log = [{key: value for key, value in json.loads(line).items() if key not in LOG_VARYING}
               for line in (tree / research_job.JOB_LOG).read_text(encoding='ascii').splitlines()]
        return {'runs': runs, 'log': log}

    def test_one_two_and_four_workers_write_the_same(self):
        tree = self.tree(variants=VARIANTS, name='same')
        pristine = self.root / 'pristine'
        shutil.copytree(tree, pristine)
        reference = self.run_counts(1, pristine, tree)
        codes = [code for code, _, _ in reference['runs']]
        self.assertEqual(codes, [1, 1, 1], 'the planted crash makes each job end "not cleanly"')
        self.assertGreater(len(reference['runs'][0][2]), 20)
        self.assertEqual(reference['runs'][2][2], reference['runs'][1][2], 'the third job wrote something')
        for workers in MORE_WORKERS:
            with self.subTest(workers=workers):
                other = self.run_counts(workers, pristine, tree)
                for step, (mine, theirs) in enumerate(zip(other['runs'], reference['runs'])):
                    self.assertEqual(mine[0], theirs[0], f'exit code of job {step + 1}')
                    self.assertEqual(sorted(mine[2]), sorted(theirs[2]), f'files of job {step + 1}')
                    for name in theirs[2]:
                        self.assertEqual(mine[2][name], theirs[2][name], f'{name} after job {step + 1}')
                    self.assertEqual(mine[1], theirs[1], f'what job {step + 1} said')
                self.assertEqual(other['log'], reference['log'])

    def test_the_method_time_is_said_and_logged_and_is_in_no_line(self):
        tree = self.tree(variants=('TOY_A_V1', 'TOY_B_V1'))
        fx.with_workers(tree, 2)
        code, said = fx.run_job(tree)
        self.assertEqual(code, 0)
        timing = [line for line in said if 'calculation time' in line]
        self.assertEqual(len(timing), 1, said)
        self.assertIn('E_901/TOY_A_V1', timing[0])
        logged = json.loads((tree / research_job.JOB_LOG).read_text(encoding='ascii').splitlines()[-1])
        self.assertEqual(logged['workers'], 2)
        figures = logged['method_seconds'][GAME]['E_901/TOY_A_V1']
        self.assertEqual(figures['forecasts'], len(fx.list_lines(tree, 'E_901', 'TOY_A_V1')))
        self.assertNotIn('seconds', (tree / 'results/research').as_posix() + ''.join(
            path.read_text(encoding='ascii') for path in (tree / 'results/research').rglob('*.jsonl')))

    def test_a_window_of_one_draw_writes_the_same(self):
        tree = self.tree(variants=('TOY_A_V1',), name='window')
        pristine = self.root / 'pristine_window'
        shutil.copytree(tree, pristine)
        reference = self.run_counts(1, pristine, tree)
        original = research_job.FORECAST_WINDOW_DRAWS
        research_job.FORECAST_WINDOW_DRAWS = 1
        try:
            narrow = self.run_counts(MORE_WORKERS[-1], pristine, tree)
        finally:
            research_job.FORECAST_WINDOW_DRAWS = original
        self.assertEqual([run[2] for run in narrow['runs']], [run[2] for run in reference['runs']])

    def test_a_method_the_job_cannot_load_fails_as_it_does_with_one_worker(self):
        results = {}
        for workers in (1, 2):
            tree = self.tree(variants=('TOY_A_V1', 'TOY_B_V1'), name=f'unloadable_{workers}')
            self.plant(tree, 'TOY_B_V1', NOT_AT_ALL)
            fx.with_workers(tree, workers)
            code, said = fx.run_job(tree)
            results[workers] = (code, [line for line in said if 'failed' in line and 'TOY_B_V1' in line])
        self.assertEqual(results[1][0], 1)
        self.assertEqual(results[2], results[1])

    def pool_fatal_job(self, tree: Path) -> tuple:
        """Run a job expected to stop on a failure of its workers; check the ending of 6.5. Returns what it said."""
        backup, calls = recorder()
        code, said = fx.run_job(tree, backup=backup)
        self.assertEqual(code, research_job.EXIT_WORKERS_FAILED, said)
        self.assertEqual(calls, [], 'a backup was made of a broken run')
        self.assertFalse((tree / 'records' / 'TREE.lock').exists(), 'the lock was not released')
        logged = json.loads((tree / research_job.JOB_LOG).read_text(encoding='ascii').splitlines()[-1])
        self.assertEqual(logged['how'], 'stopped: the worker processes failed (pool-fatal)')
        self.assertTrue(any(line.startswith('THE JOB STOPPED: its worker processes failed') for line in said), said)
        return said

    def test_a_worker_that_dies_stops_the_job_and_the_next_job_completes_it(self):
        tree = self.tree(variants=VARIANTS[:4], name='dies')
        reference = self.tree(variants=VARIANTS[:4], name='dies_reference')
        self.plant(tree, 'TOY_B_V1', DIES_IN_A_WORKER.replace('@@AT@@', '1152'))
        self.plant(reference, 'TOY_B_V1', DIES_IN_A_WORKER.replace('@@AT@@', '1152'))
        fx.with_workers(tree, 2)
        said = self.pool_fatal_job(tree)
        self.assertTrue(any('exit code 7' in line for line in said), said)
        written = fx.list_lines(tree, 'E_901', 'TOY_B_V1')
        self.assertLess(written[-1]['content']['target'], 1152, 'a line was written for the draw of the death')
        self.assertGreaterEqual(written[-1]['content']['target'], fx.FIRST_TOY_TARGET)
        fx.with_workers(tree, 1)
        self.assertEqual(fx.run_job(tree)[0], 1)
        self.assertEqual(fx.run_job(reference)[0], 1)
        for name in ('TOY_A_V1', 'TOY_B_V1', 'TOY_C_V1', 'TOY_D_V1'):
            for which in ('forecasts', 'scores'):
                self.assertEqual([line['content'] for line in fx.list_lines(tree, 'E_901', name, which)],
                                 [line['content'] for line in fx.list_lines(reference, 'E_901', name, which)],
                                 f'{name} {which}')

    def test_a_method_only_a_worker_cannot_load_stops_the_job(self):
        tree = self.tree(variants=('TOY_A_V1', 'TOY_B_V1'))
        self.plant(tree, 'TOY_B_V1', NOT_IN_A_WORKER)
        fx.with_workers(tree, 2)
        said = self.pool_fatal_job(tree)
        self.assertTrue(any('could not load the method that the job loaded' in line for line in said), said)

    def test_an_answer_from_other_draws_stops_the_job(self):
        tree = self.tree(variants=('TOY_A_V1',))
        fx.with_workers(tree, 2)
        original = research_job.view_digest_for
        research_job.view_digest_for = lambda variant, results, target: '0' * 64
        try:
            said = self.pool_fatal_job(tree)
        finally:
            research_job.view_digest_for = original
        self.assertTrue(any('not computed from the draws before' in line for line in said), said)

    def test_a_worker_given_no_results_stops_the_job(self):
        tree = self.tree(variants=('TOY_A_V1',))
        fx.with_workers(tree, 2)
        original = work_pool.Workers.share
        work_pool.Workers.share = lambda self, key, value: None
        try:
            said = self.pool_fatal_job(tree)
        finally:
            work_pool.Workers.share = original
        self.assertTrue(any('could not run its task (KeyError' in line for line in said), said)

    def test_other_files_than_the_jobs_stop_the_job(self):
        tree = self.tree(variants=('TOY_A_V1',))
        fx.with_workers(tree, 2)
        original = research_job.find_variants

        def found(root):
            variants, refused = original(root)
            return tuple(type(v)(**{**v.__dict__, 'fingerprint': 'f' * 64}) for v in variants), refused
        research_job.find_variants = found
        try:
            said = self.pool_fatal_job(tree)
        finally:
            research_job.find_variants = original
        self.assertTrue(any('loaded other files of the method' in line for line in said), said)

    def test_the_owners_stop_ends_the_workers_with_no_log_line_and_no_backup(self):
        tree = self.tree(variants=VARIANTS[:3])
        fx.with_workers(tree, 2)
        backup, calls = recorder()

        def stop(label):
            if label == 'forecast line written' and len(fx.list_lines(tree, 'E_901', 'TOY_A_V1')) == 3:
                raise KeyboardInterrupt
        code, said = fx.run_job(tree, checkpoint=stop, backup=backup)
        self.assertEqual(code, research_job.EXIT_STOPPED_BY_OWNER)
        self.assertEqual(calls, [])
        self.assertFalse((tree / research_job.JOB_LOG).exists())
        self.assertFalse((tree / 'records' / 'TREE.lock').exists())
        self.assertIn('stopped by the owner', said[-1])
        self.assertEqual(fx.run_job(tree)[0], 1, 'the next job completes it (the planted crash aside)')

    def test_an_ordinary_fault_in_one_game_leaves_the_workers_for_the_next(self):
        tree = self.tree(variants=(('TOY_A_V1', None),))
        fx.write_results(tree, 'OZLOTTO', fx.get_profile('OZLOTTO').first_draw + 12)
        for name in ('TOY_A_V1',):
            folder = fx.method_folder(tree, 'E_901', name)
            declaration = json.loads((folder / 'VARIANT.json').read_text(encoding='ascii'))
            declaration['games'] = [GAME, 'OZLOTTO']
            declaration['minimum_earlier_draws'] = {GAME: 3, 'OZLOTTO': 3}
            (folder / 'VARIANT.json').write_text(json.dumps(declaration, indent=2) + '\n', encoding='ascii')
        fx.with_workers(tree, 2)
        faults = []

        def fault(label):
            if label == 'forecast line written' and not faults:
                faults.append(label)
                raise RuntimeError('planted parent-side fault')
        code, said = fx.run_job(tree, games=(GAME, 'OZLOTTO'), checkpoint=fault)
        self.assertEqual(code, 1)
        self.assertTrue(any(line.startswith(f'{GAME}: STOPPED by a fault') for line in said), said)
        self.assertTrue(any(line.startswith('OZLOTTO: finished') for line in said), said)
        self.assertGreater(len(fx.list_lines(tree, 'E_901', 'TOY_A_V1', game_id='OZLOTTO')), 3)


class LockKeptTests(fx.JobCase):

    def test_a_worker_not_proved_gone_keeps_the_jobs_lock(self):
        tree = self.tree(variants=('TOY_A_V1',))
        fx.with_workers(tree, 2)
        original = work_pool.Workers._release

        def unproved(self):
            original(self)
            raise work_pool.WorkersNotGone('planted: worker 1 (process 0) could not be proved to have ended.')
        work_pool.Workers._release = unproved
        try:
            backup, calls = recorder()
            code, said = fx.run_job(tree, backup=backup)
        finally:
            work_pool.Workers._release = original
        self.assertEqual(code, tree_lock.EXIT_LOCK_KEPT)
        self.assertTrue((tree / 'records' / 'TREE.lock').exists(), 'the lock was released')
        self.assertFalse((tree / research_job.JOB_LOG).exists(), 'a job-log line was written')
        self.assertEqual(calls, [])
        self.assertIn('LOCK IS KEPT', said[-1])

    def test_a_lock_kept_by_its_holder_stays(self):
        path = self.root / 'records' / 'TREE.lock'
        with tree_lock.FileLock(path, 'install', 'now') as lock:
            lock.keep()
        self.assertTrue(path.exists())
        path.unlink()
        with tree_lock.FileLock(path, 'install', 'now'):
            pass
        self.assertFalse(path.exists())


if __name__ == '__main__':
    unittest.main()
