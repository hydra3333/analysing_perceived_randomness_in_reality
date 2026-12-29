"""R-062 (PCF), on FAIR INVENTED DRAWS ONLY: EVERY particle flight of EVERY simulated predicted draw kept, the random vector included, and
told in plain SQL. After the owner and the reviewer (addendum to joint turn 15, 29 December 2026, 21:06).

KEPT ONCE   ray      each direction's path: the circles near it, in order (rows down, columns across, boxes flown, distance off the centre).
                     It is the same from every start, for every size of circle and weighting, so it serves them all.
            launch   for each target, pair of start and vector, and particle: its start and its direction (none for ANY: see aim)
            weight   for each target and number: times drawn, weighting, rank
            aim      ANY's directions, one of 360, for each target, seed, simulation and particle, shared by all of ANY's settings
KEPT FOR EVERY FLIGHT   one character: the place on its ray where it was caught (table flown, 1,000 simulated draws a line)
THE OWNER'S RULE   a flight not caught within 1,000 boxes turns one radian clockwise and is launched again from the same start; no whole
number of radians makes a full turn, so it never comes back to a direction it has tried. No random number is used. (table again)
Run as any_angle.py; it writes to a temporary folder."""
import os
import sqlite3
import sys
import tempfile
import time

import numpy as np

import av_games
import av_invented
from any_angle import simulate
from design_questions import BOARDS
from first_pass_grid import FIELDS, PAIRS, launched
from weighted_fields import weights

SIMS, SEEDS, BLOCK, LIMIT, SET = 10000, 5, 1000, 1000., 360
TABLES = '''
CREATE TABLE setting (setting INTEGER PRIMARY KEY, pair INT, start TEXT, memory TEXT, vector TEXT, circle TEXT, percent INT, radius REAL);
CREATE TABLE weight (target INT, number INT, drawn INT, weight REAL, weight_rank INT, PRIMARY KEY (target, number)) WITHOUT ROWID;
CREATE TABLE direction (direction INTEGER PRIMARY KEY, degrees REAL);
CREATE TABLE ray (direction INT, place INT, down INT, across INT, flown REAL, off REAL, PRIMARY KEY (direction, place)) WITHOUT ROWID;
CREATE TABLE launch (target INT, pair INT, particle INT, start_number INT, direction INT,
    PRIMARY KEY (target, pair, particle)) WITHOUT ROWID;
CREATE TABLE aim (target INT, seed INT, block INT, aims TEXT, PRIMARY KEY (target, seed, block));
CREATE TABLE flown (setting INT, target INT, seed INT, block INT, stops TEXT, PRIMARY KEY (setting, target, seed, block));
CREATE TABLE again (setting INT, target INT, seed INT, simulation INT, particle INT, launch_no INT, direction INT, stopped INT,
    final_number INT, PRIMARY KEY (setting, target, seed, simulation, particle, launch_no)) WITHOUT ROWID;
CREATE TABLE simulation (simulation INTEGER PRIMARY KEY, block INT, at INT);
CREATE INDEX simulation_block ON simulation (block);
CREATE VIEW flight AS
    SELECT f.setting, f.target, f.seed, s.simulation, l.particle, l.start_number, d.degrees, r.direction, r.place AS stopped,
           COALESCE(g.final_number, (((l.start_number - 1) / COLS + r.down) % ROWS + ROWS) % ROWS * COLS
                    + (((l.start_number - 1) % COLS + r.across) % COLS + COLS) % COLS + 1) AS final_number,
           r.flown AS boxes_flown, COALESCE(g.launch_no, 1) AS launches
    FROM flown f JOIN setting t ON t.setting = f.setting JOIN simulation s ON s.block = f.block
    JOIN launch l ON l.target = f.target AND l.pair = t.pair
    LEFT JOIN aim a ON l.direction IS NULL AND a.target = f.target AND a.seed = f.seed AND a.block = f.block
    JOIN direction d ON d.direction = COALESCE(l.direction, unicode(substr(a.aims, 7 * s.at + l.particle, 1)))
    LEFT JOIN ray r ON r.direction = d.direction AND r.place = unicode(substr(f.stops, 7 * s.at + l.particle, 1)) - 1
    LEFT JOIN again g ON unicode(substr(f.stops, 7 * s.at + l.particle, 1)) = 1 AND g.setting = f.setting AND g.target = f.target
         AND g.seed = f.seed AND g.simulation = s.simulation AND g.particle = l.particle AND g.stopped > 0;
CREATE VIEW flight_path AS
    WITH leg AS (SELECT f.setting, f.target, f.seed, s.simulation, l.particle, l.start_number, 1 AS launch_no,
                        COALESCE(l.direction, unicode(substr(a.aims, 7 * s.at + l.particle, 1))) AS direction,
                        unicode(substr(f.stops, 7 * s.at + l.particle, 1)) - 1 AS stopped
                 FROM flown f JOIN setting t ON t.setting = f.setting JOIN simulation s ON s.block = f.block
                 JOIN launch l ON l.target = f.target AND l.pair = t.pair
                 LEFT JOIN aim a ON l.direction IS NULL AND a.target = f.target AND a.seed = f.seed AND a.block = f.block
                 UNION ALL
                 SELECT g.setting, g.target, g.seed, g.simulation, g.particle, l.start_number, g.launch_no, g.direction, g.stopped
                 FROM again g JOIN setting t ON t.setting = g.setting JOIN launch l ON l.target = g.target AND l.pair = t.pair
                      AND l.particle = g.particle)
    SELECT o.setting, o.target, o.seed, o.simulation, o.particle, o.launch_no, o.start_number, d.degrees, r.place, w.number,
           r.flown, r.off, 1 - r.off / (t.radius * w.weight) AS chance, w.drawn, w.weight, w.weight_rank,
           CASE WHEN r.place = o.stopped THEN 'CAUGHT'
                WHEN EXISTS (SELECT 1 FROM flight e WHERE e.setting = o.setting AND e.target = o.target AND e.seed = o.seed
                             AND e.simulation = o.simulation AND e.particle < o.particle AND e.final_number = w.number)
                THEN 'already taken' ELSE 'missed' END AS what_happened
    FROM leg o JOIN setting t ON t.setting = o.setting JOIN direction d ON d.direction = o.direction
    JOIN ray r ON r.direction = o.direction AND (r.place <= o.stopped OR o.stopped = 0)
    JOIN weight w ON w.target = o.target AND w.number = (((o.start_number - 1) / COLS + r.down) % ROWS + ROWS) % ROWS * COLS
                                                      + (((o.start_number - 1) % COLS + r.across) % COLS + COLS) % COLS + 1
    WHERE r.off < t.radius * w.weight;
'''


