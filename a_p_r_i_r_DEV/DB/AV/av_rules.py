"""The calculation of the study AV (average vectors): from a history of draws to every seven forecast.

What this file is for
    The main numbers of each draw are laid row by row in a matrix, as the movies show them. Each number of a draw has a
    companion in the draw before: the number it is taken to have come from. The arrow from the companion to the number
    is so many boxes across, so many down, and one draw forward. The average of a number's last 1 to 5 arrows, carried
    one draw on from where the number is, is its goal; the seven goals, brought onto the matrix by an edge rule and
    settled together into seven different boxes, are the seven forecast for the next draw (TOP). The boxes furthest
    from those goals, by one of two measures, are the seven it would choose last (WORST).

    forecasts() is that whole calculation for one Setting, and nothing else: it is given the draws and the setting, and
    keeps, reads and writes nothing. No score, and no other setting's work, can reach it. A setting is a matrix, a way
    (one of four pairings, or the seven moving together), the number of arrows averaged and an edge rule; settings()
    gives them all, in the published order that settles a follower's last ties.

    Goals are exact: whole numbers over twice the divisor of the average. Distances between boxes are not exact, so two
    sums of distances nearer than EQUAL are taken for equal, and are settled by the rules stated at each function.

Which part of the specification it carries out
    exchange/Claude_Average_Vectors_And_Movies_Proposal_v0_5_20261227.md, sections 2.1 to 2.6
    (decision log, entry 1519).

Which of the project's own modules it uses
    None. NumPy, and SciPy's assignment of seven rows to boxes at the least total.

What uses it
    av_walk.py (the whole experiment on one history), and the tests.
"""
from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np
from scipy.optimize import linear_sum_assignment

# The version of the rules in this file. A comparison with luck counts only between forecasts made by the same rules, so
# any change to what is forecast changes this, and the chance files are then made again.
RULES = 'AV-1'
# How many main numbers a draw has, in both games.
SEVEN = 7
# The four pairings: the least total distance, the least total of squares, the order drawn (first with first), and the
# greatest total distance. TOGETHER is the fifth way: all seven move by the average of their arrows.
LEAST, SQUARES, ORDER, GREATEST, TOGETHER = 'DIST', 'SQUARES', 'DRAWN', 'FAR', 'TOGETHER'
PAIRINGS = (LEAST, SQUARES, ORDER, GREATEST)
WAYS = PAIRINGS + (TOGETHER,)
# How many of the last arrows are averaged.
ARROWS = (1, 2, 3, 4, 5)
# What becomes of a goal off the matrix: it comes back on the other side, or it stops at the edge.
COMES_BACK, STOPS = 'COMES_BACK', 'STOPS'
EDGES = (COMES_BACK, STOPS)
# Two sums of distances nearer than this are equal. (The nearest two unequal sums seen are 66 times further apart.)
EQUAL = 1e-10
# What a pairing is paid for a number that stands still: more than any seven distances, or squares of distances, can be.
STANDS_STILL = {LEAST: 1024., SQUARES: 32768., GREATEST: 1024.}
# The two rules of WORST.
BY_COST, BY_DENSITY = 'COST', 'DENSITY'
# The parts of the work here, as they are timed. The density, which also settles equal costs, is worked out once.
PATHS, SETTLING = 'paths, average arrows and goals', 'settling the boxes'
WORST_BY_DENSITY, WORST_BY_COST = 'WORST by density', 'WORST by cost'


def no_lap(part: str) -> None:
    """What is called at the end of each part of the work when nobody times it."""


@dataclass(frozen=True)
class Layout:
    """A matrix: so many rows and columns, the numbers from 1 laid in it row by row, the last row perhaps not full."""
    rows: int
    cols: int
    numbers: int

    @property
    def name(self) -> str:
        """For example '7x5': rows, then columns."""
        return f'{self.rows}x{self.cols}'


