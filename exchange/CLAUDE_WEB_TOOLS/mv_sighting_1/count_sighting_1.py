"""Study MV, the owner's first sighting (27 December 2026, 10:29), turned into a rule a program can count.

HIS WORDS: "about 50% or more of the time the numbers tend to like to clump onto a couple of larger blobs, moreso that I
recall in the invented draws." And: "do numbers tend to "move" with brownian type motion ?"

THE RULES, written and committed BEFORE any real draw was counted. Powerball main numbers, layout 7x5, blobs by box
(touching across sides or corners), as he watched.
  1. CLUMPING. A draw is CLUMPED when its two largest blobs together hold 5 or more of its 7 numbers. MAIN FIGURE: the
     share of clumped draws, against the exact share in all 6,724,520 possible draws (every_draw.c). Beside it, only to
     describe: the mean number of blobs, and the mean size of the largest.
  2. MOVEMENT. For draws k apart, the mean slide of a number when the seven are paired with the least total distance.
     Drifting (Brownian-like) numbers have moved LITTLE after one draw and further the longer one waits. MAIN FIGURE:
     the mean slide at k = 1, against the same draws in shuffled order (short is the sign of drift). Beside it: k = 2
     to 20, and what an invented drifting world gives.

ONLY draws 1144 to 1446, the first viewing, are used; the reserve's lines are dropped before their numbers are read. He
saw these draws first, so this can show that the impression is, or is not, true of them; it cannot confirm a pattern.
Results are "suggestive".

Run, at the repository's top: git show before_tidy_20261201:source_data/POWERBALL_results_master.csv |
    python3 -I -B exchange/CLAUDE_WEB_TOOLS/mv_sighting_1/count_sighting_1.py REAL
Without REAL it reads nothing and uses invented draws. Needs numpy and scipy.
"""
import sys

import numpy as np
from scipy.optimize import linear_sum_assignment
from scipy.stats import binom

FIRST, LAST, ROWS, COLS, N, LAGS, SHUFFLES = 1144, 1446, 7, 5, 35, 20, 9999
ALL_DRAWS = 6724520
FAIR = {'blobs': (111987, 754762, 1884345, 2254534, 1323486, 358124, 37282),
        'largest': (37282, 1488787, 2351767, 1538808, 821207, 374682, 111987),
        'two': (0, 37282, 358124, 1654978, 2161277, 1646110, 866749)}
rng = np.random.default_rng(20261227)
row, col = np.divmod(np.arange(N), COLS)
FAR = np.hypot(row[:, None] - row, col[:, None] - col)


def blobs(draw):
    left, sizes = set(draw), []
    while left:
        edge, size = [left.pop()], 0
        while edge:
            i = edge.pop()
            size += 1
            found = [j for j in left if FAR[i, j] < 1.5]
            left.difference_update(found)
            edge += found
        sizes.append(size)
    return sorted(sizes, reverse=True)


def slides(draws):
    k = len(draws)
    table = np.zeros((k, k))
    for i in range(k):
        for j in range(i):
            cost = FAR[np.ix_(draws[i], draws[j])]
            table[i, j] = table[j, i] = cost[linear_sum_assignment(cost)].mean()
    return table


def by_lag(table, k):
    return np.diagonal(table, k).mean()


def fair_draws(count):
    return [rng.choice(N, 7, replace=False) for _ in range(count)]


def drifting(count, step):
    """Seven invented numbers that wander: each moves by a normal step both ways, is turned back at the edges, and is put
    in the nearest free box."""
    place = np.array([(row[i], col[i]) for i in rng.choice(N, 7, replace=False)], float)
    top, out = np.array([ROWS - 1, COLS - 1]), []
    for _ in range(count):
        place = np.abs(place + rng.normal(0, step, place.shape))
        place = np.clip(top - np.abs(top - place), 0, top)
        used = []
        for r, c in place:
            used.append(next(int(i) for i in np.argsort(np.hypot(row - r, col - c)) if i not in used))
        out.append(np.array(used))
    return out


def clumping(draws, words):
    sizes = [blobs([int(i) for i in d]) for d in draws]
    k, n = sum(sum(s[:2]) >= 5 for s in sizes), len(draws)
    fair = sum(FAIR['two'][4:]) / ALL_DRAWS
    low, high = binom.ppf([.025, .975], n, fair)
    print(f'{words}: {n} draws')
    print(f'  CLUMPED: {k} of {n} = {100 * k / n:.1f} in 100. Pure chance: {100 * fair:.1f} in 100, so about {n * fair:.0f}; '
          f'19 histories in 20 give {low:.0f} to {high:.0f}')
    print(f'  chance of {k} or more: {binom.sf(k - 1, n, fair):.3f}')
    for name, found in (('blobs', [len(s) for s in sizes]), ('largest', [s[0] for s in sizes])):
        share = np.array(FAIR[name]) / ALL_DRAWS
        mean = (share * np.arange(1, 8)).sum()
        spread = np.sqrt((share * (np.arange(1, 8) - mean) ** 2).sum() / n)
        print(f'  mean {name}: {np.mean(found):.2f}; pure chance {mean:.2f}, give or take {spread:.2f}')


def main(words):
    if words == ['REAL']:
        draws = []
        for line in sys.stdin:
            number = line.split(',', 1)[0]
            if number.isdigit() and FIRST <= int(number) <= LAST:
                draws.append(np.array([int(v) - 1 for v in line.strip().split(',')[2:9]]))
        assert len(draws) == LAST - FIRST + 1 and all(len(set(d.tolist())) == 7 and 0 <= d.min() <= d.max() < N for d in draws)
        title = f'REAL Powerball draws {FIRST} to {LAST}'
    else:
        draws, title = fair_draws(LAST - FIRST + 1), 'INVENTED draws, pure chance'
    print('1. CLUMPING')
    clumping(draws, title)
    if words == ['REAL']:
        clumping(draws[:1180 - FIRST + 1], 'The same, only up to the draw his note was made at (1180)')
    print('2. MOVEMENT: mean slide of a number, in boxes, least total distance')
    table = slides(draws)
    real, null, order = by_lag(table, 1), np.empty(SHUFFLES), np.arange(len(draws))
    for s in range(SHUFFLES):
        o = rng.permutation(order)
        null[s] = table[o[1:], o[:-1]].mean()
    print(f'  {title}, one draw apart: {real:.3f}. Shuffled order: {null.mean():.3f}; 19 in 20 give '
          f'{np.quantile(null, .025):.3f} to {np.quantile(null, .975):.3f}')
    print(f'  shuffles as short or shorter: {(1 + (null <= real).sum()) / (1 + SHUFFLES):.3f}')
    lags = (1, 2, 3, 5, 10, 20)
    print('  draws apart:                ' + ''.join(f'{k:7d}' for k in lags))
    print(f'  {"these draws":28s}' + ''.join(f'{by_lag(table, k):7.2f}' for k in lags))
    for step in (.5, 1.0):
        world = slides(drifting(len(draws), step))
        print(f'  {f"invented drift, step {step}":28s}' + ''.join(f'{by_lag(world, k):7.2f}' for k in lags))


main(sys.argv[1:])
