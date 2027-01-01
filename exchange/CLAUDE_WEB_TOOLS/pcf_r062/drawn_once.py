"""R-062A (PCF), on INVENTED DRAWS ONLY: his rule of 1 January 2027, 23:59: for the weighting a number never drawn counts as drawn once.

Histories of 254 draws in which some Powerballs have never come, and early Oz Lotto histories of 41 draws in which some main numbers have
never come. Before, the run could not go on to the last one (seven) when more had a circle of nought. Now it always can.
Shown: how many are caught, and the most launches one flight needed. Run as single_and_aggregated.py:   python3 -B drawn_once.py"""
import numpy as np

from a_whole import PARTS, Route, numbers, whole
from single_and_aggregated import BALL, MAIN, Barrel

for name, board, draws, places in (('Powerball', BALL, 254, 1), ('Oz Lotto, main numbers', MAIN['OZLOTTO'], 41, 7)):
    for missing in (0, 1, 2, 5, 9):
        dice, size = np.random.default_rng([missing, places]), board[2]
        history = np.array([dice.permutation(size - missing)[:places] for _ in range(draws)])
        barrel, caught, most, runs = Barrel(board, history), [], 0, 40
        times = barrel.marks.sum(axis=0)
        radius = .5 * .2 * np.maximum(times, 1) * size / (places * draws)              # the narrowest: small circle, 20%, weighted
        order = dice.permutation(size) / size
        for run in range(runs):
            angles = dice.integers(0, 360, places) * np.pi / 180 + np.pi / 360
            paths = [Route(barrel, (int(start), float(np.sin(angle)), float(np.cos(angle))), radius.max(), order)
                     for start, angle in zip(dice.permutation(size)[:places], angles)]
            for key, path in enumerate(paths):
                path.begin(key, [radius.tolist()])
            flights = whole(paths, 0, radius.tolist(), places, numbers([run]))[0]
            caught.append(len(flights))
            for at, (place, _) in enumerate(flights):
                first = paths[at % places].first
                most = max(most, next(part for part in range(len(first)) if first[part + 1] >= place) // PARTS + 1)
        print(f'{name}, {int((times == 0).sum())} never drawn in {draws} draws: {min(caught)} to {max(caught)} of {size} caught in {runs} '
              f'runs, {size - places} wanted; at most {most} launches in a flight; the smallest circle {radius.min():.3f} of a box')
