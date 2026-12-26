"""Can (b).B1 be drawn from ALL seven circles in one field, instead of group by group? It must give the same blobs on
every real frame; then blobs merge and split by themselves while circles slide between frames. Invented frames only.
Run: python3 -I -B one_field.py"""
import numpy as np
from scipy.ndimage import label
R, K, MARGIN, STEP, PAD, FRAMES = 2 ** .5 / 2, .07, .16, 20, 1, 1500
rng = np.random.default_rng(20261227)
for name, rows, cols, n in (('Powerball 7x5', 7, 5, 35), ('Oz Lotto 7x7', 7, 7, 47)):
    y, x = np.mgrid[0:(rows + 2 * PAD) * STEP, 0:(cols + 2 * PAD) * STEP]
    x, y = (x + .5) / STEP - PAD, (y + .5) / STEP - PAD
    same = 0
    for _ in range(FRAMES):
        s = rng.choice(n, 7, replace=False); r, c = np.divmod(s, cols)
        d = np.hypot(x[..., None] - c - .5, y[..., None] - r - .5) - R
        inside = -K * np.log(np.exp(-d / K).sum(-1)) < MARGIN
        grid = np.zeros((rows + 2, cols + 2), bool); grid[r + 1, c + 1] = True
        by_box = (label(grid, np.ones((3, 3)))[1], label(~grid)[1])
        same += (label(inside)[1], label(~inside)[1]) == by_box
    print(f'{name}: one field gives the same number of blobs and of holes as the rule by box in {same} of {FRAMES} frames')
