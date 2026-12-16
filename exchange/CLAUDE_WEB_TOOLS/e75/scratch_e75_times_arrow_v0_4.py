"""Scratch for the E_75 specification v0.3 (time's arrow: the circulation of appearances between consecutive draws).

v0.3: the third variant, the circulation with the hand-on into the probe draw INCLUDED (the owner's decision,
option (c) of difference 3): section "latest"; and the reviewer's E75-B03: the vortex's evidence and scale are
taken from its guarded flow LESS ITS MEAN (a component snapped to nought can leave the flow not summing to nought).
Everything else is v0.2's.

v0.4: the reviewer's E75-C04: known answer H (two balls taking turns) printed for BOTH circulations at 109, 110
and 111 draws, with the target's forecast (a unique best ball, or every score exactly 0.0). Nothing else changed.

v0.2: the vortex's numerical policy (the weight that rises from the separation cutoff, equal rows, the snap to
nought), the reviewer's counterexamples (E75-B01, E75-B02, C01) and the corrected known answers. The circulation's
calculation is unchanged from v0.1.

INVENTED DRAWS ONLY: no real draw is read, and nothing here is project code or a result of the project.
Barrel sizes are the games' (35 and 7; 20 and 1; 47 and 7); history lengths 452 and 239 are those of the
specification's cost estimates. Numbers are 0 .. n-1 here.

    python scratch_e75_times_arrow_v0_3.py                every section (some minutes)
    python scratch_e75_times_arrow_v0_3.py answers cost   the named sections only
Sections: answers reviewer routes design fair worlds latest cost
"""
import itertools
import math
import sys
import time
from fractions import Fraction

import numpy as np

BARRELS = {'Powerball main': (35, 7, 452), 'Powerball ball': (20, 1, 452), 'Oz Lotto main': (47, 7, 239)}
MINIMUM = 104
SEPARATION = 1e-3       # the vortex's weight is 0 at this relative separation of the first plane and 1 at twice it
SNAP = 1e-12            # a projected component this small beside the whole flow's size is rounding: set to nought


class MethodFailed(Exception):
    pass


# ------------------------------------------------------------------------------------------------ route 1
# Raw pair counts F (whole numbers), the own-trend potential in closed form, flows b = n f.
def flows_by_counts(draws, n, k, latest=False):
    """The flow before draw t+1 for t = 1 .. T (lists of ints), with draw t as the probe.
    latest=False (ARROW_CIRCULATION_V1): from the hand-ons that ended BEFORE draw t.
    latest=True (ARROW_CIRCULATION_LATEST_V1): the hand-on into draw t is counted too."""
    F = [[0] * n for _ in range(n)]
    first = set(draws[0])
    flows = []
    for t, draw in enumerate(draws):                 # t is 0-based: draw number t+1
        if t == 0:
            flows.append([0] * n)
            continue
        if latest:                                   # count the hand-on into the probe first
            for i in draws[t - 1]:
                for j in draw:
                    F[i][j] += 1
                    F[j][i] -= 1
        ended = set(draw) if latest else set(draws[t - 1])       # the last draw the table has counted
        overlap_ended = len(ended & set(draw))
        overlap_first = len(first & set(draw))
        flows.append([n * sum(F[i][j] for i in draw) - k * k * ((j in ended) - (j in first))
                      + k * (overlap_ended - overlap_first) for j in range(n)])
        if not latest:                               # count the hand-on draws[t-1] -> draws[t] afterwards
            for i in draws[t - 1]:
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


def centred_moments(v, next_draw, k):
    """The vortex's addition to its evidence and to its scale at one origin, from the guarded flow v less its mean
    (E75-B03): (sum over the next draw of v_j - m, sum over all j of (v_j - m)^2), m the mean of v."""
    m = float(v.sum()) / len(v)
    return float(v[next_draw].sum()) - k * m, float(((v - m) ** 2).sum())


def weight_of(top, nxt):
    """The vortex's weight: 0 where the first plane is not clear of the second by SEPARATION (relative), rising in a
    straight line to 1 at twice that, and 1 beyond."""
    if top <= 0.0:
        return 0.0
    return min(1.0, max(0.0, ((top - nxt) / top - SEPARATION) / SEPARATION))


