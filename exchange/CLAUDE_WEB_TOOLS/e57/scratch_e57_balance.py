# Scratch calculation for the E_57 specification v0.1 (2 December 2026): the diagonal-plus-rank-one fixed-size
# determinantal law ("one balance attribute") and the exact estimate of its direction. Invented draws only; it reads
# no file of the project's results. It is not the method's code and decides nothing.
# Run: python -I -B scratch_e57_balance.py            ("worlds" as an argument adds the invented-world table; needs numpy)
import random, sys, time
from fractions import Fraction as F
from itertools import combinations
from math import gcd, prod
STEPS = 8
def tables(draws, low, high):
    """T, counts n_i, G (T * co-occurrence - n n'), as whole numbers; numbers indexed from 0."""
    n = high - low + 1; T = len(draws); cnt = [0] * n; N = [[0] * n for _ in range(n)]
    for d in draws:
        idx = [j - low for j in d]
        for a in idx:
            cnt[a] += 1
            for b in idx: N[a][b] += 1
    G = [[T * N[a][b] - cnt[a] * cnt[b] for b in range(n)] for a in range(n)]
    return T, cnt, G
def rival_start(act, g, G):
    """The start: every pair of active numbers whose covariance is negative and whose squared correlation is greatest
    (compared exactly); s = sum over those pairs of (sum g)(e_i + e_j) - (g_i + g_j) 1. None if there is no such pair."""
    m = len(act); best = None; pairs = []
    for i in range(m):
        for j in range(i + 1, m):
            c = G[act[i]][act[j]]
            if c < 0:
                num, den = c * c, g[i] * g[j]
                if best is None or num * best[1] > best[0] * den: best, pairs = (num, den), [(i, j)]
                elif num * best[1] == best[0] * den: pairs.append((i, j))
    if not pairs: return None
    S = sum(g); s = [0] * m
    for i, j in pairs:
        for r in range(m): s[r] += (S if r in (i, j) else 0) - (g[i] + g[j])
    return s
def system(draws, low, high):
    T, cnt, G = tables(draws, low, high); n = len(cnt)
    act = [i for i in range(n) if G[i][i] > 0]; g = [G[i][i] for i in act]
    M = [[T * G[a][b] + (G[a][a] if a == b else 0) for b in act] for a in act]
    return act, g, M, (rival_start(act, g, G) if act else None)
def finish(u, act, low, high):
    out = {j: F(0) for j in range(low, high + 1)}; big = max((abs(x) for x in u), default=0)
    if big:
        for i, a in enumerate(act): out[low + a] = F(u[i], big) if isinstance(u[i], int) else u[i] / big
    return out
