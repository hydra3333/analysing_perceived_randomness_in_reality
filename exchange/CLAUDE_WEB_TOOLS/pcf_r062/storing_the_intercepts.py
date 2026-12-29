"""R-062 (PCF), on FAIR INVENTED DRAWS ONLY: what would it take to KEEP every circle a path clips, its chance, and what happened there?
The owner, 29 December 2026, 19:46: "it's a bit like evidence for a replay where the random number generator need not be consulted and
perhaps that data be subject to future analysis (eg how many probability intercepts occurred and for bins of them how many in each bin
occurred how eg yes it was captured or not it was not captured)".

TALLIES: with one direction a particle, all its simulated sevens fly the same path, so one line a circle holds everything counted there:
asked, caught (by each of the five seeds), and passed because that number was already taken. This script makes them, checks them, rebuilds
the ranking from them alone, and measures their size.   Run as any_angle.py."""
import os
import sqlite3
import tempfile

import numpy as np

import av_games
import av_invented
from any_angle import simulate
from design_questions import BOARDS, boxes
from first_pass_grid import FIELDS, PAIRS, launched
from weighted_fields import weights

SEVENS = 50000


def path(name: str, number: int, move, radius: np.ndarray, reach: float) -> np.ndarray:
    """The circles a path clips, in order, as far as reach boxes: number, boxes flown, distance off the centre (part of the radius)."""
    (rows, cols), place, way = BOARDS[name], boxes(name), np.array(move) / np.hypot(*move)
    laps = [int(np.ceil((reach + 2) / size)) + 1 for size in (rows, cols)]
    copies = np.array([(down * rows, across * cols) for down in range(-laps[0], laps[0] + 1) for across in range(-laps[1], laps[1] + 1)])
    middle = way * reach / 2
    away = (place[None] + copies[:, None] - place[number]).reshape(-1, 2)
    which = np.tile(np.arange(len(place)), len(copies))
    near = np.hypot(*(away - middle).T) < reach / 2 + 3
    away, which = away[near], which[near]
    along, off = away @ way, np.abs(away[:, 0] * way[1] - away[:, 1] * way[0]) / np.maximum(radius[which], 1e-12)
    met = np.flatnonzero((along > 1e-9) & (along < reach) & (off < 1) & (np.abs(away).max(axis=1) > 1e-9))
    met = met[np.argsort(along[met], kind='stable')]
    return np.stack([which[met], along[met], off[met]], axis=1)


def tallied(name: str, starts, moves: list, radius: np.ndarray, sevens: int, rng) -> tuple:
    """((sevens, 7) numbers; rows of particle, order, number, boxes flown, chance, asked, caught, passed because taken, caught by
    each of five seeds)."""
    numbers, seed = av_games.GAMES[name].numbers, np.arange(sevens) * 5 // sevens
    free, taken, rows, every = np.ones((sevens, numbers), dtype=bool), np.empty((sevens, 7), dtype=int), [], np.arange(sevens)
    for turn, start in enumerate(starts):
        waiting, done, reach = every, 0, 25.
        while len(waiting):
            circles = path(name, int(start), moves[turn][0], radius, reach)
            for order in range(done, len(circles)):
                number, along, off = int(circles[order, 0]), circles[order, 1], circles[order, 2]
                open_ = free[waiting, number]
                caught = open_ & (rng.random(len(waiting)) < 1 - off)
                rows.append((turn + 1, order + 1, number + 1, along, 1 - off, int(open_.sum()), int(caught.sum()), int((~open_).sum()),
                             *np.bincount(seed[waiting[caught]], minlength=5).tolist()))
                taken[waiting[caught], turn], waiting = number, waiting[~caught]
                if not len(waiting):
                    break
            done, reach = len(circles), reach * 2
        free[every, taken[:, turn]] = False
    return taken, rows


