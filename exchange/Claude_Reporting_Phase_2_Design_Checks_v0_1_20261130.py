"""The checks behind the reporting phase 2 design (candidate v0.1, 30 November 2026).

What this file is for
    exchange/Claude_Reporting_Phase_2_Design_v0_1_20261130.md states figures in its sections 2, 7 and 8. This
    script makes every one of them, so that the reviewer can read how each was obtained and anyone can make them
    again. It is fair-draw arithmetic and simulation only: it reads no draw result and no stored record, and it
    is not part of the living system (nothing imports it; it is never installed in a tree).

How to run it
    From a_p_r_i_r_DEV, with the tree's own packages (NumPy and SciPy):
        set PYTHONPATH=src;src\\methods        (on Linux: PYTHONPATH=src:src/methods)
        python -B ..\\exchange\\Claude_Reporting_Phase_2_Design_Checks_v0_1_20261130.py
    It takes two to three minutes and prints its figures section by section. The simulations use fixed seeds, so
    the same NumPy gives the same figures.

Which of the project's own modules it uses
    reporting.fair_laws     the game's exact division chances (read only)
"""
import itertools
import time
from fractions import Fraction
from math import comb, sqrt

import numpy as np
from scipy.stats import beta, binom, norm

from reporting import fair_laws

# The upper tail of 3 sigma, the level MR16's threshold k_3 is set at (R3 17.6, MR16).
THREE_SIGMA_TAIL = norm.sf(3.0)
# Each game: the size of its main barrel, the length of R3's default window, and the scored draws of today.
GAMES = (('POWERBALL', 35, 291, 449), ('OZLOTTO', 47, 220, 236))


def chance_of_main_hits_at_least(barrel: int, hits: int) -> Fraction:
    """The fair chance that a ticket of 7 has at least `hits` of the 7 main numbers drawn from `barrel`."""
    return sum(Fraction(comb(7, m) * comb(barrel - 7, 7 - m), comb(barrel, 7)) for m in range(hits, 8))


def hit_rate_line(name: str, draws: int, chance) -> str:
    """One line of MR16's reference table: the expectation, k_3, the threshold ratio and the two powers."""
    chance = float(chance)
    k_3 = next(k for k in range(draws + 2) if binom.sf(k - 1, draws, chance) <= THREE_SIGMA_TAIL)
    power = [binom.sf(k_3 - 1, draws, min(1.0, factor * chance)) for factor in (1.5, 2.0)]
    return (f'  {name:26s} n={draws:4d} expected={draws * chance:9.4f} k_3={k_3:3d} '
            f'ratio={k_3 / (draws * chance):10.2f} power at 1.5x={power[0]:.2f} at 2x={power[1]:.2f}')


def check_hit_rates() -> None:
    """Section 8 item 1: R3's MR16 reference table, and the same for today's histories."""
    print('1. MR16: thresholds and power')
    for game_id, barrel, window, today in GAMES:
        laws = fair_laws.laws_of_game(game_id)
        for draws in (window, today):
            print(hit_rate_line(f'{game_id} any prize', draws, 1 - laws.no_prize))
            for hits in (2, 3, 4):
                print(hit_rate_line(f'{game_id} {hits}+ main', draws, chance_of_main_hits_at_least(barrel, hits)))
            if laws.powerball is not None:
                print(hit_rate_line(f'{game_id} Powerball hit', draws, laws.powerball))
    successes, draws = 60, 449
    print(f'  Clopper-Pearson 95% for {successes} in {draws}: {beta.ppf(0.025, successes, draws - successes + 1):.5f} '
          f'to {beta.ppf(0.975, successes + 1, draws - successes):.5f}')


def check_yardsticks() -> None:
    """Section 7: the yardsticks before and after phase 2."""
    print('2. Yardsticks')
    for name, tests in (('Powerball now', 80 * 23), ('Powerball after', 80 * 26 + 40 * 10),
                        ('Oz Lotto now', 80 * 16), ('Oz Lotto after', 80 * 19 + 40 * 5)):
        print(f'  {name}: {tests} tests, the game both ends {norm.isf(0.05 / (2 * tests)):.3f}')
    for size in (40, 80):
        print(f'  a list of {size}: typical first {norm.isf(1 - 0.5 ** (1 / size)):.3f}, one end '
              f'{norm.isf(0.05 / size):.3f}, both ends {norm.isf(0.05 / (2 * size)):.3f}')


def law_of_sum(values, count: int) -> dict:
    """The exact law of the sum of `count` of these whole values drawn without replacement: {sum: how many of
    the equally likely choices give it}, by a counting table."""
    table = [dict() for _ in range(count + 1)]
    table[0][0] = 1
    for value in values:
        for taken in range(count - 1, -1, -1):
            for total, ways in list(table[taken].items()):
                table[taken + 1][total + value] = table[taken + 1].get(total + value, 0) + ways
    return table[count]


def power_of_law(one_draw: np.ndarray, draws: int) -> np.ndarray:
    """The law of the total of `draws` independent repeats of a one-draw law on consecutive whole values."""
    total = np.array([1.0])
    for _ in range(draws):
        total = np.convolve(total, one_draw)
    return total


