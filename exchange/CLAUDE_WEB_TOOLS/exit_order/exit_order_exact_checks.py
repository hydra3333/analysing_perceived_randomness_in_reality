# Exact checks for the exit-order specification, turn 1 (RAT-187 B; 20 December 2026).
# Not a method and not a result of the project: it reads no draw and no file. Every exact figure the paper quotes
# from its own working is printed here. Whole numbers and fractions only. Run: python -I -B exit_order_exact_checks.py
#
# The two forms (the paper's section 3), for one barrel, earlier draws D_1 .. D_T, each in the order drawn:
#   FIRST_OUT (E_29): score_i = k * F_i - A_i over D_1 .. D_T (F_i: times first out; A_i: times drawn).
#   CROSS     (E_30): w_(i,s) = 2 * (exit position of i in D_s) - (k + 1) when i is in D_s.
#                     Library s = 1 .. T-1. For each trigger i: occasions O_i = {s : i in D_s}, m_i = |O_i|,
#                     u_(i,s) = m_i * w_(i,s) - sum of w_(i,.) over O_i (centred within the ball),
#                     V_i = sum of u^2, G_ij = sum of u_(i,s) [j in D_(s+1)], link g_ij = m_i G_ij / V_i (0 if V_i = 0).
#                     score_j = sum over i in D_T, i != j, of w_(i,T) * g_ij.
import os
import random
import sys
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, sqrt
from statistics import NormalDist

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from exit_order_forms import cross_links, cross_scores, e22_lag1_scores, first_out_scores, weight  # noqa: E402


def line(text=''):
    print(text)


def all_orderings(sets):
    for orders in product(*(list(permutations(sorted(s))) for s in sets)):
        yield [list(o) for o in orders]


def conditional_mean(sets, scorer, low, high):
    total = {b: F(0) for b in range(low, high + 1)}
    count = 0
    for ordered in all_orderings(sets):
        sc = scorer(ordered, low, high)
        for b in total:
            total[b] += sc[b]
        count += 1
    return {b: total[b] / count for b in total}, count


line('1. The fair reference given the sets: every score averages to exactly nought over all orders')
line('   (barrel 1..6, three drawn, five earlier draws; every one of the (3!)^5 = 7776 orderings enumerated)')
histories = {
    'random sets (seed 20261220)': None,
    'one ball in every draw (1 always drawn)': [{1, 2, 3}, {1, 4, 5}, {1, 2, 6}, {1, 3, 4}, {1, 5, 6}],
    '"2 follows 1" every time (an E_22 world)': [{1, 3, 4}, {2, 5, 1}, {2, 3, 6}, {1, 4, 5}, {2, 3, 6}],
}
rng = random.Random(20261220)
for name, sets in histories.items():
    if sets is None:
        sets = [set(rng.sample(range(1, 7), 3)) for _ in range(5)]
    line(f'   history: {name}: {[sorted(s) for s in sets]}')
    for label, scorer in (('FIRST_OUT', first_out_scores), ('CROSS', cross_scores)):
        mean, count = conditional_mean(sets, scorer, 1, 6)
        worst = max(abs(x) for x in mean.values())
        line(f'      {label:9s}: orderings {count}; largest |mean score| over the six balls = {worst}'
             f' {"(exactly nought)" if worst == 0 else "(NOT NOUGHT)"}')
    e22 = {tuple(sorted(e22_lag1_scores(o, 1, 6).items())) for o in all_orderings(sets)}
    line(f'      E_22 lag 1: distinct score sets over all orderings: {len(e22)} (blind to the order, as it must be)')

line()
line('2. FIRST_OUT under fair draws, one draw of k from n: covariance of (k x first less drawn) with drawn')
for n, k in ((35, 7), (47, 7)):
    p_first, p_in = F(1, n), F(k, n)
    cov = k * (p_first - p_first * p_in) - (p_in - p_in * p_in)
    line(f'   {k} of {n}: covariance {cov} (exactly nought); so the contrast reads nothing that the drawn count reads')

line()
line('3. What reaches inclusion: exact laws on one draw of 3 from 6 (ball 1 the favourite), every ordered draw')


def law_first_favourite(n, k, delta):
    # First ball chosen with worth 1 + delta for ball 1 and 1 for the rest; the other k-1 uniform from the rest;
    # their order uniform. Returns {ordered draw: probability}.
    law = {}
    worths = {b: (1 + delta if b == 1 else F(1)) for b in range(1, n + 1)}
    total = sum(worths.values())
    for first in range(1, n + 1):
        rest = [b for b in range(1, n + 1) if b != first]
        tails = list(permutations(rest, k - 1))
        for tail in tails:
            law[(first,) + tail] = worths[first] / total / len(tails)
    return law


