# Scratch calculation for the E_61 specification v0.2 (2 December 2026): the label-ring travelling wave with both
# directions of travel (the reviewer's C61-02), exact in whole numbers; the known answers Q, R, O, T; invented worlds.
# Invented draws only; it reads no file of the project's results. It is not the method's code and decides nothing.
# Run: python -I -B scratch_e61_label_ring_v0_2.py        (about a minute; "worlds" as an argument adds the table)
import os, sys, random, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'a_p_r_i_r_DEV', 'src', 'methods'))
from fractions import Fraction as F
from operator import itemgetter
from _shared.wave_fit_v1 import COSINE as C, lowest_step
R = 512; Q = 128
def position(j, low, n): return (2 * R * (j - low) + n) // (2 * n) % R
def better(new, old):
    """new, old: (power, m, h). Greater power; then the smaller |m|; then the fewer crests; then forward before back."""
    if old is None or new[0] != old[0]: return old is None or new[0] > old[0]
    return (abs(new[1]), new[2], new[1] < 0) < (abs(old[1]), old[2], old[1] < 0)
def route1(draws, low, high, waves):
    """Number by number: each number's time sums once a step, combined with its place; both directions from them."""
    T = len(draws); n = high - low + 1; k = len(draws[0]); lags = {}
    for lag in range(1, T + 1):
        for j in draws[T - lag]: lags.setdefault(j, []).append(lag)
    pick = {j: (itemgetter(*v) if len(v) > 1 else (lambda row, l=v[0]: (row[l],))) for j, v in lags.items()}
    pos = {j: position(j, low, n) for j in range(low, high + 1)}
    best = None
    for m in range(lowest_step(T), 257):
        cos_t = [C[(m * l) % R] for l in range(T + 1)]; sin_t = [C[(m * l - Q) % R] for l in range(T + 1)]
        P = {j: sum(g(cos_t)) for j, g in pick.items()}; S = {j: sum(g(sin_t)) for j, g in pick.items()}
        for h in range(1, waves + 1):
            fr = fi = br = bi = 0
            for j in P:
                c, s = C[(h * pos[j]) % R], C[(h * pos[j] - Q) % R]
                fr += c * P[j] - s * S[j]; fi += c * S[j] + s * P[j]; br += c * P[j] + s * S[j]; bi += s * P[j] - c * S[j]
            for signed, re, im in ((m, fr, fi),) + (((-m, br, bi),) if m != 256 else ()):
                new = (re * re + im * im, signed, h)
                if better(new, best and best[:3]): best = new + (re, im)
    power, m, h, re, im = best
    return (h, m), {j: F(re * C[(h * pos[j]) % R] + im * C[(h * pos[j] - Q) % R], T * k * 10 ** 18) for j in pos}
def route2(draws, low, high, waves):
    """Draw by draw: each draw's sum round the ring, turned by its lag, for every signed step."""
    T = len(draws); n = high - low + 1; k = len(draws[0]); pos = {j: position(j, low, n) for j in range(low, high + 1)}
    steps = list(range(lowest_step(T), 257)) + [-m for m in range(lowest_step(T), 256)]; best = None
    for h in range(1, waves + 1):
        cd = [0] * (T + 1); sd = [0] * (T + 1)
        for lag in range(1, T + 1):
            for j in draws[T - lag]: cd[lag] += C[(h * pos[j]) % R]; sd[lag] += C[(h * pos[j] - Q) % R]
        for m in steps:
            re = im = 0
            for lag in range(1, T + 1):
                ct = C[(m * lag) % R]; st = C[(m * lag - Q) % R]
                re += cd[lag] * ct - sd[lag] * st; im += cd[lag] * st + sd[lag] * ct
            new = (re * re + im * im, m, h)
            if better(new, best and best[:3]): best = new + (re, im)
    power, m, h, re, im = best
    return (h, m), {j: F(re * C[(h * pos[j]) % R] + im * C[(h * pos[j] - Q) % R], T * k * 10 ** 18) for j in pos}
if __name__ == '__main__':
    rnd = random.Random(61)
    for (low, high, k, T) in ((1, 35, 7, 450), (1, 20, 1, 450), (1, 47, 7, 237)):
        d = [rnd.sample(range(low, high + 1), k) for _ in range(T)]
        for waves in (1, 3):
            t = time.time(); a = route1(d, low, high, waves); t1 = time.time() - t
            t = time.time(); b = route2(d, low, high, waves); t2 = time.time() - t
            print(high, k, T, 'crests up to', waves, 'chosen (crests, signed step)', a[0], 'routes agree', a == b, f'{t1:.2f}s {t2:.2f}s')
    fixtures = {'Q (1, 6, 11, 16 in turn)': (1, 6, 11, 16), 'R (1, 16, 11, 6 in turn: the other way)': (1, 16, 11, 6),
                'O (1, 11 in turn: a tie of 1 and 3 crests)': (1, 11), 'T (1, 6 in turn: two crests)': (1, 6)}
    for name, cycle in fixtures.items():
        balls = [[cycle[t % len(cycle)]] for t in range(104)]
        for waves in (1, 3):
            key, s = route1(balls, 1, 20, waves)
            print(name, 'crests up to', waves, key, {j: str(s[j]) for j in (1, 2, 6, 11, 16)}, route2(balls, 1, 20, waves) == (key, s))
    d = [rnd.sample(range(1, 21), 1) for _ in range(150)]; key, s = route1(d, 1, 20, 3)
    key2, s2 = route1([[(x[0] + 4) % 20 + 1] for x in d], 1, 20, 3)
    print('a quarter turn of the labels (5 places of 20) turns the scores:', key == key2 and all(s2[(j + 4) % 20 + 1] == s[j] for j in s))
    if 'worlds' in sys.argv:
        # Invented worlds: weights exp(swing * cos(crests * place - turn * t - phase)); seven drawn by Gumbel top-k (sequential
        # weighted sampling, Plackett-Luce; not the product-weight law); TOP seven with ties broken at random; one forecast a world.
        import numpy as np
        rng = np.random.default_rng(61)
        def world(swing, crests, direction, T=450, n=35, k=7):
            om = direction * (np.pi * rng.integers(20, 236) / 256 + rng.uniform(-.005, .005)); ph = rng.uniform(0, 2 * np.pi)
            t = np.arange(1, T + 2)[:, None]; j = np.arange(n)[None, :]
            lw = swing * np.cos(2 * np.pi * crests * j / n - om * t - ph)
            idx = np.argsort(-(lw + rng.gumbel(size=lw.shape)), axis=1)[:, :k]
            return [[int(x) + 1 for x in row] for row in idx]
        for swing, crests, direction, N in ((0, 1, 1, 300), (0.15, 1, 1, 300), (0.15, 1, -1, 300), (0.25, 1, 1, 300), (0.25, 2, -1, 300)):
            hits = {1: [], 3: []}; right = {1: 0, 3: 0}
            for _ in range(N):
                d = world(swing, crests, direction)
                for waves in (1, 3):
                    (h, m), s = route1(d[:-1], 1, 35, waves)
                    top = sorted(s, key=lambda j: (-s[j], rng.random()))[:7]; hits[waves].append(len(set(top) & set(d[-1])))
                    right[waves] += (m > 0) == (direction > 0) and h == crests
            print('swing', swing, 'crests', crests, 'direction', direction, {w: (round(float(np.mean(v)), 3), round(float(np.std(v, ddof=1) / N ** .5), 3)) for w, v in hits.items()},
                  'crests and direction both right in', right, 'of', N, '(a fair draw gives exactly 1.400)')