def plane_by_eigh(N):
    """Route 1: (Q, weight): an orthonormal basis (n by 2) of the dominant plane of the whole-number table N, from
    the symmetric N N^T, and the weight of that plane."""
    M = N.astype(float)
    values, vectors = np.linalg.eigh(M @ M.T)
    top = math.sqrt(max((values[-1] + values[-2]) / 2, 0.0))
    nxt = math.sqrt(max((values[-3] + values[-4]) / 2, 0.0))
    return vectors[:, -2:], weight_of(top, nxt)


def guard_route1(v, table, flow):
    """Route 1's own writing of the two guards: numbers whose rows of the whole-number table are identical get one
    common value; then any component at rounding size beside the whole flow is set to exactly nought."""
    groups = {}
    for index, row in enumerate(table.tolist()):
        groups.setdefault(tuple(row), []).append(index)
    for members in groups.values():
        if len(members) > 1:
            v[members] = sum(float(v[m]) for m in members) / len(members)
    size = math.sqrt(sum(x * x for x in flow))
    v[np.abs(v) <= SNAP * size] = 0.0
    return v


def vortex_flow_route1(N, flow):
    """Route 1: the vortex's flow at one origin from the whole-number table N = n R and the whole flow (ints)."""
    n = len(flow)
    if not any(flow):
        return np.zeros(n)
    Q, weight = plane_by_eigh(N)
    if weight == 0.0:
        return np.zeros(n)
    return guard_route1(weight * (Q @ (Q.T @ np.array(flow, dtype=float))), N, flow)


def scores_exact(E, W, flow, n, k):
    if W == 0:
        raise MethodFailed('every earlier flow was nought: no strength can be fitted')
    den = k * (n - k) * W
    return [E * n * (n - 1) * v / den for v in flow]


def circulation_route1(draws, n, k, latest=False):
    flows = flows_by_counts(draws, n, k, latest)
    E = W = 0
    for t in range(len(draws) - 1):
        E += sum(flows[t][j] for j in draws[t + 1])
        W += sum(v * v for v in flows[t])
    return scores_exact(E, W, flows[-1], n, k), (E, W, flows[-1])


def vortex_route1(draws, n, k):
    flows = flows_by_counts(draws, n, k)
    F = np.zeros((n, n), dtype=np.int64)             # raw counts of the hand-ons that ended before the probe
    E = W = 0.0
    last = None
    for t in range(len(draws)):
        if t >= 2:
            phi = F.sum(axis=0)
            v = vortex_flow_route1(n * F - phi[None, :] + phi[:, None], flows[t])
        else:
            v = np.zeros(n)
        if t < len(draws) - 1:
            e, w = centred_moments(v, draws[t + 1], k)
            E += e
            W += w
        else:
            last = v
        if t >= 1:
            for i in draws[t - 1]:
                for j in draws[t]:
                    F[i, j] += 1
                    F[j, i] -= 1
    if W == 0.0:
        raise MethodFailed('no earlier origin gave a vortex flow')
    return [E * n * (n - 1) * float(x) / (k * (n - k) * W) for x in last], (E, W, last)


# ------------------------------------------------------------------------------------------------ route 2
# The centred form: C = n^2 R by outer products of u = n x - k; flows a = n b; the energy identity.
def u_of(draw, n, k):
    u = np.full(n, -k, dtype=np.int64)
    u[draw] = n - k
    return u


def circulation_route2(draws, n, k, latest=False):
    T = len(draws)
    us = [u_of(d, n, k) for d in draws]
    C = np.zeros((n, n), dtype=np.int64)
    E = W = 0
    steps = cross = 0
    last = None
    for t in range(T):
        if latest and t >= 1:
            C += np.outer(us[t - 1], us[t]) - np.outer(us[t], us[t - 1])      # the hand-on into the probe is in
        a = [int(v) for v in C[draws[t], :].sum(axis=0)]
        if t < T - 1:
            E += sum(a[j] for j in draws[t + 1])
            W += sum(v * v for v in a)
        else:
            last = a
        if not latest and t >= 1:
            C += np.outer(us[t - 1], us[t]) - np.outer(us[t], us[t - 1])      # ... or counted afterwards
        if t >= 1:
            uu, vv, uv = int(us[t - 1] @ us[t - 1]), int(us[t] @ us[t]), int(us[t - 1] @ us[t])
            steps += 2 * (uu * vv - uv * uv)
            if t >= 2:
                wu, wv = int(us[t - 2] @ us[t - 1]), int(us[t - 2] @ us[t])
                cross += 2 * (wu * uv - wv * uu)      # <B_(t-1), B_t>: they share draw t-1
    energy = sum(int(v) * int(v) for v in C.ravel())
    # the energy identity: with the hand-on into the probe left out there is one more term (adjacent hand-ons)
    wanted = energy - steps if latest else energy - steps - 2 * cross
    if 4 * n * n * E != wanted:
        raise MethodFailed('the energy identity failed: a broken calculation')
    if W == 0:
        raise MethodFailed('every earlier flow was nought (second route)')
    den = k * (n - k) * W
    return [E * n * (n - 1) * v / den for v in last], (E, W, last)


