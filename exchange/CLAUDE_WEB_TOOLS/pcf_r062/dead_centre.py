"""R-062 (PCF), on FAIR INVENTED DRAWS ONLY: how soon does a path run through the dead centre of another number?

A move is a whole number of boxes down and across. An average of moves that all count alike points the same way as their plain sum, which is
whole boxes too; so the path runs exactly through the centre of a box at (down, across) / their greatest common divisor, where a free number
catches for certain. The fading average (RECENT) has no such centre, unless there is only one move to go by. Counted here: how often that
first dead centre lies within 3 and within 10 boxes of the start, over the 200 targets of each game, by vector and history.
Run from a_p_r_i_r_DEV with PYTHONPATH=src:src/methods:DB/AV:   python3 -B dead_centre.py [histories]"""
import sys
from math import gcd, hypot

import numpy as np

import av_games
import av_invented

BOARDS, TARGETS = {'POWERBALL': (7, 5), 'OZLOTTO': (7, 7)}, 200


def first_centre(moves: np.ndarray, recent: bool) -> float:
    """The distance from the start to the first dead centre on the path; infinity if there is none."""
    if recent and len(moves) != 1:
        return float('inf')
    down, across = (int(one) for one in moves.sum(axis=0))
    return hypot(down, across) / gcd(down, across) if down or across else float('inf')


def main(histories: int) -> None:
    for name, (rows, cols) in BOARDS.items():
        found = {}
        for history in range(7001, 7001 + histories):
            draws = np.array(av_invented.history(av_games.GAMES[name], history)[0]) - 1
            place = np.stack([draws // cols, draws % cols], axis=2)
            step = place[1:] - place[:-1]
            half = np.array([rows // 2, cols // 2])
            step = (step + half) % np.array([rows, cols]) - half                # the shorter way round
            for target in range(len(draws) - TARGETS, len(draws)):
                for exit_place in range(7):
                    number = draws[target - 1, exit_place]
                    before = draws[:target - 1] == number                       # its appearances that were followed by a move
                    for vector, moves in (('EXIT_PLACE', step[:target - 1, exit_place]), ('SAME_NUMBER', step[:target - 1][before])):
                        for memory in ('RECENT', 'ALL'):
                            far = first_centre(moves, memory == 'RECENT') if len(moves) else float('inf')
                            found.setdefault((vector, memory), []).append((far, len(moves)))
        print(f'{name}: LAST_DRAW starts, {histories} fair histories, {TARGETS} targets, 7 particles')
        for (vector, memory), rows_found in found.items():
            far, many = np.array(rows_found).T
            one, none = 100 * (many == 1).mean(), 100 * (many == 0).mean()
            print(f'  {vector:<12}{memory:<7} dead centre within 3 boxes: {100 * (far <= 3).mean():5.1f} in 100; within 10: '
                  f'{100 * (far <= 10).mean():5.1f}; only one move to go by: {one:.2f}; none: {none:.2f}')


if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 20)
