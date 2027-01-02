"""Tests of the flight of PCF (DB/PCF/pcf_flight.c and pcf_flight.py): the C routine against the same rules in plain Python.

fly_plainly() below is the reference. It flies one run at a time, over whole launches that launch_at_once() of
test_pcf_path.py finds without pieces, and takes one random number after another from a run that it makes itself. It shares
only the rules file with the program. The C is held to it on A's kind of runs (a run for each recipe, TOP and on to WORST,
where each flight ended) and on B's (the repeats of a setting, each with its own random numbers and, under ANY, its own
directions). A fault can be planted in the reference, to show that the comparison notices it.
"""
import ctypes
import functools
import hashlib
import itertools
import math
import unittest
from pathlib import Path
from unittest import mock

import numpy as np

import pcf_fixtures
import pcf_flight
import pcf_path
import pcf_rules as rules
from pcf_fixtures import needs_flight
from pcf_flight import AGAIN, MOST, PASSED, Runs, Tables
from pcf_rules import ANY, Heading
from test_pcf_path import launch_at_once

MAINS, BALLS = rules.BOARDS[rules.POWERBALL]
OZ = rules.BOARDS[rules.OZLOTTO][0]
ALL_WAYS = rules.ways(rules.STARTING_NUMBERS_TYPES, rules.PRIOR_HISTORY_LENGTHS, rules.INITIAL_VECTOR_TYPES)
ALL_FIELDS = rules.fields(rules.CIRCLES, (20, 60, 100))


def numbers_of(name: str, repeat: int = 1):
    """The random numbers of one repeat, one after another, made here from the run's name as the design says it."""
    for block in itertools.count():
        start = int.from_bytes(hashlib.sha256(f'{name}|block|{block}'.encode('ascii')).digest(), 'big')
        raw = np.random.PCG64(start).random_raw(64 * repeat)[-64:]
        yield from (int(one >> 11) / 2 ** 53 for one in raw.tolist())


def fly_plainly(launches, radius, dice, numbers: int, flights: int, fault: str = '', met: list = None) -> tuple:
    """One run in plain Python. launches: for each particle, a function: launch, from 1 -> its boxes in order, as
    launch_at_once() gives them.  radius: of each number.  dice: an iterator of random numbers.
    Returns (caught, ends, bins, tally): the numbers in the order caught; (launch, millionths, row, col) of each flight's end; the
    bins and the tally as pcf_flight.Runs has them. fault: one of those of TheComparison, planted.
    met: a list to be filled with every circle met, in order: (the flight, the number, the chance, what came of it), from 1."""
    caught, ends, again, most, passed = [], [], 0, 1, 0
    bins = [[[0, 0, 0.0, 0] for _ in range(11)] for _ in range(2)]
    while len(caught) < flights:
        particle, launch, ended, through = len(caught) % len(launches), 0, None, False
        while ended is None:
            launch += 1
            boxes = launches[particle](launch)
            if fault == 'circles met at once go by their number':
                boxes = sorted(boxes, key=lambda box: (box[0], box[4]))
            for millionths, _, row, col, number, near in boxes:
                if near >= radius[number] - (1e-9 if fault != 'a touch is a meeting' else -1e-9):
                    continue
                chance = 1 - near / radius[number]
                one = bins[len(caught) >= len(launches)][10 if chance == 1 else int(10 * chance)]
                free = number not in caught or fault == 'a taken circle catches again'
                if met is not None:
                    met.append([len(caught) + 1, number + 1, chance, 'MISSED' if free else 'TAKEN'])
                if not free:
                    one[3], through = one[3] + 1, True
                    if fault == 'a taken circle uses a random number':
                        next(dice)
                    continue
                one[0], one[2] = one[0] + 1, one[2] + chance
                if next(dice) < chance:
                    one[1] += 1
                    if met is not None:
                        met[-1][-1] = 'CAUGHT'
                    ended = launch, millionths, row, col
                    caught.append(number)
                    break
        ends.append(ended)
        again, most, passed = again + (launch > 1), max(most, launch), passed + through
    return caught, ends, bins, [again, most, passed]


