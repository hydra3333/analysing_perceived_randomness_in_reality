"""Scratch for E_76 v0.2: the answer to E76-B01 (an exact second route). INVENTED DRAWS ONLY.

    python scratch_e76_b01.py

Route 1 is the v0.1 scratch's (whole numbers in number space; scratch_e76_reflections.route1).
Route 2 here is EXACT too, by other algebra and other arithmetic:
  windows: the compact form in draw space, in whole numbers over the scale n K^m (K = k (n - k));
  whole:   the transposed product S = H_1 H_2 ... H_e (right multiplication, actual row and column sums, not
           the identity route 1 leans on), with G and V added up as physical fractions.
The float compact form of v0.1 is kept as a third, test-only check on ordinary histories.
"""
import math
import time
from fractions import Fraction

import numpy as np

from scratch_e76_reflections import BARRELS, MethodFailed, fair, route1, route2 as float_compact, scale, u_of

VARIANTS = (('last 2', 2), ('last 8', 8), ('whole', None))


def window_compact(older, probe, n, k):
    """Whole-number numerators of the field over n K^m, from overlaps alone. older: draws (lists), oldest first."""
    m = len(older)
    K = k * (n - k)
    sets = [set(d) for d in older]
    pset = set(probe)
    gam = [[n * len(sets[i] & sets[l]) - k * k for l in range(m)] for i in range(m)]
    g0 = [n * len(sets[i] & pset) - k * k for i in range(m)]
    Kp = [K ** i for i in range(m + 1)]
    P = [0] * m                                       # P[i] = n K^i p_i, p = (I + h L)^-1 g0
    for i in range(m):
        P[i] = Kp[i] * g0[i] - 2 * sum(gam[i][l] * Kp[i - 1 - l] * P[l] for l in range(i))
    Q = [0] * m                                       # Q[i] = n K^(m-1-i) r_i, r = (I + h L^T)^-1 g0
    for i in range(m - 1, -1, -1):
        Q[i] = Kp[m - 1 - i] * g0[i] - 2 * sum(gam[l][i] * Kp[l - 1 - i] * Q[l] for l in range(i + 1, m))
    w = [-2 * (Kp[m - 1 - i] * P[i] - Kp[i] * Q[i]) for i in range(m)]      # weights over n K^m (times n)
    wsum = sum(w)
    F = [-k * wsum] * n                               # sum of w_i u_i, u = n - k on the draw and -k off it
    for i in range(m):
        for j in older[i]:
            F[j] += n * w[i]
    return F


def route2_exact(draws, n, k, m):
    T = len(draws)
    G = V = 0
    target = None
    if m is not None:
        for t in range(m + 1, T + 1):
            F = window_compact(draws[t - 1 - m:t - 1], draws[t - 1], n, k)
            if t == T:
                target = F
                break
            G += sum(F[j] for j in draws[t])
            V += sum(v * v for v in F)
        if target is None or V == 0:
            raise MethodFailed('route 2: V = 0')
        return [float(Fraction(n * (n - 1) * G * f, k * (n - k) * V)) + 0.0 for f in target]
    two, den = scale(n, k)
    S = [[1 if i == j else 0 for j in range(n)] for i in range(n)]       # S = den^e (H_1 H_2 ... H_e) = den^e R^T
    size = n                                                              # n den^e
    G = V = Fraction(0)
    for t in range(1, T + 1):
        if t >= 2:
            drawn = draws[t - 2]
            tu = [two * x for x in u_of(drawn, n, k)]
            Su = [n * sum([row[j] for j in drawn]) - k * sum(row) for row in S]          # S u, actual row sums
            S = [[den * a - s * b for a, b in zip(row, tu)] for row, s in zip(S, Su)]    # S <- den S H
            size *= den
        probe = draws[t - 1]
        colsum = [sum(col) for col in zip(*S)]
        down = [n * sum(col) - k * cs for col, cs in zip(zip(*[S[j] for j in probe]), colsum)]   # S^T P
        across = [n * sum([row[j] for j in probe]) - k * sum(row) for row in S]                  # S P
        F = [a - b for a, b in zip(down, across)]                         # (R - R^T) P = (S^T - S) P
        if t == T:
            target = F
            break
        G += Fraction(sum([F[j] for j in draws[t]]), size)                # the physical fractions
        V += Fraction(sum([v * v for v in F]), size * size)
    c = Fraction(k * (n - k), n * (n - 1))
    if target is None or V == 0:
        raise MethodFailed('route 2: V = 0')
    kappa = G / (c * V)
    return [float(kappa * Fraction(f, size)) + 0.0 for f in target]


def both(draws, n, k, m):
    out = []
    for fn in (lambda: route1(draws, n, k, m)[0], lambda: route2_exact(draws, n, k, m)):
        try:
            out.append(fn())
        except MethodFailed as e:
            out.append('REFUSED')
    return out


def same(a, b):
    if isinstance(a, str) or isinstance(b, str):
        return a == b
    return all(x == y and math.copysign(1, x) == math.copysign(1, y) for x, y in zip(a, b))