@dataclass(frozen=True)
class Setting:
    """One combination: a way of forecasting. For example Setting(Layout(7, 5, 35), 'DIST', 2, 'COMES_BACK')."""
    layout: Layout
    way: str
    arrows: int
    edge: str

    @property
    def key(self) -> str:
        """Its name, for example '7x5_DIST_X2_COMES_BACK'."""
        return f'{self.layout.name}_{self.way}_X{self.arrows}_{self.edge}'

    @property
    def divisor(self) -> int:
        """What the sum of the arrows is divided by for their average: the arrows, and the seven too when together."""
        return self.arrows * (SEVEN if self.way == TOGETHER else 1)


def layouts(numbers: int) -> list:
    """The matrices of a game with this many main numbers, the fewest rows first: every number of rows whose rectangle
    is the smallest for its columns. A line counts once: 1x35 stands for 35x1 too. Powerball 10, Oz Lotto 12."""
    found = []
    for rows in range(1, numbers):
        cols = math.ceil(numbers / rows)
        if math.ceil(numbers / cols) == rows:
            found.append(Layout(rows, cols, numbers))
    return found


def settings(numbers: int) -> list:
    """Every Setting of a game in the published order: by matrix, then way, then arrows, then edge rule. Powerball 500,
    Oz Lotto 600."""
    return [Setting(layout, way, arrows, edge) for layout in layouts(numbers) for way in WAYS for arrows in ARROWS
            for edge in EDGES]


class History:
    """The main numbers of consecutive draws, as the calculation reads them.

    published: (draws, 7) numbers in the order published, from 1.  numbers: how many the barrel holds, 35 or 47.
    mains: the same draws, each from its lowest number up, counted from 0. A position is a number's place in that.
    in_order: (draws, 7), the position of the number published 1st, 2nd, ...
    Supplementaries have no place here: they are never forecast from.
    """

    def __init__(self, published, numbers: int) -> None:
        self.published, self.numbers = np.asarray(published, dtype=np.int64), numbers
        self.mains = np.sort(self.published, axis=1) - 1
        self.in_order = np.argsort(np.argsort(self.published, axis=1), axis=1)

    def __len__(self) -> int:
        return len(self.published)


