# Prover: MORPH_SPACETIME_MATRIX_A, brief limited modelling (18 December 2026; groundwork: decision log entry
# 1282, the reviewer's reply 81df7e6, the owner's choices of 19:01). A SEPARATE EXPERIMENT: a scratch prover, not
# a method, outside the installed system. It reads ONE accepted Oz Lotto results file given on the command line
# (the owner's copy; never committed), main numbers only, the latest ten draws unread, and prints measures only.
# Anything from real draws is SUGGESTIVE. Every arm is also run on invented fair histories (the chance baseline)
# and on two invented worlds with real spatial memory, to show the arms can see it when it exists.
#
# The matrices (the owner's definition): 1..47 filled row by row into the smallest rectangle that holds them, no
# row or column removable. 13 shapes; 1x47 and 47x1 are both the number line, so 12 distinct layouts are run.
# A draw is a frame of seven ticked cells. Every forecast uses earlier draws only and is scored against its own
# draw and used for nothing else. No wrap-around anywhere.
#
# The arms (settings fixed in advance, none tuned):
#   CURVE   link ticked cells frame to frame (A closest pair first; B least total squared distance); extend each
#           path one draw by LINE2 (line through the last two points) or LINE4 (least-squares line through the
#           last four); name the nearest free cell. ("Stay put" on a fixed grid is LAST: counted once.)
#   HEAT    h = FADE x P h + ticks, P = one step of heat spreading between side neighbours (nothing leaks at the
#           edges); the seven hottest cells. FADING is the same with no spreading (the same on every layout).
#   LOCAL4 / LOCAL8  the learned local rule (the NL-means block, C): a cell's own last three states matched
#           exactly, its side (4) or all (8) neighbours' states over those three draws matched softly (weight
#           2^-differences), only against cells with the same set of neighbours; score = weighted share of
#           look-alikes that were ticked next, less the plain share; the seven highest.
#   CENTRE  shift the last draw's seven cells by the centre of mass's last movement; name the nearest free cells.
#   ANALOG  whole-frame analogues (the same on every layout): earlier moments weighted by 2^(numbers shared with
#           the last two frames); what followed them. A plain rule of that kind, not E_45's exact one.
#   FREQ    the seven most drawn so far.   LAST  repeat the last draw.
# Invented worlds: FAIR; DRIFT (seven cells moving steadily on the 7x7 layout, bouncing, a fifth jumping each
# draw); EXCLUSION (the reviewer's symmetric exclusion walk on the 7x7 layout: 30 random neighbour swaps a draw).
# Run: python -I -B prover_matrix_a.py <OZLOTTO_results_master.csv> [fair histories] [holdout]
import csv
import itertools
import sys
import time
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / 'a_p_r_i_r_DEV' / 'src'))
import numpy as np

from evaluation import divisions as dv

N, K, SEED, WARM = 47, 7, 20261218, 40
ETA, FADE = 0.2, 0.9
LAYOUTS = [(1, 47), (2, 24), (3, 16), (4, 12), (5, 10), (6, 8), (7, 7), (8, 6), (10, 5), (12, 4), (16, 3), (24, 2)]
PERMS = np.array(list(itertools.permutations(range(K))))
ROWS = np.arange(K)
SIDE = [(1, 0), (-1, 0), (0, 1), (0, -1)]
ALL8 = SIDE + [(1, 1), (1, -1), (-1, 1), (-1, -1)]
POW = 2.0 ** -np.arange(33)


