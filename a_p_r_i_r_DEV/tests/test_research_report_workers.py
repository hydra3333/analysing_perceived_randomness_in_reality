"""Tests of the ranking reports made with the workers (the multiprocessing design, RAT-140, slice S5: Part D).

What this file is for
    A run's draws are made as bytes by report_draws.make_draw, in the workers (or in the job at one worker), and
    written by the job, in today's order. These tests prove that Run_Reports.bat writes the same files and says
    the same at one, two and four workers; that a draw's or a format's failure in a worker has the scope it has in
    one process; that a reply which is not a draw's reply, a worker whose inputs are not the job's and a worker that
    dies are failures of the workers (exit 3; what was written stands; the next run completes the reports); that
    the owner's Ctrl+C and a worker not proved ended have their endings; and that the draws are timed (entry 681),
    the time kept however the run ends.

Which part of the design it tests
    doc/Predictive_Randomness_Multiprocessing_Design_v0_3.md sections 5.1 to 5.5, 6.2 to 6.5 (Part D).

Which of the project's own modules it uses
    reporting.report_draws, reporting.report_job, research.work_pool, research.research_job, and the fixtures.
"""
from __future__ import annotations

import copy
import json
import multiprocessing
import os
import shutil
import unittest

import research_fixtures as fx
from infrastructure.shared import tree_lock
from reporting import report_draws, report_job
from research import research_job, work_pool
from research.work_pool import PoolFatal, Reply

GAME = fx.GAME
HERE = 'test_research_report_workers'
ALL_WORKBOOKS = report_job.Request(mode=report_job.ALL, workbooks=True)
# Lines whose words differ between runs by their nature (times; the workers' own progress lines).
# Two workers, and four where the PC has the processors (the setting allows at most the usable processors).
MORE_WORKERS = sorted({2, min(4, work_pool.usable_processors())})
VARYING = ('calculation time', ' calculated, ', 'Waiting for the workers', ': seconds: reading ',
           'WORKERS: ', 'AVAILABLE: ', 'REQUESTED: ', 'APPLIED: ')       # and the start lines (RAT-154)


def real(*arguments):
    return report_draws.draw_task(*arguments)


def fails_in_the_ordinary_way(*arguments):
    """Draw 1150's table fails; draw 1152's text fails at its second file; every other draw as it is."""
    reply = real(*arguments)
    draw = arguments[1]
    if draw == 1150:
        return dict(reply, failure=f'{GAME} draw 1150, every format: ValueError: planted', kinds={})
    if draw == 1152 and 'text' in reply['kinds']:
        part = reply['kinds']['text']
        reply['kinds']['text'] = dict(part, files=part['files'][:1], failed_name=part['files'][1][0],
                                      failure=f'{GAME} draw 1152, text: ValueError: planted')
    return reply


def empty_workbook_failure_at_1155(*arguments):
    """Draw 1155's workbook comes back with no file and an empty failure: not a draw's reply."""
    reply = real(*arguments)
    if arguments[1] == 1155 and 'workbooks' in reply['kinds']:
        reply['kinds']['workbooks'] = dict(reply['kinds']['workbooks'], files=[], failure='')
    return reply


def another_draw(*arguments):
    return dict(real(*arguments), draw=arguments[1] + 1)


def dies_in_a_worker(*arguments):
    """A worker given draw 1153 or later ends at once (the job's own process never does)."""
    if multiprocessing.parent_process() is not None and arguments[1] >= 1153:
        os._exit(7)
    return real(*arguments)


def reads_another_identity(*arguments):
    """In a worker, what was shared is altered before the inputs are read: the worker must refuse."""
    token = arguments[0]
    if multiprocessing.parent_process() is not None and token not in report_draws._INPUTS:
        given = work_pool._SHARED[token]
        work_pool._SHARED[token] = dict(given, identity=dict(given['identity'], game='ANOTHER'))
    return real(*arguments)


class Planted:
    """Use a planted draw task for the length of a `with` block."""

    def __init__(self, function):
        self.function = function

    def __enter__(self):
        self.original = report_draws.DRAW_TASK
        report_draws.DRAW_TASK = (HERE, self.function.__name__)

    def __exit__(self, *exc):
        report_draws.DRAW_TASK = self.original


