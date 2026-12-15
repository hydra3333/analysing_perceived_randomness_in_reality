"""Scratch for Claude's R-040 turn 3 draft: three checks prompted by the reviewer's answers to Q1 to Q5.

INVENTED DRAWS ONLY: no real draw is read, and nothing here is project code or a result of the project.

    python scratch_r040_turn3_checks.py
"""
import math

import numpy as np

from scratch_r040_turn2_checks import fair, relax, probes, cg3_marginals

R_LANES = 4
SIZE = 1 << R_LANES
POP = np.array([bin(z).count('1') for z in range(SIZE)])
XOR = np.array([[z ^ b for z in range(SIZE)] for b in range(SIZE)])       # XOR[b][z] = z ^ b


def table(columns, k):
    """B[i][a][z]: the number of ways to choose a of the numbers i.. with syndrome z."""
    n = len(columns)
    B = np.zeros((n + 1, k + 1, SIZE), dtype=np.int64)
    B[n, 0, 0] = 1
    for i in range(n - 1, -1, -1):
        B[i] = B[i + 1]
        B[i, 1:] += B[i + 1, :-1][:, XOR[columns[i]]]
    return B


def law_draw(rng, columns, k, beta):
    """One legal set drawn exactly from P(S) proportional to exp(beta (r - 2 popcount(syndrome)))."""
    n = len(columns)
    B = table(columns, k)
    w = np.exp(beta * (R_LANES - 2 * POP))
    p = B[0, k] * w
    z = int(rng.choice(SIZE, p=p / p.sum()))
    out, a = [], k
    for i in range(n):
        if a == 0:
            break
        take = B[i + 1, a - 1, z ^ columns[i]] / B[i, a, z]
        if rng.random() < take:
            out.append(i)
            z ^= columns[i]
            a -= 1
    return out


def marginals(columns, k, beta):
    w = np.exp(beta * (R_LANES - 2 * POP))
    Z = float((table(columns, k)[0, k] * w).sum())
    by_column = {}
    for b in set(columns):
        rest = list(columns)
        rest.remove(b)
        C = table(rest, k - 1)[0, k - 1]
        by_column[b] = float((C * w[XOR[b]]).sum()) / Z
    return np.array([by_column[b] for b in columns])


def moments(columns, k):
    C = table(columns, k)[0, k].astype(float)
    F = R_LANES - 2 * POP
    mu = (C * F).sum() / C.sum()
    return mu, (C * (F - mu) ** 2).sum() / C.sum()


def run_cg3():
    print('CG3 IN ITS OWN WORLD: every draw made exactly by the four-lane syndrome law at the strength shown')
    rng = np.random.default_rng(204005)
    # the routines against the turn 2 scratch, and the reviewer's counterexample
    cols = [int(v) for v in rng.integers(0, SIZE, size=35)]
    a = marginals(cols, 7, 0.7)
    b = np.array(cg3_marginals(cols, 7, 4, 0.7)[0])
    print(f'  numpy route against the turn 2 route: largest difference {np.abs(a - b).max():.1e}; sum {a.sum():.12f}')
    cols = [0] * 35
    cols[14] = 15
    for beta in (1.0, -1.0):
        p = marginals(cols, 7, beta)
        print(f'  the reviewer\'s counterexample (number 14 alone holds 1111), strength {beta:+.0f}: p14 = {p[14]:.12f}, others '
              f'{p[0]:.10f}, best seven expect {np.sort(p)[::-1][:7].sum():.7f} hits '
              f'(reviewer: {"0.000083858624, 0.2058798865, 1.4411592" if beta > 0 else "0.9986599476, 0.1765100015, 2.05771996"})')
    for label, (n, k, T) in {'PB main': (35, 7, 452), 'Oz main': (47, 7, 239)}.items():
        for beta in (0.25, 1.0, -1.0):
            oracle, hits, zs, distinct, weight = [], [], [], [], []
            for _ in range(12):
                masks = np.zeros((R_LANES, n), dtype=int)
                G = V = 0.0
                for s in range(T):
                    columns = [int(sum(masks[lane, j] << lane for lane in range(R_LANES))) for j in range(n)]
                    draw = law_draw(rng, columns, k, beta)
                    if s >= 104:
                        p = marginals(columns, k, beta)
                        order = np.argsort(-p, kind='stable')
                        oracle.append(p[order[:k]].sum())
                        tied = rng.permutation(n)                      # ties broken at random, fairly
                        top = sorted(range(n), key=lambda j: (-round(p[j], 12), tied[j]))[:k]
                        hits.append(len(set(top) & set(draw)))
                        mu, v = moments(columns, k)
                        z = 0
                        for j in draw:
                            z ^= columns[j]
                        G += (R_LANES - 2 * POP[z]) - mu
                        V += v
                    masks[s % R_LANES, draw] ^= 1
                zs.append(G / math.sqrt(V))
                distinct.append(len(set(columns)))
                weight.append(masks.sum() / (R_LANES * n))
            fair_hits = k * k / n
            print(f'  {label}, strength {beta:+.2f}: the set-level evidence z = {np.mean(zs):+.1f} (sd {np.std(zs):.1f}); best {k} by '
                  f'the law\'s own exact chances expect {np.mean(oracle):.4f} hits a draw (fair {fair_hits:.4f}: '
                  f'{100 * (np.mean(oracle) / fair_hits - 1):+.2f}%); hits realised {np.mean(hits):.4f} (+/- '
                  f'{np.std(hits) / math.sqrt(len(hits)):.4f}); at the end: share of mask bits set {np.mean(weight):.2f}, distinct '
                  f'columns {np.mean(distinct):.1f}')


