# Prover: how do the evolving probability maps evolve, and does re-seeding them help? (18 December 2026)
# Written at the owner's request during his clarification of MORPH_SPACETIME_POLAR_A. A scratch prover, not the
# subproject's code and not a method. It reads ONE accepted results file given on the command line (the owner's
# own copy; never committed), main numbers only (Oz Lotto's supplementary numbers are ignored), and by default
# leaves the latest ten draws unread (the owner's holdout). Anything it shows from real draws is SUGGESTIVE.
# The same measures are run on invented fair histories of the same length, to show what chance looks like.
#
# Two coordinate rules, run as two separate experiments (illustrative settings, nothing tuned):
# rule "history" (positions from each number's own past; every number has one before the draw):
#   age  = draws since the number last appeared;  wait = the gap between its last two appearances
#   angle = half a turn x min(age, CAP) / CAP;  radius = RING + min(wait, CAP);  a point exists once a number
#   has appeared twice. A draw's seven points are its numbers' positions just before that draw.
# rule "order" (the owner's drawn-order rule; positions exist only for the drawn numbers, from that draw alone):
#   radius = RING + value gap to the next number drawn (the 7th wraps to the 1st)
#   angle  = half a turn x (value gap to the opposite number in the drawn order: 1st-7th, 2nd-6th, 3rd-5th)
#            / (n - 1); the 4th drawn has no partner: its angle is half a turn x (its own value - 1) / (n - 1)
# Maps (as in the four-draw demonstration): one map a number; a flat start worth ALPHA observations; each time
#   a number is drawn, one unit hill (width SIGMA) is added where it sat; each map is normalised to 1.
# Three ways of running the maps:
#   ONCE      flat start; each draw added once, in order (maps at draw t hold draws before t only)
#   RESEEDED  the finished ONCE maps carried back to the first draw as the seed, then every draw added again
#             (so maps at draw t already hold every draw, the target included: in-sample)
#   FADING    as ONCE, but all earlier hill mass is multiplied by FADE before each draw is added
# Run: python -I -B prover_map_evolution.py <results_master.csv> [n_numbers] [invented histories] [holdout] [rule]
import csv
import math
import sys
import time

import numpy as np

K, CAP, RING, SIGMA, ALPHA, LAMBDA, FADE, WARM = 7, 40, 10, 1.5, 1.0, 0.25, 0.98, 40
SEED = 20261218
RULE = 'history'
RAD = G = BASE = CELL = GX = GY = None


def build_grid(rad):
    global RAD, G, BASE, CELL, GX, GY
    RAD = rad
    ix, iy = np.meshgrid(np.arange(-RAD, RAD), np.arange(RAD))
    inside = (ix + 0.5) ** 2 + (iy + 0.5) ** 2 <= RAD * RAD
    CELL = np.full(inside.shape, -1)
    CELL[inside] = np.arange(inside.sum())
    GX, GY = (ix[inside] + 0.5).astype(float), (iy[inside] + 0.5).astype(float)
    G = GX.size
    BASE = 1.0 / G


def positions_order(draws, n):
    """The owner's drawn-order rule: for each draw, {number: (x, y)} for its seven numbers only."""
    out = []
    for d in draws:
        pos = {}
        for p, b in enumerate(d):
            r = RING + abs(b - d[(p + 1) % K])
            gap = (b - 1) if p == K - 1 - p else abs(b - d[K - 1 - p])
            theta = math.pi * gap / (n - 1)
            pos[b] = (r * math.cos(theta), r * math.sin(theta))
        out.append(pos)
    return out


def positions(draws, n):
    """For each draw index t: {number: (x, y)} for every number that has appeared twice before t."""
    if RULE == 'order':
        return positions_order(draws, n)
    seen, out = {j: [] for j in range(1, n + 1)}, []
    for t, d in enumerate(draws):
        pos = {}
        for j, v in seen.items():
            if len(v) >= 2:
                age, wait = min(t - v[-1], CAP), min(v[-1] - v[-2], CAP)
                theta, r = math.pi * age / CAP, RING + wait
                pos[j] = (r * math.cos(theta), r * math.sin(theta))
        out.append(pos)
        for j in d:
            seen[j].append(t)
    return out


def hill(xy):
    k = np.exp(-((GX - xy[0]) ** 2 + (GY - xy[1]) ** 2) / (2 * SIGMA ** 2))
    return k / k.sum()


def cell_of(xy):
    return int(CELL[int(math.floor(xy[1])), int(math.floor(xy[0])) + RAD])


