"""An independent check of av_walk.c: every forecast, box by box, worked out again in Python with exact fractions and
scipy's assignment; the scores by the project's own division rules; both followers; and planted cases with known answers.
INVENTED draws only. Run: python3 -I -B check_av_walk.py <the built program>   (about two minutes)"""
import math
import subprocess
import sys
from fractions import Fraction
from itertools import permutations
from pathlib import Path

import numpy as np
from scipy.optimize import linear_sum_assignment

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'a_p_r_i_r_DEV/src'))
from evaluation.divisions import DIVISION_COUNT, division       # noqa: E402

TINY = 1e-10
bad = 0


def ok(words, good):
    global bad
    bad += not good
    print(('PASS: ' if good else 'FAIL: ') + words)


def solve(cost):
    rows, cols = linear_sum_assignment(cost)
    return cost[rows, cols].sum()


def lowest_first(cost, bonus=None):
    """The least-cost partners of the rows; of equals, the most bonus; of equals, the lowest partner for the first row, then
    the next. Worked by fixing one row at a time and solving the rest again."""
    aim = solve(cost)
    if bonus is not None:                   # the most bonus among the least-cost ones: a bonus far smaller than any gap
        rows, cols = linear_sum_assignment(cost - 1e-6 * bonus)
        assert cost[rows, cols].sum() < aim + TINY
        most = bonus[rows, cols].sum()
    chosen, spent, won = [], 0., 0
    left = list(range(cost.shape[1]))
    for i in range(len(cost)):
        for j in left:
            rest = [k for k in left if k != j]
            part = cost[np.ix_(range(i + 1, len(cost)), rest)]
            if spent + cost[i, j] + (solve(part) if len(part) else 0) > aim + TINY:
                continue
            if bonus is not None:
                extra = bonus[np.ix_(range(i + 1, len(cost)), rest)]
                more = 0
                if len(part):
                    r, c = linear_sum_assignment(part - 1e-6 * extra)
                    more = extra[r, c].sum()
                if won + bonus[i, j] + more < most:
                    continue
                won += bonus[i, j]
            chosen.append(j)
            spent += cost[i, j]
            left = rest
            break
    return chosen