def main() -> None:
    print(f'FAIR INVENTED DRAWS ONLY. {SEVENS:,} sevens a target (five seeds of 10,000), weighting on.')
    name = 'POWERBALL'
    draws, numbers = np.array(av_invented.history(av_games.GAMES[name], 1)[0]) - 1, 35
    pair, field, target = ('LAST', 'recent', 'ONWARD'), ('outer', 60), 420
    seven, moves = launched(name, draws, target)[pair]
    radius = FIELDS[field] * weights(draws[:target], numbers)
    taken, rows = tallied(name, seven, moves, radius, SEVENS, np.random.default_rng(1))
    print(f'AN EXAMPLE: {name}, one target, start LAST, ONWARD, outer 60%. The third particle, from number {seven[2] + 1}:')
    print('   order  number  boxes flown  chance    asked   caught   passed (taken)')
    for row in [row for row in rows if row[0] == 3][:9]:
        print(f'   {row[1]:>5}  {row[2]:>6}  {row[3]:>11.2f}  {100 * row[4]:>5.1f}%  {row[5]:>7,}  {row[6]:>7,}  {row[7]:>7,}')
    check = np.bincount(simulate(name, seven, moves, radius, False, 3, tickets=400000)[0].ravel(), minlength=numbers) / 400000
    own = np.bincount(taken.ravel(), minlength=numbers) / SEVENS
    error = np.sqrt(np.maximum(check * (1 - check), 1e-5) * (1 / SEVENS + 1 / 400000))
    print(f'   checked against fly.c: the largest difference in how often a number is caught is '
          f'{(np.abs(own - check) / error).max():.1f} standard errors, of 35')
    again = np.zeros(numbers, dtype=int)
    for row in rows:
        again[row[2] - 1] += row[6]
    print(f'   every number\'s count, and so the ranking, rebuilt from the kept lines alone, with no random number: '
          f'{"the same" if (again == np.bincount(taken.ravel(), minlength=numbers)).all() else "DIFFERENT"}')
    bins = np.zeros((10, 3))
    for one in range(len(draws) - 20, len(draws)):
        launch = launched(name, draws, one)[pair]
        for row in tallied(name, *launch, FIELDS[field] * weights(draws[:one], numbers), SEVENS, np.random.default_rng(one))[1]:
            bins[min(int(row[4] * 10), 9)] += row[5], row[6], row[4] * row[5]
    print('HIS BINS, from the kept lines alone (the same setting, 20 targets): chance at the point of nearest approach; asked; caught; not')
    for tenth, (asked, caught, expected) in enumerate(bins):
        print(f'   {10 * tenth:>3} to {10 * tenth + 10:>3}%  asked {int(asked):>9,}  caught {int(caught):>9,}  '
              f'not {int(asked - caught):>9,}   caught {100 * caught / asked:5.1f}%, expected {100 * expected / asked:5.1f}%')
    print('THE SIZE, from three targets of every pair and circle, weighting on:')
    for name in BOARDS:
        numbers, draws = av_games.GAMES[name].numbers, np.array(av_invented.history(av_games.GAMES[name], 1)[0]) - 1
        lines, paths, asked, flights, unknown = [], 0, 0, 0, 0
        for target in (len(draws) - 199, len(draws) - 100, len(draws) - 1):
            weigh = weights(draws[:target], numbers)
            for at, launch in enumerate(launched(name, draws, target).items()):
                if launch[0][2] == 'ANY':
                    continue
                seven, moves = launch[1]
                unknown += sum(not np.any(move[0]) for move in moves)
                moves = [move if np.any(move[0]) else [np.array([1., 2.])] for move in moves]      # any direction will do, for the size
                for col, size in enumerate(FIELDS.values()):
                    rows = tallied(name, seven, moves, size * weigh, SEVENS, np.random.default_rng(target))[1]
                    lines += [(10 * at + col, target, *row) for row in rows]
                    paths, asked, flights = paths + 7, asked + sum(row[5] for row in rows), flights + 7 * SEVENS
        with tempfile.TemporaryDirectory() as folder:
            store = sqlite3.connect(os.path.join(folder, 'size.sqlite'))
            store.execute('CREATE TABLE intercept (setting INT, target INT, particle INT, place INT, number INT, flown REAL, chance REAL, '
                          'asked INT, caught INT, passed INT, seed1 INT, seed2 INT, seed3 INT, seed4 INT, seed5 INT, '
                          'PRIMARY KEY (setting, target, particle, place)) WITHOUT ROWID')
            store.executemany(f'INSERT INTO intercept VALUES ({",".join("?" * 15)})', lines)
            store.commit()
            size = store.execute('SELECT page_count * page_size FROM pragma_page_count(), pragma_page_size()').fetchone()[0]
            store.close()
        fixed = sum(pair[2] != 'ANY' for pair in PAIRS) * len(FIELDS) * 200 * 2
        whole = len(PAIRS) * len(FIELDS) * 200 * 2 * 7 * SEVENS
        print(f'   {name}: {len(lines) / paths:.0f} circles a path are reached at least once in {SEVENS:,}; {size / len(lines):.0f} '
              f'bytes a line; {unknown} of {paths // len(FIELDS)} launches had no direction of their own to go by. '
              f'The whole run (200 targets, on and off): {fixed * 7 * len(lines) / paths / 1e6:.0f} million lines, '
              f'{fixed * 7 * size / paths / 1e9:.1f} GB')
        throws = whole * asked / flights
        print(f'      every single throw instead: {whole / 1e9:.0f} thousand million captures, {asked / flights:.1f} circles asked for '
              f'each: {throws / 1e9:.0f} thousand million lines, about {throws * 30 / 1e12:.0f} million million bytes at 30 a line')
        some = len(PAIRS) * len(FIELDS) * 200 * 2 * 10 * 7 * asked / flights
        print(f'      every throw of ten whole sevens for each setting and target (the first and the last of each seed): '
              f'{some / 1e6:.0f} million lines, about {some * 30 / 1e9:.1f} GB')
        print(f'      every throw of ONE setting, all 200 targets: {200 * 7 * SEVENS * asked / flights / 1e6:.0f} million lines, about '
              f'{200 * 7 * SEVENS * asked / flights * 30 / 1e9:.0f} GB')


if __name__ == '__main__':
    main()
