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
    research.research_job, research.work_pool, infrastructure.shared.tree_lock, and the fixtures (tests/research_fixtures.py).
"""
from __future__ import annotations

import dataclasses
import json
import shutil
import sys
import unittest
from pathlib import Path

import research_fixtures as fx
from infrastructure.shared import tree_lock
from research import forecast_engine, research_job, work_pool
from research import variant_lists as lists
from research_fixtures import GAME, LAST_AFTER_NEW

# The worker counts compared with one: 2 and 4, or as many as this PC allows (a settings file naming more is refused).
MORE_WORKERS = sorted({2, min(4, work_pool.usable_processors())})
# Ten toy methods, more than the hand-out bound of two workers (four each), with every planted behaviour.
VARIANTS = ('TOY_A_V1', 'TOY_B_V1', ('TOY_C_V1', {'crash_at': [1150]}), ('TOY_D_V1', {'fail_at': [1149, 1152]}),
            ('TOY_E_V1', {'short_below': 6}), ('TOY_F_V1', {'verify_fail_at': [1151]}), ('TOY_G_V1', {'scale': 2}),
            ('TOY_H_V1', {'rotate': 3}), ('TOY_I_V1', {'bad_output_at': [1153]}), 'TOY_J_V1')
# Said lines that differ between runs by their nature: timings, progress and the workers' waiting lines.
VARYING = ("calculation time", " calculated, ", "Waiting for the workers",
           "WORKERS: ", "AVAILABLE: ", "REQUESTED: ", "APPLIED: ")       # and the start lines (RAT-154)
# Job-log fields that differ between runs by their nature.
LOG_VARYING = ('started', 'ended', 'time_utc', 'method_seconds', 'dropped_seen', 'ov1_seconds', 'fair_law_seconds',
               'report_seconds', 'workers', 'python', 'packages', 'workers_placement')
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


def _good(variant, target, token):
    return forecast_engine.forecast_task(variant, target, token)


def reply_none(variant, target, token):
    """A planted task: a reply that is not a forecast reply at all."""
    return None


def reply_unknown_kind(variant, target, token):
    return dict(_good(variant, target, token), kind='odd')


def reply_other_target(variant, target, token):
    return dict(_good(variant, target, token), target=target + 1)


def reply_target_as_true(variant, target, token):
    return dict(_good(variant, target, token), target=True) if target == 1 else _good(variant, target, token)


def reply_other_configuration(variant, target, token):
    reply = _good(variant, target, token)
    return dict(reply, content=dict(reply['content'], configuration={'variant_fingerprint': '0' * 64}))


def reply_unknown_status(variant, target, token):
    reply = _good(variant, target, token)
    return dict(reply, content=dict(reply['content'], status='MAYBE'))


def reply_bad_seconds(variant, target, token):
    return dict(_good(variant, target, token), seconds=float('nan'))


def reply_raised_for_another_snapshot(variant, target, token):
    return dict(_good(variant, target, token), kind='raised', error='ValueError: x', trace='y', token='results X')


def reply_raised_badly(variant, target, token):
    return dict(_good(variant, target, token), kind='raised', error=None, trace='y')


def _content(variant, target, token, change):
    reply = _good(variant, target, token)
    if reply.get('kind') == 'answer':
        reply = dict(reply, content=change(dict(reply['content'])))
    return reply


def reply_without_detail(variant, target, token):
    reply = _good(variant, target, token)
    reply.pop('detail', None)
    return reply


def reply_record_without_top(variant, target, token):
    def change(content):
        if content.get('status') == 'FORECAST':
            content['barrels'] = dict(content['barrels'], MAIN={key: value for key, value in
                                                                content['barrels']['MAIN'].items() if key != 'top'})
        return content
    return _content(variant, target, token, change)


def reply_no_barrels(variant, target, token):
    return _content(variant, target, token, lambda content: dict(content, barrels={})
                    if content.get('status') == 'FORECAST' else content)


def reply_bad_digest(variant, target, token):
    return _content(variant, target, token, lambda content: dict(content, permitted_view_digest='not a digest'))


def reply_float_target(variant, target, token):
    return _content(variant, target, token, lambda content: dict(content, target=float(target)))


def reply_whole_number_seconds(variant, target, token):
    return dict(_good(variant, target, token), seconds=1)


def reply_huge_seconds(variant, target, token):
    return dict(_good(variant, target, token), seconds=10 ** 400)


def reply_mixed_keys(variant, target, token):
    return _content(variant, target, token, lambda content: dict(content, **{}) | {1: 'x'})


def reply_float_top(variant, target, token):
    def change(content):
        if content.get('status') == 'FORECAST':
            main = content['barrels']['MAIN']
            content['barrels'] = dict(content['barrels'], MAIN=dict(main, top=[float(x) for x in main['top']]))
        return content
    return _content(variant, target, token, change)


def reply_schema_true(variant, target, token):
    return dict(_good(variant, target, token), schema=True)


PLANTED_REPLIES = (reply_none, reply_unknown_kind, reply_other_target, reply_other_configuration,
                   reply_unknown_status, reply_bad_seconds, reply_raised_for_another_snapshot, reply_raised_badly,
                   reply_without_detail, reply_record_without_top, reply_no_barrels, reply_bad_digest,
                   reply_float_target, reply_whole_number_seconds, reply_huge_seconds, reply_mixed_keys,
                   reply_float_top, reply_schema_true)


def recorder():
    """A stand-in for the backup at the job's end that notes each call."""
    calls = []

    def backup(settings, why, moment, selection):
        calls.append(why)
        return Path('(no backup is made in this test)')
    return backup, calls


