"""The rules of PCF (R-062, probabilistic capture fields): the boards, the loops, what is known before a draw, and the
named random numbers.

What this file is for
    Seven particles set out from seven numbers of a board, each in a straight line, and are caught one after another by
    the circles of other numbers. This file says from which numbers they start, which way they fly, and how wide each
    number's circle is, all from the draws before the target and from nothing else: the class Before is given those
    draws alone, so it cannot see the target. It also makes the random numbers, each run of them by its name.
    How a path runs round the board is pcf_path.py's work, and the flight itself pcf_flight.py's.

    Inside the program a number is counted from 0: number 1 is 0, as its box on the board is. Rows, columns and exit
    places are counted from 0 too. They are written from 1 in the database, and where a message names them.

Which part of the specification it carries out
    exchange/PCF/DESIGN/PCF_DESIGN.md, sections 5, 8 and 9; of exchange/PCF/PCF_BASELINE.md BRD-1 to BRD-3, LCH-1 to
    LCH-9, CIR-1, CIR-2, WGT-1 to WGT-3, PBL-1 to PBL-4, SED-1 to SED-5, RNK-3 and GRD-1 (RAT-206).

Which of the project's own modules it uses
    None. NumPy, for its PCG64 numbers and for arrays.

What uses it
    Every other program of PCF, and the tests.
"""
from __future__ import annotations

import hashlib
from dataclasses import dataclass
from math import atan2, cos, fsum, hypot, pi, sin
from typing import NamedTuple

import numpy as np

# The version of everything that can change a forecast: this file, pcf_path.py and the flight. Raise it by hand whenever
# a forecast can change; a database made by other rules is then left as it is, and a new one is begun.
RULES = 'PCF-1'

# The games, as the project writes them, and the names of the two barrels.
POWERBALL, OZLOTTO = 'POWERBALL', 'OZLOTTO'
MAIN, POWERBALL_BARREL = 'MAIN', 'POWERBALL'

# The loops, by the names that the lists, the database and the reports have for them, in the order that settles the last
# ties; and their values.
START, LENGTH, VECTOR, CIRCLE, SHARE, SEED = LOOPS = (
    'STARTING_NUMBERS_TYPE', 'PRIOR_HISTORY_LENGTH_CONSIDERED', 'INITIAL_VECTOR_TYPE', 'CIRCLE', 'RADIUS_SHARE', 'SEED')
LAST_DRAW, MOST_DRAWN, LEAST_DRAWN = STARTING_NUMBERS_TYPES = ('LAST_DRAW', 'MOST_DRAWN', 'LEAST_DRAWN')
RECENT, ALL = PRIOR_HISTORY_LENGTHS = ('RECENT', 'ALL')
AVERAGE, REVERSED, SAME_NUMBER, ANY = INITIAL_VECTOR_TYPES = (
    'EXIT_PLACE_AVERAGE', 'EXIT_PLACE_AVERAGE_REVERSED', 'SAME_NUMBER_AVERAGE', 'ANY')
# What stands for the history where none is used: LAST_DRAW with ANY, which is there once only.
NOT_USED = 'NOT_USED'
# The whole circles in boxes: small touches the sides of a box, large its corners. With each, whether it is weighted.
SMALL, LARGE = 0.5, 0.5 ** 0.5
CIRCLES = {'small_radius_unweighted': (SMALL, False), 'small_radius_weighted': (SMALL, True),
           'large_radius_unweighted': (LARGE, False), 'large_radius_weighted': (LARGE, True)}

# A RECIPE'S ID: a number of eight figures that says its settings, so that it is the same in both games, in A and in B
# and in every database, and can be looked up years later. In order: a figure for the starting numbers, one for the
# history, one for the vector, one for the circle, three for the share of it in %, and one for the seed. So 11140601 is
# LAST_DRAW, RECENT, EXIT_PLACE_AVERAGE, large_radius_weighted, 60%, seed 1. NO FIGURE MAY EVER BE CHANGED, or given to
# another value later; a new value gets one that was never used. A 9 in the first place is for what is no combination.
FIGURES = {START: {LAST_DRAW: 1, MOST_DRAWN: 2, LEAST_DRAWN: 3}, LENGTH: {NOT_USED: 0, RECENT: 1, ALL: 2},
           VECTOR: {AVERAGE: 1, REVERSED: 2, SAME_NUMBER: 3, ANY: 4},
           CIRCLE: {'small_radius_unweighted': 1, 'small_radius_weighted': 2, 'large_radius_unweighted': 3,
                    'large_radius_weighted': 4}}
