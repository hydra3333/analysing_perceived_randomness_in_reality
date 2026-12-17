"""Scratch for the E_77 specification (Mobius memory; idea 5 of the R-040 programme, RAT-183).

INVENTED DRAWS ONLY: no real draw is read; nothing here is project code or a result of the project.
Barrel sizes are the games' (35 and 7, 20 and 1, 47 and 7); history lengths (452, 452, 239) are round choices.

    python scratch_e77_mobius.py                 every section (a few minutes)
    python scratch_e77_mobius.py answers routes  the named sections only

Route 1 (proposed for `compute`): the scalar recurrence, plain Python complex numbers, math.fsum over the numbers.
Route 2 (proposed for `verify`): numpy; Mobius by the ordered, rescaled 2 by 2 matrix product; the linear control
by the closed form (a convolution with the kernel (rho R)^lag); its own fit by numpy.linalg.solve.
Exact route (tests only): Gaussian rationals, for settings whose rotation and boosts are rational.
"""
import itertools
import math
import sys
import time
from fractions import Fraction

import numpy as np

BARRELS = {'PB main': (35, 7, 452), 'PB ball': (20, 1, 452), 'Oz main': (47, 7, 239)}
VARIANTS = (('Mobius 26', 'M', 26), ('Mobius 52', 'M', 52), ('linear 52', 'L', 52))
TRACE_FLOOR, SHAPE_FLOOR = 1e-12, 1e-9          # E_040's ratified rule for a 2 by 2 V
REL, ABS = 1e-9, 1e-12


class MethodFailed(Exception):
    pass


def setting(n, k, kind, m):
    """(rotation, boost if drawn, boost if not, rho) for a variant in a barrel."""
    p = k / n
    theta = 2 * math.pi * p
    rotation = complex(math.cos(theta), math.sin(theta))
    if kind == 'M':
        eta = 1 / math.sqrt(m * p * (1 - p))
        return rotation, math.tanh(eta * (1 - p)), math.tanh(-eta * p), None
    return rotation, 1 - p, -p, 1 - 1 / m


def usable(trace, det):
    return trace > TRACE_FLOOR and det > SHAPE_FLOOR * (trace / 2) * (trace / 2)


# ------------------------------------------------------------------------------------------------ route 1
def route1(draws, n, k, kind, values, keep=None):
    """Scores for the next target. values = (rotation, drawn, missed, rho). keep: a dict to receive the working."""
    rotation, drawn_value, missed_value, rho = values
    c = k * (n - k) / (n * (n - 1))
    state = [0j] * n
    gx = gy = vxx = vxy = vyy = 0.0
    fx = fy = None
    largest = 0.0
    for t in range(len(draws) + 1):                       # t draws taken in; this origin forecasts draws[t]
        w = [rotation * z for z in state]
        mx = math.fsum(v.real for v in w) / n
        my = math.fsum(v.imag for v in w) / n
        fx = [v.real - mx for v in w]
        fy = [v.imag - my for v in w]
        if t == len(draws):
            break
        gx += math.fsum(fx[j] for j in draws[t])
        gy += math.fsum(fy[j] for j in draws[t])
        vxx += math.fsum(x * x for x in fx)
        vxy += math.fsum(x * y for x, y in zip(fx, fy))
        vyy += math.fsum(y * y for y in fy)
        hit = set(draws[t])
        if kind == 'M':
            boosts = [drawn_value if j in hit else missed_value for j in range(n)]
            state = [(v + a) / (1 + a * v) for a, v in zip(boosts, w)]
            largest = max(largest, max(abs(z) for z in state))
        else:
            state = [rho * v + (drawn_value if j in hit else missed_value) for j, v in enumerate(w)]
    vxx, vxy, vyy = c * vxx, c * vxy, c * vyy
    trace, det = vxx + vyy, vxx * vyy - vxy * vxy
    if keep is not None:
        keep.update(G=(gx, gy), V=(vxx, vxy, vyy), shape=det / (trace / 2) ** 2 if trace > 0 else 0.0,
                    largest=largest, target=list(zip(fx, fy)))
    if not all(map(math.isfinite, (gx, gy, vxx, vxy, vyy))):
        raise MethodFailed('not finite')
    if not usable(trace, det):
        raise MethodFailed('V cannot be inverted')
    bx = (vyy * gx - vxy * gy) / det
    by = (vxx * gy - vxy * gx) / det
    if keep is not None:
        keep['beta'] = (bx, by)
    return [bx * x + by * y + 0.0 for x, y in zip(fx, fy)]