def run_reports(tree, request=ALL_WORKBOOKS, say=None) -> tuple:
    """Run_Reports.bat's program for the test game at the fixed time. Returns (exit code, lines said)."""
    said = []
    with fx.ImportPath(tree):
        code = report_job.run_reports(tree, (GAME,), request, now=lambda: fx.FIXED_TIME,
                                      say=say or said.append)
    return code, said


def steady(said) -> list:
    return [line for line in said if not any(word in line for word in VARYING)]


class ReportsWithWorkersTests(fx.JobCase):

    def setUp(self):
        super().setUp()
        self.place = self.tree(variants=('TOY_A_V1', 'TOY_B_V1', ('TOY_C_V1', {'rotate': 5})), name='reports')
        self.assertEqual(fx.run_job(self.place)[0], 0)
        self.pristine = self.root / 'pristine'
        shutil.copytree(self.place, self.pristine)

    def fresh(self, workers: int):
        """The pristine tree back at its place (the reports name the tree's folder), with `workers` set and
        spread = auto (explicitly: placed wherever this PC places them, RAT-154)."""
        shutil.rmtree(self.place)
        shutil.copytree(self.pristine, self.place)
        fx.with_workers(self.place, workers)
        fx.with_spread(self.place, 'auto')
        return self.place

    def reference(self, request=ALL_WORKBOOKS) -> tuple:
        """(exit code, steady lines said, files) of a run in one process."""
        tree = self.fresh(1)
        code, said = run_reports(tree, request)
        fx.assert_applied(self, said, 1)
        return code, steady(said), fx.files_under(tree)

    def test_one_two_and_four_workers_write_the_same_and_say_the_same(self):
        self.compare_counts(MORE_WORKERS)

    @unittest.skipUnless(all(fx.placing(count) for count in (8, 10)),
                         'needs a PC that places 8 and 10 workers (the 3900X; RAT-154 section 8.3 requires it there)')
    def test_eight_and_ten_placed_workers_write_the_same_and_say_the_same(self):
        self.compare_counts((8, 10), require_placed=True)

    def compare_counts(self, counts, require_placed: bool = False):
        """Every report file and every line said (but the varying ones) at these counts, placed where this PC
        places them, against one worker: byte for byte."""
        code, said, files = self.reference()
        self.assertEqual(code, report_job.EXIT_DONE, said)
        self.assertGreater(sum(name.endswith('.xlsx') for name in files), 10)
        for workers in counts:
            with self.subTest(workers=workers):
                tree = self.fresh(workers)
                mine, words = run_reports(tree)
                fx.assert_applied(self, words, workers, require_placed=require_placed)
                self.assertEqual(mine, code)
                self.assertEqual(steady(words), said)
                self.assertEqual(fx.files_under(tree), files)
                lines = [line for line in words if "ranking reports' calculation time" in line]
                self.assertEqual(len(lines), 1, words)
                self.assertIn('14 draws', lines[0])
                again, words = run_reports(tree)            # a run that changes nothing writes nothing
                fx.assert_applied(self, words, workers, require_placed=require_placed)
                self.assertEqual(again, code)
                self.assertEqual(fx.files_under(tree), files)
                self.assertTrue(any('0 ranking files written' in line for line in words), words)

    def test_a_draws_or_a_formats_failure_in_a_worker_has_its_scope_and_the_same_words(self):
        with Planted(fails_in_the_ordinary_way):
            tree = self.fresh(1)
            code, said = run_reports(tree)
            files = fx.files_under(tree)
            self.assertEqual(code, report_job.EXIT_INCOMPLETE, said)
            self.assertTrue(any('draw 1150, every format: ValueError: planted' in line for line in said), said)
            self.assertTrue(any('draw 1152, text: ValueError: planted' in line for line in said), said)
            self.assertFalse(any('/d01152/' in name and name.endswith('.txt') for name in files),
                             'a text file of the draw whose text failed was left')
            self.assertTrue(any('/d01152/' in name and name.endswith('.csv') for name in files))
            self.assertTrue(any("ranking reports' calculation time" in line for line in said), said)
            tree = self.fresh(2)
            mine, words = run_reports(tree)
        self.assertEqual(mine, code)
        self.assertEqual(steady(words), steady(said))
        self.assertEqual(fx.files_under(tree), files)
        inventory = json.loads((tree / 'results/research' / GAME / 'reports/REPORT_INVENTORY.json').read_text())
        self.assertEqual(sorted(inventory['pending']), [1150, 1152])

    def failure_of_the_workers(self, planted, *words) -> list:
        """Run with a planted task at two workers: exit 3, the lock released; then an ordinary run completes the
        reports as a run in one process makes them. Returns what the failed run said."""
        _, _, files = self.reference()
        tree = self.fresh(2)
        with Planted(planted):
            code, said = run_reports(tree)
        self.assertEqual(code, report_job.EXIT_WORKERS_FAILED, said)
        self.assertIn('THE RUN STOPPED: its worker processes failed', said[-1])
        for word in words:
            self.assertIn(word, said[-1])
        self.assertFalse((tree / 'records' / 'TREE.lock').exists(), 'the lock was not released')
        code, again = run_reports(tree)
        self.assertEqual(code, report_job.EXIT_DONE, again)
        self.assertEqual(fx.files_under(tree), files)
        return said

    def test_a_reply_for_another_draw_stops_the_run(self):
        self.failure_of_the_workers(another_draw, 'not well formed')

    def test_an_empty_workbook_failure_stops_the_run_before_that_draw_is_written_at_one_worker_and_two(self):
        _, _, files = self.reference()
        for workers in (1, 2):
            with self.subTest(workers=workers):
                tree = self.fresh(workers)
                with Planted(empty_workbook_failure_at_1155):
                    code, said = run_reports(tree)
                self.assertEqual(code, report_job.EXIT_WORKERS_FAILED, said)
                self.assertFalse((tree / 'results/research' / GAME / 'reports/rankings/d01155').exists(),
                                 'a file of the draw whose reply failed was written')
                inventory = json.loads((tree / 'results/research' / GAME / 'reports/REPORT_INVENTORY.json')
                                       .read_text())
                self.assertIn(1155, inventory['pending'])
                self.assertFalse((tree / 'records' / 'TREE.lock').exists())
                self.assertEqual(run_reports(tree)[0], report_job.EXIT_DONE)
                self.assertEqual(fx.files_under(tree), files)

    def test_the_ending_is_3_however_its_closing_lines_fail(self):
        for raised in (OSError('planted: the console is gone'), KeyboardInterrupt()):
            for line in ("ranking reports' calculation time", 'THE RUN STOPPED'):
                with self.subTest(raised=type(raised).__name__, line=line):
                    tree = self.fresh(2)
                    logged = (tree / research_job.JOB_LOG).read_bytes()      # the research job's, from setUp
                    said = []

                    def say(words, raised=raised, line=line):
                        if line in words and not any(line in old for old in said):
                            said.append(words)
                            raise raised
                        said.append(words)
                    with Planted(dies_in_a_worker):
                        code, _ = run_reports(tree, say=say)
                    self.assertEqual(code, report_job.EXIT_WORKERS_FAILED, said)
                    self.assertTrue(any(line in words for words in said), said)
                    self.assertFalse((tree / 'records' / 'TREE.lock').exists(), 'the lock was not released')
                    self.assertEqual((tree / research_job.JOB_LOG).read_bytes(), logged, 'a job-log line was written')

    def test_a_worker_that_dies_stops_the_run_and_the_draws_received_are_timed(self):
        said = self.failure_of_the_workers(dies_in_a_worker, 'exit code 7')
        lines = [line for line in said if "ranking reports' calculation time" in line]
        self.assertEqual(len(lines), 1, said)                # the draws before 1153 were received
        self.assertTrue(any(f'{count} draws' in lines[0] for count in range(1, 7)), lines)

    def test_a_worker_whose_inputs_are_not_the_jobs_stops_the_run(self):
        self.failure_of_the_workers(reads_another_identity, 'is not the science the job holds')

    def test_the_owners_stop_ends_the_run_and_releases_the_lock(self):
        tree = self.fresh(2)
        said = []

        def say(line):
            said.append(line)
            if line.startswith(f'{GAME}: reports made'):
                raise KeyboardInterrupt
        code, _ = run_reports(tree, say=say)
        self.assertEqual(code, report_job.EXIT_STOPPED_BY_OWNER, said)
        self.assertIn('stopped by the owner', said[-1])
        self.assertFalse((tree / 'records' / 'TREE.lock').exists())

    def test_a_worker_not_proved_gone_keeps_the_lock(self):
        tree = self.fresh(2)
        original = work_pool.Workers._release

        def unproved(self):
            original(self)
            raise work_pool.WorkersNotGone('planted: worker 1 (process 0) could not be proved to have ended.')
        work_pool.Workers._release = unproved
        try:
            code, said = run_reports(tree)
        finally:
            work_pool.Workers._release = original
        self.assertEqual(code, tree_lock.EXIT_LOCK_KEPT, said)
        self.assertTrue((tree / 'records' / 'TREE.lock').exists(), 'the lock was released')
        self.assertIn('LOCK IS KEPT', said[-1])

    def test_a_worker_refuses_inputs_that_are_not_the_jobs(self):
        records, _ = report_job.load_game(self.place, GAME)
        from research import science_identity
        identity = science_identity.read_identity(self.place, GAME)
        token = report_draws.share_token(GAME, 'test')
        work_pool._SHARED[token] = {'tree_root': str(self.place), 'game_id': GAME, 'role': 'DEV',
                                    'identity': identity}
        try:
            got, _ = report_draws.inputs_of(token)
            self.assertEqual(got.role, 'DEV')
            self.assertEqual(len(got.states), len(records.states))
            report_draws.forget(token)
            changed = copy.deepcopy(identity)
            changed['methods'][0]['scores'][0] += 1
            work_pool._SHARED[token] = dict(work_pool._SHARED[token], identity=changed)
            with self.assertRaises(report_draws.ReportInputsRefused):
                report_draws.inputs_of(token)
        finally:
            work_pool._SHARED.pop(token, None)
            report_draws.forget(token)


