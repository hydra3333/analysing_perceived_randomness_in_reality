"""Scratch for R-046 turn 2: the reviewer's candidate A (orthogonal pair memory) checked, placed and tried.

INVENTED DRAWS ONLY: no real draw is read; nothing here is project code or a result of the project.
Run:  python scratch_r046_turn2.py        (about two minutes; numpy only)

1. The identities of turn 1, section 4, exactly (fractions; every legal set of small barrels enumerated).
2. What the kernel K2 is: the degree-2 member of the ladder of overlap kernels (orthogonal polynomials in the
   overlap r under the hypergeometric law); its weights for the real main barrels.
3. How the overlap kernels already installed (E_27's nearest neighbours) spread over that ladder.
4. Planted worlds at Powerball main sizes: successor votes weighted by the degree-1 kernel, by K2, and by E_27's
   rule, against an oracle that knows the planted law.
"""
import itertools
import math
import time
from fractions import Fraction

import numpy as np


def hyper_pmf(n, k):
    """P(r) for the overlap of two independent fair k-sets of n, r = 0 .. k, as Fractions."""
    total = math.comb(n, k)
    return [Fraction(math.comb(k, r) * math.comb(n - k, k - r), total) for r in range(k + 1)]


def k2_of(n, k, r):
    """Turn 1's closed form: K2 = C(r, 2) - a (k - 1) r + b C(k, 2)."""
    a = Fraction(k - 1, n - 2)
    b = Fraction(k * (k - 1), (n - 1) * (n - 2))
    return Fraction(r * (r - 1), 2) - a * (k - 1) * r + b * math.comb(k, 2)


def ladder(n, k):
    """Orthogonal polynomials Z_0 .. Z_m in r under the hypergeometric law (Gram-Schmidt on 1, r, r^2, ...),
    m = min(k, n - k) (the overlap takes m + 1 values), each as its list of values at r = 0 .. k (Fractions; not
    normalised)."""
    pmf = hyper_pmf(n, k)
    out = []
    for d in range(min(k, n - k) + 1):
        v = [Fraction(r) ** d for r in range(k + 1)]
        for z in out:
            c = sum(p * a * b for p, a, b in zip(pmf, v, z)) / sum(p * b * b for p, b in zip(pmf, z))
            v = [a - c * b for a, b in zip(v, z)]
        out.append(v)
    return out


def shares(n, k, weights):
    """The share of a centred overlap weight's variance at each degree 1 .. k (floats)."""
    pmf = hyper_pmf(n, k)
    z = ladder(n, k)
    parts = []
    for d in range(1, len(z)):
        norm = sum(p * b * b for p, b in zip(pmf, z[d]))
        c = sum(p * Fraction(w) * b for p, w, b in zip(pmf, weights, z[d]))
        parts.append(float(c * c / norm))
    total = sum(parts)
    return [p / total for p in parts] if total else parts


