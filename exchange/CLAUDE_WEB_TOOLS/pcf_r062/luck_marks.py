"""R-062 (PCF): the marks by counting for the searches of the present grid, asked for in joint turns 21 and 23. No draw is read.

For K tickets searched, one score, one period and one tail: the lowest total over 200 draws whose chance for ONE ticket, times K, is 5 in
100 or less. It is an upper bound on luck and not the chance of the winner. A mark that no total reaches is told as such.
K: 108 the weighted settings with a direction from history; 276 all settings; 1,380 with the seed; 552 and 2,760 TOP and WORST of these;
3,312 all that B makes, pooled and by seed; 6,072 A and B searched together.
Run from a_p_r_i_r_DEV with PYTHONPATH=src:src/methods:DB/AV:<this folder>:   python3 -B luck_marks.py"""
from math import comb

import numpy as np

import av_games
from evaluation.divisions import division
from luck_by_counting import TARGETS, at_least, one_draw

SEARCHED = (1, 108, 276, 552, 1080, 1380, 2760, 3312, 6072)


def line(name: str, what: str, chances: np.ndarray) -> None:
    tail = at_least(chances, TARGETS)
    reached = [np.flatnonzero((k * tail <= .05) & (tail > 0)) for k in SEARCHED]
    print(f'{name:<10}{what:<38}' + ''.join(f'{int(one[0]) if len(one) else "none":>7}' for one in reached))


print(f'K:{"":<46}' + ''.join(f'{k:>7,}' for k in SEARCHED))
for name, game in av_games.GAMES.items():
    for what, chances in zip(('main hits', 'points, ' + ('as if matched' if game.powerball_assumed else 'real divisions')), one_draw(game)):
        line(name, what, chances)
worth, points = av_games.GAMES['POWERBALL'].points_table(), np.zeros(19)
for right in range(8):                                     # seven main numbers of 35 and, apart from them, one Powerball of 20
    for also in (0, 1):
        chance = comb(7, right) * comb(28, 7 - right) / comb(35, 7) * (1 / 20 if also else 19 / 20)
        points[worth[division('POWERBALL', right, powerball_match=also) or 0]] += chance
line('POWERBALL', 'points, real divisions', points)
line('POWERBALL', 'Powerballs right', np.array([19 / 20, 1 / 20]))
