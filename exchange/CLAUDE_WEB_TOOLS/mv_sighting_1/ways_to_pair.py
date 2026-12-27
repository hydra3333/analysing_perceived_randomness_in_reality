"""Study MV: ways to decide which number slides to which. INVENTED fair draws only, Powerball's 7x5 layout. For each way,
what the eye would see: the mean slide, the longest of the seven, how often two paths cross, and how many of the numbers
drawn twice running stand still. Run: python3 -I -B ways_to_pair.py   (numpy and scipy; every one of the 5,040 pairings
is tried for each pair of draws, so 'best' is exact)."""
from itertools import permutations

import numpy as np

rng = np.random.default_rng(20261227)
row, col = np.divmod(np.arange(35), 5)
FAR = np.hypot(row[:, None] - row, col[:, None] - col)
WAYS = np.array(list(permutations(range(7))))
PAIRS = 3000


def crossings(a, b):
    def side(p, q, r):
        return np.sign((q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0]))
    pts = [((row[i], col[i]), (row[j], col[j])) for i, j in zip(a, b)]
    return sum(side(p, q, r) * side(p, q, s) < 0 and side(r, s, p) * side(r, s, q) < 0
               for k, (p, q) in enumerate(pts) for r, s in pts[:k])


def least(*keys):
    """The first way that is least by the keys in turn (ties within 1e-9)."""
    keep = np.arange(len(WAYS))
    for key in keys:
        keep = keep[key[keep] <= key[keep].min() + 1e-9]
    return WAYS[keep[0]]


names = ('least total distance (now)', 'least total of squares', 'shortest longest slide', 'lowest to lowest number',
         'by drawn order (= any pairing)', 'greatest total distance')
found = {n: [] for n in names}
for _ in range(PAIRS):
    a, b = np.sort(rng.choice(35, 7, replace=False)), np.sort(rng.choice(35, 7, replace=False))
    each = FAR[np.ix_(a, b)][np.arange(7), WAYS]
    total, squares, worst = each.sum(1), (each ** 2).sum(1), each.max(1)
    chosen = (least(total), least(squares), least(worst, total), np.arange(7), rng.permutation(7), least(-total))
    twice = len(set(a.tolist()) & set(b.tolist()))
    for name, way in zip(names, chosen):
        d = FAR[a, b[way]]
        found[name].append((d.mean(), d.max(), crossings(a, b[way]), (d == 0).sum(), twice))
print(f'{PAIRS} pairs of invented draws, 7x5; distances in boxes')
print(f'{"way of pairing":32s}{"mean slide":>12s}{"longest":>10s}{"crossings":>11s}{"repeats that stand still":>26s}')
for name, rows in found.items():
    m = np.array(rows, float)
    print(f'{name:32s}{m[:, 0].mean():12.2f}{m[:, 1].mean():10.2f}{m[:, 2].mean():11.2f}{100 * m[:, 3].sum() / m[:, 4].sum():22.0f}%')
