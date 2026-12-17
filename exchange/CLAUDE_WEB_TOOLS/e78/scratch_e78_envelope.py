"""Scratch for E_78 v0.1 (record envelope, per number): the feature, two routes, known answers, what it sees.

INVENTED DRAWS ONLY: no real draw is read; nothing here is project code or a result of the project.
Run:  python scratch_e78_envelope.py        (about three minutes; numpy only)

Each number's lifetime surplus is a whole-number walk C (up n - k when drawn, down k when not), with its record low
L and record high U (0 and C included). The feature is F(a, b), a = C - L, b = U - C: the log of the weight of
"drawn next" over "not drawn next", each weight the sum over the fair futures of H draws of the product of a soft
penalty g = n / (n + distance outside [L, U]) at every step. One strength kappa = G / V is fitted over the earlier
origins (G: the centred feature summed over the numbers drawn; V: c times its squares); score = kappa * feature.
"""
import math
import time
from fractions import Fraction

import numpy as np

BARRELS = {'PB main': (35, 7, 452), 'PB ball': (20, 1, 452), 'Oz main': (47, 7, 239)}
MINIMUM = 104


# ------------------------------------------------------------------------------------------------ the feature
def table(n, k, H):
    """Route 1: F[a, b] for a = 0 .. H k and b = 0 .. H (n - k) (states beyond are the same as at the cap), by the
    backward recursion in floats with whole-number step weights (k drawn, n - k not), every state at once."""
    A, B = H * k, H * (n - k)
    a = np.arange(A + 1)[:, None].astype(float)
    b = np.arange(B + 1)[None, :].astype(float)

    def g(x):
        return n / (n + np.maximum(np.maximum(-a - x, x - b), 0.0))

    # h[s][u]: the value with H - s steps to go at the node reached by s steps of which u were up (x = u n - s k)
    h = {(H, u): np.ones((A + 1, B + 1)) for u in range(H + 1)}
    for s in range(H - 1, 0, -1):
        for u in range(s + 1):
            x_up, x_down = (u + 1) * n - (s + 1) * k, u * n - (s + 1) * k
            h[(s, u)] = k * g(x_up) * h[(s + 1, u + 1)] + (n - k) * g(x_down) * h[(s + 1, u)]
    w1 = g(n - k) * h[(1, 1)]
    w0 = g(-k) * h[(1, 0)]
    return np.log(w1) - np.log(w0)


def weights_exact(n, k, H, a, b):
    """The exact first-step weights (w1, w0) as Fractions, by the definition's recursion (the oracle)."""
    memo = {}

    def g(x):
        return Fraction(n, n + max(-a - x, x - b, 0))

    def h(steps, x):
        if steps == 0:
            return Fraction(1)
        if (steps, x) not in memo:
            memo[steps, x] = (k * g(x + n - k) * h(steps - 1, x + n - k)
                              + (n - k) * g(x - k) * h(steps - 1, x - k))
        return memo[steps, x]

    return g(n - k) * h(H - 1, n - k), g(-k) * h(H - 1, -k)


def feature_forward(n, k, H, a, b):
    """Route 2: one state's feature by forward propagation of weighted mass, in plain floats: after the first step
    (up, or down) the mass over the count of ups is carried forward, each arrival multiplied by its penalty."""
    def g(x):
        return n / (n + max(-a - x, x - b, 0))

    totals = []
    for first_up in (1, 0):
        mass = {first_up: g(first_up * n - k)}
        for s in range(2, H + 1):
            new = {}
            for u, m in mass.items():
                for du, weight in ((1, k), (0, n - k)):
                    x = (u + du) * n - s * k
                    new[u + du] = new.get(u + du, 0.0) + m * weight * g(x)
            mass = new
        totals.append(math.fsum(mass.values()))
    return math.log(totals[0]) - math.log(totals[1])