def vortex_flow_route2(C, a):
    """Route 2, written apart: the vortex's flow at one origin from the centred table C = n^2 R (int64) and its
    own flow a (a float array, n times route 1's)."""
    n = len(a)
    size = float(np.sqrt(a @ a))
    if size == 0.0:
        return np.zeros(n)
    U, s, _ = np.linalg.svd(C.astype(float))
    top, nxt = (s[0] + s[1]) / 2, (s[2] + s[3]) / 2
    if top <= 0.0:
        return np.zeros(n)
    separation = (top - nxt) / top
    if separation <= SEPARATION:
        return np.zeros(n)
    weight = 1.0 if separation >= 2 * SEPARATION else (separation - SEPARATION) / SEPARATION
    v = weight * (U[:, :2] @ (U[:, :2].T @ a))
    _, label = np.unique(C, axis=0, return_inverse=True)        # equal rows of the table: one common value
    label = label.ravel()
    for group in range(label.max() + 1):
        members = np.flatnonzero(label == group)
        if len(members) > 1:
            v[members] = v[members].sum() / len(members)
    v[np.abs(v) <= SNAP * size] = 0.0
    return v


def vortex_route2(draws, n, k):
    T = len(draws)
    us = [u_of(d, n, k) for d in draws]
    C = np.zeros((n, n), dtype=np.int64)
    E = W = 0.0
    last = None
    for t in range(T):
        a = C[draws[t], :].sum(axis=0).astype(float)
        v = vortex_flow_route2(C, a) if t >= 2 else np.zeros(n)
        if t < T - 1:
            mean = v.sum() / n                       # route 2's own writing of the centred moments (E75-B03)
            E += float((v[draws[t + 1]] - mean).sum())
            W += float(((v - mean) * (v - mean)).sum())
        else:
            last = v
        if t >= 1:
            C += np.outer(us[t - 1], us[t]) - np.outer(us[t], us[t - 1])
    if W == 0.0:
        raise MethodFailed('no earlier origin gave a vortex flow (second route)')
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
    if which == 'latest':
        include_latest = True
    for t in range(T - 1):
        if include_latest and t >= 1:
            C += np.outer(us[t - 1], us[t]) - np.outer(us[t], us[t - 1])
        a = C[draws[t], :].sum(axis=0).astype(float)
        if which == 'vortex':
            a = vortex_flow_route2(C, a) if t >= 2 else np.zeros(n)
        if scaled and t >= 2:
            a = a / (t - 1)
        if t + 1 >= first and W > 0:
            order = rng.permutation(n)
            key = np.round(E * a, 6)
            ranked = sorted(range(n), key=lambda p: (-key[p], order[p]))
            target = set(draws[t + 1])
            top_hits.append(len(set(ranked[:k]) & target))
            worst_hits.append(len(set(ranked[-k:]) & target))
        if which == 'vortex':
            e, w = centred_moments(a, draws[t + 1], k)
            E += e
            W += w
        else:
            E += float(a[draws[t + 1]].sum())
            W += float(a @ a)
        if not include_latest and t >= 1:
            C += np.outer(us[t - 1], us[t]) - np.outer(us[t], us[t - 1])
    c = k * (n - k) / (n * (n - 1))
    z = E / math.sqrt(c * W) if W > 0 else 0.0
    return np.mean(top_hits), np.mean(worst_hits), z, np.sign(E)


# ------------------------------------------------------------------------------------------------ sections
def table_of(draws_before_probe, n, k):
    """The whole-number table M = n R of the hand-ons among the given draws (route 1's form)."""
    return matrix_by_counts(draws_before_probe, n, k)


