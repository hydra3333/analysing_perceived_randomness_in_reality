"""Scratch for the E_75 specification v0.1 (time's arrow: the circulation of appearances between consecutive draws).

INVENTED DRAWS ONLY: no real draw is read, and nothing here is project code or a result of the project.
Barrel sizes are the games' (35 and 7; 20 and 1; 47 and 7); history lengths 452 and 239 are those of the
specification's cost estimates. Numbers are 0 .. n-1 here.

    python scratch_e75_times_arrow.py                every section (some minutes)
    python scratch_e75_times_arrow.py answers cost   the named sections only
Sections: answers routes design fair worlds cost
"""
import math
import sys
import time

import numpy as np

BARRELS = {'Powerball main': (35, 7, 452), 'Powerball ball': (20, 1, 452), 'Oz Lotto main': (47, 7, 239)}
MINIMUM = 104
SEPARATION = 1e-3


class MethodFailed(Exception):
    pass


# ------------------------------------------------------------------------------------------------ route 1
# Raw pair counts F (whole numbers), the own-trend potential in closed form, flows b = n f.
def flows_by_counts(draws, n, k):
    """b_t for t = 1 .. T (list of lists of ints): the flow before draw t+1, from the transitions that ended before
    draw t, with draw t as the probe. Also N_t = n R_(t-1) as float matrices if wanted (generator form below)."""
    F = [[0] * n for _ in range(n)]
    first = set(draws[0])
    flows = []
    for t, draw in enumerate(draws):                 # t is 0-based: draw number t+1
        if t == 0:
            flows.append([0] * n)
            continue
        previous = set(draws[t - 1])                 # F holds the transitions that ended at draws[t-1]
        overlap_previous = len(previous & set(draw))
        overlap_first = len(first & set(draw))
        b = []
        for j in range(n):
            b.append(n * sum(F[i][j] for i in draw) - k * k * ((j in previous) - (j in first))
                     + k * (overlap_previous - overlap_first))
        flows.append(b)
        for i in draws[t - 1]:                       # now count the transition draws[t-1] -> draws[t]
            for j in draw:
                F[i][j] += 1
                F[j][i] -= 1
    return flows


def matrix_by_counts(draws_before_probe, n, k):
    """N = n R from the raw counts of the transitions among the given draws: n F(i,j) - Phi(j) + Phi(i)."""
    F = np.zeros((n, n), dtype=np.int64)
    for a, b in zip(draws_before_probe, draws_before_probe[1:]):
        for i in a:
            for j in b:
                F[i, j] += 1
                F[j, i] -= 1
    phi = F.sum(axis=0)                              # = k (x_last - x_first)
    return n * F - phi[None, :] + phi[:, None]


def plane_by_eigh(N):
    """The dominant plane's projector basis Q (n by 2) from the symmetric matrix N N^T, or None if not separated."""
    M = N.astype(float)
    values, vectors = np.linalg.eigh(M @ M.T)
    top = math.sqrt(max((values[-1] + values[-2]) / 2, 0.0))
    nxt = math.sqrt(max((values[-3] + values[-4]) / 2, 0.0))
    if top <= 0.0 or top - nxt <= SEPARATION * top:
        return None
    return vectors[:, -2:]


def scores_exact(E, W, flow, n, k):
    if W == 0:
        raise MethodFailed('every earlier flow was nought: no strength can be fitted')
    den = k * (n - k) * W
    return [E * n * (n - 1) * v / den for v in flow]


def circulation_route1(draws, n, k):
    flows = flows_by_counts(draws, n, k)
    E = W = 0
    for t in range(len(draws) - 1):
        E += sum(flows[t][j] for j in draws[t + 1])
        W += sum(v * v for v in flows[t])
    return scores_exact(E, W, flows[-1], n, k), (E, W, flows[-1])


def vortex_route1(draws, n, k):
    flows = flows_by_counts(draws, n, k)
    F = np.zeros((n, n), dtype=np.int64)             # raw counts of the transitions that ended before the probe
    E = W = 0.0
    last = None
    for t in range(len(draws)):
        Q = None
        if t >= 2:
            phi = F.sum(axis=0)
            Q = plane_by_eigh(n * F - phi[None, :] + phi[:, None])
        v = np.zeros(n) if Q is None else Q @ (Q.T @ np.array(flows[t], dtype=float))
        if t < len(draws) - 1:
            E += float(v[draws[t + 1]].sum())
            W += float(v @ v)
        else:
            last = v
        if t >= 1:
            for i in draws[t - 1]:
                for j in draws[t]:
                    F[i, j] += 1
                    F[j, i] -= 1
    if W == 0.0:
        raise MethodFailed('no earlier origin with a separated plane and a flow')
    return [E * n * (n - 1) * float(x) / (k * (n - k) * W) for x in last], (E, W, last)


