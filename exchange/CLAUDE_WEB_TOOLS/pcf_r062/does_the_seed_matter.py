"""R-062 (PCF), on FAIR INVENTED DRAWS ONLY: two seeds, the same draws: how alike are the two TOPs, by how many sevens are simulated?
Launch HABIT, wrapped, chance 100% at the centre to 0% at the radius (radii_and_launches.py).   Run as that file."""
import numpy as np

import av_games
import av_invented
import radii_and_launches as trial

draws = np.array(av_invented.history(av_games.GAMES[trial.GAME], 1)[0]) - 1
print('Powerball, 20 targets of a fair history: numbers that the TOP sevens of two seeds share, of 7')
for tenth in (2, 5, 10):
    said = []
    for sevens in (1000, 10000, 50000):
        shared, trial.TICKETS = [], sevens
        for target in range(434, 454):
            starts, moves = trial.launches(draws, target)['HABIT']
            tops = [np.argsort(-np.bincount(trial.simulate(starts, moves, trial.OUTER * tenth / 10, 'WRAPPED',
                                                           np.random.default_rng([seed, target]))[0].ravel(), minlength=35))[:7]
                    for seed in (1, 2)]
            shared.append(len(set(tops[0].tolist()) & set(tops[1].tolist())))
        said.append(f'{sevens:,} sevens {np.mean(shared):.2f}')
    print(f'  radius {10 * tenth:3d}%: ' + '; '.join(said))
