# Scratch calculation for the E_46 / E_48 specification (v0.1, and v0.2's corrections) and its finding on E_47
# (3 December 2026).
# Invented draws only; it reads no file of the project's results. It is not the methods' code and decides nothing.
# v0.2's copy (C48-01, C46-02); v0.1's file is kept beside it unchanged.
#   python -I -B <this file>             the exact reference calculations, the hand answers and the identities (seconds)
#   python -I -B <this file> worlds 12   the specification's tables on invented worlds (needs numpy and scipy; about five minutes)
import sys, math, random
from fractions import Fraction as F

# ---------------------------------------------------------------- E_46: the S-map on likeness coordinates (exact)
def smap_scores(draws, low, high, E, base):
    """draws: D_1..D_T oldest first (lists of numbers); base: (1, 1) for equal weights or (3, 2) for the local variant.
    Returns {number: Fraction} and the working values (for the hand answers)."""
    sets = [frozenset(d) for d in draws]; T = len(sets); k = len(sets[0]); n = high - low + 1
    lib = range(E, T)                                              # 1-based positions s = E .. T-1
    u = {s: [k - len(sets[T - 1 - l] & sets[s - 1 - l]) for l in range(E)] for s in lib}
    num, den = base
    w = {s: num ** (E * k - sum(u[s])) * den ** sum(u[s]) for s in lib}      # (num/den)^O(s), as a whole number
    W = sum(w.values())
    ub = [F(sum(w[s] * u[s][l] for s in lib), W) for l in range(E)]
    C = [[sum(w[s] * (u[s][l] - ub[l]) * (u[s][m] - ub[m]) for s in lib) / W for m in range(E)] for l in range(E)]
    v = F(k * k * (n - k) ** 2, n * n * (n - 1))
    A = [[C[l][m] + (v if l == m else 0) for m in range(E)] for l in range(E)]
    a = solve(A, ub)
    beta = {s: F(w[s], W) * (1 - sum(a[l] * (u[s][l] - ub[l]) for l in range(E))) for s in lib}
    scores = {i: F(0) for i in range(low, high + 1)}
    for s in lib:
        for i in sets[s]: scores[i] += beta[s]                     # sets[s] is D_(s+1)
    return scores, dict(u=u, w=w, W=W, ub=ub, C=C, v=v, a=a, beta=beta)
def ridge_oracle(draws, low, high, E, base):
    """A third route (v0.2, C46-02): for each number, the direct ridge regression on (1, u_0, .., u_(E-1)) by its own
    normal equations; returns its level b_i, which must equal smap_scores' score."""
    sets = [frozenset(d) for d in draws]; T = len(sets); k = len(sets[0]); n = high - low + 1
    lib = range(E, T); num, den = base
    u = {s: [k - len(sets[T - 1 - l] & sets[s - 1 - l]) for l in range(E)] for s in lib}
    w = {s: num ** (E * k - sum(u[s])) * den ** sum(u[s]) for s in lib}; W = sum(w.values())
    v = F(k * k * (n - k) ** 2, n * n * (n - 1)); rows = {s: [1] + u[s] for s in lib}
    A = [[sum(w[s] * rows[s][p] * rows[s][q] for s in lib) + (v * W if p == q and p > 0 else 0) for q in range(E + 1)]
         for p in range(E + 1)]
    return {i: solve(A, [sum(w[s] * rows[s][p] * (i in sets[s]) for s in lib) for p in range(E + 1)])[0]
            for i in range(low, high + 1)}
def solve(A, b):
    """Gauss-Jordan on exact fractions; A is positive definite here."""
    m = len(b); M = [list(map(F, row)) + [F(x)] for row, x in zip(A, b)]
    for c in range(m):
        p = next(r for r in range(c, m) if M[r][c] != 0); M[c], M[p] = M[p], M[c]
        M[c] = [x / M[c][c] for x in M[c]]
        for r in range(m):
            if r != c and M[r][c] != 0: M[r] = [x - M[r][c] * y for x, y in zip(M[r], M[c])]
    return [M[r][m] for r in range(m)]

