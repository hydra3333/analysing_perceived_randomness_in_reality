"""Tests of the paths of PCF (DB/PCF/pcf_path.py): the pieces of a path, joined, against the whole launch found at once in
plain Python; the order in which boxes are asked; and both sides of each limit."""
import math
import unittest
from math import ceil, floor

import numpy as np

import pcf_fixtures  # noqa: F401  (it sets the import path)
import pcf_path
import pcf_rules as rules
from pcf_path import NO_BOX, PIECES
from pcf_rules import Heading

MAINS, BALLS = rules.BOARDS[rules.POWERBALL]
OZ = rules.BOARDS[rules.OZLOTTO][0]
RIGHT = Heading(0.0, 1.0)


def launch_at_once(board, ranks, number, heading, launch, reach, far=1000) -> list:
    """A whole launch, found without pieces or tables: [(millionths, tie rank, row, col, number, near), ...] in the order asked.
    It walks along the line a box at a time and looks at every box about it. This is the reference for paths.
    far: how many boxes of it, where a test needs no more."""
    angle = math.atan2(heading.down, heading.across) + launch - 1
    down, across = heading if launch == 1 else (math.sin(angle), math.cos(angle))
    about, seen, found = ceil(reach) + 2, set(), []
    for walked in range(far + 1):
        for row in range(floor(walked * down) - about, ceil(walked * down) + about + 1):
            for col in range(floor(walked * across) - about, ceil(walked * across) + about + 1):
                seen.add((row, col))
    for row, col in seen:
        along, near = row * down + col * across, abs(row * across - col * down)
        its_row, its_col = (number // board.cols + row) % board.rows, (number % board.cols + col) % board.cols
        its = its_row * board.cols + its_col
        whole = floor(along * 1_000_000 + 0.5)
        if its < board.numbers and 0 < whole <= far * 1_000_000 and near < reach:
            found.append((whole, ranks[its], row, col, its, 0.0 if near < 1e-9 else near))
    return sorted(found)


def joined(paths, path, launch, heading=0) -> list:
    """The same launch out of the pieces of a path, as they stand in its tables."""
    found = []
    for piece in range(PIECES * (launch - 1), PIECES * launch):
        _, near, number, _ = paths.find(path, piece, [heading])
        for step in range(near.shape[1]):
            if near[heading, step] != NO_BOX:
                which, whole, row, col = paths.box(path, heading, piece, step)
                assert which == launch
                its = int(number[heading, step])
                found.append((whole, int(paths.ranks[its]), row, col, its, float(near[heading, step])))
    return found


def one_path(board, number, heading, reach, ranks=None) -> tuple:
    """(the Paths, the path's place) of a path alone, the numbers' own order being the tie order if none is given."""
    paths = pcf_path.Paths(board, ranks or range(1, board.numbers + 1), reach)
    return paths, paths.path(number, (heading,))


class ThePieces(unittest.TestCase):

    def test_joined_they_are_the_whole_launch_box_for_box_in_the_order_asked(self):
        cases = ((MAINS, 0, rules.ANY_HEADINGS[17], 0.70711, 1), (MAINS, 34, rules.ANY_HEADINGS[200], 1.3, 2),
                 (BALLS, 12, rules.ANY_HEADINGS[300], 0.5, 1), (BALLS, 3, rules.ANY_HEADINGS[90], 3.4, 3),
                 (OZ, 46, rules.ANY_HEADINGS[45], 0.3, 1), (OZ, 20, rules.heading_of(1.0, 2.0)[0], 0.9, 1),
                 (MAINS, 7, rules.ONE_RADIAN, 0.1, 1), (OZ, 41, Heading(-1.0, 0.0), 1.01, 1))
        for board, number, heading, reach, launch in cases:
            ranks = rules.tie_ranks(rules.OZLOTTO if board is OZ else rules.POWERBALL, board, 1600)
            paths, path = one_path(board, number, heading, reach, ranks)
            wanted = launch_at_once(board, ranks, number, heading, launch, reach)
            self.assertGreater(len(wanted), 150)
            self.assertTrue(joined(paths, path, launch) == wanted, (board.name, number, heading, reach, launch))

    def test_a_path_from_another_number_sees_the_same_boxes_with_other_numbers(self):
        # the fan's boxes are found once; each path names them for itself, its own ties and empty boxes with them
        ranks = rules.tie_ranks(rules.OZLOTTO, OZ, 1600)
        paths = pcf_path.Paths(OZ, ranks, 1.0)
        for number in (0, 44, 46):
            path = paths.path(number, (RIGHT,))
            self.assertTrue(joined(paths, path, 1) == launch_at_once(OZ, ranks, number, RIGHT, 1, 1.0), number)
        self.assertEqual((len(paths.fans), len(paths.paths)), (1, 3))

    def test_the_360_headings_of_any_are_each_what_they_are_alone_also_when_found_one_after_another(self):
        ranks = rules.tie_ranks(rules.POWERBALL, MAINS, 1600)
        paths = pcf_path.Paths(MAINS, ranks, 0.8)
        path = paths.path(9, rules.ANY_HEADINGS)
        for wanted in ([5, 200], [200, 7], [359]):
            paths.find(path, 3, wanted)
        found, near, number, _ = paths.pieces[path, 3]
        self.assertEqual(np.flatnonzero(found).tolist(), [5, 7, 200, 359])
        for degree in (5, 7, 200, 359):
            alone, one = one_path(MAINS, 9, rules.ANY_HEADINGS[degree], 0.8, ranks)
            _, its_near, its_number, _ = alone.find(one, 3, [0])
            many = its_near.shape[1]
            self.assertEqual((near[degree, :many].tolist(), number[degree, :many].tolist()), (its_near[0].tolist(), its_number[0].tolist()))
            self.assertTrue((near[degree, many:] == NO_BOX).all())
        self.assertTrue((near[6] == NO_BOX).all())                           # not asked for, so not there

    def test_the_same_start_and_headings_are_one_path(self):
        paths = pcf_path.Paths(MAINS, range(1, 36), 0.5)
        self.assertEqual([paths.path(number, (heading,)) for number, heading in (
            (3, RIGHT), (4, RIGHT), (3, Heading(0.0, 1.0)), (3, Heading(1.0, 0.0)))], [0, 1, 0, 2])


class TheOrder(unittest.TestCase):

    def test_three_circles_reached_at_one_instant_go_by_the_tie_order(self):
        # straight right from number 8 with circles wider than a box, the boxes above, on and below the line come together
        ranks = list(range(1, 36))
        ranks[3], ranks[8], ranks[13] = 30, 10, 20                          # 4, 9 and 14; the order is then 9, 14, 4
        ranks[29], ranks[9], ranks[19] = 4, 30, 14
        paths, path = one_path(MAINS, 7, RIGHT, 1.2, ranks)
        self.assertEqual([one[4] + 1 for one in joined(paths, path, 1)[:3]], [9, 14, 4])
        turned, path = one_path(MAINS, 7, RIGHT, 1.2, [36 - rank for rank in ranks])
        self.assertEqual([one[4] + 1 for one in joined(turned, path, 1)[:3]], [4, 14, 9])

    def test_two_images_of_one_number_at_one_instant_go_by_their_row(self):
        # the Powerball's board has four rows: two above and two below are the same number
        paths, path = one_path(BALLS, 0, RIGHT, 2.5)
        first = joined(paths, path, 1)[:5]
        self.assertEqual([(one[4] + 1, one[2]) for one in first], [(2, 0), (7, 1), (12, -2), (12, 2), (17, -1)])
        self.assertEqual({one[0] for one in first}, {1_000_000})

    def test_millionths_decide_and_not_the_last_digits_of_the_distance(self):
        # almost straight right: the box above lies some 1e-9 nearer than the one below; in millionths they are level
        heading = rules.heading_of(4e-8, 1.0)[0]
        ranks = list(range(1, 36))
        ranks[3], ranks[13] = 2, 1                                           # 14, below, before 4, above
        paths, path = one_path(MAINS, 7, heading, 1.2, ranks)
        first = [one for one in joined(paths, path, 1) if one[3] == 1 and one[2]]
        self.assertEqual([one[4] + 1 for one in first], [14, 4])
        exact = [one[2] * heading.down + one[3] * heading.across for one in first]
        self.assertGreater(exact[0], exact[1])                               # by the exact distance it would be the other way

    def test_a_tie_at_the_seam_of_two_pieces_stays_together(self):
        paths, path = one_path(MAINS, 0, RIGHT, 1.2)
        for piece, begin, end in ((0, 1_000_000, 12_000_000), (1, 13_000_000, 24_000_000)):
            many = paths.find(path, piece, [0])[1].shape[1]
            self.assertEqual((many, paths.box(path, 0, piece, 0)[1], paths.box(path, 0, piece, many - 1)[1]), (36, begin, end))


class TheLimits(unittest.TestCase):

    def test_a_launch_goes_to_1000_boxes_in_whole_millionths(self):
        paths, path = one_path(MAINS, 0, RIGHT, 0.5)
        its = joined(paths, path, 1)
        self.assertEqual((len(its), its[-1][0], its[-1][3]), (1000, 1_000_000_000, 1000))
        # the box one row down and 1,000 across lies 1,000 + e along, where e is how far down the line has turned
        for turned, there in ((4e-7, True), (7e-7, False)):
            paths, path = one_path(MAINS, 0, rules.heading_of(turned, 1.0)[0], 1.2)
            self.assertEqual(any(one[2:4] == (1, 1000) for one in joined(paths, path, 1)), there, turned)

    def test_nearer_than_a_thousand_millionth_of_a_box_is_through_the_centre(self):
        # five boxes on, a line turned by e passes the centre at 5e
        for turned, near in ((1.9e-10, 0.0), (2.1e-10, 1.05e-9)):
            paths, path = one_path(MAINS, 0, rules.heading_of(turned, 1.0)[0], 0.5)
            self.assertAlmostEqual(joined(paths, path, 1)[4][5], near, places=18)

    def test_a_box_at_the_very_edge_of_the_widest_circle_is_not_near_enough(self):
        for reach, many in ((1.0, 1000), (math.nextafter(1.0, 2), 3000)):
            paths, path = one_path(MAINS, 0, RIGHT, reach)
            self.assertEqual(len(joined(paths, path, 1)), many)

    def test_only_what_is_ahead_is_met_and_the_starts_own_box_only_on_a_later_way_round(self):
        paths, path = one_path(MAINS, 11, RIGHT, 0.5)
        its = joined(paths, path, 1)
        self.assertEqual([one[4] + 1 for one in its[:6]], [13, 14, 15, 11, 12, 13])
        self.assertEqual((its[0][0], its[4][3]), (1_000_000, 5))             # its own number after five boxes, and not at 0
        # the boxes straight above and below the start are beside it and not ahead
        paths, path = one_path(MAINS, 11, RIGHT, 1.2)
        self.assertNotIn(0, {one[3] for one in joined(paths, path, 1)})

    def test_ahead_begins_at_the_first_whole_millionth_of_a_box(self):
        # the box below the start lies ahead by as much as the line is turned down
        for turned, there in ((6e-7, True), (4e-7, False)):
            paths, path = one_path(MAINS, 11, rules.heading_of(turned, 1.0)[0], 1.2)
            self.assertEqual((1, 0) in {one[2:4] for one in joined(paths, path, 1)}, there, turned)
        # 3 down and 4 across: the boxes (-4, 3) and (4, -3) are just beside the start, though a sum may say otherwise
        paths, path = one_path(MAINS, 11, rules.heading_of(3.0, 4.0)[0], 5.5)
        self.assertFalse({(-4, 3), (4, -3)} & {one[2:4] for one in joined(paths, path, 1)})

    def test_a_circle_is_met_only_well_inside_its_edge(self):
        for inside, met in ((1.1e-9, True), (1e-9, False), (0.9e-9, False), (0.0, False), (-1e-15, False), (-1e-9, False)):
            self.assertEqual(pcf_path.meets(0.5 - inside, 0.5), met, inside)

    def test_the_two_empty_boxes_of_oz_lotto_take_up_room_and_hold_nothing(self):
        paths, path = one_path(OZ, 42, RIGHT, 0.5)                           # 43 to 47, then two empty boxes, then 43 again
        self.assertEqual([(one[4] + 1, one[3]) for one in joined(paths, path, 1)[:6]],
                         [(44, 1), (45, 2), (46, 3), (47, 4), (43, 7), (44, 8)])

    def test_a_piece_without_any_box_is_there_all_the_same(self):
        paths, path = one_path(MAINS, 0, rules.ANY_HEADINGS[33], 1e-6)
        found, near, _, _ = paths.find(path, 0, [0])
        self.assertEqual((found.tolist(), near.tolist()), ([1], [[NO_BOX]]))


if __name__ == '__main__':
    unittest.main()
