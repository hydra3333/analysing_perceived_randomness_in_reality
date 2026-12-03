"""Exploratory comparison for the E_12 specification, section 2.4: the spectral form against a fitted hidden
Markov model, on invented regime worlds. NOT the method's code and not a result of the project.

Needs numpy (floating point; the author's cloud environment). Invented draws only: 35 numbers, seven drawn, 450
draws; two hidden regimes that favour opposite random halves of the numbers. A cell is the mean number of a
method's top seven that were drawn at the next draw (chance 1.4).

    python explore_e12_baum_welch.py <seed> <worlds> [nofit] [first]

The specification's table (section 2.4): seed 31 with 60 worlds for every row; the first row pooled with seeds 32
and 33 (60 worlds each, 'first'). The outputs are kept in outputs_20261203.txt.

The fitted model: two regimes, each number in or out of the draw independently in each regime (the usual
independent-inclusion emission), Baum-Welch passes with one pretend transition in each cell and two pretend draws
at the fair rate for each number; "BW random" keeps the best by likelihood of three random starts (60 passes);
"BW spectral" starts from the leading direction of the spectral form's matrix (80 passes). The forecast is the
filtered regime chances one step ahead times the regimes' fitted rates.
"""
import sys

import numpy as np

seed, worlds = int(sys.argv[1]), int(sys.argv[2])
# 'nofit' as a third word leaves the two fitted columns out (as noughts) and changes no other column: the worlds
# and the tie-breaking draws are the same, so the other columns are exactly those of a full run.
SKIP_FITS = len(sys.argv) > 3 and sys.argv[3] == 'nofit'
rng = np.random.default_rng(seed)
n, k, T = 35, 7, 450


def make_world(stay, delta):
    w = np.ones((2, n))
    order = rng.permutation(n)
    w[0, order[:n // 2]] = 1 + delta
    w[0, order[n // 2:]] = 1 - delta
    w[1] = 2 - w[0]
    z = rng.integers(2)
    x = np.zeros((T + 1, n))
    regime = np.zeros(T + 1, int)
    for t in range(T + 1):
        if rng.random() > stay:
            z = 1 - z
        regime[t] = z
        x[t, np.argsort(-np.log(rng.random(n)) / w[z])[:k]] = 1
    return x, regime, w


def top(score):
    return np.argsort(-(score + 1e-9 * rng.random(n)), kind='stable')[:k]


def spectral(h, window, power):
    y = h - h.mean(0)
    c = np.cumsum(np.vstack([np.zeros(n), y]), 0)
    g = np.array([c[s] - c[s - window] for s in range(window, len(h) - window)])     # positions W + 1 .. T - W
    after = y[window:len(h) - window]
    v = c[len(h)] - c[len(h) - window]
    for _ in range(power):
        v = g.T @ (after @ v) + after.T @ (g @ v)
        v /= np.abs(v).max() + 1e-300
    return v


def baum_welch(x, p, passes):
    count = len(x)
    a = np.array([[.9, .1], [.1, .9]])
    pi = np.array([.5, .5])
    for _ in range(passes):
        logb = x @ np.log(p).T + (1 - x) @ np.log(1 - p).T
        b = np.exp(logb - logb.max(1, keepdims=True))
        al = np.zeros((count, 2))
        c = np.zeros(count)
        f = pi * b[0]
        c[0] = f.sum()
        al[0] = f / c[0]
        for t in range(1, count):
            f = (al[t - 1] @ a) * b[t]
            c[t] = f.sum()
            al[t] = f / c[t]
        be = np.ones((count, 2))
        for t in range(count - 2, -1, -1):
            be[t] = (a @ (b[t + 1] * be[t + 1])) / c[t + 1]
        ga = al * be
        ga /= ga.sum(1, keepdims=True)
        xi = al[:-1, :, None] * a[None] * (b[1:] * be[1:])[:, None, :]
        xi = (xi / xi.sum((1, 2), keepdims=True)).sum(0)
        a = (xi + 1.0) / (xi + 1.0).sum(1, keepdims=True)
        p = (ga.T @ x + 2 * k / n) / (ga.sum(0)[:, None] + 2)
        pi = ga[0]
    return np.log(c).sum() + logb.max(1).sum(), al[-1] @ a @ p


def bw_random(h):
    starts = np.random.default_rng(1)
    fits = [baum_welch(h, np.clip(k / n + .05 * starts.standard_normal((2, n)), .02, .98), 60) for _ in range(3)]
    return max(fits, key=lambda fit: fit[0])[1]


def bw_spectral(h):
    y = h - h.mean(0)
    c = np.cumsum(np.vstack([np.zeros(n), y]), 0)
    g = np.array([c[s] - c[s - 1] for s in range(1, len(h))])
    m = g.T @ y[1:]
    values, vectors = np.linalg.eigh(m + m.T)
    d = vectors[:, np.argmax(np.abs(values))]
    d = d / np.abs(d).max() * .08
    return baum_welch(h, np.clip(np.vstack([k / n + d, k / n - d]), .02, .98), 80)[1]


names = ['E_12 W1', 'E_12 W8', 'BW random', 'BW spectral', 'hot 8', 'frequency', 'knows the regime']
CASES = (('sticky see-saw 0.9, 0.3', .9, .3), ('very sticky 0.97, 0.2', .97, .2),
         ('flip-flop 0.1, 0.3', .1, .3), ('fair', 1, 0))
# 'first' as the last word runs the first world only (used to add worlds to that row: seeds 32 and 33)
for label, stay, delta in (CASES[:1] if sys.argv[-1] == 'first' else CASES):
    total = dict.fromkeys(names, 0.0)
    forecasts = 0
    for _ in range(worlds):
        x, regime, w = make_world(stay, delta)
        for t in np.linspace(250, T, 16).astype(int):
            h, drawn = x[:t], x[t]
            scores = {'E_12 W1': spectral(h, 1, 3), 'E_12 W8': spectral(h, 8, 3),
                      'BW random': np.zeros(n) if SKIP_FITS else bw_random(h),
                      'BW spectral': np.zeros(n) if SKIP_FITS else bw_spectral(h), 'hot 8': h[-8:].sum(0), 'frequency': h.sum(0),
                      'knows the regime': w[regime[t]]}
            for name in names:
                total[name] += drawn[top(scores[name])].sum()
            forecasts += 1
    print(label, forecasts, ' '.join(f'{name}={total[name]:.0f}' for name in names), flush=True)
