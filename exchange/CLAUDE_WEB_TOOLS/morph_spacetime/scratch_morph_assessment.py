# Scratch checks for Claude's assessment of MORPHED_SPACETIME_GEOMETRY_PROBABILITY_MAPS (18 December 2026).
# An assessor's scratch on INVENTED draws only. It is not the subproject's code, not a method and not a result of
# the project; it reads no draw and no file of the project. Geometry, costs, both historical matchings, the maps
# (grid, kernel, prior) and the label weights follow the reviewer's four-draw demonstration
# (exchange/CHATGPT_WEB_TOOLS/morph_spacetime/morph_four_draws.py) and part 0 checks that they reproduce its
# printed figures. The decoder is the proposal's competitive bumping on row-normalised scores (algorithms 3a).
# Nothing here was tuned: sigma, alpha, beta and lambda are the demonstration's illustrative values.
# Run: python -I -B scratch_morph_assessment.py [worlds]      (default 100 histories of each kind; about 5 minutes)
import itertools
import math
import sys
import time
from collections import deque

import numpy as np

N, K, R = 47, 7, 46
SIGMA, ALPHA, LAMBDA = 1.5, 1.0, 0.25
SEED = 20261218
T_DRAWS, WARM = 240, 20                      # draws in an invented history; draws before the first scored target
FAIR_MEAN = K * K / N

IX, IY = np.meshgrid(np.arange(-R, R), np.arange(R))
INSIDE = (IX + 0.5) ** 2 + (IY + 0.5) ** 2 <= R * R
CELL = np.full(INSIDE.shape, -1)
CELL[INSIDE] = np.arange(INSIDE.sum())       # row-major, as the demonstration's GRID list
GX, GY = (IX[INSIDE] + 0.5).astype(float), (IY[INSIDE] + 0.5).astype(float)
G = GX.size
BASE = 1.0 / G
PERMS = np.array(list(itertools.permutations(range(K))))
ROWS = np.arange(K)


def frame(draw):
    """Sorted labels -> (near, far, xy) in the half-turn near/far geometry."""
    d = np.abs(np.subtract.outer(draw, draw))
    far = d.max(1)
    near = np.where(d == 0, 99, d).min(1)
    theta = math.pi * far / R
    return near, far, np.column_stack((near * np.cos(theta), near * np.sin(theta)))


def cost(a, b):
    """Squared distance plus 1 (unit time), rounded to 1e-9 as whole numbers (the demonstration's rule)."""
    return np.rint(1e9 * ((a[:, None, 0] - b[None, :, 0]) ** 2 + (a[:, None, 1] - b[None, :, 1]) ** 2 + 1)
                   ).astype(np.int64)


def match_global(c):
    return PERMS[int(np.argmin(c[ROWS, PERMS].sum(1)))]          # first minimum: lowest in dictionary order


def match_competitive(c):
    """Deferred acceptance; sources propose by (cost, target); a target keeps the lower (cost, source)."""
    prefs = [deque(sorted(range(K), key=lambda j: (c[i, j], j))) for i in range(K)]
    pending, held = deque(range(K)), {}
    while pending:
        i = pending.popleft()
        j = prefs[i].popleft()
        if j not in held:
            held[j] = i
        elif (c[i, j], i) < (c[held[j], j], held[j]):
            pending.append(held[j])
            held[j] = i
        else:
            pending.append(i)
    out = np.empty(K, dtype=int)
    for j, i in held.items():
        out[i] = j
    return out


def match_greedy(c):
    """Closest remaining pair first (ties: lower source, then lower target)."""
    out, used = np.full(K, -1), set()
    for _, i, j in sorted((c[i, j], i, j) for i in range(K) for j in range(K)):
        if out[i] < 0 and j not in used:
            out[i] = j
            used.add(j)
    return out


def kernels(xy):
    k = np.exp(-((GX[None, :] - xy[:, 0:1]) ** 2 + (GY[None, :] - xy[:, 1:2]) ** 2) / (2 * SIGMA ** 2))
    return k / k.sum(1, keepdims=True)


def cells(xy):
    ix, iy = np.floor(xy[:, 0]).astype(int), np.floor(xy[:, 1]).astype(int)
    ok = (iy >= 0) & (iy < R) & (ix >= -R) & (ix < R)
    out = np.full(len(xy), -1)
    out[ok] = CELL[iy[ok], ix[ok] + R]
    return out


