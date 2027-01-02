"""The flight of PCF (R-062): it hands runs to the one flight routine in C, for A and for B, and takes the answers back.

What this file is for
    A run is one simulated predicted draw on one board: its particles fly one after another until each is caught. The
    flying itself is done by pcf_flight.c, built as pcf_flight.dll beside this file. Here the numbers are laid out as
    that file wants them, pieces of path and random numbers are added when a run asks for more, and a run that cannot
    end is stopped. A hands over one run for each recipe of a draw; B the repeats of one setting.
    There is no other way of flying in the program: without the C file, or with one that fails its known example, PCF
    says so and stops. The same routine in plain Python lies with the tests, and is what the C is held to.

Which part of the specification it carries out
    exchange/PCF/DESIGN/PCF_DESIGN.md, section 10; of exchange/PCF/PCF_BASELINE.md FLT-1, FLT-4 to FLT-7, SNG-2, SNG-5
    and RUN-1 (RAT-206).

Which of the project's own modules it uses
    pcf_rules      the boards, headings and random numbers of the known example
    pcf_path       the paths

What uses it
    The tests; from part 2 of step 7a on, pcf_draw.py and pcf_run.py.
"""
from __future__ import annotations

import ctypes
import functools
import itertools
import os
from pathlib import Path

import numpy as np

import pcf_path
import pcf_rules as rules

# The built file. On Linux, where the tests run in the cloud, it has a name of its own: Python would take a
# pcf_flight.so there for this module.
FILE = Path(__file__).resolve().with_name('pcf_flight.dll' if os.name == 'nt' else 'pcf_flight_linux.so')
# What the C file's constants of the same names say.
FINISHED, WANTS_PATH, WANTS_NUMBERS, ANOTHER_FORM = 0, 1, 2, -1
BINS, FIGURES, ENDS, TALLIES = 11, 4, 2, 3
# The columns of the tally of a setting's flights.
AGAIN, MOST, PASSED = range(TALLIES)
# How many paths and pieces the tables of addresses have room for at first. They are doubled when that is not enough.
FIRST_PATHS, FIRST_PIECES = 64, 8

WHOLE, PLACE = ctypes.c_int64, ctypes.c_void_p


class Work(ctypes.Structure):
    """All that goes into the C routine and comes out: the same fields in the same order as Work in pcf_flight.c, which
    says what each is."""
    _fields_ = [
        *((name, WHOLE) for name in ('size', 'runs', 'particles', 'numbers', 'flights', 'room', 'pieces_a_launch',
                                     'pieces')),
        *((name, PLACE) for name in ('near_by', 'number', 'found', 'width', 'path', 'radius', 'setting', 'row',
                                     'heading', 'random')),
        ('columns', WHOLE),
        *((name, PLACE) for name in ('flown', 'at_piece', 'used', 'taken', 'passed', 'caught', 'end_piece', 'end_step',
                                     'bins', 'tally', 'wants'))]


class NeverCaught(rules.Stopped):
    """A particle was not caught in 1,000 launches, which should never happen. run: which of the runs, from 0.
    particle: from 1.  number: the one it started from, from 1. The caller says which recipe and draw it was."""

    def __init__(self, run: int, particle: int, number: int) -> None:
        super().__init__(f'Particle {particle}, from number {number}, was not caught in {pcf_path.LAUNCHES:,} launches '
                         f'of {pcf_path.LIMIT:,} boxes each. It is given no number and is not left out either: nothing '
                         f'of this draw is written, and what was finished before it stays. This should never happen. '
                         f'Tell Claude: it is looked into before anything else.')
        self.run, self.particle, self.number = run, particle, number


