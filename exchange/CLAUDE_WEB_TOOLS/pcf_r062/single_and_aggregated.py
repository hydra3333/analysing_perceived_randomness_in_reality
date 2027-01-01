"""R-062 (PCF), on FAIR INVENTED DRAWS ONLY: one simulated predicted draw (R-062A) beside many added up (R-062B).

A trial, not the program: how long A takes and how large its full evidence is; how far one seed's single prediction agrees with
another's; how many repeats B needs before its ranking is steady; and how long B takes when no single flight is kept. Written afresh
from the baseline v0.4 and turn 21, in plain Python and NumPy: 216 settings, the Powerball's own flight, one radian after 1,000 boxes,
one shuffled order for ties, every meeting of a distinct image asked.
Run from a_p_r_i_r_DEV with PYTHONPATH=src:src/methods:DB/AV:
    python3 -B single_and_aggregated.py A <folder>        A whole: both games, 200 targets, 216 settings, 5 seeds, into SQLite
    python3 -B single_and_aggregated.py B                 the steadiness of B, on a few targets
    python3 -B single_and_aggregated.py TIME <targets> <repeats>   B's whole grid on so many targets: counts and bins, no flight kept
    python3 -B single_and_aggregated.py CHECK <times>     the two ways of flying, one at a time and many at once, against each other
    python3 -B single_and_aggregated.py TELL <folder>     one single prediction told from the database by SQL"""
import sqlite3
import sys
import time
from math import ceil, cos, floor, hypot, sin
from pathlib import Path

import numpy as np

import av_games
import av_invented

TARGETS, SEEDS, LIMIT, HISTORY = 200, 5, 1000.0, 8001
MAIN = {'POWERBALL': (7, 5, 35), 'OZLOTTO': (7, 7, 47)}
BALL = (4, 5, 20)
STARTS, LENGTHS, VECTORS = ('LAST_DRAW', 'MOST_DRAWN', 'LEAST_DRAWN'), ('RECENT', 'ALL'), ('AVERAGE', 'REVERSED', 'SAME_NUMBER')
CIRCLES = {'small_unweighted': (.5, False), 'small_weighted': (.5, True), 'large_unweighted': (.5 ** .5, False),
           'large_weighted': (.5 ** .5, True)}
SHARES = (.2, .6, 1.0)


