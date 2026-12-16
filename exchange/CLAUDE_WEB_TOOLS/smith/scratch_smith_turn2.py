"""Scratch for the Smith chart joint discussion, turn 2 (Claude). Invented draws only; nothing here is a result
of the project. Run:  python scratch_smith_turn2.py
S1 the reviewer's exact toy, recomputed in exact Gaussian rationals (two routes).
S2 how fast a fair history drives the Mobius state to the rim (barrier B = -log(1 - |z|^2)), real barrel sizes.
S3 how much of the past the state still holds: two histories that differ early and agree late.
S4 how much of the Mobius feature is already fixed by: the linear oscillator; the number's last 8 and 12 draws
   (E_41's contexts); its age and previous gap; an E_040-style own clock.
S5 the response readout (A5) against the in-phase readout Re w: rank agreement within a draw.
"""
import math
from fractions import Fraction as F

import numpy as np

# ---------------------------------------------------------------- S1
class G:
    """A Gaussian rational x + i y."""
    def __init__(s, x, y=0): s.x, s.y = F(x), F(y)
    def __add__(s, o): return G(s.x + o.x, s.y + o.y)
    def __mul__(s, o): return G(s.x * o.x - s.y * o.y, s.x * o.y + s.y * o.x)
    def __truediv__(s, o):
        d = o.x * o.x + o.y * o.y
        return G((s.x * o.x + s.y * o.y) / d, (s.y * o.x - s.x * o.y) / d)
    def __eq__(s, o): return s.x == o.x and s.y == o.y
    def norm2(s): return s.x * s.x + s.y * s.y

I, ONE, ZERO = G(0, 1), G(1), G(0)

def toy(history):
    boosts = [G(F(2, 5)) if x else G(F(-1, 10)) for x in history]
    z, lin = ZERO, ZERO
    P = [[ONE, ZERO], [ZERO, ONE]]
    for a in boosts:
        w = I * z
        z = (w + a) / (ONE + a * w)
        lin = I * lin + a
        M = [[I, a], [a * I, ONE]]
        P = [[M[r][0] * P[0][c] + M[r][1] * P[1][c] for c in range(2)] for r in range(2)]
    return z, lin, P[0][1] / P[1][1]

print('S1 the exact toy (n 5, k 1, theta pi/2, boosts 2/5 and -1/10)')
for name, h in (('A', [1, 0, 0, 0, 0, 1, 0, 0]), ('B', [0, 1, 0, 0, 1, 0, 0, 0])):
    z, lin, zm = toy(h)
    print('  %s z = (%s) + (%s) i   |z|^2 = %s   linear = %s + %s i   matrix route equal: %s'
          % (name, z.x, z.y, z.norm2(), lin.x, lin.y, z == zm))

# ---------------------------------------------------------------- helpers
def fair(n, k, T, rng):
    x = np.zeros((T, n))
    for t in range(T):
        x[t, rng.choice(n, k, replace=False)] = 1.0
    return x

def mobius(x, eta, theta, k_over_n):
    """States before each draw (w = R z, the state as the next draw meets it) and the barrier, stably."""
    T, n = x.shape
    R = complex(math.cos(theta), math.sin(theta))
    a1, a0 = math.tanh(eta * (1 - k_over_n)), math.tanh(-eta * k_over_n)
    z = np.zeros(n, complex)
    B = np.zeros(n)
    W = np.zeros((T + 1, n), complex)
    for t in range(T):
        w = R * z
        W[t] = w
        a = np.where(x[t] > 0, a1, a0)
        den = 1 + a * w
        B += -np.log1p(-a * a) + np.log(np.abs(den) ** 2)
        z = (w + a) / den
    W[T] = R * z
    return W, B, z

BARRELS = (('Powerball main', 35, 7, 450), ('Oz Lotto main', 47, 7, 240), ('Powerball ball', 20, 1, 450))
ETAS = (0.05, 0.1, 0.2, 0.3, 0.5, 1.0)