class JobWithWorkersTests(fx.JobCase):

    def plant(self, tree: Path, name: str, code: str) -> None:
        """Append code to a toy method's method.py."""
        path = fx.method_folder(tree, 'E_901', name) / 'method.py'
        path.write_text(path.read_text(encoding='ascii') + code, encoding='ascii')

    def run_counts(self, workers: int, pristine: Path, tree: Path, require_placed: bool = False) -> dict:
        """Put the pristine tree back at its place, set the workers and spread = auto (explicitly: placed wherever
        this PC places them, RAT-154), then: a first fill, a catch-up after new results, and a job that has
        nothing to do. Asserts what each job applied (fx.assert_applied); returns what each wrote and said, and
        the job log."""
        if tree.exists():
            shutil.rmtree(tree)
        shutil.copytree(pristine, tree)
        fx.with_workers(tree, workers)
        fx.with_spread(tree, 'auto')
        runs = []
        for step in ('fill', 'catch-up', 'again'):
            if step == 'catch-up':
                fx.write_results(tree, GAME, LAST_AFTER_NEW, version=2)
            code, said = fx.run_job(tree)
            fx.assert_applied(self, said, workers, require_placed=require_placed)
            runs.append((code, [line for line in said if not any(word in line for word in VARYING)],
                         fx.files_under(tree)))
        log = [{key: value for key, value in json.loads(line).items() if key not in LOG_VARYING}
               for line in (tree / research_job.JOB_LOG).read_text(encoding='ascii').splitlines()]
        return {'runs': runs, 'log': log}

    def test_one_two_and_four_workers_write_the_same(self):
        self.compare_counts(MORE_WORKERS)

    @unittest.skipUnless(all(fx.placing(count) for count in (8, 10)),
                         'needs a PC that places 8 and 10 workers (the 3900X; RAT-154 section 8.3 requires it there)')
    def test_eight_and_ten_placed_workers_write_the_same(self):
        self.compare_counts((8, 10), require_placed=True)

    def compare_counts(self, counts, require_placed: bool = False):
        """Every file, every line said (but the varying ones) and the job log of jobs at these counts, placed where
        this PC places them, against one worker: byte for byte."""
        tree = self.tree(variants=VARIANTS, name='same')
        pristine = self.root / 'pristine'
        shutil.copytree(tree, pristine)
        reference = self.run_counts(1, pristine, tree)
        codes = [code for code, _, _ in reference['runs']]
        self.assertEqual(codes, [1, 1, 1], 'the planted crash makes each job end "not cleanly"')
        self.assertGreater(len(reference['runs'][0][2]), 20)
        self.assertEqual(reference['runs'][2][2], reference['runs'][1][2], 'the third job wrote something')
        for workers in counts:
            with self.subTest(workers=workers):
                other = self.run_counts(workers, pristine, tree, require_placed)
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
        timing = [line for line in said if "methods' calculation time" in line]
        self.assertEqual(len(timing), 1, said)
        self.assertIn('E_901/TOY_A_V1', timing[0])
        logged = json.loads((tree / research_job.JOB_LOG).read_text(encoding='ascii').splitlines()[-1])
        self.assertEqual(logged['workers'], 2)
        figures = logged['method_seconds'][GAME]['E_901/TOY_A_V1']
        self.assertEqual(figures['calculations'], len(fx.list_lines(tree, 'E_901', 'TOY_A_V1')))
        self.assertIn(GAME, logged['dropped_seen'])
        again = fx.run_job(tree)[1]
        self.assertFalse(any("methods' calculation time" in line for line in again),
                         'a job with nothing to calculate said a methods\' time')
        self.assertNotIn('seconds', (tree / 'results/research').as_posix() + ''.join(
            path.read_text(encoding='ascii') for path in (tree / 'results/research').rglob('*.jsonl')))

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