# The same settings in plain English, for the database, the page and whoever asks what an ID was.
ENGLISH = {
    START: {LAST_DRAW: 'The particles start from the last draw\'s numbers.',
            MOST_DRAWN: 'The particles start from the numbers drawn most often.',
            LEAST_DRAWN: 'The particles start from the numbers drawn least often.'},
    LENGTH: {NOT_USED: 'No other draw is looked at.', RECENT: 'Mostly the latest draws count.',
             ALL: 'All earlier draws count alike.'},
    VECTOR: {AVERAGE: 'They fly the way the balls have moved on average at the same exit place.',
             REVERSED: 'They fly exactly opposite to the way the balls have moved on average at the same exit place.',
             SAME_NUMBER: 'They fly the way the balls have moved on average after the same number had come.',
             ANY: 'They fly any way at all, by pure chance.'},
    CIRCLE: {'small_radius_unweighted': 'Each number has a small circle, all of one size.',
             'small_radius_weighted':
                 'Each number has a small circle, larger if it was drawn more often than expected.',
             'large_radius_unweighted': 'Each number has a large circle, all of one size.',
             'large_radius_weighted':
                 'Each number has a large circle, larger if it was drawn more often than expected.'},
    SHARE: 'The circles are used to {}% of their radius.', SEED: 'Agreed seed {}.'}
FRESH_IN_ENGLISH = 'A fresh seed, this database\'s own.'
# The seed's figure: 1 to 5 the agreed ones; a fresh one, of which each database has its own; and B's five together.
FRESH_SEED, FIVE_TOGETHER = 9, 0

# RECENT: the most and least drawn are counted over this many draws, and a move counts half of the one three later.
RECENT_DRAWS, HALF_AFTER = 25, 3
# An average move shorter than this, in boxes, has no direction. The particle then flies one radian clockwise from
# straight right (the owner, decision log entry 1582).
NO_MOVE = 1e-12
# ANY flies in one of these many directions, the middle of each degree.
DEGREES = 360

# The five seeds: the output values of the NIST Randomness Beacon 2.0 at 10:30 UTC on 31 October 2026 and the four days
# after it, fixed by that rule before they were read. {number: (the pulse's time, its value)}. They never change.
SEEDS = {
    1: ('2026-10-31T10:30:00.000Z', 'E9C629FAC8D346CB5394E9D436D3DB5CCFA88024520F8591E9936DB6A521FD01'
                                    '6560B48692D3DAF21587D8F219AE0BFB75C36790F7DCD8959D777E5AF1C79F97'),
    2: ('2026-11-01T10:30:00.000Z', '08B3E88F8CCB26BB30F52F3B7C979D4993897642F20EFF3E3DA1C42286A85901'
                                    'A8237E3A9334BFC70C03EC0B97525B25F49B4EE600EB50654764DC58954374AA'),
    3: ('2026-11-02T10:30:00.000Z', '8D06AA774C4358A51167B4E0FEDC178A56609EC77F82F8FE10CA5DA49E97F8C2'
                                    '68A48F0B7624D326946E90FB9234C06CF6AF2383CD1F96B32CB1E616CCE096E7'),
    4: ('2026-11-03T10:30:00.000Z', '11215604AAB766C2B9F7631FF9C68E5A7A923E368B6C9128D9A5F3870C20014B'
                                    'DA2506512C889E0BECA7F40707A0C66F65378F1FFE9C59BBB17F1C987C03E945'),
    5: ('2026-11-04T10:30:00.000Z', '5B942C4541874874CC0CEC35C649A4F5AE8FB517B6B6248687E292E3AAEFABE2'
                                    '7AB6C2EDBBFBE455B9905F44ECD5D4BFACDCCB49FC565E3BCF3E33BABEAE3FA8'),
}

