"""Scratch for the E_74 specification v0.1 (avalanche susceptibility: a dissipative sandpile on the ring of labels).

INVENTED DRAWS ONLY: no real draw is read, and nothing here is project code or a result of the project.
Barrel sizes are the games' (35 and 7; 20 and 1; 47 and 7); history lengths 452 and 239 are those of the
specification's cost estimates.

    python scratch_e74_avalanche_susceptibility.py              every section (some minutes)
    python scratch_e74_avalanche_susceptibility.py answers cost the named sections only
Sections: answers routes symmetry fair worlds reference cost
"""
import itertools
import math
import sys
import time
from fractions import Fraction

import numpy as np

BARRELS = {'Powerball main': (35, 7, 452), 'Powerball ball': (20, 1, 452), 'Oz Lotto main': (47, 7, 239)}
MINIMUM = 104


class MethodFailed(Exception):
    pass


# ------------------------------------------------------------------------------------------------ route 1
def relax_stack(h):
    """Stabilise in place, one unstable site at a time (a stack). Returns the number of topplings."""
    n = len(h)
    count = 0
    stack = [i for i in range(n) if h[i] >= 3]
    while stack:
        i = stack.pop()
        while h[i] >= 3:
            h[i] -= 3
            count += 1
            for j in ((i - 1) % n, (i + 1) % n):
                h[j] += 1
                if h[j] >= 3:
                    stack.append(j)
    return count


def probes_closed(h):
    """The probe of every site without any toppling: the length of the unbroken run of full sites that holds it."""
    n = len(h)
    full = [v == 2 for v in h]
    if all(full):
        return [n] * n
    out = [0] * n
    start = next(i for i in range(n) if not full[i])            # begin just after a site that is not full
    i = 0
    while i < n:
        p = (start + 1 + i) % n
        if not full[p]:
            i += 1
            continue
        length = 0
        while full[(p + length) % n]:
            length += 1
        value = n if (length == n - 1 and h[start] == 1) else length
        for m in range(length):
            out[(p + m) % n] = value
        i += length
    return out


def evidence_route1(draws, n, k):
    """Heights, and the whole-number sums E and W, over every earlier draw. Returns (E, W, heights at the target)."""
    h = [0] * n
    E = W = 0
    for draw in draws:
        a = probes_closed(h)
        A = sum(a)
        E += n * sum(a[p] for p in draw) - k * A
        W += n * sum(v * v for v in a) - A * A
        for p in draw:                                           # one grain at a time, each relaxed at once
            h[p] += 1
            relax_stack(h)
    return E, W, h


def scores_of(E, W, a, n, k):
    if W <= 0:
        raise MethodFailed('no earlier draw at which the probes differed')
    A = sum(a)
    den = k * (n - k) * W
    return [E * (n - 1) * (n * v - A) / den for v in a]         # whole number / whole number: correctly rounded


def route1(draws, n, k):
    E, W, h = evidence_route1(draws, n, k)
    return scores_of(E, W, probes_closed(h), n, k), (E, W, h)


# ------------------------------------------------------------------------------------------------ route 2
def relax_sweeps(h):
    """Stabilise a copy by parallel sweeps: every unstable site topples once a sweep. Returns (heights, topplings)."""
    h = list(h)
    n = len(h)
    count = 0
    while True:
        unstable = [i for i in range(n) if h[i] >= 3]
        if not unstable:
            return h, count
        for i in unstable:
            h[i] -= 3
        for i in unstable:
            h[i - 1] += 1
            h[(i + 1) % n] += 1
        count += len(unstable)


def probes_toppled(h):
    out = []
    for j in range(len(h)):
        g = list(h)
        g[j] += 1
        out.append(relax_sweeps(g)[1])
    return out


def route2(draws, n, k):
    """The definition, written apart: whole draws at once, parallel sweeps, probes by real toppling, fractions."""
    h = [0] * n
    counts = [0] * n
    top = Fraction(0)
    bottom = Fraction(0)
    for draw in draws:
        a = probes_toppled(h)
        mean = Fraction(sum(a), n)
        top += sum(a[p] - mean for p in draw)
        bottom += sum((v - mean) ** 2 for v in a)
        g = list(h)
        for p in draw:                                           # the whole draw at once
            g[p] += 1
            counts[p] += 1
        h, _ = relax_sweeps(g)
    batch, _ = relax_sweeps(counts)                              # the lifetime counts stabilised in one piece
    if batch != h:
        raise MethodFailed('the lifetime counts do not stabilise to the carried heights')
    if bottom <= 0:
        raise MethodFailed('no earlier draw at which the probes differed')
    kappa = top / (Fraction(k * (n - k), n * (n - 1)) * bottom)
    a = probes_toppled(h)
    mean = Fraction(sum(a), n)
    return [float(kappa * (v - mean)) for v in a], (top, bottom, h)


