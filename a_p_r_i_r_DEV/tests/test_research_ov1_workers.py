"""Tests of the OV-1 series made with the job's workers (the multiprocessing design, RAT-140, slice S3: Part B).

What this file is for
    A draw's OV-1 line is made in three steps (ov1_ledger.prepare_line in the job, factors in a worker,
    finish_line in the job, in draw order). These tests prove that the lines are the same at one worker and at
    two, that faults take effect in the order of a one-process job (a kernel refusal at an earlier draw before a
    draw that cannot be prepared; the second series stopping at its blocked draw), that a reply which is not a
    factor reply is a failure of the workers, and that a job whose worker dies while the series are made leaves
    the series files as they were.

Which part of the design it tests
    doc/Predictive_Randomness_Multiprocessing_Design_v0_3.md sections 3.2 to 3.5, and 6.2 for Part B.

Which of the project's own modules it uses
    research.ov1_ledger, research.ov1_numeric, research.work_pool, research.research_job, and the fixtures.
"""
from __future__ import annotations

import dataclasses
import json
import multiprocessing
import os
import types
import unittest

import research_fixtures as fx
from research import ov1_ledger, research_job, work_pool
from research import ov1_numeric as kernel
from research.game_state import TargetFacts
from research.work_pool import PoolFatal, Workers

GAME = fx.GAME
HERE = 'test_research_ov1_workers'
DRAWS = list(range(1200, 1212))


def drawn(draw: int) -> list:
    """Seven invented main numbers for a draw."""
    return [(2 * draw + 5 * k) % 35 + 1 for k in range(7)]


def member(identity: str, shift: int):
    """A stand-in for one method's records over DRAWS: a TOP and a WORST seven for each draw, scored."""
    state = types.SimpleNamespace(variant=types.SimpleNamespace(identity=identity), held=False, targets={},
                                  score_contents={})
    for draw in DRAWS:
        top = [(shift * draw + k) % 35 + 1 for k in range(7)]
        worst = [(shift * draw + 7 + k) % 35 + 1 for k in range(7)]
        state.targets[draw] = TargetFacts(status='FORECAST', reason=None, content_digest='d' * 64,
                                          sets={'MAIN': {'top': tuple(top), 'worst': tuple(worst)}},
                                          view_digest='v' * 64, result_on_file=False, rerun=None, role='PROD')
        state.score_contents[draw] = {'matches': {'MAIN': {'top': len(set(top) & set(drawn(draw))),
                                                           'worst': len(set(worst) & set(drawn(draw)))}}}
    return state


def series(workers, blocked_at: int | None = None, cancelling: bool = False) -> tuple:
    """ov1_ledger.series_lines over DRAWS for two methods; at blocked_at the second has no line for the draw. With
    cancelling, the second's TOP and WORST are the first's swapped, so every weight is zero."""
    first, second = member('E_901/A', 1), member('E_901/B', 3)
    if cancelling:
        second = member('E_901/B', 1)
        for draw, facts in list(second.targets.items()):
            sets = {'MAIN': {'top': facts.sets['MAIN']['worst'], 'worst': facts.sets['MAIN']['top']}}
            second.targets[draw] = dataclasses.replace(facts, sets=sets)
            matches = second.score_contents[draw]['matches']['MAIN']
            second.score_contents[draw] = {'matches': {'MAIN': {'top': matches['worst'], 'worst': matches['top']}}}
    if blocked_at is not None:
        del second.targets[blocked_at]
    return ov1_ledger.series_lines(GAME, DRAWS, lambda draw: [first, second], drawn, workers, 'OV-1 test')


def real(draw, weights, x):
    return ov1_ledger.factors(draw, weights, x)


def refuses_at_1203(draw, weights, x):
    """A planted factors: the kernel 'refuses' at draw 1203."""
    return {'draw': draw, 'seconds': 0.0, 'refused': 'planted: no bound'} if draw == 1203 else real(draw, weights, x)


def not_a_reply(draw, weights, x):
    return None if draw == 1202 else real(draw, weights, x)


