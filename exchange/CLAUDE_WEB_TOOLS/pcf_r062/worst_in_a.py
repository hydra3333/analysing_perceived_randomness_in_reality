"""R-062A (PCF), on FAIR INVENTED DRAWS ONLY: a WORST for a single prediction, by going on with the same run.

The seven numbers caught first are TOP, as before. The same seven particles are then launched again and again, in the same order, from the
same starts and in the same directions, numbers once taken staying taken, until only seven numbers are left uncaught (one, on the
Powerball's own board). Those are WORST: the last of ONE order, the order of capture. Told here: how long it takes, how many circles are
met, how far two seeds agree, and how far WORST agrees with the WORST of 10,000 repeats (R-062B). ANY is not in it.
Run as single_and_aggregated.py:   python3 -B worst_in_a.py <targets>"""
import sys
import time
from math import ceil

import numpy as np

from single_and_aggregated import LIMIT, SEEDS, TARGETS, barrels, many, ready


def go_on(paths: list, radius: list, leave: int, dice) -> tuple:
    """The order of capture until `leave` numbers are left, with how many circles were met and launches made."""
    taken, order, met, launched, parts = set(), [], 0, 0, ceil(LIMIT / 12)
    while True:
        for path in paths:
            if len(radius) - len(order) == leave:
                return order, met, launched
            turn, part, done, launched = 0, 0, False, launched + 1
            while not done:
                for _, near, number in path.piece(turn, part):
                    if near < radius[number]:
                        met += 1
                        if number not in taken and next(dice) < 1 - near / radius[number]:
                            taken.add(number)
                            order.append(number)
                            done = True
                            break
                part += 1
                if part == parts:
                    turn, part, launched = turn + 1, 0, launched + 1


def stream(rng):
    while True:
        yield from rng.random(2000).tolist()


def main(targets: int) -> None:
    for name in ('POWERBALL', 'OZLOTTO'):
        for which, barrel in enumerate(barrels(name)):
            took, met, launched, runs, same, top, many_same, rng = 0., 0, 0, 0, [], [], [], np.random.default_rng(62)
            size, every = barrel.places, max(1, TARGETS // targets)
            for target in range(len(barrel.draws) - TARGETS, len(barrel.draws), every):
                paths, radii = ready(barrel, target, which)
                compare = set(rng.choice(18 * 12, 6, replace=False).tolist())
                for at, (its, radius) in enumerate((a, b) for a in paths.values() for b in radii.values()):
                    begun, found, listed = time.perf_counter(), [], radius.tolist()
                    for seed in range(SEEDS):
                        order, circles, flights = go_on(its, listed, size, stream(np.random.default_rng([seed, target, which, 62])))
                        met, launched, runs = met + circles, launched + flights, runs + 1
                        found.append((set(order[:size]), set(range(barrel.numbers)) - set(order)))
                    took += time.perf_counter() - begun
                    same.extend(len(found[a][1] & found[b][1]) for a in range(SEEDS) for b in range(a))
                    top.extend(len(found[a][0] & found[b][0]) for a in range(SEEDS) for b in range(a))
                    if at in compare:
                        counts = np.bincount(many(its, radius, 10000, rng).ravel(), minlength=barrel.numbers)
                        counts = counts + rng.random(barrel.numbers) * .5
                        last = set(np.argsort(counts)[:size].tolist())
                        many_same.extend(len(one[1] & last) for one in found)
            what = 'main numbers' if not which else 'Powerball'
            print(f'{name}, {what}: {runs:,} predictions; {met / runs:.0f} circles met and {launched / runs:.1f} launches each; '
                  f'{took / runs * 1080 * TARGETS / 60:.1f} minutes for 1,080 combinations and 200 draws on one core')
            luck = size * size / barrel.numbers
            print(f'  two seeds share {np.mean(top):.2f} of TOP and {np.mean(same):.2f} of WORST, of {size} (by luck {luck:.2f}); '
                  f'WORST and the WORST of 10,000 repeats share {np.mean(many_same):.2f}', flush=True)


if __name__ == '__main__':
    main(int(sys.argv[1]))