def separation_by_eigh(N):
    M = N.astype(float)
    values = np.linalg.eigvalsh(M @ M.T)
    top = math.sqrt(max((values[-1] + values[-2]) / 2, 0.0))
    nxt = math.sqrt(max((values[-3] + values[-4]) / 2, 0.0))
    return (top - nxt) / top


def separation_by_svd(N):
    s = np.linalg.svd(N.astype(float), compute_uv=False)
    top, nxt = (s[0] + s[1]) / 2, (s[2] + s[3]) / 2
    return (top - nxt) / top


def relabelled(draws, p):
    """The same history with number j renamed p[j]."""
    return [sorted(int(p[j]) for j in d) for d in draws]


def run_answers():
    print('KNOWN ANSWERS')
    draws = [[0, 1], [1, 2], [2, 3], [0, 3], [1, 2]]
    flows = flows_by_counts(draws, 5, 2)
    print('  A. five numbers, two a draw, draws', draws)
    for t, b in enumerate(flows, 1):
        print(f'     flow before draw {t + 1} (probe: draw {t}): {b}')
    s1, (E, W, last) = circulation_route1(draws, 5, 2)
    s2, _ = circulation_route2(draws, 5, 2)
    print(f'     E = {E}, W = {W}; scores {s1}; second route equal: {s1 == s2}')
    cyc = [[0, 1], [2, 3], [4, 5]] * 3 + [[0, 1]]
    s1, (E, W, last) = circulation_route1(cyc, 6, 2)
    v1, (Ev, Wv, lastv) = vortex_route1(cyc, 6, 2)
    v2, _ = vortex_route2(cyc, 6, 2)
    sv = np.linalg.svd(table_of(cyc[:-1], 6, 2).astype(float), compute_uv=False)
    print(f'  B. three pairs in turn, ten draws: flow at the target {last}; E = {E}, W = {W}; scores {s1}')
    print(f'     singular values of the table: {np.round(sv, 9).tolist()} (one plane)')
    print(f'     vortex scores, route 1: {v1}')
    print(f'     vortex scores, route 2: {v2}')
    print(f'     exact noughts and exact ties in both routes: '
          f'{all(v[0] == 0.0 and v[1] == 0.0 and v[2] == v[3] and v[4] == v[5] and v[2] == -v[4] for v in (v1, v2))}; '
          f'the routes differ by at most {max(abs(a - b) for a, b in zip(v1, v2)):.1e}')
    balls = [[b] for b in (0, 1, 2, 3, 4, 5, 0, 1)]
    N = table_of(balls[:-1], 20, 1)
    sv = np.linalg.svd(N.astype(float), compute_uv=False)
    c1, _ = circulation_route1(balls, 20, 1)
    v1, (Ev, Wv, _) = vortex_route1(balls, 20, 1)
    v2, (Ev2, Wv2, _) = vortex_route2(balls, 20, 1)
    print(f'  C. one ball a draw, balls 0 1 2 3 4 5 0 and then the probe 1: singular values of the table before the '
          f'probe {np.round(sv[:6], 9).tolist()} (two equal planes); weight by eigh {plane_by_eigh(N)[1]}; vortex scores all '
          f'exactly 0.0: route 1 {all(v == 0.0 for v in v1)}, route 2 {all(v == 0.0 for v in v2)}, with W_v = {Wv:.6g} and '
          f'{Wv2:.6g} (not nought); the circulation\'s scores are not all nought: {any(c1)}')
    rng = np.random.default_rng(7501)
    d = fair(rng, 35, 7, 60)
    print('  D. the draws in reverse order give minus the table:',
          bool((table_of(d, 35, 7) == -table_of(d[::-1], 35, 7)).all()))
    same = [[1, 2, 3, 4, 5, 6, 7]] * 110
    for route in (circulation_route1, circulation_route2, vortex_route1, vortex_route2):
        try:
            route(same, 35, 7)
            print('  E. 110 identical draws: NOT refused by', route.__name__)
        except MethodFailed as error:
            print(f'  E. 110 identical draws: {route.__name__} refuses: {error}')
    # F. the reviewer's orthogonal probe: a strong whirl on balls 0 1 2, a weak one on 3 4 5, the probe ball 3
    balls = [[b] for b in [0] + [1, 2, 0] * 3 + [3] + [4, 5, 3] + [0] + [3]]
    p = [4, 2, 17, 1, 5, 19, 15, 8, 6, 10, 12, 3, 7, 16, 18, 0, 9, 13, 11, 14]
    for name, history in (('as written', balls), ('renamed by the reviewer\'s permutation', relabelled(balls, p))):
        N = table_of(history[:-1], 20, 1)
        b = flows_by_counts(history, 20, 1)[-1]
        Q, weight = plane_by_eigh(N)
        raw = Q @ (Q.T @ np.array(b, dtype=float))
        v1, (E1, W1, _) = vortex_route1(history, 20, 1)
        v2, (E2, W2, _) = vortex_route2(history, 20, 1)
        c1, _ = circulation_route1(history, 20, 1)
        print(f'  F. ({name}) whole flow at the target has {sum(1 for x in b if x)} entries not nought; separation '
              f'{separation_by_svd(N):.4f}; projection before the guards: largest size {np.abs(raw).max():.2e}; vortex scores '
              f'all exactly 0.0: route 1 {all(v == 0.0 for v in v1)}, route 2 {all(v == 0.0 for v in v2)}; W_v = {W1:.6g}, '
              f'{W2:.6g}; circulation scores not all nought: {any(c1)}')
    # G. the reviewer's cutoff: two whirls whose strengths are exactly 1000 to 999, then a probe
    balls = [[b] for b in [0] + [1, 2, 0] * 1000 + [3] + [4, 5, 3] * 999 + [0] + [1]]
    p = [1, 4, 10, 8, 0, 5, 3, 16, 11, 15, 18, 6, 12, 19, 14, 13, 7, 9, 17, 2]
    for name, history in (('as written', balls), ('renamed by the reviewer\'s permutation', relabelled(balls, p))):
        N = table_of(history[:-1], 20, 1)
        e, v = separation_by_eigh(N), separation_by_svd(N)
        f1 = vortex_flow_route1(N, flows_by_counts(history, 20, 1)[-1])
        us = [u_of(d, 20, 1) for d in history]
        C = np.zeros((20, 20), dtype=np.int64)
        for t in range(1, len(history) - 1):
            C += np.outer(us[t - 1], us[t]) - np.outer(us[t], us[t - 1])
        f2 = vortex_flow_route2(C, C[history[-1], :].sum(axis=0).astype(float))
        print(f'  G. ({name}) separation exactly 0.001: by eigh {e!r}, by SVD {v!r}; v0.1\'s rule (clear if above 0.001) '
              f'would say: eigh {"clear" if e > SEPARATION else "not clear"}, SVD {"clear" if v > SEPARATION else "not clear"}; '
              f'v0.2: weights {weight_of(1.0, 1.0 - e):.2e} and {weight_of(1.0, 1.0 - v):.2e}; vortex flow at the target all '
              f'exactly nought: route 1 {not f1.any()}, route 2 {not f2.any()}')
    # the weight between the cutoff and twice it: two whirls of nearly equal strength, then a probe
    for upper, lower in ((2000, 1999), (2000, 1997), (2000, 1995)):
        history = [[b] for b in [0] + [1, 2, 0] * upper + [3] + [4, 5, 3] * lower + [0] + [1]]
        N = table_of(history[:-1], 20, 1)
        f1 = vortex_flow_route1(N, flows_by_counts(history, 20, 1)[-1])
        us = [u_of(d, 20, 1) for d in history]
        C = np.zeros((20, 20), dtype=np.int64)
        for t in range(1, len(history) - 1):
            C += np.outer(us[t - 1], us[t]) - np.outer(us[t], us[t - 1])
        f2 = vortex_flow_route2(C, C[history[-1], :].sum(axis=0).astype(float)) / 20
        differ = float(np.abs(f1 - f2).max() / np.abs(f1).max()) if f1.any() else 0.0
        print(f'  G. whirls {upper} and {lower} strong: separation {separation_by_svd(N):.6f}, weight '
              f'{plane_by_eigh(N)[1]:.6f}; the two routes\' vortex flows differ by {differ:.1e} of the largest')
    # E75-B03: the snap can leave a flow that does not sum to nought; the moments are taken less its mean
    whole = np.array([0.0, -1.0, 4.0, -3.0, 0.0])
    v = 2e-12 * whole
    v[np.abs(v) <= SNAP * math.sqrt(float(whole @ whole))] = 0.0
    total = Fraction(0)
    spread = None
    exact = [Fraction(x) for x in v.tolist()]
    mean = sum(exact) / 5
    for draw in itertools.combinations(range(5), 2):
        total += sum(exact[j] - mean for j in draw)
    e, w = centred_moments(v, [2, 3], 2)
    spread = sum((x - mean) ** 2 for x in exact)
    print(f'  B03. the reviewer\'s partial snap: flow (0,-1,4,-3,0) at weight 2e-12 becomes {v.tolist()}, sum {v.sum():.1e} '
          f'(not nought); less its mean, its sum over all ten fair draws of two is exactly {total}; raw sum of squares '
          f'{float(v @ v):.3e}, centred {float(spread):.3e} (the function gives {w:.3e})')