class RepliesCheckedTests(fx.JobCase):
    """S2-C01: a reply that is not what the task should give is a failure of the workers, never of the method."""

    def run_planted(self, planted, workers: int) -> list:
        tree = self.tree(variants=('TOY_A_V1', ('TOY_B_V1', {'fail_at': [1149]})), name=f'{planted.__name__}_{workers}')
        fx.with_workers(tree, workers)
        original = research_job.ForecastFeed.TASK
        research_job.ForecastFeed.TASK = (__name__, planted.__name__)
        try:
            backup, calls = recorder()
            code, said = fx.run_job(tree, backup=backup)
        finally:
            research_job.ForecastFeed.TASK = original
        self.assertEqual(code, research_job.EXIT_WORKERS_FAILED, (planted.__name__, said))
        self.assertEqual(calls, [])
        self.assertEqual(fx.list_lines(tree, 'E_901', 'TOY_A_V1'), [], 'a line was written from a bad reply')
        return said

    def test_every_malformed_reply_stops_the_job_at_one_and_at_two_workers(self):
        for planted in PLANTED_REPLIES:
            for workers in (1, 2):
                with self.subTest(planted=planted.__name__, workers=workers):
                    self.run_planted(planted, workers)

    def test_a_good_planted_task_writes_as_the_real_one(self):
        tree = self.tree(variants=('TOY_A_V1',), name='good')
        original = research_job.ForecastFeed.TASK
        research_job.ForecastFeed.TASK = (__name__, '_good')
        try:
            self.assertEqual(fx.run_job(tree)[0], 0)
        finally:
            research_job.ForecastFeed.TASK = original

    def test_results_shared_wrongly_stop_the_job_even_after_a_good_job_in_the_same_process(self):
        changes = {'another version': lambda value: dataclasses.replace(value, version=value.version + 1),
                   'another last draw': lambda value: dataclasses.replace(value, last_draw=value.last_draw - 1),
                   'bytes changed': lambda value: dataclasses.replace(value, raw=value.raw + b'1161,x\n')}
        for name, change in changes.items():
            for workers in (1, 2):
                with self.subTest(change=name, workers=workers):
                    tree = self.tree(variants=('TOY_A_V1',), name=f'shared_{len(name)}_{workers}')
                    fx.with_workers(tree, workers)
                    pristine = self.root / f'pristine_{len(name)}_{workers}'
                    shutil.copytree(tree, pristine)
                    self.assertEqual(fx.run_job(tree)[0], 0)            # the same results, checked once already
                    shutil.rmtree(tree)
                    shutil.copytree(pristine, tree)
                    original = work_pool.Workers.share

                    def other_results(self, key, value, change=change):
                        if isinstance(value, forecast_engine.ResultsOnFile):
                            value = change(value)
                        original(self, key, value)
                    work_pool.Workers.share = other_results
                    try:
                        backup, calls = recorder()
                        code, said = fx.run_job(tree, backup=backup)
                    finally:
                        work_pool.Workers.share = original
                    self.assertEqual(code, research_job.EXIT_WORKERS_FAILED, said)
                    self.assertTrue(any('SnapshotRefused' in line for line in said), said)
                    self.assertEqual(fx.list_lines(tree, 'E_901', 'TOY_A_V1'), [])