def states(X, n, k, H):
    """(a, b) capped, for every origin 0 .. T (origin t: the walks after the first t draws), numpy."""
    steps = np.where(X > 0, n - k, -k)
    C = np.vstack([np.zeros((1, X.shape[1]), dtype=int), np.cumsum(steps, axis=0)])
    L = np.minimum.accumulate(C, axis=0)
    U = np.maximum.accumulate(C, axis=0)
    return np.minimum(C - L, H * k), np.minimum(U - C, H * (n - k)), C


def features(X, n, k, H, F=None):
    """The centred features at every origin 0 .. T: (T + 1, n)."""
    F = table(n, k, H) if F is None else F
    a, b, _ = states(X, n, k, H)
    f = F[a, b]
    return f - f.mean(axis=1, keepdims=True)


def route1(X, n, k, H, keep=None, beyond=False):
    """Scores at the target after the draws X (a 0/1 table), or None when V is not above the floor. With `beyond`,
    the straight-line part of the lifetime surplus is first taken out of the feature (b fitted over the earlier
    origins only; the surplus sums to nought over the barrel, so it is already centred)."""
    T = len(X)
    f = features(X, n, k, H)
    c = k * (n - k) / (n * (n - 1))
    if beyond:
        z = states(X, n, k, H)[2].astype(float)
        szz = float((z[:T] ** 2).sum())
        if not szz > 0:
            return None
        slope = float((f[:T] * z[:T]).sum()) / szz
        f = f - slope * z
        if keep is not None:
            keep.update(slope=slope)
    G = float((f[:T] * X).sum())
    V = c * float((f[:T] ** 2).sum())
    if keep is not None:
        keep.update(G=G, V=V, f=f)
    if not V > 1e-12:
        return None
    return (G / V) * f[T] + 0.0


def route2(draws, n, k, H, keep=None, beyond=False):
    """The same by the other route: its own walks in plain Python whole numbers, the forward feature memoised by
    state, its own sums by math.fsum (the surplus's own squares as whole numbers)."""
    memo = {}
    C, L, U = [0] * n, [0] * n, [0] * n
    c = k * (n - k) / (n * (n - 1))
    rows, walks = [], []
    for t in range(len(draws) + 1):
        raw = []
        for j in range(n):
            key = (min(C[j] - L[j], H * k), min(U[j] - C[j], H * (n - k)))
            if key not in memo:
                memo[key] = feature_forward(n, k, H, *key)
            raw.append(memo[key])
        mean = math.fsum(raw) / n
        rows.append([v - mean for v in raw])
        walks.append(list(C))
        if t == len(draws):
            break
        chosen = set(draws[t])
        for j in range(n):
            C[j] += (n - k) if j in chosen else -k
            L[j], U[j] = min(L[j], C[j]), max(U[j], C[j])
    T = len(draws)
    slope = 0.0
    if beyond:
        szz = sum(v * v for walk in walks[:T] for v in walk)
        if not szz > 0:
            return None
        slope = math.fsum(math.fsum(f * z for f, z in zip(row, walk)) for row, walk in zip(rows[:T], walks[:T])) / szz
        rows = [[f - slope * z for f, z in zip(row, walk)] for row, walk in zip(rows, walks)]
    G = math.fsum(math.fsum(rows[t][j] for j in draws[t]) for t in range(T))
    V = c * math.fsum(math.fsum(v * v for v in rows[t]) for t in range(T))
    if keep is not None:
        keep.update(G=G, V=V, distinct=len(memo), slope=slope)
    if not V > 1e-12:
        return None
    return [(G / V) * v + 0.0 for v in rows[T]]


def agree(a, b):
    if a is None or b is None:
        return (0.0 if a is None and b is None else math.inf)
    return max(abs(x - y) / max(1e-9 * max(abs(x), abs(y)), 1e-12) for x, y in zip(a, b))


# ------------------------------------------------------------------------------------------------ invented draws
def fair(rng, n, k, T):
    X = np.zeros((T, n), dtype=int)
    for t in range(T):
        X[t, rng.choice(n, size=k, replace=False)] = 1
    return X


