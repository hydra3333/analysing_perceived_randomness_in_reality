"""Exploratory, for the E_12 specification, section 2.4: should the present window's own draws be library
positions? Invented draws only (seven of 35, 450 draws); not the method's code and not a result of the project.

"all": the library is W + 1 .. T (the last W draws are library successors as well as the present evidence).
"clean": the library is W + 1 .. T - W (the specification's rule). For each world kind: the mean hits of the top
seven (chance 1.4), and on every fifth target the Spearman rank correlation of the eight-draw scores with "hot 8"
(the counts over the last eight draws) and of the last-draw scores with the last draw's own numbers.

    python explore_e12_library.py <worlds>
"""
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import scratch_e12_e28_e31 as sc    # noqa: E402
import scratch_worlds as sw         # noqa: E402
from explore_neighbours import spearman    # noqa: E402

N, K, T = 35, 7, 450


def e12(draws, window, power, drop):
    """E_12's scores (unscaled whole numbers); drop = 0 keeps the last W positions in the library ("all")."""
    return sc.e12_fast(draws, 1, N, window, power, keep_last=(drop == 0))


def run(case, worlds):
    rng = random.Random(f'clean {case}')
    names = ['W1 all', 'W1 clean', 'W8 all', 'W8 clean', 'W4 clean', 'hot 8']
    total = dict.fromkeys(names, 0)
    forecasts = 0
    alike = {'W8 all with hot 8': [0, 0], 'W8 clean with hot 8': [0, 0], 'W1 all with the last draw': [0, 0],
             'W1 clean with the last draw': [0, 0]}
    for _ in range(worlds):
        ordered = sw.world(case, rng)
        for target in range(260, T + 1, 10):
            u = [sorted(d) for d in ordered[:target - 1]]
            drawn = set(ordered[target - 1])
            scores = {'W1 all': e12(u, 1, 3, 0), 'W1 clean': e12(u, 1, 3, 1), 'W8 all': e12(u, 8, 3, 0),
                      'W8 clean': e12(u, 8, 3, 8), 'W4 clean': e12(u, 4, 3, 4),
                      'hot 8': [sum(1 for d in u[-8:] if x in d) for x in range(1, N + 1)]}
            last = [1 if x in u[-1] else 0 for x in range(1, N + 1)]
            for name in names:
                total[name] += len(sw.top(scores[name], rng) & drawn)
            forecasts += 1
            if target % 50 == 0:
                for key, a, b in (('W8 all with hot 8', 'W8 all', scores['hot 8']), ('W8 clean with hot 8', 'W8 clean', scores['hot 8']),
                                  ('W1 all with the last draw', 'W1 all', last), ('W1 clean with the last draw', 'W1 clean', last)):
                    alike[key][0] += spearman([float(v) for v in scores[a]], [float(v) for v in b])
                    alike[key][1] += 1
    print(' '.join(str(x) for x in case), forecasts, 'forecasts;', ' '.join(f'{name}={total[name] / forecasts:.3f}' for name in names),
          ';', ' '.join(f'{key}={value[0] / value[1]:.2f}' for key, value in alike.items()), flush=True)


if __name__ == '__main__':
    for case in (('fair',), ('seesaw', .9, .3), ('seesaw', .97, .2), ('seesaw', .1, .3), ('static', .2)):
        run(case, int(sys.argv[1]) if len(sys.argv) > 1 else 60)