# ------------------------------------------------------------------------------------------------ helpers
def fair(rng, n, k, T):
    return [sorted(rng.choice(n, size=k, replace=False).tolist()) for _ in range(T)]


def esp_suffix(w, k):
    """S[i][m] = the elementary symmetric polynomial of degree m of w[i:]."""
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
    """Every number's exact chance of being in the set, under the product-weight law."""
    n = len(w)
    total = esp_suffix(w, k)[0, k]
    out = np.zeros(n)
    for j in range(n):
        out[j] = w[j] * esp_suffix(np.delete(w, j), k - 1)[0, k - 1] / total
    return out


def walk(draws, n, k, rng, first=MINIMUM):
    """A walk-forward of route 1's quantities, carried draw to draw. Returns (hits of the top list, of the worst
    list, z at the end, E at the end). Lists are the best and worst k (one for a one-ball barrel), exact ties broken
    fairly at random."""
    size = k
    h = [0] * n
    E = W = 0
    top_hits, worst_hits = [], []
    for t, draw in enumerate(draws):
        a = probes_closed(h)
        A = sum(a)
        if t >= first and W > 0:
            order = rng.permutation(n)
            key = [E * (n * a[p] - A) for p in range(n)]       # the score's sign and order, in whole numbers
            ranked = sorted(range(n), key=lambda p: (-key[p], order[p]))
            top_hits.append(len(set(ranked[:size]) & set(draw)))
            worst_hits.append(len(set(ranked[-size:]) & set(draw)))
        E += n * sum(a[p] for p in draw) - k * A
        W += n * sum(v * v for v in a) - A * A
        for p in draw:
            h[p] += 1
        relax_stack(h)
    c = k * (n - k) / (n * (n - 1))
    z = (E / n) / math.sqrt(c * W / n) if W > 0 else 0.0
    return np.mean(top_hits), np.mean(worst_hits), z, E


# ------------------------------------------------------------------------------------------------ sections
def run_answers():
    print('KNOWN ANSWERS')
    print('  A. the reviewer\'s fixture, heights (2,2,0,2,0): probes closed', probes_closed([2, 2, 0, 2, 0]), 'toppled',
          probes_toppled([2, 2, 0, 2, 0]), '(wanted 2 2 0 1 0)')
    print('  B. the exception, heights (2,2,2,2,1):', probes_closed([2, 2, 2, 2, 1]), probes_toppled([2, 2, 2, 2, 1]),
          '(wanted 5 5 5 5 0); and (2,2,2,2,0):', probes_closed([2, 2, 2, 2, 0]), probes_toppled([2, 2, 2, 2, 0]),
          '(wanted 4 4 4 4 0)')
    print('  C. every site full, heights (2,2,2):', probes_closed([2, 2, 2]), probes_toppled([2, 2, 2]), '(wanted 3 3 3)')
    bad = total = 0
    for n in range(3, 10):
        for h in itertools.product(range(3), repeat=n):
            total += n
            bad += sum(x != y for x, y in zip(probes_closed(list(h)), probes_toppled(list(h))))
    print(f'  D. closed form against toppling, every stable state of rings of 3 to 9 sites: {total - bad} of {total} probes')
    draws = [[0, 1], [0, 1], [1, 3], [2, 3]]
    h = [0] * 5
    for d in draws:
        print('     heights', h, 'probes', probes_closed(h), 'then the draw', d)
        for p in d:
            h[p] += 1
        relax_stack(h)
    s1, (E, W, h1) = route1(draws, 5, 2)
    s2, (top, bottom, h2) = route2(draws, 5, 2)
    print(f'  E. ring of 5, two a draw, four draws: heights at the target {h1}, E = {E}, W = {W}; scores',
          [str(Fraction(E * 4 * (5 * v - sum(probes_closed(h1))), 2 * 3 * W)) for v in probes_closed(h1)],
          '(wanted -2/9 -2/9 1/3 1/3 -2/9); route 2 equal:', s1 == s2 and h1 == h2)
    deposits = [0, 1, 0, 2, 3, 4, 4, 2, 1, 1, 3]
    forward = [0] * 5
    for p in deposits:
        forward[p] += 1
        relax_stack(forward)
    backward = [0] * 5
    for p in reversed(deposits):
        backward[p] += 1
        relax_stack(backward)
    counts = [deposits.count(p) for p in range(5)]
    print('  F. the reviewer\'s order fixture: forward', forward, 'reversed', backward, 'the counts at once',
          relax_sweeps(counts)[0], '(wanted 1 2 1 1 1)')
    disjoint = [list(range(7 * i, 7 * i + 7)) for i in range(5)]
    try:
        route1(disjoint, 35, 7)
        print('  G. five draws that share no number: NOT refused')
    except MethodFailed as error:
        print('  G. five draws that share no number (every height 1, every probe 0): refused:', error)
    rng = np.random.default_rng(7401)
    first = []
    for n, k, _ in BARRELS.values():
        worst = 0
        for _ in range(2000):
            draws = fair(rng, n, k, 30)
            for t in range(1, 31):
                if evidence_route1(draws[:t], n, k)[1] > 0:
                    worst = max(worst, t)
                    break
        first.append(worst)
    print(f'     the latest draw count at which W first became positive, 2000 invented histories a barrel: {first} '
          '(bounds by the pigeonhole: 7, 22, 8 earlier draws)')


