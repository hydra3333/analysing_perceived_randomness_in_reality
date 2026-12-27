"""Study MV, the owner's question (27 December 2026, 10:38): "If the same number appears in 2 draws it does not stay
still ?" INVENTED fair draws only, 7x5. (1) His kind of case, worked out in full. (2) How often a repeat slides away,
as each rule chooses now. (3) The same rules when a repeat must stand still and only the others are paired.
Run: python3 -I -B repeats_stand_still.py"""
from itertools import permutations

import numpy as np

rng = np.random.default_rng(20261227)
row, col = np.divmod(np.arange(35), 5)
FAR = np.hypot(row[:, None] - row, col[:, None] - col)
WAYS = np.array(list(permutations(range(7))))
PAIRS = 3000

print('1. Numbers 12 and 13, then 13 and 14 (side by side in one row)')
for words, moves in (('13 stands still, 12 slides to 14', (0, 2)), ('12 slides to 13, 13 slides to 14', (1, 1))):
    print(f'   {words}: total distance {sum(moves)}, total of squares {sum(m * m for m in moves)}')

rules = {'least total distance': lambda e: e.sum(1), 'least total of squares': lambda e: (e ** 2).sum(1),
         'greatest total distance': lambda e: -e.sum(1)}
seen = {(n, h): [] for n in rules for h in (False, True)}
repeats, never_longer = [], True
for _ in range(PAIRS):
    a, b = np.sort(rng.choice(35, 7, replace=False)), np.sort(rng.choice(35, 7, replace=False))
    each = FAR[np.ix_(a, b)][np.arange(7), WAYS]
    twice = len(set(a.tolist()) & set(b.tolist()))
    repeats.append(twice)
    held = (each == 0).sum(1) == twice
    never_longer &= bool(each.sum(1)[held].min() <= each.sum(1).min() + 1e-9)
    for name, rule in rules.items():
        cost = rule(each)
        for hold in (False, True):
            c = np.where(held, cost, np.inf) if hold else cost
            d = each[np.flatnonzero(c <= c.min() + 1e-9)[0]]
            seen[name, hold].append((d.mean(), d.max(), (d == 0).sum()))
print(f'2 and 3. {PAIRS} pairs of invented draws: {np.mean(repeats):.2f} repeats a pair; '
      f'{100 * np.mean(np.array(repeats) > 0):.0f} in 100 pairs have one or more')
for (name, hold), rows in seen.items():
    m = np.array(rows)
    print(f'   {name:24s}{"repeats held" if hold else "as it chooses":15s} mean slide {m[:, 0].mean():.2f}, longest '
          f'{m[:, 1].mean():.2f}, repeats that stand still {100 * m[:, 2].sum() / sum(repeats):.0f} in 100')
print('   Holding every repeat still never makes the least total distance longer:', never_longer)