def as_draws(X):
    return [np.flatnonzero(row).tolist() for row in X]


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


def planted(rng, n, k, T, world, strength, tables):
    """T draws, each exactly from a product-weight law whose log-weights come from the earlier draws only."""
    X = np.zeros((T, n), dtype=int)
    C = np.zeros(n, dtype=int)
    L = np.zeros(n, dtype=int)
    U = np.zeros(n, dtype=int)
    hot = rng.normal(size=n)
    last = np.zeros(n)
    for t in range(T):
        if world == 'fair':
            theta = np.zeros(n)
        elif world == 'hot':
            theta = strength * hot
        elif world == 'repeat':
            theta = strength * last
        elif world in ('envelope 8', 'envelope 1'):
            H = int(world.split()[1])
            f = tables[H][np.minimum(C - L, H * k), np.minimum(U - C, H * (n - k))]
            theta = strength * (f - f.mean())
        elif world == 'surplus':                           # the lifetime surplus itself, in standard deviations
            scale = n * math.sqrt(max(t, 1) * (k / n) * (1 - k / n))
            theta = strength * C / scale
        else:
            raise ValueError(world)
        X[t, law_draw(rng, np.exp(theta), k)] = 1
        last = X[t].astype(float)
        C = C + np.where(X[t] > 0, n - k, -k)
        L, U = np.minimum(L, C), np.maximum(U, C)
    return X


def walk_forward(rng, X, n, k, H, F, first=MINIMUM):
    """Q = G^2 / V at the end, the sign of kappa there, and the TOP and WORST tickets' mean hits over the targets
    from `first` (kappa fitted afresh at each target from its earlier origins; ties broken at random)."""
    T = len(X)
    c = k * (n - k) / (n * (n - 1))
    f = features(X, n, k, H, F)
    g = (f[:T] * X).sum(axis=1)
    v = c * (f[:T] ** 2).sum(axis=1)
    G, V = np.cumsum(g), np.cumsum(v)
    top = worst = 0.0
    count = 0
    for t in range(first, T):
        kappa = G[t - 1] / V[t - 1]
        order = np.lexsort((rng.random(n), -kappa * f[t]))
        top += X[t, order[:k]].sum()
        worst += X[t, order[-k:]].sum()
        count += 1
    return G[-1] ** 2 / V[-1], np.sign(G[-1]), top / count, worst / count


WORLDS = (('fair', 'fair', 0.0), ('hot numbers, fixed (0.15)', 'hot', 0.15),
          ('repeat the last draw (0.40)', 'repeat', 0.40),
          ('avoid the last draw (0.40)', 'repeat', -0.40),
          ('the envelope holds, horizon 8 (+0.5)', 'envelope 8', 0.5),
          ('the envelope holds, horizon 8 (+1.0)', 'envelope 8', 1.0),
          ('records are pushed on, horizon 8 (-0.5)', 'envelope 8', -0.5),
          ('the envelope holds, horizon 1 (+1.0)', 'envelope 1', 1.0),
          ('regression to the lifetime mean (-0.15)', 'surplus', -0.15),
          ('lifetime momentum (+0.15)', 'surplus', 0.15))