class InterruptedWritingTests(fx.JobCase):
    """S2-C02: a stop between a line's bytes and its bookkeeping still syncs that list, and a failing sync never
    replaces a stop that is on its way."""

    def stop_after_append(self, kind: str, stop):
        """Patch append_line so that, after the first line of `kind` is appended, `stop` is raised; and sync_list
        so that it records what it syncs. Returns (the synced paths, a function that undoes both)."""
        original_append, original_sync, synced, done = lists.append_line, lists.sync_list, [], []

        def append(listed, body):
            line = original_append(listed, body)
            if body['line'] == kind and not done:
                done.append(listed.path)
                raise stop
            return line

        def sync(listed):
            synced.append(listed.path)
            original_sync(listed)
        lists.append_line, lists.sync_list = append, sync

        def undo():
            lists.append_line, lists.sync_list = original_append, original_sync
        return synced, done, undo

    def test_a_stop_after_a_forecasts_bytes_or_a_scores_bytes_still_syncs_that_list(self):
        for kind in (lists.TARGET_LINE, lists.SCORE_LINE):
            for workers in (1, 2):
                with self.subTest(kind=kind, workers=workers):
                    tree = self.tree(variants=('TOY_A_V1', 'TOY_B_V1'), name=f'stop_{kind}_{workers}')
                    fx.with_workers(tree, workers)
                    synced, done, undo = self.stop_after_append(kind, KeyboardInterrupt())
                    try:
                        code, said = fx.run_job(tree)
                    finally:
                        undo()
                    self.assertEqual(code, research_job.EXIT_STOPPED_BY_OWNER, said)
                    self.assertIn(done[0], synced, 'the list stopped part way was not synced')
                    self.assertEqual(fx.run_job(tree)[0], 0, 'the next job completes it')

    def test_a_failing_sync_does_not_replace_the_owners_stop_or_a_worker_failure(self):
        original = lists.sync_list

        def failing(listed):
            """The disk refuses a sync only while a stop is on its way (the case to prove); otherwise it syncs."""
            if sys.exc_info()[0] is not None:
                raise OSError('planted: the disk refused')
            original(listed)
        # The owner's stop only: whether a worker's death is seen while a list is open in the draw depends on
        # timing; sync_touched itself treats every stop on its way alike (its own test below covers that).
        cases = (('stop', None, research_job.EXIT_STOPPED_BY_OWNER),)
        for name, plant, expected in cases:
            with self.subTest(case=name):
                tree = self.tree(variants=('TOY_A_V1', 'TOY_B_V1'), name=f'sync_{name}')
                fx.with_workers(tree, 2)
                if plant:
                    path = fx.method_folder(tree, 'E_901', 'TOY_B_V1') / 'method.py'
                    path.write_text(path.read_text(encoding='ascii') + plant, encoding='ascii')

                def stop(label):
                    if name == 'stop' and label == 'forecast line written':
                        raise KeyboardInterrupt
                backup, calls = recorder()
                lists.sync_list = failing
                try:
                    code, said = fx.run_job(tree, checkpoint=stop, backup=backup)
                finally:
                    lists.sync_list = original
                self.assertEqual(code, expected, said)
                self.assertEqual(calls, [], 'a backup was made')
                self.assertTrue(any('may not be on the disk yet' in line for line in said), said)