def run_cg2():
    print('CG2: the stable state depends on the lifetime counts alone (the reviewer\'s point)')
    rng = np.random.default_rng(204006)
    same = same_probe = 0
    for n, k, T in ((35, 7, 452), (20, 1, 452), (47, 7, 239)):
        for _ in range(20):
            draws = fair(rng, n, k, T)
            h = [0] * n
            for d in draws:
                for i in d:
                    h[i] += 1
                h, _ = relax(h)
            g = [0] * n
            for d in [draws[i] for i in rng.permutation(T)]:
                for i in d:
                    g[i] += 1
                g, _ = relax(g)
            N = [0] * n
            for d in draws:
                for i in d:
                    N[i] += 1
            b, _ = relax(N)
            same += (h == g == b)
            same_probe += probes(h) == probes(b)
    print(f'  draw by draw, the same draws in a shuffled order, and the lifetime counts stabilised at once: equal final heights in '
          f'{same} of 60 invented histories; equal probes in {same_probe} of 60')
    # how much of the probe is explained by the number's own lifetime count?
    for n, k, T in ((35, 7, 452),):
        rs = []
        for _ in range(60):
            N = [0] * n
            for d in fair(rng, n, k, T):
                for i in d:
                    N[i] += 1
            a = np.array(probes(relax(N)[0]))
            if a.std() > 0:
                rs.append(np.corrcoef(a, np.array(N))[0, 1])
        print(f'  PB main: correlation of the probe with the number\'s own lifetime count: mean {np.mean(rs):+.3f} (sd {np.std(rs):.3f})')


def run_sampler():
    """The exact sampler against the law itself, by enumeration; and the one odd row of run_cg3 repeated."""
    import itertools
    rng = np.random.default_rng(7)
    cols = [0, 1, 2, 3, 4, 7, 7, 5, 9, 15]
    k, beta, N = 3, 0.8, 200000
    sets = list(itertools.combinations(range(len(cols)), k))
    w = []
    for S in sets:
        z = 0
        for j in S:
            z ^= cols[j]
        w.append(math.exp(beta * (R_LANES - 2 * POP[z])))
    p = np.array(w) / sum(w)
    count = {S: 0 for S in sets}
    for _ in range(N):
        count[tuple(law_draw(rng, cols, k, beta))] += 1
    obs = np.array([count[S] for S in sets])
    print(f'THE SAMPLER: {N} sets drawn from an invented state of 10 numbers, 3 at a time, against the law by enumeration: '
          f'chi-square {((obs - N * p) ** 2 / (N * p)).sum():.1f} on {len(sets) - 1} degrees of freedom')
    rng = np.random.default_rng(99)
    n, k, T, beta = 47, 7, 239, 1.0
    hits, oracle = [], []
    for _ in range(40):
        masks = np.zeros((R_LANES, n), dtype=int)
        for s in range(T):
            columns = [int(sum(masks[lane, j] << lane for lane in range(R_LANES))) for j in range(n)]
            draw = law_draw(rng, columns, k, beta)
            if s >= 104:
                pm = marginals(columns, k, beta)
                tied = rng.permutation(n)
                top = sorted(range(n), key=lambda j: (-round(pm[j], 12), tied[j]))[:k]
                hits.append(len(set(top) & set(draw)))
                oracle.append(np.sort(pm)[::-1][:k].sum())
            masks[s % R_LANES, draw] ^= 1
    print(f'  Oz main, strength +1.00, again with another seed and 40 histories: expect {np.mean(oracle):.4f}; hits realised '
          f'{np.mean(hits):.4f} (+/- {np.std(hits) / math.sqrt(len(hits)):.4f})')


if __name__ == '__main__':
    run_cg2()
    run_cg3()
    run_sampler()