def name_numbers(points, sums, cnt, seen_count, t, n):
    """Seven points -> seven distinct numbers: each map read at each point, times the gentle frequency weight;
    highest remaining score first (the same answer as competitive bumping)."""
    w = (1 - LAMBDA) / n + LAMBDA * (seen_count + 1) / (K * t + n)
    u = np.empty((len(points), n))
    for i, p in enumerate(points):
        g = cell_of(p)
        u[i] = w * (sums[:, g] + ALPHA * BASE) / (cnt + ALPHA)
    u /= u.sum(1, keepdims=True)
    picked, free_rows = {}, set(range(len(points)))
    for flat in np.argsort(-u, axis=None, kind='stable'):
        i, j = divmod(int(flat), n)
        if i in free_rows and j not in picked:
            picked[j] = i
            free_rows.discard(i)
            if not free_rows:
                break
    return {j + 1 for j in picked}


def run(draws, n, detail=False):
    """Returns the three translation scores (mean numbers named correctly a draw, the points being the drawn
    numbers' true positions), and, if detail, the figures on how the maps change."""
    pos = positions(draws, n)
    T = len(draws)
    hills = [{j: hill(pos[t][j]) for j in draws[t] if j in pos[t]} for t in range(T)]
    final, fcnt = np.zeros((n, G)), np.zeros(n)
    for t in range(T):
        for j, h in hills[t].items():
            final[j - 1] += h
            fcnt[j - 1] += 1
    state = {'ONCE': [np.zeros((n, G)), np.zeros(n)], 'RESEEDED': [final.copy(), fcnt.copy()],
             'FADING': [np.zeros((n, G)), np.zeros(n)]}
    seen_count = np.zeros(n)
    score = {k: [] for k in state}
    nearest, change, spread = [], {k: {} for k in ('ONCE', 'FADING')}, {}
    for t in range(T):
        if t >= WARM:
            asked = [j for j in draws[t] if j in pos[t]]
            pts = [pos[t][j] for j in asked]
            for k, (s, c) in state.items():
                score[k].append(len(name_numbers(pts, s, c, seen_count, t, n) & set(asked)) * K / len(asked))
            if detail and RULE == 'history':                      # each number is where it is known to be now
                got = 0
                for j in asked:
                    here = [q for q in pos[t] if pos[t][q] == pos[t][j]]
                    got += 1.0 / len(here)
                nearest.append(got * K / len(asked))
        for k, (s, c) in state.items():
            if k == 'FADING':
                s *= FADE
                c *= FADE
            before = {j: (s[j - 1] + ALPHA * BASE) / (c[j - 1] + ALPHA) for j in hills[t]} if detail else None
            for j, h in hills[t].items():
                s[j - 1] += h
                c[j - 1] += 1
            if detail and k in change and hills[t]:
                change[k][t] = float(np.mean([0.5 * np.abs((s[j - 1] + ALPHA * BASE) / (c[j - 1] + ALPHA)
                                                           - before[j]).sum() for j in hills[t]]))
        for j in draws[t]:
            seen_count[j - 1] += 1
        if detail and t in (45, 90, 135, 180, 225):               # how spread out is a number's map by now?
            s1, c1 = state['ONCE']
            m = (s1 + ALPHA * BASE) / (c1[:, None] + ALPHA)
            area = np.exp(-(m * np.log(m)).sum(1)) / G            # share of the half-disk the map in effect covers
            spread[t] = (float(area.mean()), float((m.max(1) / BASE).mean()))
    means = {k: float(np.mean(v)) for k, v in score.items()}
    if not detail:
        return means
    once, cnt = state['ONCE']
    m_once = (once + ALPHA * BASE) / (cnt[:, None] + ALPHA)
    res, rcnt = state['RESEEDED']
    m_res = (res + ALPHA * BASE) / (rcnt[:, None] + ALPHA)
    info = {'hill_gap': float(np.abs(once / cnt[:, None] - res / rcnt[:, None]).sum(1).max()),
            'map_gap': float((0.5 * np.abs(m_once - m_res).sum(1)).mean()),
            'flat_once': float((ALPHA / (cnt + ALPHA)).mean()), 'flat_res': float((ALPHA / (rcnt + ALPHA)).mean()),
            'change': change, 'nearest': float(np.mean(nearest)) if nearest else None,
            'scored': len(score['ONCE']), 'spread': spread,
            'hills': float(cnt.mean())}
    return means, info