# ------------------------------------------------------------------------------------------------ section 1
def section_1():
    print('1. THE IDENTITIES OF TURN 1, SECTION 4, EXACTLY (every legal set enumerated; fractions)')
    for n, k in ((6, 2), (6, 3), (7, 3), (8, 4), (7, 5)):
        sets = [frozenset(c) for c in itertools.combinations(range(n), k)]
        a = Fraction(k - 1, n - 2)
        b = Fraction(k * (k - 1), (n - 1) * (n - 2))
        pairs = list(itertools.combinations(range(n), 2))

        def h(D, i, j):
            xi, xj = int(i in D), int(j in D)
            return xi * xj - a * (xi + xj) + b

        H = {D: [h(D, i, j) for i, j in pairs] for D in sets}
        mean_ok = all(sum(H[D][q] for D in sets) == 0 for q in range(len(pairs)))
        linear_ok = all(sum(H[D][q] for D in sets if l in D) == 0 for q in range(len(pairs)) for l in range(n))
        rows_ok = all(sum(h(D, i, j) for j in range(n) if j != i) == 0 for D in sets for i in range(n))
        kernel_ok = all(sum(x * y for x, y in zip(H[A], H[B])) == k2_of(n, k, len(A & B)) for A in sets for B in sets)
        pmf = hyper_pmf(n, k)
        vals = [k2_of(n, k, r) for r in range(k + 1)]
        orth = (sum(p * v for p, v in zip(pmf, vals)), sum(p * v * r for r, (p, v) in enumerate(zip(pmf, vals))))
        z2 = ladder(n, k)[2]
        ratio = {vals[r] / z2[r] for r in range(k + 1) if z2[r] != 0}
        same = len(ratio) == 1 and all((z2[r] == 0) == (vals[r] == 0) for r in range(k + 1))
        gram = np.array([[float(k2_of(n, k, len(A & B))) for B in sets] for A in sets])
        eig = np.linalg.eigvalsh(gram)
        top = eig[eig > 1e-9]
        print('  n %d k %d (%d sets): E h = 0 %s; E[x_l h_ij] = 0 for every l %s; rows sum to 0 %s; pair dot = closed'
              ' form in r %s' % (n, k, len(sets), mean_ok, linear_ok, rows_ok, kernel_ok))
        print('      K2 against 1 and against r under the overlap law: %s, %s; K2 is a multiple of the degree-2 ladder'
              ' polynomial: %s' % (orth[0], orth[1], same))
        print('      the Gram matrix of K2 over all sets: %d equal non-zero eigenvalues (%.6f to %.6f), the rest'
              ' nought; C(n,2) - n = %d' % (len(top), top.min(), top.max(), math.comb(n, 2) - n))
    # the reviewer's toy law on n 7, k 3: u(A) = (x0 - x1)(x2 - x3), v(B) = x4 - x5, P(B|A) = (1 + eps u v)/C(n,k)
    n, k, eps = 7, 3, Fraction(1, 2)
    sets = [frozenset(c) for c in itertools.combinations(range(n), k)]
    size = len(sets)
    u = {A: (int(0 in A) - int(1 in A)) * (int(2 in A) - int(3 in A)) for A in sets}
    v = {B: int(4 in B) - int(5 in B) for B in sets}
    P = {(A, B): (1 + eps * u[A] * v[B]) / size for A in sets for B in sets}
    rows = all(sum(P[A, B] for B in sets) == 1 for A in sets)
    positive = all(p >= 0 for p in P.values())
    stationary = all(sum(P[A, B] for A in sets) == 1 for B in sets)
    p = Fraction(k, n)
    lag = max(abs(sum(P[A, B] * (int(i in A) - p) * (int(j in B) - p) for A in sets for B in sets) / size)
              for i in range(n) for j in range(n))
    a = Fraction(k - 1, n - 2)
    b = Fraction(k * (k - 1), (n - 1) * (n - 2))

    def h(D, i, j):
        xi, xj = int(i in D), int(j in D)
        return xi * xj - a * (xi + xj) + b

    span = all(u[A] == h(A, 0, 2) - h(A, 0, 3) - h(A, 1, 2) + h(A, 1, 3) for A in sets)
    # the population field of candidate A for a query Q: sum_A (1/size) K2(Q, A) sum_B P(B|A) (x_j(B) - p)
    field = {Q: [sum(k2_of(n, k, len(Q & A)) * P[A, B] * (int(j in B) - p) for A in sets for B in sets) / size
                 for j in range(n)] for Q in sets}
    consts = {field[Q][4] / u[Q] for Q in sets if u[Q] != 0}
    shape = all(field[Q][j] == 0 for Q in sets for j in (0, 1, 2, 3, 6)) and all(
        field[Q][4] == -field[Q][5] for Q in sets) and all(field[Q][4] == 0 for Q in sets if u[Q] == 0)
    print('  the toy law (n 7, k 3, eps 1/2): rows sum to 1 %s; no negative mass %s; the fair law is stationary %s;'
          % (rows, positive, stationary))
    print('      largest lag-one covariance between any two single numbers: %s; u = h02 - h03 - h12 + h13 %s'
          % (lag, span))
    print('      the expected field of candidate A at a query Q is nought except at numbers 4 and 5, opposite there,'
          ' and proportional to u(Q): %s (the constant: %s)' % (shape and len(consts) == 1, sorted(consts)))


# ------------------------------------------------------------------------------------------------ section 2
def section_2():
    print()
    print('2. WHAT K2 IS: THE DEGREE-2 RUNG OF THE LADDER OF OVERLAP KERNELS; ITS WEIGHTS')
    for name, n, k in (('Powerball main', 35, 7), ('Oz Lotto main', 47, 7)):
        pmf = hyper_pmf(n, k)
        vals = [k2_of(n, k, r) for r in range(k + 1)]
        z = ladder(n, k)
        ratio = {vals[r] / z[2][r] for r in range(k + 1)}
        var = sum(p * v * v for p, v in zip(pmf, vals))
        print('  %s (n %d, k %d): K2 is %s times the degree-2 ladder polynomial at every r: %s'
              % (name, n, k, sorted(ratio)[0], len(ratio) == 1))
        print('      r:                  ' + '  '.join('%8d' % r for r in range(k + 1)))
        print('      chance of r:        ' + '  '.join('%8.5f' % float(p) for p in pmf))
        print('      weight K2(r):       ' + '  '.join('%8.3f' % float(v) for v in vals))
        print('      share of variance:  ' + '  '.join('%8.3f' % float(p * v * v / var) for p, v in zip(pmf, vals)))
        dims = [math.comb(n, d) - math.comb(n, d - 1) for d in range(1, 4)]
        print('      dimensions of the degree-1, 2, 3 spaces of functions of a set: %d, %d, %d' % tuple(dims))