def evidence_both_forms(draws, n, k):
    """(E, W) of the circulation with the hand-on into the probe left out (as specified) and included, in b units."""
    out = {}
    for include in (False, True):
        us = [u_of(d, n, k) for d in draws]
        C = np.zeros((n, n), dtype=np.int64)
        E = W = 0
        for t in range(len(draws) - 1):
            if include and t >= 1:
                C += np.outer(us[t - 1], us[t]) - np.outer(us[t], us[t - 1])
            a = [int(v) for v in C[draws[t], :].sum(axis=0)]
            assert all(v % n == 0 for v in a)
            E += sum(a[j] for j in draws[t + 1]) // n
            W += sum(v * v for v in a) // (n * n)
            if not include and t >= 1:
                C += np.outer(us[t - 1], us[t]) - np.outer(us[t], us[t - 1])
        out[include] = (E, W)
    return out


def run_reviewer():
    print('THE REVIEWER\'S FINDINGS REPRODUCED (E75-B01, C01)')
    for phase in (0, 1):
        alt = [[(t + phase) % 2] for t in range(110)]
        both = evidence_both_forms(alt, 20, 1)
        print(f'  B01. 110 draws alternating between two balls (starting with ball {phase}): left out E = {both[False][0]:+d}, '
              f'W = {both[False][1]}; included E = {both[True][0]:+d}, W = {both[True][1]}')
    rng = np.random.default_rng(7507)
    for label, (n, k, T) in BARRELS.items():
        draws = fair(rng, n, k, T)
        us = [u_of(d, n, k) for d in draws]
        C = np.zeros((n, n), dtype=np.int64)
        good = 0
        for t in range(1, T):
            out = C[draws[t], :].sum(axis=0)
            C += np.outer(us[t - 1], us[t]) - np.outer(us[t], us[t - 1])
            inn = C[draws[t], :].sum(axis=0)
            overlap = len(set(draws[t]) & set(draws[t - 1]))
            wanted = n * ((n * overlap - k * k) * us[t] - k * (n - k) * us[t - 1])     # n^2 times the b-unit difference
            good += bool((n * (inn - out) == wanted).all())
        print(f'  B01. {label}: included less left out = (n |overlap| - k^2) d_t - k (n-k) d_(t-1) at {good} of {T - 1} origins')
    # a fixed law that is not fair: five balls with chances 1..5 fifteenths; every history enumerated exactly
    chance = [Fraction(i, 15) for i in range(1, 6)]
    mean = {False: Fraction(0), True: Fraction(0)}
    for history in itertools.product(range(5), repeat=4):
        weight = Fraction(1)
        for ball in history:
            weight *= chance[ball]
        both = evidence_both_forms([[b] for b in history], 5, 1)
        for include in mean:
            mean[include] += weight * both[include][0]
    print(f'  B01. independent draws of one ball from five with chances 1/15 .. 5/15, four draws, every history weighed '
          f'exactly: mean E left out = {mean[False]}, included = {mean[True]}')
    history = [[0]] * 108 + [[1], [2]]
    flows = flows_by_counts(history, 20, 1)
    E, W = evidence_both_forms(history, 20, 1)[False]
    print(f'  C01. 108 draws of ball 0, then 1, then 2: E = {E}, W = {W} (refused), yet the flow at the target is not '
          f'nought: {any(flows[-1])}; the draws are not all the same set')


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
    print('DESIGN: the two forms of the circulation (z at the end: an illustrative scale, near 0 with a spread near 1 '
          'on fair histories; not a calibrated statistic)')
    rng = np.random.default_rng(7503)
    n, k, T = 35, 7, 452
    for kind, strength in (('fair', 0.0), ('hot numbers', 0.5), ('repeat two back', 0.3), ('repeat the last draw', 0.3)):
        rows = {False: [], True: []}
        for _ in range(200):
            draws = fair(rng, n, k, T) if kind == 'fair' else planted(rng, n, k, T, kind, strength, rng.permutation(n))[0]
            for include in rows:
                rows[include].append(walk(draws, n, k, rng, 'circulation', include_latest=include)[2])
        print(f'  Powerball main, {kind} (weight e^{strength}): as specified: z mean {np.mean(rows[False]):+.2f} (sd '
              f'{np.std(rows[False]):.2f}); with the hand-on into the probe draw included (the third variant): z mean '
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
    ties = np.random.default_rng(7509)       # the third variant's tie order: its own, so v0.2's rows are unchanged
    plan = {'Powerball main': (('rock-paper-scissors', 0.04), ('rock-paper-scissors', 0.08), ('rock-paper-scissors', 0.12),
                               ('conveyor', 0.25), ('conveyor', 0.5), ('repeat the last draw', 0.3), ('hot numbers', 0.3)),
            'Powerball ball': (('rock-paper-scissors', 0.08), ('rock-paper-scissors', 0.16), ('rock-paper-scissors', 0.24),
                               ('conveyor', 0.7), ('conveyor', 1.4), ('repeat the last draw', 0.7), ('hot numbers', 0.3)),
            'Oz Lotto main': (('rock-paper-scissors', 0.04), ('rock-paper-scissors', 0.08), ('rock-paper-scissors', 0.12),
                              ('conveyor', 0.25), ('conveyor', 0.5), ('repeat the last draw', 0.3), ('hot numbers', 0.3))}
    for label, (n, k, T) in BARRELS.items():
        for kind, strength in plan[label]:
            rows = {'circulation': [], 'vortex': [], 'latest': []}
            moves = []
            for _ in range(40):
                draws, moved = planted(rng, n, k, T, kind, strength, rng.permutation(n))
                moves.append(moved)
                for which in rows:
                    rows[which].append(walk(draws, n, k, ties if which == 'latest' else rng, which))
            text = []
            for which in rows:
                r = np.array(rows[which])
                text.append(f'{which}: top {r[:, 0].mean():.3f}, worst {r[:, 1].mean():.3f}, z {r[:, 2].mean():+.1f}, '
                            f'strength positive in {100 * np.mean(r[:, 3] > 0):.0f}%')
            print(f'  {label}, {kind} {strength}: chances moved {100 * np.mean(moves):.1f}% (chance {k * k / n:.3f}); '
                  + '; '.join(text))


def run_latest():
    print('THE THIRD VARIANT: THE HAND-ON INTO THE PROBE INCLUDED (ARROW_CIRCULATION_LATEST_V1)')
    draws = [[0, 1], [1, 2], [2, 3], [0, 3], [1, 2]]
    flows = flows_by_counts(draws, 5, 2, latest=True)
    print('  J. known answer A\'s draws', draws)
    for t, b in enumerate(flows, 1):
        print(f'     flow before draw {t + 1} (probe: draw {t}, its hand-on counted): {b}')
    s1, (E, W, last) = circulation_route1(draws, 5, 2, latest=True)
    s2, _ = circulation_route2(draws, 5, 2, latest=True)
    print(f'     E = {E}, W = {W}; scores {[str(Fraction(E * 5 * 4 * v, 2 * 3 * W)) for v in last]}; second route equal: '
          f'{s1 == s2}')
    cyc = [[0, 1], [2, 3], [4, 5]] * 3 + [[0, 1]]
    s1, (E, W, last) = circulation_route1(cyc, 6, 2, latest=True)
    print(f'  B. three pairs in turn, ten draws: flow at the target {last}; E = {E}, W = {W}; scores {s1}')
    for length in (109, 110, 111):                  # E75-C04: both circulations, three lengths, both phases
        for phase in (0, 1):
            alt = [[(t + phase) % 2] for t in range(length)]
            said = []
            for latest, name in ((False, 'left out'), (True, 'included')):
                s1, (E, W, last) = circulation_route1(alt, 20, 1, latest=latest)
                s2, _ = circulation_route2(alt, 20, 1, latest=latest)
                top = max(s1)
                if all(v == 0.0 for v in s1):
                    forecast = 'every score exactly 0.0 (neutral)'
                elif s1.count(top) == 1:
                    forecast = f'ball {s1.index(top)} uniquely highest'
                else:
                    forecast = f'{s1.count(top)} balls share the highest score'
                said.append(f'{name}: E {E:+d}, W {W}, {forecast}, routes equal {s1 == s2}')
            print(f'  H. {length} draws alternating (first ball {phase}, last ball {alt[-1][0]}): ' + '; '.join(said))
    history = [[0]] * 108 + [[1], [2]]
    s1, (E, W, last) = circulation_route1(history, 20, 1, latest=True)
    s2, _ = circulation_route2(history, 20, 1, latest=True)
    print(f'  I. 108 draws of ball 0, then 1, then 2: E = {E}, W = {W} (not refused: the hand-on from 0 to 1 is in the '
          f'table when ball 1 is the probe); scores all exactly 0.0: {all(v == 0.0 for v in s1)}; routes equal: {s1 == s2}')
    try:
        circulation_route1([[1, 2, 3, 4, 5, 6, 7]] * 110, 35, 7, latest=True)
        print('  E. 110 identical draws: NOT refused')
    except MethodFailed as error:
        print('  E. 110 identical draws: refused:', error)
    rng = np.random.default_rng(7510)
    for label, (n, k, T) in BARRELS.items():
        exact = 0
        for _ in range(6):
            draws = fair(rng, n, k, int(rng.integers(MINIMUM, T + 1)))
            s1, (E1, W1, f1) = circulation_route1(draws, n, k, latest=True)
            s2, (E2, W2, f2) = circulation_route2(draws, n, k, latest=True)      # also checks its energy identity
            exact += (s1 == s2 and n * E1 == E2 and n * n * W1 == W2 and [n * v for v in f1] == f2)
        print(f'  {label}: scores equal to the last bit, sums and flows equal exactly, and its energy identity (without '
              f'the extra term) held, in {exact} of 6 invented histories')
    print('  Fair draws (200 invented histories a barrel):')
    for label, (n, k, T) in BARRELS.items():
        rows = np.array([walk(fair(rng, n, k, T), n, k, rng, 'latest')[:3] for _ in range(200)])
        se = rows[:, 0].std() / math.sqrt(len(rows))
        print(f'    {label}: top {rows[:, 0].mean():.4f}, worst {rows[:, 1].mean():.4f} (chance {k * k / n:.4f}; standard '
              f'error {se:.4f}); z mean {rows[:, 2].mean():+.2f}, sd {rows[:, 2].std():.2f}')
    print('  A world with no direction, where the two circulations part: repeat two draws back (40 histories a row)')
    for label, (n, k, T) in BARRELS.items():
        strength = 0.7 if k == 1 else 0.3
        rows = {'circulation': [], 'latest': []}
        moves = []
        for _ in range(40):
            draws, moved = planted(rng, n, k, T, 'repeat two back', strength, rng.permutation(n))
            moves.append(moved)
            for which in rows:
                rows[which].append(walk(draws, n, k, rng, which))
        text = []
        for which in rows:
            r = np.array(rows[which])
            text.append(f'{which}: top {r[:, 0].mean():.3f}, worst {r[:, 1].mean():.3f}, z {r[:, 2].mean():+.1f}, strength '
                        f'positive in {100 * np.mean(r[:, 3] > 0):.0f}%')
        print(f'    {label}, weight e^{strength}: chances moved {100 * np.mean(moves):.1f}% (chance {k * k / n:.3f}); '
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
        t0 = time.perf_counter()
        circulation_route1(draws, n, k, latest=True)
        t1 = time.perf_counter()
        circulation_route2(draws, n, k, latest=True)
        t2 = time.perf_counter()
        print(f'  {label}: circulation route 1 {times[0]:.3f} s, route 2 {times[1]:.3f} s; vortex route 1 {times[2]:.2f} s, '
              f'route 2 {times[3]:.2f} s; '
              f'latest route 1 {t1 - t0:.3f} s, route 2 {t2 - t1:.3f} s; {T + 1 - MINIMUM} targets in a first fill')


if __name__ == '__main__':
    sections = {'answers': run_answers, 'reviewer': run_reviewer, 'routes': run_routes, 'design': run_design, 'fair': run_fair,
                'worlds': run_worlds, 'latest': run_latest, 'cost': run_cost}
    for name in (sys.argv[1:] or list(sections)):
        sections[name]()
