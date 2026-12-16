"""Scratch for the E_76 specification (reflection memory; idea 4 of the R-040 programme).

INVENTED DRAWS ONLY: no real draw is read; nothing here is project code or a result of the project.
Barrel sizes are the games' (35 and 7, 20 and 1, 47 and 7); history lengths (452, 452, 239) are round choices.

    python scratch_e76_reflections.py              every section (a few minutes)
    python scratch_e76_reflections.py answers cost the named sections only

Route 1 (the definition proposed for `compute`): whole numbers only, in the space of the numbers.
Route 2 (proposed for `verify`): float64, the compact form in the space of the draws.
"""
import math
import sys
import time
from fractions import Fraction

import numpy as np

BARRELS = {'PB main': (35, 7, 452), 'PB ball': (20, 1, 452), 'Oz main': (47, 7, 239)}
MIDDLE = 8
VARIANTS = (('last 2', 2), ('last 8', MIDDLE), ('whole', None))


class MethodFailed(Exception):
    pass


# ------------------------------------------------------------------------------------------------ route 1
def scale(n, k):
    """H = I - (two / den) u u^T with u = n d (entries n - k and -k); two / den = 2 / (n k (n - k)) in lowest terms."""
    two, den = 2, n * k * (n - k)
    g = math.gcd(two, den)
    return two // g, den // g


def u_of(draw, n, k):
    u = [-k] * n
    for i in draw:
        u[i] = n - k
    return u


def window_field(older, probe, two, den):
    """Numerators of the field over den^m n (m = len(older)); older: the u vectors, oldest first."""
    forward = list(probe)
    for u in older:                                   # R d: the oldest reflection first
        s = sum(a * b for a, b in zip(u, forward))
        forward = [den * v - two * a * s for v, a in zip(forward, u)]
    backward = list(probe)
    for u in reversed(older):                         # R^T d: the newest reflection first
        s = sum(a * b for a, b in zip(u, backward))
        backward = [den * v - two * a * s for v, a in zip(backward, u)]
    return [a - b for a, b in zip(forward, backward)]


def route1(draws, n, k, m, fields=None, exact=None):
    """Scores for the next target from the earlier draws (lists of 0-based numbers), exact until one division.
    m: the number of older draws in the product, or None for the whole history.
    Returns (scores, G numerator, V numerator). fields: a list to receive every origin's field as floats."""
    T = len(draws)
    two, den = scale(n, k)
    us = [u_of(d, n, k) for d in draws]
    G = V = 0
    target = None
    if m is None:
        # M = den^e R, whole numbers. Every reflection fixes the all-ones vector, so every row and every column
        # of M sums to den^e: u^T M and (M - M^T) u need only the k rows and columns of the drawn numbers.
        M = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
        power = 1                                     # den^e, e reflections in M
        for t in range(1, T + 1):                     # origin t: probe draws[t-1], older draws[0 .. t-2]
            if t >= 2:
                u = us[t - 2]
                rows = [M[i] for i in draws[t - 2]]
                row = [n * sum(r[j] for r in rows) - k * power for j in range(n)]
                M = [[den * M[i][j] - two * u[i] * row[j] for j in range(n)] for i in range(n)]
                power *= den
            F = [n * sum(M[i][j] - M[j][i] for j in draws[t - 1]) for i in range(n)]
            if fields is not None:
                scale_t = den ** (t - 1) * n
                fields.append([Fraction(v, scale_t) for v in F])
            if t == T:
                target = F
                break
            G = G * den + sum(F[j] for j in draws[t])
            V = V * den * den + sum(v * v for v in F)
        extra = den
    else:
        for t in range(m + 1, T + 1):                 # origin t: probe draws[t-1], older draws[t-1-m .. t-2]
            F = window_field(us[t - 1 - m:t - 1], us[t - 1], two, den)
            if fields is not None:
                fields.append([Fraction(v, den ** m * n) for v in F])
            if t == T:
                target = F
                break
            G += sum(F[j] for j in draws[t])
            V += sum(v * v for v in F)
        extra = 1
    if target is None or V == 0:
        raise MethodFailed('V = 0')
    scores = [Fraction(n * (n - 1) * G * f, k * (n - k) * V * extra) for f in target]
    if exact is not None:
        exact.extend(scores)
    return [float(s) + 0.0 for s in scores], G, V