def another_draw(draw, weights, x):
    return dict(real(draw, weights, x), draw=draw + 1) if draw == 1202 else real(draw, weights, x)


def float_variance(draw, weights, x):
    reply = real(draw, weights, x)
    return dict(reply, variance=[float(v) for v in reply['variance']]) if 'variance' in reply else reply


def too_few_factors(draw, weights, x):
    reply = real(draw, weights, x)
    return dict(reply, log_factors=reply['log_factors'][:-1]) if 'log_factors' in reply else reply


def a_true_among_the_factors(draw, weights, x):
    reply = real(draw, weights, x)
    return dict(reply, log_factors=[True] + reply['log_factors'][1:]) if 'log_factors' in reply else reply


def no_seconds(draw, weights, x):
    reply = real(draw, weights, x)
    reply.pop('seconds')
    return reply


def whole_number_seconds(draw, weights, x):
    return dict(real(draw, weights, x), seconds=1)


def one_and_more(draw, weights, x):
    return dict(real(draw, weights, x), factor_is_one=True)


def raises_something_else(draw, weights, x):
    raise RuntimeError('planted: not a refusal of the kernel')


def dies_in_a_worker(draw, weights, x):
    """A planted factors: a worker process making the table of the third draw it is given ends at once."""
    if multiprocessing.parent_process() is not None and draw >= fx.FIRST_TOY_TARGET + 2:
        os._exit(7)
    return real(draw, weights, x)


def refusal_for_another_draw(draw, weights, x):
    """A planted factors: at draw 1203 a refusal that names draw 1204."""
    return {'draw': draw + 1, 'seconds': 0.0, 'refused': 'planted'} if draw == 1203 else real(draw, weights, x)


def false_factor_one(draw, weights, x):
    """A planted factors: 'exactly 1' for weights whose variance is not zero."""
    return {'draw': draw, 'seconds': 0.0, 'factor_is_one': True}


def wrong_variance(draw, weights, x):
    reply = real(draw, weights, x)
    return dict(reply, variance=[reply['variance'][0] + 1, reply['variance'][1]]) if 'variance' in reply else reply


def zero_variance_with_factors(draw, weights, x):
    reply = real(draw, weights, x)
    return dict(reply, variance=[0, 1]) if 'variance' in reply else reply


def negative_variance(draw, weights, x):
    reply = real(draw, weights, x)
    return dict(reply, variance=[-reply['variance'][0], reply['variance'][1]]) if 'variance' in reply else reply


def positive_variance_for_cancelling_weights(draw, weights, x):
    reply = real(draw, weights, x)
    return {'draw': draw, 'seconds': 0.0, 'variance': [28, 5], 'log_factors': [0] * 6} if reply.get(
        'factor_is_one') else reply


MALFORMED = (not_a_reply, another_draw, float_variance, too_few_factors, a_true_among_the_factors, one_and_more,
             raises_something_else, no_seconds, whole_number_seconds, refusal_for_another_draw, false_factor_one,
             wrong_variance, zero_variance_with_factors, negative_variance)


class Planted:
    """Use a planted factors function for the length of a `with` block."""

    def __init__(self, function):
        self.function = function

    def __enter__(self):
        self.original = ov1_ledger.FACTORS_TASK
        ov1_ledger.FACTORS_TASK = (HERE, self.function.__name__)

    def __exit__(self, *exc):
        ov1_ledger.FACTORS_TASK = self.original


