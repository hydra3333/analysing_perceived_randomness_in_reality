"""Exploratory: how alike are the new variants' rankings and those of installed relatives, on FAIR invented draws?

Not the methods' code and not a result of the project. It imports the installed relatives' own pure calculations
from a_p_r_i_r_DEV/src/methods (E_22, E_45, E_46, E_48) and runs them on invented fair draws beside the scratch
forms of E_12, E_28 and E_31. A cell is the mean Spearman rank correlation of two score vectors over the invented
histories (1 = the same ranking, 0 = unrelated); ties get their mean rank.

    python explore_neighbours.py <histories> [path to a_p_r_i_r_DEV/src/methods]
"""
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
METHODS = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE.parents[2] / 'a_p_r_i_r_DEV' / 'src' / 'methods'
sys.path[:0] = [str(HERE), str(METHODS)]

import scratch_e12_e28_e31 as sc           # noqa: E402
import scratch_worlds as sw                # noqa: E402
from E_022.core_v1 import trigger_scores   # noqa: E402
from E_045.core_v1 import analogue_scores  # noqa: E402
from E_046.core_v1 import smap_scores      # noqa: E402
from E_048.core_v1 import cross_map_scores # noqa: E402

N, K, T = 35, 7, 300


def ranks(values):
    order = sorted(range(len(values)), key=lambda i: values[i])
    out = [0.0] * len(values)
    start = 0
    while start < len(order):
        end = start
        while end + 1 < len(order) and values[order[end + 1]] == values[order[start]]:
            end += 1
        for position in range(start, end + 1):
            out[order[position]] = (start + end) / 2
        start = end + 1
    return out


def spearman(a, b):
    ra, rb = ranks(a), ranks(b)
    ma, mb = sum(ra) / len(ra), sum(rb) / len(rb)
    va = sum((x - ma) ** 2 for x in ra)
    vb = sum((x - mb) ** 2 for x in rb)
    if not va or not vb:
        return None
    return sum((x - ma) * (y - mb) for x, y in zip(ra, rb)) / (va * vb) ** .5


def vector(scores):
    return [float(scores[number]) for number in range(1, N + 1)] if isinstance(scores, dict) else [float(s) for s in scores]


FORMS = [
    ('E_12 W1', lambda o, u: sc.e12_fast(u, 1, N, 1, 3)),
    ('E_12 W8', lambda o, u: sc.e12_fast(u, 1, N, 8, 3)),
    ('E_28 SUM', lambda o, u: sc.e28_scores(u, 1, N, 'SUM')),
    ('E_28 EDGE', lambda o, u: sc.e28_scores(u, 1, N, 'EDGE')),
    ('E_28 ODD', lambda o, u: sc.e28_scores(u, 1, N, 'ODD')),
    ('E_31 PREV', lambda o, u: sc.e31_scores(o, 1, N, 'PREV')),
    ('E_31 LAST', lambda o, u: sc.e31_scores(o, 1, N, 'LAST')),
    ('frequency', lambda o, u: [sum(1 for d in u if n in d) for n in range(1, N + 1)]),
    ('hot 8', lambda o, u: [sum(1 for d in u[-8:] if n in d) for n in range(1, N + 1)]),
    ('E_22 lag 1', lambda o, u: trigger_scores(u, 1, N, 1, 52)),
    ('E_45 E2', lambda o, u: analogue_scores(u, 1, N, 2, 3)),
    ('E_46 GLOBAL', lambda o, u: smap_scores(u, 1, N, 2, (1, 1))),
    ('E_48 E2', lambda o, u: cross_map_scores(u, 1, N, 2, 52)),
]

if __name__ == '__main__':
    histories = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    rng = random.Random('neighbours')
    sums = {}
    for _ in range(histories):
        ordered = [sw.race([1.0] * N, rng) for _ in range(T)]
        unordered = [sorted(d) for d in ordered]
        vectors = {name: vector(form(ordered, unordered)) for name, form in FORMS}
        for a in range(7):
            for b in range(len(FORMS)):
                if b > a or b >= 7:
                    if b == a:
                        continue
                    value = spearman(vectors[FORMS[a][0]], vectors[FORMS[b][0]])
                    if value is not None:
                        total, count = sums.get((a, b), (0.0, 0))
                        sums[(a, b)] = (total + value, count + 1)
    print('histories:', histories, ' (fair, seven of 35, 300 draws)')
    print(f'{"":13s}' + ''.join(f'{name:>12s}' for name, _ in FORMS))
    for a in range(7):
        cells = []
        for b in range(len(FORMS)):
            if (a, b) in sums:
                total, count = sums[(a, b)]
                cells.append(f'{total / count:12.2f}')
            else:
                cells.append(f'{"":12s}')
        print(f'{FORMS[a][0]:13s}' + ''.join(cells))
