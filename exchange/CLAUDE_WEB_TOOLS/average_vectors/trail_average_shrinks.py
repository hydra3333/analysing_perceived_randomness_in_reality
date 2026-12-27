"""Average vectors (the owner's idea, 27 December 2026, 14:44): what happens to the average of ALL a trail's steps, back
to the first draw. INVENTED fair draws only. Run: python3 -I -B trail_average_shrinks.py   (numpy, scipy)

A trail: a number in draw i, its paired companion in draw i-1, that one's companion in draw i-2, and so on. The average
of its steps is (where it is now - where it began) / (the number of steps), because the steps between cancel. So it
must shrink. Counted here: after how many draws every one of the seven projections still lands in the box it started
from, that is, the forecast is just the last draw again. Pairing: least total distance, repeats standing still.
Also: how many of the seven boxes are forecast to change, by how many past steps are averaged."""
import numpy as np
from scipy.optimize import linear_sum_assignment

rng = np.random.default_rng(20261227)
DRAWS, WORLDS = 200, 40
MEMORIES = (1, 2, 3, 5, 10, None)
for name, rows, cols, numbers in (('Powerball 7x5', 7, 5, 35), ('Powerball 3x12', 3, 12, 35), ('Oz Lotto 7x7', 7, 7, 47)):
    row, col = np.divmod(np.arange(numbers), cols)
    spot = np.stack([col, row], 1).astype(float)
    moved = {m: np.zeros(DRAWS) for m in MEMORIES}
    for _ in range(WORLDS):
        now = np.sort(rng.choice(numbers, 7, replace=False))
        trails = [[spot[b]] for b in now]
        for draw in range(1, DRAWS):
            new = np.sort(rng.choice(numbers, 7, replace=False))
            far = np.hypot(*(spot[now][:, None] - spot[new]).transpose(2, 0, 1))
            a, b = linear_sum_assignment(np.where(now[:, None] == new, -1e5, far))
            joined = [None] * 7
            for i, j in zip(a, b):
                joined[j] = trails[i] + [spot[new[j]]]
            trails, now = joined, new
            for m in MEMORIES:
                steps = min(draw, m or draw)
                shift = np.array([(t[-1] - t[-1 - steps]) / steps for t in trails])
                assert m or np.allclose(shift, [np.diff(t, axis=0).mean(0) for t in trails])
                moved[m][draw] += (np.abs(shift).max(1) > .5).sum()
    print(f'{name}: of the 7 numbers, how many are forecast to leave their box (average of {WORLDS} invented histories)')
    print('  steps averaged      at draw 5   10   20   50  200')
    for m in MEMORIES:
        words = 'every step so far' if m is None else f'the last {m}'
        print(f'  {words:20s}' + ''.join(f'{moved[m][d - 1] / WORLDS:8.1f}' for d in (5, 10, 20, 50, 200)))