class SeriesLinesTests(unittest.TestCase):

    def at_each_count(self):
        """(a name, a way to get the workers) for no workers given, one worker and two."""
        return (('none', lambda: None), ('one', lambda: Workers(1)), ('two', lambda: Workers(2)))

    def run_with(self, make, **arguments):
        workers = make()
        if workers is None:
            return series(None, **arguments)
        with workers:
            return series(workers, **arguments)

    def test_the_lines_are_the_same_with_and_without_workers_and_are_draw_lines(self):
        first, second = member('E_901/A', 1), member('E_901/B', 3)
        expected, running = [], [0] * len(kernel.LAMBDAS)
        for draw in DRAWS:
            line = ov1_ledger.draw_line(GAME, draw, [first, second], drawn(draw), running)
            running = ov1_ledger.running_logs_of(line['content'])
            expected.append(line)
        self.assertTrue(any(not line['content']['factor_is_one'] for line in expected))
        for name, make in self.at_each_count():
            with self.subTest(workers=name):
                lines, kept = self.run_with(make)
                self.assertIsNone(kept)
                self.assertEqual(lines, expected)

    def test_a_draw_that_cannot_be_prepared_is_kept_after_the_draws_before_it(self):
        whole = series(None)[0]
        for name, make in self.at_each_count():
            with self.subTest(workers=name):
                lines, kept = self.run_with(make, blocked_at=1206)
                self.assertEqual(lines, whole[:6])
                self.assertIsInstance(kept, ov1_ledger.Blocked)
                self.assertIn('draw 1206: E_901/B has no line for it yet', str(kept))

    def test_a_kernel_refusal_at_an_earlier_draw_is_raised_first(self):
        for name, make in self.at_each_count():
            with self.subTest(workers=name), Planted(refuses_at_1203):
                with self.assertRaises(kernel.Refuse) as raised:
                    self.run_with(make, blocked_at=1206)
                self.assertEqual(str(raised.exception), 'planted: no bound')

    def test_cancelling_weights_give_factor_one_lines_the_same_at_every_count(self):
        reference = series(None, cancelling=True)[0]
        self.assertTrue(all(line['content']['factor_is_one'] for line in reference))
        for name, make in self.at_each_count():
            with self.subTest(workers=name):
                workers = make()
                if workers is None:
                    lines = series(None, cancelling=True)[0]
                else:
                    with workers:
                        lines = series(workers, cancelling=True)[0]
                self.assertEqual(lines, reference)
        with Planted(positive_variance_for_cancelling_weights):
            for name, make in self.at_each_count()[1:]:
                with self.subTest(planted='positive variance', workers=name), self.assertRaises(PoolFatal):
                    with make() as workers:
                        series(workers, cancelling=True)

    def test_a_reply_that_is_not_a_factor_reply_is_a_failure_of_the_workers(self):
        for planted in MALFORMED:
            for name, make in self.at_each_count()[1:]:
                with self.subTest(planted=planted.__name__, workers=name), Planted(planted):
                    with self.assertRaises(PoolFatal):
                        self.run_with(make)

    def test_each_draws_table_is_timed_and_the_times_are_summed(self):
        for name, make in self.at_each_count():
            with self.subTest(workers=name):
                timing = ov1_ledger.new_timing()
                workers = make()
                if workers is None:
                    lines, _ = ov1_ledger.series_lines(GAME, DRAWS, lambda draw: [member('E_901/A', 1),
                                                                                 member('E_901/B', 3)],
                                                       drawn, None, 'OV-1 test', timing)
                else:
                    with workers:
                        lines, _ = ov1_ledger.series_lines(GAME, DRAWS, lambda draw: [member('E_901/A', 1),
                                                                                     member('E_901/B', 3)],
                                                           drawn, workers, 'OV-1 test', timing)
                self.assertEqual(timing['draws'], len(DRAWS))
                self.assertGreater(timing['seconds'], 0.0)
                self.assertIn(timing['longest_draw'], DRAWS)
                self.assertLessEqual(timing['longest'], timing['seconds'])
                self.assertNotIn('seconds', repr([line['content'] for line in lines]))

    def test_the_kernels_real_refusal_is_described_and_raised_as_itself(self):
        reply = ov1_ledger.factors(1200, [1] + [0] * 34, 0)                # weights that do not sum to zero
        self.assertEqual(set(reply), {'draw', 'seconds', 'refused'})
        with self.assertRaises(kernel.Refuse) as raised:
            ov1_ledger.factors_reply(reply, 1200, [1] + [0] * 34)
        with self.assertRaises(kernel.Refuse) as direct:
            kernel.factor_table([1] + [0] * 34)
        self.assertEqual(str(raised.exception), str(direct.exception))