@functools.cache
def routine(file: Path):
    """The C routine out of its built file, which is loaded once, by its full path. Refuses if it is not there, cannot
    be loaded or is not PCF's."""
    advice = 'Nothing was written. PCF_README.md says how the file is built from pcf_flight.c, or restore it from Git.'
    if not file.is_file():
        raise rules.Stopped(f'PCF flies with the file {file}, and it is not there. {advice}')
    try:
        found = ctypes.CDLL(str(file)).pcf_fly
    except (OSError, AttributeError) as fault:
        raise rules.Stopped(f'PCF flies with the file {file}, and it cannot be used: {fault}. {advice}') from None
    found.restype, found.argtypes = WHOLE, [ctypes.POINTER(Work)]
    return found


def place(array):
    """An array's address; none for None."""
    return None if array is None else array.ctypes.data


def laid_out(name: str, values, shape: tuple, kind) -> np.ndarray:
    """Values as the C routine reads them: whole numbers of 64 bits or floats, row after row without gaps. Refuses
    another shape, since the routine reads just as much as it was told is there."""
    array = np.ascontiguousarray(values, dtype=kind)
    if array.shape != shape:
        raise ValueError(f'{name} has the shape {array.shape}, where {shape} is needed')
    return array


class Tables:
    """Where each piece of each path lies in memory, as the C routine looks it up. One for all the runs on a board and
    target, so that a piece found for one run is there for the others. `kept` holds the arrays themselves: an address is
    good only as long as its array is there."""

    def __init__(self, paths: pcf_path.Paths) -> None:
        self.paths, self.kept, size = paths, {}, (FIRST_PATHS, FIRST_PIECES)
        self.near_by, self.number, self.found = (np.zeros(size, dtype=np.uintp) for _ in range(3))
        self.width = np.zeros(size, dtype=np.int64)

    def make_room(self, paths: int, pieces: int) -> None:
        """Tables for at least so many paths and pieces, with what they held."""
        rows, columns = self.width.shape
        if paths <= rows and pieces <= columns:
            return
        size = rows if paths <= rows else 2 * paths, columns if pieces <= columns else 2 * pieces
        for name in ('near_by', 'number', 'found', 'width'):
            old = getattr(self, name)
            new = np.zeros(size, dtype=old.dtype)
            new[:rows, :columns] = old
            setattr(self, name, new)

    def find(self, path: int, piece: int, wanted) -> None:
        """One more piece of a path, for the headings wanted."""
        found, near, number, _ = self.kept[path, piece] = self.paths.find(path, piece, wanted)
        self.make_room(path + 1, piece + 1)
        self.near_by[path, piece], self.number[path, piece], self.found[path, piece] = map(place, (near, number, found))
        self.width[path, piece] = near.shape[1]


