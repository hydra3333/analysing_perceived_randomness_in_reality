"""R-062B (PCF), on FAIR INVENTED DRAWS ONLY: how much of WORST, and of TOP, by 10,000 repeats is settled by the tie-break alone.

Takes 24 combinations of each target by chance; counts the numbers that no repeat caught, and how often the last seat of WORST, and the last
seat of TOP, lies between numbers with the same count. Run as single_and_aggregated.py:   python3 -B worst_ties_in_b.py <targets>"""
import sys

import numpy as np

from single_and_aggregated import TARGETS, barrels, many, ready

for name in ('POWERBALL', 'OZLOTTO'):
    for which, barrel in enumerate(barrels(name)):
        rng, never, low, high, size = np.random.default_rng(5), [], [], [], barrel.places
        for target in range(len(barrel.draws) - TARGETS, len(barrel.draws), max(1, TARGETS // int(sys.argv[1]))):
            paths, radii = ready(barrel, target, which)
            every = [(its, radius) for its in paths.values() for radius in radii.values()]
            for one in rng.choice(len(every), 24, replace=False):
                count = np.bincount(many(*every[one], 10000, rng).ravel(), minlength=barrel.numbers)
                line = np.sort(count)
                never.append((count == 0).sum())
                low.append(line[size - 1] == line[size])
                high.append(line[-size] == line[-size - 1])
        print(f'{name}, {"Powerball" if which else "main numbers"}: never caught in 10,000 repeats, {np.mean(never):.1f} numbers of '
              f'{barrel.numbers}; a tie at the edge of WORST in {np.mean(low):.0%}, at the edge of TOP in {np.mean(high):.0%}', flush=True)