def weights(cnt, t):
    return (1 - LAMBDA) / N + LAMBDA * (cnt + 1) / (K * t + N)


def decode(points, sums, cnt, t, minus=None):
    """Seven points -> seven distinct labels (1-based) by competitive bumping on row-normalised scores.
    minus = (labels0, kernel rows) removes those observations first (the leave-one-out maps)."""
    w, g = weights(cnt, t), cells(points)
    u = np.empty((K, N))
    for i in range(K):
        if g[i] < 0:
            u[i] = w                                             # outside the support: no spatial evidence
        else:
            col, c = sums[:, g[i]].copy(), cnt.astype(float).copy()
            if minus is not None:
                col[minus[0]] -= minus[1][:, g[i]]
                c[minus[0]] -= 1
            u[i] = w * (col + ALPHA * BASE) / (c + ALPHA)
    u /= u.sum(1, keepdims=True)
    prefs = [deque(np.argsort(-u[i], kind='stable')) for i in range(K)]
    pending, held = deque(range(K)), {}
    while pending:
        i = pending.popleft()
        j = prefs[i].popleft()
        if j not in held:
            held[j] = i
        elif (u[i, j], -i) > (u[held[j], j], -held[j]):
            pending.append(held[j])
            held[j] = i
        else:
            pending.append(i)
    return {j + 1 for j in held}, int((g < 0).sum())


def nearest_free(preds):
    used = set()
    for p in preds:
        used.add(min((l for l in range(1, N + 1) if l not in used), key=lambda l: (abs(l - p), l)))
    return used


def ot_rms(pred, actual):
    """Root mean square distance a point, the predicted seven optimally paired with the actual seven."""
    d = (pred[:, None, 0] - actual[None, :, 0]) ** 2 + (pred[:, None, 1] - actual[None, :, 1]) ** 2
    return float(d[ROWS, PERMS].sum(1).min() / K)


def fair(rng):
    return np.sort(rng.choice(N, K, replace=False) + 1)


def world_fair(rng):
    return [fair(rng) for _ in range(T_DRAWS)]


def world_drift(rng, eps):
    """Seven points move along the number line at a steady 1 or 2 labels a draw, bouncing at the ends;
    each draw a point jumps to a random free label, with a new speed, with chance eps."""
    speeds = [-2, -1, 1, 2]
    pos, vel = [int(x) for x in fair(rng)], [int(rng.choice(speeds)) for _ in range(K)]
    out = [np.array(sorted(pos))]
    for _ in range(1, T_DRAWS):
        tent = []
        for i in range(K):
            if rng.random() < eps:
                tent.append(None)
                continue
            p = pos[i] + vel[i]
            if p < 1:
                p, vel[i] = 2 - p, -vel[i]
            if p > N:
                p, vel[i] = 2 * N - p, -vel[i]
            tent.append(p)
        used, new = set(), [None] * K
        for i in range(K):
            if tent[i] is not None:
                p = tent[i]
                if p in used:
                    p = min((l for l in range(1, N + 1) if l not in used), key=lambda l: (abs(l - tent[i]), l))
                new[i] = p
                used.add(p)
        for i in range(K):
            if tent[i] is None:
                p = int(rng.choice([l for l in range(1, N + 1) if l not in used]))
                new[i], vel[i] = p, int(rng.choice(speeds))
                used.add(p)
        pos = new
        out.append(np.array(sorted(pos)))
    return out


def world_shape(rng, eps):
    """The draw's shape (its six gaps) is kept; its place on the line is redrawn at random every draw;
    with chance eps the whole draw is a fresh fair one."""
    s = fair(rng)
    out = [s]
    for _ in range(1, T_DRAWS):
        if rng.random() < eps:
            s = fair(rng)
        else:
            base = s - s[0]
            s = base + int(rng.integers(1, N - base[-1] + 1))
        out.append(s)
    return out


ARMS = ['FREQ', 'LAST', 'LINE_CV', 'POLAR_NM', 'POLAR_CV_A', 'POLAR_CV_B']
ORACLES = ['TRUE_PTS_CAUSAL', 'TRUE_PTS_INSAMPLE', 'TRUE_PTS_LEAVE1OUT']