class Draw:
    """One board at one target of an invented history, with the whole launches the reference flies over."""

    def __init__(self, game: str, board: rules.Board, history, target: int, earlier: int, fields, far: int = 1000) -> None:
        """history: an invented one's number, or the draws themselves.  earlier: how many draws come before the target.
        far: how many boxes of a launch the reference needs to see."""
        self.game, self.board, self.target = game, board, target
        draws = pcf_fixtures.draws(game, history, earlier)[board.name] if isinstance(history, int) else history[:earlier]
        self.known = pcf_fixtures.before(board, game, draws, target)
        self.radii = [self.known.radii(field) for field in fields]
        self.reach = max(map(max, self.radii))
        self.launch = functools.cache(lambda number, heading, launch: launch_at_once(
            board, self.known.ranks, number, heading, launch, self.reach, far))

    def name(self, use: str, seed: int) -> str:
        return rules.run_name(use, self.game, self.board.name, self.target, rules.SEEDS[seed][1])

    def turns(self, seed: int, repeat: int = 1) -> list:
        """Each particle's heading under ANY."""
        return [int(360 * one) for one in itertools.islice(numbers_of(self.name(ANY, seed), repeat), self.board.particles)]

    def plainly(self, starts, radius, seed: int, repeat: int, flights: int, fault: str = '') -> tuple:
        """One run by the reference. starts: each particle's (number, heading)."""
        launches = [functools.partial(self.launch, number, heading) for number, heading in starts]
        return fly_plainly(launches, radius, numbers_of(self.name(rules.CATCH, seed), repeat), self.board.numbers, flights, fault)


def starts_of(draw: Draw, way: rules.Way, seed: int, repeat: int = 1) -> list:
    return [(one.number, one.heading) for one in draw.known.starts(way, draw.turns(seed, repeat) if way.vector == ANY else ())]


def runs_of_a(draw: Draw, ways, seeds) -> tuple:
    """(Runs, what each run is): A's list for a draw, flown to TOP and then on to WORST: every way with every circle and seed."""
    paths = pcf_path.Paths(draw.board, draw.known.ranks, draw.reach)
    random = rules.RandomRows([draw.name(rules.CATCH, seed) for seed in seeds])
    what = [(way, kind, seed) for way in ways for kind in range(len(draw.radii)) for seed in seeds]
    places = {(way, seed): [paths.path(number, (heading,)) for number, heading in starts_of(draw, way, seed)]
              for way in ways for seed in seeds}
    runs = Runs(Tables(paths), [places[way, seed] for way, _, seed in what], [draw.radii[kind] for _, kind, _ in what],
                range(len(what)), random, [seeds.index(seed) for *_, seed in what], ends=True)
    runs.fly(draw.board.particles)
    runs.fly(draw.board.numbers - draw.board.particles)
    return runs, what


def told(runs: Runs, run: int, flights: int) -> tuple:
    """What one run of A did, in the reference's form."""
    return runs.caught[run, :flights].tolist(), [runs.ending(run, flight) for flight in range(flights)]


def bins_alike(its, wanted) -> bool:
    """Whether the bins are the same, the sums of chances to a thousand-millionth."""
    return bool(np.allclose(its, np.array(wanted, dtype=float), rtol=0, atol=1e-9))


def runs_of_b(draw: Draw, way: rules.Way, kind: int, seed: int, repeats: int, batch: int = None) -> list:
    """B's repeats of one setting and seed, flown to TOP, in batches: a Runs for each."""
    board, paths, found = draw.board, pcf_path.Paths(draw.board, draw.known.ranks, draw.reach), []
    tables = Tables(paths)
    for first in range(0, repeats, batch or repeats):
        many = min(batch or repeats, repeats - first)
        random = rules.RandomRows([draw.name(rules.CATCH, seed)], many, first)
        heading = None
        if way.vector == ANY:
            heading = rules.turns(rules.RandomRows([draw.name(ANY, seed)], many, first).values[:, :board.particles])
            path = [paths.path(number, rules.ANY_HEADINGS) for number in draw.known.starting_numbers(way.start, way.length)]
        else:
            path = [paths.path(one.number, (one.heading,)) for one in draw.known.starts(way)]
        runs = Runs(tables, [path], [draw.radii[kind]], [0] * many, random, range(many), heading)
        runs.fly(board.particles)
        found.append(runs)
    return found


