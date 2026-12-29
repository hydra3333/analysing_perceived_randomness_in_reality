"""R-062 (PCF), on FAIR INVENTED DRAWS ONLY: the owner's WEIGHTING of the fields by how often a number has come (29 December 2026, 17:53;
first said that morning: "perhaps very slightly weighted"). What does it do?

A number's field is made wider or narrower in proportion: its radius is the setting's radius x (times drawn / the average number's times
drawn), over every draw before the target. His rule stays whole: certain at the centre, straight down to nothing at the edge. Beside it, the
same over the last 25 draws alone. Also a second flight, written apart from fly.c, to check it with fields of different sizes.
Run as any_angle.py; 'check' for the check alone."""
import sys

import numpy as np

import av_games
import av_invented
from any_angle import simulate
from design_questions import BOARDS, boxes
from first_pass_grid import FIELDS, PAIRS, launched


def weights(draws: np.ndarray, numbers: int) -> np.ndarray:
    """Each number's times drawn over the average number's."""
    return np.bincount(draws.ravel(), minlength=numbers) / (draws.size / numbers)


def by_hand(name: str, starts, moves: list, radius: np.ndarray, sevens: int, seed: int) -> np.ndarray:
    """How often each number is caught, wrapped, one direction a particle: every field on each path listed in order, then asked in turn."""
    (rows, cols), place, rng = BOARDS[name], boxes(name), np.random.default_rng(seed)
    copies = np.array([(down * rows, across * cols) for down in range(-12, 13) for across in range(-12, 13)], dtype=float)
    paths = []
    for number, move in zip(starts, moves, strict=True):
        way = np.array(move[0]) / np.hypot(*move[0])
        away = (place[None] + copies[:, None] - place[number]).reshape(-1, 2)
        which, along = np.tile(np.arange(len(place)), len(copies)), away @ way
        off = np.abs(away[:, 0] * way[1] - away[:, 1] * way[0])
        met = np.flatnonzero((along > 1e-9) & (along < 40) & (off < radius[which]) & (np.abs(away).max(axis=1) > 1e-9))
        met = met[np.argsort(along[met], kind='stable')]
        paths.append([(int(which[one]), 1 - off[one] / radius[which[one]]) for one in met])
    caught = np.zeros(len(place))
    for _ in range(sevens):
        used = set()
        for path in paths:
            for number, chance in path:
                if number not in used and rng.random() < chance:
                    used.add(number)
                    break
        caught[list(used)] += 1
    return caught / sevens


def check() -> None:
    """The two flights against each other, fields of different sizes."""
    print('THE CHECK: 40,000 sevens by hand against 400,000 by fly.c; 6 settings a game, fields weighted. The largest difference in how')
    print('often a number is caught, in its own standard errors (about 3 to 4 is what chance gives over so many comparisons):')
    for name in BOARDS:
        draws, worst, compared = np.array(av_invented.history(av_games.GAMES[name], 1)[0]) - 1, 0, 0
        numbers, found = av_games.GAMES[name].numbers, launched(name, draws, len(draws) - 5)
        for pair in (('LAST', 'recent', 'ONWARD'), ('MOST', 'whole', 'BACK'), ('LEAST', 'recent', 'OWN')):
            for field in (('inner', 60), ('outer', 100)):
                radius = FIELDS[field] * weights(draws[len(draws) - 30:len(draws) - 5], numbers)
                hand = by_hand(name, *found[pair], radius, 40000, 5)
                quick = np.bincount(simulate(name, *found[pair], radius, False, 6, tickets=400000)[0].ravel(), minlength=numbers) / 400000
                error = np.sqrt(np.maximum(quick * (1 - quick), 1e-5) * (1 / 40000 + 1 / 400000))
                worst, compared = max(worst, float((np.abs(hand - quick) / error).max())), compared + numbers
        print(f'   {name}: {worst:.1f}, of {compared} compared')


def main(targets: int = 40) -> None:
    print(f'\nFAIR INVENTED DRAWS ONLY. One history a game, the last {targets} targets, all {len(PAIRS) * len(FIELDS)} settings, '
          '10,000 sevens each.')
    for name in BOARDS:
        numbers = av_games.GAMES[name].numbers
        draws, sums, spread = np.array(av_invented.history(av_games.GAMES[name], 1)[0]) - 1, [], []
        for target in range(len(draws) - targets, len(draws)):
            whole, late = weights(draws[:target], numbers), weights(draws[target - 25:target], numbers)
            spread.append((whole.min(), whole.max(), late.min(), late.max()))
            most = set(np.argsort(-whole, kind='stable')[:7].tolist())
            for pair, launch in launched(name, draws, target).items():
                tops, caught = [], []
                for seed, weigh in ((target, 1.), (target + 10 ** 6, 1.), (target, whole), (target, late)):
                    counts = []
                    for radius in FIELDS.values():
                        found = simulate(name, *launch, radius * weigh, False, seed)[0]
                        counts.append(np.bincount(found.ravel(), minlength=numbers))
                    tops.append([set(np.argsort(-one, kind='stable')[:7].tolist()) for one in counts])
                    caught.append(np.mean([one[list(most)].sum() / 10000 for one in counts]))
                sums.append([np.mean([len(a & b) for a, b in zip(tops[0], other, strict=True)]) for other in tops[1:]]
                            + [np.mean([len(one & most) for one in kind]) for kind in (tops[0], tops[2], tops[3])]
                            + [caught[0], caught[2], caught[3]] + [pair[0] == 'MOST' and pair[1] == 'whole'])
        sums, spread = np.array(sums), np.mean(spread, axis=0)
        print(f'{name}: the narrowest and widest field against the plain one: whole history {spread[0]:.2f} to {spread[1]:.2f}; last 25 '
              f'{spread[2]:.2f} to {spread[3]:.2f}')
        itself, weighted, lately = sums[:, :3].mean(axis=0)
        print(f'   the plain TOP seven shares, of 7: with itself by another seed {itself:.2f}; with the weighted {weighted:.2f}; '
              f'weighted by the last 25 {lately:.2f}')
        for label, some in (('settings that start from the most drawn, whole history', sums[:, 9] == 1),
                            ('all the others', sums[:, 9] == 0)):
            m = sums[some].mean(axis=0)
            print(f'   {label}: of the seven most drawn so far, in the TOP: plain {m[3]:.2f}, '
                  f'weighted {m[4]:.2f}, by the last 25 {m[5]:.2f}')


if __name__ == '__main__':
    check()
    if 'check' not in sys.argv:
        main()