def route1(draws, low, high, steps=STEPS):
    """Whole numbers only: one fraction-free (Bareiss) elimination of M, kept; then for each step the same updates on
    the right-hand side and an exact back-substitution for det(M) * z; common factors taken out of u."""
    act, g, M, u = system(draws, low, high); m = len(act)
    if not act or u is None or not any(u): return finish([], act, low, high)
    U = [row[:] for row in M]; piv = [1]
    for k in range(m):
        p, q = U[k][k], piv[-1]
        for i in range(k + 1, m):
            f = U[i][k]
            Ui, Uk = U[i], U[k]
            for j in range(k + 1, m): Ui[j] = (Ui[j] * p - f * Uk[j]) // q
        piv.append(p)
    det = piv[-1]
    for _ in range(steps):
        y = [g[i] * u[i] for i in range(m)]
        for k in range(m):
            p, q = U[k][k], piv[k]
            for i in range(k + 1, m): y[i] = (y[i] * p - U[i][k] * y[k]) // q
        x = [0] * m
        for k in range(m - 1, -1, -1):
            x[k] = (det * y[k] - sum(U[k][j] * x[j] for j in range(k + 1, m))) // U[k][k]
        c = gcd(*x); u = [v // c for v in x] if c else x
        if not c: break
    return finish(u, act, low, high)
def route2(draws, low, high, steps=STEPS):
    """Whole numbers, written the other way: the vector kept is y = g * u (so the operator is D_g M^-1), the
    elimination runs from the last number upwards, as a full Gauss-Jordan sweep on [M | y] each step."""
    act, g, M, u = system(draws, low, high); m = len(act)
    if not act or u is None or not any(u): return finish([], act, low, high)
    order = list(range(m - 1, -1, -1)); A0 = [[M[a][b] for b in order] for a in order]
    # One sweep on M alone records the multipliers: after it, R[k] holds row k at the time it was the pivot row.
    A = [row[:] for row in A0]; rows = []; prev = [1]
    for k in range(m):
        p, q = A[k][k], prev[-1]; rows.append((A[k][:], [A[i][k] for i in range(m)]))
        for i in range(m):
            if i != k:
                f = A[i][k]; Ai, Ak = A[i], A[k]
                for j in range(m): Ai[j] = (Ai[j] * p - f * Ak[j]) // q
        prev.append(p)
    def solve_scaled(b):                                        # det(M) * M^-1 b, by replaying the sweep on b
        y = b[:]
        for k in range(m):
            p, q = rows[k][0][k], prev[k]; col = rows[k][1]; yk = y[k]
            y = [(y[i] * p - col[i] * yk) // q if i != k else yk for i in range(m)]
        return y
    y = [g[i] * u[i] for i in order]
    for step in range(steps):
        z = solve_scaled(y); c = gcd(*z)
        if not c: return finish([], act, low, high)
        z = [v // c for v in z]
        if step < steps - 1: y = [g[i] * z[pos] for pos, i in enumerate(order)]
    u = [0] * m
    for pos, i in enumerate(order): u[i] = z[pos]
    return finish(u, act, low, high)
def oracle(draws, low, high, steps=STEPS):
    """A plain form in fractions, for checking: M = L D L' from the last number upwards, two triangular solves a step."""
    act, g, M, u = system(draws, low, high); m = len(act)
    if not act or u is None or not any(u): return finish([], act, low, high)
    order = list(range(m - 1, -1, -1))                       # the elimination runs in the opposite order to route 1
    A = [[F(M[a][b]) for b in order] for a in order]; L = [[F(0)] * m for _ in range(m)]; D = [F(0)] * m
    for j in range(m):
        D[j] = A[j][j] - sum(L[j][r] * L[j][r] * D[r] for r in range(j)); L[j][j] = F(1)
        for i in range(j + 1, m): L[i][j] = (A[i][j] - sum(L[i][r] * L[j][r] * D[r] for r in range(j))) / D[j]
    u = [F(x) for x in u]
    for _ in range(steps):
        b = [g[i] * u[i] for i in order]; y = [F(0)] * m
        for i in range(m): y[i] = b[i] - sum(L[i][r] * y[r] for r in range(i))
        z = [F(0)] * m
        for i in range(m - 1, -1, -1): z[i] = y[i] / D[i] - sum(L[r][i] * z[r] for r in range(i + 1, m))
        new = [F(0)] * m
        for pos, i in enumerate(order): new[i] = z[pos]
        big = max(abs(x) for x in new)
        if big == 0: u = new; break
        u = [x / big for x in new]
    return finish(u, act, low, high)
def law(S, a):
    """The balance law's weight of a set: (1 + sum a) / prod (1 + a): det(L[S,S]) for L = D + v v', up to a constant."""
    return (1 + sum(a[i] for i in S)) / prod(1 + a[i] for i in S)
if __name__ == '__main__':
    # Toy B (hand): k = 2 from 1..6; every draw holds one of {1, 2} and one of {3, 4, 5, 6}, each of the 8 pairings in turn.
    toy_b = [[x, y] for _ in range(2) for x in (1, 2) for y in (3, 4, 5, 6)]
    print('toy B (rivals 1, 2):', {j: str(s) for j, s in route1(toy_b, 1, 6).items()}, 'routes and plain form agree', route1(toy_b, 1, 6) == route2(toy_b, 1, 6) == oracle(toy_b, 1, 6))
    toy_s = [[x, y] for _ in range(4) for x in (1, 2) for y in (3, 4)]
    print('toy S (all alike):', {j: str(s) for j, s in route1(toy_s, 1, 4).items()}, 'routes and plain form agree', route1(toy_s, 1, 4) == route2(toy_s, 1, 4) == oracle(toy_s, 1, 4))
    # The law itself, by enumeration (3 of 6): it sums to its closed form, and its least-variance attribute is a.
    a = [F(1, 8), F(1, 8), F(1, 8), F(-1, 8), F(-1, 8), F(-1, 8)]; sets = list(combinations(range(6), 3))
    Z = sum(law(S, a) for S in sets); d = [1 / (1 + x) for x in a]
    def e(k, xs):
        p = [F(1)] + [F(0)] * k
        for x in xs:
            for r in range(k, 0, -1): p[r] += x * p[r - 1]
        return p[k]
    closed = e(3, d) + sum(d[i] * a[i] * e(2, d[:i] + d[i + 1:]) for i in range(6))
    tot = lambda S: sum(a[i] for i in S)
    mean = sum(law(S, a) * tot(S) for S in sets) / Z; var = sum(law(S, a) * (tot(S) - mean) ** 2 for S in sets) / Z
    var0 = sum((tot(S)) ** 2 for S in sets) / len(sets) - (sum(tot(S) for S in sets) / len(sets)) ** 2
    print('law, 3 of 6: normaliser by enumeration equals the closed form:', Z == closed, '; variance of the attribute total against fair draws:', str(var / var0), '=', float(var / var0))
    rnd = random.Random(57)
    for (low, high, k, T) in ((1, 35, 7, 104), (1, 35, 7, 450), (1, 47, 7, 237), (1, 35, 7, 1145)):
        d = [rnd.sample(range(low, high + 1), k) for _ in range(T)]
        t = time.time(); r1 = route1(d, low, high); t1 = time.time() - t
        t = time.time(); r2 = route2(d, low, high); t2 = time.time() - t
        r2 = r2 if (T > 450 or r2 == oracle(d, low, high)) else None
        ren = list(range(low, high + 1)); rnd.shuffle(ren); mp = dict(zip(range(low, high + 1), ren))
        r3 = route1([[mp[j] for j in x] for x in d], low, high)
        print(high, k, T, 'routes agree', r1 == r2, f'{t1:.2f}s {t2:.2f}s', 'renaming renames', all(r3[mp[j]] == r1[j] for j in r1), 'distinct scores', len(set(r1.values())))
    if 'worlds' in sys.argv:
        # Invented worlds (7 of 35, 450 earlier draws, one forecast a world; ties among equal scores broken at random).
        def fair(T): return [rnd.sample(range(1, 36), 7) for _ in range(T)]
        def two_group(T):                      # a hidden half of 17 numbers; every draw holds exactly 3 or 4 of them
            perm = rnd.sample(range(1, 36), 35); A, B = perm[:17], perm[17:]
            return [rnd.sample(A, ka) + rnd.sample(B, 7 - ka) for ka in (3 if rnd.random() < 0.6 else 4 for _ in range(T))]
        def rivals(T):                         # a hidden group of 5 numbers; every draw holds exactly one of them
            perm = rnd.sample(range(1, 36), 35); A, B = perm[:5], perm[5:]
            return [rnd.sample(A, 1) + rnd.sample(B, 6) for _ in range(T)]
        def soft(T, kappa=0.13):               # the balance law itself, a = +kappa on 17 hidden numbers, -kappa on 18
            perm = rnd.sample(range(1, 36), 35); a = {j: (kappa if r < 17 else -kappa) for r, j in enumerate(perm)}
            bound = max((1 + kappa * (2 * j - 7)) / ((1 + kappa) ** j * (1 - kappa) ** (7 - j)) for j in range(8)); out = []
            while len(out) < T:
                S = rnd.sample(range(1, 36), 7)
                if rnd.random() < (1 + sum(a[j] for j in S)) / prod(1 + a[j] for j in S) / bound: out.append(S)
            return out
        print('fair draws: mean 1.400, variance 0.922, share of draws with 3 or more hits 0.129')
        for name, make in (('fair', fair), ('two halves kept in balance', two_group), ('five rivals', rivals), ('the balance law, 0.13', soft)):
            res = {'TOP': [], 'WORST': []}; W = 300
            for _ in range(W):
                d = make(451); s = route1(d[:-1], 1, 35); order = sorted(s, key=lambda j: (-s[j], rnd.random()))
                res['TOP'].append(len(set(order[:7]) & set(d[-1]))); res['WORST'].append(len(set(order[-7:]) & set(d[-1])))
            show = lambda v: (round(sum(v) / W, 3), round(sum(x * x for x in v) / W - (sum(v) / W) ** 2, 3), round(sum(x >= 3 for x in v) / W, 3))
            print(name, {k: show(v) for k, v in res.items()}, '(mean, variance, share with 3 or more)')
