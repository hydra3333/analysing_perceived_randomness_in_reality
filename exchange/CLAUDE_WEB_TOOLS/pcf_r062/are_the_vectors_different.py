"""R-062 (PCF), on FAIR INVENTED DRAWS ONLY: do the vector methods really point different ways?

ONWARD  the exit place's recent moves, averaged (each half of the one three later), carried on     BACK  the same, reversed
OWN     the average, fading in the same way, of this number's own past moves to what came next in the same exit place
FLAT    moves measured straight across the board.  ROUND  moves measured the shorter way round, as on a board that wraps.
Run as any_angle.py."""
import numpy as np

import av_games
import av_invented
from any_angle import OUTER, simulate
from design_questions import BOARDS, boxes
from methods_example import fading

TARGETS, RADIUS = 100, OUTER * .6


def between(one: np.ndarray, two: np.ndarray) -> float:
    """The angle between two directions, 0 to 180 degrees."""
    return float(np.degrees(np.arccos(np.clip(one @ two / np.sqrt((one @ one) * (two @ two)), -1, 1))))


def top(name, starts, moves, seed) -> set:
    """The seven most often caught."""
    found = simulate(name, starts, [[move] for move in moves], RADIUS, False, seed)[0]
    return set(np.argsort(-np.bincount(found.ravel(), minlength=av_games.GAMES[name].numbers), kind='stable')[:7].tolist())


def main() -> None:
    print('FAIR INVENTED DRAWS ONLY. Two histories a game, the last 100 targets, start at the last draw\'s seven, wrapped, '
          'field 60% of the\nouter circle. Two directions with nothing in common are 90 degrees apart on average; '
          'by luck two sevens share 1.40 and 1.04.')
    for name, (rows, cols) in BOARDS.items():
        size, place = np.array([rows, cols], dtype=float), boxes(name)
        middle = place.mean(axis=0)
        for measured in ('FLAT', 'ROUND'):
            angles, shared, turnover, before = [], [], [], None
            for history in (1, 2):
                draws = np.array(av_invented.history(av_games.GAMES[name], history)[0]) - 1
                before = None
                for target in range(len(draws) - TARGETS, len(draws)):
                    steps = place[draws[1:target]] - place[draws[:target - 1]]
                    if measured == 'ROUND':
                        steps = steps - size * np.round(steps / size)
                    onward, own = [], []
                    for turn, number in enumerate(draws[target - 1]):
                        onward.append(fading(steps[:, turn]))
                        own.append(fading(steps[draws[:target - 1] == number]))
                        out = place[number] - middle
                        if min(np.abs(onward[-1]).max(), np.abs(own[-1]).max(), np.abs(out).max()) > 1e-9:
                            angles.append((between(onward[-1], out), between(own[-1], -out), between(own[-1], -onward[-1])))
                    seed, starts, rng = 7 * target + history, draws[target - 1], np.random.default_rng([history, target])
                    chance = rng.normal(size=(7, 2))
                    tops = [top(name, starts, moves, seed) for moves in (onward, [-one for one in onward], own, chance)]
                    shared.append([len(tops[a] & tops[b]) for a, b in ((0, 1), (0, 2), (1, 2), (0, 3), (1, 3), (2, 3))])
                    if before:
                        turnover.append([7 - len(a & b) for a, b in zip(tops, before, strict=True)])
                    before = tops
            a, s, t = (np.mean(one, axis=0) for one in (angles, shared, turnover))
            print(f'{name}, moves measured {measured}')
            print(f'   degrees apart: ONWARD and straight out from the middle {a[0]:.0f}; OWN and straight in to it {a[1]:.0f}; '
                  f'OWN and BACK {a[2]:.0f}')
            print('   TOPs share: ' + ', '.join(f'{pair} {one:.2f}' for pair, one in zip(
                ('ONWARD-BACK', 'ONWARD-OWN', 'BACK-OWN', 'ONWARD-ANY', 'BACK-ANY', 'OWN-ANY'), s, strict=True)))
            print('   changed from draw to draw: ' + ', '.join(f'{kind} {one:.1f}' for kind, one in zip(
                ('ONWARD', 'BACK', 'OWN', 'ANY'), t, strict=True)))


if __name__ == '__main__':
    main()
