"""R-062 (PCF), two questions more, on FAIR INVENTED DRAWS ONLY.   Run as design_questions.py, with this folder on PYTHONPATH too.

1. Is the average of the chances the same ranking as counting, only steadier?   Held to counting 100,000 simulated sevens.
2. What do the edges of the board do? FLAT: a path may leave the board; only the numbers' boxes catch. WRAPPED: what leaves by one side
   comes in by the other, for steps and for distances alike, always the shorter way round (both boards are odd each way, so there is no
   draw)."""
from itertools import product

import numpy as np

import av_games
import av_invented
from design_questions import ARMS, BOARDS, TARGETS, boxes, capture, first_seven, step_of, weights_of


def round_the_board(gap: np.ndarray, size: np.ndarray) -> np.ndarray:
    """A gap taken the shorter way round."""
    return gap - size * np.round(gap / size)


def wrapped(three: np.ndarray, at: np.ndarray, size: np.ndarray, points: int = 50) -> np.ndarray:
    """(arms, 7, numbers): weights_of on a board that wraps."""
    start = three[2]
    step = (2 * round_the_board(three[2] - three[1], size) + round_the_board(three[1] - three[0], size)) / 3
    along = start[:, None] + (np.arange(points)[:, None] + .5) / points * step[:, None]
    exposure = np.exp(-.5 * (round_the_board(along[:, :, None] - at, size) ** 2).sum(axis=3)).mean(axis=1)
    length, near = np.maximum((step ** 2).sum(axis=1), 1e-300)[:, None], np.full((7, len(at)), np.inf)
    for turn in product((-1, 0, 1), repeat=2):
        away = at + np.array(turn) * size - start[:, None]
        part = np.clip((away * step[:, None]).sum(axis=2) / length, 0, 1)
        near = np.minimum(near, ((away - part[:, :, None] * step[:, None]) ** 2).sum(axis=2))
    return np.stack([exposure, np.exp(-.5 * near), np.exp(-.5 * (round_the_board(at - start[:, None], size) ** 2).sum(axis=2)),
                     np.exp(-.5 * (round_the_board(at - (start + step)[:, None], size) ** 2).sum(axis=2))])


def the_same_ranking() -> None:
    """Question 1."""
    print('1. TOP by 100,000 counted sevens, against 1,000 simulated: shared of 7, Powerball, 20 targets of a fair history')
    draws, at = np.array(av_invented.history(av_games.GAMES['POWERBALL'], 5)[0]) - 1, boxes('POWERBALL')
    shared, off = [], []
    for target in range(300, 320):
        for weights in weights_of(at[draws[target - 3:target]], at)[:2]:
            rng = np.random.default_rng([5, target])
            count = sum(np.bincount(capture(weights, rng.random((10000, 7)))[0].ravel(), minlength=35) for _ in range(10))
            taken, had = capture(weights, np.random.default_rng([6, target]).random((1000, 7)))
            few, mean = np.bincount(taken.ravel(), minlength=35), had.mean(axis=0)
            shared.append((len(first_seven(count) & first_seven(few)), len(first_seven(count) & first_seven(mean))))
            off.append((np.abs(few / 1000 - count / 100000).mean(), np.abs(mean - count / 100000).mean()))
    print(f'   by counting {np.mean(shared, axis=0)[0]:.2f}, by averaging the chances {np.mean(shared, axis=0)[1]:.2f}; '
          f'usual error of a number\'s share {np.mean(off, axis=0)[0]:.4f} and {np.mean(off, axis=0)[1]:.4f}')


def the_edges() -> None:
    """Question 2."""
    print('2. The edges: two fair histories a game, 1,000 simulated sevens a target, TOP by averaged chances')
    for name, (rows, cols) in BOARDS.items():
        at, size = boxes(name), np.array([rows, cols], dtype=float)
        ring = ((at == 0) | (at == size - 1)).any(axis=1)
        found, ends, lengths = [], [], []
        for history in (1, 2):
            draws = np.array(av_invented.history(av_games.GAMES[name], history)[0]) - 1
            for target in range(len(draws) - TARGETS, len(draws)):
                three, last = at[draws[target - 3:target]], set(draws[target - 1].tolist())
                chances = np.random.default_rng([history, target]).random((1000, 7))
                tops = [[first_seven(capture(weights, chances)[1].mean(axis=0)) for weights in some]
                        for some in (weights_of(three, at), wrapped(three, at, size))]
                found.append([[len(one & other), len(one & last), len(other & last), 7 * ring[list(one)].mean(),
                               7 * ring[list(other)].mean()]
                              for one, other in zip(*tops, strict=True)] + [[len(some[0] & some[2]) for some in tops] + [0] * 3])
                end = three[2] + step_of(three)
                ends.append(((end < -.5) | (end > size - .5)).any(axis=1).mean())
                lengths.append((np.sqrt((step_of(three) ** 2).sum(axis=1)).mean(), np.sqrt((round_the_board(
                    three[2] - three[1], size) * 2 / 3 + round_the_board(three[1] - three[0], size) / 3) ** 2 @ np.ones(2)).mean()))
        mean = np.mean(found, axis=0)
        print(f'   {name} {rows}x{cols}: {100 * np.mean(ends):.0f}% of flat paths end off the board; '
              f'usual path {np.mean(lengths, axis=0)[0]:.1f} boxes flat, {np.mean(lengths, axis=0)[1]:.1f} wrapped; '
              f'edge boxes are {100 * ring.mean():.0f}% of the numbers')
        for arm, one in zip(ARMS, mean, strict=False):
            print(f'      {arm:<11} flat and wrapped share {one[0]:.2f} of 7; with LAST {one[1]:.2f} and {one[2]:.2f}; '
                  f'edge boxes in the seven {100 * one[3] / 7:.0f}% and {100 * one[4] / 7:.0f}%')
        print(f'      exposure and start only share {mean[4][0]:.2f} flat, {mean[4][1]:.2f} wrapped')


if __name__ == '__main__':
    print('INVENTED DRAWS ONLY.')
    the_same_ranking()
    the_edges()