class JobSeriesTests(fx.JobCase):

    def filled(self, name: str, workers: int):
        """A tree whose methods count in the second series from 1161, with three more draws: two jobs."""
        tree = self.tree(variants=('TOY_A_V1', 'TOY_B_V1', ('TOY_C_V1', {'rotate': 5})), name=name)
        fx.with_workers(tree, workers)
        self.assertEqual(fx.run_job(tree)[0], 0)
        fx.write_results(tree, GAME, fx.LAST_AT_START + 3, version=2)
        self.assertEqual(fx.run_job(tree)[0], 0)
        return tree

    def test_both_series_files_are_the_same_at_one_worker_and_at_two(self):
        one, two = self.filled('one', 1), self.filled('two', 2)
        for which in ('prevailing', 'exploratory'):
            lines = fx.ledger_lines(one, which=which)
            self.assertGreaterEqual(len(lines), 3, which)
            self.assertEqual(fx.ledger_lines(two, which=which), lines, which)
            self.assertEqual(ov1_ledger.ledger_path(two, GAME, getattr(ov1_ledger, f'{which.upper()}_LEDGER'))
                             .read_bytes(),
                             ov1_ledger.ledger_path(one, GAME, getattr(ov1_ledger, f'{which.upper()}_LEDGER'))
                             .read_bytes(), which)

    def test_the_job_says_and_logs_the_ov1_time_of_each_series(self):
        tree = self.tree(variants=('TOY_A_V1', 'TOY_B_V1'), name='timed')
        fx.with_workers(tree, 2)
        code, said = fx.run_job(tree)
        self.assertEqual(code, 0)
        lines = [line for line in said if "OV-1 factor tables' calculation time" in line]
        self.assertEqual(len(lines), 1, said)
        self.assertIn('exploratory', lines[0])
        logged = json.loads((tree / research_job.JOB_LOG).read_text(encoding='ascii').splitlines()[-1])
        exploratory = logged['ov1_seconds'][GAME]['exploratory']
        self.assertEqual(exploratory['tables_accepted'], len(fx.ledger_lines(tree, which='exploratory')))
        filled = self.filled('timed_prevailing', 2)
        logged = json.loads((filled / research_job.JOB_LOG).read_text(encoding='ascii').splitlines()[-1])
        for which in ('prevailing', 'exploratory'):
            figures = logged['ov1_seconds'][GAME][which]
            self.assertEqual(figures['tables_accepted'], len(fx.ledger_lines(filled, which=which)), which)
            self.assertGreater(figures['tables_accepted'], 0, which)
            self.assertEqual(figures['refused_seconds'], 0.0)

    def test_a_worker_that_dies_while_the_series_are_made_stops_the_job_and_leaves_the_files(self):
        tree = self.filled('dies', 2)
        before = {which: ov1_ledger.ledger_path(tree, GAME, getattr(ov1_ledger, f'{which}_LEDGER')).read_bytes()
                  for which in ('PREVAILING', 'EXPLORATORY')}
        fx.write_results(tree, GAME, fx.LAST_AT_START + 5, version=3)
        calls = []

        def backup(settings, why, moment, selection):
            calls.append(why)
        with Planted(dies_in_a_worker):
            code, said = fx.run_job(tree, backup=backup)
        self.assertEqual(code, research_job.EXIT_WORKERS_FAILED, said)
        self.assertEqual(calls, [])
        for which, data in before.items():
            self.assertEqual(ov1_ledger.ledger_path(tree, GAME, getattr(ov1_ledger, f'{which}_LEDGER')).read_bytes(),
                             data, f'the {which} series file was changed by a job that stopped')
        code, said = fx.run_job(tree)
        self.assertEqual(code, 0, said)
        self.assertEqual(fx.ledger_lines(tree)[-1]['content']['draw'], fx.LAST_AT_START + 5)


if __name__ == '__main__':
    unittest.main()
