# Scratch calculation for the E_57 specification v0.2 (2 December 2026): the dynamic variant. The attribute of
# scratch_e57_balance.py, rounded to 64ths; the diagonal-plus-rank-one law tilted against the latest draw's lean;
# every number's exact chance of inclusion. Invented draws only; it reads no file of the project's results. It is
# not the method's code and decides nothing.
# Run: python -I -B scratch_e57_dynamic.py            ("worlds" as an argument adds the invented-world table)
import os, random, sys, time
from fractions import Fraction as F
from itertools import combinations
from math import prod
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scratch_e57_balance import route1 as attribute
GRID = 64
def rounded(u):
    """A fraction in -1..1 to the nearest 64th, halves away from nought; a whole number of 64ths."""
    n = (abs(u) * GRID * 2 + 1) // 2
    return int(n) if u >= 0 else -int(n)
def parts(draws, low, high, k):
    """m (the attribute in 64ths), c_i = 128k + m_i (the weight of leaving i out), b_i (of taking i in), and the lean."""
    u = attribute(draws, low, high); m = {j: rounded(u[j]) for j in u}; T = len(draws); base = 2 * GRID * k
    totals = [sum(m[j] for j in d) for d in draws]
    zn, zd = T * totals[-1] - sum(totals), base * T                 # z = (A_T - mean A) / (128 k), in -1..1
    b = {j: 2 * GRID * zd - zn * m[j] for j in m}                   # q_j = 1 - z u_j / 2, over the common 128 zd
    c = {j: base + m[j] for j in m}
    return m, b, c, base, F(zn, zd)
def chances_prefix(m, b, c, base, k):
    """Route A: polynomials in x (x marks a number taken) built from the left and from the right; a number's chance
    from the two that leave it out. A polynomial is a pair (E, B): E counts sets, B carries the sum of m."""
    labels = sorted(m)
    def step(E, B, j):
        E2 = [c[j] * E[r] + (b[j] * E[r - 1] if r else 0) for r in range(k + 1)]
        B2 = [c[j] * B[r] + (b[j] * (B[r - 1] + m[j] * E[r - 1]) if r else 0) for r in range(k + 1)]
        return E2, B2
    one = ([1] + [0] * k, [0] * (k + 1)); left = [one]
    for j in labels: left.append(step(*left[-1], j))
    right = [one]
    for j in reversed(labels): right.append(step(*right[-1], j))
    right.reverse()
    Ez, Bz = left[-1]; Z = base * Ez[k] + Bz[k]; out = {}
    for pos, j in enumerate(labels):
        (E1, B1), (E2, B2) = left[pos], right[pos + 1]             # everything before j, everything after j
        E = sum(E1[r] * E2[k - 1 - r] for r in range(k)); B = sum(B1[r] * E2[k - 1 - r] + E1[r] * B2[k - 1 - r] for r in range(k))
        out[j] = F(b[j] * ((base + m[j]) * E + B), Z)
    return out
def chances_leave_out(m, b, c, base, k):
    """Route B: for each number, one pass over all the others in fractions with d = b / c (the reviewer's recurrence)."""
    labels = sorted(m); d = {j: F(b[j], c[j]) for j in m}; a = {j: F(m[j], base) for j in m}
    def run(skip):
        E = [F(1)] + [F(0)] * k; B = [F(0)] * (k + 1)
        for j in labels:
            if j == skip: continue
            for r in range(k, 0, -1):
                B[r] += d[j] * (B[r - 1] + a[j] * E[r - 1]); E[r] += d[j] * E[r - 1]
        return E, B
    E, B = run(None); Z = E[k] + B[k]; out = {}
    for j in labels:
        E, B = run(j); out[j] = d[j] * ((1 + a[j]) * E[k - 1] + B[k - 1]) / Z
    return out
def chances_enumerated(m, b, c, base, k):
    """The plain form: every set of k, its weight (1 + A) * product of q / (1 + a)."""
    labels = sorted(m); w = {}
    for S in combinations(labels, k): w[S] = (1 + F(sum(m[j] for j in S), base)) * prod(F(b[j], c[j]) for j in S)
    Z = sum(w.values()); return {j: sum(v for S, v in w.items() if j in S) / Z for j in labels}