def a_reply() -> tuple:
    """A well-formed reply of draw 1160 asking every kind, and the names asked."""
    names = {'tables': ['t1', 't2', 't3'], 'text': ['x1', 'x2'], 'workbooks': ['w']}
    value = {'draw': 1160, 'seconds': 0.5, 'rows_seconds': 0.1, 'failure': None,
             'kinds': {kind: {'files': [(name, b'data') for name in found], 'failed_name': None, 'failure': None,
                              'seconds': 0.1} for kind, found in names.items()}}
    return value, names


def changed(change):
    value, names = a_reply()
    change(value)
    return value, names


MALFORMED = {
    'not a dict': lambda value: value.clear(),
    'another draw': lambda value: value.update(draw=1161),
    'a whole-number time': lambda value: value.update(seconds=1),
    'a negative time': lambda value: value.update(rows_seconds=-0.5),
    'a failure with kinds': lambda value: value.update(failure='planted'),
    'a failure not a text': lambda value: value.update(failure=7, kinds={}),
    'a kind missing': lambda value: value['kinds'].pop('text'),
    'a kind more': lambda value: value['kinds'].update(more=value['kinds']['text']),
    'a file missing': lambda value: value['kinds']['tables'].update(files=value['kinds']['tables']['files'][:2]),
    'a file more': lambda value: value['kinds']['text']['files'].append(('x3', b'data')),
    'a name out of order': lambda value: value['kinds']['tables']['files'].reverse(),
    'a text not bytes': lambda value: value['kinds']['text'].update(files=[('x1', 'data'), ('x2', b'data')]),
    'a file as a list': lambda value: value['kinds']['text'].update(files=[['x1', b'data'], ('x2', b'data')]),
    'a failure at another name': lambda value: value['kinds']['text'].update(
        files=[('x1', b'data')], failed_name='x1', failure='planted'),
    'a failure with every file': lambda value: value['kinds']['text'].update(failed_name='x3', failure='planted'),
    'a failure without its name': lambda value: value['kinds']['text'].update(files=[], failure='planted'),
    'a workbook failure with its file': lambda value: value['kinds']['workbooks'].update(failure='planted'),
    'a workbook with a failed name': lambda value: value['kinds']['workbooks'].update(failed_name='w'),
    'no workbook and no failure': lambda value: value['kinds']['workbooks'].update(files=[]),
    'an extra key': lambda value: value.update(extra=1),
    'a key not a text': lambda value: value.update({1: 'x'}),
    'a key of a kind not a text': lambda value: value['kinds']['text'].update({2: 'x'}),
    'an empty draw failure': lambda value: value.update(failure='', kinds={}),
    'an empty text failure': lambda value: value['kinds']['text'].update(files=[('x1', b'data')], failed_name='x2',
                                                                         failure=''),
    'an empty workbook failure': lambda value: value['kinds']['workbooks'].update(files=[], failure=''),
    'a file of no bytes': lambda value: value['kinds']['tables']['files'].__setitem__(1, ('t2', b'')),
    'a workbook of no bytes': lambda value: value['kinds']['workbooks'].update(files=[('w', b'')]),
}