def companions(a, b, cols, way):
    """a and b: two draws' numbers from 0, in the order the way needs. Returns, for each of a, its place in b."""
    if way == 2:
        held = [b.index(n) if n in b else None for n in a]
        free = iter([j for j in range(7) if j not in held])
        return [next(free) if j is None else j for j in held]
    far = np.array([[math.hypot(p % cols - q % cols, p // cols - q // cols) for q in b] for p in a])
    cost = {0: far, 1: np.rint(far ** 2), 3: -far}[way]
    cost = np.where(np.array(a)[:, None] == np.array(b), -32768. if way == 1 else -1024., cost)
    return lowest_first(cost)


def landing(place, shift, length, wraps):
    """(the goal, its box) along one side. place: whole. shift: a Fraction. Exact throughout."""
    goal, half = place + shift, Fraction(1, 2)
    if wraps:
        goal = (goal + half) % length - half
        if goal == -half and shift < 0:
            goal = length - half
    else:
        goal = min(max(goal, Fraction(0)), Fraction(length - 1))
    box = math.floor(goal + half)
    if goal + half == box and shift < 0:
        box -= 1
    return goal, box


def seven(now, shifts, rows, cols, numbers, wraps):
    """The seven boxes forecast. now: seven numbers from 0. shifts: their seven (across, down), as Fractions."""
    goals, want = [], []
    for n, (across, down) in sorted(zip(now, shifts)):
        x, c = landing(n % cols, across, cols, wraps)
        y, r = landing(n // cols, down, rows, wraps)
        goals.append((float(x), float(y)))
        want.append(r * cols + c)
    if len(set(want)) == 7 and max(want) < numbers:
        return want
    cost = np.array([[math.hypot(x - j % cols, y - j // cols) for j in range(numbers)] for x, y in goals])
    return lowest_first(cost, np.array([[int(j == w) for j in range(numbers)] for w in want]))


def shifts_of(used, back, t, x, cols, together):
    now, old = used[t], used[t - x]
    if together:
        across = Fraction(sum(n % cols for n in now) - sum(n % cols for n in old), 7 * x)
        down = Fraction(sum(n // cols for n in now) - sum(n // cols for n in old), 7 * x)
        return [(across, down)] * 7
    out = []
    for k in range(7):
        i = k
        for s in range(x):
            i = back[t - s][i]
        out.append((Fraction(now[k] % cols - old[i] % cols, x), Fraction(now[k] // cols - old[i] // cols, x)))
    return out


# 1. planted cases
frames = [[n - 1 for n in f] for f in ([20, 18, 22, 1, 25, 19, 23],) * 3 + ([21, 9, 8, 29, 5, 31, 2],)]
back = [None] + [dict((j, i) for i, j in enumerate(companions(a, b, 5, 2))) for a, b in zip(frames, frames[1:])]
got = seven(frames[3], shifts_of(frames, back, 3, 3, 5, False), 7, 5, 35, True)
ok(f'the reviewer\'s case (AV-2) gives the strictly better set: {sorted(n + 1 for n in got)}',
   sorted(n + 1 for n in got) == [3, 4, 5, 9, 25, 32, 35])
ok('1, 8, 13 (7x5, two arrows) lands on 19', [landing(2, Fraction(1), 5, True)[1], landing(2, Fraction(1), 7, True)[1]] == [3, 3])
ok('a half going right takes the further box, a half going left the further box, a whole stays',
   [landing(1, Fraction(1, 2), 5, False)[1], landing(3, Fraction(-1, 2), 5, False)[1], landing(3, Fraction(0), 5, False)[1]] == [2, 2, 3])
ok('at the seam: going left from the first box lands on the last; going right from the last lands on the first',
   [landing(0, Fraction(-1, 2), 5, True)[1], landing(4, Fraction(1, 2), 5, True)[1]] == [4, 0])
ok('stopping at the edge', [landing(0, Fraction(-9, 4), 5, False), landing(4, Fraction(3), 5, False)] == [(0, 0), (4, 4)])
ok('a line one box wide stays at nought', landing(0, Fraction(0), 1, True) == (0, 0))
ok('sources 1 and 7, targets 2 and 6 (the reviewer\'s tie): 1 to 2, 7 to 6, in whichever order drawn',
   companions([0, 6, 30, 31, 32, 33, 34], [1, 5, 30, 31, 32, 33, 34], 5, 0)[:2] == [0, 1])

# 2. how near can two unequal totals come? every pairing of invented pairs of draws
rng, gap = np.random.default_rng(3), 9.
for numbers, cols in ((35, 5), (47, 7), (35, 12)):
    ways = np.array(list(permutations(range(7))))
    for _ in range(300):
        a, b = (rng.choice(numbers, 7, replace=False) for _ in range(2))
        far = np.hypot(a[:, None] % cols - b % cols, a[:, None] // cols - b // cols)
        totals = np.sort(far[np.arange(7), ways].sum(1))
        steps = np.diff(totals)
        gap = min(gap, steps[steps > TINY].min())
ok(f'the nearest two unequal totals seen are {gap:.1e} apart; those counted as equal are within {TINY:.0e}', gap > 10 * TINY)

# 3. every forecast of one history of each game
for numbers, draws, seed in ((35, 74, 5), (47, 70, 6)):
    text = subprocess.run([sys.argv[1], str(numbers), str(draws), '1', str(seed), '0', '0', 'MASKS'], capture_output=True, text=True,
                          check=True).stdout.splitlines()
    rows = [line.split() for line in text]
    history = [[int(v) - 1 for v in r[2:9]] for r in rows if r[0] == 'DRAW']
    extra = [{int(v) - 1 for v in r[9:]} for r in rows if r[0] == 'DRAW']
    masks = {(int(r[1]), int(r[2])): int(r[3]) for r in rows if r[0] == 'MASK'}
    follow = {int(r[1]): (int(r[2]), int(r[3])) for r in rows if r[0] == 'FOLLOW'}
    totals = {int(r[1]): (int(r[2]), int(r[3])) for r in rows if r[0] == 'TOTAL'}
    shapes = [(r, math.ceil(numbers / r)) for r in range(1, numbers) if math.ceil(numbers / math.ceil(numbers / r)) == r]
    game = 'POWERBALL' if numbers == 35 else 'OZLOTTO'
    differ, scores = 0, {}
    for place, (high, wide) in enumerate(shapes):
        for way in range(5):
            used = history if way == 2 else [sorted(draw) for draw in history]
            back = [None] + ([dict((j, i) for i, j in enumerate(companions(a, b, wide, way))) for a, b in zip(used, used[1:])] if way < 4 else [])
            for t in range(5, draws):
                for x in range(1, 6):
                    shifts = shifts_of(used, back, t, x, wide, way == 4)
                    for edge in (0, 1):
                        m = ((place * 5 + way) * 5 + x - 1) * 2 + edge
                        boxes = seven(used[t], shifts, high, wide, numbers, edge == 0)
                        differ += sum(1 << b for b in boxes) != masks[m, t + 1]
                        if t + 1 < draws:
                            hits = len(set(boxes) & set(history[t + 1]))
                            prize = division(game, hits, powerball_match=1) if numbers == 35 else division(
                                game, hits, supplementary_matches=len(set(boxes) & extra[t + 1]))
                            scores[m, t + 1] = hits, (0 if not prize else (DIVISION_COUNT[game] + 1 - prize) * (2 if prize == 1 else 1))
    ok(f'{game}: {len(masks)} forecasts, box by box: {differ} differ', not differ)
    count = len(shapes) * 50
    ok(f'{game}: totals of hits and points of all {count} combinations',
       all(totals[m] == tuple(sum(scores[m, t][k] for t in range(6, draws)) for k in (0, 1)) for m in range(count)))
    right = 0
    for t in range(56, draws):
        so_far = [tuple(sum(scores[m, s][k] for s in range(6, t)) for k in (0, 1)) for m in range(count)]
        hits_first = min(range(count), key=lambda m: (-so_far[m][0], -so_far[m][1], m))
        points_first = min(range(count), key=lambda m: (-so_far[m][1], -so_far[m][0], m))
        right += follow[t] == (hits_first, points_first)
    ok(f'{game}: both followers\' choices on {right} of {draws - 56} draws', right == draws - 56)
print(f'{bad} FAILED' if bad else 'ALL PASS')
sys.exit(1 if bad else 0)