print()
print('S2 the barrier B = -log(1 - |z|^2) after a fair history (median over numbers, 20 histories);')
print('   "rim" = share of states a plain double holds within 1e-12 of |z| = 1; theta = one turn a mean wait (2 pi k/n)')
rng = np.random.default_rng(20261216)
for name, n, k, T in BARRELS:
    for eta in ETAS:
        Bs, rim = [], []
        for _ in range(20):
            x = fair(n, k, T, rng)
            W, B, z = mobius(x, eta, 2 * math.pi * k / n, k / n)
            Bs.append(np.median(B)); rim.append(np.mean(1 - np.abs(z) < 1e-12))
        print('  %-15s T %3d eta %.2f   B %7.2f   per draw %.4f   eta^2 p(1-p) %.4f   rim %.2f'
              % (name, T, eta, np.mean(Bs), np.mean(Bs) / T, eta * eta * (k / n) * (1 - k / n), np.mean(rim)))

print()
print('S3 forgetting: two fair histories of 450 draws (35, 7), independent for the first 450 - L draws and')
print('   identical for the last L; the median distance |w - w\'| between the two states of the same number')
for eta in (0.1, 0.2, 0.3, 0.5, 1.0):
    row = []
    for L in (0, 5, 10, 20, 40, 80, 160):
        ds = []
        for _ in range(10):
            a, b = fair(35, 7, 450, rng), fair(35, 7, 450, rng)
            if L:
                b[-L:] = a[-L:]
            wa = mobius(a, eta, 2 * math.pi / 5, 0.2)[0][-1]
            wb = mobius(b, eta, 2 * math.pi / 5, 0.2)[0][-1]
            ds.append(np.median(np.abs(wa - wb)))
        row.append('%5.3f' % np.mean(ds))
    print('  eta %.2f   L = 0, 5, 10, 20, 40, 80, 160:  %s' % (eta, '  '.join(row)))

# ---------------------------------------------------------------- S4
def r2(y, X):
    X = np.column_stack([np.ones(len(y)), X])
    beta = np.linalg.lstsq(X, y, rcond=None)[0]
    res = y - X @ beta
    return 1 - res.var() / y.var()

def r2_groups(y, key):
    """Share of variance fixed by a discrete key (group means), with a correction for the number of groups."""
    order = np.argsort(key, kind='stable')
    ks, ys = key[order], y[order]
    cuts = np.flatnonzero(np.diff(ks)) + 1
    starts = np.concatenate([[0], cuts]); ends = np.concatenate([cuts, [len(ys)]])
    sse = 0.0
    for s, e in zip(starts, ends):
        seg = ys[s:e]
        sse += ((seg - seg.mean()) ** 2).sum()
    groups = len(starts)
    return 1 - (sse / max(1, len(ys) - groups)) / y.var(ddof=1), groups

def references(x, theta, k_over_n):
    T, n = x.shape
    R = complex(math.cos(theta), math.sin(theta))
    lin = np.zeros(n, complex); LIN = np.zeros((T + 1, n), complex)
    age = np.full(n, 0); prev = np.full(n, 0); AGE = np.zeros((T + 1, n), int); PREV = np.zeros((T + 1, n), int)
    word = np.zeros(n, np.int64); WORD = np.zeros((T + 1, n), np.int64)
    clocks = [np.zeros(n) for _ in range(3)]; CL = [np.zeros((T + 1, n)) for _ in range(3)]
    rates = [k_over_n * f for f in (2.0, 1.0, 0.5)]          # periods 1/2, 1, 2 mean waits
    for t in range(T + 1):
        LIN[t] = R * lin; AGE[t] = age; PREV[t] = prev; WORD[t] = word
        for c in range(3):
            CL[c][t] = clocks[c]
        if t == T:
            break
        d = x[t] - k_over_n
        lin = R * lin + d
        drawn = x[t] > 0
        prev = np.where(drawn, age, prev); age = np.where(drawn, 0, age + 1)
        word = ((word << 1) | drawn.astype(np.int64)) & 0xFFF
        for c in range(3):
            ph = (clocks[c] + rates[c]) % 1.0
            signed = np.where(ph > 0.5, ph - 1.0, ph)          # the shorter way round to the top
            clocks[c] = np.where(drawn, (signed / 2) % 1.0, ph)   # a drawn clock keeps half its distance
    return LIN, AGE, PREV, WORD, CL

def centre(a):
    return a - a.mean(axis=1, keepdims=True)

