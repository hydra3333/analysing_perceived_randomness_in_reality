"""R-062B (PCF), on FAIR INVENTED DRAWS ONLY: how long ANY would take in B, where every particle of every repeat has a direction of its own.

One of 360 directions, the middle of each degree. What a path meets depends on the direction alone, moved to the start; so one table of 360
paths serves every start of a board. Counts are kept, no single flight. A flight not caught within 60 boxes is counted and left out here:
the real rule takes it to 1,000 boxes and then turns it. A rough timing, not the program.
Run as single_and_aggregated.py:   python3 -B any_in_b.py <targets> <repeats>"""
import sys
import time

import numpy as np

from single_and_aggregated import BALL, MAIN, SEEDS, TARGETS, barrels, ready

LONG = 60


def table(reach: float) -> tuple:
    """For each direction, the boxes within `reach` of its path, in order: (down, across, how near), each (360, most met); 9 = no more."""
    angle = np.radians(np.arange(360) + .5)
    down, across = np.sin(angle)[:, None], np.cos(angle)[:, None]
    grid = np.arange(-LONG - 3, LONG + 4)
    y, x = (one.ravel() for one in np.meshgrid(grid, grid, indexing='ij'))
    rows = []
    for d, a in zip(down[:, 0], across[:, 0]):
        along, off = y * d + x * a, np.abs(y * a - x * d)
        keep = (along > 0) & (along <= LONG) & (off < reach) & ((y != 0) | (x != 0))
        at = np.argsort(along[keep])
        rows.append((y[keep][at], x[keep][at], off[keep][at]))
    most = max(len(one[0]) for one in rows)
    found = [np.zeros((360, most), dtype=int), np.zeros((360, most), dtype=int), np.full((360, most), 9.)]
    for i, one in enumerate(rows):
        for whole, part in zip(found, one):
            whole[i, :len(part)] = part
    return tuple(found)


def many(barrel, starts: list, radius: np.ndarray, tables: tuple, labels: dict, repeats: int, dice) -> tuple:
    taken, counts, lost = np.zeros((repeats, barrel.numbers + 1), dtype=bool), np.zeros(barrel.numbers, dtype=int), 0
    wide = np.append(radius, 0.)                                                  # an empty box has no circle
    for number in starts:
        way, flying = dice.integers(0, 360, repeats), np.arange(repeats)
        where, near = labels[number], tables[2]
        for step in range(near.shape[1]):
            label, off = where[way[flying], step], near[way[flying], step]
            met = np.flatnonzero(off < wide[label])
            if len(met):
                who, what = flying[met], label[met]
                hit = ~taken[who, what] & (dice.random(len(met)) < 1 - off[met] / wide[what])
                taken[who[hit], what[hit]] = True
                counts += np.bincount(what[hit], minlength=barrel.numbers + 1)[:barrel.numbers]
                flying = np.delete(flying, met[hit])
            if not len(flying):
                break
        lost += len(flying)
    return counts, lost


def main(targets: int, repeats: int) -> None:
    for name in MAIN:
        begun, lost, flown, blocks = time.perf_counter(), 0, 0, 0
        for which, barrel in enumerate(barrels(name)):
            board = BALL if which else MAIN[name]
            for target in range(len(barrel.draws) - targets, len(barrel.draws)):
                paths, radii = ready(barrel, target, which)
                tables, labels = table(max(one.max() for one in radii.values())), {}
                sevens = {key[:2]: [path.launch[0] for path in its] for key, its in paths.items()
                          if key[2] == 'AVERAGE' and key[:2] != ('LAST_DRAW', 'ALL')}
                for number in {one for seven in sevens.values() for one in seven}:
                    there = (number // board[1] + tables[0]) % board[0] * board[1] + (number % board[1] + tables[1]) % board[1]
                    labels[number] = np.where(there < barrel.numbers, there, barrel.numbers)
                for seed in range(SEEDS):
                    for seven in sevens.values():
                        for radius in radii.values():
                            out = many(barrel, seven, radius, tables, labels, repeats, np.random.default_rng([seed, target, which, 63]))
                            lost, flown, blocks = lost + out[1], flown + repeats * len(seven), blocks + 1
        took = time.perf_counter() - begun
        print(f'{name}: ANY in B, {targets} targets, {blocks:,} settings with a seed, {repeats:,} repeats: {took:.0f} seconds on one core; '
              f'200 targets would be {took / targets * TARGETS / 60:.0f} minutes, one new draw {took / targets:.0f} seconds; '
              f'not caught within {LONG} boxes: {1e6 * lost / flown:.0f} in a million', flush=True)


if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]))
