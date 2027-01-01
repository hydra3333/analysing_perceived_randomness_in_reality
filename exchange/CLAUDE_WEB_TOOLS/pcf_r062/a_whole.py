"""R-062A (PCF), on FAIR INVENTED DRAWS ONLY: a whole run of the single prediction, WORST and ANY in it, with ALL its evidence in SQLite.

To settle two things of joint turn 23 by measuring: how large and how slow A is when every circle met, missed, taken or caught can be told
by plain SQL, WORST's flights included; and whether shared paths with one line a flight lose nothing. What is stored: each path once (only
the boxes that some flight met), each number's radius at each target, and for each flight where it ended. The view `met` gives every
meeting back. TOP: the first seven caught. WORST: the numbers left when the same particles have gone on until only seven (one) are left,
or until the only ones left have a circle of nought; then the tie order picks. ANY: a heading for each game, target, seed and particle,
from a stream of its own, the same for every start, circle and share. Each repeat's numbers are a row of a block, so A is B's first
repeat. A trial, not the program: ties at one instant go as in single_and_aggregated.py.
Run as single_and_aggregated.py:   python3 -B a_whole.py <folder> <POWERBALL or OZLOTTO> <targets>
                                   python3 -B a_whole.py NOUGHT          numbers never drawn, and a particle that is never caught"""
import sqlite3
import sys
import time
from math import ceil, cos, sin
from pathlib import Path

import numpy as np

from single_and_aggregated import LIMIT, SEEDS, VECTORS, Path_, barrels

PARTS, BLOCK, STOP = ceil(LIMIT / 12), 64, 1000