def law_pure_order(n, k, worth):
    # The set uniform; within the set the order is a race in which ball 1 has the given worth and the others 1.
    law = {}
    for s in permutations(range(1, n + 1), k):
        if list(s) != sorted(s):
            continue
        p_set = F(1, comb(n, k))
        for order in permutations(s):
            p, left = F(1), list(order)
            for b in order:
                ws = {x: (worth if x == 1 else F(1)) for x in left}
                p *= ws[b] / sum(ws.values())
                left.remove(b)
            law[order] = p_set * p
    return law


def contrast_and_inclusion(law, k, ball):
    contrast = sum(p * (k * (d[0] == ball) - (ball in d)) for d, p in law.items())
    inclusion = sum(p * (ball in d) for d, p in law.items())
    return contrast, inclusion


n, k = 6, 3
for delta in (F(3, 5), F(1)):
    law = law_first_favourite(n, k, delta)
    assert sum(law.values()) == 1
    c1, i1 = contrast_and_inclusion(law, k, 1)
    c2, i2 = contrast_and_inclusion(law, k, 2)
    q = (1 + delta) / (n + delta)
    line(f'   first-out favourite, {1 + delta} times as likely to leave first, the rest fair:')
    line(f'      ball 1: E[contrast] {c1} = (k-1)(nq-1)/(n-1) = {(k - 1) * (n * q - 1) / (n - 1)}')
    line(f'              P(drawn) {i1} = q + (1-q)(k-1)/(n-1) = {q + (1 - q) * F(k - 1, n - 1)} (fair {F(k, n)})')
    line(f'      ball 2: E[contrast] {c2}; P(drawn) {i2}')
law = law_pure_order(n, k, F(3))
assert sum(law.values()) == 1
c1, i1 = contrast_and_inclusion(law, k, 1)
c2, i2 = contrast_and_inclusion(law, k, 2)
line('   pure order bias: the set fair, ball 1 three times as likely to leave first among the balls drawn:')
line(f'      ball 1: E[contrast] {c1} (> 0: the contrast sees it); P(drawn) {i1} = {F(k, n)} exactly')
line(f'      ball 2: E[contrast] {c2}; P(drawn) {i2}: every ball is drawn at the fair rate, so no ranking of any')
line('      method can gain in the scored sets (the reviewer\'s limit)')

line('   the worlds of the invented-worlds table: seven favourites with worth w at the first exit, the other balls 1:')
for big_n, big_k in ((35, 7), (47, 7)):
    for w in (F(8, 5), F(2)):
        q = w / (big_k * w + big_n - big_k)
        incl = q + (1 - q) * F(big_k - 1, big_n - 1)
        line(f'      {big_k} of {big_n}, w = {w}: first-out chance {float(q * big_n):.3f} times fair;'
             f' drawn {float(incl):.4f} (fair {float(F(big_k, big_n)):.4f})')
        line(f'         TOP of the seven favourites (an oracle) {float(big_k * incl):.3f}'
             f' (fair {float(F(big_k * big_k, big_n)):.3f})')

line()
line('4. A cross-number exit law: E_22\'s and E_30\'s expected evidence from one step (draw of 3 from 6)')
line('   the previous draw fair; when ball 1 left at position p of it, ball 2 is in the next draw with chance')
line('   k/n + e (k+1-2p)/(k-1); the rest of the next set uniform from the others, its order uniform')


def next_draw_given(prev, n, k, e):
    # Returns {next set (frozenset): probability}, a legal law (fixed size k).
    p_two = F(k, n)
    if 1 in prev:
        pos = prev.index(1) + 1
        p_two = F(k, n) + e * F(k + 1 - 2 * pos, k - 1)
    others = [b for b in range(1, n + 1) if b != 2]
    law = {}
    with_two = [frozenset((2,) + c) for c in combinations_of(others, k - 1)]
    without = [frozenset(c) for c in combinations_of(others, k)]
    for s in with_two:
        law[s] = p_two / len(with_two)
    for s in without:
        law[s] = (1 - p_two) / len(without)
    return law


def combinations_of(items, r):
    return list(combinations(items, r))