def run_routes():
    print('THE TWO ROUTES')
    rng = np.random.default_rng(7402)
    for label, (n, k, T) in BARRELS.items():
        same = scores_same = 0
        runs = 12
        for _ in range(runs):
            draws = fair(rng, n, k, int(rng.integers(MINIMUM, T + 1)))
            s1, (E, W, h1) = route1(draws, n, k)
            s2, (top, bottom, h2) = route2(draws, n, k)
            same += (h1 == h2 and Fraction(E, n) == top and Fraction(W, n) == bottom)
            scores_same += (s1 == s2)
        print(f'  {label}: heights and the two sums equal in {same} of {runs} invented histories; scores equal to the last '
              f'bit in {scores_same} of {runs}')
    for n, k in ((5, 2), (6, 1), (7, 3)):
        same = 0
        for _ in range(300):
            draws = fair(rng, n, k, int(rng.integers(3, 40)))
            try:
                r1 = route1(draws, n, k)
            except MethodFailed:
                r1 = None
            try:
                r2 = route2(draws, n, k)
            except MethodFailed:
                r2 = None
            same += (r1 is None and r2 is None) or (r1 is not None and r2 is not None and r1[0] == r2[0])
        print(f'  toy ring of {n}, {k} a draw: the routes agree (scores, or both refuse) in {same} of 300 short histories')


def run_symmetry():
    print('SYMMETRY AND WHAT THE STATE DEPENDS ON')
    rng = np.random.default_rng(7403)
    n, k, T = 35, 7, 200
    turned = mirrored = shuffled_differs = order_heights = order_scores = 0
    runs = 40
    for _ in range(runs):
        draws = fair(rng, n, k, T)
        s, (E, W, h) = route1(draws, n, k)
        r = int(rng.integers(1, n))
        s_turn, _ = route1([sorted((p + r) % n for p in d) for d in draws], n, k)
        turned += all(s_turn[(p + r) % n] == s[p] for p in range(n))
        s_mirror, _ = route1([sorted((-p) % n for p in d) for d in draws], n, k)
        mirrored += all(s_mirror[(-p) % n] == s[p] for p in range(n))
        perm = rng.permutation(n)
        s_perm, _ = route1([sorted(int(perm[p]) for p in d) for d in draws], n, k)
        shuffled_differs += sorted(s_perm) != sorted(s)
        again = [draws[i] for i in rng.permutation(T)]
        s_again, (E2, W2, h2) = route1(again, n, k)
        order_heights += (h2 == h)
        order_scores += (s_again == s)
    print(f'  labels turned round the ring: scores turn with them in {turned} of {runs}; ring mirrored: {mirrored} of {runs}')
    print(f'  labels shuffled at random (the ring broken): the set of scores differs in {shuffled_differs} of {runs}')
    print(f'  the same draws in another order: heights at the target equal in {order_heights} of {runs}; scores equal in '
          f'{order_scores} of {runs} (the strength depends on the path)')
    for label, (n, k, T) in BARRELS.items():
        changed = []
        for _ in range(30):
            draws = fair(rng, n, k, T)
            s, (E, W, h) = route1(draws, n, k)
            alt = [list(d) for d in draws]
            alt[4][0] = [p for p in range(n) if p not in alt[4]][0]
            s2, (E2, W2, h2) = route1([sorted(d) for d in alt], n, k)
            changed.append(np.mean(np.array(h) != np.array(h2)))
        print(f'  {label}: one number of the fifth draw altered: {100 * np.mean(changed):.0f}% of the heights at the target '
              f'differ (in {int(np.sum(np.array(changed) > 0))} of 30 histories at least one)')