def run_world(draws):
    """One invented history through every arm. Returns mean hits a scored draw for each arm and diagnostics."""
    fr = [frame(d) for d in draws]
    ker = [kernels(f[2]) for f in fr]
    lab0 = [d - 1 for d in draws]
    mature, mcnt = np.zeros((N, G)), np.zeros(N)
    for t in range(T_DRAWS):
        np.add.at(mature, lab0[t], ker[t])
        mcnt[lab0[t]] += 1
    sums, cnt = np.zeros((N, G)), np.zeros(N)
    hits = {a: [] for a in ARMS + ORACLES}
    diag = {k: [] for k in ('self', 'out_A', 'out_B', 'same_map', 'ot_NM', 'ot_CV_A', 'ot_CV_B', 'ot_MEAN_B',
                            'step_B', 'step_A', 'nn', 'greedy')}
    pid, psum, pcnt = np.arange(K), fr[0][2].copy(), np.ones(K)   # global-matching paths: running means
    prev_a = prev_b = None
    for t in range(T_DRAWS - 1):                                  # draws 0..t are known; the target is t + 1
        np.add.at(sums, lab0[t], ker[t])
        cnt[lab0[t]] += 1
        if t >= 1:
            c = cost(fr[t - 1][2], fr[t][2])
            prev_a, prev_b = match_competitive(c), match_global(c)
            new_pid = np.empty(K, dtype=int)
            new_pid[prev_b] = pid
            pid = new_pid
            psum[pid] += fr[t][2]
            pcnt[pid] += 1
            diag['same_map'].append(float((prev_a == prev_b).all()))
            diag['greedy'].append(float((prev_a == match_greedy(c)).all()))
            d = np.sqrt(((fr[t - 1][2][:, None, :] - fr[t][2][None, :, :]) ** 2).sum(2))
            diag['step_A'].append(float(d[ROWS, prev_a].mean()))
            diag['step_B'].append(float(d[ROWS, prev_b].mean()))
            w = np.sqrt(((fr[t][2][:, None, :] - fr[t][2][None, :, :]) ** 2).sum(2))
            diag['nn'].append(float(np.where(np.eye(K, dtype=bool), 1e9, w).min(1).mean()))
        if t < WARM:
            continue
        target, now = set(int(x) for x in draws[t + 1]), fr[t][2]
        cv_a, cv_b = np.empty((K, 2)), np.empty((K, 2))
        cv_a[prev_a] = 2 * now[prev_a] - fr[t - 1][2]
        cv_b[prev_b] = 2 * now[prev_b] - fr[t - 1][2]
        order = np.argsort(-cnt, kind='stable')[:K]
        tick = {'FREQ': {int(j) + 1 for j in order}, 'LAST': set(int(x) for x in draws[t]),
                'LINE_CV': nearest_free([int(x) for x in 2 * draws[t] - draws[t - 1]])}
        tick['POLAR_NM'], _ = decode(now, sums, cnt, t + 1)
        tick['POLAR_CV_A'], out_a = decode(cv_a, sums, cnt, t + 1)
        tick['POLAR_CV_B'], out_b = decode(cv_b, sums, cnt, t + 1)
        true_pts = fr[t + 1][2]
        tick['TRUE_PTS_CAUSAL'], _ = decode(true_pts, sums, cnt, t + 1)
        tick['TRUE_PTS_INSAMPLE'], _ = decode(true_pts, mature, mcnt, T_DRAWS)
        tick['TRUE_PTS_LEAVE1OUT'], _ = decode(true_pts, mature, mcnt, T_DRAWS - 1,
                                               minus=(lab0[t + 1], ker[t + 1]))
        for a in ARMS + ORACLES:
            assert len(tick[a]) == K and all(1 <= x <= N for x in tick[a])
            hits[a].append(len(tick[a] & target))
        diag['self'].append(len(tick['POLAR_NM'] & tick['LAST']))
        diag['out_A'].append(out_a / K)
        diag['out_B'].append(out_b / K)
        diag['ot_NM'].append(ot_rms(now, true_pts))
        diag['ot_CV_A'].append(ot_rms(cv_a, true_pts))
        diag['ot_CV_B'].append(ot_rms(cv_b, true_pts))
        diag['ot_MEAN_B'].append(ot_rms((psum / pcnt[:, None])[pid], true_pts))
    return {a: float(np.mean(v)) for a, v in hits.items()}, {k: float(np.mean(v)) for k, v in diag.items()}


