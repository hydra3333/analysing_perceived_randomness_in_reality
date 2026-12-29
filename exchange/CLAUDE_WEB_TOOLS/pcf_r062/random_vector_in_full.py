"""R-062 (PCF), on FAIR INVENTED DRAWS ONLY: after the reviewer's joint turn 15 (495ba996).

THE RANDOM VECTOR TOLD IN FULL. Let ANY choose among 360 directions, one in the middle of every degree (0.5, 1.5, ...), so none runs
exactly along the board. On a wrapped board a direction's path is the same from every start, only shifted. So one small table holds, for
each direction, every circle centre near the path in order (rows down, columns across, boxes flown, distance off the centre). A flight is
then its direction and its stopping place; the number, the weighting and the chance follow in plain SQL, for any start, size and target.
ONE RULE FOR A FLIGHT THAT IS NOT CAUGHT: after 1,000 boxes it is launched again, from the same start, in a new direction.

THE STRICT CHECKS he asked for, for this and for the fixed vectors of every_flight.py: exact counts and distinct keys, seven different
numbers a seven, every step's state against the simulation's own tallies, and a planted missing line that must be noticed.
Run as any_angle.py."""
import os
import sqlite3
import tempfile
import time

import numpy as np

import av_games
import av_invented
from any_angle import simulate
from design_questions import BOARDS
from every_flight import fly
from first_pass_grid import FIELDS, launched
from weighted_fields import weights

SEVENS, REACH, WIDEST = 1000, 1000., 1.6
VIEWS = '''
CREATE VIEW step_any AS
    SELECT f.seven, f.particle, f.start_number, f.direction, r.place, w.number, r.flown, r.off, 1 - r.off / (:SIZE * w.weight) AS chance,
           w.weight_rank, r.place = f.stopped AS caught
    FROM flight_any f JOIN ray r ON r.direction = f.direction AND r.place <= f.stopped
    JOIN weight w ON w.number = (((f.start_number - 1) / :COLS + r.down) % :ROWS + :ROWS) % :ROWS * :COLS
                               + (((f.start_number - 1) % :COLS + r.across) % :COLS + :COLS) % :COLS + 1
    WHERE r.off < :SIZE * w.weight;
CREATE VIEW told_any AS
    SELECT s.*, CASE WHEN s.caught THEN 'CAUGHT' WHEN EXISTS (SELECT 1 FROM final e WHERE e.seven = s.seven AND e.particle < s.particle
           AND e.number = s.number) THEN 'already taken' ELSE 'missed' END AS what_happened FROM step_any s;
'''


def rays() -> tuple:
    """(rows down, columns across, boxes flown, off the centre), each (360, places): the circles near each direction's path, in order."""
    found = []
    for degree in range(360):
        way = np.array([np.sin(np.radians(degree + .5)), np.cos(np.radians(degree + .5))])
        long = int(abs(way[1]) > abs(way[0]))
        a = np.arange(-3, int(REACH) + 3) * (1 if way[long] >= 0 else -1)
        b = np.round(a * way[1 - long] / way[long])[:, None] + np.arange(-4, 5)
        centre = np.empty((*b.shape, 2))
        centre[..., long], centre[..., 1 - long] = a[:, None], b
        centre = centre.reshape(-1, 2)
        along, off = centre @ way, np.abs(centre[:, 0] * way[1] - centre[:, 1] * way[0])
        kept = np.flatnonzero((along > 1e-9) & (along < REACH) & (off < WIDEST) & np.any(centre != 0, axis=1))
        kept = kept[np.argsort(along[kept], kind='stable')]
        found.append((centre[kept, 0], centre[kept, 1], along[kept], off[kept]))
    places = min(len(one[0]) for one in found)
    return tuple(np.stack([one[column][:places] for one in found]) for column in range(4))


