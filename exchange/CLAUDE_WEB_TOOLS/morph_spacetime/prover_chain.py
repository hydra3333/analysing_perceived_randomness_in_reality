# Prover: the whole chain on the history-based coordinates. How well do curve-fitted predictions match the
# actual draws? (18 December 2026, at the owner's request during his clarification of the morph idea.)
# A scratch prover, not the subproject's code and not a method. It reads ONE accepted Oz Lotto results file given
# on the command line (the owner's copy; never committed), leaves the latest ten draws unread, and prints
# measures only. Anything from real draws is SUGGESTIVE. The same chain is run on invented fair histories.
#
# The chain, every step from earlier draws only:
#   positions  every number that has appeared twice has a place before each draw (prover_map_evolution.py,
#              rule "history": angle from draws since it last appeared, radius from its previous wait)
#   points     a draw's seven points are its numbers' places just before that draw
#   linking    each draw's points are linked to the previous draw's: A closest pair first (the owner's bumping),
#              B least total squared distance (all 5,040 pairings tried)
#   curves     STAY (the last point), LINE2 (straight line through the last two), LINE4 (least-squares straight
#              line through the last four), each read one draw ahead: the intersection
#   naming     KNOWN: the number whose known place is nearest the intersection (closest first; ties by the maps)
#              MAPS:  the probability maps alone (highest score first, the same answer as bumping)
#   scoring    main numbers matched, and the prize division by the project's rules (supplementaries for the
#              division only). A prediction is scored against its own draw and used for nothing else.
#   maps       flat start; each actual draw added once at its actual places
# Controls: FREQ (the seven most drawn so far), LAST (repeat the last draw).
# Run: python -I -B prover_chain.py <OZLOTTO_results_master.csv> [invented histories] [holdout]
import csv
import itertools
import math
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[2] / 'a_p_r_i_r_DEV' / 'src'))
import numpy as np

import prover_map_evolution as pm
from evaluation import divisions as dv

N, K, SEED = 47, 7, 20261218
PERMS = np.array(list(itertools.permutations(range(K))))
ROWS = np.arange(K)
LINKS, CURVES, NAMERS = ('A', 'B'), ('STAY', 'LINE2', 'LINE4'), ('KNOWN', 'MAPS')
ARMS = [f'{c}/{l}/{m}' for m in NAMERS for c in CURVES for l in LINKS] + ['FREQ', 'LAST']


def sq(a, b):
    return ((a[:, None, :] - b[None, :, :]) ** 2).sum(2)


def link_a(c):
    out, used = np.full(K, -1), set()
    for _, i, j in sorted((c[i, j], i, j) for i in range(K) for j in range(K)):
        if out[i] < 0 and j not in used:
            out[i] = j
            used.add(j)
    return out


def link_b(c):
    return PERMS[int(np.argmin(c[ROWS, PERMS].sum(1)))]


def map_scores(points, sums, cnt, seen, t):
    w = (1 - pm.LAMBDA) / N + pm.LAMBDA * (seen + 1) / (K * t + N)
    u = np.empty((len(points), N))
    for i, (x, y) in enumerate(points):
        ix, iy = int(math.floor(x)) + pm.RAD, int(math.floor(y))
        g = pm.CELL[iy, ix] if 0 <= iy < pm.CELL.shape[0] and 0 <= ix < pm.CELL.shape[1] else -1
        u[i] = w if g < 0 else w * (sums[:, g] + pm.ALPHA * pm.BASE) / (cnt + pm.ALPHA)
    return u / u.sum(1, keepdims=True)


def pick(keys):
    """keys: list of (sort key, point, number); the best remaining pair first; seven distinct numbers."""
    got, free = set(), set(range(K))
    for _, i, j in sorted(keys):
        if i in free and j not in got:
            got.add(j)
            free.discard(i)
            if not free:
                break
    return got


def run(draws, supps, detail=False):
    T = len(draws)
    pos = pm.positions(draws, N)
    start = next(t for t in range(T) if len(pos[t]) == N)        # from here every number has a place
    sums, cnt, seen = np.zeros((N, pm.G)), np.zeros(N), np.zeros(N)
    hist = {l: [] for l in LINKS}                                  # per linking: the paths' points, newest last
    hits = {a: [] for a in ARMS}
    divs = {a: [] for a in ARMS}
    miss = {f'{c}/{l}': [] for c in CURVES for l in LINKS}
    miss['SEVEN PLACES AT RANDOM'] = []
    rng = np.random.default_rng(SEED)
    for t in range(T - 1):
        for j in draws[t]:
            if j in pos[t]:
                sums[j - 1] += pm.hill(pos[t][j])
                cnt[j - 1] += 1
            seen[j - 1] += 1
        if t < start:
            continue
        pts = np.array([pos[t][j] for j in draws[t]])
        for l in LINKS:
            if not hist[l]:
                hist[l].append(pts)
                continue
            prev = hist[l][-1]
            m = (link_a if l == 'A' else link_b)(sq(prev, pts))
            hist[l].append(pts[m])                                 # row k stays path k
            del hist[l][:-4]
        if len(hist['A']) < 4:
            continue
        target, where = set(draws[t + 1]), pos[t + 1]
        nums = sorted(where)
        places = np.array([where[j] for j in nums])
        actual = np.array([where[j] for j in draws[t + 1]])
        tickets = {'FREQ': {int(j) + 1 for j in np.argsort(-seen, kind='stable')[:K]}, 'LAST': set(draws[t])}
        for l in LINKS:
            h = hist[l]
            proj = {'STAY': h[-1], 'LINE2': 2 * h[-1] - h[-2], 'LINE4': h[-1] + 0.5 * h[-2] - 0.5 * h[-4]}
            for c in CURVES:
                q = proj[c]
                u = map_scores(q, sums, cnt, seen, t + 1)
                d = sq(q, places)
                tickets[f'{c}/{l}/KNOWN'] = pick([((round(d[i, a], 9), -u[i, nums[a] - 1], nums[a]), i, nums[a])
                                                  for i in range(K) for a in range(len(nums))])
                tickets[f'{c}/{l}/MAPS'] = pick([((-u[i, j], j + 1), i, j + 1) for i in range(K) for j in range(N)])
                miss[f'{c}/{l}'].append(float(sq(q, actual)[ROWS, PERMS].sum(1).min() / K))
        blind = places[rng.choice(len(nums), K, replace=False)]
        miss['SEVEN PLACES AT RANDOM'].append(float(sq(blind, actual)[ROWS, PERMS].sum(1).min() / K))
        for a in ARMS:
            assert len(tickets[a]) == K
            m_ = len(tickets[a] & target)
            hits[a].append(m_)
            s_ = min(len(tickets[a] & set(supps[t + 1])), dv.SUPP_COUNT, K - m_)
            divs[a].append(dv.division(dv.OZLOTTO, m_, supplementary_matches=s_))
    if not detail:
        return {a: float(np.mean(v)) for a, v in hits.items()}
    return hits, divs, miss, start