for e in (F(1, 10), F(1, 5)):
    e22_num = F(0)     # E[[1 in D_s] ([2 in D_(s+1)] - k/n)]: E_22's evidence for the link 1 -> 2
    e30_num = F(0)     # E[[1 in D_s] w_(1,s) [2 in D_(s+1)]]: E_30's evidence for the link 1 -> 2
    e31_num = F(0)     # E[[1 in D_s] w_(1,s) [1 in D_(s+1)]]: the own-position echo (E_31's question), fixed k
    prevs = list(permutations(range(1, n + 1), k))
    for prev in prevs:
        p_prev = F(1, len(prevs))
        nxt = next_draw_given(list(prev), n, k, e)
        assert sum(nxt.values()) == 1
        p2 = sum(p for s, p in nxt.items() if 2 in s)
        p1 = sum(p for s, p in nxt.items() if 1 in s)
        if 1 in prev:
            w = 2 * (prev.index(1) + 1) - (k + 1)
            e22_num += p_prev * (p2 - F(k, n))
            e30_num += p_prev * w * p2
            e31_num += p_prev * w * p1
    line(f'   e = {e}: E_22 evidence {e22_num} (exactly nought: the rate of 2 after 1 is unchanged)')
    line(f'      E_30 evidence {e30_num} (not nought; negative because an early exit has a negative weight)')
    line(f'      own-position echo on ball 1 {e31_num} ({e31_num / e30_num} of E_30\'s: the fixed draw size)')

line()
line('5. A constant-strength (Plackett-Luce) favourite: the sharpness of each count, per draw and unit of log worth')
line('   (expected shift over standard deviation; the contrast is no frequency method)')
for n, k in ((35, 7), (47, 7)):
    c = [sum(F(1, n - q) for q in range(p)) for p in range(1, k + 1)]
    d_first = F(1, n) * (1 - F(1, n))
    d_in = F(1, n) * sum(1 - x for x in c)
    v_first, v_in, cov = F(1, n) * (1 - F(1, n)), F(k, n) * (1 - F(k, n)), F(1, n) - F(k, n * n)
    v_con = k * k * v_first - 2 * k * cov + v_in
    sharp_con = float(k * d_first - d_in) / sqrt(float(v_con))
    sharp_in = float(d_in) / sqrt(float(v_in))
    line(f'   {k} of {n}: drawn count {sharp_in:.4f}; first-out contrast {sharp_con:.4f}'
         f' ({100 * sharp_con / sharp_in:.1f} per cent of the drawn count\'s)')

line()
line('6. Symmetry: reversing the order of every earlier draw')
rng = random.Random(7)
hist = [rng.sample(range(1, 7), 3) for _ in range(8)]
rev = [list(reversed(d)) for d in hist]
line(f'   history {hist}')
line(f'   CROSS unchanged: {cross_scores(hist, 1, 6) == cross_scores(rev, 1, 6)};'
     f' FIRST_OUT unchanged: {first_out_scores(hist, 1, 6) == first_out_scores(rev, 1, 6)}')

line()
line('7. The yardstick if two methods are added (two-sided 5 per cent over every test of the game)')
for name, per_track, per_method in (('POWERBALL', 28, 10), ('OZ_LOTTO', 21, 5)):
    for methods in (104, 106):
        tests = methods * (2 * per_track + per_method)
        line(f'   {name:9s} methods {methods}  tests {tests:5d}  yardstick'
             f' {NormalDist().inv_cdf(1 - 0.05 / (2 * tests)):.3f}')

line()
line('8. Worked examples (barrel 1..5, three drawn, six earlier draws, each in the order drawn)')
hist = [[3, 1, 4], [1, 5, 2], [2, 3, 5], [4, 1, 3], [5, 2, 1], [1, 4, 2]]
line(f'   draws D_1 .. D_6: {hist}')
fo = first_out_scores(hist, 1, 5)
line('   FIRST_OUT: k x first-out count less drawn count: ' + ', '.join(f'{b}: {fo[b]}' for b in fo))
links = cross_links(hist, 1, 5)
line('   CROSS links g_ij (rows i = trigger, columns j = 1..5; the diagonal is not used):')
for i in range(1, 6):
    line(f'      {i}: ' + '  '.join(('  .  ' if i == j else f'{str(links[i, j]):>5s}') for j in range(1, 6)))
cs = cross_scores(hist, 1, 5)
line(f'   CROSS weights of D_6 (2p - 4): ' + ', '.join(f'{b}: {weight(hist[-1], b)}' for b in hist[-1]))
line('   CROSS scores: ' + ', '.join(f'{b}: {cs[b]}' for b in cs))
