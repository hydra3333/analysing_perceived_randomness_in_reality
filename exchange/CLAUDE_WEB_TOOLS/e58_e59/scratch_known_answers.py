# Scratch check of the known answers of the E_58 and E_59 specification (v0.1 section 6; v0.2 adds A, K, D and the
# table pin). Invented draws only.
# Run from this folder: python -I scratch_known_answers.py
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scratch_exact_fit import route1, route2

def groups(start):
    return [frozenset(range(start + 3 * i, start + 3 * i + 3)) for i in range(4)]
OLD, NEW = groups(1), groups(13)
WINDOWS = ((None, 'E_58 WAVE_ALL_V1'), (104, 'E_59 WAVE_W104_V1'), (52, 'E_59 WAVE_W52_V1'))

def report(label, draws, low, high, shown):
    for window, name in WINDOWS:
        step, scores = route1(draws, low, high, window)
        same = route2(draws, low, high, window) == (step, scores)
        print(f'{label:26s} {name:18s} step {step:3d} ', {n: str(scores[n]) for n in shown}, 'two routes agree:', same)

for high in (35, 47):
    filler = frozenset(range(high - 3, high + 1))
    report(f'P: perfect cycle, 1..{high}', [OLD[t % 4] | filler for t in range(104)], 1, high, (1, 4, 7, 10, 13, high))
    stopped = [OLD[t % 4] | filler for t in range(156)] + [NEW[t % 4] | filler for t in range(52)]
    report(f'S: old wave stops, 1..{high}', stopped, 1, high, (1, 4, 7, 10, 13, 16, 19, 22, 25, high))
report('P: Powerball barrel', [frozenset([1 + t % 4]) for t in range(104)], 1, 20, (1, 2, 3, 4, 5))
report('S: Powerball barrel', [frozenset([5 + t % 4]) for t in range(156)] + [frozenset([1 + t % 4]) for t in range(52)],
       1, 20, (1, 2, 3, 4, 5, 6, 7, 8, 9))
rnd = random.Random(7)
for trial in range(3):
    draws = [frozenset(rnd.sample(range(1, 36), 7)) for _ in range(150 + 37 * trial)]
    order = list(range(1, 36)); rnd.shuffle(order); new_label = dict(zip(range(1, 36), order))
    for window, name in WINDOWS:
        step, scores = route1(draws, 1, 35, window)
        step2, scores2 = route1([frozenset(new_label[x] for x in d) for d in draws], 1, 35, window)
        print(f'random, {len(draws)} draws         {name:18s} step {step:3d}  sum of the scores {sum(scores.values())};',
              'relabelling the numbers relabels the scores:', step2 == step and all(scores2[new_label[x]] == scores[x] for x in scores))

# v0.2 (the reviewer's W-C04): the table pin, answers A (period two), K (constant) and D (discriminating)
import hashlib
from scratch_exact_fit import C
print('table: SHA-256 of the 512 values as ASCII decimals joined by commas, no spaces, no newline:',
      hashlib.sha256(','.join(str(v) for v in C).encode('ascii')).hexdigest())
A, B = frozenset(range(1, 8)), frozenset(range(8, 15))
report('A: period two, 1..35', [(A, B)[t % 2] for t in range(104)], 1, 35, (1, 7, 8, 14, 15, 35))
report('A: Powerball barrel', [frozenset([(1, 2)[t % 2]]) for t in range(104)], 1, 20, (1, 2, 3))
report('K: one draw repeated', [A] * 104, 1, 35, (1, 7, 8, 35))
for high in (35, 47):
    filler = frozenset(range(high - 3, high + 1))
    report(f'D: four then two, 1..{high}', [OLD[t % 4] | filler for t in range(156)] + [(NEW[0], NEW[1])[t % 2] | filler for t in range(52)],
           1, high, (1, 4, 7, 10, 13, 16))
report('D: Powerball barrel', [frozenset([5 + t % 4]) for t in range(156)] + [frozenset([1 + t % 2]) for t in range(52)], 1, 20, (1, 2, 5, 6, 7, 8))
d = [OLD[t % 4] | frozenset(range(32, 36)) for t in range(156)] + [(NEW[0], NEW[1])[t % 2] | frozenset(range(32, 36)) for t in range(52)]
step, scores = route1(d[-52:], 1, 35, None)
print('D, the planted fault (W52 frequency searched on its own 52 draws): step', step, {n: str(scores[n]) for n in (1, 13, 16)})
