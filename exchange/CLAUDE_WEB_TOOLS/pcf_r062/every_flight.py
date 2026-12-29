"""R-062 (PCF), on FAIR INVENTED DRAWS ONLY: every simulated flight, told in full, as tables and views.
The owner, 29 December 2026, 20:01: "I had in mind also detail for every prediction something like originating position, vector, final
capture position, path taken (maybe a link to another table or view) as (in order) [position traversed (including final), probability
density encountered at that position, probability weighting rank for the current draw, probability weighting for the current draw ...,
captured (true or false), etc]".

HIS LINK IS THE KEY: within a setting and target, all the sevens of a particle fly ONE path. So the path is kept once (table path), and a
flight needs only ONE character: at which circle on its path it was caught. Everything he asks for is then a view, in plain SQL: no random
number, no program. What a circle did is read off: before the last one, "missed", or "already taken" if an earlier particle of the same
seven has that number; at the last one, "CAUGHT".
Run as any_angle.py; it writes its database to a temporary folder and prints from it."""
import os
import sqlite3
import tempfile
import time
import zlib

import numpy as np

import av_games
import av_invented
from design_questions import BOARDS
from first_pass_grid import FIELDS, PAIRS, launched
from storing_the_intercepts import path
from weighted_fields import weights

SEVENS, SEEDS, FIRST = 10000, 5, 48                  # a flight caught at the first circle of its path is the character '1' (code 49)
TABLES = '''
CREATE TABLE setting (setting INTEGER PRIMARY KEY, start TEXT, memory TEXT, vector TEXT, circle TEXT, percent INT, weighting TEXT);
CREATE TABLE weight (target INT, number INT, drawn INT, expected REAL, weight REAL, weight_rank INT, PRIMARY KEY (target, number))
    WITHOUT ROWID;
CREATE TABLE launch (setting INT, target INT, particle INT, start_number INT, start_row INT, start_column INT, angle REAL,
    PRIMARY KEY (setting, target, particle)) WITHOUT ROWID;
CREATE TABLE path (setting INT, target INT, particle INT, step INT, number INT, boxes_flown REAL, off_centre REAL, chance REAL,
    PRIMARY KEY (setting, target, particle, step)) WITHOUT ROWID;
CREATE TABLE flown (setting INT, target INT, seed INT, caught_at TEXT, PRIMARY KEY (setting, target, seed));
CREATE VIEW flight AS
    SELECT f.setting, f.target, f.seed, s.value AS seven, l.particle, l.start_number, l.start_row, l.start_column, l.angle,
           unicode(substr(f.caught_at, 7 * (s.value - 1) + l.particle, 1)) - 48 AS caught_at,
           p.number AS final_number, p.boxes_flown, p.chance AS chance_there
    FROM flown f JOIN sevens s JOIN launch l ON l.setting = f.setting AND l.target = f.target
    JOIN path p ON p.setting = f.setting AND p.target = f.target AND p.particle = l.particle
         AND p.step = unicode(substr(f.caught_at, 7 * (s.value - 1) + l.particle, 1)) - 48;
CREATE VIEW flight_path AS
    SELECT f.setting, f.target, f.seed, f.seven, f.particle, f.start_number, f.angle, f.final_number, p.step, p.number, p.boxes_flown,
           p.off_centre, p.chance, w.drawn, w.weight, w.weight_rank,
           CASE WHEN p.step = f.caught_at THEN 'CAUGHT'
                WHEN EXISTS (SELECT 1 FROM flight e WHERE e.setting = f.setting AND e.target = f.target AND e.seed = f.seed
                             AND e.seven = f.seven AND e.particle < f.particle AND e.final_number = p.number) THEN 'already taken'
                ELSE 'missed' END AS what_happened
    FROM flight f JOIN path p ON p.setting = f.setting AND p.target = f.target AND p.particle = f.particle AND p.step <= f.caught_at
    JOIN weight w ON w.target = f.target AND w.number = p.number;
'''