class StopWhileSyncingTests(fx.JobCase):
    """S2-R02: a Ctrl+C while the lists are being synced never leaves a list untried."""

    def run_with_sync(self, tree: Path, sync_fault) -> tuple:
        original, tried = lists.sync_list, []

        def sync(listed):
            tried.append(listed.path)
            sync_fault(len(tried))
            original(listed)
        lists.sync_list = sync
        try:
            backup, calls = recorder()
            code, said = fx.run_job(tree, backup=backup)
        finally:
            lists.sync_list = original
        return code, said, tried, calls

    def test_the_first_ctrl_c_during_syncing_still_tries_every_list(self):
        tree = self.tree(variants=('TOY_A_V1', 'TOY_B_V1'))
        fx.with_workers(tree, 2)

        def first_call(count):
            if count == 1:
                raise KeyboardInterrupt
        code, said, tried, calls = self.run_with_sync(tree, first_call)
        self.assertEqual(code, research_job.EXIT_STOPPED_BY_OWNER, said)
        self.assertEqual(len(tried), 3, 'the list cut short is tried once more, then the other')
        self.assertEqual(len(set(tried)), 2, 'a list was left untried after the Ctrl+C')
        self.assertEqual(calls, [])

    def test_a_ctrl_c_while_a_worker_failure_is_on_its_way_changes_nothing(self):
        tree = self.tree(variants=('TOY_A_V1', 'TOY_B_V1'))
        path = fx.method_folder(tree, 'E_901', 'TOY_B_V1') / 'method.py'
        path.write_text(path.read_text(encoding='ascii') + DIES_IN_A_WORKER.replace('@@AT@@', '1150'),
                        encoding='ascii')
        fx.with_workers(tree, 2)
        def while_stopping(count):
            if sys.exc_info()[0] is not None:
                raise KeyboardInterrupt
        code, said, tried, calls = self.run_with_sync(tree, while_stopping)
        self.assertEqual(code, research_job.EXIT_WORKERS_FAILED, said)
        self.assertEqual(calls, [])

    def direct(self, pending, faults: dict) -> tuple:
        """Call sync_touched on lists a, b and c with `pending` on its way; faults: {call number: exception}.
        Returns (what was tried, what was warned, what it raised or None)."""
        class Listed:
            def __init__(self, name):
                self.path = Path(name)
        warned, tried = [], []

        class JobLike:
            def warn(self, text, kind=''):
                warned.append(text)
        original = lists.sync_list

        def sync(listed):
            tried.append(listed.path.name)
            if len(tried) in faults:
                raise faults[len(tried)]
        lists.sync_list = sync
        try:
            research_job.sync_touched(JobLike(), [Listed('a'), Listed('b'), Listed('c')], pending)
            raised = None
        except BaseException as error:
            raised = error
        finally:
            lists.sync_list = original
        return tried, warned, raised

    def test_sync_touched_against_what_is_on_its_way(self):
        ctrl_c = KeyboardInterrupt()
        # The first Ctrl+C during an ordinary fault's syncing: every list tried (a again), then the Ctrl+C.
        tried, warned, raised = self.direct(RuntimeError('fault'), {1: ctrl_c})
        self.assertEqual((tried, warned), (['a', 'a', 'b', 'c'], []))
        self.assertIs(type(raised), KeyboardInterrupt)
        # The same with nothing on its way.
        self.assertIs(type(self.direct(None, {2: ctrl_c})[2]), KeyboardInterrupt)
        # A whole-job stop on its way: a Ctrl+C here changes nothing.
        for pending in (KeyboardInterrupt(), work_pool.PoolFatal('x'), work_pool.WorkersNotGone('y')):
            tried, warned, raised = self.direct(pending, {1: ctrl_c, 3: OSError('disk')})
            self.assertEqual((tried, raised), (['a', 'a', 'b', 'c'], None))
            self.assertEqual(len(warned), 1)
        # A sync cut short twice is said, never claimed durable.
        tried, warned, raised = self.direct(work_pool.PoolFatal('x'), {1: ctrl_c, 2: ctrl_c})
        self.assertEqual(tried, ['a', 'a', 'b', 'c'])
        self.assertTrue(warned and 'a: its last lines may not be on the disk yet' in warned[0], warned)
        # Ordinary sync failures: raised with nothing on its way, only said when a fault is on its way.
        self.assertIs(type(self.direct(None, {2: OSError('disk')})[2]), OSError)
        tried, warned, raised = self.direct(RuntimeError('fault'), {2: OSError('disk')})
        self.assertEqual((raised, len(warned)), (None, 1))

    def test_a_ctrl_c_while_an_ordinary_faults_lists_are_synced_stops_the_whole_job(self):
        tree = self.tree(variants=('TOY_A_V1', 'TOY_B_V1'))
        fx.write_results(tree, 'OZLOTTO', fx.get_profile('OZLOTTO').first_draw + 12)
        for name in ('TOY_A_V1', 'TOY_B_V1'):
            folder = fx.method_folder(tree, 'E_901', name)
            declaration = json.loads((folder / 'VARIANT.json').read_text(encoding='ascii'))
            declaration['games'] = [GAME, 'OZLOTTO']
            declaration['minimum_earlier_draws'] = {GAME: 3, 'OZLOTTO': 3}
            (folder / 'VARIANT.json').write_text(json.dumps(declaration, indent=2) + '\n', encoding='ascii')
        fx.with_workers(tree, 2)
        original_append, original_sync, events = lists.append_line, lists.sync_list, []

        def append(listed, body):
            line = original_append(listed, body)
            if body['line'] == lists.TARGET_LINE and not events:
                events.append('fault')
                raise RuntimeError('planted parent-side fault after a line was appended')
            return line

        def sync(listed):
            if events == ['fault']:
                events.append('ctrl+c')
                raise KeyboardInterrupt
            original_sync(listed)
        lists.append_line, lists.sync_list = append, sync
        try:
            backup, calls = recorder()
            code, said = fx.run_job(tree, games=(GAME, 'OZLOTTO'), backup=backup)
        finally:
            lists.append_line, lists.sync_list = original_append, original_sync
        self.assertEqual(events, ['fault', 'ctrl+c'])
        self.assertEqual(code, research_job.EXIT_STOPPED_BY_OWNER, said)
        self.assertEqual(calls, [], 'a backup was made')
        self.assertFalse((tree / research_job.JOB_LOG).exists(), 'a job-log line was written')
        self.assertEqual(fx.list_lines(tree, 'E_901', 'TOY_A_V1', game_id='OZLOTTO'), [], 'the next game was worked')