# ------------------------------------------------------------------------------------------------ section 3
def section_3():
    print()
    print('3. HOW OVERLAP WEIGHTS ALREADY IN USE SPREAD OVER THE LADDER (share of the centred weight\'s variance at')
    print('   each degree; its square root is the efficiency for a transfer of that degree, against the pure kernel)')
    print('   E_27 keeps the earlier draws at or above the overlap of its 12th (or 3rd) nearest, every tie kept: with')
    print('   some 450 draws of Powerball main that is typically r >= 3 (12) and r >= 4 (3); with some 240 of Oz Lotto')
    print('   main, r >= 2 or 3 (12) and r >= 3 (3).')
    for name, n, k in (('Powerball main', 35, 7), ('Oz Lotto main', 47, 7)):
        print('  %s' % name)
        cases = (('the degree-1 kernel (r)', [r for r in range(k + 1)]),
                 ('K2 (candidate A)', [k2_of(n, k, r) for r in range(k + 1)]),
                 ('1 if r >= 2 (a nearest-neighbour rule)', [int(r >= 2) for r in range(k + 1)]),
                 ('1 if r >= 3 (a nearest-neighbour rule)', [int(r >= 3) for r in range(k + 1)]),
                 ('1 if r >= 4 (a nearest-neighbour rule)', [int(r >= 4) for r in range(k + 1)]),
                 ('2^r (a vote doubling for each number shared)', [2 ** r for r in range(k + 1)]))
        for label, w in cases:
            s = shares(n, k, w)
            print('      %-50s %s' % (label, '  '.join('d%d %.3f' % (d + 1, x) for d, x in enumerate(s[:5]))))


# ------------------------------------------------------------------------------------------------ section 4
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


def pair_form(x, W, a, b):
    """sum over pairs of W_ii' h_ii'(x) for a symmetric W with a zero diagonal (one value a leading index of W)."""
    quad = np.einsum('i,...ik,k->...', x, W, x) / 2
    row = W.sum(axis=-1)                                   # (..., n): sum over i' of W_ii'
    lin = np.einsum('...i,i->...', row, x)                 # sum over pairs of W (x_i + x_i') = sum_i x_i row_i
    tot = W.sum(axis=(-1, -2)) / 2
    return quad - a * lin + b * tot


def make_world(rng, n, k, kind):
    """A function phi(x_prev) -> n numbers (unit standard deviation each under fair draws, by sampling)."""
    p = k / n
    a = (k - 1) / (n - 2)
    b = k * (k - 1) / ((n - 1) * (n - 2))
    if kind == 'fair':
        return lambda x: np.zeros(n)
    if kind == 'repeat':
        raw = lambda x: x - p
    elif kind == 'linear':
        M = rng.normal(size=(n, n))
        raw = lambda x: M @ (x - p)
    elif kind == 'ring pair':
        W = np.zeros((n, n, n))
        for j in range(n):
            i, l = (j - 1) % n, (j + 1) % n
            W[j, i, l] = W[j, l, i] = 1.0
        raw = lambda x: pair_form(x, W, a, b)
    elif kind == 'dense pair':
        W = rng.normal(size=(n, n, n))
        W = W + W.transpose(0, 2, 1)
        for j in range(n):
            np.fill_diagonal(W[j], 0.0)
        raw = lambda x: pair_form(x, W, a, b)
    else:
        raise ValueError(kind)
    sample = []
    for _ in range(4000):
        x = np.zeros(n)
        x[rng.choice(n, size=k, replace=False)] = 1.0
        sample.append(raw(x))
    sd = np.array(sample).std(axis=0)
    sd[sd == 0] = 1.0
    return lambda x: raw(x) / sd


def history(rng, n, k, T, phi, strength, toy_eps=None):
    """T draws as a 0/1 table, each from the product-weight law exp(strength * phi(previous draw)); the toy law of
    turn 1 by rejection when toy_eps is given. Also the planted log-weights each draw was made from."""
    X = np.zeros((T, n))
    theta = np.zeros((T, n))
    X[0, rng.choice(n, size=k, replace=False)] = 1.0
    for t in range(1, T):
        prev = X[t - 1]
        if toy_eps is not None:
            u = (prev[0] - prev[1]) * (prev[2] - prev[3])
            while True:
                x = np.zeros(n)
                x[rng.choice(n, size=k, replace=False)] = 1.0
                if rng.random() * (1 + abs(toy_eps)) < 1 + toy_eps * u * (x[4] - x[5]):
                    break
            X[t] = x
            theta[t, 4], theta[t, 5] = toy_eps * u, -toy_eps * u
        else:
            theta[t] = strength * phi(prev)
            X[t, law_draw(rng, np.exp(theta[t]), k)] = 1.0
    return X, theta