# What a run of random numbers is for: catching, ANY's directions, the order that settles ties.
CATCH, TIE = 'CATCH', 'TIE'
# Each run comes in blocks of so many numbers for each repeat.
BLOCK = 64
# A raw number has 64 bits; the last 11 are dropped, and what is left is counted in steps of this size, from 0 to 1.
DROPPED_BITS, STEP = 11, 2.0 ** -53

# The worked example of the named random numbers, which is tried at every start: {(use, barrel, block, repeat): the 1st,
# 2nd and 64th number}, all of Powerball 1598 and seed 1; and the first seven numbers of its tie order, from 1.
EXAMPLE_TARGET, EXAMPLE_SEED = 1598, 1
EXAMPLE = {
    (CATCH, MAIN, 0, 1): (0.43692270629755536, 0.9484836266882519, 0.0768447808380428),
    (CATCH, MAIN, 0, 10000): (0.6883964133540343, 0.25535824267046003, 0.9262775983464258),
    (CATCH, MAIN, 1, 2): (0.7473141660868579, 0.8735499660388656, 0.643468329826177),
    (ANY, POWERBALL_BARREL, 0, 1): (0.7198570909866919, 0.46299286105613446, 0.5064473435833172),
}
EXAMPLE_TIE_ORDER = (20, 17, 21, 31, 11, 5, 23)
# What is said when this PC gives another answer.
NOT_OURS = (f'Nothing was written. NumPy {np.__version__} is in use: tell Claude, and use no result that was made with '
            f'it.')


class Stopped(RuntimeError):
    """PCF cannot go on. Its words are for the owner: what occurred, where, why, and what to do."""


@dataclass(frozen=True)
class Board:
    """One barrel laid out as boxes side by side, row by row, number 1 at the top left. What leaves it on one side comes
    in at the other. key: its number in the database.  particles: how many start on it, and are caught for a ticket.
    For example Board(1, 'MAIN', 47, 7, 7, 7): 47 numbers in 7 rows of 7, the last two boxes empty."""
    key: int
    name: str
    numbers: int
    rows: int
    cols: int
    particles: int

    def box(self, number: int) -> tuple:
        """The (row, column) of a number's box."""
        return divmod(number, self.cols)


BOARDS = {POWERBALL: (Board(1, MAIN, 35, 7, 5, 7), Board(2, POWERBALL_BARREL, 20, 4, 5, 1)),
          OZLOTTO: (Board(1, MAIN, 47, 7, 7, 7),)}


class Way(NamedTuple):
    """One way of launching: a value of each of the first three loops."""
    start: str
    length: str
    vector: str

    @property
    def id(self) -> int:
        """The first three figures of its recipes' IDs, for example 111: LAST_DRAW, RECENT, EXIT_PLACE_AVERAGE."""
        return (100 * FIGURES[START][self.start] + 10 * FIGURES[LENGTH][self.length] + FIGURES[VECTOR][self.vector])


class Field(NamedTuple):
    """One kind of circle: a value of CIRCLE with its size and weighting, and a share of it from 0 to 1."""
    circle: str
    size: float
    weighted: bool
    share: float

    @property
    def id(self) -> int:
        """The next four figures, for example 4060: large_radius_weighted, 60%."""
        return 1000 * FIGURES[CIRCLE][self.circle] + round(100 * self.share)


def ways(starts, lengths, vectors) -> list:
    """Every Way that the three lists ask for, in their order; each list holds values of its loop. All of them give 23.
    LAST_DRAW with ANY uses no history and is there once, as Way('LAST_DRAW', 'NOT_USED', 'ANY')."""
    return list(dict.fromkeys(Way(start, NOT_USED if (start, vector) == (LAST_DRAW, ANY) else length, vector)
                              for start in starts for length in lengths for vector in vectors))