# ------------------------------------------------------------------------------------------------ route 2
def readouts2(draws, n, k, kind, values):
    """Every origin's readout w (T + 1 rows), by route 2's algebra, and the 0/1 table of the draws."""
    rotation, drawn_value, missed_value, rho = values
    T = len(draws)
    X = np.zeros((T, n))
    for t, d in enumerate(draws):
        X[t, d] = 1.0
    W = np.zeros((T + 1, n), complex)
    if kind == 'M':
        p00 = np.ones(n, complex)
        p01 = np.zeros(n, complex)
        p10 = np.zeros(n, complex)
        p11 = np.ones(n, complex)
        for t in range(T + 1):
            W[t] = rotation * (p01 / p11)                 # z = P applied to the centre
            if t == T:
                break
            a = np.where(X[t] > 0, drawn_value, missed_value)
            n00, n01 = rotation * p00 + a * p10, rotation * p01 + a * p11        # P <- [[R, a], [a R, 1]] P
            n10, n11 = a * rotation * p00 + p10, a * rotation * p01 + p11
            scale = np.abs(n11)
            p00, p01, p10, p11 = n00 / scale, n01 / scale, n10 / scale, n11 / scale
    else:
        kernel = (rho * rotation) ** np.arange(T)
        D = np.where(X > 0, drawn_value, missed_value)
        for j in range(n):
            W[1:, j] = rotation * np.convolve(D[:, j], kernel)[:T]
    return W, X


def route2(draws, n, k, kind, values, keep=None):
    W, X = readouts2(draws, n, k, kind, values)
    T = len(draws)
    c = k * (n - k) / (n * (n - 1))
    F = np.stack([W.real - W.real.mean(axis=1, keepdims=True), W.imag - W.imag.mean(axis=1, keepdims=True)], axis=2)
    G = np.einsum('tj,tja->a', X, F[:T])
    V = c * np.einsum('tja,tjb->ab', F[:T], F[:T])
    if keep is not None:
        keep.update(G=G, V=V, W=W)
    if not (np.isfinite(G).all() and np.isfinite(V).all()):
        raise MethodFailed('route 2: not finite')
    trace, det = float(np.trace(V)), float(np.linalg.det(V))
    if not usable(trace, det):
        raise MethodFailed('route 2: V cannot be inverted')
    beta = np.linalg.solve(V, G)
    return [float(v) + 0.0 for v in F[T] @ beta]


def agree(a, b):
    return max(abs(x - y) / max(REL * max(abs(x), abs(y)), ABS) for x, y in zip(a, b))


# ------------------------------------------------------------------------------------------------ exact route
class Gauss:
    """A Gaussian rational x + i y."""
    def __init__(self, x, y=0):
        self.x, self.y = Fraction(x), Fraction(y)

    def __add__(self, o):
        return Gauss(self.x + o.x, self.y + o.y)

    def __mul__(self, o):
        return Gauss(self.x * o.x - self.y * o.y, self.x * o.y + self.y * o.x)

    def __truediv__(self, o):
        d = o.x * o.x + o.y * o.y
        return Gauss((self.x * o.x + self.y * o.y) / d, (self.y * o.x - self.x * o.y) / d)