def run():
    print('1. THE REVIEWER\'S COUNTEREXAMPLE (104 identical draws, each real barrel): every field is exactly nought')
    for name, (n, k, T) in BARRELS.items():
        draws = [list(range(k))] * 104
        row = []
        for vname, m in VARIANTS:
            r1, r2 = both(draws, n, k, m)
            try:
                fc = float_compact(draws, n, k, m)
                note = 'float compact form: V %.1e, largest score %.2f' % (fc[2], max(abs(v) for v in fc[0]))
            except MethodFailed:
                note = 'float compact form: refused'
            row.append('%s: route 1 %s, route 2 %s; %s' % (vname, r1, r2, note))
        for line in row:
            print('  %-8s %s' % (name, line))

    print()
    print('2. OTHER DEGENERATE AND NEAR-DEGENERATE HISTORIES (Powerball main sizes; sets A, B, C, D differ)')
    n, k = 35, 7
    A, B, C, D = list(range(0, 7)), list(range(5, 12)), list(range(10, 17)), list(range(20, 27))
    E = [0, 3, 8, 13, 21, 28, 34]
    cases = (
        ('A B A, then a probe and a draw (odd palindrome)', [A, B, A, C, D]),
        ('A B C D D C B A, then a probe and a draw (even palindrome)', [A, B, C, D, D, C, B, A, E, C]),
        ('A A B B, then a probe and a draw (the product is the identity)', [A, A, B, B, C, D]),
        ('constant, then a different last pair (V nought, the target\'s field not)', [A] * 100 + [A, B, C]),
        ('constant but one early draw (few fields, small V, nothing nought)', [A] * 50 + [B] + [A] * 53),
        ('constant but the last three draws', [A] * 101 + [B, C, D]),
        ('alternating A B A B ... (104)', [A, B] * 52),
        ('a fair history whose last older pair is the same set (target field nought for last 2)', None),
    )
    rng = np.random.default_rng(1247)
    for label, draws in cases:
        if draws is None:
            draws = fair(rng, n, k, 104)
            draws[-3] = list(draws[-2])
        cells = []
        for vname, m in VARIANTS:
            r1, r2 = both(draws, n, k, m)
            if isinstance(r1, str):
                kind = 'refused'
            elif all(v == 0.0 for v in r1):
                kind = 'all +0.0'
            else:
                kind = 'scores, largest %.3g' % max(abs(v) for v in r1)
            cells.append('%s: %s%s' % (vname, kind, '' if same(r1, r2) else '  ** ROUTES DIFFER **'))
        print('  %s' % label)
        print('      ' + ';  '.join(cells))

    print()
    print('3. G NOUGHT WITH V POSITIVE, by search (toy n 5, k 2, every history of 6 draws from 4 fixed sets)')
    sets = ([0, 1], [1, 2], [2, 3], [0, 4])
    import itertools
    found = {v: 0 for v, _ in VARIANTS}
    differ = 0
    total = 0
    for combo in itertools.product(range(4), repeat=6):
        draws = [sets[i] for i in combo]
        total += 1
        for vname, m in VARIANTS:
            r1, r2 = both(draws, 5, 2, m)
            differ += not same(r1, r2)
            if not isinstance(r1, str) and all(v == 0.0 for v in r1):
                found[vname] += 1
    print('  %d histories, three variants: routes differ in %d cases; neutral (all +0.0, V positive) forecasts: %s'
          % (total, differ, found))

    print()
    print('4. THE TWO EXACT ROUTES GIVE THE SAME FLOATS (every score compared for equality, sign of nought included)')
    rng = np.random.default_rng(76)
    for name, (n, k, T) in BARRELS.items():
        draws = fair(rng, n, k, T)
        res = []
        for vname, m in VARIANTS:
            cuts = list(range(10, 131, 5)) + [T] if m is not None else [12, 40, 104, 200, T]
            n_same = sum(same(*both(draws[:cut], n, k, m)) for cut in cuts)
            res.append('%s %d of %d prefixes' % (vname, n_same, len(cuts)))
        print('  %-8s %s' % (name, ';  '.join(res)))
    toys = 0
    bad = 0
    for n, k in ((4, 2), (5, 2), (6, 3), (5, 1), (7, 3)):
        for _ in range(60):
            draws = fair(rng, n, k, int(rng.integers(3, 26)))
            for vname, m in VARIANTS:
                toys += 1
                bad += not same(*both(draws, n, k, m))
    print('  toy barrels (4,2), (5,2), (6,3), (5,1), (7,3): %d forecasts or refusals compared, %d differ' % (toys, bad))

    print()
    print('5. COST (this machine; one forecast at full length; route 1, exact route 2, and the float form for scale)')
    rng = np.random.default_rng(3)
    for name, (n, k, T) in BARRELS.items():
        draws = fair(rng, n, k, T)
        for vname, m in VARIANTS:
            t0 = time.perf_counter(); route1(draws, n, k, m)
            t1 = time.perf_counter(); route2_exact(draws, n, k, m)
            t2 = time.perf_counter(); float_compact(draws, n, k, m)
            t3 = time.perf_counter()
            print('  %-8s %-7s T %3d: route 1 %.3f s, route 2 %.3f s  (float compact form %.3f s)'
                  % (name, vname, T, t1 - t0, t2 - t1, t3 - t2))

    print()
    print('6. THE TRACE DIAGNOSTIC, EXACT EXPECTATION (1 - 2/(n-1))^m under independent fair draws')
    for name, (n, k, T) in BARRELS.items():
        print('  %-8s %s' % (name, '   '.join('%d: %.4f' % (m, (1 - 2 / (n - 1)) ** m) for m in (2, 8, 32, 128))))


if __name__ == '__main__':
    run()