def fields(circles, percentages) -> list:
    """Every Field that the two lists ask for, in their order: names of CIRCLES, and whole percentages of the circle.
    For example fields(['small_radius_weighted'], [20]) is [Field('small_radius_weighted', 0.5, True, 0.2)]."""
    return [Field(circle, *CIRCLES[circle], percentage / 100) for circle in circles for percentage in percentages]


def recipe_id(way: Way, field: Field, seed: int) -> int:
    """The ID of one combination of the loops: eight figures, see FIGURES. For example 11140601."""
    return 100_000 * way.id + 10 * field.id + seed


def in_english(way: Way, field: Field, seed: int) -> str:
    """What a recipe is, in plain English, a sentence for each setting: 'The particles start from ... Agreed seed 1.'"""
    return ' '.join((
        ENGLISH[START][way.start], ENGLISH[LENGTH][way.length], ENGLISH[VECTOR][way.vector],
        ENGLISH[CIRCLE][field.circle], ENGLISH[SHARE].format(round(100 * field.share)),
        FRESH_IN_ENGLISH if seed == FRESH_SEED else ENGLISH[SEED].format(seed)))


# ---------------------------------------------------------------------------------------------- the random numbers


def run_name(use: str, game: str, barrel: str, target: int, pulse: str) -> str:
    """The name of the run of random numbers that one use, CATCH or ANY, has for a barrel, a target and a seed.
    target: the draw's number.  pulse: the seed's value. 'PCF|CATCH|POWERBALL|MAIN|1598|seed|E9C6...9F97', for example.
    """
    return f'PCF|{use}|{game}|{barrel}|{target}|seed|{pulse}'


def tie_name(game: str, barrel: str, target: int) -> str:
    """The name of the run that settles ties. It has no seed in it: the tie order is the same for all of them."""
    return f'PCF|{TIE}|{game}|{barrel}|{target}'


def random_block(run: str, block: int, rows: int, first_row: int = 0) -> np.ndarray:
    """One block of a run: rows x 64 numbers from 0 to 1. Row r is repeat r + 1's own, and A uses row 0; a row holds the
    same numbers however many are asked for. first_row: where to begin, for a batch of repeats."""
    digest = hashlib.sha256(f'{run}|block|{block}'.encode('ascii')).digest()
    generator = np.random.PCG64(int.from_bytes(digest, 'big'))
    if first_row:
        generator.advance(BLOCK * first_row)
    return ((generator.random_raw(BLOCK * rows) >> np.uint64(DROPPED_BITS)) * STEP).reshape(rows, BLOCK)


class RandomRows:
    """Random numbers for a list of flights' runs, made block by block as they are needed.

    values: rows x columns. Each name of `names` has `rows` rows, one under the other. A has one row for each of its
    seeds; B has one name and a row for each repeat of a batch."""

    def __init__(self, names, rows: int = 1, first_row: int = 0) -> None:
        """names: as run_name() gives them.  rows, first_row: which repeats of each, as in random_block()."""
        self.names, self.rows, self.first_row, self.blocks = list(names), rows, first_row, 0
        self.values = np.empty((len(self.names) * rows, 0))
        self.more()

    def more(self) -> None:
        """One more block for every row."""
        block = np.vstack([random_block(name, self.blocks, self.rows, self.first_row) for name in self.names])
        self.values, self.blocks = np.hstack([self.values, block]), self.blocks + 1


def tie_ranks(game: str, board: Board, target: int) -> list:
    """Each number's place, from 1, in the one shuffled order that settles every tie of a board at a target: the numbers
    sorted by the first random numbers of its run, the smallest first. For Powerball 1598 [32, 34, 12, ...]: number 1 is
    32nd."""
    values, ranks = random_block(tie_name(game, board.name, target), 0, 1)[0, :board.numbers], [0] * board.numbers
    for place, number in enumerate(np.argsort(values, kind='stable').tolist(), 1):
        ranks[number] = place
    return ranks