def fly(name: str, starts, moves: list, radius: np.ndarray, sevens: int, rng) -> tuple:
    """((sevens, 7) numbers; (sevens, 7) the circle each was caught at; each particle's path as far as anyone flew)."""
    free, every = np.ones((sevens, av_games.GAMES[name].numbers), dtype=bool), np.arange(sevens)
    taken, caught_at, paths = np.empty((sevens, 7), dtype=int), np.empty((sevens, 7), dtype=int), []
    for turn, start in enumerate(starts):
        waiting, done, reach = every, 0, 25.
        while len(waiting):
            circles = path(name, int(start), moves[turn][0], radius, reach)
            for order in range(done, len(circles)):
                number = int(circles[order, 0])
                caught = free[waiting, number] & (rng.random(len(waiting)) < 1 - circles[order, 2])
                taken[waiting[caught], turn], caught_at[waiting[caught], turn], waiting = number, order + 1, waiting[~caught]
                if not len(waiting):
                    break
            done, reach = len(circles), reach * 2
        free[every, taken[:, turn]] = False
        paths.append(circles[:caught_at[:, turn].max()])
    return taken, caught_at, paths


def main() -> None:
    name = 'POWERBALL'
    (_, cols), numbers = BOARDS[name], av_games.GAMES[name].numbers
    draws = np.array(av_invented.history(av_games.GAMES[name], 1)[0]) - 1
    settings = [(pair, field) for pair in PAIRS if pair[2] != 'ANY' for field in FIELDS]
    targets, checked, small, longest = (270, 420), {}, [], 0
    with tempfile.TemporaryDirectory() as folder:
        file = os.path.join(folder, 'flights.sqlite')
        store = sqlite3.connect(file)
        store.executescript('CREATE TABLE sevens (value INTEGER PRIMARY KEY);' + TABLES)
        store.executemany('INSERT INTO sevens VALUES (?)', [(one + 1,) for one in range(SEVENS)])
        store.executemany('INSERT INTO setting VALUES (?,?,?,?,?,?,?)', [
            (at + 1, *pair, *field, 'on') for at, (pair, field) in enumerate(settings)])
        for target in targets:
            weigh, drawn = weights(draws[:target], numbers), np.bincount(draws[:target].ravel(), minlength=numbers)
            rank = np.empty(numbers, dtype=int)
            rank[np.argsort(-drawn, kind='stable')] = np.arange(numbers) + 1
            store.executemany('INSERT INTO weight VALUES (?,?,?,?,?,?)', [
                (target, one + 1, int(drawn[one]), 7 * target / numbers, float(weigh[one]), int(rank[one]))
                for one in range(numbers)])
            launches = launched(name, draws, target)
            for at, (pair, field) in enumerate(settings):
                seven, moves = launches[pair]
                radius, rng = FIELDS[field] * weigh, np.random.default_rng([target, at])
                taken, caught_at, paths = fly(name, seven, moves, radius, SEVENS * SEEDS, rng)
                store.executemany('INSERT INTO launch VALUES (?,?,?,?,?,?,?)', [
                    (at + 1, target, turn + 1, int(one) + 1, int(one) // cols + 1, int(one) % cols + 1,
                     float(np.degrees(np.arctan2(*moves[turn][0])) % 360)) for turn, one in enumerate(seven)])
                store.executemany('INSERT INTO path VALUES (?,?,?,?,?,?,?,?)', [
                    (at + 1, target, turn + 1, step + 1, int(row[0]) + 1, row[1], row[2] * radius[int(row[0])], 1 - row[2])
                    for turn, circles in enumerate(paths) for step, row in enumerate(circles)])
                longest = max(longest, int(caught_at.max()))
                for seed in range(SEEDS):
                    text = ''.join(map(chr, (caught_at[seed * SEVENS:(seed + 1) * SEVENS] + FIRST).ravel().tolist()))
                    small.append(len(zlib.compress(text.encode())) / len(text))
                    store.execute('INSERT INTO flown VALUES (?,?,?,?)', (at + 1, target, seed + 1, text))
                checked[at + 1, target] = taken + 1
        store.commit()
        chosen = settings.index((('LAST', 'recent', 'ONWARD'), ('outer', 60))) + 1
        print(f'FAIR INVENTED DRAWS ONLY. {name}, {len(settings)} settings (every pair but ANY, weighting on), targets {targets}, {SEEDS} '
              f'seeds of {SEVENS:,} sevens.\n\nONE SIMULATED SEVEN: SELECT * FROM flight WHERE setting={chosen} AND target=420 '
              'AND seed=1 AND seven=17')
        print('   particle  starts at (row, col)  angle  caught at circle  final number  boxes flown  chance there')
        where = f'WHERE setting={chosen} AND target=420 AND seed=1 AND seven=17'
        for row in store.execute('SELECT particle, start_number, start_row, start_column, angle, caught_at, final_number, boxes_flown, '
                                 f'chance_there FROM flight {where} ORDER BY particle'):
            print(f'   {row[0]:>8}  {row[1]:>9} ({row[2]}, {row[3]})     {row[4]:>5.0f}  {row[5]:>16}  {row[6]:>12}  {row[7]:>11.2f}  '
                  f'{100 * row[8]:>11.1f}%')
        print('\nTHE PATHS OF ITS LONGEST FLIGHTS, IN ORDER: SELECT * FROM flight_path WHERE (the same)')
        print('   particle  step  number  boxes flown  off centre  chance   times drawn  weight  weight rank  what happened')
        for row in store.execute('SELECT particle, step, number, boxes_flown, off_centre, chance, drawn, weight, weight_rank, '
                                 f'what_happened FROM flight_path {where} AND particle IN (SELECT particle FROM flight '
                                 f'{where} ORDER BY caught_at DESC LIMIT 3) '
                                 'ORDER BY particle, step'):
            print(f'   {row[0]:>8}  {row[1]:>4}  {row[2]:>6}  {row[3]:>11.2f}  {row[4]:>10.2f}  {100 * row[5]:>5.1f}%  {row[6]:>12}  '
                  f'{row[7]:>6.2f}  {row[8]:>11}  {row[9]}')
        begun = time.perf_counter()
        wrong = sum(checked[setting, target][(seed - 1) * SEVENS + seven - 1, particle - 1] != number
                    for setting, target, seed, seven, particle, number in store.execute(
                        f'SELECT setting, target, seed, seven, particle, final_number FROM flight WHERE setting={chosen}'))
        print(f'\nCHECK: the view flight against the simulation itself, all {len(targets) * SEEDS * SEVENS * 7:,} flights of that '
              f'setting: {wrong} differ ({time.perf_counter() - begun:.1f} seconds to read)')
        dice = store.execute("SELECT CAST(10 * chance AS INT), COUNT(*), SUM(what_happened = 'CAUGHT'), AVG(chance) FROM flight_path "
                             f"WHERE setting={chosen} AND target=420 AND seed=1 AND seven <= 2000 AND what_happened <> 'already taken' "
                             'GROUP BY 1').fetchall()
        print('HIS BINS from the view flight_path, 2,000 sevens: ' + '; '.join(
            f'{10 * tenth} to {10 * tenth + 10}%: asked {asked}, caught {100 * caught / asked:.0f}% (expected {100 * mean:.0f}%)'
            for tenth, asked, caught, mean in dice))
        has = store.execute("SELECT 1 FROM pragma_compile_options WHERE compile_options = 'ENABLE_DBSTAT_VTAB'").fetchone()
        sizes = {table: store.execute('SELECT SUM(pgsize) FROM dbstat WHERE name = ?', (table,)).fetchone()[0]
                 for table in ('path', 'flown')} if has else {}
        lines = store.execute('SELECT COUNT(*) FROM path').fetchone()[0]
        store.close()
        whole, whole_size = 200 * 2 / len(targets), os.path.getsize(file)
        print(f'THE SIZE: this trial {whole_size / 1e6:.0f} MB {({k: round(v / 1e6) for k, v in sizes.items()})}, {lines:,} path lines; '
              f'the longest flight caught at circle {longest}. The whole run of a game (200 targets, weighting on and '
              f'off): {whole * whole_size / 1e9:.0f} GB; '
              f'zipped, the flights take {100 * np.mean(small):.0f}% of that')


if __name__ == '__main__':
    main()