def ray(angle: float, widest: float) -> np.ndarray:
    """The circles near a direction's path, in order, for 1,000 boxes: (down, across, boxes flown, off the centre)."""
    way = np.array([np.sin(angle), np.cos(angle)])
    long = int(abs(way[1]) >= abs(way[0]))
    a = np.arange(-3, int(LIMIT) + 3) * (1 if way[long] >= 0 else -1)
    b = np.round(a * way[1 - long] / way[long])[:, None] + np.arange(-4, 5)
    centre = np.empty((*b.shape, 2))
    centre[..., long], centre[..., 1 - long] = a[:, None], b
    centre = centre.reshape(-1, 2)
    along, off = centre @ way, np.abs(centre[:, 0] * way[1] - centre[:, 1] * way[0])
    kept = np.flatnonzero((along > 1e-9) & (along < LIMIT) & (off < widest) & np.any(centre != 0, axis=1))
    kept = kept[np.argsort(along[kept], kind='stable')]
    return np.stack([centre[kept, 0], centre[kept, 1], along[kept], off[kept]])


class Rays:
    """Every direction used, each once: number -> angle and path. 1 to 360 are the set directions of ANY."""

    def __init__(self, widest: float):
        self.widest, self.angle, self.path, self.number, self.used = widest, {}, {}, {}, {}
        for one in range(SET):
            self.add(np.radians(one + .5))
        least = min(self.path[one].shape[1] for one in range(1, SET + 1))
        self.block = np.stack([self.path[one][:, :least] for one in range(1, SET + 1)])            # for ANY: (360, 4, places)

    def add(self, angle: float) -> int:
        """The number of a direction, made if it is new."""
        angle = float(angle % (2 * np.pi))
        if angle not in self.number:
            self.number[angle] = len(self.angle) + 1
            self.angle[len(self.angle) + 1], self.path[self.number[angle]] = angle, ray(angle, self.widest)
        return self.number[angle]