def check_random_numbers() -> None:
    """Make the worked example again and compare it in every digit. Refuses if this PC makes other random numbers, for
    then every forecast would be another one."""
    for (use, barrel, block, repeat), wanted in EXAMPLE.items():
        name = run_name(use, POWERBALL, barrel, EXAMPLE_TARGET, SEEDS[EXAMPLE_SEED][1])
        its = random_block(name, block, 1, repeat - 1)[0]
        if (its[0], its[1], its[-1]) != wanted:
            raise Stopped(f'The random numbers made here are not those of PCF: block {block} of repeat {repeat}, {use} '
                          f'{barrel}, begins with {float(its[0])!r} and not with {wanted[0]!r}. {NOT_OURS}')
    ranks = tie_ranks(POWERBALL, BOARDS[POWERBALL][0], EXAMPLE_TARGET)
    first = tuple(ranks.index(place) + 1 for place in range(1, len(EXAMPLE_TIE_ORDER) + 1))
    if first != EXAMPLE_TIE_ORDER:
        raise Stopped(f'The order that settles ties begins here with {first}, not with {EXAMPLE_TIE_ORDER}. {NOT_OURS}')


# ------------------------------------------------------------------------------------------------------- directions


class Heading(NamedTuple):
    """A direction, one box long: so much down and so much across to the right."""
    down: float
    across: float

    def launched(self, launch: int) -> Heading:
        """The direction of a launch, the first being 1: each later one is turned one radian further clockwise. It is
        worked out afresh from the first, so that no small error grows."""
        if launch == 1:
            return self
        angle = atan2(self.down, self.across) + launch - 1
        return Heading(sin(angle), cos(angle))


# Where a particle goes that has no direction; and ANY's 360, the middle of each degree, clockwise from straight right.
ONE_RADIAN = Heading(sin(1.0), cos(1.0))
ANY_ANGLES = [(degree + 0.5) * pi / 180 for degree in range(DEGREES)]
ANY_HEADINGS = tuple(Heading(sin(angle), cos(angle)) for angle in ANY_ANGLES)


def heading_of(down: float, across: float) -> tuple:
    """(Heading, whether there was none) of an average move. One shorter than NO_MOVE has no direction."""
    length = hypot(down, across)
    return (ONE_RADIAN, True) if length < NO_MOVE else (Heading(down / length, across / length), False)


def turns(values) -> np.ndarray:
    """Which of ANY's headings random numbers from 0 to 1 choose, 0 to 359: an array of the same shape. The numbers come
    from the run of its own that ANY has, so nothing about the circles goes into a direction."""
    return np.floor(DEGREES * np.asarray(values)).astype(np.int64)