def top_hits(rng, scores, target, k):
    order = np.lexsort((rng.random(len(scores)), -scores))
    return target[order[:k]].sum(), target[order[-k:]].sum()


def votes(rng, X, n, k, first):
    """For every target from `first`: the TOP and WORST tickets' hits of each successor vote.

    The query is the last earlier draw Q = D_(t-1). Every earlier hand-on D_u -> D_(u+1) with u + 1 <= t - 2 votes
    its successor's centred indicator with a weight that depends on |Q and D_u| only (turn 1, section 4.2: the
    hand-on into the query is left out)."""
    T = len(X)
    p = k / n
    R = (X @ X.T).astype(int)
    w1 = np.arange(k + 1) - k * k / n
    w2 = np.array([float(k2_of(n, k, r)) for r in range(k + 1)])
    Y = X[1:] - p
    out = {name: [0.0, 0.0] for name in ('degree 1', 'K2 (candidate A)', 'E_27 rule, 12', 'E_27 rule, 3')}
    count = 0
    for t in range(first, T):
        q = t - 1
        r = R[q, :q - 1]                                   # overlaps with D_0 .. D_(q-2)
        succ = Y[:q - 1]                                   # their successors D_1 .. D_(q-1), centred
        fields = {'degree 1': w1[r] @ succ, 'K2 (candidate A)': w2[r] @ succ}
        for name, least in (('E_27 rule, 12', 12), ('E_27 rule, 3', 3)):
            edge = np.sort(r)[-least]                      # the overlap of the least-th nearest: every tie kept
            near = r >= edge
            fields[name] = succ[near].mean(axis=0) - succ.mean(axis=0)
        for name, field in fields.items():
            a, b = top_hits(rng, field, X[t], k)
            out[name][0] += a
            out[name][1] += b
        count += 1
    return {name: (a / count, b / count) for name, (a, b) in out.items()}, count


def section_4():
    print()
    print('4. PLANTED WORLDS, Powerball main sizes (n 35, k 7), 452 draws, targets from the 105th; every draw exactly')
    print('   from a product-weight law whose log-weights are strength x a function of the previous draw only (each')
    print('   number\'s function scaled to unit standard deviation under fair draws). Mean hits a draw of the TOP')
    print('   ticket less chance (1.400), +/- its standard error over the histories; in brackets the WORST ticket\'s.')
    print('   The oracle ranks by the planted log-weights themselves: the most any method could get.')
    n, k, T, first = 35, 7, 452, 104
    rng = np.random.default_rng(4602)
    worlds = (('fair', 'fair', 0.0, None), ('repeat the last draw, 0.20', 'repeat', 0.20, None),
              ('dense linear lag (degree 1), 0.20', 'linear', 0.20, None),
              ('ring pair (degree 2), 0.20', 'ring pair', 0.20, None),
              ('ring pair (degree 2), 0.40', 'ring pair', 0.40, None),
              ('dense pair (degree 2), 0.20', 'dense pair', 0.20, None),
              ('dense pair (degree 2), 0.40', 'dense pair', 0.40, None),
              ('dense pair (degree 2), 0.80', 'dense pair', 0.80, None),
              ('the toy law of turn 1, eps 1 (its largest)', 'fair', 0.0, 1.0))
    names = ('oracle', 'degree 1', 'K2 (candidate A)', 'E_27 rule, 12', 'E_27 rule, 3')
    print('   %-44s %s' % ('world, strength', '  '.join('%-22s' % x for x in names)))
    for label, kind, strength, toy in worlds:
        histories = 40
        got = {name: [] for name in names}
        for _ in range(histories):
            phi = make_world(rng, n, k, kind)
            X, theta = history(rng, n, k, T, phi, strength, toy)
            res, count = votes(rng, X, n, k, first)
            for name, pair in res.items():
                got[name].append(pair)
            a = b = 0.0
            for t in range(first, T):
                x, y = top_hits(rng, theta[t], X[t], k)
                a += x
                b += y
            got['oracle'].append((a / count, b / count))
        cells = []
        for name in names:
            arr = np.array(got[name]) - k * k / n
            se = arr.std(axis=0, ddof=1) / math.sqrt(histories)
            cells.append('%+.3f+/-%.3f (%+.3f)' % (arr[:, 0].mean(), se[0], arr[:, 1].mean()))
        print('   %-44s %s' % (label, '  '.join('%-22s' % c for c in cells)), flush=True)
    print('   For scale: one ticket over the 348 targets of one history has a standard error of about 0.051 hits a')
    print('   draw, so a mean excess of 0.10 a draw is about Z = 2 for one history.')


if __name__ == '__main__':
    start = time.perf_counter()
    section_1()
    section_2()
    section_3()
    section_4()
    print()
    print('[%.0f s]' % (time.perf_counter() - start))