def fly_any(name: str, starts, radius: np.ndarray, sevens: int, rng, ray: tuple) -> tuple:
    """((sevens, 7) numbers, directions and stopping places; {(particle, tenth of the chance): [asked, caught, taken already]};
    how many were launched again). The tallies are those of the last launch of each."""
    (rows, cols), numbers = BOARDS[name], len(radius)
    down, across, _, off = ray
    free, every = np.ones((sevens, numbers), dtype=bool), np.arange(sevens)
    taken, direction = np.empty((sevens, 7), dtype=int), rng.integers(360, size=(sevens, 7))
    stopped, tally = np.empty((sevens, 7), dtype=int), np.zeros((7, 11, 3), dtype=int)
    again = 0
    for turn, start in enumerate(starts):
        flying = every
        while len(flying):
            waiting = flying
            for place in range(off.shape[1]):
                way = direction[waiting, turn]
                number = ((start // cols + down[way, place]) % rows * cols + (start % cols + across[way, place]) % cols).astype(int)
                known = np.minimum(number, numbers - 1)
                near = np.where(number < numbers, off[way, place] / np.maximum(radius[known], 1e-12), 9.)
                met = near < 1
                open_ = met & free[waiting, known]
                caught = open_ & (rng.random(len(waiting)) < 1 - near)
                tenth = np.minimum((10 * (1 - near[met])).astype(int), 9)
                for column, some in enumerate((open_, caught, met & ~open_)):
                    tally[turn, :10, column] += np.bincount(tenth[some[met]], minlength=10)
                taken[waiting[caught], turn], stopped[waiting[caught], turn] = number[caught], place + 1
                waiting = waiting[~caught]
                if not len(waiting):
                    break
            again, flying = again + len(waiting), waiting
            direction[flying, turn] = rng.integers(360, size=len(flying))
        free[every, taken[:, turn]] = False
    return taken, direction, stopped, tally, again


def timed(ray: tuple, size: float) -> float:
    """Seconds for 10,000 sevens of ANY at one size of circle, Powerball."""
    draws = np.array(av_invented.history(av_games.GAMES['POWERBALL'], 1)[0]) - 1
    begun = time.perf_counter()
    for seed in range(5):
        fly_any('POWERBALL', draws[400], size * weights(draws[:401], 35), 10000, np.random.default_rng(seed), ray)
    return (time.perf_counter() - begun) / 5


def main() -> None:
    ray = rays()
    print(f'FAIR INVENTED DRAWS ONLY. The table of paths: 360 directions x {ray[0].shape[1]:,} places = {ray[0].size:,} lines, as far as '
          f'{ray[2][:, -1].min():.0f} boxes, one table for '
          'every start, size, target and board.')
    for name in BOARDS:
        (rows, cols), numbers = BOARDS[name], av_games.GAMES[name].numbers
        draws, field = np.array(av_invented.history(av_games.GAMES[name], 1)[0]) - 1, ('outer', 20)
        target = len(draws) - 30
        weigh, size = weights(draws[:target], numbers), FIELDS[field]
        starts = draws[target - 1]
        begun = time.perf_counter()
        many, _, _, _, again = fly_any(name, starts, size * weigh, 100000, np.random.default_rng(1), ray)
        spent = (time.perf_counter() - begun) / 10
        angles = np.radians(np.arange(360) + .5)
        other = simulate(name, starts, [np.stack([np.sin(angles), np.cos(angles)], axis=1)] * 7, size * weigh, False, 2, tickets=400000)[0]
        a, b = (np.bincount(one.ravel(), minlength=numbers) / len(one) for one in (many, other))
        print(f'{name}, start LAST, vector ANY, {field[0]} {field[1]}%, weighted. Against fly.c with the same 360 directions: the largest '
              f'difference is {(np.abs(a - b) / np.sqrt(b * (1 - b) * (1 / 100000 + 1 / 400000))).max():.1f} standard errors, of '
              f'{numbers}. {again} of 700,000 flights launched again. NumPy '
              f'alone: {spent:.3f} seconds for 10,000 sevens')
        taken, direction, stopped, tally, again = fly_any(name, starts, size * weigh, SEVENS, np.random.default_rng(3), ray)
        with tempfile.TemporaryDirectory() as folder:
            store = sqlite3.connect(os.path.join(folder, 'any.sqlite'))
            store.executescript('''CREATE TABLE ray (direction INT, place INT, down INT, across INT, flown REAL, off REAL,
                                   PRIMARY KEY (direction, place)) WITHOUT ROWID;
                CREATE TABLE weight (number INTEGER PRIMARY KEY, weight REAL, weight_rank INT);
                CREATE TABLE flight_any (seven INT, particle INT, start_number INT, direction INT, stopped INT,
                                         PRIMARY KEY (seven, particle));
                ''' + VIEWS.replace(':SIZE', repr(size)).replace(':ROWS', str(rows)).replace(':COLS', str(cols)))
            far = int(stopped.max())
            store.executemany('INSERT INTO ray VALUES (?,?,?,?,?,?)', [
                (way, place + 1, int(ray[0][way, place]), int(ray[1][way, place]), ray[2][way, place], ray[3][way, place])
                for way in range(360) for place in range(far)])
            rank = np.argsort(np.argsort(-weigh, kind='stable'), kind='stable') + 1
            store.executemany('INSERT INTO weight VALUES (?,?,?)', [(one + 1, float(weigh[one]), int(rank[one])) for one in range(numbers)])
            store.executemany('INSERT INTO flight_any VALUES (?,?,?,?,?)', [
                (seven + 1, turn + 1, int(starts[turn]) + 1, int(direction[seven, turn]), int(stopped[seven, turn]))
                for seven in range(SEVENS) for turn in range(7)])
            store.execute('CREATE TABLE final AS SELECT seven, particle, number FROM step_any WHERE caught')
            store.execute('CREATE UNIQUE INDEX final_key ON final (seven, particle)')

            def faults() -> list:
                """What is wrong with what the views tell, in words; [] if nothing."""
                wrong = []
                told = store.execute('SELECT seven, particle, number FROM step_any WHERE caught').fetchall()
                if len(told) != 7 * SEVENS or len({one[:2] for one in told}) != 7 * SEVENS:
                    wrong.append(f'{len(told):,} endings where {7 * SEVENS:,} are due')
                if any(taken[seven - 1, particle - 1] + 1 != number for seven, particle, number in told):
                    wrong.append('an ending differs')
                if len({(seven, number) for seven, _, number in told}) != len(told):
                    wrong.append('a number is caught twice in one seven')
                states = np.zeros((7, 11, 3), dtype=int)
                for particle, tenth, state, count in store.execute(
                        'SELECT particle, MIN(CAST(10 * chance AS INT), 9), what_happened, COUNT(*) FROM told_any GROUP BY 1, 2, 3'):
                    for column in {'missed': (0,), 'CAUGHT': (0, 1), 'already taken': (2,)}[state]:
                        states[particle - 1, tenth, column] += count
                if (states != tally).any():
                    wrong.append(f'the steps differ from the tallies of the simulation in {(states != tally).sum()} of '
                                 f'{tally[:, :10].size} places')
                return wrong
            print(f'   the views against the simulation, {7 * SEVENS:,} flights, every step asked, caught or already taken ('
                  f'{tally[..., 0].sum():,}, {tally[..., 1].sum():,}, {tally[..., 2].sum():,}): {faults() or "no difference"}')
            seven = int(np.argmax(stopped.max(axis=1) * (stopped.max(axis=1) < 25))) + 1
            turn = int(np.argmax(stopped[seven - 1])) + 1
            print(f'   ONE FLIGHT of the random vector: seven {seven}, particle {turn}')
            for row in store.execute('SELECT start_number, direction, number, flown, chance, weight_rank, what_happened FROM told_any '
                                     'WHERE seven = ? AND particle = ? ORDER BY place', (seven, turn)):
                print(f'      from {row[0]} at {row[1] + .5} degrees: number {row[2]:>2} after {row[3]:5.2f} boxes, '
                      f'chance {100 * row[4]:4.1f}%, weighting rank {row[5]:>2}: {row[6]}')
            way, place = int(direction[seven - 1, turn - 1]), int(stopped[seven - 1, turn - 1])
            store.execute('DELETE FROM ray WHERE direction = ? AND place = ?', (way, place))
            print(f'   PLANTED: the line of that ending taken out of the table of paths. Noticed: {faults()}')
            store.close()
    print('THE TIME in NumPy alone, ANY, 10,000 sevens on one core here, weighted: ' + '; '.join(
        f'{circle} {part}% {timed(ray, size):.3f} s' for (circle, part), size in FIELDS.items()))
    name, target = 'POWERBALL', 420
    numbers, draws = av_games.GAMES[name].numbers, np.array(av_invented.history(av_games.GAMES[name], 1)[0]) - 1
    seven, moves = launched(name, draws, target)['LAST', 'recent', 'ONWARD']
    radius = FIELDS['outer', 60] * weights(draws[:target], numbers)
    taken, caught_at, paths = fly(name, seven, moves, radius, 50000, np.random.default_rng(5))
    again = np.stack([paths[turn][caught_at[:, turn] - 1, 0].astype(int) for turn in range(7)], axis=1)
    print(f'THE FIXED VECTORS (every_flight.py), 350,000 flights of one setting and target: endings that differ '
          f'{(again != taken).sum()}; sevens with a number twice {sum(len(set(one)) < 7 for one in taken.tolist())}')


if __name__ == '__main__':
    main()
