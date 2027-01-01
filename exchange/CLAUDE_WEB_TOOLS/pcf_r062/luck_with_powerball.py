"""R-062 (PCF): what blind luck gives once the Powerball itself is forecast, by counting alone. No draw is read.

A ticket is seven main numbers and one Powerball of 20, both chosen before the draw. Its division is the real one. Points are the owner's:
the lowest division worth 1, the next 2 and so on, Division 1 double. "5 in 100": the lowest total that luck gives the best of K tickets
no more than 5 times in 100, as in luck_by_counting.py.
Run from a_p_r_i_r_DEV with PYTHONPATH=src:src/methods:DB/AV:<this folder>:   python3 -B luck_with_powerball.py"""
from math import comb

import numpy as np

import av_games
from evaluation.divisions import division
from luck_by_counting import TARGETS, at_least

BALLS, SEARCHED = 20, (1, 216, 1080)

points, wins = np.zeros(19), {}
worth = av_games.GAMES['POWERBALL'].points_table()
for right in range(8):
    for also in (0, 1):
        chance = comb(7, right) * comb(28, 7 - right) / comb(35, 7) * (1 / BALLS if also else 1 - 1 / BALLS)
        reached = division('POWERBALL', right, powerball_match=also) or 0
        points[worth[reached]] += chance
        wins[reached] = wins.get(reached, 0) + chance
ball = np.array([1 - 1 / BALLS, 1 / BALLS])
print(f'{TARGETS} targets, seven main numbers and a Powerball forecast; the chances add up to {points.sum():.12f}')
for what, each in (('Powerballs right', ball), ('points, real divisions', points)):
    steps, tail = np.arange(len(each)), at_least(each, TARGETS)
    mean = (each * steps).sum()
    spread = (TARGETS * ((each * steps ** 2).sum() - mean ** 2)) ** .5
    marks = ', '.join(f'K {k}: {int(np.argmax(k * tail <= .05))}' for k in SEARCHED)
    print(f'  {what:<23} {TARGETS * mean:5.1f}, spread {spread:.1f}; 5 in 100: {marks}')
print(f'  draws that win a division: {TARGETS * (1 - wins[0]):.1f}; by division: '
      + ', '.join(f'{one}: {TARGETS * chance:.3f}' for one, chance in sorted(wins.items()) if one))