def exact(draws, n, k, kind, rotation, drawn_value, missed_value, rho=None):
    """The whole forecast in exact arithmetic: (states' readouts at the target, G, V, beta, scores)."""
    c = Fraction(k * (n - k), n * (n - 1))
    one = Gauss(1)
    state = [Gauss(0)] * n
    gx = gy = vxx = vxy = vyy = Fraction(0)
    for t in range(len(draws) + 1):
        w = [rotation * z for z in state]
        mx, my = sum(v.x for v in w) / n, sum(v.y for v in w) / n
        fx, fy = [v.x - mx for v in w], [v.y - my for v in w]
        if t == len(draws):
            break
        gx += sum(fx[j] for j in draws[t])
        gy += sum(fy[j] for j in draws[t])
        vxx += sum(x * x for x in fx)
        vxy += sum(x * y for x, y in zip(fx, fy))
        vyy += sum(y * y for y in fy)
        hit = set(draws[t])
        if kind == 'M':
            state = [(v + Gauss(drawn_value if j in hit else missed_value))
                     / (one + Gauss(drawn_value if j in hit else missed_value) * v) for j, v in enumerate(w)]
        else:
            state = [Gauss(rho) * v + Gauss(drawn_value if j in hit else missed_value) for j, v in enumerate(w)]
    vxx, vxy, vyy = c * vxx, c * vxy, c * vyy
    det = vxx * vyy - vxy * vxy
    bx, by = (vyy * gx - vxy * gy) / det, (vxx * gy - vxy * gx) / det
    return w, (gx, gy), (vxx, vxy, vyy), (bx, by), [bx * x + by * y for x, y in zip(fx, fy)]


# ------------------------------------------------------------------------------------------------ fast floats
def fair(rng, n, k, T):
    return [sorted(rng.choice(n, size=k, replace=False).tolist()) for _ in range(T)]


def features(draws, n, k, kind, values):
    """Centred features at every origin (T + 1, n, 2) and the 0/1 table, by a vectorised scalar recurrence."""
    rotation, drawn_value, missed_value, rho = values
    T = len(draws)
    X = np.zeros((T, n))
    for t, d in enumerate(draws):
        X[t, d] = 1.0
    z = np.zeros(n, complex)
    W = np.zeros((T + 1, n), complex)
    for t in range(T + 1):
        W[t] = rotation * z
        if t == T:
            break
        a = np.where(X[t] > 0, drawn_value, missed_value)
        z = (W[t] + a) / (1 + a * W[t]) if kind == 'M' else rho * W[t] + a
    F = np.stack([W.real - W.real.mean(axis=1, keepdims=True), W.imag - W.imag.mean(axis=1, keepdims=True)], axis=2)
    return F, X


def walk(draws, n, k, kind, values, rng, first=104):
    """(top hits a draw, worst hits a draw, Q = G' V^-1 G at the end) over one history."""
    F, X = features(draws, n, k, kind, values)
    T = len(draws)
    c = k * (n - k) / (n * (n - 1))
    gains = np.einsum('tj,tja->ta', X, F[:T])
    outer = c * np.einsum('tja,tjb->tab', F[:T], F[:T])
    G = np.concatenate([np.zeros((1, 2)), np.cumsum(gains, axis=0)])
    V = np.concatenate([np.zeros((1, 2, 2)), np.cumsum(outer, axis=0)])
    top = worst = scored = 0
    for t in range(first, T):
        trace, det = np.trace(V[t]), np.linalg.det(V[t])
        if not usable(trace, det):
            continue
        key = F[t] @ np.linalg.solve(V[t], G[t])
        order = np.lexsort((rng.random(n), -key))
        top += X[t][order[:k]].sum()
        worst += X[t][order[-k:]].sum()
        scored += 1
    q = float(G[T] @ np.linalg.solve(V[T], G[T]))
    return top / max(scored, 1), worst / max(scored, 1), q


def esp_suffix(w, k):
    n = len(w)
    S = np.zeros((n + 1, k + 1))
    S[:, 0] = 1.0
    for i in range(n - 1, -1, -1):
        S[i, 1:] = S[i + 1, 1:] + w[i] * S[i + 1, :-1]
    return S