def run_fair():
    print('FAIR DRAWS (hits of the top and worst lists; the evidence z at the end)')
    rng = np.random.default_rng(7404)
    for label, (n, k, T) in BARRELS.items():
        rows = np.array([walk(fair(rng, n, k, T), n, k, rng)[:3] for _ in range(200)])
        chance = k * k / n
        se = rows[:, 0].std() / math.sqrt(len(rows))
        full, zero, kinds = [], [], []
        for _ in range(100):
            h = evidence_route1(fair(rng, n, k, T), n, k)[2]
            a = probes_closed(h)
            full.append(np.mean(np.array(h) == 2))
            zero.append(np.mean(np.array(a) == 0))
            kinds.append(len(set(a)))
        print(f'  {label}: top {rows[:, 0].mean():.4f}, worst {rows[:, 1].mean():.4f} (chance {chance:.4f}; standard error '
              f'{se:.4f}); z mean {rows[:, 2].mean():+.2f}, sd {rows[:, 2].std():.2f}; sites full {np.mean(full):.2f}; probes '
              f'of nought {np.mean(zero):.2f}; distinct probe values {np.mean(kinds):.1f}')


def planted(rng, n, k, T, kind, strength):
    draws = []
    h = [0] * n
    moved = []
    hot = np.zeros(n)
    hot[:n // 5] = 1.0
    for t in range(T):
        if kind == 'own':
            f = np.array(probes_closed(h), dtype=float)
        else:
            f = hot
        w = np.exp(strength * f)
        if t % 25 == 0 and t >= MINIMUM:
            moved.append(np.std(law_chances(w, k) / (k / n) - 1))
        draw = law_draw(rng, w, k)
        draws.append(draw)
        for p in draw:
            h[p] += 1
        relax_stack(h)
    return draws, float(np.mean(moved))


def run_worlds():
    print('INVENTED WORLDS (every draw drawn exactly from a product-weight law; they inform and never gate)')
    rng = np.random.default_rng(7405)
    for label, (n, k, T) in BARRELS.items():
        chance = k * k / n
        for kind, strength in (('own', 0.05), ('own', -0.05), ('own', 0.15), ('own', -0.15), ('hot', 0.3)):
            rows, moves = [], []
            for _ in range(40):
                draws, moved = planted(rng, n, k, T, kind, strength)
                rows.append(walk(draws, n, k, rng))
                moves.append(moved)
            rows = np.array(rows)
            what = (f'its own law, strength {strength:+.2f} a toppling' if kind == 'own'
                    else f'hot numbers (a fifth of them, weight e^{strength})')
            right = (f'{100 * np.mean(np.sign(rows[:, 3]) == np.sign(strength)):.0f}% of 40' if kind == 'own'
                     else 'not applicable')
            print(f'  {label}, {what}: true chances moved by {100 * np.mean(moves):.1f}% (sd across numbers); top '
                  f'{rows[:, 0].mean():.3f}, worst {rows[:, 1].mean():.3f} (chance {chance:.3f}); z {rows[:, 2].mean():+.1f}; '
                  f'sign of the fitted strength right in {right}')


def run_reference():
    print('THE FULL-SITE REFERENCE (not proposed as a variant): how close is "is the site full" to the probe?')
    rng = np.random.default_rng(7406)
    for label, (n, k, T) in BARRELS.items():
        r = []
        for _ in range(200):
            h = evidence_route1(fair(rng, n, k, T), n, k)[2]
            a = np.array(probes_closed(h), dtype=float)
            f = (np.array(h) == 2).astype(float)
            if a.std() > 0 and f.std() > 0:
                r.append(np.corrcoef(a, f)[0, 1])
        print(f'  {label}: correlation of the probe with the full-site flag, 200 invented histories: mean {np.mean(r):.2f} '
              f'(least {np.min(r):.2f})')


def run_cost():
    print('COST (this workspace; one forecast of one barrel at full length)')
    rng = np.random.default_rng(7407)
    for label, (n, k, T) in BARRELS.items():
        draws = fair(rng, n, k, T)
        t0 = time.perf_counter()
        for _ in range(5):
            route1(draws, n, k)
        t1 = time.perf_counter()
        route2(draws, n, k)
        t2 = time.perf_counter()
        targets = T + 1 - MINIMUM
        print(f'  {label}: route 1 {(t1 - t0) / 5:.3f} s; route 2 {t2 - t1:.3f} s; {targets} targets in a first fill')


if __name__ == '__main__':
    sections = {'answers': run_answers, 'routes': run_routes, 'symmetry': run_symmetry, 'fair': run_fair,
                'worlds': run_worlds, 'reference': run_reference, 'cost': run_cost}
    for name in (sys.argv[1:] or list(sections)):
        sections[name]()
