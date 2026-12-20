# Checks for the exit-order specification v0.2 (RAT-187 B; 20 December 2026; the reviewer's EO-C01 to C03).
# Not a method and not a result of the project: invented histories only; it reads no draw and no file of data.
# Written by the Claude web chat from the reviewer's descriptions (review b5cc8ea8, EO-C03), independently of the
# reviewer's script: the two 52-draw examples are built here, and the installed E_022 and E_031 calculations are
# imported as modules (both of E_031's routes, both of E_022's variants' lag settings), not extracted.
# Run: python -I -B exit_order_separation_check.py   (a second or two)
import os
import sys
from fractions import Fraction as F
from itertools import permutations, product

HERE = os.path.dirname(os.path.abspath(__file__))
METHODS = os.path.join(HERE, '..', '..', '..', 'a_p_r_i_r_DEV', 'src', 'methods')
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.abspath(METHODS))
from exit_order_forms import cross_links, cross_scores, e22_lag1_scores, first_out_scores, weight  # noqa: E402
from E_022 import core_v1 as e22  # noqa: E402
from E_031 import core_v1 as e31  # noqa: E402


def line(text=''):
    print(text)


A, B, C, D = ([list(range(start, start + 7)) for start in (1, 8, 15, 22)])


def swap(draw, i, j):
    d = list(draw)
    d[i], d[j] = d[j], d[i]
    return d


def e29_example(pair):
    # ABCD thirteen times. In A, B and C the first-out place goes to the block's labels pair[0] and pair[1] in turn
    # (one cycle the first, the next cycle the second); in D always to its label pair[0]. pair is (1, 2) or (3, 4).
    history = []
    for cycle in range(13):
        for index, block in enumerate((A, B, C, D)):
            label = pair[0] if index == 3 else pair[cycle % 2]
            history.append(swap(block, 0, label - 1))
    return history


def e30_example(final_swapped):
    # B, A, C, A thirteen times: the A before B in natural order, the A before C with its places 2 and 6 swapped.
    # The last draw (the 52nd, an A that would come before B) is natural, or swapped when final_swapped.
    history = []
    for cycle in range(13):
        history += [B, swap(A, 1, 5), C]
        history.append(swap(A, 1, 5) if (cycle == 12 and final_swapped) else A)
    return history


def installed(history, n):
    sets = [sorted(d) for d in history]
    return {
        'E_22 lag 1': e22.trigger_scores(sets, 1, n, 1, 52),
        'E_22 lags 1-4': e22.trigger_scores(sets, 1, n, 4, 52),
        'E_22 lags 1-4 second route': e22.trigger_scores_by_masks(sets, 1, n, 4, 52),
        'E_31 PREV': e31.order_scores(history, 1, n, 'PREV'),
        'E_31 PREV second route': e31.order_scores_by_ball(history, 1, n, 'PREV'),
        'E_31 LAST': e31.order_scores(history, 1, n, 'LAST'),
        'E_31 LAST second route': e31.order_scores_by_ball(history, 1, n, 'LAST'),
        'frequency': {b: sum(b in d for d in history) for b in range(1, n + 1)},
    }


def strict_top_worst(scores):
    # TOP and WORST when they need no tie rule: exactly seven scores above every other, seven below every other.
    ordered = sorted(scores.values(), reverse=True)
    assert ordered[6] > ordered[7], 'TOP would need the tie rule'
    top = sorted(b for b, v in scores.items() if v >= ordered[6])
    worst = sorted(b for b, v in scores.items() if v <= ordered[-7])
    return top, worst, ordered[-7] < ordered[-8]


import glob  # noqa: E402
import json  # noqa: E402
views = {}
for path in sorted(glob.glob(os.path.join(os.path.abspath(METHODS), 'E_*', '*', 'VARIANT.json'))):
    with open(path, encoding='utf-8') as handle:
        info = json.load(handle)
    views.setdefault(info['observation_view'], []).append(f"{info['family']}/{info['variant']}")
line('0. The installed methods by the view they read (every VARIANT.json in DEV):')
for view, names in sorted(views.items()):
    shown = ', '.join(names) if len(names) <= 4 else f'{len(names)} variants'
    line(f'   {view}: {len(names)} ({shown})')