# ------------------------------------------------------------------------------------------------ route 2
# The centred form: C = n^2 R by outer products of u = n x - k; flows a = n b; the energy identity.
def u_of(draw, n, k):
    u = np.full(n, -k, dtype=np.int64)
    u[draw] = n - k
    return u


def circulation_route2(draws, n, k):
    T = len(draws)
    us = [u_of(d, n, k) for d in draws]
    C = np.zeros((n, n), dtype=np.int64)             # the transitions that ended before the probe
    E = W = 0
    steps = cross = 0
    last = None
    for t in range(T):
        a = [int(v) for v in C[draws[t], :].sum(axis=0)]
        if t < T - 1:
            E += sum(a[j] for j in draws[t + 1])
            W += sum(v * v for v in a)
        else:
            last = a
        if t >= 1:
            C += np.outer(us[t - 1], us[t]) - np.outer(us[t], us[t - 1])      # C now holds the transition into t
            uu, vv, uv = int(us[t - 1] @ us[t - 1]), int(us[t] @ us[t]), int(us[t - 1] @ us[t])
            steps += 2 * (uu * vv - uv * uv)
            if t >= 2:
                wu, wv = int(us[t - 2] @ us[t - 1]), int(us[t - 2] @ us[t])
                cross += 2 * (wu * uv - wv * uu)      # <A_(t-1), A_t>: they share draw t-1
    energy = sum(int(v) * int(v) for v in C.ravel())
    if 4 * n * n * E != energy - steps - 2 * cross:
        raise MethodFailed('the energy identity failed: a broken calculation')
    if W == 0:
        raise MethodFailed('every earlier flow was nought (second route)')
    den = k * (n - k) * W
    return [E * n * (n - 1) * v / den for v in last], (E, W, last)


def plane_by_svd(C):
    U, s, _ = np.linalg.svd(C.astype(float))
    top, nxt = (s[0] + s[1]) / 2, (s[2] + s[3]) / 2
    if top <= 0.0 or top - nxt <= SEPARATION * top:
        return None
    return U[:, :2]


def vortex_route2(draws, n, k):
    T = len(draws)
    us = [u_of(d, n, k) for d in draws]
    C = np.zeros((n, n), dtype=np.int64)
    E = W = 0.0
    last = None
    for t in range(T):
        a = C[draws[t], :].sum(axis=0).astype(float)
        Q = plane_by_svd(C) if t >= 2 else None
        v = np.zeros(n) if Q is None else Q @ (Q.T @ a)
        if t < T - 1:
            E += float(v[draws[t + 1]].sum())
            W += float(v @ v)
        else:
            last = v
        if t >= 1:
            C += np.outer(us[t - 1], us[t]) - np.outer(us[t], us[t - 1])
    if W == 0.0:
        raise MethodFailed('no earlier origin with a separated plane and a flow (second route)')
    return [E * n * (n - 1) * float(x) / (k * (n - k) * W) for x in last], (E, W, last)


# ------------------------------------------------------------------------------------------------ helpers
def fair(rng, n, k, T):
    return [sorted(rng.choice(n, size=k, replace=False).tolist()) for _ in range(T)]


def esp_suffix(w, k):
    n = len(w)
    S = np.zeros((n + 1, k + 1))
    S[:, 0] = 1.0
    for i in range(n - 1, -1, -1):
        S[i, 1:] = S[i + 1, 1:] + w[i] * S[i + 1, :-1]
    return S


def law_draw(rng, w, k):
    """One set drawn EXACTLY from P(S) proportional to the product of its members' weights."""
    S = esp_suffix(w, k)
    out, m = [], k
    for i in range(len(w)):
        if m == 0:
            break
        if rng.random() < w[i] * S[i + 1, m - 1] / S[i, m]:
            out.append(i)
            m -= 1
    return out


def law_chances(w, k):
    total = esp_suffix(w, k)[0, k]
    return np.array([w[j] * esp_suffix(np.delete(w, j), k - 1)[0, k - 1] / total for j in range(len(w))])