print()
print('S4 how much of the Mobius feature (in-phase x = Re w, quadrature y = Im w, each less the barrel mean) is')
print('   already fixed by other things; Powerball main (35, 7), 30 fair histories of 450, targets 105 to 450')
for tname, theta in (('one turn a mean wait', 2 * math.pi / 5), ('quarter turn a draw', math.pi / 2)):
    print('  theta: ' + tname)
    print('    eta    |w| med   linear   last 8   last 12   age+prev gap   own clocks   all together   (x ; y)')
    for eta in ETAS:
        cols = {key: [] for key in ('x', 'y', 'lr', 'li', 'w8', 'w12', 'ag', 'cl', 'mod')}
        r3 = np.random.default_rng(7)
        for _ in range(30):
            x = fair(35, 7, 450, r3)
            W, B, z = mobius(x, eta, theta, 0.2)
            LIN, AGE, PREV, WORD, CL = references(x, theta, 0.2)
            s = slice(104, 450)
            cols['x'].append(centre(W.real)[s].ravel()); cols['y'].append(centre(W.imag)[s].ravel())
            cols['lr'].append(centre(LIN.real)[s].ravel()); cols['li'].append(centre(LIN.imag)[s].ravel())
            cols['w8'].append((WORD[s] & 0xFF).ravel()); cols['w12'].append(WORD[s].ravel())
            cols['ag'].append((np.minimum(AGE[s], 25) * 26 + np.minimum(PREV[s], 25)).ravel())
            cl = [f(2 * math.pi * CL[c][s]).ravel() for c in range(3) for f in (np.cos, np.sin)]
            cols['cl'].append(np.column_stack(cl)); cols['mod'].append(np.abs(W[s]).ravel())
        c = {key: np.concatenate(v) for key, v in cols.items()}
        lin = np.column_stack([c['lr'], c['li']])
        out = []
        for target in ('x', 'y'):
            y = c[target]
            a = r2(y, lin)
            b8 = r2_groups(y, c['w8'])[0]; b12 = r2_groups(y, c['w12'])[0]
            g = r2_groups(y, c['ag'])[0]
            cl = r2(y, c['cl'])
            # all together: linear + clocks + group means of the last 12 draws (as a fitted column)
            order = np.argsort(c['w12'], kind='stable'); gm = np.zeros(len(y))
            ks = c['w12'][order]; cuts = np.flatnonzero(np.diff(ks)) + 1
            for s0, e0 in zip(np.concatenate([[0], cuts]), np.concatenate([cuts, [len(y)]])):
                gm[order[s0:e0]] = y[order[s0:e0]].mean()
            allr = r2(y, np.column_stack([lin, c['cl'], gm]))
            out.append((a, b8, b12, g, cl, allr))
        print('    %.2f   %.3f    %s' % (eta, np.median(c['mod']), '   '.join(
            '%.2f;%.2f' % (out[0][i], out[1][i]) for i in range(6))))

# ---------------------------------------------------------------- S5
def ranks(v):
    r = np.empty(len(v)); r[np.argsort(v, kind='stable')] = np.arange(len(v)); return r

print()
print('S5 the response readout h = log(|1 + a1 w|^2 / |1 + a0 w|^2) against the in-phase readout Re w:')
print('   mean rank correlation within a draw (35, 7; 10 histories; targets 105 to 450)')
for eta in ETAS:
    a1, a0 = math.tanh(eta * 0.8), math.tanh(-eta * 0.2)
    cs = []
    r5 = np.random.default_rng(11)
    for _ in range(10):
        W = mobius(fair(35, 7, 450, r5), eta, 2 * math.pi / 5, 0.2)[0]
        for t in range(104, 450):
            w = W[t]
            h = np.log(np.abs(1 + a1 * w) ** 2 / np.abs(1 + a0 * w) ** 2)
            cs.append(np.corrcoef(ranks(h), ranks(w.real))[0, 1])
    print('  eta %.2f   mean %.4f   lowest %.4f' % (eta, np.mean(cs), np.min(cs)))

# ---------------------------------------------------------------- S6
def damped(x, theta, rho, k_over_n):
    T, n = x.shape
    R = complex(math.cos(theta), math.sin(theta))
    lin = np.zeros(n, complex); OUT = np.zeros((T + 1, n), complex)
    for t in range(T):
        OUT[t] = R * lin
        lin = rho * R * lin + (x[t] - k_over_n)
    OUT[T] = R * lin
    return OUT