def dynamic(draws, low, high, route=chances_prefix):
    k = len(draws[0]); m, b, c, base, z = parts(draws, low, high, k)
    return route(m, b, c, base, k), z, m
if __name__ == '__main__':
    # The reviewer's small law (turn 47): n = 3, k = 2, a = (0, 1/4, 1/4), no tilt: chances 25/37, 49/74, 49/74.
    m = {1: 0, 2: 2, 3: 2}; b = {j: 1 for j in m}; base = 8; c = {j: base + m[j] for j in m}
    print('law of three:', [str(x) for x in chances_prefix(m, b, c, base, 2).values()], chances_prefix(m, b, c, base, 2) == chances_leave_out(m, b, c, base, 2) == chances_enumerated(m, b, c, base, 2))
    # A tilt by hand: no attribute in the law (m = 0), weights q = (1, 1, 2): sets weigh 1, 2, 2: chances 3/5, 3/5, 4/5.
    m = {1: 0, 2: 0, 3: 0}; b = {1: 1, 2: 1, 3: 2}; c = {j: 8 for j in m}
    print('tilt of three:', [str(x) for x in chances_prefix(m, b, c, 8, 2).values()], chances_prefix(m, b, c, 8, 2) == chances_leave_out(m, b, c, 8, 2) == chances_enumerated(m, b, c, 8, 2))
    rnd = random.Random(5757)
    d = [rnd.sample(range(1, 11), 3) for _ in range(40)]
    p, z, m = dynamic(d, 1, 10)
    print('3 of 10, 40 draws: lean', z, 'chances sum', sum(p.values()), 'three forms agree', p == dynamic(d, 1, 10, chances_leave_out)[0] == dynamic(d, 1, 10, chances_enumerated)[0])
    order = sorted(p, key=lambda j: -p[j]); print('   attribute in 64ths, best first:', [m[j] for j in order], '(a negative lean puts the positive side first)')
    for (low, high, k, T) in ((1, 35, 7, 450), (1, 47, 7, 506), (1, 35, 7, 1145)):
        d = [rnd.sample(range(low, high + 1), k) for _ in range(T)]
        t = time.time(); pa = dynamic(d, low, high)[0]; t1 = time.time() - t
        t = time.time(); pb = dynamic(d, low, high, chances_leave_out)[0]; t2 = time.time() - t
        print(high, k, T, 'routes agree', pa == pb, 'sum', sum(pa.values()), f'{t1:.2f}s {t2:.2f}s (each includes the attribute)', 'spread of chances', float(min(pa.values())), float(max(pa.values())))
    if 'worlds' in sys.argv:
        def halves(T, turn):
            # a hidden half A of 17; every draw holds 3 or 4 of A. turn: the chance that the count changes from one draw
            # to the next (0.5: no memory; 0.85: a draw with 4 of A is mostly followed by one with 3, and back)
            perm = rnd.sample(range(1, 36), 35); A, B = perm[:17], perm[17:]; out = []; ka = 3
            for _ in range(T):
                ka = (7 - ka) if rnd.random() < turn else ka
                out.append(rnd.sample(A, ka) + rnd.sample(B, 7 - ka))
            return out
        def fair(T, turn=None): return [rnd.sample(range(1, 36), 7) for _ in range(T)]
        print('a fair ticket: mean 1.400 hits; standard error of each mean below about 0.055')
        for name, make, turn in (('fair', fair, None), ('two halves, no memory', halves, 0.5), ('two halves that take turns (0.85)', halves, 0.85)):
            top, worst, W = [], [], 300
            for _ in range(W):
                d = make(451, turn); p = dynamic(d[:-1], 1, 35)[0]; order = sorted(p, key=lambda j: (-p[j], rnd.random()))
                top.append(len(set(order[:7]) & set(d[-1]))); worst.append(len(set(order[-7:]) & set(d[-1])))
            print(name, 'TOP mean', round(sum(top) / W, 3), 'WORST mean', round(sum(worst) / W, 3), 'draws where TOP beat WORST', sum(a > b for a, b in zip(top, worst)), 'and lost', sum(a < b for a, b in zip(top, worst)))
