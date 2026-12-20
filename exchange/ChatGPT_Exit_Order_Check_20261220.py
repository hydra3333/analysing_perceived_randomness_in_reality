"""RAT-187 B reviewer. Run from repo root at 3c0fa794 with this script added in exchange.
python -I -B exchange/ChatGPT_Exit_Order_Check_20261220.py
Invented histories only. No job or engine startup. Plain Python, assertions on.
"""
import ast
from fractions import Fraction
from itertools import permutations
from pathlib import Path
import sys

root = Path(__file__).resolve().parents[1]
base = root / 'exchange' / 'CLAUDE_WEB_TOOLS' / 'exit_order'
sys.path.insert(0, str(base))
from exit_order_forms import first_out_scores, cross_scores, e22_lag1_scores, e31_prev_scores


def pure(number, name):
    path = root / 'a_p_r_i_r_DEV' / 'src' / 'methods' / number / 'core_v1.py'
    tree = ast.parse(path.read_text(encoding='utf8'))
    tree.body = [f for f in tree.body if isinstance(f, ast.FunctionDef) and f.name in ('_check_arguments', name)]
    env = dict(Fraction=Fraction, CLASS_RULES=('PREV', 'LAST'), METHOD_ID=number)
    exec(compile(tree, str(path), 'exec'), env)
    return env[name]


trigger = pure('E_022', 'trigger_scores')
order = pure('E_031', 'order_scores')


def check(n, x, y, score):
    assert len(x) == len(y) == 52 and list(map(set, x)) == list(map(set, y))
    assert trigger(x, 1, n, 1, 52) == trigger(y, 1, n, 1, 52) == e22_lag1_scores(x, 1, n)
    for h in (x, y):
        assert order(h, 1, n, 'PREV') == e31_prev_scores(h, 1, n)
        assert not any(order(h, 1, n, rule)[i] for rule in ('PREV', 'LAST') for i in range(1, n+1))
    if score == cross_scores:
        assert first_out_scores(x, 1, n) == first_out_scores(y, 1, n)
    tops = []
    for h in (x, y):
        scores = score(h, 1, n)
        top = sorted(i for i in scores if scores[i] > 0)
        assert len(top) == 7
        if score == cross_scores:
            assert set(scores.values()) == {-1, 0, 1}
            assert sum(v < 0 for v in scores.values()) == 7
        tops.append(top)
    assert set(tops[0]).isdisjoint(tops[1])
    print(n, score.__name__, 'E22 lag1 fixed, E31 PREV and LAST zero, TOPs', *tops)


blocks = [list(range(j, j+7)) for j in (1, 8, 15, 22)]


def first(offset):
    history = []
    for t in range(52):
        d = blocks[t % 4].copy()
        p = offset + ((t // 4) % 2 if t % 4 != 3 else 0)
        d[0], d[p] = d[p], d[0]
        history.append(d)
    return history


def cross(flip):
    h = []
    for t in range(26):
        h.append(blocks[1 + t % 2])
        d = blocks[0].copy()
        if (t < 25 and t % 2 == 0) or (t == 25 and flip):
            d[1], d[5] = d[5], d[1]
        h.append(d)
    return h


for n in (35, 47):
    check(n, first(0), first(2), first_out_scores)
    check(n, cross(False), cross(True), cross_scores)

values = []
for p in permutations([1, 2, 3]):
    last = [{1: 1, 2: 4, 3: 5}[b] for b in p]
    values.append(cross_scores([list(p), list(reversed(p)), last], 1, 6)[2])
print('Uniform marginals, dependent orders, mean score for 2', sum(values) / len(values))
assert sum(values) / len(values) == Fraction(1, 3)