def planted(rng, n, k, T, kind, strength, relabel):
    """A world whose every draw is drawn exactly from a product-weight law. relabel: a random renaming of the
    numbers, so that nothing depends on label order."""
    draws = [fair(rng, n, k, 1)[0], fair(rng, n, k, 1)[0]]
    group = relabel % 3
    heir = np.empty(n, dtype=int)
    heir[relabel] = np.roll(relabel, -1)             # one cycle through all the numbers: i hands on to heir[i]
    hot = np.zeros(n)
    hot[relabel[:n // 5]] = 1.0
    moved = []
    while len(draws) < T:
        x1 = np.zeros(n)
        x1[draws[-1]] = 1.0
        x2 = np.zeros(n)
        x2[draws[-2]] = 1.0
        if kind == 'rock-paper-scissors':            # three groups; each favoured after the group before it
            counts = np.array([x1[group == g].sum() for g in range(3)])
            f = counts[(group - 1) % 3] - counts[(group + 1) % 3]
        elif kind == 'conveyor':                     # each number hands on to one heir
            f = np.zeros(n)
            f[heir[draws[-1]]] = 1.0
        elif kind == 'repeat the last draw':
            f = x1
        elif kind == 'repeat two back':
            f = x2
        elif kind == 'hot numbers':
            f = hot
        w = np.exp(strength * f)
        if len(draws) % 25 == 0 and len(draws) >= MINIMUM:
            moved.append(np.std(law_chances(w, k) / (k / n) - 1))
        draws.append(law_draw(rng, w, k))
    return draws, float(np.mean(moved))


def walk(draws, n, k, rng, which, include_latest=False, scaled=False, first=MINIMUM):
    """A walk-forward carried draw to draw (the centred form). which: 'circulation' or 'vortex'.
    include_latest: the turn 1 form (the matrix holds the transition INTO the probe draw as well): for the design
    comparison only. scaled: the flow divided by the number of transitions held: for the design comparison only.
    Returns (hits of the top list, of the worst list, z at the end, sign of E). Lists: the best and worst k (one in a
    one-ball barrel), ties broken fairly at random."""
    T = len(draws)
    us = [u_of(d, n, k) for d in draws]
    C = np.zeros((n, n), dtype=np.int64)
    E = W = 0.0
    top_hits, worst_hits = [], []
    for t in range(T - 1):
        if include_latest and t >= 1:
            C += np.outer(us[t - 1], us[t]) - np.outer(us[t], us[t - 1])
        a = C[draws[t], :].sum(axis=0).astype(float)
        if which == 'vortex':
            Q = plane_by_svd(C) if t >= 2 else None
            a = np.zeros(n) if Q is None else Q @ (Q.T @ a)
        if scaled and t >= 2:
            a = a / (t - 1)
        if t + 1 >= first and W > 0:
            order = rng.permutation(n)
            key = np.round(E * a, 6)
            ranked = sorted(range(n), key=lambda p: (-key[p], order[p]))
            target = set(draws[t + 1])
            top_hits.append(len(set(ranked[:k]) & target))
            worst_hits.append(len(set(ranked[-k:]) & target))
        E += float(a[draws[t + 1]].sum())
        W += float(a @ a)
        if not include_latest and t >= 1:
            C += np.outer(us[t - 1], us[t]) - np.outer(us[t], us[t - 1])
    c = k * (n - k) / (n * (n - 1))
    z = E / math.sqrt(c * W) if W > 0 else 0.0
    return np.mean(top_hits), np.mean(worst_hits), z, np.sign(E)


# ------------------------------------------------------------------------------------------------ sections
def run_answers():
    print('KNOWN ANSWERS')
    draws = [[0, 1], [1, 2], [2, 3], [0, 3], [1, 2]]
    flows = flows_by_counts(draws, 5, 2)
    print('  A. ring-free toy, 5 numbers, two a draw, draws', draws)
    for t, b in enumerate(flows, 1):
        print(f'     flow before draw {t + 1} (probe: draw {t}): {b}')
    s1, (E, W, last) = circulation_route1(draws, 5, 2)
    s2, _ = circulation_route2(draws, 5, 2)
    print(f'     E = {E}, W = {W}; scores {s1}; second route equal: {s1 == s2}')
    # B. rock-paper-scissors played exactly: three pairs in turn; six numbers, two a draw
    cyc = [[0, 1], [2, 3], [4, 5]] * 3 + [[0, 1]]
    s1, (E, W, last) = circulation_route1(cyc, 6, 2)
    v1, (Ev, Wv, lastv) = vortex_route1(cyc, 6, 2)
    v2, _ = vortex_route2(cyc, 6, 2)
    N = matrix_by_counts(cyc[:-1], 6, 2)
    sv = np.linalg.svd(N.astype(float), compute_uv=False)
    print(f'  B. three pairs in turn, ten draws: flow at the target {last}; E = {E}, W = {W}; scores '
          f'{[round(v, 12) for v in s1]}')
    print(f'     singular values of the matrix: {np.round(sv, 9).tolist()} (one plane); vortex scores equal the '
          f'circulation\'s within {max(abs(a - b) for a, b in zip(s1, v1)):.1e}; vortex routes within '
          f'{max(abs(a - b) for a, b in zip(v1, v2)):.1e}')
    # C. the ball barrel: six different balls and back to the first: two planes of equal strength
    balls = [[b] for b in (0, 1, 2, 3, 4, 5, 0)]
    N = matrix_by_counts(balls, 20, 1)
    sv = np.linalg.svd(N.astype(float), compute_uv=False)
    print(f'  C. one ball a draw, balls 0 1 2 3 4 5 0: singular values {np.round(sv[:6], 9).tolist()}: the first two '
          f'planes are equal; plane by eigh: {plane_by_eigh(N)}, by SVD: {plane_by_svd(N)} (None = not separated)')
    # D. reversal: the same draws backwards give the opposite matrix
    rng = np.random.default_rng(7501)
    d = fair(rng, 35, 7, 60)
    print('  D. the draws in reverse order give minus the matrix:',
          bool((matrix_by_counts(d, 35, 7) == -matrix_by_counts(d[::-1], 35, 7)).all()))
    same = [[1, 2, 3, 4, 5, 6, 7]] * 110
    for route in (circulation_route1, circulation_route2, vortex_route1, vortex_route2):
        try:
            route(same, 35, 7)
            print('  E. 110 identical draws: NOT refused by', route.__name__)
        except MethodFailed as error:
            print(f'  E. 110 identical draws: {route.__name__} refuses: {error}')


def run_routes():
    print('THE TWO ROUTES')
    rng = np.random.default_rng(7502)
    for label, (n, k, T) in BARRELS.items():
        exact = 0
        worst = 0.0
        runs = 6
        for _ in range(runs):
            draws = fair(rng, n, k, int(rng.integers(MINIMUM, T + 1)))
            s1, (E1, W1, f1) = circulation_route1(draws, n, k)
            s2, (E2, W2, f2) = circulation_route2(draws, n, k)       # also checks the energy identity
            exact += (s1 == s2 and n * E1 == E2 and n * n * W1 == W2 and [n * v for v in f1] == f2)
            v1, _ = vortex_route1(draws, n, k)
            v2, _ = vortex_route2(draws, n, k)
            scale = max(abs(x) for x in v2)
            worst = max(worst, max(abs(a - b) for a, b in zip(v1, v2)) / scale)
        print(f'  {label}: circulation: scores equal to the last bit, sums and flows equal exactly, and the energy '
              f'identity held, in {exact} of {runs} invented histories; vortex: the two routes\' scores differ by at most '
              f'{worst:.1e} of the largest score')
    # the plane's smallest relative separation met on fair histories
    for label, (n, k, T) in BARRELS.items():
        gaps = []
        for _ in range(4):
            draws = fair(rng, n, k, T)
            us = [u_of(d, n, k) for d in draws]
            C = np.zeros((n, n), dtype=np.int64)
            for t in range(1, T):
                C += np.outer(us[t - 1], us[t]) - np.outer(us[t], us[t - 1])
                if t >= 3:
                    s = np.linalg.svd(C.astype(float), compute_uv=False)
                    gaps.append((s[0] - s[2]) / s[0])
        gaps = np.array(gaps)
        print(f'  {label}: relative separation of the first plane from the second over {len(gaps)} origins: least '
              f'{gaps.min():.1e}, median {np.median(gaps):.2f}; origins at or under {SEPARATION}: {int((gaps <= SEPARATION).sum())}')


def run_design():
    print('DESIGN: why the last transition is left out of the matrix (z at the end; fair gives mean 0, sd 1)')
    rng = np.random.default_rng(7503)
    n, k, T = 35, 7, 452
    for kind, strength in (('fair', 0.0), ('hot numbers', 0.5), ('repeat two back', 0.3), ('repeat the last draw', 0.3)):
        rows = {False: [], True: []}
        for _ in range(200):
            draws = fair(rng, n, k, T) if kind == 'fair' else planted(rng, n, k, T, kind, strength, rng.permutation(n))[0]
            for include in rows:
                rows[include].append(walk(draws, n, k, rng, 'circulation', include_latest=include)[2])
        print(f'  Powerball main, {kind} (weight e^{strength}): as specified: z mean {np.mean(rows[False]):+.2f} (sd '
              f'{np.std(rows[False]):.2f}); with the transition into the probe draw included (turn 1\'s form): z mean '
              f'{np.mean(rows[True]):+.2f} (sd {np.std(rows[True]):.2f})')
    print('DESIGN: the sum of the transitions against their average (rock-paper-scissors world, strength 0.10)')
    rows = {False: [], True: []}
    for _ in range(40):
        draws = planted(rng, n, k, T, 'rock-paper-scissors', 0.10, rng.permutation(n))[0]
        for scaled in rows:
            rows[scaled].append(walk(draws, n, k, rng, 'circulation', scaled=scaled)[:3])
    for scaled, name in ((False, 'the sum (as specified)'), (True, 'the average')):
        r = np.array(rows[scaled])
        print(f'  {name}: top {r[:, 0].mean():.3f}, worst {r[:, 1].mean():.3f}, z {r[:, 2].mean():+.2f}')


def run_fair():
    print('FAIR DRAWS (hits of the top and worst lists; the evidence z at the end)')
    rng = np.random.default_rng(7504)
    for label, (n, k, T) in BARRELS.items():
        for which in ('circulation', 'vortex'):
            rows = np.array([walk(fair(rng, n, k, T), n, k, rng, which)[:3] for _ in range(200)])
            se = rows[:, 0].std() / math.sqrt(len(rows))
            print(f'  {label}, {which}: top {rows[:, 0].mean():.4f}, worst {rows[:, 1].mean():.4f} (chance {k * k / n:.4f}; '
                  f'standard error {se:.4f}); z mean {rows[:, 2].mean():+.2f}, sd {rows[:, 2].std():.2f}')


def run_worlds():
    print('INVENTED WORLDS (every draw drawn exactly from a product-weight law; they inform and never gate)')
    rng = np.random.default_rng(7505)
    plan = {'Powerball main': (('rock-paper-scissors', 0.04), ('rock-paper-scissors', 0.08), ('rock-paper-scissors', 0.12),
                               ('conveyor', 0.25), ('conveyor', 0.5), ('repeat the last draw', 0.3), ('hot numbers', 0.3)),
            'Powerball ball': (('rock-paper-scissors', 0.08), ('rock-paper-scissors', 0.16), ('rock-paper-scissors', 0.24),
                               ('conveyor', 0.7), ('conveyor', 1.4), ('repeat the last draw', 0.7), ('hot numbers', 0.3)),
            'Oz Lotto main': (('rock-paper-scissors', 0.04), ('rock-paper-scissors', 0.08), ('rock-paper-scissors', 0.12),
                              ('conveyor', 0.25), ('conveyor', 0.5), ('repeat the last draw', 0.3), ('hot numbers', 0.3))}
    for label, (n, k, T) in BARRELS.items():
        for kind, strength in plan[label]:
            rows = {'circulation': [], 'vortex': []}
            moves = []
            for _ in range(40):
                draws, moved = planted(rng, n, k, T, kind, strength, rng.permutation(n))
                moves.append(moved)
                for which in rows:
                    rows[which].append(walk(draws, n, k, rng, which))
            text = []
            for which in rows:
                r = np.array(rows[which])
                text.append(f'{which}: top {r[:, 0].mean():.3f}, worst {r[:, 1].mean():.3f}, z {r[:, 2].mean():+.1f}, '
                            f'strength positive in {100 * np.mean(r[:, 3] > 0):.0f}%')
            print(f'  {label}, {kind} {strength}: chances moved {100 * np.mean(moves):.1f}% (chance {k * k / n:.3f}); '
                  + '; '.join(text))


def run_cost():
    print('COST (this workspace; one forecast of one barrel at full length)')
    rng = np.random.default_rng(7506)
    for label, (n, k, T) in BARRELS.items():
        draws = fair(rng, n, k, T)
        times = []
        for route in (circulation_route1, circulation_route2, vortex_route1, vortex_route2):
            t0 = time.perf_counter()
            route(draws, n, k)
            times.append(time.perf_counter() - t0)
        print(f'  {label}: circulation route 1 {times[0]:.3f} s, route 2 {times[1]:.3f} s; vortex route 1 {times[2]:.2f} s, '
              f'route 2 {times[3]:.2f} s; {T + 1 - MINIMUM} targets in a first fill')


if __name__ == '__main__':
    sections = {'answers': run_answers, 'routes': run_routes, 'design': run_design, 'fair': run_fair,
                'worlds': run_worlds, 'cost': run_cost}
    for name in (sys.argv[1:] or list(sections)):
        sections[name]()