def field_of(older, probe, n, k):
    """One field, exactly: the product over `older` (oldest first) read against `probe`."""
    two, den = scale(n, k)
    F = window_field([u_of(d, n, k) for d in older], u_of(probe, n, k), two, den)
    return [Fraction(v, den ** len(older) * n) for v in F]


# ------------------------------------------------------------------------------------------------ route 2
def route2(draws, n, k, m, fields=None):
    """The compact form: with D the centred older draws (oldest first), L the strictly lower triangle of D D^T and
    W = (I + (2/q) L)^-1, the product is R = I - (2/q) D^T W D, so the field is -(2/q) D^T (W - W^T) D d."""
    T = len(draws)
    p = k / n
    q = k * (1 - p)
    c = k * (n - k) / (n * (n - 1))
    X = np.zeros((T, n))
    for t, d in enumerate(draws):
        X[t, d] = 1.0
    D = X - p
    gram = D @ D.T
    G = V = 0.0
    target = None
    W = np.zeros((T, T))
    first = 1 if m is None else m + 1
    for t in range(first, T + 1):
        lo = 0 if m is None else t - 1 - m
        hi = t - 1                                    # older draws lo .. hi-1, probe hi
        size = hi - lo
        if m is None:
            if t >= 2:
                r = t - 2                             # the newest older draw gains its row
                W[r, :r] = -(2 / q) * (gram[r, :r] @ W[:r, :r])
                W[r, r] = 1.0
            Wm = W[:size, :size]
        else:
            Wm = np.linalg.inv(np.eye(size) + (2 / q) * np.tril(gram[lo:hi, lo:hi], -1))
        g0 = gram[lo:hi, hi]
        f = -(2 / q) * (D[lo:hi].T @ (Wm @ g0 - Wm.T @ g0)) if size else np.zeros(n)
        if fields is not None:
            fields.append(f)
        if t == T:
            target = f
            break
        G += float(f @ X[t])
        V += c * float(f @ f)
    if target is None or V <= 0.0:
        raise MethodFailed('V = 0')
    return [float(G / V * v) + 0.0 for v in target], G, V


# ------------------------------------------------------------------------------------------------ fast floats
def fast_fields(draws, n, k, m):
    """Every origin's field (T + 1 rows, row t for target index t), float64, for the statistics sections."""
    T = len(draws)
    p = k / n
    q = k * (1 - p)
    X = np.zeros((T, n))
    for t, d in enumerate(draws):
        X[t, d] = 1.0
    D = X - p
    out = np.zeros((T + 1, n))
    if m is None:
        R = np.eye(n)
        for t in range(1, T + 1):
            if t >= 2:
                d = D[t - 2]
                R = R - (2 / q) * np.outer(d, d @ R)
            out[t] = (R - R.T) @ D[t - 1]
    else:
        for t in range(m + 1, T + 1):
            fwd = D[t - 1].copy()
            for s in range(t - 1 - m, t - 1):
                fwd -= (2 / q) * D[s] * (D[s] @ fwd)
            bwd = D[t - 1].copy()
            for s in range(t - 2, t - 2 - m, -1):
                bwd -= (2 / q) * D[s] * (D[s] @ bwd)
            out[t] = fwd - bwd
    return out, X


def fair(rng, n, k, T):
    return [sorted(rng.choice(n, size=k, replace=False).tolist()) for _ in range(T)]


