"""Claude's own check of the Mobius memory settings m = 26 and 52 in the three barrels (invented fair draws)."""
import math
import numpy as np
from scratch_smith_turn2 import fair, mobius
rng = np.random.default_rng(1243)
print('barrel n/k/T, m, eta: median barrier B at the end (nominal T / m); median |w - w\'| after a common last m, 2m, 4m')
for n, k, T in ((35, 7, 452), (47, 7, 239), (20, 1, 452)):
    p = k / n
    for m in (26, 52):
        eta = 1 / math.sqrt(m * p * (1 - p))
        Bs, ds = [], {1: [], 2: [], 4: []}
        for _ in range(40):
            a, c = fair(n, k, T, rng), fair(n, k, T, rng)
            W, B, z = mobius(a, eta, 2 * math.pi * p, p)
            Bs.append(np.median(B))
            for mult in ds:
                b = c.copy(); L = min(mult * m, T); b[-L:] = a[-L:]
                ds[mult].append(np.median(np.abs(W[-1] - mobius(b, eta, 2 * math.pi * p, p)[0][-1])))
        print('  %d/%d/%d  m %d  eta %.4f: B %.2f (%.2f); %.3f %.3f %.3f'
              % (n, k, T, m, eta, np.mean(Bs), T / m, *(np.mean(ds[x]) for x in (1, 2, 4))))
