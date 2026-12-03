"""Invented worlds for section 5 of the E_12 / E_28 / E_31 specification (the author's exploratory evidence).

Not the methods' code and not a result of the project: draws invented here by a seeded random generator, one barrel
of 35 numbers with seven drawn and 450 draws unless another is asked for, forecasts at every tenth target. Every
draw is made as a race (each number waits a random time that is shorter the larger its worth; the first seven are
the draw, in that order), so a world's draws have a drawn order. A cell is the mean number of the method's top seven
that were drawn (chance 1.4).

    python scratch_e12_e28_e31.py worlds 200                  seven of 35, 450 draws, every case
    python scratch_e12_e28_e31.py worlds 200 0 12 47 7 238    every case for seven of 47, 238 draws
    python scratch_e12_e28_e31.py worlds 200 0 12 20 1 450    every case for one of 20
"""
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))          # so that -I (isolated) runs find the scratch
import scratch_e12_e28_e31 as sc    # noqa: E402

N, K, T = 35, 7, 450
MID = (N + 1) / 2


def race(worth, rng):
    times = sorted((-math.log(1.0 - rng.random()) / worth[i], i + 1) for i in range(N))
    return [number for _, number in times[:K]]


def halves(rng, delta):
    order = list(range(N))
    rng.shuffle(order)
    up = [1.0] * N
    for place, i in enumerate(order):
        up[i] = 1 + delta if place < N // 2 else 1 - delta
    return up, [2 - w for w in up]


def world(case, rng):
    """One world's draws, oldest first, each in the order drawn."""
    draws = []
    kind = case[0]
    if kind in ('seesaw', 'tilt', 'parity', 'edge'):
        stay, size = case[1], case[2]
        if kind == 'seesaw':
            a, b = halves(rng, size)
        elif kind == 'tilt':
            a = [math.exp(size * (i + 1 - MID) / (MID - 1)) for i in range(N)]
            b = [1 / w for w in a]
        elif kind == 'parity':
            a = [1 + size if (i + 1) % 2 else 1 - size for i in range(N)]
            b = [2 - w for w in a]
        else:
            a = [math.exp(size * (2 * abs(i + 1 - MID) / (MID - 1) - 1)) for i in range(N)]
            b = [1 / w for w in a]
        side = rng.random() < 0.5
        for _ in range(T):
            if rng.random() > stay:
                side = not side
            draws.append(race(a if side else b, rng))
    elif kind == 'static':
        worth, _ = halves(rng, case[1])
        draws = [race(worth, rng) for _ in range(T)]
    elif kind in ('prev', 'last', 'repeat'):
        size = case[1]
        place = {}
        for _ in range(T):
            worth = [1.0] * N
            for number, position in place.items():
                worth[number - 1] = (1 + size) if kind == 'repeat' else 1 + size * (4 - position) / 3
            draw = race(worth, rng)
            if kind != 'last':
                place = {}
            for position, number in enumerate(draw, start=1):
                place[number] = position
            draws.append(draw)
    else:
        draws = [race([1.0] * N, rng) for _ in range(T)]
    return draws


CASES = [('fair',), ('seesaw', .9, .3), ('seesaw', .97, .2), ('seesaw', .1, .3), ('seesaw', .9, .1), ('static', .2),
         ('tilt', .9, .5), ('parity', .9, .3), ('edge', .9, .5),
         ('prev', .5), ('last', .5), ('repeat', .5)]

METHODS = [
    ('E_12 W1', lambda o, u: sc.e12_fast(u, 1, N, 1, 3)),
    ('E_12 W8', lambda o, u: sc.e12_fast(u, 1, N, 8, 3)),
    ('(W8 power 1)', lambda o, u: sc.e12_fast(u, 1, N, 8, 1)),
    ('E_28 SUM', lambda o, u: sc.e28_scores(u, 1, N, 'SUM')),
    ('E_28 EDGE', lambda o, u: sc.e28_scores(u, 1, N, 'EDGE')),
    ('E_28 ODD', lambda o, u: sc.e28_scores(u, 1, N, 'ODD')),
    ('E_31 PREV', lambda o, u: sc.e31_scores(o, 1, N, 'PREV')),
    ('E_31 LAST', lambda o, u: sc.e31_scores(o, 1, N, 'LAST')),
    ('frequency', lambda o, u: [sum(1 for d in u if n in d) for n in range(1, N + 1)]),
    ('hot 8', lambda o, u: [sum(1 for d in u[-8:] if n in d) for n in range(1, N + 1)]),
]