def check_rank_position() -> None:
    """Section 8 items 2 to 4: MR5's variance formula, the exact law on the frozen order, the normal figure."""
    print('3. MR5')
    twice_mid_ranks = [2, 2, 6, 6, 6, 9, 9, 15, 17]
    size, taken = len(twice_mid_ranks), 3
    sums = [sum(choice) for choice in itertools.combinations(twice_mid_ranks, taken)]
    mean = Fraction(sum(sums), len(sums))
    variance = Fraction(sum(s * s for s in sums), len(sums)) - mean ** 2
    population_mean = Fraction(sum(twice_mid_ranks), size)
    population_variance = Fraction(sum(r * r for r in twice_mid_ranks), size) - population_mean ** 2
    print(f'  variance formula: enumerated {mean}, {variance}; formula {taken * population_mean}, '
          f'{taken * Fraction(size - taken, size - 1) * population_variance}')
    for _, barrel, _, draws in GAMES:
        law = law_of_sum(range(1, barrel + 1), 7)
        low, high = min(law), max(law)
        one = np.array([law.get(s, 0) for s in range(low, high + 1)], dtype=float) / comb(barrel, 7)
        mean = sum(Fraction(s * ways, comb(barrel, 7)) for s, ways in law.items())
        variance = sum(Fraction(s * s * ways, comb(barrel, 7)) for s, ways in law.items()) - mean ** 2
        started = time.time()
        total = power_of_law(one, draws)
        took = time.time() - started
        grid = np.arange(len(total)) + draws * low
        centre, spread = draws * float(mean), sqrt(draws * float(variance))
        ratios = ', '.join(f'Z={z}: {total[grid <= centre - z * spread].sum() / norm.sf(z):.3f}' for z in (2, 3, 4))
        print(f'  frozen order, {barrel} numbers: mean rank {mean / 7}, spread of the mean {sqrt(variance) / 7:.4f}; '
              f'power {draws} took {took:.1f} s; exact tail over normal tail: {ratios}')
    twice_mid_ranks, place = [], 0
    for group in (3, 12, 20):
        twice_mid_ranks += [2 * place + group + 1] * group
        place += group
    law = law_of_sum(twice_mid_ranks, 7)
    low, high = min(law), max(law)
    values = np.arange(low, high + 1)
    one = np.array([law.get(s, 0) for s in values], dtype=float) / comb(35, 7)
    mean = float((values * one).sum())
    variance = float((values ** 2 * one).sum()) - mean ** 2
    for draws in (30, 100, 449):
        total = power_of_law(one, draws)
        grid = np.arange(len(total)) + draws * low
        centre, spread = draws * mean, sqrt(draws * variance)
        ratios = '; '.join(f'Z={z}: good end {total[grid <= centre - z * spread].sum() / norm.sf(z):.3f}, bad end '
                           f'{total[grid >= centre + z * spread].sum() / norm.sf(z):.3f}' for z in (2, 3, 4))
        print(f'  mid-ranks with ties 3/12/20, {draws} draws, exact tail over normal tail: {ratios}')


def check_discounted_gain() -> None:
    """Section 8 item 5: MR10's moments formula and how far its normal figure is from the truth."""
    print('4. MR10')
    random = np.random.default_rng(7)
    for barrel, draws in ((35, 449), (47, 236), (35, 30)):
        weights = 1.0 / np.log2(1.0 + np.arange(1, barrel + 1))
        expected = 7 / barrel * weights.sum()
        variance = 7 * (barrel - 7) / (barrel - 1) * weights.var()
        pool = weights[np.argsort(random.random((3_000_000, barrel)), axis=1)[:, :7]].sum(axis=1)
        skewness = ((pool - pool.mean()) ** 3).mean() / pool.std() ** 3
        histories, batch = 600_000, 50_000
        shown = np.empty(histories)
        for start in range(0, histories, batch):
            picks = pool[random.integers(0, len(pool), (batch, draws))]
            shown[start:start + batch] = (picks.sum(axis=1) - draws * expected) / sqrt(draws * variance)
        high, low = (shown >= 3.0).mean(), (shown <= -3.0).mean()
        print(f'  {barrel} numbers, {draws} draws: formula mean {expected:.5f} variance {variance:.5f}; simulated '
              f'{pool.mean():.5f} {pool.var():.5f}; one-draw skewness {skewness:+.3f}')
        print(f'    shown Z >= 3: {high / norm.sf(3.0):.2f} times the normal chance (truly Z {norm.isf(high):.2f}); '
              f'shown Z <= -3: {low / norm.sf(3.0):.2f} times (truly Z {-norm.isf(low):.2f})')
    for barrel in (35, 47):
        mid_rank = (barrel + 1) / 2
        print(f'  {barrel} numbers: fair gain a draw with every number tied {7 / np.log2(1 + mid_rank):.3f}')


def check_top_against_worst() -> None:
    """Section 8 item 6: the one-draw law of D, TOP's main hits less WORST's."""
    print('5. MR11')
    for barrel in (35, 47):
        law = {}
        for top in range(8):
            for worst in range(8 - top):
                chance = Fraction(comb(7, top) * comb(7, worst) * comb(barrel - 14, 7 - top - worst), comb(barrel, 7))
                law[top - worst] = law.get(top - worst, 0) + chance
        top_wins = sum(chance for difference, chance in law.items() if difference > 0)
        worst_wins = sum(chance for difference, chance in law.items() if difference < 0)
        print(f'  {barrel} numbers: TOP wins {float(top_wins):.6f}, WORST wins {float(worst_wins):.6f}, '
              f'tie {float(law[0]):.6f}; equal: {top_wins == worst_wins}')


if __name__ == '__main__':
    check_hit_rates()
    check_yardsticks()
    check_rank_position()
    check_discounted_gain()
    check_top_against_worst()
