"""Average vectors, to the rules of proposal v0.3: the luck to be beaten and what could be caught. INVENTED draws only.
Run: python3 -I -B sizing_v2.py <av_walk, built>   (about 6 minutes on two cores)
BEST: the most of any combination, both edge rules and both kinds of motion together. FOLLOW HITS and FOLLOW POINTS: the
two make-believe followers, each choosing once from every combination, from the 51st forecast. A cut is the smallest
total that fair histories reach no more than so often."""
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

import numpy as np

FAIR, WORLDS = 1000, 100
GAMES = (('Powerball', 35, 454), ('Oz Lotto', 47, 241))
FIGURES = ('BEST by hits', 'BEST by points', 'FOLLOW HITS, its hits', 'FOLLOW HITS, its points', 'FOLLOW POINTS, its hits',
           'FOLLOW POINTS, its points', 'LAST, hits', 'LAST, points')


def run(*words):
    done = subprocess.run([sys.argv[1], *map(str, words)], capture_output=True, text=True, check=True)
    return np.array([line.split() for line in done.stdout.splitlines()], int), done.stderr


def cut(fair, chance):
    return next(k for k in range(fair.max() + 2) if (fair >= k).mean() <= chance)


with ThreadPoolExecutor(2) as pool:
    jobs = {}
    for game, numbers, draws in GAMES:
        jobs[game, 0, 0] = pool.submit(run, numbers, draws, FAIR, 11, 0, 0)
        for world in (1, 2):
            for q in (.1, .2, .3):
                jobs[game, world, q] = pool.submit(run, numbers, draws, WORLDS, 100 * world + round(q * 10), world, q)
    for game, numbers, draws in GAMES:
        fair, said = jobs[game, 0, 0].result()
        combinations = (10 if numbers == 35 else 12) * 50
        print(f'== {game}: {draws} draws, {draws - 6} forecasts for each of {combinations} combinations, {draws - 56} for a follower; '
              f'{FAIR} fair histories')
        print(said.strip())
        for k, words in enumerate(FIGURES):
            f = fair[:, k]
            print(f'  {words:26s} middle {np.median(f):6.0f}, average {f.mean():7.2f}; cut 1 in 20: {cut(f, .05):4d}; 1 in 40: {cut(f, .025):4d}')
        print(f'  the two followers chose different combinations on {100 * fair[:, 8].mean() / (draws - 56):.0f} in 100 draws')
        print(f'  Caught at 1 in 20, of {WORLDS} planted worlds:   BEST hits | BEST points | FOLLOW HITS, hits | FOLLOW POINTS, points')
        for world, words in ((1, 'comes back on the other side'), (2, 'stops at the edge')):
            for q in (.1, .2, .3):
                r, _ = jobs[game, world, q].result()
                print(f'    carries on with chance {q}, {words:29s}' + ''.join(f'{(r[:, k] >= cut(fair[:, k], .05)).sum():13d}' for k in (0, 1, 2, 5)))