# ------------------------------------------------------------------------------------------------ sections
def section_settings():
    print('1. THE FEATURE F(a, b): a = C - L (above the record low), b = U - C (below the record high)')
    for name, (n, k, T) in BARRELS.items():
        for H in (8, 1):
            F = table(n, k, H)
            A, B = H * k, H * (n - k)
            print('  %s, horizon %d: table %d x %d; F at the record high, far from the low: %+.4f; at the record low,'
                  ' far from the high: %+.4f; far from both: %+.4f; at both (the first origin): %+.4f'
                  % (name, H, A + 1, B + 1, F[A, 0], F[0, B], F[A, B], F[0, 0]))
        F = table(n, k, 8)
        A, B = 8 * k, 8 * (n - k)
        print('      horizon 8, far from the low, b = 0, 1, (n-k)/2, n-k, 2(n-k), 4(n-k): %s'
              % ', '.join('%+.4f' % F[A, b] for b in (0, 1, (n - k) // 2, n - k, 2 * (n - k), 4 * (n - k))))
        print('      horizon 8, far from the high, a = 0, 1, k, 2k, 4k, 6k: %s'
              % ', '.join('%+.4f' % F[a, B] for a in (0, 1, k, 2 * k, 4 * k, 6 * k)))
    for n, k in ((5, 2), (7, 3), (20, 1)):               # the mirror: n - k drawn in place of k swaps a and b
        F, M = table(n, k, 8), table(n, n - k, 8)
        print('  the mirror, n %d: F for k = %d at (a, b) plus F for k = %d at (b, a), largest over the table: %.1e'
              % (n, k, n - k, np.abs(F + M.T).max()))


def section_exact():
    print()
    print('2. KNOWN ANSWERS (exact fractions; toy barrel n 5, k 2, numbers 0 to 4)')
    n, k = 5, 2
    for H in (1, 2):
        for a, b in ((3, 0), (0, 2), (0, 0), (2, 3)):
            w1, w0 = weights_exact(n, k, H, a, b)
            print('  H %d, a %d, b %d: w1 = %s, w0 = %s, ratio %s' % (H, a, b, w1, w0, w1 / w0))
    w1, w0 = weights_exact(n, k, 8, 3, 0)
    print('  H 8, a 3, b 0: ratio w1 / w0 = %s' % (w1 / w0))
    print('      = %r; its log %r' % (float(w1 / w0), math.log(w1 / w0)))
    draws = [[0, 1], [1, 2], [2, 3], [0, 4], [1, 3], [0, 2], [3, 4], [1, 4]]
    X = np.zeros((len(draws), n), dtype=int)
    for t, d in enumerate(draws):
        X[t, d] = 1
    for H in (8, 1):
        a, b, C = states(X, n, k, H)
        keep, keep2 = {}, {}
        s1 = route1(X, n, k, H, keep)
        s2 = route2(draws, n, k, H, keep2)
        exact = []
        for j in range(n):
            w1, w0 = weights_exact(n, k, H, int(a[-1, j]), int(b[-1, j]))
            exact.append(math.log(w1 / w0))
        print('  the eight-draw history, H %d: walks at the target C = %s; (a, b) capped = %s'
              % (H, C[-1].tolist(), list(zip(a[-1].tolist(), b[-1].tolist()))))
        print('      raw features from the exact weights: %s' % ', '.join(repr(v) for v in exact))
        print('      G = %r, V = %r, kappa = %r' % (keep['G'], keep['V'], keep['G'] / keep['V']))
        print('      scores (route 1): %s' % ', '.join(repr(float(v)) for v in s1))
        print('      routes 1 and 2 agree to %.1e of the tolerance; G and V differ by %.1e and %.1e'
              % (agree(list(s1), s2), abs(keep['G'] - keep2['G']), abs(keep['V'] - keep2['V'])))
        if H == 8:
            keep, keep2 = {}, {}
            s1 = route1(X, n, k, H, keep, beyond=True)
            s2 = route2(draws, n, k, H, keep2, beyond=True)
            print('      beyond the lifetime surplus: slope b = %r, G = %r, V = %r, kappa = %r'
                  % (keep['slope'], keep['G'], keep['V'], keep['G'] / keep['V']))
            print('      scores (route 1): %s' % ', '.join(repr(float(v)) for v in s1))
            print('      routes 1 and 2 agree to %.1e of the tolerance; the slopes differ by %.1e'
                  % (agree(list(s1), s2), abs(keep['slope'] - keep2['slope'])))


def section_routes():
    print()
    print('3. THE ROUTES (tolerance max(1e-9 relative, 1e-12); each route on its own, then compared)')
    rng = np.random.default_rng(7801)
    for name, (n, k, T) in BARRELS.items():
        X = fair(rng, n, k, 130)
        draws = as_draws(X)
        worst, refused, first = 0.0, 0, None
        for cut in range(1, 131):
            a, b = route1(X[:cut], n, k, 8, beyond=True), route2(draws[:cut], n, k, 8, beyond=True)
            share = agree(None if a is None else list(a), b)
            if (a is None) != (b is None):
                print('    MISMATCH (one refused): %s beyond, prefix %d' % (name, cut))
            if a is None and b is None:
                refused += 1
            else:
                first = first or cut
                worst = max(worst, share)
        X = fair(rng, n, k, 3000)
        long = agree(list(route1(X, n, k, 8, beyond=True)), route2(as_draws(X), n, k, 8, beyond=True))
        plain = agree(list(route1(X, n, k, 8)), route2(as_draws(X), n, k, 8))
        print('  %s beyond the surplus (H 8): prefixes 1 to 130: refused by both %d, first scored %s, worst agreement'
              ' %.1e of the tolerance; at 3,000 draws %.1e (the plain envelope %.1e)'
              % (name, refused, first, worst, long, plain))
        for H in (8, 1):
            X = fair(rng, n, k, 130)
            draws = as_draws(X)
            worst, refused, first = 0.0, 0, None
            for cut in range(1, 131):
                a, b = route1(X[:cut], n, k, H), route2(draws[:cut], n, k, H)
                share = agree(None if a is None else list(a), b)
                if a is None and b is None:
                    refused += 1
                else:
                    first = first or cut
                    worst = max(worst, share)
            # the float table and the forward route against the exact fractions, over every state of a long history
            X = fair(rng, n, k, 600)
            a, b, _ = states(X, n, k, H)
            F = table(n, k, H)
            seen = sorted(set(zip(a.ravel().tolist(), b.ravel().tolist())))
            sample = seen[::max(1, len(seen) // 150)]
            err1 = err2 = 0.0
            for s, u in sample:
                w1, w0 = weights_exact(n, k, H, s, u)
                exact = math.log(w1 / w0)
                err1 = max(err1, abs(F[s, u] - exact))
                err2 = max(err2, abs(feature_forward(n, k, H, s, u) - exact))
            print('  %s H %d: prefixes 1 to 130: refused by both %d, first scored %s, worst agreement %.1e of the'
                  ' tolerance; %d distinct states in 600 draws; against exact fractions (%d states): table %.1e,'
                  ' forward %.1e' % (name, H, refused, first, worst, len(seen), len(sample), err1, err2))
    print('  degenerate histories (104 draws; both routes):')
    for name, (n, k, T) in BARRELS.items():
        first, last = list(range(k)), list(range(n - k, n))
        five = [sorted(rng.choice(n, size=k, replace=False).tolist()) for _ in range(5)]
        cases = (('constant', [first] * 104), ('alternating', [first, last] * 52),
                 ('constant, last 20 another set', [first] * 84 + [last] * 20), ('a cycle of five', (five * 21)[:104]))
        for label, draws in cases:
            X = np.zeros((104, n), dtype=int)
            for t, d in enumerate(draws):
                X[t, d] = 1
            cells = []
            for H, beyond in ((8, False), (1, False), (8, True)):
                keep = {}
                s1 = route1(X, n, k, H, keep, beyond=beyond)
                share = agree(None if s1 is None else list(s1), route2(draws, n, k, H, beyond=beyond))
                cells.append('%s: V %.3g, kappa %+.3g, routes %.1e' % (
                    'beyond' if beyond else 'H %d' % H, keep['V'], keep['G'] / keep['V'] if keep['V'] else 0.0,
                    share))
            print('    %s %-30s %s' % (name, label, ';  '.join(cells)))


def section_lively():
    print()
    print('4. HOW LIVELY THE FEATURE IS ON FAIR DRAWS (20 histories a barrel, every origin from the 105th)')
    rng = np.random.default_rng(7802)
    for name, (n, k, T) in BARRELS.items():
        for H in (8, 1):
            F = table(n, k, H)
            asleep, distinct, sd, same, tied = [], [], [], [], []
            for _ in range(20):
                X = fair(rng, n, k, T)
                a, b, C = states(X, n, k, H)
                raw = F[a, b][MINIMUM:]
                asleep.append(np.mean((a[MINIMUM:] == H * k) & (b[MINIMUM:] == H * (n - k))))
                distinct.append(np.mean([len(set(np.round(row, 12).tolist())) for row in raw]))
                sd.append(np.mean(raw.std(axis=1)))
                counts = X.sum(axis=0)
                pairs = [(i, j) for i in range(n) for j in range(i) if counts[i] == counts[j]]
                if pairs:
                    same.append(np.mean([abs(raw[-1, i] - raw[-1, j]) > 1e-9 for i, j in pairs]))
                tied.append(np.mean([(np.round(row, 12) == np.round(np.median(row), 12)).mean() for row in raw]))
            print('  %s H %d: numbers out of reach of both records (feature exactly 0): %.0f%%; distinct scores a'
                  ' draw %.1f of %d; sd of the feature %.3f; pairs with equal lifetime counts and different scores'
                  ' %.0f%%' % (name, H, 100 * np.mean(asleep), np.mean(distinct), n, np.mean(sd),
                               100 * np.mean(same)))


def section_fair():
    print()
    print('5. FAIR DRAWS (200 histories a cell): Q = G^2 / V at the end (chi-square on 1: mean 1, 5% point 3.84),')
    print('   the share of positive strengths, and the lists\' hits a draw against chance')
    rng = np.random.default_rng(7803)
    for name, (n, k, T) in BARRELS.items():
        for H in (8, 1):
            F = table(n, k, H)
            got = np.array([walk_forward(rng, fair(rng, n, k, T), n, k, H, F) for _ in range(200)])
            chance = k * k / n
            se = got[:, 2].std(ddof=1) / math.sqrt(len(got))
            print('  %s H %d: Q mean %.2f, share above 3.84 %.3f; kappa positive %.2f; top %.3f, worst %.3f (chance'
                  ' %.3f, +/- %.3f)' % (name, H, got[:, 0].mean(), (got[:, 0] > 3.84).mean(), (got[:, 1] > 0).mean(),
                                        got[:, 2].mean(), got[:, 3].mean(), chance, se))


def section_worlds():
    print()
    print('6. PLANTED WORLDS (Powerball main sizes, 452 draws, 40 histories a world; every draw exactly from a')
    print('   product-weight law made from the earlier draws only): Q at the end, mean; the share of positive')
    print('   strengths; the TOP list\'s hits a draw (chance 1.400; standard errors about 0.008)')
    rng = np.random.default_rng(7804)
    n, k, T = BARRELS['PB main']
    tables = {H: table(n, k, H) for H in (8, 1)}
    worlds = WORLDS
    print('   %-42s %-34s %-34s' % ('world (strength)', 'horizon 8: Q, positive, top', 'horizon 1: Q, positive, top'))
    for label, world, strength in worlds:
        cells = []
        hist = [planted(rng, n, k, T, world, strength, tables) for _ in range(40)]
        for H in (8, 1):
            got = np.array([walk_forward(rng, X, n, k, H, tables[H]) for X in hist])
            cells.append('%6.1f, %.2f, %.3f' % (got[:, 0].mean(), (got[:, 1] > 0).mean(), got[:, 2].mean()))
        print('   %-42s %-34s %-34s' % (label, cells[0], cells[1]), flush=True)


def section_kin():
    print()
    print('7. KINSHIP ON FAIR DRAWS (30 histories a barrel, origins from the 105th; correlations of the centred')
    print('   horizon-8 feature with simple things, and how much of it a straight-line fit on them fixes)')
    rng = np.random.default_rng(7805)
    for name, (n, k, T) in BARRELS.items():
        F8, F1 = table(n, k, 8), table(n, k, 1)
        rows = []
        for _ in range(30):
            X = fair(rng, n, k, T)
            f8, f1 = features(X, n, k, 8, F8)[MINIMUM:T], features(X, n, k, 1, F1)[MINIMUM:T]
            _, _, C = states(X, n, k, 8)
            surplus = C[MINIMUM:T] - C[MINIMUM:T].mean(axis=1, keepdims=True)
            last = X[MINIMUM - 1:T - 1] - k / n
            gap = np.zeros((T + 1, n))
            for t in range(1, T + 1):
                gap[t] = np.where(X[t - 1] > 0, 0, gap[t - 1] + 1)
            gap = gap[MINIMUM:T] - gap[MINIMUM:T].mean(axis=1, keepdims=True)
            y = f8.ravel()
            parts = {'surplus': surplus.ravel(), 'drawn last': last.ravel(), 'gap': gap.ravel(), 'H1': f1.ravel()}
            corr = {key: np.corrcoef(y, v)[0, 1] for key, v in parts.items()}
            design = np.stack([parts['surplus'], parts['drawn last'], parts['gap']], axis=1)
            beta, *_ = np.linalg.lstsq(design, y, rcond=None)
            r2 = 1 - ((y - design @ beta) ** 2).sum() / (y ** 2).sum()
            rows.append([corr['surplus'], corr['drawn last'], corr['gap'], corr['H1'], r2])
        m = np.mean(rows, axis=0)
        print('  %s: with the lifetime surplus %+.2f; with "drawn at the last draw" %+.2f; with the draws since last'
              ' drawn %+.2f; with the horizon-1 feature %+.2f; share of variance fixed by the first three together'
              ' %.2f' % (name, m[0], m[1], m[2], m[3], m[4]))


def controls(X, n, k):
    """Centred simple things at every origin 0 .. T: the lifetime surplus, "drawn at the last draw", the draws since
    last drawn (each (T + 1, n))."""
    T = len(X)
    _, _, C = states(X, n, k, 1)
    surplus = C - C.mean(axis=1, keepdims=True)
    last = np.vstack([np.zeros((1, n)), X - k / n])
    gap = np.zeros((T + 1, n))
    for t in range(1, T + 1):
        gap[t] = np.where(X[t - 1] > 0, 0, gap[t - 1] + 1)
    gap = gap - gap.mean(axis=1, keepdims=True)
    return surplus.astype(float), last, gap


def walk_forward_beyond(rng, X, n, k, F, which, first=MINIMUM):
    """As walk_forward for the horizon-8 feature with the straight-line part of the chosen controls taken out: at
    each target B is fitted over that target's earlier origins only, the residual rows remade, and the fit made on
    them. Returns Q at the end, the sign of kappa there, TOP and WORST mean hits."""
    T = len(X)
    c = k * (n - k) / (n * (n - 1))
    f = features(X, n, k, 8, F)
    Z = np.stack([z for z, use in zip(controls(X, n, k), which) if use], axis=2)        # (T + 1, n, m)
    # running sums over origins of z z^T, z f, and the pieces needed for G and V of the residual
    szz = np.cumsum(np.einsum('tja,tjb->tab', Z[:T], Z[:T]), axis=0)
    szf = np.cumsum(np.einsum('tja,tj->ta', Z[:T], f[:T]), axis=0)
    sff = np.cumsum((f[:T] ** 2).sum(axis=1))
    gf = np.cumsum((f[:T] * X).sum(axis=1))
    gz = np.cumsum(np.einsum('tja,tj->ta', Z[:T], X.astype(float)), axis=0)
    top = worst = 0.0
    count = 0
    q_end = sign_end = 0.0
    for t in range(first, T + 1):
        i = t - 1                                           # sums over origins 0 .. t - 1
        B = np.linalg.solve(szz[i], szf[i])
        G = gf[i] - B @ gz[i]
        V = c * (sff[i] - B @ szf[i])
        if t == T:
            q_end, sign_end = G * G / V, np.sign(G)
            break
        r = f[t] - Z[t] @ B
        order = np.lexsort((rng.random(n), -(G / V) * r))
        top += X[t, order[:k]].sum()
        worst += X[t, order[-k:]].sum()
        count += 1
    return q_end, sign_end, top / count, worst / count


def section_beyond():
    print()
    print('9. THE ENVELOPE BEYOND SIMPLE THINGS (horizon 8; the straight-line part of the control taken out of the')
    print('   feature, fitted afresh at every target over its earlier origins; Powerball main sizes; Q at the end,')
    print('   mean; share of positive strengths; TOP hits a draw, chance 1.400)')
    rng = np.random.default_rng(7807)
    n, k, T = BARRELS['PB main']
    tables = {H: table(n, k, H) for H in (8, 1)}
    kinds = (('beyond the lifetime surplus', (True, False, False)),
             ('beyond surplus, last draw and gap', (True, True, True)))
    for name, (n2, k2, T2) in BARRELS.items():
        F = table(n2, k2, 8)
        for label, which in kinds:
            got = np.array([walk_forward_beyond(rng, fair(rng, n2, k2, T2), n2, k2, F, which) for _ in range(300)])
            se = got[:, 2].std(ddof=1) / math.sqrt(len(got))
            print('  fair, %s, %s: Q mean %.2f, share above 3.84 %.3f; kappa positive %.2f; top %.3f, worst %.3f'
                  ' (chance %.3f, +/- %.3f)' % (name, label, got[:, 0].mean(), (got[:, 0] > 3.84).mean(),
                                                (got[:, 1] > 0).mean(), got[:, 2].mean(), got[:, 3].mean(),
                                                k2 * k2 / n2, se))
    print('   %-42s %-26s %-26s %-26s' % ('world (strength)', 'the plain envelope', kinds[0][0], kinds[1][0]))
    for label, world, strength in WORLDS:
        hist = [planted(rng, n, k, T, world, strength, tables) for _ in range(40)]
        cells = []
        got = np.array([walk_forward(rng, X, n, k, 8, tables[8]) for X in hist])
        cells.append('%6.1f, %.2f, %.3f' % (got[:, 0].mean(), (got[:, 1] > 0).mean(), got[:, 2].mean()))
        for _, which in kinds:
            got = np.array([walk_forward_beyond(rng, X, n, k, tables[8], which) for X in hist])
            cells.append('%6.1f, %.2f, %.3f' % (got[:, 0].mean(), (got[:, 1] > 0).mean(), got[:, 2].mean()))
        print('   %-42s %-26s %-26s %-26s' % (label, *cells), flush=True)


def section_cost():
    print()
    print('8. COST (this machine; one forecast at full length)')
    rng = np.random.default_rng(7806)
    for name, (n, k, T) in BARRELS.items():
        X = fair(rng, n, k, T)
        draws = as_draws(X)
        for H in (8, 1):
            t0 = time.perf_counter()
            route1(X, n, k, H)
            t1 = time.perf_counter()
            keep = {}
            route2(draws, n, k, H, keep)
            t2 = time.perf_counter()
            print('  %s H %d: route 1 %.3f s, route 2 %.3f s (%d distinct states)' % (name, H, t1 - t0, t2 - t1,
                                                                                    keep['distinct']))
        t0 = time.perf_counter()
        route1(X, n, k, 8, beyond=True)
        t1 = time.perf_counter()
        route2(draws, n, k, 8, beyond=True)
        t2 = time.perf_counter()
        print('  %s beyond the surplus: route 1 %.3f s, route 2 %.3f s' % (name, t1 - t0, t2 - t1))


if __name__ == '__main__':
    start = time.perf_counter()
    for section in (section_settings, section_exact, section_routes, section_lively, section_fair, section_worlds,
                    section_kin, section_cost, section_beyond):
        section()
    print()
    print('[%.0f s]' % (time.perf_counter() - start))