def esp_suffix(w, k):
    n = len(w)
    S = np.zeros((n + 1, k + 1))
    S[:, 0] = 1.0
    for i in range(n - 1, -1, -1):
        S[i, 1:] = S[i + 1, 1:] + w[i] * S[i + 1, :-1]
    return S


def law_draw(rng, w, k):
    """One set drawn EXACTLY from P(S) proportional to the product of its members' weights."""
    S = esp_suffix(w, k)
    out, left = [], k
    for i in range(len(w)):
        if left == 0:
            break
        if rng.random() < w[i] * S[i + 1, left - 1] / S[i, left]:
            out.append(i)
            left -= 1
    return out


def walk(draws, n, k, m, rng, first=104):
    """(hits a draw of the top list, of the worst list, z = G / sqrt(V) at the end) over one history."""
    T = len(draws)
    c = k * (n - k) / (n * (n - 1))
    F, X = fast_fields(draws, n, k, m)
    gains = (F[:T] * X).sum(axis=1)
    spreads = c * (F[:T] ** 2).sum(axis=1)
    G = np.concatenate([[0.0], np.cumsum(gains)])
    V = np.concatenate([[0.0], np.cumsum(spreads)])
    top = worst = scored = 0
    for t in range(first, T):
        if V[t] <= 0.0:
            continue
        key = (G[t] / V[t]) * F[t]
        order = np.lexsort((rng.random(n), -key))
        top += X[t][order[:k]].sum()
        worst += X[t][order[-k:]].sum()
        scored += 1
    z = G[T] / math.sqrt(V[T]) if V[T] > 0 else 0.0
    return top / max(scored, 1), worst / max(scored, 1), z


# ------------------------------------------------------------------------------------------------ sections
def fr(v):
    return str(Fraction(v).limit_denominator(10 ** 12)) if not isinstance(v, Fraction) else str(v)


def run_answers():
    print('KNOWN ANSWERS (exact)')
    n, k = 5, 2
    show = lambda v: '(' + ', '.join(str(x) for x in v) + ')'
    older, probe = [[0, 1], [1, 2], [2, 3]], [0, 4]
    f = field_of(older, probe, n, k)
    r = field_of(older[::-1], probe, n, k)
    print('  A the reviewer\'s toy (n 5, k 2; older {0,1},{1,2},{2,3}; probe {0,4}): field', show(f))
    print('    the older draws reversed:', show(r), ' negated exactly:', all(a == -b for a, b in zip(f, r)))
    w = []
    route1(older + [probe] + [[0, 1]], n, k, None, fields=w)
    print('    the whole-history route at that origin gives the same field:', w[3] == f)
    a, b, d = [0, 1], [1, 2], [0, 4]
    g = field_of([a, b], d, n, k)
    p, q = Fraction(k, n), Fraction(k * (n - k), n)
    cen = lambda draw: [Fraction(int(j in draw)) - p for j in range(n)]
    dot = lambda x, y: sum(s * t for s, t in zip(x, y))
    va, vb, vd = cen(a), cen(b), cen(d)
    closed = [4 * dot(va, vb) * (vb[j] * dot(va, vd) - va[j] * dot(vb, vd)) / q ** 2 for j in range(n)]
    print('  B two reflections (older {0,1}, later {1,2}, probe {0,4}): field', show(g))
    print('    the closed form 4 (a.b) [b (a.d) - a (b.d)] / q^2 equal:', g == closed,
          '  a.b, a.d, b.d =', dot(va, vb), dot(va, vd), dot(vb, vd))
    hist = [[0, 1], [1, 2], [2, 3], [0, 4], [1, 3], [0, 2], [3, 4], [1, 4]]
    two, den = scale(n, k)
    print('  C a whole toy forecast: n 5, k 2, eight earlier draws', hist, ' (two/den = %d/%d)' % (two, den))
    for name, m in (('last 2', 2), ('last 3', 3), ('whole', None)):
        ex, fl = [], []
        s, G, V = route1(hist, n, k, m, fields=fl, exact=ex)
        s2 = route2(hist, n, k, m)[0]
        power = (len(hist) - 2) if m is None else m
        kap = Fraction(n * (n - 1) * G * den ** power * n, k * (n - k) * V)
        print('    %-6s G numerator %d, V numerator %d, strength %s' % (name, G, V, kap))
        print('           target field %s' % show(fl[-1]))
        print('           scores %s   (route 2 within %.1e)' % (show(ex), max(abs(x - y) for x, y in zip(s, s2))))
    print('  D two identical older draws ({0,1},{0,1}; probe {2,3}): field', show(field_of([[0, 1], [0, 1]], [2, 3], n, k)))
    print('    one older draw only ({0,1}; probe {1,2}): field', show(field_of([[0, 1]], [1, 2], n, k)))
    g = []
    try:
        route1([[0, 1], [1, 2], [2, 3], [0, 3], [1, 3]], 4, 2, 2, fields=g)
    except MethodFailed as e:
        print('  E n 4, k 2, consecutive draws overlapping in exactly one (chance): fields',
              [show(x) for x in g], ' refused:', e)
    print('  F one ball (n 5, k 1): balls 0, then 1; probe 2: field', show(field_of([[0], [1]], [2], 5, 1)))
    print('    balls 0, then 1; probe 0 (the older ball again): field', show(field_of([[0], [1]], [0], 5, 1)))
    print('    balls 0, then 1; probe 1 (the later ball again): field', show(field_of([[0], [1]], [1], 5, 1)))


