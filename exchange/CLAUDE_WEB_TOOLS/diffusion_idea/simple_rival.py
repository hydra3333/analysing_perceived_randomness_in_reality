"""Does the morph (TRANSPORT) beat a simple count? The same invented worlds as movie_sizing.py, both figures on each.
TOUCH: how many pairs (a box of this frame, a box of the last frame) touch across a side or a corner, or are the
same box. Yardstick: shuffled frame order. No real draw is read. Run: python3 -I -B simple_rival.py
"""
import re
from pathlib import Path
import numpy as np
text = Path(__file__).with_name('movie_sizing.py').read_text(encoding='ascii')
exec(compile(text[:text.index('\nfor name, rows, cols, n, length in BARRELS')], 'movie_sizing.py', 'exec'))
rng = np.random.default_rng(SEED + 1)
WORLDS = 60
for name, rows, cols, n, length in BARRELS:
    dist = distances(rows, cols, n); near = [np.flatnonzero((dist[i] > 0) & (dist[i] < 1.5)) for i in range(n)]
    for q in (0.0, 0.05, 0.1, 0.15):
        a = b = 0
        for _ in range(WORLDS):
            draws = world(n, length, near, q)
            x = np.zeros((length, n)); x[np.arange(length)[:, None], np.array(draws)] = 1
            a += order_p(pair_table(draws, dist)[0], True) <= .05
            b += order_p(x @ (dist < 1.5) @ x.T, False) <= .05
        print(f'{name}, q {q:.2f}: caught at 1 in 20: TRANSPORT {a} of {WORLDS}, TOUCH {b} of {WORLDS}', flush=True)
