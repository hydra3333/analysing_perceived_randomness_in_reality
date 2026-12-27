"""An independent check of average_vectors.c, on one invented history of each game: the same forecasts worked out again in
Python (scipy's assignment instead of the C's two), and every one of the sums compared, of hits and of points. The
divisions are the project's own (a_p_r_i_r_DEV/src/evaluation/divisions.py).
Run: python3 -I -B check_the_c.py <the built program>"""
import math
import subprocess
import sys

from pathlib import Path

import numpy as np
from scipy.optimize import linear_sum_assignment

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'a_p_r_i_r_DEV/src'))
from evaluation.divisions import DIVISION_COUNT, division       # noqa: E402

RULES = {0: lambda f: f, 1: lambda f: f * f, 3: lambda f: -f}


def first_of_the_best(cost) -> list:
    """The best pairing; of equals, the one that gives the first row the lowest partner, then the second, and so on."""
    left, chosen = list(range(7)), []
    for i in range(7):
        def best(j):
            rest = [k for k in left if k != j]
            part = cost[np.ix_(range(i + 1, 7), rest)]
            return cost[i, j] + (part[linear_sum_assignment(part)].sum() if rest else 0)
        costs = [best(j) for j in left]
        chosen.append(left[next(k for k, c in enumerate(costs) if c < min(costs) + 1e-6)])
        left.remove(chosen[-1])
    return chosen


bad = 0
for numbers, draws, seed in ((35, 70, 5), (47, 60, 6)):
    lines = subprocess.run([sys.argv[1], str(numbers), str(draws), '1', str(seed), '0', '0', 'DUMP'], capture_output=True,
                           text=True, check=True).stdout.splitlines()
    history = [list(map(int, line.split())) for line in lines[:draws]]
    extra = [set(map(int, line.split()[1:])) for line in lines[draws:2 * draws]]
    given = {tuple(map(int, line.split()[1:5])): tuple(map(int, line.split()[5:])) for line in lines[2 * draws:]}
    game = 'POWERBALL' if numbers == 35 else 'OZLOTTO'
    shapes = [(r, math.ceil(numbers / r)) for r in range(1, numbers) if math.ceil(numbers / math.ceil(numbers / r)) == r]
    mine, unsure = {}, 0
    for place, (rows, cols) in enumerate(shapes):
        spot = np.array([(n % cols, n // cols) for n in range(numbers)], float)
        for rule in range(5):
            back = [None]
            for a, b in zip(history, history[1:]):
                if rule != 2:
                    a, b = sorted(a), sorted(b)
                if rule == 2:
                    held = [b.index(n) if n in b else None for n in a]
                    free = iter([j for j in range(7) if j not in held])
                    to = [next(free) if j is None else j for j in held]
                elif rule < 4:
                    far = np.hypot(*(spot[a][:, None] - spot[b]).transpose(2, 0, 1))
                    cost = np.where(np.array(a)[:, None] == b, -1e5, RULES[rule](far))
                    to = first_of_the_best(cost)
                back.append({int(j): i for i, j in enumerate(to)} if rule < 4 else None)
            used = history if rule == 2 else [sorted(draw) for draw in history]
            for steps in range(1, 6):
                total = [[0, 0], [0, 0]]
                for t in range(5, draws - 1):
                    here = spot[used[t]]
                    if rule < 4:
                        then = []
                        for k in range(7):
                            for s in range(steps):
                                k = back[t - s][k]
                            then.append(spot[used[t - steps][k]])
                        shift = (here - np.array(then)) / steps
                    else:
                        shift = np.tile((here.mean(0) - spot[history[t - steps]].mean(0)) / steps, (7, 1))
                    for edge in (0, 1):
                        goal = here + shift * 1.001
                        size = np.array([cols, rows])
                        goal = (goal + .5) % size - .5 if edge == 0 else np.clip(goal, 0, size - 1)
                        far = np.hypot(*(goal[:, None] - spot).transpose(2, 0, 1))
                        chosen = set(linear_sum_assignment(far + 1e-7 * np.arange(1, numbers + 1))[1].tolist())
                        main = len(chosen & set(history[t + 1]))
                        prize = (division(game, main, powerball_match=1) if numbers == 35 else
                                 division(game, main, supplementary_matches=len(chosen & extra[t + 1])))
                        total[edge][0] += main
                        total[edge][1] += 0 if not prize else (DIVISION_COUNT[game] + 1 - prize) * (2 if prize == 1 else 1)
                for edge in (0, 1):
                    mine[edge, place, rule, steps - 1] = tuple(total[edge])
    differ = {key: (mine[key], given[key]) for key in given if mine[key] != given[key]}
    print(f'{numbers} numbers, {draws} draws: {len(given)} pairs of sums (hits, points) compared, {len(differ)} differ', differ or '')
    print('  by rule (0 least distance, 1 least squares, 2 drawn order, 3 greatest, 4 together):',
          [sum(key[2] == rule for key in differ) for rule in range(5)])
    bad += len(differ)
sys.exit(0 if not bad else 1)