def run_routes():
    print('THE TWO ROUTES (route 1 whole numbers in number space; route 2 floats, the compact form in draw space)')
    rng = np.random.default_rng(76)
    for name, (n, k, T) in BARRELS.items():
        draws = fair(rng, n, k, T)
        for vname, m in VARIANTS:
            f1, f2 = [], []
            s1 = route1(draws, n, k, m, fields=f1)[0]
            s2 = route2(draws, n, k, m, fields=f2)[0]
            worst_field = max(abs(float(a) - b) for x, y in zip(f1, f2) for a, b in zip(x, y))
            big = max(abs(v) for v in s1) or 1.0
            print('  %-8s %-7s full length %3d: scores differ by at most %.1e of the largest; fields at every origin '
                  'by at most %.1e' % (name, vname, T, max(abs(a - b) for a, b in zip(s1, s2)) / big, worst_field))
        worst = 0.0
        for cut in range(12, 131, 7):
            for vname, m in VARIANTS:
                a = route1(draws[:cut], n, k, m)[0]
                b = route2(draws[:cut], n, k, m)[0]
                worst = max(worst, max(abs(x - y) for x, y in zip(a, b)) / (max(abs(v) for v in a) or 1.0))
        print('  %-8s prefixes 12, 19, .. 124, all three variants: at most %.1e' % (name, worst))


