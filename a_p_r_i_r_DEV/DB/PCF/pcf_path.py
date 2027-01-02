"""The paths of PCF (R-062): the boxes that a straight line passes near on a board that comes round, in the order they
are asked, found piece by piece.

What this file is for
    A particle flies from the centre of its number's box in a straight line. Seen from there, on a board laid out again
    and again on all sides, the box (row, col) lies so far ahead along the line and so near beside it. A path is the
    list of the boxes it passes nearer than the widest circle asked for, in the order of the points where it is nearest
    to each centre. A launch goes 1,000 boxes far; the next launch of the same particle sets out from the same centre,
    turned one radian clockwise, and is the path's continuation.

    Most flights end within a few boxes, so a path is found in pieces of 12 boxes of flight, and only as far as some
    flight gets. All circles of a target share it, each passing over what is too wide for it.

    The boxes beside a line are the same wherever it starts; only their numbers differ. So they are found once for each
    Fan, which is one heading or ANY's 360, and then named for each starting number.

Which part of the specification it carries out
    exchange/PCF/DESIGN/PCF_DESIGN.md, section 10, its first two paragraphs; of exchange/PCF/PCF_BASELINE.md BRD-2 and
    FLT-2 to FLT-7 (RAT-206).

Which of the project's own modules it uses
    pcf_rules      the boards, the headings, and how a heading turns from launch to launch

What uses it
    pcf_flight.py, pcf_draw.py, and the tests.
"""
from __future__ import annotations

from math import ceil, floor

import numpy as np

import pcf_rules as rules

# How far a launch goes, in boxes, and how many launches a flight may have before the run stops (FLT-5, FLT-7).
LIMIT, LAUNCHES = 1000, 1000
# Distances flown are compared and limited in whole millionths of a box (FLT-3, FLT-4).
MILLION = 1_000_000
# A computer's sums are off in their last digits, so what is equal in truth needs a written limit. Both are in boxes
# (FLT-3; RAT-206, RAT-207). A path that comes nearer than THROUGH to a centre goes through it. One that does not come
# inside a circle's edge by more than EDGE has only touched it, and a touch is no meeting: a path at 45 degrees touches
# the large circle of every box beside it. pcf_flight.c, v_met and the check endings have the same EDGE.
THROUGH, EDGE = 1e-9, 1e-9
# A path is found in pieces of so many boxes of flight, and so many of them make one launch, the last one being shorter.
# The length is for speed alone and changes no answer.
PIECE = 12
PIECES = ceil(LIMIT / PIECE)
# What stands in a table where there is no box: a distance that no circle, however large, can reach, and a place along
# the path behind every box.
NO_BOX, LAST = np.inf, 1 << 62


def meets(near, radius):
    """Whether a path that comes so near to a centre meets a circle of that radius: a number or an array of any shape.
    Touching the edge is no meeting."""
    return near < radius - EDGE


def boxes_beside(heading: rules.Heading, piece: int, reach: float) -> tuple:
    """The boxes beside one piece of a line, on a board without end.

    heading: the first launch's.  piece: counted from 0, through all launches: 0 to 83 are the first launch, 84 to 167
    the second.  reach: how near a centre must be, in boxes, to be kept; the widest circle asked for.
    Returns (millionths, row, col, near), four arrays, in no order: how far along the line is nearest to the centre, in
    whole millionths of a box; the box, counted from the start's; how near the line comes to its centre. Straight right,
    the boxes of the first piece nearer than half a box are (0, 1) to (0, 12), 1,000,000 to 12,000,000 along.
    Only what is ahead of the launch is there, by a whole millionth of a box at least: not the start's own centre, and
    none just beside it."""
    launch, part = divmod(piece, PIECES)
    down, across = heading.launched(launch + 1)
    begin, end = PIECE * part, min(PIECE * (part + 1), LIMIT)
    sides = []
    for one in (down, across):
        low, high = sorted((one * begin, one * end))
        sides.append(np.arange(floor(low - reach) - 1, ceil(high + reach) + 2))
    row, col = (one.ravel() for one in np.meshgrid(*sides, indexing='ij'))
    along, near = row * down + col * across, np.abs(row * across - col * down)
    millionths = np.floor(along * MILLION + 0.5).astype(np.int64)
    keep = (near < reach) & (millionths > begin * MILLION) & (millionths <= end * MILLION)
    near = near[keep]
    return millionths[keep], row[keep], col[keep], np.where(near < THROUGH, 0.0, near)