def leg(name: str, start: int, directions, rays: Rays, radius, free, some, rng) -> tuple:
    """Fly the simulations `some` from one start: directions one number for all, or one for each.
    (numbers, or -1; places, 0 if not caught)."""
    (rows, cols), numbers = BOARDS[name], len(radius)
    single = np.isscalar(directions)
    table = rays.path[directions][None] if single else rays.block
    which = np.zeros(len(some), dtype=int) if single else directions - 1
    down, across, _, off = (table[:, one] for one in range(4))
    number = ((start // cols + down) % rows * cols + (start % cols + across) % cols).astype(int)
    known = np.minimum(number, numbers - 1)
    near = np.where(number < numbers, off / np.maximum(radius[known], 1e-12), 9.)
    got, stopped, waiting = np.full(len(some), -1), np.zeros(len(some), dtype=int), np.arange(len(some))
    for place in np.flatnonzero((near < 1).any(axis=0)):
        here, close = known[which[waiting], place], near[which[waiting], place]
        caught = (close < 1) & free[some[waiting], here]
        caught[caught] = rng.random(int(caught.sum())) < 1 - close[caught]
        got[waiting[caught]], stopped[waiting[caught]] = here[caught], place + 1
        waiting = waiting[~caught]
        if not len(waiting):
            break
    return got, stopped


def fly_all(name: str, starts, directions, rays: Rays, radius, rng) -> tuple:
    """One seed's simulated predicted draws: ((SIMS, 7) numbers, first places, [(simulation, particle, launch number, direction,
    place, number)])."""
    free, everyone = np.ones((SIMS, len(radius)), dtype=bool), np.arange(SIMS)
    taken, first, more = np.empty((SIMS, 7), dtype=int), np.empty((SIMS, 7), dtype=int), []
    for turn, start in enumerate(starts):
        way = directions[turn] if np.isscalar(directions[turn]) else directions[turn]
        got, first[:, turn] = leg(name, int(start), way, rays, radius, free, everyone, rng)
        for one in np.flatnonzero(got < 0):
            now, launch_no = int(way if np.isscalar(way) else way[one]), 1
            while got[one] < 0:
                now, launch_no = rays.add(rays.angle[now] + 1), launch_no + 1                      # one radian clockwise
                caught, place = leg(name, int(start), now, rays, radius, free, np.array([one]), rng)
                got[one] = caught[0]
                more.append((int(one) + 1, turn + 1, launch_no, now, int(place[0]), int(caught[0]) + 1 or None))
        taken[:, turn] = got
        free[everyone, got] = False
    return taken, first, more


def trapped(name: str, draws: np.ndarray) -> tuple:
    """A real trap of the grid: (target, pair, field) where fly.c gives up most often, every 10th target of the last 200."""
    found = []
    for target in range(len(draws) - 200, len(draws), 10):
        for pair, (seven, moves) in launched(name, draws, target).items():
            if pair[1:] == ('whole', 'BACK'):
                radius = FIELDS['inner', 20] * weights(draws[:target], av_games.GAMES[name].numbers)
                found.append((simulate(name, seven, moves, radius, False, target)[5], target, pair))
    return max(found, key=lambda one: one[0])


def main() -> None:
    name = 'POWERBALL'
    (rows, cols), numbers = BOARDS[name], av_games.GAMES[name].numbers
    draws = np.array(av_invented.history(av_games.GAMES[name], 1)[0]) - 1
    share, bad, pair = trapped(name, draws)
    targets = (bad, 420)
    widest = max(float(weights(draws[:one], numbers).max()) for one in targets) * .5 ** .5 + .01
    rays = Rays(widest)
    print(f'FAIR INVENTED DRAWS ONLY. {name}.\nTHE TRAP: target {bad}, start and vector {" ".join(pair)}, inner 20%: '
          f'{100 * share:.2f}% of the flights are never caught. Relaunched from the same start:')
    seven, moves = launched(name, draws, bad)[pair]
    radius, rng = FIELDS['inner', 20] * weights(draws[:bad], numbers), np.random.default_rng(1)
    for label, turn in (('the opposite direction', np.pi), ('one radian clockwise', 1.)):
        free, stuck, freed = np.ones((SIMS, numbers), dtype=bool), 0, 0
        for start, move in zip(seven, moves, strict=True):
            angle = float(np.arctan2(*move[0]))
            got, _ = leg(name, int(start), rays.add(angle), rays, radius, free, np.arange(SIMS), rng)
            lost = np.flatnonzero(got < 0)
            if len(lost):
                got[lost], _ = leg(name, int(start), rays.add(angle + turn), rays, radius, free, lost, rng)
                stuck, freed = stuck + int((got < 0).sum()), freed + int((got[lost] >= 0).sum())
                left = np.flatnonzero(got < 0)
                got[left] = [np.flatnonzero(free[one])[0] for one in left]                         # only so that the trial can go on
            free[np.arange(SIMS), got] = False
        print(f'   {label:<24} caught {freed}, still not caught {stuck}')
    settings = [(at, pair, field) for at, pair in enumerate(PAIRS) for field in FIELDS
                if 'small' not in sys.argv or pair in (('LAST', 'recent', 'ONWARD'), ('LAST', '-', 'ANY'), ('LAST', 'whole', 'BACK'))]
    results, begun = {}, time.perf_counter()
    folder = tempfile.mkdtemp()
    file = os.path.join(folder, 'evidence.sqlite')
    store = sqlite3.connect(file)
    store.executescript(TABLES.replace('ROWS', str(rows)).replace('COLS', str(cols)))
    store.executemany('INSERT INTO simulation VALUES (?,?,?)', [(one + 1, one // BLOCK + 1, one % BLOCK) for one in range(SIMS)])
    store.executemany('INSERT INTO setting VALUES (?,?,?,?,?,?,?,?)', [
        (one + 1, at + 1, *pair, *field, float(FIELDS[field])) for one, (at, pair, field) in enumerate(settings)])
    furthest = {}
    for target in targets:
        weigh, drawn = weights(draws[:target], numbers), np.bincount(draws[:target].ravel(), minlength=numbers)
        rank = np.argsort(np.argsort(-drawn, kind='stable'), kind='stable') + 1
        store.executemany('INSERT INTO weight VALUES (?,?,?,?,?)', [
            (target, one + 1, int(drawn[one]), float(weigh[one]), int(rank[one])) for one in range(numbers)])
        aims = [np.random.default_rng([target, seed, 7]).integers(1, SET + 1, size=(SIMS, 7)) for seed in range(SEEDS)]
        for seed in range(SEEDS):
            store.executemany('INSERT INTO aim VALUES (?,?,?,?)', [
                (target, seed + 1, block + 1, ''.join(map(chr, aims[seed][block * BLOCK:(block + 1) * BLOCK].ravel().tolist())))
                for block in range(SIMS // BLOCK)])
        launches = launched(name, draws, target)
        ways = {}
        for at, (pair, (seven, moves)) in enumerate(launches.items()):
            ways[pair] = None if pair[2] == 'ANY' else [
                rays.add(np.arctan2(*move[0]) if np.any(move[0]) else 1.) for move in moves]  # no direction: one radian from straight right
            store.executemany('INSERT INTO launch VALUES (?,?,?,?,?)', [
                (target, at + 1, turn + 1, int(one) + 1, ways[pair][turn] if ways[pair] else None) for turn, one in enumerate(seven)])
        for one, (_, pair, field) in enumerate(settings):
            for seed in range(SEEDS):
                directions = ways[pair] or [aims[seed][:, turn] for turn in range(7)]
                taken, first, more = fly_all(name, launches[pair][0], directions, rays, FIELDS[field] * weigh,
                                             np.random.default_rng([target, seed]))
                text = ''.join(map(chr, (first + 1).ravel().tolist()))
                store.executemany('INSERT INTO flown VALUES (?,?,?,?,?)', [
                    (one + 1, target, seed + 1, block + 1, text[7 * BLOCK * block:7 * BLOCK * (block + 1)])
                    for block in range(SIMS // BLOCK)])
                store.executemany('INSERT INTO again VALUES (?,?,?,?,?,?,?,?,?)', [(one + 1, target, seed + 1, *row) for row in more])
                results[one + 1, target, seed + 1] = taken + 1
                for turn in range(7):
                    if ways[pair]:
                        furthest[ways[pair][turn]] = max(furthest.get(ways[pair][turn], 0), int(first[:, turn].max()) or 10 ** 9,
                                                         10 ** 9 * int((first[:, turn] == 0).any()))
                for row in more:
                    furthest[row[3]] = max(furthest.get(row[3], 0), row[4] or 10 ** 9)
                if not ways[pair]:
                    furthest['ANY'] = max(furthest.get('ANY', 0), int(first.max()))
    flying = time.perf_counter() - begun
    store.executemany('INSERT INTO direction VALUES (?,?)', [(one, float(np.degrees(angle))) for one, angle in rays.angle.items()])
    for one, path in rays.path.items():
        places = min(path.shape[1], furthest.get('ANY', 0) if one <= SET else furthest.get(one, 0))
        store.executemany('INSERT INTO ray VALUES (?,?,?,?,?,?)', zip(
            [one] * places, range(1, places + 1), *(path[part, :places].astype(int).tolist() for part in (0, 1)),
            *(path[part, :places].tolist() for part in (2, 3)), strict=True))
    store.commit()
    flights = len(settings) * len(targets) * SEEDS * SIMS * 7
    kept = {table: store.execute('SELECT SUM(pgsize) FROM dbstat WHERE name = ?', (table,)).fetchone()[0]
            for table in ('flown', 'aim', 'ray')}
    print(f'\nTHE STORE: {len(settings)} settings, weighting on, {len(targets)} targets, {SEEDS} seeds, {SIMS:,} simulated predicted '
          f'draws: {flights:,} flights, {store.execute("SELECT COUNT(*) FROM again").fetchone()[0]} launched again; '
          f'made in {flying:.0f} seconds; '
          f'{os.path.getsize(file) / 1e6:.0f} MB {({one: f"{size / 1e6:.1f}" for one, size in kept.items()})}')
    each = (kept['flown'] + kept['aim']) / len(targets)
    print(f'   200 targets: {200 * each / 1e9:.1f} GB a game with the weighting on, as much again with it off')

    print('\nTHE CHECKS, every flight read back through the view `flight`:')
    begun, wrong, seen = time.perf_counter(), 0, 0
    sample = [one + 1 for one, (_, pair, field) in enumerate(settings) if (pair, field) in (
        (('LAST', 'recent', 'ONWARD'), ('outer', 60)), (('LAST', '-', 'ANY'), ('outer', 20)), (('LAST', 'whole', 'BACK'), ('inner', 20)))]
    for setting in sample:
        for target in targets:
            for seed in (1, SEEDS):
                told = np.array(store.execute('SELECT simulation, particle, final_number FROM flight WHERE setting=? AND target=? '
                                              'AND seed=?',
                                              (setting, target, seed)).fetchall())
                back = np.zeros((SIMS, 7), dtype=int)
                back[told[:, 0] - 1, told[:, 1] - 1] = told[:, 2]
                wrong += int((back != results[setting, target, seed]).sum()) + abs(len(told) - 7 * SIMS)
                wrong += sum(len(set(one)) < 7 for one in back.tolist())
                seen += len(told)
    print(f'   {seen:,} flights (a fixed vector, the random one and the trapped one): {wrong} differ, are missing, or repeat a number; '
          f'{seen / (time.perf_counter() - begun):,.0f} flights a second')
    begun = time.perf_counter()
    good = 0
    for (setting, target, seed), taken in results.items():
        text = ''.join(row[0] for row in store.execute('SELECT stops FROM flown WHERE setting=? AND target=? AND seed=? ORDER BY block',
                                                       (setting, target, seed)))
        good += len(np.frombuffer(text.encode('utf-32-le'), dtype=np.uint32)) == 7 * SIMS
    spent = time.perf_counter() - begun
    print(f'   unpacked in Python instead, all {good * 7 * SIMS:,} flights: {good * 7 * SIMS / spent / 1e6:,.0f} million a second')

    print('\nONE SIMULATED PREDICTED DRAW, the last of its seed, in SQL:')
    for setting, target in ((sample[1], 420), (sample[0], 420)):
        where = f'WHERE setting={setting} AND target={target} AND seed=5 AND simulation={SIMS}'
        begun = time.perf_counter()
        rows_ = store.execute(f'SELECT particle, start_number, degrees, number, flown, chance, weight_rank, what_happened FROM flight_path '
                              f'{where} ORDER BY particle, launch_no, place').fetchall()
        print(f'   setting {setting} ({" ".join(settings[setting - 1][1])}): {len(rows_)} steps in '
              f'{1000 * (time.perf_counter() - begun):.0f} thousandths of a second')
    for row in rows_[:6]:
        print(f'      particle {row[0]} from {row[1]:>2} at {row[2]:5.1f} degrees: number {row[3]:>2} after {row[4]:5.2f} boxes, chance '
              f'{100 * row[5]:4.1f}%, weighting rank {row[6]:>2}: {row[7]}')
    begun = time.perf_counter()
    one = store.execute('SELECT setting, target, seed, simulation, particle FROM again LIMIT 1').fetchone()
    legs = store.execute('SELECT launch_no, start_number, degrees, COUNT(*), SUM(what_happened = \'already taken\'), MAX(flown), '
                         'MAX(CASE WHEN what_happened = \'CAUGHT\' THEN number END) FROM flight_path WHERE setting=? AND target=? '
                         'AND seed=? AND simulation=? AND particle=? GROUP BY launch_no', one).fetchall()
    print(f'\nA FLIGHT LAUNCHED AGAIN, in SQL ({1000 * (time.perf_counter() - begun):.0f} thousandths of a second):')
    for row in legs:
        print(f'      launch {row[0]} from {row[1]} at {row[2]:.1f} degrees: {row[3]:,} circles met, {row[4]:,} already taken, '
              f'{row[5]:.1f} boxes: ' + (f'caught by {row[6]}' if row[6] else 'not caught'))
    store.close()


if __name__ == '__main__':
    main()