class LateStopAndLockTests(fx.JobCase):

    def test_a_stop_during_the_backup_says_what_was_done(self):
        tree = self.tree(variants=('TOY_A_V1',))

        def backup(settings, why, moment, selection):
            raise KeyboardInterrupt
        code, said = fx.run_job(tree, backup=backup)
        self.assertEqual(code, research_job.EXIT_STOPPED_BY_OWNER)
        self.assertIn('the job log line was written; the backup after the job was begun', said[-1])
        self.assertTrue((tree / research_job.JOB_LOG).exists())

    def test_a_stop_in_the_closing_lines_after_a_failed_backup_says_it_was_not_made(self):
        tree = self.tree(variants=('TOY_A_V1',))

        def backup(settings, why, moment, selection):
            raise RuntimeError('planted: the backup folder is full')
        stopped, said = [], []

        def say(line):
            said.append(line)
            if line.startswith('RESEARCH JOB - END') and not stopped:
                stopped.append(line)
                raise KeyboardInterrupt
        with fx.ImportPath(tree):
            code = research_job.run(tree, (GAME,), no_update=True, now=lambda: fx.FIXED_TIME, say=say, backup=backup,
                                    update=fx.never_the_real_updater)
        self.assertEqual(code, research_job.EXIT_STOPPED_BY_OWNER)
        self.assertIn('the backup after the job was NOT made', said[-1])

    def test_a_stop_in_the_closing_lines_of_a_worker_failure_says_what_was_done(self):
        tree = self.tree(variants=('TOY_A_V1', 'TOY_B_V1'))
        path = fx.method_folder(tree, 'E_901', 'TOY_B_V1') / 'method.py'
        path.write_text(path.read_text(encoding='ascii') + DIES_IN_A_WORKER.replace('@@AT@@', '1150'),
                        encoding='ascii')
        fx.with_workers(tree, 2)
        stopped, said = [], []

        def say(line):
            said.append(line)
            if line.startswith('RESEARCH JOB - END') and not stopped:
                stopped.append(line)
                raise KeyboardInterrupt
        with fx.ImportPath(tree):
            code = research_job.run(tree, (GAME,), no_update=True, now=lambda: fx.FIXED_TIME, say=say,
                                    backup=fx.backup_left_out, update=fx.never_the_real_updater)
        self.assertEqual(code, research_job.EXIT_STOPPED_BY_OWNER)
        self.assertIn('the worker processes had failed (see above); the job log line was written', said[-1])

    def test_a_lock_that_cannot_be_read_is_kept(self):
        self.assertFalse(tree_lock.marked_kept(self.root / 'no such lock'))
        (self.root / 'a folder, not a file').mkdir()
        self.assertTrue(tree_lock.marked_kept(self.root / 'a folder, not a file'))

    def test_an_unproved_end_under_an_installs_lock_keeps_it_even_if_nothing_can_be_said(self):
        tree = self.tree(variants=('TOY_A_V1',))
        fx.with_workers(tree, 2)
        original = work_pool.Workers._release

        def unproved(self):
            original(self)
            raise work_pool.WorkersNotGone('planted: worker 1 (process 0) could not be proved to have ended.')

        def say(line):
            if 'LOCK IS KEPT' in line:
                raise OSError('planted: the output is closed')
        path = tree / 'records' / 'TREE.lock'
        work_pool.Workers._release = unproved
        try:
            with tree_lock.FileLock(path, 'install', 'now') as held:
                with fx.ImportPath(tree):
                    code = research_job.run(tree, (GAME,), no_update=True, now=lambda: fx.FIXED_TIME, say=say,
                                            backup=fx.backup_left_out, update=fx.never_the_real_updater,
                                            under_lock=held.key)
        finally:
            work_pool.Workers._release = original
        self.assertEqual(code, tree_lock.EXIT_LOCK_KEPT)
        self.assertTrue(path.exists(), 'the install released its lock')
        self.assertIn(tree_lock.KEPT_MARK, path.read_text(encoding='ascii'))


if __name__ == '__main__':
    unittest.main()
