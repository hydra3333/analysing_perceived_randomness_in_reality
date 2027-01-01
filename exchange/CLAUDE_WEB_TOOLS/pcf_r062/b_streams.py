"""R-062B (PCF), on FAIR INVENTED DRAWS ONLY: B when every repeat has its own run of random numbers, as the design wants it.

Joint turn 23, section 4: in the first trial all repeats shared one run, and a taken circle used up a number in one way of flying and not in
the other. Here the random numbers of one seed and target are blocks of 64 columns with a row for each repeat; a repeat goes along its own
row, and only a FREE circle uses a number. Shown: that B's first repeat is A's TOP, number for number (a_whole.py's way of flying); that the
first 1,000 repeats are the same made alone or as part of 10,000; and how long it takes beside the first trial's way.
ANY is not in it. Run as single_and_aggregated.py:   python3 -B b_streams.py <targets>"""
import sys
import time

import numpy as np

from a_whole import BLOCK, PARTS, Route, numbers, whole
from single_and_aggregated import MAIN, SEEDS, TARGETS, barrels, many, ready


class Rows:
    """The random numbers of one seed and target: a row for each repeat, made block by block as they are needed."""

    def __init__(self, key: list, repeats: int) -> None:
        self.key, self.repeats, self.made, self.values = key, repeats, 0, np.zeros((repeats, 0))

    def reach(self, column: int) -> np.ndarray:
        while self.values.shape[1] <= column:
            more = np.random.default_rng([*self.key, self.made]).random((self.repeats, BLOCK))
            self.values, self.made = np.hstack([self.values, more]), self.made + 1
        return self.values


def fly(paths: list, radius: list, rows: Rows) -> np.ndarray:
    """(repeats, particles): the numbers caught."""
    taken, caught = np.zeros((rows.repeats, len(radius)), dtype=bool), np.zeros((rows.repeats, len(paths)), dtype=int)
    used = np.zeros(rows.repeats, dtype=int)
    for particle, path in enumerate(paths):
        flying, part = np.arange(rows.repeats), 0
        while len(flying):
            for _, near, number in path.piece(part // PARTS, part % PARTS):
                if near >= radius[number] or not len(flying):
                    continue
                free = ~taken[flying, number]
                who = flying[free]
                if not len(who):
                    continue
                at = used[who]
                hit = rows.reach(at.max())[who, at] < 1 - near / radius[number]
                used[who] += 1
                caught[who[hit], particle] = number
                taken[who[hit], number] = True
                free[free] = hit
                flying = flying[~free]
            part += 1
    return caught


def main(targets: int) -> None:
    for name in MAIN:
        same = prefix = done = 0
        spent = {'its own run for each repeat': 0., 'one run for all (the first trial)': 0.}
        for which, barrel in enumerate(barrels(name)):
            for target in range(len(barrel.draws) - TARGETS, len(barrel.draws), TARGETS // targets):
                paths, radii = ready(barrel, target, which)
                lists = {key: one.tolist() for key, one in radii.items()}
                for seed in range(SEEDS):
                    begun = time.perf_counter()
                    rows = Rows([seed, target, which, 62], 10000)
                    found = {(a, b): fly(its, radius, rows) for a, its in paths.items() for b, radius in lists.items()}
                    spent['its own run for each repeat'] += time.perf_counter() - begun
                    begun = time.perf_counter()
                    for its in paths.values():
                        for radius in radii.values():
                            many(its, radius, 10000, np.random.default_rng([seed, target, which, 62]))
                    spent['one run for all (the first trial)'] += time.perf_counter() - begun
                    fewer = Rows([seed, target, which, 62], 1000)
                    for (a, b), caught in found.items():
                        alone = []
                        for one in paths[a]:
                            alone.append(Route(barrel, one.launch, one.reach, one.order))
                            alone[-1].begin(0, [lists[b]])
                        first, _ = whole(alone, 0, lists[b], barrel.numbers - barrel.places, numbers([seed, target, which, 62]))
                        same += [number for _, number in first] == caught[0].tolist()
                        prefix += (fly(paths[a], lists[b], fewer) == caught[:1000]).all()
                        done += 1
        print(f"{name}: {done:,} settings with a seed; B's first repeat is A's TOP, in the same order, in {same:,}; "
              f'the first 1,000 repeats the same in {prefix:,}')
        for what, took in spent.items():
            print(f'  {what}: {took / targets * TARGETS / 60:.1f} minutes for 200 targets, 216 settings, 10,000 repeats, one core',
                  flush=True)


if __name__ == '__main__':
    main(int(sys.argv[1]))