def main():
    start = time.time()
    path = sys.argv[1]
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 47
    worlds = int(sys.argv[3]) if len(sys.argv) > 3 else 200
    holdout = int(sys.argv[4]) if len(sys.argv) > 4 else 10
    global RULE
    RULE = sys.argv[5] if len(sys.argv) > 5 else 'history'
    assert RULE in ('history', 'order')
    build_grid(RING + CAP + 1 if RULE == 'history' else RING + n)
    with open(path, newline='') as handle:
        rows = list(csv.DictReader(handle))
    rows = rows[:len(rows) - holdout]
    draws = [[int(r[f'Drawn_{i}']) for i in range(1, K + 1)] for r in rows]
    print(f'Python {sys.version.split()[0]}, numpy {np.__version__}. Draws read: {rows[0]["Draw_Number"]} to'
          f' {rows[-1]["Draw_Number"]} ({len(draws)}); the latest {holdout} on file left unread. {K} of {n}.')
    if RULE == 'order':
        print('Coordinate rule: ORDER (the drawn-order rule; the published order is taken as the drawn order).')
    print(f'Settings (illustrative): cap {CAP}, ring {RING}, hill width {SIGMA}, flat start worth {ALPHA},'
          f' frequency weight {LAMBDA}, fade {FADE};')
    print(f'grid {G} cells; scoring starts at draw {WARM + 1} on file.')
    real, info = run(draws, n, detail=True)
    print()
    print('1. Does re-seeding change the hills? (real draws)')
    print(f'   hills a number by the end: {info["hills"]:.1f} on average')
    print(f'   largest difference between a number\'s hills, ONCE against RESEEDED: {info["hill_gap"]:.2e}'
          f' (0 = identical shape)')
    print(f'   the flat start\'s share of a map: ONCE {100 * info["flat_once"]:.1f} per cent,'
          f' RESEEDED {100 * info["flat_res"]:.1f} per cent')
    print(f'   difference between the finished maps, ONCE against RESEEDED: {100 * info["map_gap"]:.1f} per cent'
          f' of a map\'s mass, on average')
    print()
    print('2. How much does a number\'s map change when it is drawn? (real draws; share of the map\'s mass moved)')
    for k in ('ONCE', 'FADING'):
        ch = info['change'][k]
        marks = [t for t in (45, 90, 135, 180, 225) if t in ch]
        print(f'   {k:8s} ' + '; '.join(f'draw {t + 1}: {100 * np.mean([ch[q] for q in ch if abs(q - t) <= 5]):.0f}'
                                       for t in marks) + ' per cent')
    print()
    print('5. How spread out is a number\'s map? (real draws, ONCE; averages over the numbers)')
    print('   share of the half-disk a map in effect covers (100 = perfectly flat), and its peak against flat:')
    for t, (area, peak) in sorted(info['spread'].items()):
        print(f'   after draw {t + 1}: covers {100 * area:.0f} per cent; peak {peak:.0f} times the flat level')
    print()
    rng = np.random.default_rng(SEED)
    inv = {k: [] for k in real}
    for _ in range(worlds):
        fake = [[int(x) + 1 for x in rng.choice(n, K, replace=False)] for _ in range(len(draws))]
        if RULE == 'history':
            fake = [sorted(d) for d in fake]
        for k, v in run(fake, n).items():
            inv[k].append(v)
    print(f'3. Can the maps name the numbers at their true positions? Mean numbers right of {K} a draw'
          f' ({info["scored"]} draws scored).')
    print(f'   Any {K} numbers picked without knowledge average {K * K / n:.3f}. Invented: {worlds} fair histories.')
    for k in ('ONCE', 'RESEEDED', 'FADING'):
        a = np.array(inv[k])
        z = (real[k] - a.mean()) / a.std(ddof=1)
        print(f'   {k:8s} real {real[k]:.3f}; invented fair mean {a.mean():.3f}, spread {a.std(ddof=1):.3f};'
              f' real sits {z:+.1f} spreads from the invented mean')
    print('   (RESEEDED maps already hold the draw being named, on real and invented histories alike.)')
    print()
    if RULE == 'history':
        print('4. For comparison: each number is at a position known before the draw. Naming a true point by the')
        print(f'   number that is known to be there gets {info["nearest"]:.2f} of {K} right (shared places split).')
        print()
    else:
        print('4. Not applicable: under this rule a number has no position until its draw has happened.')
        print()
    print(f'Done in {time.time() - start:.0f} s.')


if __name__ == '__main__':
    main()
