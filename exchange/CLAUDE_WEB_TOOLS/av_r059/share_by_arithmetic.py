"""AV, R-059 turn 3: how much of the first 50 places must WORST by cost hold in the long run under luck, by arithmetic alone?

Every fixed combination's total has the same variance under luck. So the side whose average swings LESS from history to history must
have the WIDER spread within it (the reviewer's turn 2, section 3). With the swings worked out from the counts (who_chooses_what.py) and
bell curves, this gives each side's long-run share. No draws at all, only those figures. Run: python3 -B <this file>"""
import numpy as np
from scipy.stats import norm

FIRST, HISTORIES, dice = 50, 200_000, np.random.default_rng(20261228)
for name, single, top, worst, together, size in (('POWERBALL', 20.33, 8.5, 7.2, -.62, 500), ('OZLOTTO', 13.47, 4.9, 4.3, -.51, 600)):
    within = [(single ** 2 - swing ** 2) ** .5 for swing in (top, worst)]
    luck = dice.standard_normal((HISTORIES, 2))
    middles = top * luck[:, 0], worst * (together * luck[:, 0] + (1 - together ** 2) ** .5 * luck[:, 1])
    low, high = np.full(HISTORIES, -200.), np.full(HISTORIES, 200.)
    for _ in range(50):                         # the mark above which just 50 of both sides lie, by halving
        mark = (low + high) / 2
        above = [size * norm.sf((mark - middle) / spread) for middle, spread in zip(middles, within, strict=True)]
        many = above[0] + above[1] > FIRST
        low, high = np.where(many, mark, low), np.where(many, high, mark)
    print(f'{name}: spread within TOP {within[0]:.1f}, within WORST {within[1]:.1f}; WORST holds {above[1].mean():.1f} of {FIRST} in the long '
          f'run; 45 or more: WORST in {np.mean(above[1] >= 45):.1%} of histories, TOP in {np.mean(above[1] <= 5):.1%}')