class Fan:
    """The headings a path can have, and the boxes beside each, whatever number it starts from. They are found only for
    the headings that are wanted."""

    # What fills the places without a box, in the order of boxes_beside().
    BLANKS = (LAST, 0, 0, NO_BOX)

    def __init__(self, headings, reach: float) -> None:
        """headings: one, or rules.ANY_HEADINGS.  reach: as in boxes_beside()."""
        self.headings, self.reach, self.pieces = tuple(headings), reach, {}

    def beside(self, piece: int, wanted) -> tuple:
        """One piece for at least the headings wanted, which are places in `headings`.
        Returns (found, tables): which headings are there so far; and the four of boxes_beside(), each headings x width,
        with BLANKS where a heading has no more boxes, or has not been found."""
        found, tables = self.pieces.get(piece, (np.zeros(len(self.headings), dtype=np.uint8), None))
        new = [one for one in wanted if not found[one]]
        if new:
            boxes = {one: boxes_beside(self.headings[one], piece, self.reach) for one in new}
            old = 0 if tables is None else tables[0].shape[1]
            width, found = max(1, old, *(len(its[0]) for its in boxes.values())), found.copy()
            wider = [np.full((len(self.headings), width), blank, dtype=np.float64 if blank == NO_BOX else np.int64)
                     for blank in self.BLANKS]
            for which, table in enumerate(wider):
                if old:
                    table[:, :old] = tables[which]
                for one, its in boxes.items():
                    table[one, :len(its[which])] = its[which]
            found[new] = 1
            self.pieces[piece] = found, wider
        return self.pieces[piece]


class Paths:
    """The paths on one board before one target, each from a number and with a fan of headings.

    pieces: {(path, piece): (found, near, number, order)}, what has been found so far. found: which headings. near,
    number: headings x width, in the order in which the boxes are asked: millionths, then the tie order, then row and
    column; no box, or an empty box of the board, has the distance NO_BOX. order: where each stood in the fan's tables.
    """

    def __init__(self, board: rules.Board, ranks, reach: float) -> None:
        """ranks: the tie order, as rules.tie_ranks() gives it.  reach: the widest circle of the target, in boxes."""
        self.board, self.ranks, self.reach = board, np.asarray(ranks, dtype=np.int64), reach
        self.fans, self.places, self.paths, self.pieces = {}, {}, [], {}

    def path(self, number: int, headings) -> int:
        """The place in the list of the path from a number with these headings, a tuple; always the same one."""
        name = number, headings
        if name not in self.places:
            if headings not in self.fans:
                self.fans[headings] = Fan(headings, self.reach)
            self.places[name] = len(self.paths)
            self.paths.append((number, self.fans[headings]))
        return self.places[name]

    def find(self, path: int, piece: int, wanted) -> tuple:
        """One piece of a path, for at least the headings wanted (a list of places in its fan): as in `pieces`, where it
        is kept."""
        kept = self.pieces.get((path, piece))
        if kept is not None and kept[0][wanted].all():
            return kept
        board, (start, fan) = self.board, self.paths[path]
        found, (millionths, row, col, near) = fan.beside(piece, wanted)
        from_row, from_col = board.box(start)
        number = (from_row + row) % board.rows * board.cols + (from_col + col) % board.cols
        empty = (number >= board.numbers) | (near == NO_BOX)
        number, near = np.where(empty, 0, number), np.where(empty, NO_BOX, near)
        order = np.lexsort((col, row, self.ranks[number], np.where(empty, LAST, millionths)))
        order = order[:, :max(1, int((~empty).sum(axis=1).max()))]          # without the places that all leave empty
        near, number = (np.take_along_axis(one, order, axis=1) for one in (near, number))
        self.pieces[path, piece] = found, near, number, order.astype(np.int16)
        return self.pieces[path, piece]

    def where(self, path: int, piece: int, heading: int = 0) -> tuple:
        """Where the boxes of a piece that has been found lie: (millionths, row, col), three arrays in the order in
        which the boxes are asked; the row and column counted from the start's."""
        _, tables = self.paths[path][1].pieces[piece]
        order = self.pieces[path, piece][3][heading]
        return tuple(table[heading][order] for table in tables[:3])

    def box(self, path: int, heading: int, piece: int, step: int) -> tuple:
        """Where one box of a path lies: (launch, millionths, row, col), the launch counted from 1. step: its place in
        the piece's order."""
        return piece // PIECES + 1, *(int(one[step]) for one in self.where(path, piece, heading))
