# Scratch check for the E_58 and E_59 specification (v0.1 section 8; v0.2 section 8 with paired differences): invented
# worlds, floating point, the specified rule (frequency by the whole history within the variant's band; coefficients
# from the variant's span; target at lag 0). NOT the method: floating point, and ties in the TOP seven broken by a tiny
# random jitter. The invented draws are made by Gumbel top-k, i.e. sequential weighted sampling without replacement
# (Plackett-Luce), NOT the product-weight set law: an independently specified planted effect, not self-recovery of the
# method's own law. One forecast (the last draw) per invented world. A fixed seed.
# Run: python -I scratch_invented_worlds.py  (about 2 minutes)
import numpy as np
rng = np.random.default_rng(5859); HALF = 256
def fit(Y, m):
    L = len(Y); lag = np.arange(L, 0, -1); w = np.pi * m / HALF
    X = np.column_stack([np.ones(L), np.cos(w * lag)] + ([] if m == HALF else [np.sin(w * lag)]))
    B = X.T @ Y; theta = np.linalg.solve(X.T @ X, B)
    return (B * theta).sum() - (Y.sum(0) ** 2).sum() / L, theta[1]
def scores(I, window):
    T = len(I); span = T if window is None else window
    step = max(range(-(-4 * HALF // span), HALF + 1), key=lambda m: (fit(I, m)[0], -m))
    return fit(I[-span:], step)[1]
def draws(logw, k):
    idx = np.argpartition(-(logw + rng.gumbel(size=logw.shape)), k, axis=1)[:, :k]
    I = np.zeros(logw.shape); np.put_along_axis(I, idx, 1.0, axis=1); return I
def world(kind, kappa, T=450, n=35, k=7):
    t = np.arange(1, T + 2)[:, None]; om = np.pi * rng.integers(20, 250) / HALF + rng.uniform(-.005, .005)
    phase = rng.uniform(0, 2 * np.pi, (1, n))
    wander = {'fair': 0, 'steady wave': 0, 'slowly wandering wave': 0.10, 'quickly wandering wave': 0.25}[kind]
    logw = kappa * np.cos(om * t + phase + np.cumsum(rng.normal(0, wander, (T + 1, n)), axis=0)) if kind != 'fair' else np.zeros((T + 1, n))
    return draws(logw, k)
for kind, kappa, worlds in (('fair', 0, 800), ('steady wave', 0.35, 600), ('slowly wandering wave', 0.45, 600), ('quickly wandering wave', 0.6, 600)):
    hits = {}
    for _ in range(worlds):
        I = world(kind, kappa)
        for window in (None, 104, 52):
            s = scores(I[:-1], window); top = np.argsort(-s + rng.uniform(0, 1e-12, len(s)))[:7]
            hits.setdefault(window, []).append(I[-1, top].sum())
    h = {w: np.array(v) for w, v in hits.items()}
    print(f'{kind} (swing {kappa}; {worlds} worlds; a fair draw gives exactly 1.400):',
          '; '.join(f"{'all' if w is None else w}: {v.mean():.3f} +/- {v.std(ddof=1) / worlds ** .5:.3f}" for w, v in h.items()))
    for w in (104, 52):
        d = h[w] - h[None]
        print(f'    paired difference W{w} minus all: {d.mean():+.3f} +/- {d.std(ddof=1) / worlds ** .5:.3f}')
