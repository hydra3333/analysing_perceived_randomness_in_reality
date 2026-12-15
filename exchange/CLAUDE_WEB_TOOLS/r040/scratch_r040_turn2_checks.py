"""Scratch for Claude's R-040 turn 2 challenge of the reviewer's four turn 1 ideas (CG1 to CG4).

INVENTED DRAWS ONLY: no real draw is read, and nothing here is project code or a result of the project.
Barrel sizes are the games' (35 and 7, 20 and 1, 47 and 7); history lengths (452, 452, 239) are round choices.

    python scratch_r040_turn2_checks.py            every section (some minutes)
    python scratch_r040_turn2_checks.py cg2 cg4    the named sections only
"""
import itertools
import math
import sys
import time
from fractions import Fraction

import numpy as np

BARRELS = {'PB main': (35, 7, 452), 'PB ball': (20, 1, 452), 'Oz main': (47, 7, 239)}


def fair(rng, n, k, T):
    return [sorted(rng.choice(n, size=k, replace=False).tolist()) for _ in range(T)]


def tilted(rng, n, k, weights):
    """k numbers, one after another without replacement, chance in proportion to weights (a planted world)."""
    w = np.array(weights, dtype=float)
    out = []
    for _ in range(k):
        j = int(rng.choice(n, p=w / w.sum()))
        out.append(j)
        w[j] = 0.0
    return sorted(out)


def corr(u, v):
    return float(u @ v / math.sqrt((u @ u) * (v @ v)))


# ---------------------------------------------------------------------------------------------- CG1: reflections
def d_of(draw, n, k):
    d = np.full(n, -k / n)
    d[draw] = 1 - k / n
    return d


def cg1_field(draws, n, k, m=None):
    """The field for the next target: probe = the last draw; product over the older draws (the last m, or all).
    By vectors only: R d applies H_1 first, R^T d applies H_m first; no matrix is formed."""
    probe = d_of(draws[-1], n, k)
    older = draws[:-1] if m is None else draws[-1 - m:-1]
    norm = k * (1 - k / n)
    forward = probe.copy()
    for dr in older:
        d = d_of(dr, n, k)
        forward -= 2 * d * (d @ forward) / norm
    backward = probe.copy()
    for dr in reversed(older):
        d = d_of(dr, n, k)
        backward -= 2 * d * (d @ backward) / norm
    return forward - backward


def cg1_matrix(draws, n, k):
    """The paper's own form: explicit dense reflections."""
    R = np.eye(n)
    for draw in draws[:-1]:
        d = d_of(draw, n, k)
        R = (np.eye(n) - 2 * np.outer(d, d) / (d @ d)) @ R
    return (R - R.T) @ d_of(draws[-1], n, k)


def cg1_exact(draws, n, k):
    """Whole numbers only. With u = n d (entries n-k and -k), H = I - (two/den) u u^T, two/den = 2/(n k (n-k)) in
    lowest terms. M = den^m R is carried as whole numbers. Returns (f times den^m times n, den, m)."""
    two, den = 2, n * k * (n - k)
    g = math.gcd(two, den)
    two, den = two // g, den // g
    M = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    for draw in draws[:-1]:
        u = [-k] * n
        for i in draw:
            u[i] = n - k
        row = [sum(u[i] * M[i][j] for i in range(n)) for j in range(n)]
        M = [[den * M[i][j] - two * u[i] * row[j] for j in range(n)] for i in range(n)]
    u = [-k] * n
    for i in draws[-1]:
        u[i] = n - k
    f = [sum((M[i][j] - M[j][i]) * u[j] for j in range(n)) for i in range(n)]
    return f, den, len(draws) - 1


def cg1_z(draws, n, k, m, first=104):
    """z = G / sqrt(V) of the field over a history (fair draws: mean 0, sd 1)."""
    c = k * (n - k) / (n * (n - 1))
    G = V = 0.0
    if m is None:
        R = np.eye(n)
        for t in range(2, len(draws)):
            d = d_of(draws[t - 2], n, k)
            R = R - 2 * np.outer(d, d @ R) / (d @ d)
            if t >= first:
                f = (R - R.T) @ d_of(draws[t - 1], n, k)
                G += f[draws[t]].sum()
                V += c * (f @ f)
    else:
        for t in range(first, len(draws)):
            f = cg1_field(draws[:t], n, k, m)
            G += f[draws[t]].sum()
            V += c * (f @ f)
    return G / math.sqrt(V) if V > 0 else 0.0