class Runs:
    """A list of runs on one board, and how far each has got. fly() takes them on; then these hold the answers:

    caught: runs x flights, the number that caught each flight, from 0.
    end_piece, end_step: the same shape, where each ended, which ending() tells; None if that was not asked for.
    bins: settings x 2 x 11 x 4: for the flights of TOP and those after it, by the tenth of the chance (10: through the
    centre), how often a free circle was asked, how often it caught, the sum of the chances, and how often a taken one
    was passed.
    tally: settings x 3, in the order AGAIN, MOST, PASSED: flights launched more than once, the most launches, flights
    that passed a taken circle."""

    def __init__(self, tables: Tables, path, radius, setting, random: rules.RandomRows, row, heading=None,
                 ends: bool = False) -> None:
        """path: settings x particles, each particle's place in tables.paths.  radius: settings x numbers, in boxes.
        setting: of each run.  random: the random numbers.  row: each run's row of them.
        heading: runs x particles, which heading of the particle's path; None where every path has one alone.
        ends: whether to note where each flight ends, as A does and B does not."""
        board, runs, settings = tables.paths.board, len(setting), len(path)
        self.tables, self.board, self.random = tables, board, random
        self.path = laid_out('path', path, (settings, board.particles), np.int64)
        self.radius = laid_out('radius', radius, (settings, board.numbers), np.float64)
        self.setting = laid_out('setting', setting, (runs,), np.int64)
        self.row = laid_out('row', row, (runs,), np.int64)
        self.heading = laid_out('heading', np.zeros((runs, board.particles)) if heading is None else heading,
                                (runs, board.particles), np.int64)
        for name, its, many in (('path', self.path, len(tables.paths.paths)), ('setting', self.setting, settings),
                                ('row', self.row, len(random.values))):
            if its.size and not 0 <= its.min() <= its.max() < many:
                raise ValueError(f'{name} names one that is not there: there are {many}')
        headings = np.array([len(fan.headings) for _, fan in tables.paths.paths])[self.path][self.setting]
        if not ((self.heading >= 0) & (self.heading < headings)).all():
            raise ValueError('heading names one that its path does not have')
        self.flown, self.at_piece, self.used = (np.zeros(runs, dtype=np.int64) for _ in range(3))
        self.taken = np.zeros((runs, board.numbers), dtype=np.uint8)
        self.passed, self.wants = np.zeros(runs, dtype=np.uint8), np.zeros(runs, dtype=np.uint8)
        room = runs, board.numbers
        self.caught = np.zeros(room, dtype=np.int64)
        self.end_piece, self.end_step = (np.zeros(room, dtype=np.int64) if ends else None for _ in range(2))
        self.bins = np.zeros((settings, ENDS, BINS, FIGURES))
        self.tally = np.zeros((settings, TALLIES), dtype=np.int64)
        self.tally[:, MOST] = 1

    def fly(self, flights: int) -> None:
        """Every run on, until it has made so many flights in all: the board's particles for TOP; for WORST, all its
        numbers but that many. Refuses if a particle is not caught in 1,000 launches."""
        self.tables.make_room(len(self.tables.paths.paths), 1)
        while self.call(flights):
            if (self.wants == WANTS_NUMBERS).any():
                self.random.more()
            self.add_path(np.flatnonzero(self.wants == WANTS_PATH))

    def ending(self, run: int, flight: int) -> tuple:
        """Where one flight ended, both counted from 0: (launch, millionths, row, col), as pcf_path.Paths.box() says."""
        particle = flight % self.board.particles
        return self.tables.paths.box(int(self.path[self.setting[run], particle]), int(self.heading[run, particle]),
                                     int(self.end_piece[run, flight]), int(self.end_step[run, flight]))

    def call(self, flights: int) -> int:
        """Hand all of it to the C routine once. Returns how many runs still wait for something, which `wants` tells."""
        tables, random = self.tables, self.random.values
        work = Work(ctypes.sizeof(Work), len(self.setting), self.board.particles, self.board.numbers, flights,
                    self.caught.shape[1], pcf_path.PIECES, tables.width.shape[1],
                    *map(place, (tables.near_by, tables.number, tables.found, tables.width, self.path, self.radius,
                                 self.setting, self.row, self.heading, random)), random.shape[1],
                    *map(place, (self.flown, self.at_piece, self.used, self.taken, self.passed, self.caught,
                                 self.end_piece, self.end_step, self.bins, self.tally, self.wants)))
        waiting = routine(FILE)(ctypes.byref(work))
        if waiting == ANOTHER_FORM:
            raise rules.Stopped(f'{FILE} was built from another pcf_flight.c than the one that belongs to this '
                                f'program. Nothing was written. Build it again as PCF_README.md says, or restore both '
                                f'from Git.')
        return waiting

    def add_path(self, waiting: np.ndarray) -> None:
        """Find the pieces of path that these runs wait for, each once, for all the headings that are wanted there."""
        particle = self.flown[waiting] % self.board.particles
        path, piece = self.path[self.setting[waiting], particle], self.at_piece[waiting]
        stuck = np.flatnonzero(piece >= pcf_path.PIECES * pcf_path.LAUNCHES)
        if len(stuck):
            one = stuck[0]
            raise NeverCaught(int(waiting[one]), int(particle[one]) + 1, self.tables.paths.paths[path[one]][0] + 1)
        wanted = sorted(set(zip(path.tolist(), piece.tolist(), self.heading[waiting, particle].tolist())))
        for (one, which), its in itertools.groupby(wanted, key=lambda want: want[:2]):
            self.tables.find(one, which, [heading for *_, heading in its])


