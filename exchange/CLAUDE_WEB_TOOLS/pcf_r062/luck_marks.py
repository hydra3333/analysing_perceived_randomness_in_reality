"""R-062 (PCF): the marks by counting for the searches of the present grid, asked for in joint turn 21, section 4. No draw is read.

For K tickets searched, one score, one period and one tail: the lowest total over 200 draws whose chance for ONE ticket, times K, is 5 in 100
or less. It is an upper bound on luck and not the chance of the winner. A mark that no total reaches is told as such.
Run from a_p_r_i_r_DEV with PYTHONPATH=src:src/methods:DB/AV:<this folder>:   python3 -B luck_marks.py"""
import numpy as np

import av_games
from luck_by_counting import TARGETS, at_least, one_draw

SEARCHED = (1, 108, 276, 552, 1080, 1380, 2760, 3312)

print(f'K:{"":<46}' + ''.join(f'{k:>7,}' for k in SEARCHED))
for name, game in av_games.GAMES.items():
    for what, chances in zip(('main hits', 'points' + (', as if matched' if game.powerball_assumed else ', real divisions')), one_draw(game)):
        tail = at_least(chances, TARGETS)
        reached = [np.flatnonzero((k * tail <= .05) & (tail > 0)) for k in SEARCHED]
        print(f'{name:<10}{what:<38}' + ''.join(f'{int(one[0]) if len(one) else "none":>7}' for one in reached))