@needs_flight
class TheComparison(unittest.TestCase):
    """The C against the reference."""

    def test_every_flight_bin_and_tally_of_a_is_the_references(self):
        flights = 0
        for game, board, history, target, earlier, ways in (
                (rules.POWERBALL, MAINS, 6301, 1598, 200, ALL_WAYS[::5]), (rules.POWERBALL, BALLS, 6301, 1598, 200, ALL_WAYS[1::3]),
                (rules.POWERBALL, BALLS, 6302, 1160, 9, ALL_WAYS[::3]), (rules.OZLOTTO, OZ, 6303, 1715, 45, ALL_WAYS[2::6])):
            draw = Draw(game, board, history, target, earlier, ALL_FIELDS)
            runs, what = runs_of_a(draw, ways, [2, 5])
            whole = board.numbers - board.particles
            for run, (way, kind, seed) in enumerate(what):
                caught, ends, bins, tally = draw.plainly(starts_of(draw, way, seed), draw.radii[kind], seed, 1, whole)
                self.assertEqual(told(runs, run, whole), (caught, ends), (game, board.name, way, kind, seed))
                self.assertTrue(bins_alike(runs.bins[run], bins))
                self.assertEqual(runs.tally[run].tolist(), tally)
                flights += whole
        self.assertGreater(flights, 10000)

    def test_every_repeat_of_b_is_the_references_also_in_batches_and_with_directions_of_its_own(self):
        for game, board, way, kind in ((rules.POWERBALL, MAINS, ALL_WAYS[3], 4), (rules.POWERBALL, MAINS, ALL_WAYS[8], 0),
                                       (rules.POWERBALL, BALLS, ALL_WAYS[14], 9), (rules.OZLOTTO, OZ, ALL_WAYS[22], 7)):
            draw = Draw(game, board, 6304, 1700, 60, ALL_FIELDS)
            batches = runs_of_b(draw, way, kind, 3, 70, 32)
            wanted = [draw.plainly(starts_of(draw, way, 3, repeat), draw.radii[kind], 3, repeat, board.particles)
                      for repeat in range(1, 71)]
            caught = np.vstack([runs.caught[:, :board.particles] for runs in batches])
            self.assertEqual(caught.tolist(), [one[0] for one in wanted], (game, board.name, way))
            self.assertTrue(bins_alike(sum(runs.bins[0] for runs in batches), sum(np.array(one[2], dtype=float) for one in wanted)))
            tally = np.vstack([runs.tally[0] for runs in batches])
            self.assertEqual([tally[:, AGAIN].sum(), tally[:, MOST].max(), tally[:, PASSED].sum()],
                             [sum(one[3][0] for one in wanted), max(one[3][1] for one in wanted), sum(one[3][2] for one in wanted)])

    def test_circles_of_up_to_14_boxes_are_flown_right_also_where_a_table_has_empty_places(self):
        # one Powerball comes every time, so its circle grows to 20 times the plain one. A distance that merely stood for "no box"
        # would be met by it: what is not there is infinitely far
        draw = Draw(rules.POWERBALL, BALLS, [[6]] * 30, 1700, 30, ALL_FIELDS[-1:], far=30)
        self.assertGreater(draw.reach, 14)
        runs, what = runs_of_a(draw, ALL_WAYS, [1])
        for run, (way, kind, seed) in enumerate(what):
            runs_, wanted = told(runs, run, 1), draw.plainly(starts_of(draw, way, seed), draw.radii[kind], seed, 1, 1)
            self.assertEqual(runs_, wanted[:2], way)
        for way in (ALL_WAYS[3], ALL_WAYS[22]):
            its = runs_of_b(draw, way, 0, 2, 25)[0]
            wanted = [draw.plainly(starts_of(draw, way, 2, repeat), draw.radii[0], 2, repeat, 1) for repeat in range(1, 26)]
            self.assertEqual(its.caught[:, :1].tolist(), [one[0] for one in wanted], way)
            self.assertTrue(bins_alike(its.bins[0], sum(np.array(one[2], dtype=float) for one in wanted)))

    def test_a_fault_in_either_is_noticed(self):
        # straight right, the boxes above and below come at the same instant as the one on the line. Every other number has a circle of
        # just one box, whose edge they touch, and the rest wider ones, so that two or three circles are met at once
        draw = Draw(rules.POWERBALL, MAINS, 6305, 1650, 60, ALL_FIELDS)
        heading = Heading(0.0, 1.0)
        starts, radius = [(number, heading) for number in range(7)], [1.2, 1.0] * 17 + [1.2]
        draw.reach = 1.5
        paths = pcf_path.Paths(MAINS, draw.known.ranks, draw.reach)
        runs = Runs(Tables(paths), [[paths.path(number, (heading,)) for number, _ in starts]], [radius], [0],
                    rules.RandomRows([draw.name(rules.CATCH, 1)]), [0], ends=True)
        runs.fly(28)
        its = told(runs, 0, 28)
        for fault, same in (('', True), ('a touch is a meeting', False), ('a taken circle uses a random number', False),
                            ('a taken circle catches again', False), ('circles met at once go by their number', False)):
            caught, ends, bins, _ = draw.plainly(starts, radius, 1, 1, 28, fault)
            self.assertEqual((its == (caught, ends), bins_alike(runs.bins[0], bins)), (same, same), fault)


