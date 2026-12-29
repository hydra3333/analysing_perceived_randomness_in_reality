"""R-062 (PCF), on FAIR INVENTED DRAWS ONLY: is the owner's weighting (29 December 2026, 19:27) slight all the way through the 200 draws?

"by ranking calculated % increase/decrease of observed number of times drawn vs expected average from real draws to that point (or some
fraction of that percentage, "prior drawn luck" or something)". A number's circle is made wider or narrower by:
FULL       the whole of that percentage
GROWING    the part n / (n + 100) of it, n being the draws so far: little history, little weight. The same as giving every number a head
           start of 100 draws at exactly the average
HALF       half of it, always
At the first 20 and the last 20 of the 200 draws; every start and vector, outer circle, 20 and 60%.   Run as any_angle.py."""
import numpy as np

import av_games
import av_invented
from any_angle import simulate
from design_questions import BOARDS
from first_pass_grid import FIELDS, launched
from weighted_fields import weights

KINDS = {'FULL': lambda n: 1., 'GROWING': lambda n: n / (n + 100), 'HALF': lambda n: .5}


def main() -> None:
    print('FAIR INVENTED DRAWS ONLY. How much each kind changes the circles (a typical number; the narrowest and widest) and how many of '
          'the\nTOP seven it changes. Another seed alone changes about 0.2 of the seven. Circles: 60 invented histories; TOP: one history.')
    for name in BOARDS:
        numbers = av_games.GAMES[name].numbers
        histories = [np.array(av_invented.history(av_games.GAMES[name], one)[0]) - 1 for one in range(1, 61)]
        total, draws = len(histories[0]), histories[0]
        for label, targets in (('first 20', range(total - 200, total - 180)), ('last 20', range(total - 20, total))):
            middle = targets[10]
            print(f'{name}, the {label} of the 200 draws ({targets[0]} to {targets[-1]} draws to count):')
            changed = {kind: [] for kind in KINDS}
            for target in targets:
                weigh = weights(draws[:target], numbers)
                for launch in launched(name, draws, target).values():
                    for field in (('outer', 20), ('outer', 60)):
                        tops = []
                        for part in (0., *(kind(target) for kind in KINDS.values())):
                            found = simulate(name, *launch, FIELDS[field] * (1 + part * (weigh - 1)), False, target)[0]
                            tops.append(set(np.argsort(-np.bincount(found.ravel(), minlength=numbers), kind='stable')[:7].tolist()))
                        for kind, top in zip(KINDS, tops[1:], strict=True):
                            changed[kind].append(7 - len(top & tops[0]))
            for kind, part in KINDS.items():
                sizes = np.array([1 + part(middle) * (weights(one[:middle], numbers) - 1) for one in histories])
                print(f'   {kind:<8} a typical circle {100 * sizes.std():.0f}% wider or narrower; from {sizes.min(axis=1).mean():.2f} to '
                      f'{sizes.max(axis=1).mean():.2f} of the plain size; changes {np.mean(changed[kind]):.2f} of the TOP seven')


if __name__ == '__main__':
    main()
