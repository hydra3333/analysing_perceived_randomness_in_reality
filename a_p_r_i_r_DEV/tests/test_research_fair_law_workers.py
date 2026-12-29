"""Tests of the fair laws' walks made with the job's workers (the multiprocessing design, RAT-140, slice S4: Part C).

What this file is for
    MR1's and MR12's tails are made in three steps (fair_laws.prepare_bit_totals in the job, walk in a worker
    for each of the two roundings, finish_bit_totals in the job, in today's order). These tests prove that the
    answers are the same to the last bit with no workers, one and two; that faults take effect in the order of
    one process (at each n the rounding down's before the rounding up's; MR1's before a fault in preparing MR12;
    the requests of earlier n still answered); that a reply which is not a walk's reply is a failure of the
    workers; that the walks are timed (entry 681); and that a job whose worker dies during the walks stops as a
    failure of its workers and the next job makes the reports.

Which part of the design it tests
    doc/Predictive_Randomness_Multiprocessing_Design_v0_3.md sections 4.1 to 4.4 (Part C).

Which of the project's own modules it uses
    reporting.fair_laws, reporting.report_job, research.work_pool, research.research_job, and the fixtures.
"""
from __future__ import annotations

import json
import math
import multiprocessing
import os
import shutil
import unittest
from fractions import Fraction

import numpy

import research_fixtures as fx
from reporting import fair_laws as fl
from reporting import report_job
from research import research_job
from research.work_pool import PoolFatal, Reply, Workers

GAME = fx.GAME
HERE = 'test_research_fair_law_workers'
DRAWS = (2, 4, 9, 12)