def part0():
    print('0. This scratch against the reviewer\'s four-draw demonstration (seed 20261218)')
    from random import Random
    rng = Random(SEED)
    draws = [np.array(sorted(rng.sample(range(1, N + 1), K))) for _ in range(4)]
    fr = [frame(d) for d in draws]
    want = [(89.732601108, 70.756003992), (22.054925113, 22.045687042), (108.953352834, 55.521471449)]
    ok = True
    for t in range(3):
        c = cost(fr[t][2], fr[t + 1][2])
        a, b = match_competitive(c), match_global(c)
        got = (c[ROWS, a].sum() / 1e9, c[ROWS, b].sum() / 1e9)
        ok &= all(abs(x - y) < 5e-10 for x, y in zip(got, want[t]))
        print(f'   D{t}->D{t + 1}: competitive {got[0]:.9f}; optimal {got[1]:.9f}')
    sums, cnt, peaks = np.zeros((N, G)), np.zeros(N), []
    for t in range(4):
        np.add.at(sums, draws[t] - 1, kernels(fr[t][2]))
        cnt[draws[t] - 1] += 1
        m = (sums + ALPHA * BASE) / (cnt[:, None] + ALPHA)
        assert np.allclose(m.sum(1), 1) and m.min() > 0
        peaks.append((float(m[16].max()), float(weights(cnt, t + 1)[16])))
    wantp = [(0.000299940, 0.020587076), (0.034504782, 0.024154168), (0.034504782, 0.023310388),
             (0.023678247, 0.025957447)]
    ok &= all(abs(p[0] - q[0]) < 5e-10 and abs(p[1] - q[1]) < 5e-10 for p, q in zip(peaks, wantp))
    print('   label 17, peak mass and weight after each draw:')
    for p, w in peaks:
        print(f'      {p:.9f}  {w:.9f}')
    print(f'   grid cells {G}; all figures equal the demonstration\'s printed output: {bool(ok)}')
    assert ok


def part1(rng):
    print()
    print('1. The geometry under fair draws (20,000 invented draws of 7 from 47)')
    near, far, lab = [], [], []
    for _ in range(20000):
        d = fair(rng)
        n_, f_, _ = frame(d)
        near.append(n_)
        far.append(f_)
        lab.append(d)
    near, far, lab = np.concatenate(near), np.concatenate(far), np.concatenate(lab)
    for cut in (1, 2, 3):
        print(f'   points with near <= {cut}: {100 * (near <= cut).mean():5.1f} per cent')
    def eta2(v, key):
        tot = ((v - v.mean()) ** 2).sum()
        within = sum(((v[key == q] - v[key == q].mean()) ** 2).sum() for q in np.unique(key))
        return 1 - within / tot
    fold = np.minimum(lab, N + 1 - lab)
    print(f'   variance of far (the angle) fixed by the label alone      : {100 * eta2(far, lab):5.1f} per cent')
    print(f'   ... by the label folded about the middle (j and 48 - j)   : {100 * eta2(far, fold):5.1f} per cent')
    print(f'   variance of near (the radius) fixed by the label alone    : {100 * eta2(near, lab):5.1f} per cent')
    arc = math.pi / R
    print(f'   one label step of far moves a point {arc:.3f} x near along its arc; the kernel width is {SIGMA}:')
    print(f'      near 1: {SIGMA / arc:5.1f} label steps a kernel width; near 3: {SIGMA / (3 * arc):5.1f};'
          f' near 6: {SIGMA / (6 * arc):5.1f}')