line()
line('1. Two histories with the same sets and different orders (EO-C03): what every installed order-reading family')
line('   and E_22 give, and what each proposed form gives')
for n in (35, 47):
    for name, pair, form in (('E_29', (e29_example((1, 2)), e29_example((3, 4))), first_out_scores),
                             ('E_30', (e30_example(False), e30_example(True)), cross_scores)):
        x, y = pair
        assert len(x) == len(y) == 52 and [set(d) for d in x] == [set(d) for d in y]
        ix, iy = installed(x, n), installed(y, n)
        for key in ix:
            assert ix[key] == iy[key], key
        assert ix['E_22 lag 1'] == e22_lag1_scores(x, 1, n)
        assert ix['E_22 lags 1-4'] == ix['E_22 lags 1-4 second route']
        assert ix['E_31 PREV'] == ix['E_31 PREV second route'] and ix['E_31 LAST'] == ix['E_31 LAST second route']
        zero = all(v == 0 for key in ('E_31 PREV', 'E_31 LAST') for v in ix[key].values())
        sx, sy = form(x, 1, n), form(y, 1, n)
        tx, wx, wx_strict = strict_top_worst(sx)
        ty, wy, wy_strict = strict_top_worst(sy)
        line(f'   {name}, 1..{n}: E_22 (lags 1 and 1-4), E_31 (PREV and LAST, both routes) and frequency')
        line(f'      identical for the two histories; E_31 all nought: {zero}')
        line(f'      TOP {tx}  against  {ty}: disjoint {set(tx).isdisjoint(ty)}')
        if name == 'E_30':
            assert first_out_scores(x, 1, n) == first_out_scores(y, 1, n)
            line(f'      WORST {wx} against {wy} (no tie: {wx_strict and wy_strict})')
            line(f'      E_29 identical for the two: True; score values {[str(v) for v in sorted(set(sx.values()))]}')
        else:
            line(f'      positive scores: {sum(v > 0 for v in sx.values())} and {sum(v > 0 for v in sy.values())};'
                 f' values {[str(v) for v in sorted(set(sx.values()))]}')

line()
line('2. EO-C01: the fair reference needs the orders independent from draw to draw, given all the sets')
values = []
for p in permutations([1, 2, 3]):
    third = [{1: 1, 2: 4, 3: 5}[b] for b in p]
    values.append(cross_scores([list(p), list(reversed(p)), third], 1, 6)[2])
line(f'   the reviewer\'s sets 123, 123, 145, orders uniform one by one but tied together: mean score of ball 2'
     f' {sum(values) / len(values)}')


def centred_query_scores(ordered, low, high):
    # E_30 with the last draw's weights centred within each trigger (its library mean), for EO-C01's remark.
    links = cross_links(ordered, low, high)
    library = ordered[:-1]
    last = ordered[-1]
    out = {}
    for j in range(low, high + 1):
        total = F(0)
        for i in last:
            if i == j:
                continue
            occ = [weight(d, i) for d in library if i in d]
            mean = F(sum(occ), len(occ)) if occ else F(0)
            total += (weight(last, i) - mean) * links[i, j]
        out[j] = total
    return out


line('   the within-ball centred last-draw weight also averages to nought given the sets (independent orders),')
line('   as the reviewer showed by exchangeability; the fair-middle weight is kept for the stronger statement:')
for sets in ([{1, 5, 6}, {3, 4, 6}, {2, 3, 5}, {1, 2, 5}, {1, 3, 5}],
             [{1, 3, 4}, {1, 2, 5}, {2, 3, 6}, {1, 4, 5}, {2, 3, 6}]):
    total, count = {b: F(0) for b in range(1, 7)}, 0
    for orders in product(*(list(permutations(sorted(s))) for s in sets)):
        sc = centred_query_scores([list(o) for o in orders], 1, 6)
        for b in total:
            total[b] += sc[b]
        count += 1
    worst = max(abs(v / count) for v in total.values())
    line(f'      sets {[sorted(s) for s in sets]}: orderings {count}; largest |mean| {worst}')

line()
line('3. EO-C02: the laws of section 3, stated exactly (one draw of 3 from 6)')
n, k = 6, 3
q = F(8, 5) / (F(8, 5) + 5)
line(f'   first-out favourite: worth 8/5 against five unit worths at the first exit, the other two fair: q = {q}')
line(f'   pure order bias: among the three drawn, first-exit worth 3 against 1 and 1: first chance {F(3, 5)};')
line(f'      contrast (3 x 3/5 - 1)/2 = {(3 * F(3, 5) - 1) / 2}')
e = F(1, 10)
ws = [2 * p - (k + 1) for p in range(1, k + 1)]
var_w = sum(F(w * w, k) for w in ws)
e_iy, e_iwy, cov_wy, e_own = F(0), F(0), F(0), F(0)
for p, w in zip(range(1, k + 1), ws):
    p_two = F(k, n) - e * F(w, k - 1)                  # = k/n + e (k+1-2p)/(k-1)
    p_one = p_two * F(k - 1, n - 1) + (1 - p_two) * F(k, n - 1)   # ball 1 among the uniform remainder
    weight_of_p = F(k, n) * F(1, k)                    # P(1 in the previous draw, at position p)
    e_iy += weight_of_p * (p_two - F(k, n))
    e_iwy += weight_of_p * w * p_two
    cov_wy += F(1, k) * w * p_two                      # given 1 in the previous draw (weights average nought)
    e_own += weight_of_p * w * p_one
line(f'   cross law, e = {e}: E[I (Y - k/n)] = {e_iy}; E[I w Y] = {e_iwy}'
     f' = -(k/n) e Var(w)/(k-1) = {-F(k, n) * e * var_w / (k - 1)} (Var(w) = {var_w})')
line(f'      population slope of Y on w given I = 1: {cov_wy / var_w} = -e/(k-1) = {-e / (k - 1)}')
line(f'      own echo E[I w (1 in next)] = {e_own}, -1/(n-1) of E[I w Y]: {e_own == -e_iwy / (n - 1)}')