class DrawRepliesCheckedTests(unittest.TestCase):

    def test_well_formed_replies_are_accepted(self):
        for change in (lambda value: None,
                       lambda value: value.update(failure='planted', kinds={}),
                       lambda value: value['kinds']['text'].update(files=[('x1', b'data')], failed_name='x2',
                                                                   failure='planted'),
                       lambda value: value['kinds']['workbooks'].update(files=[], failure='planted')):
            value, names = changed(change)
            self.assertIs(report_job.check_draw_reply(Reply(True, value), 1160, names), value)

    def test_every_malformed_reply_is_a_failure_of_the_workers(self):
        for words, change in MALFORMED.items():
            value, names = changed(change)
            with self.subTest(words), self.assertRaises(PoolFatal):
                report_job.check_draw_reply(Reply(True, value if value else 'not a reply'), 1160, names)
        with self.assertRaises(PoolFatal):
            report_job.check_draw_reply(Reply(False, None, 'ReportInputsRefused', 'planted'), 1160, a_reply()[1])


class JobReportDrawsTests(fx.JobCase):

    def test_a_job_says_and_logs_its_draws_time_and_keeps_it_when_a_worker_dies(self):
        tree = self.tree(variants=('TOY_A_V1', 'TOY_B_V1'), name='job')
        fx.with_workers(tree, 2)
        self.assertEqual(fx.run_job(tree)[0], 0)
        fx.write_results(tree, GAME, fx.LAST_AFTER_NEW, version=2)
        pristine = self.root / 'job_pristine'
        shutil.copytree(tree, pristine)
        code, said = fx.run_job(tree)
        self.assertEqual(code, 0, said)
        lines = [line for line in said if "ranking reports' calculation time" in line]
        self.assertEqual(len(lines), 1, said)
        self.assertIn('6 draws', lines[0])
        logged = json.loads((tree / research_job.JOB_LOG).read_text(encoding='ascii').splitlines()[-1])
        self.assertEqual(logged['report_seconds'][GAME]['draws'], 6)
        files = fx.files_under(tree)
        shutil.rmtree(tree)
        shutil.copytree(pristine, tree)
        with Planted(dies_in_a_worker):
            code, said = fx.run_job(tree)
        self.assertEqual(code, research_job.EXIT_WORKERS_FAILED, said)
        logged = json.loads((tree / research_job.JOB_LOG).read_text(encoding='ascii').splitlines()[-1])
        self.assertEqual(logged['how'], 'stopped: the worker processes failed (pool-fatal)')
        self.assertLess(logged['report_seconds'][GAME]['draws'], 6)
        self.assertEqual(fx.run_job(tree)[0], 0)
        self.assertEqual(fx.files_under(tree), files)


if __name__ == '__main__':
    unittest.main()
