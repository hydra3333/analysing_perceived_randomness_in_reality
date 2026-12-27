"""Exact fair chances and points of a seven-number forecast, by the owner's scheme of 27 December 2026 (17:53).
Run: python3 -B points_chances.py  at the repository's top"""
import sys
sys.path.insert(0, 'a_p_r_i_r_DEV/src')
from fractions import Fraction
from math import comb, sqrt
from evaluation.divisions import DIVISION_COUNT, division

def points(game, prize):
    top = DIVISION_COUNT[game]
    return 0 if not prize else 2 * top if prize == 1 else top + 1 - prize

for game in ('POWERBALL', 'OZLOTTO'):
    cells = []
    for m in range(8):
        if game == 'POWERBALL':                     # the Powerball taken as won
            cells.append((f'{m} main', Fraction(comb(7, m) * comb(28, 7 - m), comb(35, 7)), division(game, m, powerball_match=1)))
        else:
            for s in range(min(3, 7 - m) + 1):
                if s < 2:
                    chance = sum(Fraction(comb(7, m) * comb(3, k) * comb(37, 7 - m - k), comb(47, 7)) for k in ([0] if s == 0 else range(1, min(3, 7 - m) + 1)))
                    cells.append((f'{m} main' + (', a supplementary' if s else ''), chance, division(game, m, supplementary_matches=s)))
    assert sum(c[1] for c in cells) == 1
    mean = sum(c[1] * points(game, c[2]) for c in cells); square = sum(c[1] * points(game, c[2]) ** 2 for c in cells)
    print(f'{game}: mean points a draw {float(mean):.4f}, spread of one draw {sqrt(square - mean ** 2):.4f}, any win {float(sum(c[1] for c in cells if c[2])):.4f}')
    for words, chance, prize in cells:
        if prize:
            print(f'  {words:26s} division {prize}: {points(game, prize):2d} points, 1 draw in {float(1 / chance):12,.1f}, '
                  f'{100 * float(chance * points(game, prize) / mean):5.1f} in 100 of all points')