class Route(Path_):
    """A path with its boxes numbered from the launch on, and for each circle the ones that it meets."""

    def begin(self, key: int, radii: list) -> None:
        self.key, self.radii, self.first, self.rows, self.fields = key, radii, [0], [], [[] for _ in radii]
        self.furthest = [0] * len(radii)

    def field(self, which: int, part: int) -> list:
        """[(place on the path, chance, number), ...] of one circle, for the 12 boxes of flight that are `part`."""
        known = self.fields[which]
        while len(known) <= part:
            at = len(known)
            if at == len(self.rows):
                self.rows.append(self.piece(at // PARTS, at % PARTS))
                self.first.append(self.first[-1] + len(self.rows[-1]))
            radius, start = self.radii[which], self.first[at] + 1
            known.append([(start + i, 1 - near / radius[number], number) for i, (_, near, number) in enumerate(self.rows[at])
                          if near < radius[number]])
        return known[part]

    def kept(self) -> list:
        """The boxes that some flight met: (path, place, launch, number, distance flown, how near)."""
        found, place = [], 0
        reached = [(far, radius) for far, radius in zip(self.furthest, self.radii) if far]
        for part, rows in enumerate(self.rows):
            for flown, near, number in rows:
                place += 1
                if any(place <= far and near < radius[number] for far, radius in reached):
                    found.append((self.key, place, part // PARTS + 1, number + 1, flown, near))
        return found


def numbers(key: list):
    """One repeat's own run of random numbers: row 0 of block after block; B takes the other rows of the same blocks."""
    block = 0
    while True:
        yield from np.random.default_rng([*key, block]).random((1, BLOCK))[0].tolist()
        block += 1


def whole(routes: list, which: int, radius: list, leave: int, dice, told: list = None) -> tuple:
    """The flights [(place where it ended, number), ...] until `leave` numbers are left, or none that can be caught."""
    taken, flights, launches = set(), [], 0
    goal = min(len(radius) - leave, sum(one > 0 for one in radius))
    while len(flights) < goal:
        route, part, number = routes[len(flights) % len(routes)], 0, None
        while number is None:
            if part == STOP * PARTS:
                raise SystemExit('a particle was not caught in 1,000 launches')
            for place, chance, label in route.field(which, part):
                if label in taken:
                    what = 'TAKEN'
                else:
                    what = 'CAUGHT' if next(dice) < chance else 'MISSED'
                if told is not None:
                    told.append((len(flights) + 1, place, label + 1, round(chance, 12), what))
                if what == 'CAUGHT':
                    number = label
                    break
            part += 1
        launches += (part - 1) // PARTS + 1
        taken.add(number)
        flights.append((place, number))
        route.furthest[which] = max(route.furthest[which], place)
    return flights, launches


TABLES = '''PRAGMA journal_mode=OFF; PRAGMA synchronous=OFF;
CREATE TABLE path (path INTEGER PRIMARY KEY, start_number INT, down REAL, across REAL);
CREATE TABLE path_box (path INT, place INT, launch INT, number INT, flown REAL, near REAL, PRIMARY KEY (path, place))
    WITHOUT ROWID;
CREATE TABLE launch (launch_set INT, particle INT, path INT, PRIMARY KEY (launch_set, particle)) WITHOUT ROWID;
CREATE TABLE radius (target INT, barrel INT, circle INT, number INT, radius REAL, PRIMARY KEY (target, barrel, circle, number))
    WITHOUT ROWID;
CREATE TABLE ticket (tkt INTEGER PRIMARY KEY, target INT, seed INT, start TEXT, history TEXT, vector TEXT, circle INT, barrel INT,
                     launch_set INT, particles INT, top_hits INT, worst_hits INT);
CREATE TABLE flight (tkt INT, flight INT, ended INT, number INT, PRIMARY KEY (tkt, flight)) WITHOUT ROWID;
CREATE VIEW met AS
SELECT f.tkt, f.flight, (f.flight - 1) % t.particles + 1 AS particle, b.launch, b.place, b.number, b.flown, b.near, r.radius,
       1 - b.near / r.radius AS chance,
       CASE WHEN b.place = f.ended THEN 'CAUGHT'
            WHEN EXISTS (SELECT 1 FROM flight e WHERE e.tkt = f.tkt AND e.flight < f.flight AND e.number = b.number) THEN 'TAKEN'
            ELSE 'MISSED' END AS what
FROM flight f JOIN ticket t ON t.tkt = f.tkt
     JOIN launch l ON l.launch_set = t.launch_set AND l.particle = (f.flight - 1) % t.particles + 1
     JOIN path_box b ON b.path = l.path AND b.place <= f.ended
     JOIN radius r ON r.target = t.target AND r.barrel = t.barrel AND r.circle = t.circle AND r.number = b.number
WHERE b.near < r.radius;'''


def main(folder: Path, name: str, targets: int) -> None:
    file = folder / f'R062A_{name}.sqlite'
    file.unlink(missing_ok=True)
    base = sqlite3.connect(file)
    base.executescript(TABLES)
    begun, tkt, sets, routes, most, nought, samples = time.perf_counter(), 0, 0, 0, 0, 0, {}
    relaunched, flown, pick = 0, 0, np.random.default_rng(7)
    for which, barrel in enumerate(barrels(name)):
        for target in range(len(barrel.draws) - targets, len(barrel.draws)):
            order = np.random.default_rng([target, which, 77]).permutation(barrel.numbers) / barrel.numbers
            fields = list(barrel.radii(target).values())
            radii, reach = [one.tolist() for one in fields], max(one.max() for one in fields)
            known, real, tickets, flights, rows = {}, set(barrel.draws[target].tolist()), [], [], []

            def route(launch: tuple) -> Route:
                nonlocal routes
                if launch not in known:
                    routes, known[launch] = routes + 1, Route(barrel, launch, reach, order)
                    known[launch].begin(routes, radii)
                return known[launch]
            launches, every = barrel.launches(target, order), []
            for (start, history, vector), its in launches.items():
                sets += 1
                every.append((range(SEEDS), start, history, vector, sets, [route(one) for one in its]))
            for seed in range(SEEDS):
                way = np.radians(np.random.default_rng([seed, target, which, 63]).integers(0, 360, barrel.places) + .5).tolist()
                for (start, history, vector), its in launches.items():
                    if vector == VECTORS[0] and (start, history) != ('LAST_DRAW', 'ALL'):
                        sets += 1
                        every.append(((seed,), start, history, 'ANY', sets, [route((one[0], sin(a), cos(a))) for one, a in zip(its, way)]))
            for seeds, start, history, vector, key, its in every:
                rows.extend((key, particle + 1, one.key) for particle, one in enumerate(its))
                for seed in seeds:
                    for circle, radius in enumerate(radii):
                        tkt += 1
                        told = samples.setdefault(tkt, []) if pick.random() < 1 / 400 else None
                        found, times = whole(its, circle, radius, barrel.places, numbers([seed, target, which, 62]), told)
                        caught = [one[1] for one in found]
                        left = sorted(set(range(barrel.numbers)) - set(caught), key=lambda one: order[one])
                        nought += any(radius[one] == 0 for one in left)
                        flown, relaunched, most = flown + len(found), relaunched + times - len(found), max(most, times)
                        flights.extend((tkt, i + 1, place, one + 1) for i, (place, one) in enumerate(found))
                        tickets.append((tkt, target, seed + 1, start, history, vector, circle, which, key, barrel.places,
                                        len(real & set(caught[:barrel.places])), len(real & set(left[-barrel.places:]))))
            base.executemany('INSERT INTO path VALUES (?,?,?,?)', [(one.key, key[0] + 1, key[1], key[2]) for key, one in known.items()])
            for one in known.values():
                base.executemany('INSERT INTO path_box VALUES (?,?,?,?,?,?)', one.kept())
            base.executemany('INSERT INTO launch VALUES (?,?,?)', rows)
            base.executemany('INSERT INTO radius VALUES (?,?,?,?,?)', [(target, which, c, n + 1, one) for c, field in enumerate(radii)
                                                                       for n, one in enumerate(field)])
            base.executemany('INSERT INTO ticket VALUES (?,?,?,?,?,?,?,?,?,?,?,?)', tickets)
            base.executemany('INSERT INTO flight VALUES (?,?,?,?)', flights)
    base.commit()
    took, size = time.perf_counter() - begun, file.stat().st_size
    boxes = base.execute('SELECT COUNT(*) FROM path_box').fetchone()[0]
    print(f'{name}: {targets} targets, 276 settings, 5 seeds: {tkt:,} orders of capture; {flown:,} flights, {relaunched:,} launched again; '
          f'at most {most:,} launches in one; a circle of nought among the last left in {nought:,}')
    print(f'  {took:.0f} seconds on one core, writing included; {size / 1e6:,.0f} MB; {routes:,} paths with {boxes:,} boxes')
    begun, rows = time.perf_counter(), 0
    for key, told in samples.items():
        got = base.execute('SELECT flight, place, number, ROUND(chance, 12), what FROM met WHERE tkt = ? ORDER BY flight, place', (key,))
        got = got.fetchall()
        assert [(*one[:3], one[4]) for one in got] == [(*one[:3], one[4]) for one in told], key
        assert all(abs(one[3] - two[3]) < 1e-9 for one, two in zip(got, told)), key
        rows += len(got)
    took = time.perf_counter() - begun
    print(f'  {len(samples):,} of them told by SQL alone, {rows:,} circles met, every one as the run met it; '
          f'{1000 * took / max(1, len(samples)):.1f} thousandths of a second each; in all about {rows / max(1, len(samples)) * tkt:,.0f}')
    for which, top, every, again, most in base.execute(
            '''SELECT t.barrel, f.flight <= t.particles AS top, COUNT(*), SUM(p.launch > 1), MAX(p.launch)
               FROM flight f JOIN ticket t ON t.tkt = f.tkt
                    JOIN launch l ON l.launch_set = t.launch_set AND l.particle = (f.flight - 1) % t.particles + 1
                    JOIN path_box p ON p.path = l.path AND p.place = f.ended
               GROUP BY t.barrel, top ORDER BY t.barrel, top DESC'''):
        print(f"  {'Powerball' if which else 'main numbers'}, {'for TOP' if top else 'going on for WORST'}: {every:,} flights, "
              f'{again:,} launched again, at most {most} launches in a flight')
    hits = base.execute('SELECT AVG(top_hits), AVG(worst_hits) FROM ticket WHERE barrel = 0').fetchone()
    print(f'  hits a draw, main numbers: TOP {hits[0]:.3f}, WORST {hits[1]:.3f}', flush=True)


def never_drawn() -> None:
    """The reviewer's case, and its neighbours: a valid history in which some Powerballs have never come."""
    barrel = barrels('POWERBALL')[1]
    for missing in (0, 1, 2, 5):
        barrel.draws = np.random.default_rng(missing).integers(0, 20 - missing, (254, 1))
        barrel.marks = np.zeros((254, 20))
        np.put_along_axis(barrel.marks, barrel.draws, 1, axis=1)
        order = np.random.default_rng(77).permutation(20) / 20
        radius = barrel.radii(254)['small_weighted', .2]
        one = Route(barrel, (3, .6, .8), radius.max(), order)
        one.begin(1, [radius.tolist()])
        flights = whole([one], 0, radius.tolist(), 1, numbers([1]))[0]
        left = sorted(set(range(20)) - {number for _, number in flights}, key=lambda n: order[n])
        print(f'{missing} Powerballs never drawn: {len(flights)} caught, TOP {flights[0][1] + 1}, left {[n + 1 for n in left]}, '
              f'WORST {left[-1] + 1}')
    one = Route(barrel, (3, 0., 1.), 1e-9, order)
    one.begin(1, [[1e-9] * 20])
    try:
        whole([one], 0, [1e-9] * 20, 1, numbers([1]))
    except SystemExit as stop:
        print('circles too small to be met:', stop)


if __name__ == '__main__' and sys.argv[1] == 'NOUGHT':
    never_drawn()
elif __name__ == '__main__':
    main(Path(sys.argv[1]), sys.argv[2], int(sys.argv[3]))
