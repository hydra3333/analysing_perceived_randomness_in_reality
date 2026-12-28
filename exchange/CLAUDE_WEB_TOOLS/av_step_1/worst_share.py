"""AV: how often do the WORSTs fill the first 50 places of the ranking in PURE CHANCE? INVENTED DRAWS ONLY.

The owner asked on 28 December 2026, before the first real run, whether the WORSTs' hold on the first places in invented
history 1 could be a fault in the recording or the report. For each of the first fair histories this ranks TOP with WORST
by cost, 500 or 600 entries each, as part 11 of the report does, and counts the WORSTs among the first 50 (those level at
the 50th place share what is left). Beside it: how far each whole group's average lies from what any seven must get.
A first look for the talk on R-059, and not an answer to it.
Run from a_p_r_i_r_DEV: PYTHONPATH=src:src/methods:DB/system:DB/AV python3 -B <this file> <how many histories>"""
import sys
from multiprocessing import Pool

import numpy as np

import av_games
import av_invented
import av_rules
import av_walk

FIRST = 50


def share(top, worst) -> float:
    """How many of the first 50 of both groups together are of the second."""
    both, second = np.concatenate([top, worst]), np.repeat([False, True], [len(top), len(worst)])
    mark = np.sort(both)[-FIRST]
    above, level = both > mark, both == mark
    return second[above].sum() + (FIRST - above.sum()) * second[level].mean()


def one(asked) -> tuple:
    """(share by hits, share by points, TOP's average hits, WORST's, the spread within TOP, within WORST) of a history."""
    game, number = av_games.GAMES[asked[0]], asked[1]
    whole = av_walk.walk(game, *av_invented.history(game, number))
    cost = whole.worst[av_walk.WORST_RULES[0]]
    hits, points = ([getattr(scores, what).sum(axis=1) for scores in (whole.top, cost)] for what in ('hits', 'points'))
    return share(*hits), share(*points), hits[0].mean(), hits[1].mean(), hits[0].std(), hits[1].std()


if __name__ == '__main__':
    many = int(sys.argv[1])
    print(f'WORST rule: {av_walk.WORST_RULES[0]}; fair histories 1 to {many} of each game; no real draw')
    with Pool(2) as pool:
        for name, game in av_games.GAMES.items():
            found = np.array(pool.map(one, [(name, number) for number in range(1, many + 1)], chunksize=1))
            must = 49 / game.numbers * (game.draws - av_games.FIRST_TARGET_PLACE)     # 7 chosen x 7 drawn / numbers
            print(f'\n{name}: any seven must average {must:.1f} hits')
            print(f'  over all of them: TOP {found[:, 2].mean():.1f}, WORST {found[:, 3].mean():.1f}')
            print(f'  history 1: {found[0, 0]:.0f} of the first {FIRST} by hits are WORST, {found[0, 1]:.0f} by points')
            for at, what in enumerate(('hits', 'points')):
                part = found[:, at]
                print(f'  by {what}: WORST holds {part.mean():.1f} of {FIRST} on average; 45 or more in {np.mean(part >= 45):.0%} of histories, '
                      f'40 or more in {np.mean(part >= 40):.0%}, 11 to 39 in {np.mean((part > 10) & (part < 40)):.0%}, 10 or fewer in '
                      f'{np.mean(part <= 10):.0%}, 5 or fewer in {np.mean(part <= 5):.0%}')
            size = len(av_rules.settings(game.numbers))
            print(f'  a whole group\'s average moves from history to history by {found[:, 2].std():.1f} (TOP) and {found[:, 3].std():.1f} '
                  f'(WORST); if its {size} combinations were independent, it would be by about {found[:, 4].mean() / size ** .5:.1f}')
            print(f'  the two groups\' averages have a correlation of {np.corrcoef(found[:, 2], found[:, 3])[0, 1]:.2f}', flush=True)