# ----------------------------------------------------------------------------------------------- the known example
# Two runs on Powerball's main board, tried at every start; the seven particles of each start from the numbers 1 to 7.
# The first is of A's kind: one particle flies straight right, where its row of five is soon all taken, so that it has
# to be launched again, and the others in six of ANY's directions; the circles are the whole small ones. The second is
# of B's kind: paths with all of ANY's 360 directions, of which it takes seven; circles so small that it needs up to
# three launches and a second block of random numbers. Their random numbers are the first two rows of the worked
# example's run. Both go on until seven numbers are left. What must come out was worked out by the plain Python routine
# of tests/test_pcf_flight.py.
EXAMPLE_DEGREES = ((10, 75, 130, 200, 260, 320), (44, 45, 101, 135, 222, 314, 359))
EXAMPLE_SIZES = (0.5, 0.01)
# The numbers in the order caught, from 1; and for each run how many random numbers it used, how far its flights flew in
# all in the launches that ended them, in millionths of a box, and its tally.
EXAMPLE_CAUGHT = (
    (2, 7, 19, 8, 4, 1, 34, 3, 6, 24, 17, 33, 25, 30, 5, 10, 35, 12, 32, 15,
     22, 18, 14, 29, 16, 20, 9, 31),
    (9, 14, 23, 6, 26, 33, 8, 17, 20, 1, 18, 22, 25, 2, 12, 21, 16, 13, 35, 29,
     31, 28, 27, 19, 4, 15, 10, 32))
EXAMPLE_FIGURES = ((63, 155086590, 1, 2, 21), (74, 7076337853, 1, 3, 21))


def example() -> Runs:
    """The known example, flown."""
    board = rules.BOARDS[rules.POWERBALL][0]
    paths = pcf_path.Paths(board, rules.tie_ranks(rules.POWERBALL, board, rules.EXAMPLE_TARGET), max(EXAMPLE_SIZES))
    straight = [rules.Heading(0.0, 1.0), *(rules.ANY_HEADINGS[degree] for degree in EXAMPLE_DEGREES[0])]
    path = [[paths.path(number, (heading,)) for number, heading in enumerate(straight)],
            [paths.path(number, rules.ANY_HEADINGS) for number in range(board.particles)]]
    random = rules.RandomRows([rules.run_name(rules.CATCH, rules.POWERBALL, board.name, rules.EXAMPLE_TARGET,
                                              rules.SEEDS[rules.EXAMPLE_SEED][1])], rows=2)
    runs = Runs(Tables(paths), path, [[size] * board.numbers for size in EXAMPLE_SIZES], [0, 1], random, [0, 1],
                [[0] * board.particles, EXAMPLE_DEGREES[1]], ends=True)
    runs.fly(board.particles)
    runs.fly(board.numbers - board.particles)
    return runs


def check_flight() -> None:
    """Fly the known example and compare it. Refuses if the C file, or this PC, gives another answer."""
    runs, flights = example(), len(EXAMPLE_CAUGHT[0])
    caught = tuple(tuple((its[:flights] + 1).tolist()) for its in runs.caught)
    flown = [sum(runs.ending(run, flight)[1] for flight in range(flights)) for run in range(len(caught))]
    figures = tuple((int(used), its, *tally) for used, its, tally in zip(runs.used, flown, runs.tally.tolist()))
    if (caught, figures) != (EXAMPLE_CAUGHT, EXAMPLE_FIGURES):
        raise rules.Stopped(f'{FILE} does not fly the known example as it must: it gives {caught} and {figures}, not '
                            f'{EXAMPLE_CAUGHT} and {EXAMPLE_FIGURES}. Nothing was written. Use no result made with it. '
                            f'Build it again as PCF_README.md says, or restore it from Git. If that does not help, '
                            f'tell Claude.')
