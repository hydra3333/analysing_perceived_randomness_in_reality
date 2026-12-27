"""Average vectors: what the whole search looks like on INVENTED draws. Fair histories give the luck to be beaten; planted
worlds, in which numbers really do carry on, show what could be caught, by which figure and by which edge rule.
Run: python3 -I -B sizing.py <the built program>   (about 8 minutes on two cores)
Figures: BEST the most hits a draw of any combination; LOWEST; LEADER at each draw the combination with the most hits so
far (from the 51st forecast); LATER the second half's hits of the first half's best; ALL the average of every one.
Each forecast is scored twice: by hits, and by the owner's points for prize divisions.
BOTH: the best of every combination under both edge rules, against its own luck.
In a world that stops at the edge, numbers that carry on pile up along the edges, so it is caught by its hot numbers as
much as by its movement: its high figures are not a measure of how well movement is seen."""
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

import numpy as np

GAMES = (('Powerball', 35, 454), ('Oz Lotto', 47, 241))
FAIR, WORLDS = 1000, 100
EDGE = ('comes back on the other side', 'stops at the edge')


def run(numbers, draws, histories, seed, world, q):
    done = subprocess.run([sys.argv[1], *map(str, (numbers, draws, histories, seed, world, q))], capture_output=True,
                          text=True, check=True)
    rows = np.array([line.split() for line in done.stdout.splitlines()], float)
    return [[rows[(rows[:, 0] == k) & (rows[:, 1] == e)][:, [2, 4, 5, 6, 7]] for e in (0, 1)] for k in (0, 1)], done.stderr


with ThreadPoolExecutor(2) as pool:
    jobs = {}
    for game, numbers, draws in GAMES:
        jobs[game, 0, 0] = pool.submit(run, numbers, draws, FAIR, 11, 0, 0)
        for world in (1, 2):
            for q in (.1, .2, .3):
                jobs[game, world, q] = pool.submit(run, numbers, draws, WORLDS, 100 * world + round(q * 10), world, q)
    for game, numbers, draws in GAMES:
        every_fair, said = jobs[game, 0, 0].result()
        layouts = 10 if numbers == 35 else 12
        print(f'== {game}: {draws} draws, {draws - 6} forecasts, {layouts} layouts x 5 ways x 5 lengths = {layouts * 25} '
              f'combinations; {FAIR} fair histories')
        print(said.strip())
        high = []
        for k, (score, chance) in enumerate((('HITS', 49 / numbers), ('POINTS', .594370 if numbers == 35 else .025944))):
            fair, level = every_fair[k], {}
            print(f'-- {score} a draw; chance {chance:.4f}')
            for e in (0, 1):
                best, low, lead, later, every = fair[e].T
                level[e] = [np.quantile(figure, .95) for figure in (best, lead, later, every)]
                print(f'  {EDGE[e]}: BEST of all, typically {np.median(best):.3f}, 1 in 20 above {level[e][0]:.3f}; LOWEST '
                      f'typically {np.median(low):.3f}, 1 in 20 below {np.quantile(low, .05):.3f}')
                print(f'     LEADER mean {lead.mean():.3f}, 1 in 20 above {level[e][1]:.3f}; LATER mean {later.mean():.3f}, '
                      f'1 in 20 above {level[e][2]:.3f}; ALL mean {every.mean():.3f}, 1 in 20 above {level[e][3]:.3f}')
            top = np.maximum(fair[0][:, 0], fair[1][:, 0])
            both = np.quantile(top, .95)
            high.append(top > both)
            print(f'  BOTH edge rules together: typically {np.median(top):.3f}, 1 in 20 above {both:.3f}')
            print(f'  Planted worlds, caught at 1 in 20 (of {WORLDS}):  edge rule used | BEST  LEADER  LATER  ALL  (BOTH)')
            for world in (1, 2):
                for q in (.1, .2, .3):
                    found = jobs[game, world, q].result()[0][k]
                    for e in (0, 1):
                        r = found[e]
                        print(f'    each number carries on with chance {q}, and {EDGE[world - 1]:29s}| {EDGE[e]:29s}|'
                              + ''.join(f'{int((r[:, c] > level[e][m]).sum()):6d}' for m, c in enumerate((0, 2, 3, 4)))
                              + (f'   ({int((np.maximum(found[0][:, 0], found[1][:, 0]) > both).sum())})' if e else ''))
        print(f'-- In fair histories: hits beyond their 1 in 20 {100 * high[0].mean():.1f}, points {100 * high[1].mean():.1f}, '
              f'either {100 * (high[0] | high[1]).mean():.1f}, both {100 * (high[0] & high[1]).mean():.1f} (in 100)')