@needs_flight
class TheRules(unittest.TestCase):

    def setUp(self) -> None:
        self.draw = Draw(rules.POWERBALL, MAINS, 6306, 1598, 120, ALL_FIELDS)

    def run_from(self, numbers, heading, radius, flights, seed=1, board=MAINS) -> Runs:
        """One run of particles that all fly the same way."""
        paths = pcf_path.Paths(board, rules.tie_ranks(rules.POWERBALL, board, 1598), max(radius))
        runs = Runs(Tables(paths), [[paths.path(number, (heading,)) for number in numbers]], [radius], [0],
                    rules.RandomRows([self.draw.name(rules.CATCH, seed)]), [0], ends=True)
        runs.fly(flights)
        return runs

    def test_the_reviewers_five_draws_a_circle_that_is_only_touched_uses_no_random_number(self):
        # joint turn 35. Box 14 lies 0.2 from a line 3 down and 4 across, and its circle is just 0.2 wide
        draws = [[22, 7, 12, 14, 15, 16, 17], [28, 3, 12, 14, 18, 19, 21], [34, 4, 12, 23, 24, 25, 26], [5, 10, 12, 27, 29, 30, 31],
                 [1, 11, 12, 32, 33, 35, 6]]
        known = rules.Before(MAINS, [[one - 1 for one in draw] for draw in draws], range(1, 36))
        starts = known.starts(rules.Way(rules.LAST_DRAW, rules.ALL, rules.AVERAGE))
        random = rules.RandomRows(['any'])
        random.values[0, :3] = 0.5, 0.25, 0.75
        for shares in ((20,), (20, 60, 100)):                                # alone, and beside wider circles
            fields = rules.fields(['small_radius_weighted'], shares)
            paths = pcf_path.Paths(MAINS, known.ranks, max(known.radii(fields[-1])))
            runs = Runs(Tables(paths), [[paths.path(one.number, (one.heading,)) for one in starts]], [known.radii(fields[0])], [0],
                        random, [0], ends=True)
            _, near, number, _ = paths.find(0, 0, [0])
            self.assertLess(abs(float(near[0][number[0] == 13][0]) - known.radii(fields[0])[13]), 1e-15)     # a touch, and in the table
            runs.fly(2)
            self.assertEqual(((runs.caught[0, :2] + 1).tolist(), int(runs.used[0])), ([20, 12], 2), shares)

    def test_at_45_degrees_the_large_circles_of_the_boxes_beside_the_path_are_touched_and_not_met(self):
        # the large circle reaches the corners of its box. Only the boxes on the path itself are met
        for size in (1.0, 3.0, 7.0):
            heading = rules.heading_of(size, size)[0]
            runs = self.run_from([0, 7, 9, 11, 13, 17, 20], heading, [rules.LARGE] * 35, 7)
            self.assertEqual(runs.bins[0, 0, :10].sum(), 0, size)            # nothing but centres was met
            self.assertEqual(int(runs.bins[0, 0, 10, 0]), 7)

    def test_the_limit_at_the_edge_is_a_thousand_millionth_of_a_box_on_both_sides(self):
        # straight right along the first row, whose own circles are nought: the centres of the rows above and below are just one box
        # away. Inside by more than the limit each is asked, 2,000 in a launch, and hardly ever catches; inside by less it is touched
        for inside, asked in ((1.1e-9, True), (0.9e-9, False)):
            runs = self.run_from([0, 1, 2, 3, 4, 0, 1], Heading(0.0, 1.0), [0.0] * 5 + [1.0 + inside] * 30, 1)
            self.assertEqual((int(runs.used[0]) > 2000, int(runs.tally[0, MOST])), (asked, 2), inside)

    def test_through_the_centre_it_is_caught_whatever_the_dice_say_and_a_taken_number_is_passed(self):
        # seven particles from one row, straight right: each box's centre is on the line, so the next free one catches
        runs = self.run_from([0, 0, 0, 0, 1, 2, 3], Heading(0.0, 1.0), [0.5] * 35, 5)
        self.assertEqual((runs.caught[0, :5] + 1).tolist(), [2, 3, 4, 5, 1])
        self.assertEqual((runs.used.tolist(), runs.bins[0, 0, 10].tolist()), ([5], [5, 5, 5, 9]))    # passed 0, 1, 2, 3 and 3 taken
        self.assertEqual(runs.tally[0].tolist(), [0, 1, 4])

    def test_it_can_be_caught_by_its_own_number_on_a_later_way_round(self):
        runs = self.run_from([0, 0, 0, 0, 0, 1, 2], Heading(0.0, 1.0), [0.5] * 35, 5)
        self.assertEqual((int(runs.caught[0, 4]) + 1, runs.ending(0, 4)), (1, (1, 5_000_000, 0, 5)))

    def test_after_1000_boxes_without_a_catch_it_turns_one_radian_and_is_launched_again_as_often_as_needed(self):
        # the sixth finds its whole row taken: 200 rounds, then turned. Circles so small that few are met need more turns
        runs = self.run_from([0, 0, 0, 0, 0, 0, 1], Heading(0.0, 1.0), [0.5] * 35, 6)
        launch, millionths, row, col = runs.ending(0, 5)
        self.assertEqual((launch, runs.tally[0].tolist()), (2, [1, 2, 5]))
        self.assertAlmostEqual(millionths / 1e6, row * math.sin(1) + col * math.cos(1), places=6)
        self.assertEqual(int(runs.bins[0, 0, 10, 3]), 0 + 1 + 2 + 3 + 4 + 1000)   # every way round of the first launch is counted
        tiny = self.run_from([0] * 7, Heading(0.0, 1.0), [1e-9] * 5 + [2e-4] * 30, 7)
        self.assertGreater(int(tiny.tally[0, MOST]), 2)
        self.assertEqual(len(set(tiny.caught[0, :7].tolist())), 7)

    def test_going_on_for_worst_changes_nothing_of_top(self):
        top, both = (runs_of_a(self.draw, ALL_WAYS[:4], [1])[0] for _ in range(2))
        only = Runs(top.tables, top.path, top.radius, top.setting, rules.RandomRows(top.random.names), top.row, ends=True)
        only.fly(7)
        self.assertTrue((only.caught[:, :7] == both.caught[:, :7]).all() and (only.end_step[:, :7] == both.end_step[:, :7]).all())
        self.assertTrue((only.bins[:, 0] == both.bins[:, 0]).all() and not only.bins[:, 1].any() and both.bins[:, 1].any())
        self.assertEqual(both.taken.sum(axis=1).tolist(), [28] * len(both.taken))

    def test_bs_first_run_is_as_top_and_the_first_repeats_are_the_same_however_many_are_made(self):
        for way, kind in ((ALL_WAYS[3], 2), (ALL_WAYS[9], 11), (ALL_WAYS[22], 5)):
            its, what = runs_of_a(self.draw, [way], [4])
            whole = np.vstack([runs.caught[:, :7] for runs in runs_of_b(self.draw, way, kind, 4, 300)])
            self.assertEqual(whole[0].tolist(), its.caught[what.index((way, kind, 4)), :7].tolist())
            for repeats, batch in ((40, None), (300, 128), (300, 7)):
                some = np.vstack([runs.caught[:, :7] for runs in runs_of_b(self.draw, way, kind, 4, repeats, batch)])
                self.assertTrue((some == whole[:repeats]).all(), (way, repeats, batch))

    def test_which_recipes_are_flown_beside_it_changes_nothing_of_a_run(self):
        # a wider circle beside it makes the paths' lists longer, other seeds share them: the run stays what it was
        alone = Draw(rules.POWERBALL, MAINS, 6306, 1598, 120, ALL_FIELDS[:1])
        its, _ = runs_of_a(alone, [ALL_WAYS[6]], [3])
        many, what = runs_of_a(self.draw, ALL_WAYS[4:9], [1, 3])
        same = what.index((ALL_WAYS[6], 0, 3))
        self.assertEqual(told(its, 0, 28), told(many, same, 28))
        self.assertTrue(bins_alike(its.bins[0], many.bins[same]))

    def test_the_known_example_is_the_references_and_another_answer_is_refused(self):
        pcf_flight.check_flight()
        draw, sizes = Draw(rules.POWERBALL, MAINS, 6306, rules.EXAMPLE_TARGET, 60, ALL_FIELDS), pcf_flight.EXAMPLE_SIZES
        draw.reach = max(sizes)
        degrees = pcf_flight.EXAMPLE_DEGREES
        headings = ([Heading(0.0, 1.0), *(rules.ANY_HEADINGS[degree] for degree in degrees[0])],
                    [rules.ANY_HEADINGS[degree] for degree in degrees[1]])
        for run in range(2):
            caught, ends, _, tally = draw.plainly(list(enumerate(headings[run])), [sizes[run]] * 35, rules.EXAMPLE_SEED, run + 1, 28)
            self.assertEqual(tuple(number + 1 for number in caught), pcf_flight.EXAMPLE_CAUGHT[run])
            self.assertEqual((sum(one[1] for one in ends), *tally), pcf_flight.EXAMPLE_FIGURES[run][1:])
        self.assertGreater(min(one[2] for one in pcf_flight.EXAMPLE_FIGURES), 0)        # both had to launch again
        for name in ('EXAMPLE_CAUGHT', 'EXAMPLE_FIGURES'):
            with mock.patch.object(pcf_flight, name, getattr(pcf_flight, name)[::-1]), self.assertRaisesRegex(
                    rules.Stopped, 'does not fly the known example as it must'):
                pcf_flight.check_flight()

    def test_the_counts_of_b_on_the_powerballs_board_are_near_the_exact_chances(self):
        # one particle, nothing taken: along a path each number's chance can be worked out. 10,000 repeats beside it
        draw = Draw(rules.POWERBALL, BALLS, 6307, 1598, 150, ALL_FIELDS)
        for way, kind in ((ALL_WAYS[0], 1), (ALL_WAYS[17], 10)):
            start, radius, left, exact = draw.known.starts(way)[0], draw.radii[kind], 1.0, [0.0] * 20
            for launch in (1, 2):
                for *_, number, near in draw.launch(start.number, start.heading, launch):
                    if near < radius[number] - 1e-9:
                        exact[number] += left * (1 - near / radius[number])
                        left *= near / radius[number]
            counts = np.bincount(runs_of_b(draw, way, kind, 1, 10000)[0].caught[:, 0], minlength=20)
            self.assertLess(left, 1e-9)
            error = np.sqrt(10000 * np.array(exact) * (1 - np.array(exact))) + 0.5
            self.assertTrue((np.abs(counts - 10000 * np.array(exact)) < 4.5 * error).all(), (counts.tolist(), exact))
            self.assertFalse((np.abs(np.roll(counts, 1) - 10000 * np.array(exact)) < 4.5 * error).all())    # planted: one number on


