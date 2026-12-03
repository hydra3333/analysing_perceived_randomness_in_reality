"""Early exploratory trials for the E_12 specification (kept as run; indicative only).

NOT the method's code, not the specification's final form and not a result of the project. Floating point, numpy,
invented draws only (seven of 35, 450 draws). It compared, before the form was settled: windows of 2, 4, 8 and 16;
one, three and five applications of the symmetric link matrix ("sym"); and a one-directional form sharpened by
C'C ("svd"); on two-regime see-saws, three regimes that change at random ("3"), three regimes in a fixed circle
("3cyc") and fair draws. It differs from the specification's form in two ways: departures are from the fair rate
k/n (not from each number's own rate), and the library runs to T (the present window is not left out). Its
output for seeds 11 and 12 with 60 worlds each is kept beside it in explore_e12_forms_output.txt; each line is
"name, total hits, forecasts" (divide for the mean; chance 1.4; naive standard error about 0.024 for the two
seeds together). The specification cites it only for three side remarks of section 2.4 (five applications no
better than three; windows of two and four much as eight where regimes persist; the symmetric and the
one-directional form alike on regimes in a circle).

    python explore_e12_forms.py <seed> <worlds>
"""
import numpy as np, sys, time
seed = int(sys.argv[1]); rng = np.random.default_rng(seed)
n, k = 35, 7
def make_world(T, kind, stay, delta):
    K = 3 if kind.startswith('3') else 2
    W = np.ones((K, n))
    for z in range(K):
        idx = rng.permutation(n); W[z, idx[:n//2]] = 1 + delta; W[z, idx[n//2:]] = 1 - delta
    if K == 2: W[1] = 2 - W[0]
    if kind == 'null': W[:] = 1
    z = rng.integers(K); X = np.zeros((T, n)); Z = np.zeros(T, int)
    for t in range(T):
        if rng.random() > stay:
            z = (z + 1) % K if kind in ('3cyc', '2') else (z + 1 + rng.integers(K - 1)) % K
        Z[t] = z
        X[t, np.argsort(-np.log(rng.random(n)) / W[z])[:k]] = 1
    return X, Z, W
def top(s): return np.argsort(-(s + 1e-9 * rng.random(n)), kind='stable')[:k]
def evid(Y, L):
    T = len(Y); c = np.cumsum(np.vstack([np.zeros(n), Y]), 0)
    G = np.array([c[s] - c[max(0, s - L)] for s in range(T)]); return G, c[T] - c[max(0, T - L)]
def sym(Y, G, g, m, lo):
    v = g.copy(); Yl, Gl = Y[lo:], G[lo:]
    for _ in range(m):
        v = Gl.T @ (Yl @ v) + Yl.T @ (Gl @ v); v /= np.abs(v).max() + 1e-300
    return v
def svd(Y, G, g, j, lo):
    v = g.copy(); Yl, Gl = Y[lo:], G[lo:]
    for _ in range(j):
        v = Gl.T @ (Yl @ (Yl.T @ (Gl @ v))); v /= np.abs(v).max() + 1e-300      # (N^T N) v, N = Y^T G
    return Yl.T @ (Gl @ v)
cases = [('2', .9, .3), ('2', .97, .2), ('2', .1, .3), ('3', .9, .3), ('3cyc', .9, .3), ('3cyc', .5, .3), ('null', 1, 0)]
names = ['freq', 'win4', 'win8'] + [f'sym L{L} m{m}' for L in (2, 4, 8, 16) for m in (1, 3, 5)] + \
        [f'svd L{L} j{j}' for L in (2, 4, 8, 16) for j in (0, 1, 2)] + ['oracle']
W_ = int(sys.argv[2])
for kind, stay, delta in cases:
    tot = dict.fromkeys(names, 0.0); cnt = 0
    for w in range(W_):
        X, Z, W = make_world(451, kind, stay, delta); Yall = X - k / n
        for t in np.linspace(150, 450, 16).astype(int):
            H, Y, nxt = X[:t], Yall[:t], X[t]
            sc = {'freq': H.sum(0), 'win4': H[-4:].sum(0), 'win8': H[-8:].sum(0), 'oracle': W[Z[t]]}
            for L in (2, 4, 8, 16):
                G, g = evid(Y, L)
                for m in (1, 3, 5): sc[f'sym L{L} m{m}'] = sym(Y, G, g, m, L)
                for j in (0, 1, 2): sc[f'svd L{L} j{j}'] = svd(Y, G, g, j, L)
            for a in names: tot[a] += nxt[top(sc[a])].sum()
            cnt += 1
    print(kind, stay, delta, cnt)
    for a in names: print(f'   {a:12s} {tot[a]:.0f} {cnt}')