def requests_of(laws) -> list:
    """MR1 and MR12 requests at each n of DRAWS, one with no win (answered without a walk), and one other law."""
    divisions = len(laws.division_chances)
    found = [fl.rarity_request(4, (0,) * divisions), fl.main_request(9, 5)]
    for draws in DRAWS:
        found.append(fl.rarity_request(draws, (0,) * (divisions - 2) + (draws // 4, draws // 3)))
        found.append(fl.information_request(draws, (draws // 3, draws // 6, 0, 0, 0, 0, 0)))
    found.append(fl.information_request(12, (5, 3, 1, 0, 0, 0, 0)))
    return found


def real(measure, name, weights, chances, no_prize, length, last, checks, points):
    return fl.walk(measure, name, weights, chances, no_prize, length, last, checks, points)


def with_fault(arguments, at: int) -> dict:
    """The real walk's reply, ended by a planted fault at n = at, as RarityTails.check would end it."""
    reply = real(*arguments)
    reply['points'] = [point for point in reply['points'] if point[0] < at]
    return dict(reply, fault=f'planted: {arguments[0]} {arguments[1]} at {at}', fault_at=at)


def up_before_down(*arguments):
    """MR1: the rounding down fails at 9, the rounding up at 4."""
    if arguments[0] == 'MR1':
        return with_fault(arguments, 9 if arguments[1] == 'down' else 4)
    return real(*arguments)


def both_at_9(*arguments):
    return with_fault(arguments, 9) if arguments[0] == 'MR1' else real(*arguments)


def down_at_the_last(*arguments):
    return with_fault(arguments, 12) if arguments[:2] == ('MR1', 'down') else real(*arguments)


def mr12_early_mr1_late(*arguments):
    """MR12's rounding down fails at 4, MR1's rounding up at 12: MR1 is finished first, so MR1's fault is raised."""
    if arguments[:2] == ('MR12', 'down'):
        return with_fault(arguments, 4)
    return with_fault(arguments, 12) if arguments[:2] == ('MR1', 'up') else real(*arguments)


def mr12_up_at_9(*arguments):
    return with_fault(arguments, 9) if arguments[:2] == ('MR12', 'up') else real(*arguments)


def changed(change):
    def planted(*arguments):
        return change(real(*arguments), arguments)
    return planted


def first_point(reply, change):
    points = list(reply['points'])
    points[0] = change(points[0])
    return dict(reply, points=points)


not_a_dict = changed(lambda reply, arguments: [reply])
other_measure = changed(lambda reply, arguments: dict(reply, measure='MR99'))
other_rounding = changed(lambda reply, arguments: dict(reply, name='sideways'))
no_seconds = changed(lambda reply, arguments: {key: value for key, value in reply.items() if key != 'seconds'})
whole_number_seconds = changed(lambda reply, arguments: dict(reply, seconds=1))
nan_seconds = changed(lambda reply, arguments: dict(reply, seconds=math.nan))
negative_seconds = changed(lambda reply, arguments: dict(reply, seconds=-1.0))
a_point_missing = changed(lambda reply, arguments: dict(reply, points=reply['points'][:-1]))
a_point_twice = changed(lambda reply, arguments: dict(reply, points=reply['points'] + reply['points'][-1:]))
points_reordered = changed(lambda reply, arguments: dict(reply, points=reply['points'][::-1]))
a_whole_number_tail = changed(lambda reply, arguments: first_point(reply, lambda point: point[:2] + (1, point[3])))
a_point_as_a_list = changed(lambda reply, arguments: first_point(reply, list))
another_place = changed(lambda reply, arguments: first_point(reply, lambda point: (point[0], point[1] + 1) + point[2:]))
an_extra_key = changed(lambda reply, arguments: dict(reply, extra=1))
a_fault_at_an_n_not_checked = changed(lambda reply, arguments: dict(
    reply, points=[point for point in reply['points'] if point[0] < 3], fault='planted', fault_at=3))
a_fault_without_words = changed(lambda reply, arguments: dict(
    reply, points=[point for point in reply['points'] if point[0] < 4], fault=None, fault_at=4))
a_fault_with_later_points = changed(lambda reply, arguments: dict(reply, fault='planted', fault_at=4))
a_fault_without_points = changed(lambda reply, arguments: {
    key: value for key, value in dict(reply, fault='planted', fault_at=4).items() if key != 'points'})


a_nan_tail = changed(lambda reply, arguments: first_point(reply, lambda point: point[:2] + (math.nan, point[3])))
an_infinite_tail = changed(lambda reply, arguments: first_point(reply, lambda point: point[:2] + (math.inf, point[3])))
a_negative_tail = changed(lambda reply, arguments: first_point(reply, lambda point: point[:3] + (-0.25,)))
a_tail_above_the_rounding = changed(lambda reply, arguments: first_point(
    reply, lambda point: point[:2] + (1.0 + 1e-6, point[3])))
a_measure_as_an_array = changed(lambda reply, arguments: dict(reply, measure=numpy.array([reply['measure']] * 2)))
a_rounding_as_bytes = changed(lambda reply, arguments: dict(reply, name=reply['name'].encode('ascii')))


def mr12_up_faults_at_its_first_check(*arguments):
    """MR12's rounding up fails at the first n it checks, whatever the requests: an ordinary LawFault."""
    return with_fault(arguments, arguments[7][0]) if arguments[:2] == ('MR12', 'up') else real(*arguments)


def mr1_up_is_not_a_reply(*arguments):
    """MR1's rounding down (the first walk) is good; MR1's rounding up (the second) is not a walk's reply."""
    return 'not a reply' if arguments[:2] == ('MR1', 'up') else real(*arguments)


def raises_something_else(*arguments):
    raise RuntimeError('planted: not a fault of the laws')


def dies_in_a_worker(*arguments):
    """A planted walk: a worker process given a walk ends at once (the job's own process never does)."""
    if multiprocessing.parent_process() is not None:
        os._exit(7)
    return real(*arguments)


for _name, _value in list(globals().items()):
    if callable(_value) and getattr(_value, '__name__', None) == 'planted':
        _value.__name__ = _name

MALFORMED = (not_a_dict, other_measure, other_rounding, no_seconds, whole_number_seconds, nan_seconds,
             negative_seconds, a_point_missing, a_point_twice, points_reordered, a_whole_number_tail,
             a_point_as_a_list, another_place, an_extra_key, a_fault_at_an_n_not_checked, a_fault_without_words,
             a_fault_with_later_points, a_fault_without_points, a_nan_tail, an_infinite_tail, a_negative_tail,
             a_tail_above_the_rounding, a_measure_as_an_array, a_rounding_as_bytes, raises_something_else)


class Planted:
    """Use a planted walk for the length of a `with` block."""

    def __init__(self, function):
        self.function = function

    def __enter__(self):
        self.original = fl.WALK_TASK
        fl.WALK_TASK = (HERE, self.function.__name__)

    def __exit__(self, *exc):
        fl.WALK_TASK = self.original


def at_each_count():
    """(a name, a way to get the workers) for no workers given, one worker and two."""
    return (('none', lambda: None), ('one', lambda: Workers(1)), ('two', lambda: Workers(2)))


def answered(make, laws, requests, timing=None) -> dict:
    workers = make()
    if workers is None:
        return fl.answer(laws, requests, timing=timing)
    with workers:
        return fl.answer(laws, requests, workers=workers, timing=timing)


def bits(tails) -> tuple:
    return tuple(value.hex() if type(value) is float else value for value in vars(tails).values())


class WalksTests(unittest.TestCase):

    def test_the_answers_are_the_same_to_the_last_bit_with_no_workers_one_and_two(self):
        for game_id in ('POWERBALL', 'OZLOTTO'):
            laws = fl.laws_of_game(game_id)
            requests = requests_of(laws)
            alone = {}
            for request in requests:                    # MR1 and MR12 each through answer_bit_totals, as before
                alone.update(fl.answer(laws, [request]))
            for name, make in at_each_count():
                with self.subTest(game=game_id, workers=name):
                    together = answered(make, laws, requests)
                    self.assertEqual(sorted(together), sorted(set(requests)))
                    for request in requests:
                        self.assertEqual(bits(together[request]), bits(alone[request]), request)

    def test_answer_bit_totals_still_answers_alone_as_answer_does(self):
        laws = fl.laws_of_game('POWERBALL')
        requests = [request for request in requests_of(laws) if request[0] == 'MR12']
        alone = {}
        fl.answer_bit_totals(laws.game_id, 'MR12', requests, *fl.information_arguments(laws), fl.MR12_STEPS_PER_BIT,
                             alone)
        whole = fl.answer(laws, requests)
        self.assertEqual({request: bits(tails) for request, tails in alone.items()},
                         {request: bits(whole[request]) for request in alone})

    def test_faults_take_effect_in_the_order_of_one_process(self):
        laws = fl.laws_of_game('POWERBALL')
        requests = requests_of(laws)
        for planted, words in ((up_before_down, 'planted: MR1 up at 4'), (both_at_9, 'planted: MR1 down at 9'),
                               (down_at_the_last, 'planted: MR1 down at 12'),
                               (mr12_early_mr1_late, 'planted: MR1 up at 12'),
                               (mr12_up_at_9, 'planted: MR12 up at 9')):
            for name, make in at_each_count():
                with self.subTest(planted=planted.__name__, workers=name), Planted(planted):
                    with self.assertRaises(fl.LawFault) as raised:
                        answered(make, laws, requests)
                    self.assertEqual(str(raised.exception), words)

    def test_a_real_check_fault_in_a_walk_is_raised_as_itself_with_its_words(self):
        # Chances that lose a tenth of the mass a draw: RarityTails.check refuses at the first n checked.
        request = ('MR1', 2, (1, 0))
        specs = tuple(('MR1', name, [1, 2], [0.5, 0.4], 0.05, 16, 3, [2, 3], [(2, 1), (3, 1)])
                      for name in ('down', 'up'))
        plan = {'game_id': 'INVENTED', 'measure': 'MR1', 'by_draws': {2: [request]}, 'observed': {request: (1, 1)},
                'length': 16, 'chances': (Fraction(1, 2), Fraction(2, 5)), 'nothing': Fraction(1, 20),
                'count_of_outcomes': 2, 'walks': specs}
        direct = fl.RarityTails('down', [1, 2], [0.5, 0.4], 0.05, 16, 'MR1')
        direct.advance(), direct.advance()
        with self.assertRaises(fl.LawFault) as expected:
            direct.check()
        for name, make in at_each_count():
            with self.subTest(workers=name):
                workers = make()
                if workers is None:
                    walks = fl.run_walks('INVENTED', [plan], None, None)[0]
                else:
                    with workers:
                        walks = fl.run_walks('INVENTED', [plan], workers, None)[0]
                self.assertEqual((walks[0]['fault_at'], walks[0]['points']), (2, []))
                with self.assertRaises(fl.LawFault) as raised:
                    fl.finish_bit_totals(plan, walks, {})
                self.assertIs(type(raised.exception), fl.LawFault)
                self.assertEqual(str(raised.exception), str(expected.exception))

    def test_mr1s_faults_come_before_a_fault_in_preparing_mr12(self):
        laws = fl.laws_of_game('POWERBALL')
        impossible_mr12 = fl.information_request(3, (4, 0, 0, 0, 0, 0, 0))
        impossible_mr1 = fl.rarity_request(3, (0,) * 8 + (4,))
        requests = requests_of(laws) + [impossible_mr12]
        for name, make in at_each_count():
            with self.subTest(workers=name):
                with self.assertRaisesRegex(fl.LawFault, 'MR12 was asked for'):
                    answered(make, laws, requests)
                with Planted(both_at_9), self.assertRaisesRegex(fl.LawFault, 'planted: MR1 down at 9'):
                    answered(make, laws, requests)
                with self.assertRaisesRegex(fl.LawFault, 'MR1 was asked for'):
                    answered(make, laws, requests + [impossible_mr1])

    def test_a_reply_that_is_not_a_walks_reply_is_a_failure_of_the_workers(self):
        laws = fl.laws_of_game('POWERBALL')
        requests = requests_of(laws)
        for planted in MALFORMED:
            for name, make in at_each_count()[1:]:
                with self.subTest(planted=planted.__name__, workers=name), Planted(planted):
                    with self.assertRaises(PoolFatal):
                        answered(make, laws, requests)

    def test_tails_of_nought_and_up_to_the_rounding_allowed_are_accepted_unchanged(self):
        spec = ('MR1', 'down', [1, 2], [0.5, 0.45], 0.05, 16, 3, [2, 3], [(2, 1), (3, 1)])
        edge = 1.0 + fl.TOTAL_TOLERANCE
        value = {'measure': 'MR1', 'name': 'down', 'seconds': 0.5, 'points': [(2, 1, 0.0, edge), (3, 1, edge, 0.0)]}
        accepted = fl.walk_reply(Reply(ok=True, value=value), spec)
        self.assertEqual(accepted['points'], [(2, 1, 0.0, edge), (3, 1, edge, 0.0)])
        for tail in (-5e-324, math.nextafter(edge, 2.0)):
            with self.subTest(tail=tail), self.assertRaises(PoolFatal):
                fl.walk_reply(Reply(ok=True, value=dict(value, points=[(2, 1, tail, 0.5), (3, 1, 0.5, 0.5)])), spec)

    def test_each_walk_is_timed_and_the_times_are_summed(self):
        laws = fl.laws_of_game('OZLOTTO')
        requests = requests_of(laws)
        for name, make in at_each_count():
            with self.subTest(workers=name):
                timing = fl.new_walk_timing()
                answered(make, laws, requests, timing)
                self.assertEqual(timing['walks'], 4)
                self.assertGreater(timing['seconds'], 0.0)
                self.assertLessEqual(timing['longest'], timing['seconds'])
                self.assertIn(timing['longest_walk'], ('MR1 down', 'MR1 up', 'MR12 down', 'MR12 up'))
        for chosen, walks in (([request for request in requests if request[0] == 'MR1'], 2),
                              ([fl.main_request(9, 5), fl.rarity_request(4, (0,) * len(laws.division_chances))], 0)):
            timing = fl.new_walk_timing()
            fl.answer(laws, chosen, timing=timing)
            self.assertEqual(timing['walks'], walks)

    def test_the_reports_timing_line_gives_the_walks_only_when_there_were_some(self):
        counts = report_job.ReportCounts()
        self.assertNotIn('fair-law walks', report_job.timing_line(GAME, counts, 1.0))
        counts['fair-law walks'], counts['seconds fair-law walks'] = 4, 41.54
        self.assertIn('laws 0.0 (fair-law walks 41.5, summed where they ran), tables',
                      report_job.timing_line(GAME, counts, 1.0))


class JobWalksTests(fx.JobCase):

    def test_the_job_says_and_logs_the_walks_time(self):
        tree = self.tree(variants=('TOY_A_V1', 'TOY_B_V1'), name='timed')
        fx.with_workers(tree, 2)
        code, said = fx.run_job(tree)
        self.assertEqual(code, 0, said)
        lines = [line for line in said if "fair-law walks' calculation time" in line]
        self.assertEqual(len(lines), 1, said)
        self.assertIn('4 walks', lines[0])
        logged = json.loads((tree / research_job.JOB_LOG).read_text(encoding='ascii').splitlines()[-1])
        self.assertEqual(logged['fair_law_seconds'][GAME]['walks'], 4)
        self.assertNotIn('seconds', ''.join(path.read_text(encoding='ascii', errors='replace')
                                            for path in (tree / 'results/research').rglob('*.txt')))

    def test_an_incomplete_report_after_its_walks_still_says_and_logs_their_time(self):
        tree = self.tree(variants=('TOY_A_V1', 'TOY_B_V1'), name='incomplete')
        fx.with_workers(tree, 2)
        with Planted(mr12_up_faults_at_its_first_check):
            code, said = fx.run_job(tree)
        self.assertEqual(code, 1, said)
        self.assertTrue(any('THE REPORTS WERE NOT MADE' in line and 'planted: MR12 up' in line for line in said), said)
        lines = [line for line in said if "fair-law walks' calculation time" in line]
        self.assertEqual(len(lines), 1, said)
        self.assertIn('4 walks', lines[0])
        logged = json.loads((tree / research_job.JOB_LOG).read_text(encoding='ascii').splitlines()[-1])
        self.assertEqual(logged['fair_law_seconds'][GAME]['walks'], 4)

    def test_a_failure_of_the_workers_after_a_good_walk_logs_the_walk_received(self):
        tree = self.tree(variants=('TOY_A_V1', 'TOY_B_V1'), name='fatal_prefix')
        fx.with_workers(tree, 2)
        with Planted(mr1_up_is_not_a_reply):
            code, said = fx.run_job(tree)
        self.assertEqual(code, research_job.EXIT_WORKERS_FAILED, said)
        logged = json.loads((tree / research_job.JOB_LOG).read_text(encoding='ascii').splitlines()[-1])
        self.assertEqual(logged['how'], 'stopped: the worker processes failed (pool-fatal)')
        self.assertEqual(logged['fair_law_seconds'][GAME]['walks'], 1)
        self.assertFalse(any("fair-law walks' calculation time" in line for line in said), said)

    def test_a_worker_that_dies_during_the_walks_stops_the_job_and_the_next_job_makes_the_reports(self):
        tree = self.tree(variants=('TOY_A_V1', 'TOY_B_V1'), name='dies')
        fx.with_workers(tree, 2)
        pristine = self.root / 'pristine'
        shutil.copytree(tree, pristine)
        self.assertEqual(fx.run_job(tree)[0], 0)
        reference = fx.files_under(tree)              # the reports name the tree's folder: the same folder is used
        shutil.rmtree(tree)
        shutil.copytree(pristine, tree)
        calls = []

        def backup(settings, why, moment, selection):
            calls.append(why)
        with Planted(dies_in_a_worker):
            code, said = fx.run_job(tree, backup=backup)
        self.assertEqual(code, research_job.EXIT_WORKERS_FAILED, said)
        self.assertEqual(calls, [], 'a backup was made of a broken run')
        self.assertTrue(any('fair-law walks' in line and 'exit code 7' in line for line in said), said)
        self.assertFalse((tree / 'records' / 'TREE.lock').exists(), 'the lock was not released')
        code, said = fx.run_job(tree)
        self.assertEqual(code, 0, said)
        self.assertEqual(fx.files_under(tree), reference)


if __name__ == '__main__':
    unittest.main()
