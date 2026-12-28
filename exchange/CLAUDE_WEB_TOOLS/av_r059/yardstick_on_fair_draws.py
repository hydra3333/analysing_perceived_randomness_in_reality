"""A PILOT, SUPERSEDED on 29 December 2026 by ../av_yardstick/yardstick.py, whose marks are counted from 999 fair histories. The 1.96
printed here is a normal curve's, and nothing here shows how often a real effect would be found (the reviewer's turn 4).

AV, R-059 turn 3: the reviewer's yardstick "does it choose better than LAST?", tried on FAIR INVENTED DRAWS ONLY, to see what it could
and could not find. The drawn history has NOT been looked at in this way, and this program cannot read it.

At each target, r of the last draw's seven came again. A forecast with a of those seven and 7 - a others expects, by luck and knowing r,
a r / 7 + (7 - a)(7 - r) / (N - 7) hits. What it gets beyond that, added over the draws and divided by the root of the variances
added, is its CHOICE SCORE: about 0 give or take 1 under luck, and exactly 0 for LAST itself. Two statistics:
  the best: the highest choice score of all the TOPs;  the crowd: the choice score of all the TOPs' average.
Run from a_p_r_i_r_DEV: PYTHONPATH=src:src/methods:DB/system:DB/AV python3 -B <this file> <how many histories>"""
import sys
from multiprocessing import Pool

import numpy as np

import av_games
import av_invented
import av_walk


def beyond(weights: np.ndarray, drawn: np.ndarray, last: np.ndarray) -> tuple:
    """(hits beyond luck by draw, their variance by draw) for weights (draws, ..., numbers): 1 for chosen, or a share."""
    gained, variance = 0., 0.
    for pool in (last, ~last):
        size, came = pool.sum(axis=1), (drawn & pool).sum(axis=1)
        shape = (-1,) + (1,) * (weights.ndim - 2)
        inside = np.where(pool.reshape(len(pool), *(1,) * (weights.ndim - 2), -1), weights, 0)
        mean = inside.sum(axis=-1) / size.reshape(shape)
        spread = (inside ** 2).sum(axis=-1) - size.reshape(shape) * mean ** 2
        gained = gained + np.einsum('d...n,dn->d...', inside, drawn.astype(float)) - mean * came.reshape(shape)
        variance = variance + spread * (came * (1 - came / size) / (size - 1)).reshape(shape)
    return gained, variance


def one(asked) -> tuple:
    """(best choice score, the crowd's, LAST's hits, the root of the variance of one TOP on average, of the crowd, the best hits; how many
    combinations are LAST at every draw, at more than half the draws; the share of all TOPs that are LAST; that root for the best)."""
    game, number = av_games.GAMES[asked[0]], asked[1]
    mains, more = av_invented.history(game, number)
    held, first = [], av_games.FIRST_TARGET_PLACE

    def keep(place, found):
        """Keep one combination's sevens, as marks."""
        if place is not None:
            mark = np.zeros((len(found.given), game.numbers), dtype=np.float32)
            np.put_along_axis(mark, found.given, 1, axis=1)
            held.append(mark)
    whole = av_walk.walk(game, mains, more, with_worst=False, keep=keep)
    marks = np.stack(held, axis=1)
    drawn, last = np.zeros((2, len(marks), game.numbers), dtype=bool)
    np.put_along_axis(drawn, np.array(mains[first:]) - 1, True, axis=1)
    np.put_along_axis(last, np.array(mains[first - 1:-1]) - 1, True, axis=1)
    gained, variance = (part.sum(axis=0) for part in beyond(marks, drawn, last))
    crowd, about = (part.sum() for part in beyond(marks.mean(axis=1, dtype=float), drawn, last))
    moves = variance > 1e-9                  # one that repeats LAST at every draw has nothing to be judged by
    same = (marks * last[:, None, :]).sum(axis=2) == 7
    scores = gained[moves] / variance[moves] ** .5
    return (scores.max(), crowd / about ** .5, (drawn & last).sum(), (variance ** .5).mean(), about ** .5, whole.top.hits.sum(axis=1).max(),
            (~moves).sum(), (same.mean(axis=0) > .5).sum(), same.mean(), variance[moves][scores.argmax()] ** .5)


if __name__ == '__main__':
    many = int(sys.argv[1])
    print(f'FAIR INVENTED histories 1 to {many}; no real draw')
    with Pool(2) as pool:
        for name, game in av_games.GAMES.items():
            asked = [(name, number) for number in range(1, many + 1)]
            best, crowd, last, single, about, hits, never, half, same, root = np.array(pool.map(one, asked, chunksize=1)).T
            usual = 49 / game.numbers * (game.draws - av_games.FIRST_TARGET_PLACE)
            mark, high = np.quantile(best, .975), np.quantile(hits, .975)
            print(f'\n{name}: {usual:.0f} hits are usual')
            print(f'  the crowd: mean {crowd.mean():+.2f}, spread {crowd.std(ddof=1):.2f} (0 and 1 are due); one unit is '
                  f'{about.mean():.1f} hits')
            print(f'     a mark of 1.96 needs {1.96 * about.mean():.0f} hits beyond luck in the average of all: '
                  f'{1.96 * about.mean() / usual:.1%} more than usual')
            print(f'  the best: usually {np.median(best):.2f}; 1 history in 40 reaches {mark:.2f}; one unit is {single.mean():.1f} '
                  f'hits on average, {root.mean():.1f} for the combination that was best')
            print(f'     that mark needs about {mark * single.mean():.0f} hits beyond luck in one combination: '
                  f'{mark * single.mean() / usual:.0%} more than usual')
            print(f'  for comparison, the first real run\'s question: 1 history in 40 has a best of {high:.0f} hits, '
                  f'{high / usual - 1:.0%} above usual')
            print('  correlation with LAST\'s hits: ' + ', '.join(f'{what} {np.corrcoef(part, last)[0, 1]:+.2f}' for what, part in (
                ('the crowd', crowd), ('the best', best), ('best hits', hits))) + f' (give or take {1 / many ** .5:.2f})')
            print(f'  combinations that are LAST itself: at every draw {never.mean():.1f}, at more than half of them {half.mean():.1f}; '
                  f'of all TOP forecasts {same.mean():.1%}', flush=True)