def part2(worlds):
    print()
    print(f'2. Every arm on invented histories ({worlds} histories of each kind, {T_DRAWS} draws each,')
    print(f'   targets {WARM + 1} to {T_DRAWS - 1} scored: {T_DRAWS - 1 - WARM} a history). Mean hits a draw;'
          f' fair mean {FAIR_MEAN:.4f}.')
    scored = T_DRAWS - 1 - WARM
    sd = math.sqrt(K * (K / N) * (1 - K / N) * (N - K) / (N - 1))
    need = 2 * sd / math.sqrt(scored)
    print(f'   For Z = 2 in ONE history of {scored} scored draws an arm needs {FAIR_MEAN + need:.3f}'
          f' (fair + {need:.3f}).')
    print(f'   With only 10 scored draws (a ten-draw holdout) it needs {FAIR_MEAN + 2 * sd / math.sqrt(10):.3f}.')
    kinds = [('FAIR', lambda r: world_fair(r)),
             ('DRIFT eps 0.1', lambda r: world_drift(r, 0.1)),
             ('DRIFT eps 0.5', lambda r: world_drift(r, 0.5)),
             ('DRIFT eps 0.8', lambda r: world_drift(r, 0.8)),
             ('DRIFT eps 0.9', lambda r: world_drift(r, 0.9)),
             ('SHAPE eps 0.2', lambda r: world_shape(r, 0.2))]
    alld = {}
    for ki, (name, make) in enumerate(kinds):
        res, dg = [], []
        for wdx in range(worlds):
            h, d = run_world(make(np.random.default_rng([SEED, ki, wdx])))
            res.append(h)
            dg.append(d)
        alld[name] = dg
        print(f'   {name}')
        for a in ARMS + ORACLES:
            v = np.array([r[a] for r in res])
            note = '   (given the answer\'s own points: a ceiling)' if a in ORACLES else ''
            print(f'      {a:19s} {v.mean():6.3f}  +/- {v.std(ddof=1) / math.sqrt(worlds):.3f}{note}')
    print()
    print('3. Diagnostics (means over the same histories)')
    for name, dg in alld.items():
        m = {k: float(np.mean([d[k] for d in dg])) for k in dg[0]}
        print(f'   {name}')
        print(f'      matched step: competitive {m["step_A"]:.2f}, global {m["step_B"]:.2f};'
              f' nearest neighbour within a draw {m["nn"]:.2f}')
        print(f'      the two matchings identical in {100 * m["same_map"]:.1f} per cent of transitions;')
        print(f'      competitive = closest-pair-first in {100 * m["greedy"]:.1f} per cent of transitions')
        print(f'      POLAR_NM ticket shares {m["self"]:.2f} of 7 labels with the last draw;')
        print(f'      straight-line points outside the support: A {100 * m["out_A"]:.0f},'
              f' B {100 * m["out_B"]:.0f} per cent')
        print(f'      mean squared miss a point (predicted seven optimally paired with the actual seven):')
        print(f'         no-motion {m["ot_NM"]:.1f}, path mean {m["ot_MEAN_B"]:.1f},'
              f' straight line A {m["ot_CV_A"]:.1f}, B {m["ot_CV_B"]:.1f}')


def part4(rng):
    print()
    print('4. Ceilings under fair draws: what the geometry itself can give back, the next points known exactly')
    # (a) An exact joint decoder that knows the next draw's whole shape (its six gaps), up to its place on the
    #     line and its mirror image, which the near/far plane cannot show. Best ticket: the seven likeliest labels.
    best, places = [], []
    for _ in range(20000):
        base = fair(rng)
        base = base - base[0]
        p = np.zeros(N + 1)
        configs = set()
        for b in (base, base[-1] - base[::-1]):
            for m in range(1, N - base[-1] + 1):
                configs.add(tuple(int(x) for x in b + m))
        for cfg in configs:
            p[list(cfg)] += 1.0 / len(configs)
        best.append(float(np.sort(p)[-K:].sum()))
        places.append(len(configs))
    print(f'   (a) the whole next shape known, exact decoder: {np.mean(best):.3f} hits of 7 on average')
    print(f'       (the shape, with its mirror image, fits the line in {np.mean(places):.1f} ways on average)')
    # (b) The proposal's maps and decoder, leave-one-out, as the history grows.
    for t_len in (240, 1000, 4000):
        draws = [fair(rng) for _ in range(t_len)]
        mature, mcnt = np.zeros((N, G)), np.zeros(N)
        for d in draws:
            np.add.at(mature, d - 1, kernels(frame(d)[2]))
            mcnt[d - 1] += 1
        got = []
        for t in range(t_len - 400 if t_len > 400 else 0, t_len):
            pts = frame(draws[t])[2]
            tick, _ = decode(pts, mature, mcnt, t_len - 1, minus=(draws[t] - 1, kernels(pts)))
            got.append(len(tick & set(int(x) for x in draws[t])))
        print(f'   (b) the maps and decoder, leave-one-out, history of {t_len:4d} draws: {np.mean(got):.3f} of 7'
              f' (+/- {np.std(got, ddof=1) / math.sqrt(len(got)):.3f}; {len(got)} targets)')


if __name__ == '__main__':
    start = time.time()
    worlds = int(sys.argv[1]) if len(sys.argv) > 1 else 100
    print(f'Python {sys.version.split()[0]}, numpy {np.__version__}; seed {SEED}; invented draws only')
    part0()
    part1(np.random.default_rng([SEED, 99]))
    part2(worlds)
    part4(np.random.default_rng([SEED, 98]))
    print()
    print(f'Done in {time.time() - start:.0f} s.')
