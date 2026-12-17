# Scratch arithmetic for Claude's priorities reconsideration turn 1 (17 December 2026).
# Not a method and not a result of the project: it reads no draw and no file. Every figure the paper quotes
# from its own working is printed here. Run: python -I -B scratch_priorities_turn1.py
from fractions import Fraction as F
from math import sqrt
from statistics import NormalDist

N01 = NormalDist()


def line(text=''):
    print(text)


def yardstick(methods, per_track, per_method):
    tests = methods * (2 * per_track + per_method)
    return tests, N01.inv_cdf(1 - 0.05 / (2 * tests))


def hits_sd(n, k):
    # Standard deviation of the main matches of one ticket of k numbers in one fair draw of k from n.
    p = F(k, n)
    return sqrt(k * p * (1 - p) * F(n - k, n - 1))


def bisect(fn, lo, hi):
    for _ in range(200):
        mid = (lo + hi) / 2
        if fn(mid) < 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


line('1. The game yardstick (two-sided 5 per cent over every test of the game)')
for name, per_track, per_method in (('POWERBALL', 28, 10), ('OZ_LOTTO', 21, 5)):
    for methods in (104, 107, 110, 208):
        tests, z = yardstick(methods, per_track, per_method)
        line(f'   {name:9s} methods {methods:3d}  tests {tests:6d}  yardstick {z:.3f}')

line()
line('2. The size of effect that gives Z = 2 today, the favoured numbers known in advance (an oracle)')
line('   scored draws for a method that needs 104 earlier draws: Powerball 348, Oz Lotto 136')
for name, n, k, scored in (('POWERBALL', 35, 7, 348), ('OZ_LOTTO', 47, 7, 136)):
    sd = hits_sd(n, k)
    p = k / n
    need = 2 * sd / sqrt(scored)                       # gain in mean main matches a draw that gives Z = 2
    broad = need / (k * p)                             # all seven ticket numbers (1 + L) times as likely
    one_slot = need / p                                # one ticket number (1 + L) times as likely
    first = need / (k * (1 / n) * (1 - (k - 1) / (n - 1)))   # seven numbers (1 + D) times as likely FIRST out
    line(f'   {name:9s} sd of matches {sd:.4f}; gain needed {need:.4f} matches a draw')
    line(f'      broad tilt on the seven ticket numbers        : each {100 * broad:5.1f} per cent likelier')
    line(f'      one ticket number only (an echo of one label) : {100 * one_slot:5.1f} per cent likelier')
    line(f'      seven first-out favourites                    : each {100 * first:5.1f} per cent likelier first')

sd_pb = sqrt(0.05 * 0.95)
need_pb = 2 * sd_pb / sqrt(348)
m = 7 * 20 / 35                 # labels of the last main seven that exist in the Powerball barrel, on average
lift = bisect(lambda L: (1 + L) / (20 + m * L) - (0.05 + need_pb), 0.0, 50.0)
line(f'   POWERBALL second barrel: the one pick must hit {0.05 + need_pb:.4f} against 0.0500;')
line(f'      with {m:.0f} echoed labels on average, each must be {100 * lift:5.1f} per cent likelier')

line()
line('3. First out against drawn at all (one ball, one fair draw of k from n)')
line('   a bias at the first exit alone: the ball is (1 + D) times as likely to leave first; later exits fair')
for name, n, k in (('7 of 35', 35, 7), ('7 of 47', 47, 7)):
    v_first = F(1, n) * (1 - F(1, n))
    v_in = F(k, n) * (1 - F(k, n))
    cov = F(1, n) * (1 - F(k, n))
    corr = float(cov) / sqrt(float(v_first * v_in))
    v_only = k * k * v_first - 2 * k * cov + v_in      # variance of (k x first-out less drawn), one draw
    cov_only = k * cov - v_in                          # its covariance with drawn
    s_first = F(1, n)                                  # shift of each mean for one unit of D
    s_in = F(1, n) * (1 - F(k - 1, n - 1))
    s_only = k * s_first - s_in
    z_first, z_in, z_only = (float(s) / sqrt(float(v)) for s, v in
                             ((s_first, v_first), (s_in, v_in), (s_only, v_only)))
    line(f'   {name}: correlation of the first-out and drawn counts {corr:.3f};')
    line(f'      covariance of (k x first less drawn) with drawn {cov_only} (exactly nought)')
    line(f'      sharpness against the drawn count: first-out count {z_first / z_in:.2f} times,'
         f' (k x first less drawn) {z_only / z_in:.2f} times')

line()
line('4. The constant-strength Plackett-Luce score: share of its variance that comes from the exit order')
for name, n, k in (('7 of 35', 35, 7), ('7 of 47', 47, 7)):
    c = [sum(F(1, n - r) for r in range(pos)) for pos in range(1, k + 1)]      # C(1)..C(k)
    drawn = [1 - x for x in c]
    absent = -c[-1]
    mean_drawn = sum(drawn) / k
    total = F(n - k, n) * absent ** 2 + sum(F(1, n) * d ** 2 for d in drawn)
    by_inclusion = F(n - k, n) * absent ** 2 + F(k, n) * mean_drawn ** 2
    line(f'   {name}: total {float(total):.6f}, fixed by drawn-or-not {float(by_inclusion):.6f},'
         f' from the order {float(total - by_inclusion):.6f}'
         f' = {100 * float((total - by_inclusion) / total):.2f} per cent')
