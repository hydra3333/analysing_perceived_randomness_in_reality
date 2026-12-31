"""R-062 (PCF): what luck gives a forecast, an average and the luckiest of many, BY COUNTING ALONE. Checked on FAIR INVENTED DRAWS ONLY.

It takes the place of the short way (luck_of_the_best.py), which is only near the truth where a rule learns as it goes (joint turn
19; short_way_counterexamples.py). Two things are true of fair draws whatever a rule has learned from the past:
ONE FORECAST   the hits, points or wins of any seven at the next draw have the same known chances. So its total over the targets has too,
               and the chance of a total that high is counted exactly.
THE LUCKIEST   of K forecasts passes a mark by luck no more often than K times one forecast's chance of it, however alike they are.
MANY AT ONCE   an average of forecasts, one less another, ON less OFF: give each number at each target its share w. The total of the
               drawn numbers' shares has the known mean 7 x (mean of w) and the known spread, squared, 7 (N-7) / (N-1) x (variance of w),
               added over the targets. The lead in usual spreads is near a bell curve, not exactly on one: a description, and no test.
Run from a_p_r_i_r_DEV with PYTHONPATH=src:src/methods:DB/AV:<this folder>:   python3 -B luck_by_counting.py [fair histories]"""
import sys
from pathlib import Path

import numpy as np

import av_games
from luck_of_the_best import TARGETS, fair, forecasts

SEARCHED = (1, 138, 276, 552, 1380, 2760)


def one_draw(game: av_games.Game) -> tuple:
    """The chances of 0, 1, 2 ... hits, and of 0, 1, 2 ... points, of any seven at one draw."""
    from math import comb
    numbers, more = game.numbers, game.supplementaries
    hits, points, worth = np.zeros(8), np.zeros(19), game.points_table()[game.division_table()]
    for right in range(8):
        for also in range(min(more, 7 - right) + 1):
            chance = comb(7, right) * comb(numbers - 7, 7 - right) / comb(numbers, 7)
            if more:
                chance *= comb(7 - right, also) * comb(numbers - 14 + right, more - also) / comb(numbers - 7, more)
            hits[right] += chance
            points[worth[right, also]] += chance
    return hits, points


def at_least(chances: np.ndarray, draws: int) -> np.ndarray:
    """[total] -> the chance of that total or a higher one, over so many draws."""
    whole = np.ones(1)
    for _ in range(draws):
        whole = np.convolve(whole, chances)
    return np.cumsum(whole[::-1])[::-1]


def lead(shares: np.ndarray, drawn: np.ndarray) -> np.ndarray:
    """The lead over luck in usual spreads. shares: (targets, figures, numbers); drawn: (targets, numbers)."""
    numbers = drawn.shape[1]
    over = np.einsum('tfn,tn->f', shares, drawn) - 7 * shares.mean(axis=2).sum(axis=0)
    return over / np.sqrt(7 * (numbers - 7) / (numbers - 1) * shares.var(axis=2).sum(axis=0))


def main(histories: int) -> None:
    for name, game in av_games.GAMES.items():
        tails = [at_least(each, TARGETS) for each in one_draw(game)]
        print(f'{name}, {TARGETS} targets. The lowest total that luck gives the best of K no more than 5 times in 100:')
        for what, tail in zip(('hits', 'points'), tails):
            print(f'  {what:<7}' + ''.join(f'  K {k}: {int(np.argmax(k * tail <= .05))}' for k in SEARCHED))
        dice, counted, leads, worth = np.random.default_rng([2027, 1, 2, len(name)]), [], [], game.points_table()[game.division_table()]
        for _ in range(histories):
            history = fair(name, 1, game.draws, dice)[0]
            marks, drawn = forecasts(name, history, dice).astype(np.float64), history[-TARGETS:].astype(np.float64)
            hits, also = np.einsum('trn,tn->tr', marks, drawn), np.zeros((TARGETS, marks.shape[1]))
            if game.supplementaries:
                rest = np.argpartition(np.where(drawn > 0, 2., dice.random(drawn.shape)), game.supplementaries, axis=1)
                more = np.zeros_like(drawn)
                np.put_along_axis(more, rest[:, :game.supplementaries], 1, axis=1)
                also = np.einsum('trn,tn->tr', marks, more)
            points = worth[np.rint(hits).astype(int), np.rint(also).astype(int)]
            rules, last = marks.shape[1], np.vstack([history[-TARGETS - 1:-1]]).astype(np.float64)
            counted.append([min(1, rules * tail[int(round(best))]) for tail, best in
                            zip(tails, (hits.sum(axis=0).max(), points.sum(axis=0).max()))])
            shares = np.stack([marks.mean(axis=1), marks[:, 5] - marks[:, 9], marks[:, 5] - last, marks.mean(axis=1) - last], axis=1)
            leads.append(lead(shares, drawn))
        counted, leads, slack = np.array(counted), np.array(leads), np.sqrt(.05 * .95 / histories)
        print(f'  Checked on {histories} fair histories, {rules} cheap rules that lean on the past. Give or take {100 * slack:.1f} in 100.')
        print(f'  The luckiest called a 5-in-100 event or rarer, in 100 histories: hits {100 * (counted[:, 0] <= .05).mean():.1f}, '
              f'points {100 * (counted[:, 1] <= .05).mean():.1f}')
        for what, each in zip(('the average of all', 'one rule less another', 'one rule less LAST', 'the average less LAST'), leads.T):
            print(f'  {what:<22} lead in usual spreads: mean {each.mean():+.3f}, spread {each.std():.3f}; '
                  f'above 1.645 in {100 * (each > 1.645).mean():.1f}, below -1.645 in {100 * (each < -1.645).mean():.1f} of 100')
        kept = Path(__file__).parent / 'luck_of_the_best_pcf' / f'{name}.csv'
        rows = np.loadtxt(kept, delimiter=',')
        chance = np.minimum(1, 138 * tails[0][np.rint(rows[:, 1]).astype(int)])
        print(f"  PCF's own forecasts, the trial program's {len(rows)} fair histories: the best of the 138 called a 5-in-100 event or "
              f'rarer in {(chance <= .05).sum()} of {len(rows)} (the short way: {(rows[:, 2] <= .05).sum()})\n')


if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 2000)