def main():
    began = time.time()
    path = sys.argv[1]
    worlds = int(sys.argv[2]) if len(sys.argv) > 2 else 300
    holdout = int(sys.argv[3]) if len(sys.argv) > 3 else 10
    pm.RULE = 'history'
    pm.build_grid(pm.RING + pm.CAP + 1)
    with open(path, newline='') as handle:
        rows = list(csv.DictReader(handle))
    rows = rows[:len(rows) - holdout]
    draws = [[int(r[f'Drawn_{i}']) for i in range(1, K + 1)] for r in rows]
    supps = [[int(r[f'Supp_{i}']) for i in range(1, 4)] for r in rows]
    hits, divs, miss, start = run(draws, supps, detail=True)
    scored = len(hits['LAST'])
    print(f'Python {sys.version.split()[0]}, numpy {np.__version__}. Oz Lotto draws read:'
          f' {rows[0]["Draw_Number"]} to {rows[-1]["Draw_Number"]} ({len(draws)}); the latest {holdout} left unread.')
    print(f'Every number has a place from draw {start + 1} on file; predictions scored: {scored}'
          f' (draws {rows[len(rows) - scored]["Draw_Number"]} to {rows[-1]["Draw_Number"]}).')
    rng = np.random.default_rng([SEED, 7])
    inv = {a: [] for a in ARMS}
    for _ in range(worlds):
        fake = [[int(x) + 1 for x in rng.choice(N, K + 3, replace=False)] for _ in range(len(draws))]
        for a, v in run([f[:K] for f in fake], [f[K:] for f in fake]).items():
            inv[a].append(v)
    print()
    print('1. Do the curves point at the right places? Mean squared miss a point (intersections paired afresh')
    print('   with the actual next points; smaller is better):')
    for k, v in miss.items():
        print(f'   {k:24s} {np.mean(v):7.1f}')
    print()
    print(f'2. Main numbers matched a draw, real draws, beside {worlds} invented fair histories.')
    print(f'   Chance: mean {K * K / N:.3f}; in {scored} draws expect about {scored * 0.0566:.0f} draws with 3 or'
          f' more matched and {scored * 0.0199:.1f} prize draws.')
    print('   arm (curve/linking/naming)   mean  worst best  3+   prizes (division: draws)    invented fair'
          '      real, in')
    print('                                                                                  mean +/- spread'
          '    spreads')
    for a in ARMS:
        h, d = np.array(hits[a]), np.array(divs[a])
        won = ', '.join(f'{k}: {int((d == k).sum())}' for k in range(1, 8) if (d == k).any()) or 'none'
        i_ = np.array(inv[a])
        z = (h.mean() - i_.mean()) / i_.std(ddof=1)
        print(f'   {a:26s} {h.mean():6.3f}  {h.min():3d}  {h.max():3d}  {int((h >= 3).sum()):3d}   {won:26s}'
              f' {i_.mean():6.3f} +/- {i_.std(ddof=1):.3f}   {z:+5.1f}')
    print()
    print('3. How the matches fell, real draws (draws with 0, 1, 2, 3, 4, 5+ matched); chance expects, in'
          f' {scored} draws:')
    exp = [0.2964401, 0.4272224, 0.2197144, 0.0508598, 0.0054984, 0.0002649]
    print('   chance' + ' ' * 21 + '  '.join(f'{scored * e:5.1f}' for e in exp))
    for a in ARMS:
        h = np.array(hits[a])
        print(f'   {a:26s} ' + '  '.join(f'{int((h == k).sum()) if k < 5 else int((h >= 5).sum()):5d}'
                                         for k in range(6)))
    print()
    best = np.array([[(v - np.mean(inv[a])) / np.std(inv[a], ddof=1) for v in inv[a]] for a in ARMS]).max(0)
    print(f'{len(ARMS)} arms were tried. In the invented fair histories the best arm of a history sat'
          f' {np.median(best):+.1f} spreads up')
    print(f'on average (middle value), and at or above +2.5 in {100 * (best >= 2.5).mean():.0f} per cent of'
          f' histories.')
    print(f'Done in {time.time() - began:.0f} s.')


if __name__ == '__main__':
    main()