# ---------------------------------------------------------------- E_48: cross-mapping from each other number's own history
def xmap_scores(draws, low, high, E, prior):
    sets = [frozenset(d) for d in draws]; T = len(sets); numbers = range(low, high + 1)
    lib = range(E, T); N = T - E
    base = {i: sum(1 for s in lib if i in sets[s]) for i in numbers}                    # F_i over the successors
    scores = {i: F(0) for i in numbers}; own = {}
    for j in numbers:
        now = tuple(j in sets[T - 1 - l] for l in range(E))
        same = [s for s in lib if tuple(j in sets[s - 1 - l] for l in range(E)) == now]
        M = len(same); follows = {i: 0 for i in numbers}
        for s in same:
            for i in sets[s]: follows[i] += 1
        for i in numbers:
            term = F(follows[i] * N - M * base[i], N * (M + prior))
            if i != j: scores[i] += term
            else: own[j] = term
    return scores, own

if __name__ == '__main__' and len(sys.argv) == 1:
    # 1. E_46, toy A of the E_45 specification: barrel 1..8, two numbers a draw, E = 2.
    A = [[1, 2], [3, 4], [1, 2], [3, 5], [1, 6], [3, 4], [1, 2]]
    for name, base in (('GLOBAL', (1, 1)), ('LOCAL', (3, 2))):
        sc, wk = smap_scores(A, 1, 8, 2, base)
        print(f'E_46 toy A, {name}: u {[wk["u"][s] for s in sorted(wk["u"])]}; weights {[wk["w"][s] for s in sorted(wk["w"])]}; W {wk["W"]}; mean u {[str(x) for x in wk["ub"]]}; '
              f'C {[[str(x) for x in r] for r in wk["C"]]}; v {wk["v"]}; a {[str(x) for x in wk["a"]]}; beta {[str(wk["beta"][s]) for s in sorted(wk["beta"])]}')
        print('     scores', {i: str(x) for i, x in sc.items()}, 'sum', sum(sc.values()))
        assert sum(sc.values()) == 2 and sum(wk['beta'].values()) == 1
    # 1b. (v0.2) answer B for both weightings; a nonsingular, asymmetric fixture; the direct ridge oracle.
    B = [[1, 2], [3, 4], [1, 2], [3, 7], [1, 6], [3, 4], [1, 2]]
    Z = [[1, 2], [3, 4], [5, 6], [1, 3], [2, 7], [4, 5], [1, 8], [3, 6], [2, 4], [5, 7], [1, 6], [3, 8], [1, 4]]
    for name, base in (('GLOBAL', (1, 1)), ('LOCAL', (3, 2))):
        sb, _ = smap_scores(B, 1, 8, 2, base); print(f'E_46 answer B, {name}:', {i: str(x) for i, x in sb.items()})
        sz, wk = smap_scores(Z, 1, 8, 2, base); assert sz == ridge_oracle(Z, 1, 8, 2, base) and sum(sz.values()) == 2
        print(f'E_46 answer Z (asymmetric), {name}: C {[[str(x) for x in r] for r in wk["C"]]}; a {[str(x) for x in wk["a"]]}')
        print('     scores', {i: str(x) for i, x in sz.items()})
    # 2. E_46, one-number barrel (toy C of E_45): 1..8, draws 3 5 3 7 3 5.
    Cc = [[3], [5], [3], [7], [3], [5]]
    for name, base in (('GLOBAL', (1, 1)), ('LOCAL', (3, 2))):
        sc, wk = smap_scores(Cc, 1, 8, 2, base)
        print(f'E_46 toy C, {name}: u {[wk["u"][s] for s in sorted(wk["u"])]}; v {wk["v"]}; a {[str(x) for x in wk["a"]]}; beta {[str(wk["beta"][s]) for s in sorted(wk["beta"])]}; scores', {i: str(x) for i, x in sc.items() if x})
    # 3. The generic fixtures: Powerball (five blocks of seven in turn, Powerball 1 2 3 4 in turn), Oz Lotto (six blocks).
    def blocks(count, T): return [[1 + 7 * (t % count) + x for x in range(7)] for t in range(T)]
    for label, draws, hi in (('Powerball main, 52 draws', blocks(5, 52), 35), ('Powerball ball, 52 draws', [[1 + t % 4] for t in range(52)], 20), ('Oz Lotto main, 52 draws', blocks(6, 52), 47)):
        for name, base in (('GLOBAL', (1, 1)), ('LOCAL', (3, 2))):
            sc, wk = smap_scores(draws, 1, hi, 2, base)
            kinds = {}
            for i, x in sc.items(): kinds.setdefault(x, []).append(i)
            print(f'E_46 {label}, {name}:', {str(x): (v[0], v[-1], len(v)) for x, v in kinds.items()}, 'sum', sum(sc.values()))
        for E in (2, 3):
            sc, own = xmap_scores(draws, 1, hi, E, 52)
            kinds = {}
            for i, x in sc.items(): kinds.setdefault(x, []).append(i)
            print(f'E_48 {label}, E = {E}:', {str(x): (v[0], v[-1], len(v)) for x, v in kinds.items()})
            assert sum(sc.values()) + sum(own.values()) == 0
    # 4. E_48, toy A, and a toy where the joint pattern matters and single lags do not.
    for E in (2,):
        sc, own = xmap_scores(A, 1, 8, E, 2)
        print(f'E_48 toy A (prior 2), E = {E}:', {i: str(x) for i, x in sc.items()}, '; own terms', {i: str(x) for i, x in own.items() if x}, '; identity', sum(sc.values()) + sum(own.values()))
    # answer J of the specification (v0.2, C48-01: v0.1's scratch held a different, 17-draw toy): barrel 1..6, two
    # numbers a draw; number 6 is drawn exactly when number 1 was in one of the two draws before, not both, not neither
    J = [[2, 3], [4, 5], [2, 3], [1, 4], [5, 6], [1, 6], [2, 6], [1, 6], [1, 6], [1, 3], [1, 4], [2, 5], [1, 6]]
    want = {1: {1: F(233, 1155), 2: F(-51, 1232), 3: F(-1, 2310), 4: F(-2941, 6160), 5: F(-311, 1232), 6: F(3, 22)},
            2: {1: F(251, 1848), 2: F(-223, 3080), 3: F(-181, 1155), 4: F(-169, 660), 5: F(-67, 462), 6: F(1779, 3080)}}
    for E in (1, 2):
        sc, own = xmap_scores(J, 1, 6, E, 2); assert sc == want[E]
        print(f'E_48 answer J (prior 2), E = {E}: scores', {i: str(x) for i, x in sc.items()})
    # 5. Identities on random histories: E_46 scores add up to the draw size; E_48's identity; renaming numbers renames scores.
    rnd = random.Random(46)
    for trial in range(40):
        n, k = rnd.choice(((35, 7), (47, 7), (20, 1), (9, 3))); T = rnd.randint(52, 90)
        draws = [rnd.sample(range(1, n + 1), k) for _ in range(T)]
        perm = list(range(1, n + 1)); rnd.shuffle(perm); ren = [[perm[x - 1] for x in d] for d in draws]
        for base in ((1, 1), (3, 2)):
            sc, _ = smap_scores(draws, 1, n, 2, base); sr, _ = smap_scores(ren, 1, n, 2, base)
            assert sum(sc.values()) == k and all(sr[perm[i - 1]] == sc[i] for i in sc)
            assert sc == ridge_oracle(draws, 1, n, 2, base)
        for E in (2, 3):
            sc, own = xmap_scores(draws, 1, n, E, 52); sr, _ = xmap_scores(ren, 1, n, E, 52)
            assert sum(sc.values()) + sum(own.values()) == 0 and all(sr[perm[i - 1]] == sc[i] for i in sc)
    print('identities hold on 40 random histories: E_46 equals the direct ridge regression and its scores add up to the draw size; E_48 scores plus the own terms add up to nought; renaming numbers renames scores')