class Barrel:
    """One board with its history: draws x places (7, or 1 for the Powerball), numbers from 0."""

    def __init__(self, board: tuple, draws: np.ndarray) -> None:
        self.rows, self.cols, self.numbers = board
        self.draws, self.places = draws, draws.shape[1]
        at = np.stack([draws // self.cols, draws % self.cols], axis=2)
        step, size = at[1:] - at[:-1], np.array([self.rows, self.cols])
        step = (step + size // 2) % size - size // 2
        self.step = np.where(2 * np.abs(step) == size, 0, step).astype(float)      # exactly half way round: no move that way
        self.marks = np.zeros((len(draws), self.numbers))
        np.put_along_axis(self.marks, draws, 1, axis=1)

    def launches(self, target: int, order: np.ndarray) -> dict:
        """{(start, length, vector): [(number, direction down, direction across), ...]}, from the draws before the target alone."""
        found, before = {}, self.draws[:target]
        for length in LENGTHS:
            counts = self.marks[max(0, target - 25) if length == 'RECENT' else 0:target].sum(axis=0)
            fade = .5 ** (np.arange(target - 2, -1, -1) / 3) if length == 'RECENT' else np.ones(target - 1)
            way = (fade[:, None, None] * self.step[:target - 1]).sum(axis=0)
            for start in STARTS:
                if start == 'LAST_DRAW':
                    seven = before[-1]
                else:
                    seven = np.argsort((-1 if start == 'MOST_DRAWN' else 1) * counts + order * .5)[:self.places]
                flights = {vector: [] for vector in VECTORS}
                for rank, number in enumerate(seven):
                    when, where = np.nonzero(before == number)
                    place = rank if start == 'LAST_DRAW' or not len(when) else where[-1]
                    moves = self.step[when[when < target - 1], where[when < target - 1]]
                    weight = .5 ** (np.arange(len(moves) - 1, -1, -1) / 3) if length == 'RECENT' else np.ones(len(moves))
                    own = (weight[:, None] * moves).sum(axis=0) if len(moves) else way[place]
                    for vector, (down, across) in zip(VECTORS, (way[place], -way[place], own)):
                        far = hypot(down, across)
                        flights[vector].append((int(number), down / far, across / far) if far > 1e-12
                                               else (int(number), sin(1), cos(1)))
                for vector in VECTORS:
                    found[start, length, vector] = flights[vector]
        return found

    def radii(self, target: int) -> dict:
        """{(circle, share): each number's radius}."""
        weight = self.marks[:target].sum(axis=0) * self.numbers / (self.places * target)
        return {(circle, share): size * share * (weight if weighted else np.ones(self.numbers))
                for circle, (size, weighted) in CIRCLES.items() for share in SHARES}


class Path_:
    """The boxes near one path, in the order of their nearest points, found piece by piece as they are needed."""

    def __init__(self, barrel: Barrel, launch: tuple, reach: float, order: np.ndarray) -> None:
        self.barrel, self.launch, self.reach, self.order, self.pieces = barrel, launch, reach, order, {}

    def piece(self, turn: int, part: int) -> list:
        """[(distance flown, how near, number), ...] of launch `turn`, from 12 x part to 12 x (part + 1) boxes on."""
        if (turn, part) not in self.pieces:
            number, down, across = self.launch
            if turn:
                down, across = down * cos(turn) + across * sin(turn), across * cos(turn) - down * sin(turn)
            rows, cols, near = self.barrel.rows, self.barrel.cols, self.reach
            first, last = 12 * part, min(12 * (part + 1), LIMIT)
            ends = [(down * d, across * d) for d in (first, last)]
            y = np.arange(floor(min(e[0] for e in ends) - near), ceil(max(e[0] for e in ends) + near) + 1)
            x = np.arange(floor(min(e[1] for e in ends) - near), ceil(max(e[1] for e in ends) + near) + 1)
            y, x = (one.ravel() for one in np.meshgrid(y, x, indexing='ij'))
            along, off = y * down + x * across, np.abs(y * across - x * down)
            labels = (number // cols + y) % rows * cols + (number % cols + x) % cols
            keep = (along > first) & (along <= last) & (off < near) & (labels < self.barrel.numbers) & ((y != 0) | (x != 0))
            along, off, labels = along[keep], off[keep], labels[keep]
            at = np.lexsort((x[keep], y[keep], self.order[labels], np.round(along, 9)))
            self.pieces[turn, part] = list(zip(along[at].tolist(), off[at].tolist(), labels[at].tolist()))
        return self.pieces[turn, part]


def single(paths: list, radius: list, dice: list, more) -> tuple:
    """One simulated predicted draw: the numbers caught, and its evidence [(particle, launch, step, number, flown, near, chance, what)]."""
    taken, caught, told, next_one, parts = set(), [], [], 0, ceil(LIMIT / 12)
    for particle, path in enumerate(paths):
        turn, part, step, done = 0, 0, 0, False
        while not done:
            for flown, near, number in path.piece(turn, part):
                if near >= radius[number]:
                    continue
                step, chance = step + 1, 1 - near / radius[number]
                if number in taken:
                    what = 'TAKEN'
                else:
                    if next_one == len(dice):
                        dice.extend(more(1000))
                    what, next_one = 'CAUGHT' if dice[next_one] < chance else 'MISSED', next_one + 1
                told.append((particle + 1, turn + 1, step, number + 1, flown, near, chance, what))
                if what == 'CAUGHT':
                    taken.add(number)
                    caught.append(number)
                    done = True
                    break
            part += 1
            if part == parts:
                turn, part = turn + 1, 0
    return caught, told


def many(paths: list, radius: np.ndarray, repeats: int, dice: np.random.Generator, bins: np.ndarray = None) -> np.ndarray:
    """(repeats, particles): the numbers caught in each of many simulated predicted draws. bins: [tenth of chance][asked, caught]."""
    taken, caught = np.zeros((repeats, len(radius)), dtype=bool), np.zeros((repeats, len(paths)), dtype=int)
    parts = ceil(LIMIT / 12)
    for particle, path in enumerate(paths):
        flying, turn, part = np.arange(repeats), 0, 0
        while len(flying):
            for _, near, number in path.piece(turn, part):
                if near >= radius[number] or not len(flying):
                    continue
                free, chance = ~taken[flying, number], 1 - near / radius[number]
                hit = free & (dice.random(len(flying)) < chance)
                if bins is not None:
                    bins[min(9, int(10 * chance))] += free.sum(), hit.sum()
                caught[flying[hit], particle] = number
                taken[flying[hit], number] = True
                flying = flying[~hit]
            part += 1
            if part == parts:
                turn, part = turn + 1, 0
    return caught


def barrels(name: str) -> list:
    draws = np.array(av_invented.history(av_games.GAMES[name], HISTORY)[0]) - 1
    found = [Barrel(MAIN[name], draws)]
    if name == 'POWERBALL':
        found.append(Barrel(BALL, np.random.default_rng([HISTORY, 20]).integers(0, 20, (len(draws), 1))))
    return found


def ready(barrel: Barrel, target: int, which: int) -> tuple:
    """Everything of one target but the dice: {setting of launch: paths}, {setting of circle: radii}."""
    order = np.random.default_rng([target, which, 77]).permutation(barrel.numbers) / barrel.numbers
    radii = barrel.radii(target)
    reach, known = max(one.max() for one in radii.values()), {}
    paths = {key: [known.setdefault(launch, Path_(barrel, launch, reach, order)) for launch in launches]
             for key, launches in barrel.launches(target, order).items()}
    return paths, radii


def run_a(folder: Path) -> None:
    for name in MAIN:
        file, begun = folder / f'A_{name}.sqlite', time.perf_counter()
        file.unlink(missing_ok=True)
        base = sqlite3.connect(file)
        base.executescript('''PRAGMA journal_mode=OFF; PRAGMA synchronous=OFF;
            CREATE TABLE ticket (tkt INTEGER PRIMARY KEY, target INT, seed INT, start TEXT, length TEXT, vector TEXT, circle TEXT,
                                 share REAL, barrel INT, numbers TEXT, hits INT);
            CREATE TABLE met (tkt INT, particle INT, launch INT, step INT, number INT, flown REAL, near REAL, chance REAL, what TEXT,
                              PRIMARY KEY (tkt, particle, launch, step)) WITHOUT ROWID;''')
        ticket, flights, again = 0, 0, 0
        for which, barrel in enumerate(barrels(name)):
            for target in range(len(barrel.draws) - TARGETS, len(barrel.draws)):
                paths, radii = ready(barrel, target, which)
                real, tickets, told = set(barrel.draws[target].tolist()), [], []
                lists = {key: one.tolist() for key, one in radii.items()}
                for seed in range(SEEDS):
                    dice = np.random.default_rng([seed, target, which, 62])
                    stream = []
                    for launch, its in paths.items():
                        for circle, radius in lists.items():
                            caught, evidence = single(its, radius, stream, lambda n: dice.random(n).tolist())
                            ticket += 1
                            flights += len(its)
                            again += evidence[-1][1] > 1
                            tickets.append((ticket, target, seed + 1, *launch, *circle, which, ' '.join(str(one + 1) for one in caught),
                                            len(real & set(caught))))
                            told.extend((ticket, *row) for row in evidence)
                base.executemany('INSERT INTO ticket VALUES (?,?,?,?,?,?,?,?,?,?,?)', tickets)
                base.executemany('INSERT INTO met VALUES (?,?,?,?,?,?,?,?,?)', told)
        base.commit()
        took, met = time.perf_counter() - begun, base.execute('SELECT COUNT(*) FROM met').fetchone()[0]
        print(f'{name}: {ticket:,} tickets, {flights:,} flights, {met:,} circles met ({met / flights:.1f} a flight), every one stored; '
              f'{file.stat().st_size / 1e6:,.0f} MB; {took:.0f} seconds on one core, writing included', flush=True)
        kinds = dict(base.execute('SELECT what, COUNT(*) FROM met GROUP BY what').fetchall())
        print(f'  {kinds}; last particle relaunched in {again:,} tickets; certain catches (chance 1): '
              f"{base.execute('SELECT COUNT(*) FROM met WHERE near < 1e-9').fetchone()[0]:,}")
        share = {}
        for barrel in range(len(barrels(name))):
            rows = {}
            for target, seed, key, numbers in base.execute('SELECT target, seed, start||length||vector||circle||share, numbers '
                                                           'FROM ticket WHERE barrel = ?', (barrel,)):
                rows.setdefault((target, key), {})[seed] = set(numbers.split())
            for (target, key), by in rows.items():
                share.setdefault((barrel, key[-3:]), []).extend(len(by[a] & by[b]) for a in by for b in by if a < b)
            what = 'main numbers' if not barrel else 'Powerball'
            for (which, size), same in sorted(share.items()):
                if which == barrel:
                    print(f"  {what}, radius share {size}: two seeds' tickets of one setting share {np.mean(same):.2f} of "
                          f'{7 if not barrel else 1}')
        base.close()


def run_b() -> None:
    sizes, big = (1, 10, 100, 1000, 10000), 200000
    for name in MAIN:
        barrel, same, against, took, done = barrels(name)[0], {m: [] for m in sizes}, {m: [] for m in sizes}, 0., 0
        rng = np.random.default_rng([2027, 62])
        for target in range(len(barrel.draws) - TARGETS + 10, len(barrel.draws), 40):
            paths, radii = ready(barrel, target, 0)
            keys = [(a, b) for a in paths for b in radii]
            for at in rng.choice(len(keys), 24, replace=False):
                its, radius = paths[keys[at][0]], radii[keys[at][1]]
                order = rng.random(barrel.numbers) * .5

                def top(caught: np.ndarray) -> set:
                    return set(np.argsort(-(np.bincount(caught.ravel(), minlength=barrel.numbers) + order))[:7].tolist())
                truth = top(many(its, radius, big, rng))
                begun = time.perf_counter()
                one, two = many(its, radius, sizes[-1], rng), many(its, radius, sizes[-1], rng)
                took, done = took + time.perf_counter() - begun, done + 2 * sizes[-1]
                for m in sizes:
                    first, second = top(one[:m]), top(two[:m])
                    same[m].append(len(first & second))
                    against[m].append(len(first & truth) / 2 + len(second & truth) / 2)
        print(f'{name}: {len(same[1])} settings at targets; {done / took:,.0f} simulated predicted draws a second on one core')
        for m in sizes:
            print(f'  {m:>6,} repeats: two seeds share {np.mean(same[m]):.2f} of the TOP seven; with the TOP of {big:,} repeats '
                  f'{np.mean(against[m]):.2f}')


def time_b(targets: int, repeats: int) -> None:
    for name in MAIN:
        begun, made = time.perf_counter(), 0
        for which, barrel in enumerate(barrels(name)):
            for target in range(len(barrel.draws) - targets, len(barrel.draws)):
                paths, radii = ready(barrel, target, which)
                for seed in range(SEEDS):
                    for its in paths.values():
                        for radius in radii.values():
                            dice, bins = np.random.default_rng([seed, target, which, 62]), np.zeros((10, 2), dtype=int)
                            caught = many(its, radius, repeats, dice, bins)
                            counts = [np.bincount(half.ravel(), minlength=barrel.numbers) for half in np.split(caught, 2)]
                            made += sum(one.sum() for one in counts) // barrel.places
        took = time.perf_counter() - begun
        print(f'{name}: {targets} targets, 216 settings, 5 seeds, {repeats:,} repeats, paths worked out, counts by halves and bins kept: '
              f'{took:.1f} seconds on one core; 200 targets would be {took / targets * TARGETS / 60:.1f} minutes', flush=True)


def check() -> None:
    worst, compared, rng = 0., 0, np.random.default_rng(62)
    for name in MAIN:
        for which, barrel in enumerate(barrels(name)):
            paths, radii = ready(barrel, len(barrel.draws) - 30, which)
            keys = [(a, b) for a in paths for b in radii]
            for at in rng.choice(len(keys), 8 if which == 0 else 4, replace=False):
                its, radius = paths[keys[at][0]], radii[keys[at][1]]
                ones, lots = int(sys.argv[2]), 1000000
                counts = np.zeros(barrel.numbers)
                for _ in range(ones):
                    caught = single(its, radius.tolist(), rng.random(300).tolist(), lambda n: rng.random(n).tolist())[0]
                    assert len(set(caught)) == len(its)
                    counts[caught] += 1
                chance = np.bincount(many(its, radius, lots, rng).ravel(), minlength=barrel.numbers) / lots
                assert (counts[chance == 0] == 0).all() and (counts[chance == 1] == ones).all()
                some = (chance * ones > 20) & ((1 - chance) * ones > 20)
                off = (counts[some] / ones - chance[some]) / np.sqrt(chance[some] * (1 - chance[some]) * (1 / ones + 1 / lots))
                worst, compared = max(worst, np.abs(off).max(initial=0)), compared + some.sum()
    print(f'one at a time against many at once: {compared} chances compared, the largest difference {worst:.1f} usual spreads')


def tell(folder: Path) -> None:
    base = sqlite3.connect(folder / 'A_POWERBALL.sqlite')
    key = base.execute("SELECT tkt FROM ticket WHERE start='LAST_DRAW' AND length='RECENT' AND vector='AVERAGE' AND share=.6 "
                       "AND circle='large_weighted' AND seed=1 AND barrel=0 ORDER BY target LIMIT 1").fetchone()[0]
    print(base.execute('SELECT * FROM ticket WHERE tkt=?', (key,)).fetchone())
    for row in base.execute('SELECT particle, launch, step, number, ROUND(flown,3), ROUND(near,3), ROUND(chance,3), what FROM met '
                            'WHERE tkt=? ORDER BY particle, launch, step', (key,)):
        print('  ', *row)
    barrel = barrels('POWERBALL')[0]
    target = base.execute('SELECT target FROM ticket WHERE tkt=?', (key,)).fetchone()[0]
    paths, radii = ready(barrel, target, 0)
    its, radius, real = paths['LAST_DRAW', 'RECENT', 'AVERAGE'], radii['large_weighted', .6], set(barrel.draws[target].tolist())
    order, pooled = np.random.default_rng([target, 0, 77]).permutation(35) / 35 * .5, np.zeros(35)
    print('The same setting and target, 10,000 repeats a seed. Number: times caught')
    for seed in [*range(SEEDS), 'the five added']:
        if seed in range(SEEDS):
            counts = np.bincount(many(its, radius, 10000, np.random.default_rng([seed, target, 0, 62])).ravel(), minlength=35)
            pooled, seed = pooled + counts, f'seed {seed + 1}'
        else:
            counts = pooled
        rank = np.argsort(-(counts + order))
        for what, seven in (('TOP', rank[:7]), ('WORST', rank[-7:])):
            print(f'   {seed:<15}{what:<6}' + ', '.join(f'{number + 1}: {counts[number]:.0f}' for number in seven)
                  + f'; right: {len(real & set(seven.tolist()))}')


if __name__ == '__main__':
    {'A': lambda: run_a(Path(sys.argv[2])), 'B': run_b, 'TIME': lambda: time_b(int(sys.argv[2]), int(sys.argv[3])),
     'CHECK': check, 'TELL': lambda: tell(Path(sys.argv[2]))}[sys.argv[1]]()
