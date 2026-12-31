"""R-062 (PCF): what blind luck gives a forecast of seven main numbers, by arithmetic alone. No draw is read.

Hits: main numbers right. Points: the owner's, as in the study AV (av_games.py): the highest division reached, the lowest worth 1, the next
2 and so on, Division 1 double; a Powerball is taken as matched; Oz Lotto's three supplementaries count towards its divisions.
Run from a_p_r_i_r_DEV with PYTHONPATH=src:src/methods:DB/AV:   python3 -B luck_by_arithmetic.py"""
from math import comb

import av_games

TARGETS = 200

for game in av_games.GAMES.values():
    numbers, more, table, points = game.numbers, game.supplementaries, game.division_table(), game.points_table()
    hits, worth, wins = [0., 0.], [0., 0.], {}
    for right in range(8):
        for also in range(min(more, 7 - right) + 1):
            # of the seven forecast, `right` are among the 7 mains and `also` among the supplementaries, drawn from what is left
            chance = comb(7, right) * comb(numbers - 7, 7 - right) / comb(numbers, 7)
            if more:
                chance *= comb(7 - right, also) * comb(numbers - 14 + right, more - also) / comb(numbers - 7, more)
            division = int(table[right, also])
            wins[division] = wins.get(division, 0.) + chance
            for total, value in ((hits, right), (worth, int(points[division]))):
                total[0] += chance * value
                total[1] += chance * value * value
    print(f'{game.shown}: the chances add up to {sum(wins.values()):.12f}')
    for what, (mean, square) in (('hits', hits), ('points', worth)):
        spread = (TARGETS * (square - mean * mean)) ** .5
        print(f'  {what:<7} a draw {mean:.4f}; in {TARGETS} draws {TARGETS * mean:6.1f}, give or take {spread:.1f}')
    print(f'  points for Divisions 1 to {len(points) - 1}: ' + ' '.join(str(one) for one in points[1:]))
    print(f'  draws in {TARGETS} that win something: {TARGETS * (1 - wins[0]):.1f}; by division: '
          + ', '.join(f'{division}: {TARGETS * chance:.3f}' for division, chance in sorted(wins.items()) if division))
    never = [division for division in range(1, len(points)) if division not in wins]
    print(f'  divisions that cannot come: {", ".join(map(str, never)) or "none"}')
