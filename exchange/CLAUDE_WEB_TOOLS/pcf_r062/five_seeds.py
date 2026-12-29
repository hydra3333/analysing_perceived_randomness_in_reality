"""R-062 (PCF), on FAIR INVENTED DRAWS ONLY: the owner's thought of running the grid under five seeds (29 December 2026, 18:09). What does
another seed change, over 200 draws, and what does it cost?

For a spread of settings: the hits of the TOP seven over the last 200 draws, once for each of five seeds, and once more for the five put
together (their catches added up, one ranking). Beside it, how far apart two DIFFERENT settings are. Plain fields; LAST, MOST and LEAST with
each vector, recent and whole; the outer circle at 20 and 60%.   Run as any_angle.py, with the game's name."""
import sys
import time

import numpy as np

import av_games
import av_invented
from any_angle import simulate
from first_pass_grid import FIELDS, PAIRS, launched

SEEDS, TARGETS, CHOSEN = 5, 200, [('outer', 20), ('outer', 60)]


def main(name: str) -> None:
    numbers = av_games.GAMES[name].numbers
    draws = np.array(av_invented.history(av_games.GAMES[name], 1)[0]) - 1
    settings = [(pair, field) for pair in PAIRS for field in CHOSEN]
    hits, same, spent = np.zeros((len(settings), SEEDS + 1)), [], 0.
    for target in range(len(draws) - TARGETS, len(draws)):
        launches, came = launched(name, draws, target), set(draws[target].tolist())
        for row, (pair, field) in enumerate(settings):
            counts = []
            for seed in range(SEEDS):
                begun = time.perf_counter()
                found = simulate(name, *launches[pair], FIELDS[field], False, seed * 10 ** 6 + target)[0]
                counts.append(np.bincount(found.ravel(), minlength=numbers))
                spent += time.perf_counter() - begun
            tops = [set(np.argsort(-one, kind='stable')[:7].tolist()) for one in (*counts, sum(counts))]
            hits[row] += [len(top & came) for top in tops]
            same.append((len(tops[0] & tops[1]), len(tops[0] & tops[5])))
    each, chance = hits[:, :SEEDS], 7 * 7 / numbers
    luck = np.sqrt(TARGETS * chance * (1 - 7 / numbers) * (numbers - 7) / (numbers - 1))
    print(f'FAIR INVENTED DRAWS ONLY. {name}: {len(settings)} settings, {SEEDS} seeds, {TARGETS} draws, 10,000 sevens each. By luck alone '
          f'{TARGETS * chance:.1f} hits, give or take {luck:.1f}')
    apart = each.max(axis=1) - each.min(axis=1)
    print(f'   the same setting under another seed: its hits differ by {each.std(axis=1, ddof=1).mean():.1f} (standard deviation); the '
          f'most and the least of its five: {np.median(apart):.0f} apart in the middling setting, {apart.max():.0f} in the worst')
    print('   the five settings that lean most on the seed (hits by each seed; by the five together):')
    for row in np.argsort(-apart, kind='stable')[:5]:
        print(f'      {" ".join(settings[row][0]):<20} {settings[row][1][0]} {settings[row][1][1]}%: {hits[row].astype(int).tolist()}')
    print(f'   different settings under one seed: {each.std(axis=0, ddof=1).mean():.1f} (standard deviation)')
    print(f'   two seeds agree on {np.mean(same, axis=0)[0]:.2f} of the TOP seven; one seed and the five together on '
          f'{np.mean(same, axis=0)[1]:.2f}')
    print(f'   the best of {len(settings)} settings: {each[:, 0].max():.0f} hits by one seed, {hits[:, 5].max():.0f} by the five together; '
          f'picking the best seed as well: {each.max():.0f}')
    print(f'   {1000 * spent / (len(settings) * TARGETS * SEEDS):.1f} thousandths of a second for each 10,000 sevens, one core of this '
          'cloud machine')


if __name__ == '__main__':
    main(sys.argv[1])
