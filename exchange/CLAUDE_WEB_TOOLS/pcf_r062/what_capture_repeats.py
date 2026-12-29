"""R-062 (PCF), on FAIR INVENTED DRAWS ONLY: what does a capture rule give back? How it behaves, never how well it forecasts.

Seven particles in exit order. Each starts at the place of the last draw's number of its turn; its step is the last two steps of that
turn, the newer counted twice, over three. Fields exp(-d^2 / 2 w^2) round every number, all of equal strength. EXPOSURE: the mean field along the
path, 50 points. CLOSEST: the field at the path's nearest point. One number is drawn by those weights, then is taken; 1,000 simulated draws a
target; the seven most often taken are the TOP. These settings are for the trial only.  Run as the tools of av_r061."""
import numpy as np

import av_games
import av_invented

BOARDS, TICKETS, TARGETS = {'POWERBALL': (7, 5), 'OZLOTTO': (7, 7)}, 1000, 100


def fields(start, step, at, wide: float) -> dict:
    """{rule: (7, numbers) weights}."""
    along = start[:, None] + (np.arange(50)[:, None] + .5) / 50 * step[:, None]
    exposure = np.exp(-((along[:, :, None] - at) ** 2).sum(axis=3) / 2 / wide ** 2).mean(axis=1)
    away, length = at - start[:, None], np.maximum((step ** 2).sum(axis=1), 1e-12)[:, None]
    part = np.clip((away * step[:, None]).sum(axis=2) / length, 0, 1)
    near = ((away - part[:, :, None] * step[:, None]) ** 2).sum(axis=2)
    end = ((at - (start + step)[:, None]) ** 2).sum(axis=2)
    return {'exposure': exposure, 'closest': np.exp(-near / 2 / wide ** 2), 'the end of the path only': np.exp(-end / 2 / wide ** 2),
            'no path: round the start': np.exp(-(away ** 2).sum(axis=2) / 2 / wide ** 2)}


def capture(weights, chances) -> np.ndarray:
    """(tickets, 7): who is taken by whom, one after another, no number twice."""
    free, taken = np.ones((len(chances), weights.shape[1])), np.empty((len(chances), 7), dtype=int)
    for turn in range(7):
        reach = np.cumsum(np.maximum(weights[turn], 1e-300) * free, axis=1)
        taken[:, turn] = (reach < chances[:, turn, None] * reach[:, -1:]).sum(axis=1)
        free[np.arange(len(chances)), taken[:, turn]] = 0
    return taken


print('Of the seven most often taken: how many are the last draw\'s; how many the two rules share; and how often a particle is')
print('caught where it started. (By luck a seven shares 1.40 with the last draw in Powerball, 1.04 in Oz Lotto.)')
for name, (rows, cols) in BOARDS.items():
    game = av_games.GAMES[name]
    at = np.stack([np.arange(game.numbers) // cols, np.arange(game.numbers) % cols], axis=1).astype(float)
    for wide in (.5, 1., 2.):
        kept = {}
        for history in (1, 2):
            mains, rng = np.array(av_invented.history(game, history)[0]) - 1, np.random.default_rng(history)
            for target in range(len(mains) - TARGETS, len(mains)):
                old, mid, new = at[mains[target - 3:target]]
                chances = rng.random((TICKETS, 7))
                last = set(mains[target - 1])
                tops = {}
                for rule, weights in fields(new, (mid - old + 2 * (new - mid)) / 3, at, wide).items():
                    taken = capture(weights, chances)
                    tops[rule] = set(np.argsort(-np.bincount(taken.ravel(), minlength=game.numbers), kind='stable')[:7])
                    kept.setdefault(rule, []).append((len(tops[rule] & last), len(tops[rule] & tops['exposure']),
                                                      (taken == mains[target - 1]).mean()))
        print(f'{name} {rows}x{cols}, fields {wide} of a box wide, {2 * TARGETS} targets')
        for rule, one in kept.items():
            mean = np.mean(one, axis=0)
            print(f'   {rule:<26} like the last draw {mean[0]:.2f} of 7;  shared with exposure {mean[1]:.2f};  '
                  f'caught at the start {100 * mean[2]:.0f}%')