def step(start: int, end: int, size: int) -> int:
    """How far from one row (or column) to another the shorter way round, more being down (or right). size: how many
    rows there are. Just half way round is as short one way as the other, and counts as none."""
    shortest = (end - start + size // 2) % size - size // 2
    return 0 if 2 * abs(shortest) == size else shortest


def move(board: Board, start: int, end: int) -> tuple:
    """(down, across) from one number's box to another's, each the shorter way round. In 7 rows of 5, from number 1 to
    number 35, both counted from 0 here: move(board, 0, 34) is (-1, -1), up and to the left over the corner."""
    (row, col), (to_row, to_col) = board.box(start), board.box(end)
    return step(row, to_row, board.rows), step(col, to_col, board.cols)


def average(moves, length: str) -> tuple:
    """(down, across), the average of some moves, the oldest first. ALL: each alike. RECENT: each counts half of the one
    three later in the list. The sums are exact to the last digit, whatever the order."""
    parts = [0.5 ** (later / HALF_AFTER) if length == RECENT else 1.0 for later in range(len(moves) - 1, -1, -1)]
    whole = fsum(parts)
    return tuple(fsum(part * one[side] for part, one in zip(parts, moves)) / whole for side in range(2))


@dataclass(frozen=True)
class Start:
    """How one particle sets out.

    number: the number it starts from.  place: the exit place whose moves were averaged; None where the number's own
    were, and under ANY.  down, across: the average move; under ANY the heading that chance gave.
    heading: where it flies.
    borrowed: SAME_NUMBER_AVERAGE had no move of the number's own, and took its exit place's average.
    no_direction: the average came to nought."""
    number: int
    place: int | None
    down: float
    across: float
    heading: Heading
    borrowed: bool = False
    no_direction: bool = False


class Before:
    """All that is known of a board's numbers before one target, from the earlier draws and nothing else.

    draws: how many earlier draws there are.  times, times_recent: how often each number came, in all of them and in the
    last 25.  last_draw, last_place: in which of them, the oldest being 0, and at which exit place it last came; None if
    never.  ranks: each number's place in the tie order."""

    def __init__(self, board: Board, earlier, ranks) -> None:
        """earlier: the draws before the target and no others, the oldest first, each its numbers in the order they came
        out.  ranks: as tie_ranks() gives them. Refuses fewer than two draws: there would be no move to go by."""
        if len(earlier) < 2:
            raise Stopped(f'A forecast needs at least two earlier draws, and there are {len(earlier)}: with fewer, '
                          f'there is no move to go by. Ask for a later draw.')
        self.board, self.draws, self.ranks = board, len(earlier), list(ranks)
        self.last, self.came = list(earlier[-1]), [[] for _ in range(board.numbers)]
        for draw, numbers in enumerate(earlier):
            for place, number in enumerate(numbers):
                self.came[number].append((draw, place))
        self.times = [len(its) for its in self.came]
        self.times_recent = [sum(draw >= self.draws - RECENT_DRAWS for draw, _ in its) for its in self.came]
        self.last_draw = [its[-1][0] if its else None for its in self.came]
        self.last_place = [its[-1][1] if its else None for its in self.came]
        self.moves = [[move(board, *pair) for pair in zip(*two)] for two in zip(earlier, earlier[1:])]   # [draw][place]
        self.place_averages = {length: [average([its[place] for its in self.moves], length)
                                        for place in range(board.particles)] for length in PRIOR_HISTORY_LENGTHS}

    def starting_numbers(self, start: str, length: str) -> list:
        """The numbers the particles start from, in launch order. The most or least drawn are counted over all earlier
        draws (ALL) or the last 25 (RECENT), and equal counts go by the tie order."""
        if start == LAST_DRAW:
            return list(self.last)
        counts, sign = self.times_recent if length == RECENT else self.times, -1 if start == MOST_DRAWN else 1
        order = sorted(range(self.board.numbers), key=lambda number: (sign * counts[number], self.ranks[number]))
        return order[:self.board.particles]

    def own_moves(self, number: int) -> list:
        """The moves that were made after this number's own earlier appearances, the oldest first. Its last appearance
        gives none if it was in the last draw, for what came after that is the target."""
        return [self.moves[draw][place] for draw, place in self.came[number] if draw < self.draws - 1]

    def starts(self, way: Way, turned=()) -> list:
        """The Start of each particle, in launch order. turned: for ANY, which of the 360 headings each particle has."""
        found = []
        for order, number in enumerate(self.starting_numbers(way.start, way.length)):
            if way.vector == ANY:
                heading = ANY_HEADINGS[turned[order]]
                found.append(Start(number, None, *heading, heading))
                continue
            # A number that was never drawn has no exit place, and takes that of its launch order.
            place = order if self.last_place[number] is None else self.last_place[number]
            own = self.own_moves(number) if way.vector == SAME_NUMBER else []
            down, across = average(own, way.length) if own else self.place_averages[way.length][place]
            if way.vector == REVERSED:
                down, across = 0.0 - down, 0.0 - across                     # nought stays nought, without a sign
            heading, none = heading_of(down, across)
            found.append(Start(number, None if own else place, down, across, heading,
                               way.vector == SAME_NUMBER and not own, none))
        return found

    def weights(self) -> list:
        """Each number's weight: how often it came over how often it would have on average. One that never came counts
        as drawn once (the owner, decision log entry 1647)."""
        expected = self.board.particles * self.draws / self.board.numbers
        return [max(times, 1) / expected for times in self.times]

    def radii(self, field: Field) -> list:
        """Each number's radius in boxes for one kind of circle: the circle x the share x the number's weight, or 1."""
        weights = self.weights() if field.weighted else [1.0] * self.board.numbers
        return [field.size * field.share * weight for weight in weights]
