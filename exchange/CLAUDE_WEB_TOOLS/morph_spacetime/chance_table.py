# What pure chance gives one Oz Lotto ticket of seven numbers: main matches and prize divisions.
# Exact arithmetic on the game's rules, using the project's own division module read-only
# (a_p_r_i_r_DEV/src/evaluation/divisions.py). Reads no draw. For the owner's question of 18 December 2026.
# Run from the repository's top folder: python -I -B exchange/CLAUDE_WEB_TOOLS/morph_spacetime/chance_table.py
import sys
from fractions import Fraction
from math import comb
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'a_p_r_i_r_DEV' / 'src'))
from evaluation import divisions as dv

G, N, K = dv.OZLOTTO, 47, 7
total = comb(N, K)
print(f'Oz Lotto, one ticket of {K} numbers against {K} drawn from {N}: {total:,} equally likely outcomes')
print('Main numbers matched (supplementaries aside):')
mean = Fraction(0)
for m in range(K + 1):
    ways = comb(K, m) * comb(N - K, K - m)
    p = Fraction(ways, total)
    mean += m * p
    print(f'   {m} matched: {100 * float(p):9.5f} per cent   (1 draw in {float(1 / p):,.1f})')
print(f'   average matched a draw: {float(mean):.4f} (= 49/47)')
counts = dv.division_outcome_counts(G)
print('Prize divisions (the project\'s rules; a ticket wins at most one, the highest it qualifies for):')
won = 0
for d, c in enumerate(counts, start=1):
    won += c
    print(f'   division {d}: {100 * c / total:9.5f} per cent   (1 draw in {total / c:,.1f})')
print(f'   any prize: {100 * won / total:.3f} per cent (1 draw in {total / won:.1f});'
      f' no prize: {100 * (1 - won / total):.3f} per cent')
print('In 220 scored draws, chance expects about:')
print(f'   {220 * float(mean):.0f} main matches in all; {220 * won / total:.1f} draws with any prize;'
      f' {220 * counts[5] / total:.1f} division 6; {220 * counts[6] / total:.1f} division 7;'
      f' {220 * sum(counts[:5]) / total:.2f} of divisions 1 to 5 together')