def top(scores, rng):
    values = list(scores.values()) if isinstance(scores, dict) else list(scores)
    order = sorted(range(N), key=lambda i: (-values[i], rng.random()))
    return {i + 1 for i in order[:K]}


def main(worlds, first=0, last=None, barrel=None):
    global N, K, T, MID
    if barrel:
        N, K, T = barrel
        MID = (N + 1) / 2
    cases = CASES[first:last]
    per = len(range(260 if T >= 300 else 140, T + 1, 10))
    print(f'{K} of {N}, {T} draws; forecasts at every tenth target from the 260th draw (from the 140th when fewer '
          f'than 300 draws)')
    fair = K * K / N
    print('worlds a case:', worlds, ' forecasts a cell:', worlds * per, f' chance {fair:.3f}, naive standard error about',
          round(math.sqrt(fair * (1 - K / N) * (N - K) / (N - 1) / (worlds * per)), 3))
    print(f'{"world":22s}' + ''.join(f'{name:>13s}' for name, _ in METHODS))
    for case in cases:
        rng = random.Random(f'{case}')
        totals = [0] * len(METHODS)
        for _ in range(worlds):
            ordered = world(case, rng)
            for target in range(260 if T >= 300 else 140, T + 1, 10):
                o = ordered[:target - 1]
                u = [sorted(d) for d in o]
                drawn = set(ordered[target - 1])
                for index, (_, method) in enumerate(METHODS):
                    totals[index] += len(top(method(o, u), rng) & drawn)
        label = ' '.join(str(x) for x in case)
        print(f'{label:22s}' + ''.join(f'{t / (worlds * per):13.3f}' for t in totals), flush=True)


def tried(worlds):
    """Three side questions of the specification, each on its own seeded worlds (seven of 35, 450 draws):
    the spread (highest minus lowest) against EDGE in the edge world (section 3.4); E_31's TOP and WORST in the
    repeat world (section 4.4); E_12's TOP and WORST in the static world (section 2.4)."""
    def run(case, methods, worst=False):
        rng = random.Random(f'tried {case}')
        totals = [[0, 0] for _ in methods]
        forecasts = 0
        for _ in range(worlds):
            ordered = world(case, rng)
            for target in range(260, T + 1, 10):
                o = ordered[:target - 1]
                u = [sorted(d) for d in o]
                drawn = set(ordered[target - 1])
                forecasts += 1
                for index, (_, method) in enumerate(methods):
                    scores = method(o, u)
                    values = list(scores.values()) if isinstance(scores, dict) else list(scores)
                    totals[index][0] += len(top(values, rng) & drawn)
                    totals[index][1] += len(top([-v for v in values], rng) & drawn)
        label = ' '.join(str(x) for x in case)
        print(f'{label}: {forecasts} forecasts; ' + '; '.join(
            f'{name} TOP {t / forecasts:.3f}' + (f' WORST {w / forecasts:.3f}' if worst else '')
            for (name, _), (t, w) in zip(methods, totals)), flush=True)
    pick = dict(METHODS)
    run(('edge', .9, .5), [('E_28 EDGE', pick['E_28 EDGE']), ('spread (tried)', lambda o, u: sc.e28_scores(u, 1, N, 'SPREAD')),
                           ('E_12 W1', pick['E_12 W1']), ('E_12 W8', pick['E_12 W8'])])
    run(('repeat', .5), [('E_31 PREV', pick['E_31 PREV']), ('E_31 LAST', pick['E_31 LAST'])], worst=True)
    run(('static', .2), [('E_12 W1', pick['E_12 W1']), ('E_12 W8', pick['E_12 W8'])], worst=True)
    run(('prev', .5), [('E_31 PREV', pick['E_31 PREV'])], worst=True)


if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]) if len(sys.argv) > 2 else 0, int(sys.argv[3]) if len(sys.argv) > 3 else None)
