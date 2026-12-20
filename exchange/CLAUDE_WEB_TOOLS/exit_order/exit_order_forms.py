# The two exit-order forms of the specification's turn 1 (RAT-187 B; 20 December 2026), and E_22 lag 1 and
# E_31 ORDER_PREV_V1 as their ratified specifications, written plainly in exact fractions for the paper's checks.
# Not the project's code and not a method: imported by exit_order_exact_checks.py and exit_order_invented_worlds.py.
#
# The two forms (the paper's section 3), for one barrel, earlier draws D_1 .. D_T, each in the order drawn:
#   FIRST_OUT (E_29): score_i = k * F_i - A_i over D_1 .. D_T (F_i: times first out; A_i: times drawn).
#   CROSS     (E_30): w_(i,s) = 2 * (exit position of i in D_s) - (k + 1) when i is in D_s.
#                     Library s = 1 .. T-1. For each trigger i: occasions O_i = {s : i in D_s}, m_i = |O_i|,
#                     u_(i,s) = m_i * w_(i,s) - sum of w_(i,.) over O_i (centred within the ball),
#                     V_i = sum of u^2, G_ij = sum of u_(i,s) [j in D_(s+1)], link g_ij = m_i G_ij / V_i (0 if V_i = 0).
#                     score_j = sum over i in D_T, i != j, of w_(i,T) * g_ij.
from fractions import Fraction as F


def first_out_scores(ordered, low, high):
    k = len(ordered[0])
    first = {b: 0 for b in range(low, high + 1)}
    drawn = {b: 0 for b in range(low, high + 1)}
    for draw in ordered:
        first[draw[0]] += 1
        for b in draw:
            drawn[b] += 1
    return {b: F(k * first[b] - drawn[b]) for b in range(low, high + 1)}


def weight(draw, b):
    k = len(draw)
    return 2 * (draw.index(b) + 1) - (k + 1)


def cross_links(ordered, low, high):
    balls = range(low, high + 1)
    library = ordered[:-1]
    links = {}
    for i in balls:
        occ = [s for s, draw in enumerate(library) if i in draw]
        m = len(occ)
        total = sum(weight(library[s], i) for s in occ)
        u = {s: m * weight(library[s], i) - total for s in occ}
        v = sum(x * x for x in u.values())
        for j in balls:
            if j == i:
                continue
            g = sum(u[s] for s in occ if j in ordered[s + 1])
            links[i, j] = F(m * g, v) if v else F(0)
    return links


def cross_scores(ordered, low, high):
    links = cross_links(ordered, low, high)
    last = ordered[-1]
    return {j: sum((weight(last, i) * links[i, j] for i in last if i != j), F(0)) for j in range(low, high + 1)}


def e22_lag1_scores(ordered, low, high, c=52):
    # E_22 TRIGGER_LAG1_C52_V1 as its ratified specification, section 3 (the unordered view).
    sets = [set(d) for d in ordered]
    t = len(sets)
    balls = range(low, high + 1)
    base = {j: sum(1 for s in range(1, t) if j in sets[s]) for j in balls}
    score = {j: F(0) for j in balls}
    for i in sets[-1]:
        occ = [s for s in range(t - 1) if i in sets[s]]
        n = len(occ)
        for j in balls:
            if j != i:
                hits = sum(1 for s in occ if j in sets[s + 1])
                score[j] += F(hits * (t - 1) - n * base[j], (t - 1) * (n + c))
    return score


def e31_prev_scores(ordered, low, high):
    # E_31 ORDER_PREV_V1 as its ratified specification, section 4.3.
    k = len(ordered[0])
    t = len(ordered)
    hit = [0] * k
    for s in range(t - 1):
        nxt = set(ordered[s + 1])
        for c, b in enumerate(ordered[s]):
            hit[c] += b in nxt
    pooled = F(sum(hit), k * (t - 1))
    score = {b: F(0) for b in range(low, high + 1)}
    for c, b in enumerate(ordered[-1]):
        score[b] = F(hit[c], t - 1) - pooled
    return score