def run_properties():
    print('PROPERTIES (exact, route 1)')
    rng = np.random.default_rng(7)
    for name, (n, k, T) in BARRELS.items():
        draws = fair(rng, n, k, 60)
        ok_sum = ok_perp = ok_rev = ok_tie = ok_norm = True
        for vname, m in VARIANTS:
            f = []
            route1(draws, n, k, m, fields=f)
            for i, v in enumerate(f):
                t = (i + 1) if m is None else (i + m + 1)
                ok_sum &= sum(v) == 0
                ok_perp &= sum(v[j] for j in draws[t - 1]) == 0
                ok_norm &= sum(x * x for x in v) <= 4 * Fraction(k * (n - k), n)
                lo = 0 if m is None else t - 1 - m
                seen = {}
                for j in range(n):
                    pat = tuple(j in d for d in draws[lo:t - 1])
                    ok_tie &= seen.setdefault(pat, v[j]) == v[j]
            # reversal of the older draws of the last origin
            m_eff = len(draws) - 1 if m is None else m
            rev = draws[:len(draws) - 1 - m_eff] + draws[len(draws) - 1 - m_eff:-1][::-1] + [draws[-1]]
            g = []
            route1(rev + [draws[0]], n, k, m, fields=g)
            h = []
            route1(draws + [draws[0]], n, k, m, fields=h)
            ok_rev &= all(a == -b for a, b in zip(g[-2], h[-2])) and any(a != 0 for a in h[-2])
        # renaming
        perm = rng.permutation(n).tolist()
        ok_perm = True
        for vname, m in VARIANTS:
            s = route1(draws, n, k, m)[0]
            s2 = route1([sorted(perm[j] for j in d) for d in draws], n, k, m)[0]
            ok_perm &= all(s[j] == s2[perm[j]] for j in range(n))
        print('  %-8s field sums to nought %s; the last draw\'s own numbers sum to nought %s; reversing the older '
              'draws negates it %s;' % (name, ok_sum, ok_perp, ok_rev))
        print('           numbers with the same record over the product tie exactly %s; squared length at most 4 q '
              '%s; renaming renames the scores, to the bit %s' % (ok_tie, ok_norm, ok_perm))
    # how many distinct values
    n, k, T = BARRELS['PB main']
    draws = fair(rng, n, k, 200)
    for vname, m in VARIANTS:
        F, X = fast_fields(draws, n, k, m)
        f = []
        route1(draws[:120], n, k, m, fields=f)
        levels = [len(set(v)) for v in f[-60:]]
        print('  PB main, %-7s distinct values among the 35 numbers at an origin: median %d (least %d, most %d)'
              % (vname, sorted(levels)[len(levels) // 2], min(levels), max(levels)))


def run_mixing():
    print('HOW FAST THE PRODUCT SCRAMBLES (fair invented draws; trace of the product on the n - 1 dimensions that')
    print('matter, as a share of n - 1; 1 = nothing moved, 0 = like a random rotation; mean of 40 histories)')
    rng = np.random.default_rng(5)
    for name, (n, k, T) in BARRELS.items():
        p = k / n
        q = k * (1 - p)
        row = []
        for m in (1, 2, 4, 8, 16, 32, 64, 128):
            vals = []
            for _ in range(40):
                R = np.eye(n)
                for d in fair(rng, n, k, m):
                    x = np.full(n, -p)
                    x[d] = 1 - p
                    R = R - (2 / q) * np.outer(x, x @ R)
                vals.append((np.trace(R) - 1) / (n - 1))
            row.append('%d: %.2f' % (m, np.mean(vals)))
        print('  %-8s %s' % (name, '   '.join(row)))


def run_cost():
    print('COST (this machine; one forecast at full length, each route)')
    rng = np.random.default_rng(3)
    for name, (n, k, T) in BARRELS.items():
        draws = fair(rng, n, k, T)
        for vname, m in VARIANTS:
            t0 = time.perf_counter()
            s1, G, V = route1(draws, n, k, m)
            t1 = time.perf_counter()
            route2(draws, n, k, m)
            t2 = time.perf_counter()
            print('  %-8s %-7s T %3d: route 1 %.3f s, route 2 %.3f s; G numerator %d bits, V numerator %d bits'
                  % (name, vname, T, t1 - t0, t2 - t1, G.bit_length(), V.bit_length()))


def run_fair():
    print('FAIR DRAWS (z = G / sqrt(V) at the end; hits a draw of the top and worst lists, chance k * k / n)')
    rng = np.random.default_rng(11)
    for name, (n, k, T) in BARRELS.items():
        for vname, m in VARIANTS:
            reps = 200 if m is not None else 100
            res = np.array([walk(fair(rng, n, k, T), n, k, m, rng) for _ in range(reps)])
            print('  %-8s %-7s %3d histories: z mean %+.2f sd %.2f; top %.3f, worst %.3f (chance %.3f, +/- %.3f)'
                  % (name, vname, reps, res[:, 2].mean(), res[:, 2].std(), res[:, 0].mean(), res[:, 1].mean(),
                     k * k / n, res[:, 0].std() / math.sqrt(reps)))


def planted(rng, n, k, T, kind, strength):
    """Every draw drawn exactly from a product-weight law whose weights come from the earlier draws."""
    draws = [fair(rng, n, k, 1)[0] for _ in range(3)]
    hot = np.zeros(n)
    hot[rng.permutation(n)[:max(n // 5, 1)]] = 1.0
    p = k / n
    q = k * (1 - p)
    R = np.eye(n)
    cen = lambda d: np.where(np.isin(np.arange(n), d), 1 - p, -p)
    for d in draws[:-1]:
        x = cen(d)
        R = R - (2 / q) * np.outer(x, x @ R)
    while len(draws) < T:
        if kind == 'fair':
            f = np.zeros(n)
        elif kind == 'hot numbers, fixed':
            f = hot
        elif kind == 'repeat the last draw':
            f = cen(draws[-1])
        elif kind == 'repeat two back, avoid the last':
            f = cen(draws[-2]) - cen(draws[-1])
        elif kind == 'repeat three back, avoid two back':
            f = cen(draws[-3]) - cen(draws[-2])
        elif kind.startswith('its own'):
            m = {'its own last-2 law': 2, 'its own last-8 law': MIDDLE, 'its own whole-history law': None}[kind]
            if m is None:
                f = (R - R.T) @ cen(draws[-1])
            elif len(draws) > m:
                fwd = cen(draws[-1])
                for d in draws[-1 - m:-1]:
                    x = cen(d)
                    fwd = fwd - (2 / q) * x * (x @ fwd)
                bwd = cen(draws[-1])
                for d in reversed(draws[-1 - m:-1]):
                    x = cen(d)
                    bwd = bwd - (2 / q) * x * (x @ bwd)
                f = fwd - bwd
            else:
                f = np.zeros(n)
            top = np.abs(f).max()
            f = f / top if top > 0 else f
        draws.append(law_draw(rng, np.exp(strength * f), k))
        x = cen(draws[-2])
        R = R - (2 / q) * np.outer(x, x @ R)
    return draws


def run_worlds():
    print('PLANTED WORLDS (Powerball main sizes, 452 draws, 30 histories a world; every draw exactly from the set law;')
    print('z = G / sqrt(V) at the end, mean; in brackets the top list\'s hits a draw, chance 1.400)')
    rng = np.random.default_rng(2026)
    n, k, T = BARRELS['PB main']
    worlds = (('fair', 0.0), ('hot numbers, fixed', 0.4), ('repeat the last draw', 0.4),
              ('repeat two back, avoid the last', 0.4), ('repeat three back, avoid two back', 0.4),
              ('its own last-2 law', 0.6), ('its own last-8 law', 0.6), ('its own whole-history law', 0.6))
    print('  %-36s %-18s %-18s %-18s' % ('world', 'last 2', 'last 8', 'whole'))
    for kind, strength in worlds:
        cells = {v: [] for v, _ in VARIANTS}
        for _ in range(30):
            draws = planted(rng, n, k, T, kind, strength)
            for vname, m in VARIANTS:
                cells[vname].append(walk(draws, n, k, m, rng))
        print('  %-36s %s' % (kind, '   '.join('%+6.2f (%.3f)   ' % (np.mean([c[2] for c in cells[v]]),
                                                                  np.mean([c[0] for c in cells[v]]))
                                               for v, _ in VARIANTS)))


SECTIONS = {'answers': run_answers, 'routes': run_routes, 'properties': run_properties, 'mixing': run_mixing,
            'cost': run_cost, 'fair': run_fair, 'worlds': run_worlds}

if __name__ == '__main__':
    for name in (sys.argv[1:] or list(SECTIONS)):
        t0 = time.perf_counter()
        SECTIONS[name]()
        print('  [%s: %.0f s]' % (name, time.perf_counter() - t0))
        print()