def links(history: History, layout: Layout, pairing: str) -> tuple:
    """Each number's companion in the draw before.

    Returns (back, had_equal). back: (draws, 7): for a position of a draw, the position of its companion in the draw
    before; the first draw's row is not used. had_equal: (draws,), whether another pairing was as good.
    Numbers drawn in both draws stand still, each its own companion. The others: of equally good pairings, the lowest
    number of the earlier draw takes the lowest partner that is still part of a best one, then the next number.
    """
    back, had_equal = np.zeros((len(history), SEVEN), dtype=np.int64), np.zeros(len(history), dtype=bool)
    if pairing == ORDER:
        for draw in range(1, len(history)):
            back[draw] = _paired_in_order(history, draw)
        return back, had_equal
    earlier, later = history.mains[:-1], history.mains[1:]
    across = (earlier % layout.cols)[:, :, None] - (later % layout.cols)[:, None, :]
    down = (earlier // layout.cols)[:, :, None] - (later // layout.cols)[:, None, :]
    squares = (across * across + down * down).astype(float)
    cost = {LEAST: np.sqrt(squares), SQUARES: squares, GREATEST: -np.sqrt(squares)}[pairing]
    cost[squares == 0] = -STANDS_STILL[pairing]
    partner, had_equal[1:] = _best_pairings(cost)
    pair = np.arange(len(earlier))[:, None]
    back[1:][pair, partner] = np.arange(SEVEN)
    return back, had_equal


def _paired_in_order(history: History, draw: int) -> np.ndarray:
    """The pairing by the order drawn, of one draw with the one before: numbers in both stand still; of the others the
    first published goes to the first, and so on. Returns back's row for the draw."""
    before, now = list(history.published[draw - 1]), list(history.published[draw])
    companion = {number: number for number in now if number in before}
    companion.update(zip((n for n in now if n not in before), (n for n in before if n not in now)))
    place = {number: position for number, position in zip(before, history.in_order[draw - 1])}
    return np.array([place[companion[number + 1]] for number in history.mains[draw]])


def _best_pairings(cost: np.ndarray) -> tuple:
    """The best partner of each row in many 7 by 7 tables at once, equals settled lowest first.

    cost: (tables, rows, partners). Returns (partner, had_equal): (tables, 7) and (tables,).
    least[set] is the least cost of the rows still to be placed once the partners in the set are taken.
    """
    tables, everyone = len(cost), (1 << SEVEN) - 1
    least = np.full((tables, everyone + 1), np.inf)
    least[:, everyone] = 0
    for taken in range(everyone - 1, -1, -1):
        row = taken.bit_count()
        for one in range(SEVEN):
            if not taken >> one & 1:
                np.minimum(least[:, taken], cost[:, row, one] + least[:, taken | 1 << one], out=least[:, taken])
    each, taken = np.arange(tables), np.zeros(tables, dtype=np.int64)
    partner, had_equal = np.zeros((tables, SEVEN), dtype=np.int64), np.zeros(tables, dtype=bool)
    for row in range(SEVEN):
        choices = np.stack([(taken >> one & 1 == 0) & (cost[:, row, one] + least[each, taken | 1 << one]
                                                       < least[each, taken] + EQUAL) for one in range(SEVEN)], axis=1)
        partner[:, row] = choices.argmax(axis=1)
        had_equal |= choices.sum(axis=1) > 1
        taken |= 1 << partner[:, row]
    return partner, had_equal


@dataclass(frozen=True)
class Forecasts:
    """What one Setting forecast from each of the draws asked for. Every array's first index is the draw forecast FROM;
    the second, where there is one, is the position (the numbers of that draw from the lowest up). Boxes and numbers
    are counted from 0.

    now: the number each position starts from.  start: where its path began, that many arrows ago (-1 when the seven
    move together).  across, down: its arrows added up; the average is that over the setting's divisor.
    goal_across, goal_down: the goal after the edge rule, in units of 1 / (2 x divisor) of a box.
    raw_across, raw_down: the goal before it, in the same units.
    wanted: the box the goal rounds to, -1 if that box is empty.  given: the box it gets once the seven are settled.
    settled: whether two wanted one box, or one wanted an empty box.
    worst: {rule: (draws, 7) the seven chosen last}.  worst_equal: {rule: (draws,) whether the rule's own measure was
    equal across the edge between those seven and the rest}.  worst_by_number: {rule: (draws,) whether that was still so
    after every measure, so that the higher number decided it}.
    """
    setting: Setting
    now: np.ndarray
    start: np.ndarray
    across: np.ndarray
    down: np.ndarray
    raw_across: np.ndarray
    raw_down: np.ndarray
    goal_across: np.ndarray
    goal_down: np.ndarray
    wanted: np.ndarray
    given: np.ndarray
    settled: np.ndarray
    worst: dict
    worst_equal: dict
    worst_by_number: dict


def forecasts(history: History, setting: Setting, origins, back=None, with_worst: bool = True, lap=no_lap) -> Forecasts:
    """What a setting forecasts from each of some draws, by the draws up to each and nothing later.

    history: the draws.  setting: the combination.  origins: places in the history, from 0, to forecast from; each needs
    as many draws before it as the setting has arrows.  back: links()'s for this matrix and pairing, if it is at hand
    (it is worked out otherwise; it is the same whatever the arrows and the edge rule).  with_worst: False to leave
    WORST out; nothing else changes.  lap: called with the name of each part of the work as it ends, to time it.
    """
    layout, origins = setting.layout, np.asarray(origins)
    now, then = history.mains[origins], history.mains[origins - setting.arrows]
    if setting.way == TOGETHER:
        start = np.full_like(now, -1)
        across = np.repeat((now % layout.cols - then % layout.cols).sum(axis=1)[:, None], SEVEN, axis=1)
        down = np.repeat((now // layout.cols - then // layout.cols).sum(axis=1)[:, None], SEVEN, axis=1)
    else:
        if back is None:
            back, _ = links(history, layout, setting.way)
        position = np.tile(np.arange(SEVEN), (len(origins), 1))
        for step in range(setting.arrows):
            position = np.take_along_axis(back[origins - step], position, axis=1)
        start = np.take_along_axis(then, position, axis=1)
        across, down = now % layout.cols - start % layout.cols, now // layout.cols - start // layout.cols
    raw_across, goal_across, col = _landing(now % layout.cols, across, setting.divisor, layout.cols, setting.edge)
    raw_down, goal_down, row = _landing(now // layout.cols, down, setting.divisor, layout.rows, setting.edge)
    wanted = row * layout.cols + col
    wanted[wanted >= layout.numbers] = -1
    distance = _distances(goal_across / (2. * setting.divisor), goal_down / (2. * setting.divisor), layout)
    lap(PATHS)
    in_line = np.sort(wanted, axis=1)
    settled = (wanted < 0).any(axis=1) | (in_line[:, 1:] == in_line[:, :-1]).any(axis=1)
    given = wanted.copy()
    if settled.any():
        given[settled] = _settle(distance[settled], wanted[settled])
    lap(SETTLING)
    worst, worst_equal, worst_by_number = _worst(distance, given, lap) if with_worst else ({}, {}, {})
    return Forecasts(setting, now, start, across, down, raw_across, raw_down, goal_across, goal_down, wanted, given,
                     settled, worst, worst_equal, worst_by_number)


def _landing(place, total, divisor: int, length: int, edge: str) -> tuple:
    """Where goals land along one side of the matrix. Whole-number arithmetic throughout.

    place: the column or row each starts in.  total: its arrows added up that way.  length: boxes along this side.
    Returns (raw, goal, box): the goal before and after the edge rule, in 1 / (2 x divisor) of a box from the middle of
    the first box; and the box it rounds to. Exactly between two boxes, the further one in the direction of travel is
    taken, and so at the seam.
    """
    one, backward = 2 * divisor, total < 0
    raw = one * place + 2 * total
    if edge == COMES_BACK:                                  # measured from the first box's outer side, then wrapped
        along = (raw + divisor) % (one * length)
        along = np.where((along == 0) & backward, one * length, along)
    else:
        along = np.clip(raw, 0, one * (length - 1)) + divisor
    return raw, along - divisor, along // one - ((along % one == 0) & backward)


def _distances(goal_across, goal_down, layout: Layout) -> np.ndarray:
    """(draws, 7, numbers): how far each goal is from the middle of each number's box, in boxes."""
    boxes = np.arange(layout.numbers)
    return np.sqrt((goal_across[:, :, None] - boxes % layout.cols) ** 2
                   + (goal_down[:, :, None] - boxes // layout.cols) ** 2)


def _settle(distance: np.ndarray, wanted: np.ndarray) -> np.ndarray:
    """Seven different boxes for the seven goals, at the least total distance; of equals, the one that keeps the most
    wanted boxes; of equals, the lowest box for the lowest number, then the next.

    distance: (sets, 7, boxes).  wanted: (sets, 7), -1 for none. Returns the boxes given, (sets, 7).
    """
    given = np.array([linear_sum_assignment(one)[1] for one in distance])
    as_good = _extra_costs(distance, given) < EQUAL         # a box that some equally good settling gives this position
    for which in np.flatnonzero(as_good.sum(axis=2).max(axis=1) > 1):
        given[which] = _best_of_equals(distance[which], given[which], wanted[which],
                                       [np.flatnonzero(row) for row in as_good[which]])
    return given


def _best_of_equals(distance, given, wanted, choices: list) -> list:
    """Among equally good settlings of one set, the one the rules choose: every one is looked through, boxes from the
    lowest up, so that the first found with the most wanted boxes is the one to keep. choices: each position's boxes."""
    least = distance[np.arange(SEVEN), given].sum()
    can_keep = [int(want in boxes) for want, boxes in zip(wanted, choices)] + [0]
    still_kept = [sum(can_keep[position:]) for position in range(SEVEN + 1)]
    best, most = None, -1

    def look(position: int, chosen: list, cost: float, kept: int) -> None:
        nonlocal best, most
        if kept + still_kept[position] <= most:
            return
        if position == SEVEN:
            if cost < least + EQUAL:
                best, most = chosen, kept
            return
        for box in choices[position]:
            if box not in chosen:
                look(position + 1, chosen + [box], cost + distance[position, box], kept + (box == wanted[position]))
    look(0, [], 0., 0)
    return best


def _extra_costs(distance: np.ndarray, given: np.ndarray) -> np.ndarray:
    """(sets, 7, boxes): by how much the least total distance would grow if a position had to have a box.

    distance: (sets, 7, boxes).  given: (sets, 7), a settling of the least total distance.
    If a position takes a box, whoever had it moves on, by a chain of moves that ends in a box nobody has, or in the box
    the first position left. The cheapest chains are found among eight places: the seven positions, and "nobody", who
    has every free box. (The reviewer's reasoning of 27 December, for every position and not the cheapest alone.)
    """
    sets, _, boxes = distance.shape
    change = distance - np.take_along_axis(distance, given[:, :, None], axis=2)
    holder = np.full((sets, boxes), SEVEN)
    np.put_along_axis(holder, given, np.arange(SEVEN)[None, :], axis=1)
    chain = np.zeros((sets, SEVEN + 1, SEVEN + 1))              # chain[k, i]: from k, who must move, to the box i left
    chain[:, :SEVEN, :SEVEN] = np.take_along_axis(change, given[:, None, :], axis=2)
    chain[:, :SEVEN, SEVEN] = np.where(holder[:, None, :] == SEVEN, change, np.inf).min(axis=2)
    for through in range(SEVEN + 1):
        chain = np.minimum(chain, chain[:, :, through:through + 1] + chain[:, through:through + 1, :])
    return change + np.take_along_axis(chain, holder[:, :, None], axis=1)[:, :, :SEVEN].transpose(0, 2, 1)


def _worst(distance: np.ndarray, given: np.ndarray, lap) -> tuple:
    """The seven numbers a setting would choose last, by both rules, from the seven goals after the edge rule.

    The seven given come first in the ranking and are never in it. Of the others:
    BY_COST, which is cost with density breaking its ties: the last are those whose box would cost most, if one of the
    seven had to have it, over the least total distance; equal costs are settled by density.
    BY_DENSITY: the last are those with the least of the seven soft hills, each exp(-distance squared / 2), one on each
    goal, added up; it is compared by its logarithm, so that nothing is lost in a long thin matrix.
    Of equals still, the higher number is the later.
    Returns three dictionaries by rule: the seven, (sets, 7), lowest number first; whether the rule's own measure was
    equal across the edge; and whether the higher number had to decide it. (Forecasts says more.) lap: as in forecasts;
    the density is worked out once, for both rules, and is timed with density.
    """
    squares = distance * distance
    nearest = squares.min(axis=1)
    emptiness = .5 * nearest - np.log(np.exp(-.5 * (squares - nearest[:, None, :])).sum(axis=1))
    top = np.zeros(emptiness.shape, dtype=bool)
    np.put_along_axis(top, given, True, axis=1)
    by_density = _last_seven((emptiness,), top)
    lap(WORST_BY_DENSITY)
    cost = _extra_costs(distance, given).min(axis=1)
    chosen = {BY_COST: _last_seven((cost, emptiness), top), BY_DENSITY: by_density}
    lap(WORST_BY_COST)
    return tuple({rule: found[part] for rule, found in chosen.items()} for part in range(3))


def _last_seven(measures: tuple, top: np.ndarray) -> tuple:
    """The seven numbers with the largest first measure; of equals the largest second, if there is one; of equals the
    highest number. Taken one at a time: "equal" is always within EQUAL of the largest still left, so it depends on no
    order of looking.

    measures: one or two arrays, (sets, numbers).  top: (sets, numbers), those that are left out.
    Returns (the seven, lowest first; whether the eighth's first measure equals the seventh's; whether all do).
    """
    sets, numbers = top.shape
    left, each, chosen = ~top, np.arange(sets), np.zeros((sets, SEVEN + 1), dtype=np.int64)
    for turn in range(SEVEN + 1):
        equals = left
        for measure in measures:
            largest = np.where(equals, measure, -np.inf).max(axis=1)
            equals = equals & (measure > largest[:, None] - EQUAL)
        chosen[:, turn] = numbers - 1 - equals[:, ::-1].argmax(axis=1)
        left[each, chosen[:, turn]] = False
    seventh, eighth = chosen[:, SEVEN - 1], chosen[:, SEVEN]
    same = [np.abs(measure[each, eighth] - measure[each, seventh]) < EQUAL for measure in measures]
    return np.sort(chosen[:, :SEVEN], axis=1), same[0], np.all(same, axis=0)