def law_draw(rng, w, k):
    """One set drawn EXACTLY from P(S) proportional to the product of its members' weights (conditional inclusion)."""
    S = esp_suffix(w, k)
    out, left = [], k
    for i in range(len(w)):
        if left == 0:
            break
        if rng.random() < w[i] * S[i + 1, left - 1] / S[i, left]:
            out.append(i)
            left -= 1
    return out


def planted(rng, n, k, T, world, strength):
    """A history in which every draw comes exactly from a product-weight law fixed by the earlier draws."""
    p = k / n
    hot = np.zeros(n)
    hot[rng.permutation(n)[:max(n // 5, 1)]] = 1.0
    kind, m = {'Mobius 26': ('M', 26), 'Mobius 52': ('M', 52), 'linear 52': ('L', 52)}.get(world[4:], (None, None))
    values = setting(n, k, kind, m) if kind else None
    z = np.zeros(n, complex)
    last = None
    draws = []
    for _ in range(T):
        if world == 'fair':
            f = np.zeros(n)
        elif world == 'hot numbers, fixed':
            f = hot
        elif world in ('repeat the last draw', 'avoid the last draw'):
            f = np.zeros(n) if last is None else np.where(np.isin(np.arange(n), last), 1 - p, -p)
            f = f if world.startswith('repeat') else -f
        else:                                              # 'own Mobius 26' ...: the in-phase readout, fixed strength
            w = values[0] * z
            f = w.real - w.real.mean()
        d = law_draw(rng, np.exp(strength * f), k)
        draws.append(d)
        last = d
        if kind:
            a = np.where(np.isin(np.arange(n), d), values[1], values[2])
            w = values[0] * z
            z = (w + a) / (1 + a * w) if kind == 'M' else values[3] * w + a
    return draws


# ------------------------------------------------------------------------------------------------ sections
def show(v):
    return '(' + ', '.join(str(x) for x in v) + ')'


def run_answers():
    print('KNOWN ANSWERS (exact Gaussian rationals; the floating routes against them)')
    quarter = Gauss(0, 1)
    for name, history in (('A', [1, 0, 0, 0, 0, 1, 0, 0]), ('B', [0, 1, 0, 0, 1, 0, 0, 0])):
        z = Gauss(0)
        for drawn in history:
            a = Gauss(Fraction(2, 5) if drawn else Fraction(-1, 10))
            v = quarter * z
            z = (v + a) / (Gauss(1) + a * v)
        print('  the reviewer\'s toy %s (quarter turn, boosts 2/5 and -1/10): z = (%s) + (%s) i' % (name, z.x, z.y))
    short = [[0, 1], [1, 2], [2, 3]]
    long = [[0, 1], [1, 2], [2, 3], [0, 4], [1, 3], [0, 2], [3, 4], [1, 4]]
    cases = (('Mobius, quarter turn, boosts 1/2 and -1/4', 'M', (Fraction(1, 2), Fraction(-1, 4), None)),
             ('linear, quarter turn, d = 3/5 and -2/5, rho 3/4', 'L',
              (Fraction(3, 5), Fraction(-2, 5), Fraction(3, 4))))
    for hname, hist in (('C three earlier draws', short), ('D eight earlier draws', long)):
        print('  %s (n 5, k 2): %s' % (hname, hist))
        for label, kind, (dv, mv, rho) in cases:
            w, G, V, beta, scores = exact(hist, 5, 2, kind, quarter, dv, mv, rho)
            values = (1j, float(dv), float(mv), None if rho is None else float(rho))
            s1 = route1(hist, 5, 2, kind, values)
            s2 = route2(hist, 5, 2, kind, values)
            print('    %s' % label)
            if max(len(str(v)) for v in scores) < 60:
                print('      readout at the target = %s' % ', '.join('(%s) + (%s) i' % (v.x, v.y) for v in w))
                print('      G = %s;  V (xx, xy, yy) = %s' % (show(G), show(V)))
                print('      beta = %s' % show(beta))
                print('      scores = %s' % show(scores))
            print('      scores, the exact values rounded: %s' % ', '.join(repr(float(v)) for v in scores))
            print('      beta, rounded: %s' % ', '.join(repr(float(v)) for v in beta))
            print('      route 1 within %.1e, route 2 within %.1e of the exact scores'
                  % (max(abs(a - float(b)) for a, b in zip(s1, scores)),
                     max(abs(a - float(b)) for a, b in zip(s2, scores))))


def run_limits():
    print('LIMITS AND IDENTITIES (route 1 unless said)')
    rng = np.random.default_rng(77)
    n, k = 35, 7
    p = k / n
    draws = fair(rng, n, k, 60)
    rotation, a1, a0, _ = setting(n, k, 'M', 26)
    eta = 1 / math.sqrt(26 * p * (1 - p))
    # no rotation: atanh z = eta * sum of d
    z = [0j] * n
    total = [0.0] * n
    worst = 0.0
    for d in draws:
        hit = set(d)
        z = [(v + (a1 if j in hit else a0)) / (1 + (a1 if j in hit else a0) * v) for j, v in enumerate(z)]
        total = [s + ((1 - p) if j in hit else -p) for j, s in enumerate(total)]
        worst = max(worst, max(abs(v - math.tanh(eta * s)) for v, s in zip(z, total)))
    print('  no rotation: z = tanh(eta * sum of d) at every draw, largest difference %.1e' % worst)
    # the disk identity
    z = [0j] * n
    worst = 0.0
    for d in draws:
        hit = set(d)
        new = []
        for j, v in enumerate(z):
            a = a1 if j in hit else a0
            w = rotation * v
            nz = (w + a) / (1 + a * w)
            worst = max(worst, abs((1 - abs(nz) ** 2) - (1 - a * a) * (1 - abs(w) ** 2) / abs(1 + a * w) ** 2))
            new.append(nz)
        z = new
    print('  the disk identity 1 - |z\'|^2 = (1 - a^2)(1 - |w|^2) / |1 + a w|^2: largest difference %.1e' % worst)
    # the sense of rotation: conjugate states, the same scores
    draws = fair(rng, n, k, 120)
    for name, kind, m in VARIANTS:
        values = setting(n, k, kind, m)
        k1, k2 = {}, {}
        s1 = route1(draws, n, k, kind, values, keep=k1)
        s2 = route1(draws, n, k, kind, (values[0].conjugate(),) + values[1:], keep=k2)
        flipped = all(abs(a[0] - b[0]) < 1e-12 and abs(a[1] + b[1]) < 1e-12 for a, b in zip(k1['target'], k2['target']))
        print('  %-9s rotation the other way: the readouts are conjugated %s; beta (%.6f, %.6f) against (%.6f, %.6f); '
              'scores differ by at most %.1e'
              % (name, flipped, *k1['beta'], *k2['beta'], max(abs(a - b) for a, b in zip(s1, s2))))
    # weak strength: the Mobius state over eta against the unfaded linear state
    for m in (26, 52, 5200, 520000):
        vm = setting(n, k, 'M', m)
        e = 1 / math.sqrt(m * p * (1 - p))
        Fm, _ = features(draws, n, k, 'M', vm)
        Fl, _ = features(draws, n, k, 'L', (vm[0], 1 - p, -p, 1.0))
        print('  weak limit, m %6d (eta %.4f): largest |w / eta - unfaded linear readout| over 120 draws %.2e '
              '(readout up to %.1f)'
              % (m, e, np.abs(Fm / e - Fl).max(), np.abs(Fl).max()))
    # renaming
    order = rng.permutation(n).tolist()
    renamed = [sorted(order[j] for j in d) for d in draws]
    for name, kind, m in VARIANTS:
        values = setting(n, k, kind, m)
        a, b = route1(draws, n, k, kind, values), route1(renamed, n, k, kind, values)
        print('  %-9s renaming the numbers renames the scores, to the bit: %s'
              % (name, all(a[j] == b[order[j]] for j in range(n))))


def run_routes():
    print('THE TWO ROUTES (tolerance max(1e-9 relative, 1e-12); the figure is the worst difference as a share of it)')
    rng = np.random.default_rng(7700)
    for bname, (n, k, T) in BARRELS.items():
        draws = fair(rng, n, k, T)
        for name, kind, m in VARIANTS:
            values = setting(n, k, kind, m)
            worst = 0.0
            for cut in range(2, 131):
                try:
                    worst = max(worst, agree(route1(draws[:cut], n, k, kind, values),
                                             route2(draws[:cut], n, k, kind, values)))
                except MethodFailed:
                    worst = max(worst, -1.0) if worst else worst
            keep = {}
            full = agree(route1(draws, n, k, kind, values, keep=keep), route2(draws, n, k, kind, values))
            print('  %-8s %-9s prefixes 2 to 130: %.2e; full length %3d: %.2e; shape of V %.3f; largest |z| - 1: %.1e'
                  % (bname, name, worst, T, full, keep['shape'], keep['largest'] - 1 if kind == 'M' else 0.0))
    print('  long histories (the rim): 3000 invented draws')
    for bname, (n, k, T) in BARRELS.items():
        draws = fair(rng, n, k, 3000)
        for name, kind, m in VARIANTS[:2]:
            values = setting(n, k, kind, m)
            keep = {}
            s1 = route1(draws, n, k, kind, values, keep=keep)
            k2 = {}
            s2 = route2(draws, n, k, kind, values, keep=k2)
            F, _ = features(draws, n, k, kind, values)
            print('  %-8s %-9s: routes %.2e of the tolerance; largest |z| - 1 in route 1: %+.1e; in route 2: %+.1e; '
                  'shape of V %.3f' % (bname, name, agree(s1, s2), keep['largest'] - 1,
                                       np.abs(k2['W']).max() - 1, keep['shape']))


def run_degenerate():
    print('DEGENERATE HISTORIES (104 draws; each real barrel; what each route does, and the shape det / (trace/2)^2)')
    rng = np.random.default_rng(7701)
    for bname, (n, k, T) in BARRELS.items():
        A, B = list(range(k)), list(range(n - k, n))
        C = sorted(rng.choice(n, size=k, replace=False).tolist())
        cases = (('constant', [A] * 104), ('alternating A, B', [A, B] * 52),
                 ('constant, then B, C', [A] * 102 + [B, C]))
        for label, draws in cases:
            cells = []
            for name, kind, m in VARIANTS:
                values = setting(n, k, kind, m)
                keep = {}
                try:
                    s1 = route1(draws, n, k, kind, values, keep=keep)
                    out1 = 'scores (largest %.3g)' % max(abs(v) for v in s1)
                except MethodFailed:
                    s1, out1 = None, 'REFUSED'
                try:
                    s2 = route2(draws, n, k, kind, values)
                    out2 = 'agrees to %.1e of the tolerance' % agree(s1, s2) if s1 else 'scores'
                except MethodFailed:
                    out2 = 'REFUSED'
                cells.append('%s: %s, route 2 %s, shape %.2e' % (name, out1, out2, keep['shape']))
            print('  %-8s %-20s %s' % (bname, label, cells[0]))
            for cell in cells[1:]:
                print('  %-8s %-20s %s' % ('', '', cell))
    print('  toy barrels, every history of 6 draws from 4 sets (n 5, k 2): refusals and disagreements')
    sets = ([0, 1], [1, 2], [2, 3], [0, 4])
    for name, kind, m in VARIANTS:
        values = setting(5, 2, kind, m)
        refused = both = differ = worst = 0
        shapes = []
        for combo in itertools.product(range(4), repeat=6):
            draws = [sets[i] for i in combo]
            keep = {}
            r1 = r2 = None
            try:
                r1 = route1(draws, 5, 2, kind, values, keep=keep)
            except MethodFailed:
                pass
            try:
                r2 = route2(draws, 5, 2, kind, values)
            except MethodFailed:
                pass
            shapes.append(keep['shape'])
            if r1 is None and r2 is None:
                both += 1
            elif r1 is None or r2 is None:
                differ += 1
            else:
                worst = max(worst, agree(r1, r2))
            refused += r1 is None
        shapes = np.array(shapes)
        print('  %-9s 4096 histories: route 1 refused %d, both refused %d, one only %d; where both score, worst '
              'difference %.2e of the tolerance; shapes below 1e-6: %d (smallest positive above the floor %.1e)'
              % (name, refused, both, differ, worst, int((shapes < 1e-6).sum()),
                 shapes[shapes > SHAPE_FLOOR].min()))


def run_fair():
    print('FAIR DRAWS (Q = G\' V^-1 G at the end, chi-square on 2 under the fair law: mean 2, 5% point 5.99;')
    print('hits a draw of the top and worst lists, chance k * k / n; the shape of V)')
    rng = np.random.default_rng(11)
    for bname, (n, k, T) in BARRELS.items():
        for name, kind, m in VARIANTS:
            values = setting(n, k, kind, m)
            res = np.array([walk(fair(rng, n, k, T), n, k, kind, values, rng) for _ in range(200)])
            print('  %-8s %-9s 200 histories: Q mean %.2f, share above 5.99 %.3f; top %.3f, worst %.3f (chance %.3f, '
                  '+/- %.3f)' % (bname, name, res[:, 2].mean(), (res[:, 2] > 5.99).mean(), res[:, 0].mean(),
                                 res[:, 1].mean(), k * k / n, res[:, 0].std() / math.sqrt(200)))


def run_worlds():
    print('PLANTED WORLDS (Powerball main sizes, 452 draws, 30 histories a world; every draw exactly from a')
    print('product-weight law of fixed strength; Q at the end, mean (fair: 2); in brackets the top list\'s hits')
    print('a draw, chance 1.400)')
    rng = np.random.default_rng(2026)
    n, k, T = BARRELS['PB main']
    worlds = (('fair', 0.0), ('hot numbers, fixed', 0.4), ('repeat the last draw', 0.4), ('avoid the last draw', 0.4),
              ('own Mobius 26', 0.18), ('own Mobius 52', 0.18), ('own linear 52', 0.04))
    print('  %-24s %-20s %-20s %-20s' % ('world', 'Mobius 26', 'Mobius 52', 'linear 52'))
    for world, strength in worlds:
        cells = {name: [] for name, _, _ in VARIANTS}
        for _ in range(30):
            draws = planted(rng, n, k, T, world, strength)
            for name, kind, m in VARIANTS:
                cells[name].append(walk(draws, n, k, kind, setting(n, k, kind, m), rng))
        print('  %-24s %s' % (world, '   '.join('%7.1f (%.3f)   ' % (np.mean([c[2] for c in cells[v]]),
                                                                     np.mean([c[0] for c in cells[v]]))
                                                for v, _, _ in VARIANTS)))


def run_cost():
    print('COST (this machine; one forecast at full length, each route)')
    rng = np.random.default_rng(3)
    for bname, (n, k, T) in BARRELS.items():
        draws = fair(rng, n, k, T)
        for name, kind, m in VARIANTS:
            values = setting(n, k, kind, m)
            t0 = time.perf_counter()
            route1(draws, n, k, kind, values)
            t1 = time.perf_counter()
            route2(draws, n, k, kind, values)
            t2 = time.perf_counter()
            print('  %-8s %-9s T %3d: route 1 %.3f s, route 2 %.3f s' % (bname, name, T, t1 - t0, t2 - t1))


def run_settings():
    print('THE SETTINGS (rotation one turn a mean wait; eta = 1 / sqrt(m p (1 - p)))')
    for bname, (n, k, T) in BARRELS.items():
        p = k / n
        for name, kind, m in VARIANTS:
            rotation, a, b, rho = setting(n, k, kind, m)
            kindness = ''
            if kind == 'M':
                half = math.sin(math.pi * p)
                kindness = ('; a drawn number\'s map is %s, a missed number\'s %s'
                            % ('hyperbolic' if abs(a) > half else 'elliptic',
                               'hyperbolic' if abs(b) > half else 'elliptic'))
            print('  %-8s %-9s period %.2f draws; eta %s; drawn %+.6f, missed %+.6f%s%s'
                  % (bname, name, 1 / p, '%.4f' % (1 / math.sqrt(m * p * (1 - p))) if kind == 'M' else '-', a, b,
                     '' if rho is None else '; rho %.6f' % rho, kindness))


def run_kinship():
    print('HOW MUCH OF A MOBIUS FEATURE THE LINEAR CONTROL ALREADY HOLDS (share of the variance of each centred Mobius')
    print('readout fixed by a straight-line fit on the control\'s two readouts; 30 fair histories; targets 105 on)')
    rng = np.random.default_rng(5)
    for bname, (n, k, T) in BARRELS.items():
        hs = [fair(rng, n, k, T) for _ in range(30)]
        L = np.concatenate([features(h, n, k, 'L', setting(n, k, 'L', 52))[0][104:].reshape(-1, 2) for h in hs])
        A = np.column_stack([np.ones(len(L)), L])
        cells = []
        for name, kind, m in VARIANTS[:2]:
            M = np.concatenate([features(h, n, k, kind, setting(n, k, kind, m))[0][104:].reshape(-1, 2) for h in hs])
            shares = []
            for col in range(2):
                res = M[:, col] - A @ np.linalg.lstsq(A, M[:, col], rcond=None)[0]
                shares.append(1 - res.var() / M[:, col].var())
            cells.append('%s: in-phase %.2f, quadrature %.2f' % (name, *shares))
        M26 = np.concatenate([features(h, n, k, 'M', setting(n, k, 'M', 26))[0][104:].reshape(-1, 2) for h in hs])
        M52 = np.concatenate([features(h, n, k, 'M', setting(n, k, 'M', 52))[0][104:].reshape(-1, 2) for h in hs])
        B = np.column_stack([np.ones(len(M52)), M52])
        res = M26[:, 0] - B @ np.linalg.lstsq(B, M26[:, 0], rcond=None)[0]
        print('  %-8s %s; Mobius 26\'s in-phase readout fixed by Mobius 52\'s two: %.2f'
              % (bname, ';  '.join(cells), 1 - res.var() / M26[:, 0].var()))


def run_short():
    print('VERY SHORT HISTORIES (V of rank 0 after one draw, rank 1 after two; what route 1 / route 2 do)')
    rng = np.random.default_rng(1)
    for bname, (n, k, T) in BARRELS.items():
        draws = fair(rng, n, k, 3)
        cells = []
        for name, kind, m in VARIANTS:
            values = setting(n, k, kind, m)
            row = []
            for cut in (1, 2, 3):
                outcome = []
                for route in (route1, route2):
                    try:
                        route(draws[:cut], n, k, kind, values)
                        outcome.append('scores')
                    except MethodFailed:
                        outcome.append('refused')
                row.append('%d: %s / %s' % (cut, *outcome))
            cells.append('%s  %s' % (name, ', '.join(row)))
        print('  %-8s %s' % (bname, ';  '.join(cells)))


SECTIONS = {'settings': run_settings, 'answers': run_answers, 'limits': run_limits, 'routes': run_routes,
            'degenerate': run_degenerate, 'short': run_short, 'kinship': run_kinship, 'cost': run_cost,
            'fair': run_fair, 'worlds': run_worlds}

if __name__ == '__main__':
    for name in (sys.argv[1:] or list(SECTIONS)):
        t0 = time.perf_counter()
        SECTIONS[name]()
        print('  [%s: %.0f s]' % (name, time.perf_counter() - t0))
        print()
