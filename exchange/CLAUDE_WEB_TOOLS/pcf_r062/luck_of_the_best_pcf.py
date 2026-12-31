"""R-062 (PCF), on FAIR INVENTED DRAWS ONLY: is the short way of luck_of_the_best.py right for PCF's OWN forecasts?

As there, but the forecasts are PCF's: all 138 settings with the owner's weighting ON, over the last 200 targets, by the trial's flight
program (fly.c). Fewer simulated predicted draws than the real 10,000 a seed, since only the likeness of the forecasts matters here. The
trial program has the five known faults still (joint turn 17), which bear on evidence and on rare cases and not on this question.
For each fair history: the best of the 138 in hits, and its place among the bests of the same forecasts scored on fresh fair draws. If the
short way is right, those places are spread evenly.
Run as any_angle.py:   python3 -B luck_of_the_best_pcf.py <first history> <last history> <simulated predicted draws> <fresh sets> <folder>
                       python3 -B luck_of_the_best_pcf.py TELL <folder>"""
import sys
from pathlib import Path

import numpy as np

import av_games
import av_invented
from any_angle import simulate
from first_pass_grid import FIELDS, launched
from luck_of_the_best import MARKS, TARGETS, fair, totals
from weighted_fields import weights


def forecasts(name: str, draws: np.ndarray, sims: int, seed: int) -> np.ndarray:
    """PCF's TOP of every setting at each of the last targets, as marks: (targets, settings, numbers). draws: from 0."""
    numbers, marks = av_games.GAMES[name].numbers, []
    for target in range(len(draws) - TARGETS, len(draws)):
        weigh, order = weights(draws[:target], numbers), np.random.default_rng([seed, target]).random(numbers) * .5
        now = []
        for seven, moves in launched(name, draws, target).values():
            for radius in FIELDS.values():
                taken = simulate(name, seven, moves, radius * weigh, False, seed * 100000 + target, tickets=sims)[0]
                mark = np.zeros(numbers, dtype=np.float32)
                mark[np.argsort(-(np.bincount(taken.ravel(), minlength=numbers) + order))[:7]] = 1
                now.append(mark)
        marks.append(now)
    return np.array(marks, dtype=np.float32)


def main(first: int, last: int, sims: int, fresh: int, folder: Path) -> None:
    for history in range(first, last + 1):
        for name, game in av_games.GAMES.items():
            draws = np.array(av_invented.history(game, history)[0]) - 1
            real = np.zeros((1, TARGETS, game.numbers), dtype=np.float32)
            np.put_along_axis(real[0], draws[-TARGETS:], 1, axis=1)
            marks, points = forecasts(name, draws, sims, history), game.points_table()[game.division_table()[:, 0]]
            mine = totals(marks, real, points)[0]
            luck = totals(marks, fair(name, fresh, TARGETS, np.random.default_rng([history, 62])), points)[0]
            row = (history, mine.max(), (1 + (luck.max(axis=1) >= mine.max()).sum()) / (1 + fresh), luck.max(axis=1).mean(),
                   mine.mean(), (1 + (luck.mean(axis=1) >= mine.mean()).sum()) / (1 + fresh), luck.mean(axis=1).std())
            with open(folder / f'{name}.csv', 'a', encoding='ascii') as file:
                file.write(','.join(f'{one:.5f}' for one in row) + '\n')


def tell(folder: Path) -> None:
    for name in av_games.GAMES:
        rows = np.loadtxt(folder / f'{name}.csv', delimiter=',', ndmin=2)
        count = len(rows)
        assert len(set(rows[:, 0])) == count, 'a history twice'
        print(f'{name}: {count} fair histories; 138 settings, weighting ON; hits of the TOP over {TARGETS} targets')
        for what, own, chance, short in (('the best of the 138', 1, 2, 3), ('the average of the 138', 4, 5, None)):
            beside = (f'{rows[:, short].mean():.1f}' if short else
                      f'usual spread {rows[:, 6].mean():.2f}, theirs {rows[:, own].std(ddof=1):.2f}')
            print(f'  {what}: {rows[:, own].mean():.1f} on average in the histories themselves; by the short way {beside}')
            print('    chance at or below ' + ''.join(f'{mark:>7.2f}' for mark in MARKS))
            print('    of the histories   ' + ''.join(f'{(rows[:, chance] <= mark).mean():>7.3f}' for mark in MARKS)
                  + f'   (give or take {np.sqrt(.05 * .95 / count):.3f} at .05, {np.sqrt(.25 / count):.3f} at .50)')


if __name__ == '__main__':
    if sys.argv[1] == 'TELL':
        tell(Path(sys.argv[2]))
    else:
        main(*(int(one) for one in sys.argv[1:5]), Path(sys.argv[5]))
