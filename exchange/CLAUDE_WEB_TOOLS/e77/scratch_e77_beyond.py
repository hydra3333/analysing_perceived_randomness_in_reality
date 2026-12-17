"""Scratch for the E_77 comparison question: a fourth variant, "Mobius 52 beyond the control".

INVENTED DRAWS ONLY: no real draw is read; nothing here is project code or a result of the project.
Run from this folder (it imports scratch_e77_mobius.py):  python scratch_e77_beyond.py

The candidate. At every origin both feature pairs are formed: f_M (Mobius 52) and f_L (the linear control 52). Over
the earlier origins: G_M, G_L and the blocks V_MM, V_ML, V_LL of the joint 4 by 4 V. Then
    B = V_ML V_LL^-1                      (how much of each Mobius readout the control's two readouts carry)
    G_b = G_M - B G_L                     V_b = V_MM - B V_LM            (the Schur complement)
    beta_b = V_b^-1 G_b                   score(j) = beta_b . (f_M(j) - B f_L(j))   at the target
Q_b = G_b' V_b^-1 G_b is the score test for adding the Mobius readouts to the control: Q(joint) - Q(control).
"""
import math

import numpy as np

from scratch_e77_mobius import BARRELS, fair, features, planted, setting, usable


def blocks(draws, n, k):
    """Cumulative G and V of the joint four features (Mobius 52's two, then the control's two), and the tables."""
    FM, X = features(draws, n, k, 'M', setting(n, k, 'M', 52))
    FL, _ = features(draws, n, k, 'L', setting(n, k, 'L', 52))
    F = np.concatenate([FM, FL], axis=2)                      # (T + 1, n, 4)
    T = len(draws)
    c = k * (n - k) / (n * (n - 1))
    gains = np.einsum('tj,tja->ta', X, F[:T])
    outer = c * np.einsum('tja,tjb->tab', F[:T], F[:T])
    G = np.concatenate([np.zeros((1, 4)), np.cumsum(gains, axis=0)])
    V = np.concatenate([np.zeros((1, 4, 4)), np.cumsum(outer, axis=0)])
    return F, X, G, V


def fits(G, V):
    """(beta and features' map) for Mobius 52 alone, the control alone, and Mobius 52 beyond the control."""
    VMM, VML, VLL = V[:2, :2], V[:2, 2:], V[2:, 2:]
    out = {}
    for name, g, v, pick in (('Mobius 52', G[:2], VMM, slice(0, 2)), ('linear 52', G[2:], VLL, slice(2, 4))):
        if usable(np.trace(v), np.linalg.det(v)):
            out[name] = (np.linalg.solve(v, g), pick, None, float(g @ np.linalg.solve(v, g)))
    if 'linear 52' in out:
        B = VML @ np.linalg.inv(VLL)
        gb = G[:2] - B @ G[2:]
        vb = VMM - B @ VML.T
        if usable(np.trace(vb), np.linalg.det(vb)):
            out['beyond'] = (np.linalg.solve(vb, gb), None, B, float(gb @ np.linalg.solve(vb, gb)))
    return out


def walk(draws, n, k, rng, first=104):
    F, X, G, V = blocks(draws, n, k)
    T = len(draws)
    hits = {name: 0.0 for name in ('Mobius 52', 'linear 52', 'beyond')}
    scored = 0
    for t in range(first, T):
        f = fits(G[t], V[t])
        if len(f) < 3:
            continue
        scored += 1
        for name, (beta, pick, B, _) in f.items():
            feats = F[t][:, pick] if B is None else F[t][:, :2] - F[t][:, 2:] @ B.T
            order = np.lexsort((rng.random(n), -(feats @ beta)))
            hits[name] += X[t][order[:k]].sum()
    end = fits(G[T], V[T])
    return {name: (hits[name] / max(scored, 1), end[name][3]) for name in hits}


def main():
    rng = np.random.default_rng(1261)
    print('FAIR DRAWS, each barrel (200 histories): Q at the end, mean (chi-square on 2: mean 2), share above 5.99;')
    print('the top list\'s hits a draw against chance')
    for bname, (n, k, T) in BARRELS.items():
        res = [walk(fair(rng, n, k, T), n, k, rng) for _ in range(200)]
        cells = []
        for name in ('Mobius 52', 'linear 52', 'beyond'):
            q = np.array([r[name][1] for r in res])
            h = np.array([r[name][0] for r in res])
            cells.append('%s: Q %.2f, %.3f above, top %.3f +/- %.3f' % (name, q.mean(), (q > 5.99).mean(), h.mean(),
                                                                        h.std() / math.sqrt(len(h))))
        print('  %-8s chance %.3f   %s' % (bname, k * k / n, ';  '.join(cells)))
    n, k, T = BARRELS['Oz main']
    again = np.random.default_rng(1262)
    res = [walk(fair(again, n, k, T), n, k, again) for _ in range(600)]
    h = np.array([r['beyond'][0] for r in res])
    q = np.array([r['beyond'][1] for r in res])
    print('  Oz main  a second, larger sample (600 histories, another seed), beyond: Q %.2f, %.3f above, top %.3f '
          '+/- %.3f (chance %.3f)' % (q.mean(), (q > 5.99).mean(), h.mean(), h.std() / math.sqrt(len(h)), k * k / n))
    print()
    print('PLANTED WORLDS (Powerball main sizes, 452 draws, 40 histories a world; every draw exactly from a')
    print('product-weight law of one fixed strength; Q at the end, mean; in brackets the top list\'s hits,')
    print('chance 1.400)')
    n, k, T = BARRELS['PB main']
    worlds = (('fair', 0.0), ('repeat the last draw', 0.4), ('avoid the last draw', 0.4), ('own linear 52', 0.04),
              ('own linear 52', 0.08), ('own Mobius 52', 0.18), ('own Mobius 26', 0.18))
    print('  %-26s %-20s %-20s %-20s'
          % ('world (strength)', 'Mobius 52', 'linear 52', 'Mobius 52 beyond the control'))
    for world, strength in worlds:
        res = [walk(planted(rng, n, k, T, world, strength), n, k, rng) for _ in range(40)]
        print('  %-26s %s' % ('%s (%.2f)' % (world, strength), '   '.join(
            '%7.1f (%.3f)   ' % (np.mean([r[name][1] for r in res]), np.mean([r[name][0] for r in res]))
            for name in ('Mobius 52', 'linear 52', 'beyond'))))
    print()
    print('THE IDENTITY Q(beyond) = Q(joint four features) - Q(control), on one fair history of each barrel')
    for bname, (n, k, T) in BARRELS.items():
        F, X, G, V = blocks(fair(rng, n, k, T), n, k)
        f = fits(G[T], V[T])
        joint = float(G[T] @ np.linalg.solve(V[T], G[T]))
        print('  %-8s Q(beyond) %.12f;  Q(joint) - Q(control) %.12f'
              % (bname, f['beyond'][3], joint - f['linear 52'][3]))


if __name__ == '__main__':
    main()