@needs_flight
class TheStops(unittest.TestCase):

    def one_run(self, radius) -> Runs:
        paths = pcf_path.Paths(MAINS, range(1, 36), 0.5)
        heading = Heading(0.0, 1.0)
        return Runs(Tables(paths), [[paths.path(number, (heading,)) for number in range(7)]] * 2, [[0.5] * 35, radius], [0, 1],
                    rules.RandomRows([rules.run_name(rules.CATCH, rules.POWERBALL, rules.MAIN, 1598, rules.SEEDS[1][1])]), [0, 0])

    def test_a_particle_that_is_never_caught_stops_the_run_which_says_which(self):
        # in the second run only number 2 has a circle, and the first particle takes it: nothing is left for the second
        radius = [0.0] * 35
        radius[1] = 0.5
        runs = self.one_run(radius)
        with mock.patch.object(pcf_path, 'LAUNCHES', 3), self.assertRaises(pcf_flight.NeverCaught) as stopped:
            runs.fly(7)
        self.assertEqual((stopped.exception.run, stopped.exception.particle, stopped.exception.number), (1, 2, 2))
        self.assertEqual(max(piece for _, piece in runs.tables.paths.pieces), 3 * pcf_path.PIECES - 1)      # three launches and no more
        self.assertIn('Particle 2, from number 2, was not caught in 3 launches of 1,000 boxes each', str(stopped.exception))

    def test_without_the_c_file_or_with_another_it_says_so_and_stops(self):
        with mock.patch.object(pcf_flight, 'FILE', Path('nowhere/pcf_flight.dll')), self.assertRaisesRegex(
                rules.Stopped, 'pcf_flight.dll, and it is not there. Nothing was written'):
            self.one_run([0.5] * 35).fly(7)
        with mock.patch.object(pcf_flight, 'FILE', Path(__file__)), self.assertRaisesRegex(rules.Stopped, 'it cannot be used'):
            self.one_run([0.5] * 35).fly(7)
        with mock.patch.object(ctypes, 'sizeof', lambda form: 8), self.assertRaisesRegex(rules.Stopped, 'built from another pcf_flight.c'):
            self.one_run([0.5] * 35).fly(7)

    def test_wrong_shapes_and_places_are_refused_before_the_c_reads_them(self):
        paths = pcf_path.Paths(MAINS, range(1, 36), 0.5)
        path, random = [[paths.path(number, (Heading(0.0, 1.0),)) for number in range(7)]], rules.RandomRows(['any'])
        for change, words in (({'path': [[0] * 6]}, 'path has the shape'), ({'radius': [[0.5] * 34]}, 'radius has the shape'),
                              ({'row': [1]}, 'row names one that is not there'), ({'path': [[7] * 7]}, 'path names one that is not there'),
                              ({'setting': [1]}, 'setting names one'), ({'heading': [[0] * 6]}, 'heading has the shape'),
                              ({'heading': [[0] * 6 + [1]]}, 'heading names one that its path does not have')):
            its = {'path': path, 'radius': [[0.5] * 35], 'setting': [0], 'random': random, 'row': [0]} | change
            with self.assertRaisesRegex(ValueError, words):
                Runs(Tables(paths), **its)


if __name__ == '__main__':
    unittest.main()