if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'worlds':
    import numpy as np
    from scipy.stats import spearmanr
    worlds = int(sys.argv[2]); rng = np.random.default_rng(4648)
    def inc(draws, n):
        X = np.zeros((len(draws), n))
        for t, d in enumerate(draws): X[t, list(d)] = 1
        return X
    def fair(n, k): return set(rng.choice(n, k, replace=False).tolist())
    def similar_successor(draws, need=None):
        T = len(draws); best, pick = -1, None
        for s in range(1, T - 1):
            if need is not None and not (need & draws[s]): continue
            o = len(draws[T - 1] & draws[s]) + len(draws[T - 2] & draws[s - 1])
            if o > best: best, pick = o, s
        return None if pick is None else draws[pick + 1]
    def world(kind, n, k, N):
        draws = [fair(n, k) for _ in range(3)]; perm = rng.permutation(n); marker = {0, 1}
        def weighted(w): return set(rng.choice(n, k, replace=False, p=w / w.sum()).tolist())
        while len(draws) < N:
            t = len(draws); w = np.ones(n); d = None
            if kind == 'fair': d = fair(n, k)
            elif kind == 'memory': d = set(similar_successor(draws)) if rng.random() < 0.3 else fair(n, k)
            elif kind == 'repeat': w[list(draws[-1])] *= 2.2; w[list(draws[-2])] /= 2.2; d = weighted(w)
            elif kind == 'one lag':                       # j in the last draw favours its partner
                for j in draws[-1]: w[perm[j]] *= 2.5
                d = weighted(w)
            elif kind == 'joint lags':                    # j in exactly one of the last two draws favours its partner
                for j in draws[-1] ^ draws[-2]: w[perm[j]] *= 2.5
                d = weighted(w)
            elif kind == 'stable times':                  # stretches of 40 draws with memory (0.6), then 40 fair
                d = set(similar_successor(draws)) if (t // 40) % 2 == 0 and rng.random() < 0.6 else fair(n, k)
            elif kind == 'stable states':                 # predictable only after a draw holding a marker number
                if (marker & draws[-1]) and rng.random() < 0.8: d = similar_successor(draws, need=marker)
                d = set(d) if d is not None else fair(n, k)
            draws.append(d)
        return draws
    def candidates(draws, n, k, T, G, E=2):
        X = inc(draws[:T], n); out = {}
        lib = np.arange(E - 1, T - 1); Y = X[lib + 1]
        o = np.stack([X[lib - l] @ X[T - 1 - l] for l in range(E)], axis=1); O = o.sum(axis=1)
        theta = np.sort(O)[-(E + 1)]; near = O >= theta
        out['E_45 E2 (installed)'] = (2.0 ** (O[near] - theta)) @ Y[near]
        out['whole-library votes'] = (2.0 ** O) @ Y
        out['frequency'] = Y.sum(axis=0)
        v = k * k * (n - k) ** 2 / (n * n * (n - 1)); u = k - o
        for name, w in (('E_46 GLOBAL', np.ones(len(lib))), ('E_46 LOCAL', 1.5 ** O), ('(E_46 with base 2)', 2.0 ** O)):
            W = w.sum(); ub = w @ u / W; du = u - ub; C = (du * w[:, None]).T @ du / W
            out[name] = (w / W * (1 - du @ np.linalg.solve(C + v * np.eye(E), ub))) @ Y
        w = np.ones(len(lib)); XS = np.concatenate([X[lib - l] for l in range(E)], axis=1); xq = np.concatenate([X[T - 1 - l] for l in range(E)])
        xb = XS.mean(axis=0); dx = XS - xb
        out['(full-state ridge S-map, equal weights)'] = ((1 + dx @ np.linalg.solve(dx.T @ dx / len(lib) + (k / n) * (1 - k / n) * np.eye(E * n), xq - xb)) / len(lib)) @ Y
        for Ex in (1, 2, 3):                      # E = 1 is not a variant: shown only for its closeness to E_22
            libx = np.arange(Ex - 1, T - 1); Yx = X[libx + 1]; Nn = len(libx)
            code = sum((X[libx - l] * (1 << l)) for l in range(Ex)).astype(int); now = sum((X[T - 1 - l] * (1 << l)) for l in range(Ex)).astype(int)
            same = (code == now[None, :]).astype(float); M = same.sum(axis=0)
            L = (same.T @ Yx * Nn - np.outer(M, Yx.sum(axis=0))) / (Nn * (M[:, None] + 52)); np.fill_diagonal(L, 0)
            out[f'E_48 E{Ex}' if Ex > 1 else '_E_48 with E = 1 (not a variant)'] = L.sum(axis=0)
        pres = X[:T - 1]; Yp = X[1:T]; nn = pres.sum(axis=0)
        L = (pres.T @ Yp * (T - 1) - np.outer(nn, Yp.sum(axis=0))) / ((T - 1) * (nn[:, None] + 52)); np.fill_diagonal(L, 0)
        out['E_22 lag 1 (installed)'] = L[np.nonzero(X[T - 1])[0]].sum(axis=0)
        # E_47: six heads tried on whole-library votes (weights wv). S = each situation's local stability.
        wv = 2.0 ** O; PO = sum(G[np.ix_(lib - l, lib - l)] for l in range(E)); V = 2.0 ** PO; np.fill_diagonal(V, 0)
        S = (V * G[np.ix_(lib + 1, lib + 1)]).sum(axis=1) / V.sum(axis=1)
        out['E_47 head 1: votes times stability'] = (wv * S) @ Y
        out['E_47 head 2: times stability above chance'] = (wv * np.maximum(S - k * k / n, 0)) @ Y
        out['E_47 head 3: times 2 ^ stability'] = (wv * 2.0 ** S) @ Y
        out['E_47 head 4: the stabler half only'] = (wv * (S >= np.median(S))) @ Y
        loc = wv @ Y / wv.sum(); base = Y.mean(axis=0); ww = np.outer(wv, wv); np.fill_diagonal(ww, 0)
        agree = np.array([(ww * np.equal.outer(Y[:, i], Y[:, i])).sum() for i in range(n)]) / ww.sum(); chance = base ** 2 + (1 - base) ** 2
        out['E_47 head 5: each number gated by its own stability'] = base + np.clip((agree - chance) / (1 - chance + 1e-12), 0, 1) * (loc - base)
        so = ((wv @ Y) ** 2 - (wv ** 2) @ Y).sum() / (wv.sum() ** 2 - (wv ** 2).sum()); aq = np.clip((so - k * k / n) / (k - k * k / n), 0, 1)
        out['E_47 head 6: gate to frequency when unstable'] = aq * loc + (1 - aq) * base
        return out
    pairs = (('E_46 GLOBAL', 'E_46 LOCAL'), ('E_46 GLOBAL', '(full-state ridge S-map, equal weights)'), ('E_46 LOCAL', 'E_45 E2 (installed)'), ('(E_46 with base 2)', 'E_45 E2 (installed)'),
             ('E_46 GLOBAL', 'E_45 E2 (installed)'), ('E_46 GLOBAL', 'E_22 lag 1 (installed)'), ('E_46 GLOBAL', 'frequency'), ('E_48 E2', 'E_22 lag 1 (installed)'), ('E_48 E3', 'E_22 lag 1 (installed)'),
             ('E_48 E2', 'E_48 E3'), ('E_48 E2', 'E_46 GLOBAL'), ('_E_48 with E = 1 (not a variant)', 'E_22 lag 1 (installed)'), ('E_47 head 1: votes times stability', 'whole-library votes'), ('E_47 head 3: times 2 ^ stability', 'whole-library votes'),
             ('E_47 head 2: times stability above chance', 'whole-library votes'), ('E_47 head 4: the stabler half only', 'whole-library votes'),
             ('E_47 head 5: each number gated by its own stability', 'whole-library votes'), ('E_47 head 6: gate to frequency when unstable', 'frequency'))
    for n, k, N in ((35, 7, 300), (47, 7, 238), (20, 1, 300)):
        for kind in ('fair', 'memory', 'repeat', 'one lag', 'joint lags', 'stable times', 'stable states'):
            if n != 35 and kind not in ('fair', 'memory', 'joint lags'): continue
            hits = {}; cor = {}
            for _ in range(worlds):
                draws = world(kind, n, k, N); Xall = inc(draws, n); G = Xall @ Xall.T
                for T in range(104, N):
                    sc = candidates(draws, n, k, T, G)
                    for name, s in sc.items():
                        if name.startswith('_'): continue              # correlation only; no ticket, no random tie-break
                        hits.setdefault(name, []).append(Xall[T][np.lexsort((rng.random(n), -s))[:7 if k == 7 else 1]].sum())
                    if kind == 'fair' and T % 7 == 0:
                        for a, b in pairs: cor.setdefault((a, b), []).append(spearmanr(sc[a], sc[b])[0])
            se = np.std(hits['frequency']) / math.sqrt(len(hits['frequency']))
            print(f'{k} of {n}, {N} draws, world "{kind}" ({worlds} worlds; fair mean {k * (7 if k == 7 else 1) / n:.3f}; standard error about {se:.3f}):')
            for name, h in hits.items(): print(f'    {name}: {np.mean(h):.3f}')
            for (a, b), vals in cor.items(): print(f'    rank correlation of scores, {a} with {b}: {np.nanmean(vals):.2f}')
            sys.stdout.flush()