print()
print('S6 the matched FADING linear reference: l -> rho R l + d, memory m = 1 / (1 - rho) draws; the best m of')
print('   10, 20, 40, 80, 160, 320, none; share of the Mobius feature it fixes, alone and with its cubic terms')
print('   (35, 7; theta one turn a mean wait; 30 fair histories of 450; targets 105 to 450)   (x ; y)')
for eta in ETAS:
    r6 = np.random.default_rng(7)
    hs = [fair(35, 7, 450, r6) for _ in range(30)]
    s = slice(104, 450)
    Ws = [mobius(x, eta, 2 * math.pi / 5, 0.2)[0] for x in hs]
    X = np.concatenate([centre(W.real)[s].ravel() for W in Ws])
    Y = np.concatenate([centre(W.imag)[s].ravel() for W in Ws])
    best = None
    for m in (10, 20, 40, 80, 160, 320, 0):
        rho = 1.0 if m == 0 else 1 - 1 / m
        Ls = [damped(x, 2 * math.pi / 5, rho, 0.2) for x in hs]
        lr = np.concatenate([centre(L.real)[s].ravel() for L in Ls])
        li = np.concatenate([centre(L.imag)[s].ravel() for L in Ls])
        raw = np.concatenate([L[s].ravel() for L in Ls])
        m2 = np.abs(raw) ** 2
        lin = np.column_stack([lr, li])
        cub = np.column_stack([lr, li, raw.real * m2, raw.imag * m2, raw.real * m2 * m2, raw.imag * m2 * m2])
        res = (r2(X, lin), r2(Y, lin), r2(X, cub), r2(Y, cub))
        if best is None or res[0] > best[1][0]:
            best = (m, res)
    print('  eta %.2f   best memory %4s   linear %.2f;%.2f   with cubic and fifth-order terms %.2f;%.2f'
          % (eta, best[0] or 'none', best[1][0], best[1][1], best[1][2], best[1][3]))

# ---------------------------------------------------------------- S7
print()
print('S7 everything at once: the best fading linear oscillator with its cubic and fifth-order terms, the three')
print('   own clocks and the group means of the last 12 own draws; the share of the Mobius feature left over')
print('   (35, 7; theta one turn a mean wait; 30 fair histories of 450; targets 105 to 450)   (x ; y)')
BEST = {0.05: 0, 0.1: 320, 0.2: 160, 0.3: 80, 0.5: 20, 1.0: 10}
for eta in ETAS:
    r7 = np.random.default_rng(7)
    hs = [fair(35, 7, 450, r7) for _ in range(30)]
    s = slice(104, 450)
    theta = 2 * math.pi / 5
    Ws = [mobius(x, eta, theta, 0.2)[0] for x in hs]
    rho = 1.0 if BEST[eta] == 0 else 1 - 1 / BEST[eta]
    Ls = [damped(x, theta, rho, 0.2) for x in hs]
    refs = [references(x, theta, 0.2) for x in hs]
    lr = np.concatenate([centre(L.real)[s].ravel() for L in Ls])
    li = np.concatenate([centre(L.imag)[s].ravel() for L in Ls])
    raw = np.concatenate([L[s].ravel() for L in Ls]); m2 = np.abs(raw) ** 2
    cl = np.column_stack([np.concatenate([f(2 * math.pi * r[4][c][s]).ravel() for r in refs])
                          for c in range(3) for f in (np.cos, np.sin)])
    w12 = np.concatenate([r[3][s].ravel() for r in refs])
    left = []
    for part in ('real', 'imag'):
        y = np.concatenate([centre(getattr(W, part))[s].ravel() for W in Ws])
        order = np.argsort(w12, kind='stable'); gm = np.zeros(len(y))
        ks = w12[order]; cuts = np.flatnonzero(np.diff(ks)) + 1
        for s0, e0 in zip(np.concatenate([[0], cuts]), np.concatenate([cuts, [len(y)]])):
            gm[order[s0:e0]] = y[order[s0:e0]].mean()
        X = np.column_stack([lr, li, raw.real * m2, raw.imag * m2, raw.real * m2 * m2, raw.imag * m2 * m2, cl, gm])
        left.append(1 - r2(y, X))
    print('  eta %.2f   left over %.2f;%.2f' % (eta, left[0], left[1]))