def cg1_world(rng, n, k, T, kind, strength):
    draws = [fair(rng, n, k, 1)[0], fair(rng, n, k, 1)[0]]
    hot = np.zeros(n)
    hot[:n // 5] = 1
    R = np.eye(n)
    while len(draws) < T:
        f = np.zeros(n)
        if kind == 'repeat the last draw':
            f[draws[-1]] = 1
        elif kind == 'repeat two back, avoid the last':
            f[draws[-2]] += 1
            f[draws[-1]] -= 1
        elif kind == 'hot numbers':
            f = hot
        elif kind == 'its own two-reflection form':
            f = cg1_field(draws, n, k, 2)
            f = f / (np.abs(f).max() or 1.0)
        elif kind == 'its own whole-history form':
            d = d_of(draws[-2], n, k)
            R = R - 2 * np.outer(d, d @ R) / (d @ d)
            f = (R - R.T) @ d_of(draws[-1], n, k)
            f = f / (np.abs(f).max() or 1.0)
        draws.append(tilted(rng, n, k, np.exp(strength * f)))
    return draws


def run_cg1():
    rng = np.random.default_rng(204001)
    print('CG1 REFLECTIONS')
    toy = [[0, 1], [1, 2], [2, 3], [0, 4]]
    f, den, m = cg1_exact(toy, 5, 2)
    print('  the paper\'s toy, by whole numbers:', [str(Fraction(v, den ** m * 5)) for v in f],
          '(paper: -20/27 -5/27 10/27 -5/27 20/27); dense form times 27:', np.round(cg1_matrix(toy, 5, 2) * 27, 9).tolist())
    bad = 0
    for _ in range(200):
        dr = fair(rng, 35, 7, 3)
        a, b, d = (d_of(x, 35, 7) for x in dr)
        bad += not np.allclose(4 * (a @ b) * (b * (a @ d) - a * (b @ d)) / (d @ d) ** 2, cg1_field(dr, 35, 7, 2))
    print('  two reflections (a the older, b the later, d the probe): f = 4 (a.b) [ b (a.d) - a (b.d) ] / (d.d)^2 :',
          200 - bad, 'of 200 invented cases')
    for label, (n, k, T) in BARRELS.items():
        draws = fair(rng, n, k, T)
        a = cg1_field(draws, n, k)
        t0 = time.time()
        f, den, m = cg1_exact(draws, n, k)
        took = time.time() - t0
        exact = np.array([float(Fraction(v, den ** m * n)) for v in f])
        alt = [list(d) for d in draws]
        alt[9][0] = [j for j in range(n) if j not in alt[9]][0]
        rep = [list(d) for d in draws]
        rep[9] = fair(rng, n, k, 1)[0]
        cors, prev = [], None
        for t in range(T - 60, T):
            ft = cg1_field(draws[:t], n, k)
            if prev is not None:
                cors.append(corr(prev, ft))
            prev = ft
        print(f'  {label}, {T} draws: vectors = dense form {np.allclose(a, cg1_matrix(draws, n, k))}; whole-number pass '
              f'{took:.1f} s, largest whole number {max(abs(v) for v in f).bit_length()} bits; floats differ from the exact '
              f'field by at most {np.abs(exact - a).max():.1e} (largest entry {np.abs(exact).max():.2f})')
        print(f'      the last draw\'s own numbers\' scores sum to {a[draws[-1]].sum():.1e}; field after one number of draw 10 '
              f'is changed: correlation {corr(a, cg1_field(alt, n, k)):.3f} with the field before; after draw 10 is replaced: '
              f'{corr(a, cg1_field(rep, n, k)):.3f}; successive targets\' fields: correlation mean {np.mean(cors):+.3f}, sd '
              f'{np.std(cors):.3f}')
    n, k = 35, 7
    for m in (5, 20, 60, 150, 450):
        tr = []
        for _ in range(40):
            R = np.eye(n)
            for draw in fair(rng, n, k, m):
                d = d_of(draw, n, k)
                R = R - 2 * np.outer(d, d @ R) / (d @ d)
            tr.append(np.trace(R) - 1)
        print(f'  PB main, a product of {m:3d} reflections: trace on the 34 dimensions across the all-ones vector: mean '
              f'{np.mean(tr):+6.2f}, sd {np.std(tr):.2f} (34 at the start; an orthogonal matrix drawn uniformly: mean 0, sd 1)')
    print('  What does it see? z over a history of 452 invented PB-main draws, 40 histories a world (fair: mean 0, sd 1)')
    for kind, strength in (('fair', 0.0), ('repeat the last draw', 0.4), ('repeat two back, avoid the last', 0.4),
                           ('hot numbers', 0.4), ('its own two-reflection form', 0.6), ('its own whole-history form', 0.6)):
        rows = {None: [], 2: [], 8: [], 30: []}
        for _ in range(40):
            draws = fair(rng, n, k, 452) if kind == 'fair' else cg1_world(rng, n, k, 452, kind, strength)
            for m in rows:
                rows[m].append(cg1_z(draws, n, k, m))
        print(f'    {kind:32s} ' + '; '.join(f'{"whole" if m is None else "last %d" % m}: {np.mean(v):+6.2f} (sd {np.std(v):.2f})'
                                            for m, v in rows.items()))


# ---------------------------------------------------------------------------------------------- CG2: sandpile
def relax(h, counts=None):
    h = list(h)
    n = len(h)
    total = 0
    stack = [i for i in range(n) if h[i] >= 3]
    while stack:
        i = stack.pop()
        while h[i] >= 3:
            h[i] -= 3
            total += 1
            if counts is not None:
                counts[i] += 1
            for j in ((i - 1) % n, (i + 1) % n):
                h[j] += 1
                if h[j] >= 3:
                    stack.append(j)
    return h, total


def probes(h):
    return [relax([v + (i == j) for i, v in enumerate(h)])[1] for j in range(len(h))]


def cg2_closed(h, j):
    """The probe without any toppling: the length of the unbroken run of height-2 sites holding site j."""
    n = len(h)
    if h[j] != 2:
        return 0
    if all(v == 2 for v in h):
        return n
    run = 1
    i = (j + 1) % n
    while h[i] == 2:
        run += 1
        i = (i + 1) % n
    i = (j - 1) % n
    while h[i] == 2:
        run += 1
        i = (i - 1) % n
    if run == n - 1 and 1 in h:          # the one other site, at height 1, is fed from both ends and topples too
        return n
    return run


def run_cg2():
    rng = np.random.default_rng(204002)
    print('CG2 SANDPILE')
    print('  the paper\'s fixture (2,2,0,2,0): probes', probes((2, 2, 0, 2, 0)), '(paper: 2 2 0 1 0)')
    bad = total = 0
    for n in range(3, 11):
        for h in itertools.product(range(3), repeat=n):
            for j in range(n):
                total += 1
                bad += relax([v + (i == j) for i, v in enumerate(h)])[1] != cg2_closed(h, j)
    print(f'  closed form (run of full sites, with its one exception) against toppling, every stable state of rings of 3 to '
          f'10 sites: {total - bad} of {total} probes equal')
    for label, (n, k, T) in BARRELS.items():
        zero, levels, top, rec, twos, per_draw = [], [], [], [], [], []
        lags = (2, 12, 100, T - 5)
        moved = {lag: [] for lag in lags}
        for _ in range(30):
            draws = fair(rng, n, k, T)
            h = [0] * n
            age = np.zeros(n)
            for t, d in enumerate(draws):
                for i in d:
                    h[i] += 1
                h, c = relax(h)
                age += 1
                age[d] = 0
                if t >= 104:
                    per_draw.append(c)
            a = np.array(probes(h))
            zero.append((a == 0).mean())
            levels.append(len(set(a.tolist())))
            top.append(a.max())
            twos.append(np.mean(np.array(h) == 2))
            if a.std() > 0:
                rec.append(np.corrcoef(a, -age)[0, 1])
            for lag in lags:
                alt = [list(d) for d in draws]
                alt[T - lag][0] = [j for j in range(n) if j not in alt[T - lag]][0]
                g = [0] * n
                for e in alt:
                    for i in e:
                        g[i] += 1
                    g, _ = relax(g)
                moved[lag].append((np.mean(np.array(h) != np.array(g)), np.mean(a != np.array(probes(g)))))
        print(f'  {label}: sites at height 2: {np.mean(twos):.2f}; probes equal to 0: {np.mean(zero):.2f}; distinct probe values '
              f'{np.mean(levels):.1f}, largest {np.mean(top):.1f}; topplings a real draw {np.mean(per_draw):.2f}; correlation of '
              f'the probe with the number\'s own recency {np.mean(rec):+.2f}')
        print('      one number of one draw altered; share of heights / of probes that differ at the end: ' +
              '; '.join(f'{lag} draws back {100 * np.mean([m[0] for m in v]):.0f}% / {100 * np.mean([m[1] for m in v]):.0f}%'
                        for lag, v in moved.items()))
    n, k, T = 35, 7, 452
    h = [0] * n
    tau = [0] * n
    N = np.zeros(n)
    for d in fair(rng, n, k, T):
        for i in d:
            h[i] += 1
            N[i] += 1
        h, _ = relax(h, tau)
    A = np.zeros((n, n))
    for i in range(n):
        A[i, (i - 1) % n] = A[i, (i + 1) % n] = 1
    smooth = np.linalg.solve(3 * np.eye(n) - A, N)
    exact = np.allclose(np.linalg.solve(3 * np.eye(n) - A, N - np.array(h)), np.array(tau))
    print(f'  PB main: lifetime topplings = (3I - A)^-1 (lifetime counts - heights): {exact}; topplings less the smoothed counts '
          f'lie in [{(np.array(tau) - smooth).min():.2f}, {(np.array(tau) - smooth).max():.2f}]; the kernel falls by '
          f'{(3 - math.sqrt(5)) / 2:.3f} a step along the ring')


# ---------------------------------------------------------------------------------------------- CG3: syndromes
def cg3_marginals(columns, k, r, beta):
    n = len(columns)

    def counts(cols, size):
        C = [[0] * (1 << r) for _ in range(size + 1)]
        C[0][0] = 1
        for b in cols:
            for a in range(size, 0, -1):
                row, prev = C[a], C[a - 1]
                for z in range(1 << r):
                    row[z] += prev[z ^ b]
        return C

    w = [math.exp(beta * (r - 2 * bin(z).count('1'))) for z in range(1 << r)]
    full = counts(columns, k)[k]
    Z = sum(c * w[z] for z, c in enumerate(full))
    out = []
    for j in range(n):
        C = counts(columns[:j] + columns[j + 1:], k - 1)[k - 1]
        out.append(sum(c * w[z ^ columns[j]] for z, c in enumerate(C)) / Z)
    return out, full


def run_cg3():
    rng = np.random.default_rng(204003)
    print('CG3 SYNDROMES')
    cols = [0, 1, 2, 3, 4, 7, 7, 5]
    m, full = cg3_marginals(cols, 3, 3, math.log(2) / 2)      # weights in the ratio 2^(-popcount), as the paper's
    print('  the paper\'s toy: counts', full, '(paper: 7 7 7 7 7 7 10 4); marginals times 96:', [round(v * 96, 6) for v in m],
          '(paper: 31 33 36 37 36 39 39 37)')
    for label, (n, k, T) in BARRELS.items():
        top = 7 if k > 1 else 4
        rows = {0.25: [], 1.0: [], 3.0: []}
        for _ in range(10):
            masks = [[0] * n for _ in range(4)]
            for s, d in enumerate(fair(rng, n, k, T)):
                for i in d:
                    masks[s % 4][i] ^= 1
            columns = [sum(masks[lane][j] << lane for lane in range(4)) for j in range(n)]
            for beta in rows:
                p = np.sort(np.array(cg3_marginals(columns, k, 4, beta)[0]))[::-1]
                rows[beta].append(((p[0] - p[-1]) / (k / n), p[:top].sum() / (top * k / n) - 1))
        print(f'  {label}: IF the syndrome law were true at the strength shown: spread of the numbers\' chances (greatest less '
              f'least, as a share of k/n) / what the best {top} numbers by the law\'s own exact chances gain over fair: ' +
              '; '.join(f'strength {b}: {100 * np.mean([v[0] for v in r]):.3f}% / {100 * np.mean([v[1] for v in r]):.3f}%'
                        for b, r in rows.items()))


# ---------------------------------------------------------------------------------------------- CG4: envelope
def cg4_first_step(n, k, m, C, L, U, H):
    q = {r: Fraction(math.comb(m, r) * math.comb(n - m, k - r), math.comb(n, k))
         for r in range(max(0, k - (n - m)), min(k, m) + 1)}
    memo = {}

    def g(x):
        return Fraction(n, n + max(L - x, 0, x - U))

    def h(b, x):
        if b == 0:
            return Fraction(1)
        if (b, x) not in memo:
            memo[(b, x)] = sum(q[r] * g(x + n * r - k * m) * h(b - 1, x + n * r - k * m) for r in q)
        return memo[(b, x)]

    return {r: g(C + n * r - k * m) * h(H - 1, C + n * r - k * m) for r in q}, q


def cg4_groups_marginals(n, k, groups, paths, H):
    marg = np.zeros(n)
    for A, path in zip(groups, paths):
        m = len(A)
        w, q = cg4_first_step(n, k, m, path[-1], min(path), max(path), H)
        e = {r: float(q[r] * w[r]) for r in q}                     # beta = 1
        er = sum(e[r] * r for r in e) / sum(e.values())
        for j in range(n):
            marg[j] += (er / m if j in A else (k - er) / (n - m)) / len(groups)
    return marg


def run_cg4():
    rng = np.random.default_rng(204004)
    print('CG4 ENVELOPE')
    w, _ = cg4_first_step(5, 2, 2, 2, -3, 2, 3)
    print('  the paper\'s toy, first-step weights:', {r: str(v) for r, v in w.items()},
          '(paper: 203717/291200, 4618297/9434880, 307793/2477376)')
    for label, (n, k, T) in BARRELS.items():
        groups = [[j for j in range(n) if (j >> bit) & 1] for bit in range(3)]
        asleep = {1: [], 8: []}
        spreads = {1: [], 8: []}
        classes = []
        for _ in range(4):
            paths = [[0] for _ in groups]
            for t, d in enumerate(fair(rng, n, k, T)):
                if t >= 104 and t % 4 == 0:
                    for H in (1, 8):
                        marg = cg4_groups_marginals(n, k, groups, paths, H)
                        s = (marg.max() - marg.min()) / (k / n)
                        spreads[H].append(s)
                        asleep[H].append(s < 0.01)
                        if H == 8:
                            classes.append(len(set(np.round(marg, 12).tolist())))
                for A, path in zip(groups, paths):
                    path.append(path[-1] + n * len(set(d) & set(A)) - k * len(A))
        print(f'  {label}, the paper\'s three bit-groups (sizes {[len(A) for A in groups]}), strength 1: share of targets at which the '
              f'spread of chances is under 1% of k/n: horizon 1: {100 * np.mean(asleep[1]):.0f}%, horizon 8: '
              f'{100 * np.mean(asleep[8]):.0f}%; median spread at horizon 8: {100 * np.median(spreads[8]):.0f}% of k/n; distinct '
              f'score values {np.mean(classes):.1f} of {n} numbers')
    print('  Each number as its own group (m = 1), horizon 8: the score is log weight(drawn) less log weight(not drawn)')
    for label, (n, k, T) in BARRELS.items():
        live, classes, sd, same = [], [], [], []
        for _ in range(6):
            draws = fair(rng, n, k, T)
            f = np.zeros(n)
            counts = np.zeros(n, dtype=int)
            for j in range(n):
                path = [0]
                for d in draws:
                    path.append(path[-1] + (n - k if j in d else -k))
                    counts[j] += j in d
                w, _ = cg4_first_step(n, k, 1, path[-1], min(path), max(path), 8)
                f[j] = math.log(float(w[1])) - math.log(float(w[0]))
            f -= f.mean()
            live.append(np.mean(np.abs(f) > 0.01))
            classes.append(len(set(np.round(f, 9).tolist())))
            sd.append(f.std())
            pairs = [(a, b) for a in range(n) for b in range(a) if counts[a] == counts[b]]
            if pairs:
                same.append(np.mean([abs(f[a] - f[b]) > 1e-9 for a, b in pairs]))
        print(f'    {label}: numbers whose score is more than 0.01 from the mean: {100 * np.mean(live):.0f}%; distinct scores '
              f'{np.mean(classes):.0f} of {n}; sd of scores {np.mean(sd):.2f}; pairs of numbers with EQUAL lifetime counts but '
              f'different scores: {100 * np.mean(same):.0f}%')


if __name__ == '__main__':
    sections = {'cg1': run_cg1, 'cg2': run_cg2, 'cg3': run_cg3, 'cg4': run_cg4}
    for name in (sys.argv[1:] or list(sections)):
        sections[name]()