class Layout:
    def __init__(self, r, c):
        self.name = f'{r}x{c}'
        self.xy = np.array([(j % c, j // c) for j in range(N)], dtype=float)
        cell = {(j % c, j // c): j for j in range(N)}
        self.nb = {}
        for tag, offs in (('4', SIDE), ('8', ALL8)):
            lists = [[(o, cell[(x + dx, y + dy)]) for o, (dx, dy) in enumerate(offs) if (x + dx, y + dy) in cell]
                     for x, y in ((j % c, j // c) for j in range(N))]
            self.nb[tag] = lists
        a = np.zeros((N, N))
        for j, lst in enumerate(self.nb['4']):
            for _, i in lst:
                a[j, i] = 1
        self.P = np.eye(N) - ETA * (np.diag(a.sum(1)) - a)
        self.same8 = all(len(self.nb['8'][j]) == len(self.nb['4'][j]) for j in range(N))


LAYS = [Layout(r, c) for r, c in LAYOUTS]


def sq(a, b):
    return ((a[:, None, :] - b[None, :, :]) ** 2).sum(2)


def link_a(c):
    out, used = np.full(K, -1), set()
    for f in np.argsort(c, axis=None, kind='stable'):
        i, j = divmod(int(f), K)
        if out[i] < 0 and j not in used:
            out[i] = j
            used.add(j)
    return out


def link_b(c):
    return PERMS[int(np.argmin(c[ROWS, PERMS].sum(1)))]


def nearest_cells(points, xy):
    """Seven points -> seven distinct numbers: closest (point, cell) pair first; ties to the lower number."""
    d = np.round(sq(points, xy), 9)
    got, free = set(), set(range(K))
    for f in np.argsort(d, axis=None, kind='stable'):
        i, j = divmod(int(f), N)
        if i in free and j not in got:
            got.add(j)
            free.discard(i)
            if not free:
                break
    return {j + 1 for j in got}


def top7(score):
    return {int(j) + 1 for j in np.argsort(-score, kind='stable')[:K]}


def local_library(x, lay, tag):
    """Codes for the learned local rule: for each draw s >= 2 and cell, its own three states and its neighbours'
    states over draws s-2..s; grouped by (which neighbours exist, own word), in draw order."""
    T = len(x)
    own = x[:-2] * 4 + x[1:-1] * 2 + x[2:]                         # row s-2 is draw s
    code = np.zeros((T - 2, N), dtype=np.int64)
    mask = []
    for j, lst in enumerate(lay.nb[tag]):
        mask.append(tuple(o for o, _ in lst))
        bit = 0
        for _, i in lst:
            for back in range(3):
                code[:, j] |= x[2 - back:T - back, i].astype(np.int64) << bit
                bit += 1
    groups = {}
    for s in range(2, T - 1):                                       # the next state of draw s is known
        for j in range(N):
            groups.setdefault((mask[j], int(own[s - 2, j])), []).append((s, int(code[s - 2, j]), int(x[s + 1, j])))
    packed = {k: tuple(np.array(col) for col in zip(*v)) for k, v in groups.items()}
    return own, code, mask, packed


def local_scores(t, lib):
    own, code, mask, packed = lib
    out, cache = np.zeros(N), {}
    for j in range(N):
        key = (mask[j], int(own[t - 2, j]), int(code[t - 2, j]))
        if key not in cache:
            val = 0.0
            if key[:2] in packed:
                s_, c_, y_ = packed[key[:2]]
                n = int(np.searchsorted(s_, t - 1, side='right'))   # look-alikes whose next state is known
                if n:
                    w = POW[np.bitwise_count(c_[:n] ^ key[2])]
                    val = float((w * y_[:n]).sum() / w.sum() - y_[:n].mean())
            cache[key] = val
        out[j] = cache[key]
    return out


def arm_names():
    names = []
    for lay in LAYS:
        names += [f'CURVE {c}/{l} {lay.name}' for c in ('LINE2', 'LINE4') for l in ('A', 'B')]
        names += [f'HEAT {lay.name}', f'LOCAL4 {lay.name}', f'CENTRE {lay.name}']
        if not lay.same8:
            names.append(f'LOCAL8 {lay.name}')
    return names + ['FADING', 'ANALOG', 'FREQ', 'LAST']


ARMS = arm_names()


def run(draws):
    """One history through every arm. Returns {arm: list of main matches, one a scored draw}."""
    T = len(draws)
    x = np.zeros((T, N), dtype=np.int64)
    for t, d in enumerate(draws):
        x[t, [j - 1 for j in d]] = 1
    order = [sorted(d) for d in draws]
    hits = {a: [] for a in ARMS}
    over = x @ x.T
    libs = {(lay.name, tag): local_library(x, lay, tag) for lay in LAYS for tag in ('4', '8')
            if tag == '4' or not lay.same8}
    hist = {(lay.name, l): [] for lay in LAYS for l in 'AB'}
    heat = {lay.name: np.zeros(N) for lay in LAYS}
    fading, seen = np.zeros(N), np.zeros(N)
    for t in range(T - 1):
        idx = [j - 1 for j in order[t]]
        seen += x[t]
        fading = FADE * fading + x[t]
        for lay in LAYS:
            heat[lay.name] = FADE * (lay.P @ heat[lay.name]) + x[t]
            pts = lay.xy[idx]
            for l in 'AB':
                h = hist[(lay.name, l)]
                if h:
                    m = (link_a if l == 'A' else link_b)(sq(h[-1], pts))
                    pts_l = pts[m]
                else:
                    pts_l = pts
                h.append(pts_l)
                del h[:-4]
        if t < WARM:
            continue
        target = set(draws[t + 1])
        tick = {'FREQ': top7(seen), 'LAST': set(draws[t]), 'FADING': top7(fading)}
        w = 2.0 ** (over[1:t, t] + over[0:t - 1, t - 1])           # moments s = 1..t-1 against (t, t-1)
        tick['ANALOG'] = top7((w[:, None] * x[2:t + 1]).sum(0) / w.sum())
        for lay in LAYS:
            for l in 'AB':
                h = hist[(lay.name, l)]
                tick[f'CURVE LINE2/{l} {lay.name}'] = nearest_cells(2 * h[-1] - h[-2], lay.xy)
                tick[f'CURVE LINE4/{l} {lay.name}'] = nearest_cells(h[-1] + 0.5 * h[-2] - 0.5 * h[-4], lay.xy)
            tick[f'HEAT {lay.name}'] = top7(heat[lay.name])
            tick[f'LOCAL4 {lay.name}'] = top7(local_scores(t, libs[(lay.name, '4')]))
            if not lay.same8:
                tick[f'LOCAL8 {lay.name}'] = top7(local_scores(t, libs[(lay.name, '8')]))
            now, before = lay.xy[idx], lay.xy[[j - 1 for j in order[t - 1]]]
            tick[f'CENTRE {lay.name}'] = nearest_cells(now + (now.mean(0) - before.mean(0)), lay.xy)
        for a in ARMS:
            assert len(tick[a]) == K
            hits[a].append((len(tick[a] & target), tick[a]))
    return hits


def fair_history(rng, T):
    return [[int(v) + 1 for v in rng.choice(N, K, replace=False)] for _ in range(T)]


def drift_history(rng, T, eps=0.2):
    lay = LAYS[6]
    cell = {(int(a), int(b)): j for j, (a, b) in enumerate(lay.xy)}
    moves = [(dx, dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1) if (dx, dy) != (0, 0)]
    pos = [int(v) for v in rng.choice(N, K, replace=False)]
    vel = [moves[int(rng.integers(8))] for _ in range(K)]
    out = []
    for _ in range(T):
        out.append([p + 1 for p in pos])
        used, new = set(), []
        for i in range(K):
            if rng.random() < eps:
                new.append(None)
                continue
            px, py = lay.xy[pos[i]]
            dx, dy = vel[i]
            if (px + dx, py + dy) not in cell:
                dx, dy = -dx, -dy
                vel[i] = (dx, dy)
            want = cell.get((px + dx, py + dy), pos[i])
            if want in used:
                want = min((j for j in range(N) if j not in used),
                           key=lambda j: (float(((lay.xy[j] - lay.xy[want]) ** 2).sum()), j))
            used.add(want)
            new.append(want)
        for i in range(K):
            if new[i] is None:
                new[i] = int(rng.choice([j for j in range(N) if j not in used]))
                used.add(new[i])
                vel[i] = moves[int(rng.integers(8))]
        pos = new
    return out


def exclusion_history(rng, T, swaps=30):
    lay = LAYS[6]
    edges = [(j, i) for j, lst in enumerate(lay.nb['4']) for _, i in lst if j < i]
    occ = np.zeros(N, dtype=bool)
    occ[rng.choice(N, K, replace=False)] = True
    out = []
    for _ in range(T):
        out.append([int(j) + 1 for j in np.flatnonzero(occ)])
        for e in rng.integers(len(edges), size=swaps):
            a, b = edges[int(e)]
            occ[a], occ[b] = occ[b], occ[a]
    return out


def invented(job):
    kind, seed, T = job
    rng = np.random.default_rng([SEED, seed, {'FAIR': 0, 'DRIFT': 1, 'EXCLUSION': 2}[kind]])
    make = {'FAIR': fair_history, 'DRIFT': drift_history, 'EXCLUSION': exclusion_history}[kind]
    return {a: float(np.mean([m for m, _ in v])) for a, v in run(make(rng, T)).items()}


def main():
    began = time.time()
    path = sys.argv[1]
    worlds = int(sys.argv[2]) if len(sys.argv) > 2 else 200
    holdout = int(sys.argv[3]) if len(sys.argv) > 3 else 10
    with open(path, newline='') as handle:
        rows = list(csv.DictReader(handle))
    rows = rows[:len(rows) - holdout]
    draws = [[int(r[f'Drawn_{i}']) for i in range(1, K + 1)] for r in rows]
    supps = [[int(r[f'Supp_{i}']) for i in range(1, 4)] for r in rows]
    T = len(draws)
    real = run(draws)
    scored = len(real['LAST'])
    print(f'Python {sys.version.split()[0]}, numpy {np.__version__}. Oz Lotto draws read: {rows[0]["Draw_Number"]}'
          f' to {rows[-1]["Draw_Number"]} ({T}); the latest {holdout} left unread.')
    print(f'{len(ARMS)} arms on {len(LAYS)} layouts; {scored} predictions scored (draws'
          f' {rows[T - scored]["Draw_Number"]} to {rows[-1]["Draw_Number"]}). Spreading {ETA}, fade {FADE}.')
    with Pool(2) as pool:
        fair = pool.map(invented, [('FAIR', s, T) for s in range(worlds)])
        drift = pool.map(invented, [('DRIFT', s, T) for s in range(20)])
        excl = pool.map(invented, [('EXCLUSION', s, T) for s in range(20)])
    fm = {a: np.array([f[a] for f in fair]) for a in ARMS}
    z = {a: (np.mean([m for m, _ in real[a]]) - fm[a].mean()) / fm[a].std(ddof=1) for a in ARMS}
    print()
    print(f'1. Every arm on the real draws, beside {worlds} invented fair histories. Chance: mean {K * K / N:.3f}.')
    print('   arm                       mean worst best  3+  prize draws (division: draws)   fair mean +/- spread'
          '  spreads')
    for a in ARMS:
        h = np.array([m for m, _ in real[a]])
        d = []
        for (m, ticket), t in zip(real[a], range(T - scored, T)):
            s_ = min(len(ticket & set(supps[t])), dv.SUPP_COUNT, K - m)
            d.append(dv.division(dv.OZLOTTO, m, supplementary_matches=s_))
        d = np.array(d)
        won = ', '.join(f'{k}: {int((d == k).sum())}' for k in range(1, 8) if (d == k).any()) or 'none'
        print(f'   {a:24s} {h.mean():5.3f}  {h.min():3d}  {h.max():3d} {int((h >= 3).sum()):3d}  {won:30s}'
              f' {fm[a].mean():5.3f} +/- {fm[a].std(ddof=1):.3f}   {z[a]:+5.1f}')
    print()
    print('2. By kind of arm (real draws): how many arms, their means, and the best arm in spreads')
    kinds = ['CURVE LINE2', 'CURVE LINE4', 'HEAT', 'LOCAL4', 'LOCAL8', 'CENTRE', 'FADING', 'ANALOG', 'FREQ', 'LAST']
    for k in kinds:
        arms = [a for a in ARMS if a.startswith(k)]
        means = [np.mean([m for m, _ in real[a]]) for a in arms]
        best = max(arms, key=lambda a: z[a])
        print(f'   {k:12s} {len(arms):3d} arms; means {min(means):.3f} to {max(means):.3f};'
              f' best {best} at {z[best]:+.1f}; lowest {min(z[a] for a in arms):+.1f}')
    best = max(ARMS, key=lambda a: z[a])
    zf = np.array([[(f[a] - fm[a].mean()) / fm[a].std(ddof=1) for a in ARMS] for f in fair])
    top = zf.max(1)
    print()
    print(f'3. The best of all {len(ARMS)} arms on the real draws: {best} at {z[best]:+.2f} spreads.')
    print(f'   In the invented fair histories the best arm of a history sat at {np.median(top):+.2f} (middle value);')
    print(f'   it reached {z[best]:+.2f} or more in {100 * (top >= z[best]).mean():.0f} per cent of fair histories.')
    print(f'   The lowest real arm sat at {min(z.values()):+.2f}; the lowest of a fair history at'
          f' {np.median(zf.min(1)):+.2f} (middle value).')
    print()
    print('4. Can the arms see spatial memory when it is really there? Two invented worlds on the 7x7 layout,')
    print('   20 histories each; mean matches a draw (fair is 1.043). The 7x7 arms and the layout-free arms:')
    show = [a for a in ARMS if a.endswith(' 7x7')] + ['FADING', 'ANALOG', 'FREQ', 'LAST']
    print('   arm                       DRIFT   EXCLUSION')
    for a in show:
        print(f'   {a:24s} {np.mean([w[a] for w in drift]):6.3f}   {np.mean([w[a] for w in excl]):6.3f}')
    print()
    print(f'Done in {time.time() - began:.0f} s.')


if __name__ == '__main__':
    main()
