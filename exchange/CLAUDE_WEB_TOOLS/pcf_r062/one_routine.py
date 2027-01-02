"""PCF (R-062), on FAIR INVENTED DRAWS ONLY: the owner's question of 2 January 2027, 14:36: do A and B not share a common code base, so
that C for the one is C for the other? "keeping a common code base is a good thing of itself" (14:43).

The flying had been split in two because plain Python is only fast for B when 10,000 runs are flown side by side. In C that reason
falls away. Here ONE routine (pcf_fly.c) takes a list of runs: from A one for each recipe of a draw, TOP and then on to WORST, every
flight's end noted; from B the repeats of one setting. Both databases are set beside those of the plain Python forms of
pcf_design_trial.py, row for row; the chances added up in the bins to a millionth. And timed: all the work of A and of B on a draw.
Cloud, gcc, one core.
Run as b_whole_speed.py:   python3 -B one_routine.py <draws of A> <draws of B> [repeats]"""
import ctypes
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

import b_whole_speed as speed
import pcf_design_trial as trial

HERE, old = Path(__file__).resolve().parent, trial.old
WHOLE, PLACE = ctypes.c_int64, ctypes.c_void_p


def built():
    made = Path(tempfile.mkdtemp()) / 'pcf_fly.so'
    subprocess.run(['gcc', '-O2', '-shared', '-fPIC', '-o', str(made), str(HERE / 'pcf_fly.c')], check=True)
    fly = ctypes.CDLL(str(made)).fly
    fly.restype, fly.argtypes = WHOLE, [WHOLE] * 7 + [PLACE] * 10 + [WHOLE] + [PLACE] * 11
    return fly


FLY = built()


def where(array):
    """An array's place in memory; nothing for none."""
    return None if array is None else array.__array_interface__['data'][0]


class Paths:
    """The paths of one board and draw, as the routine wants them: the pieces there are so far."""

    def __init__(self, find, turning: bool) -> None:
        """find: (path, piece, the directions wanted) -> (near, number), each directions x boxes.  turning: a path has 360 directions."""
        self.find, self.turning, self.given, self.names, self.pieces, self.room = find, turning, {}, {}, 1, 64
        self.tables = self.empty()

    def empty(self) -> tuple:
        slots = self.room * self.pieces
        return tuple((PLACE * slots)() for _ in range(3)) + (np.zeros(slots, dtype=np.int64),)

    def number_of(self, path) -> int:
        """Its number in the tables; a new one gets the next."""
        if path not in self.names:
            self.names[path] = len(self.names)
            if len(self.names) > self.room:
                self.grow(2 * self.room, self.pieces)
        return self.names[path]

    def grow(self, room: int, pieces: int) -> None:
        self.room, self.pieces = room, pieces
        self.tables = self.empty()
        for path, piece in self.given:
            self.point(path, piece)

    def point(self, path: int, piece: int) -> None:
        slot, (near, number, made) = path * self.pieces + piece, self.given[path, piece]
        for table, one in zip(self.tables, (where(near), where(number), where(made), near.shape[1])):
            table[slot] = one

    def give(self, path: int, piece: int, directions) -> None:
        """One more piece of a path; of a turning one, for these directions."""
        if piece >= old.PARTS * old.LAUNCHES:
            raise SystemExit('STOPPED: a particle was not caught in 1,000 launches')
        made = None
        if self.turning:
            made = self.given[path, piece][2] if (path, piece) in self.given else np.zeros(360, dtype=np.uint8)
            if made[directions].all():
                return
            made[directions] = 1
            directions = np.flatnonzero(made)
        self.given[path, piece] = *self.find(path, piece, directions), made
        if piece < self.pieces:
            self.point(path, piece)
        else:
            self.grow(self.room, max(piece + 1, 2 * self.pieces))


class Runs:
    """A list of runs, and where each has got to."""

    def __init__(self, paths: Paths, path, radius, setting, row, way, dice, more, numbers: int, room: int, noted: bool) -> None:
        """dice: the random numbers, rows x columns.  more: a function that gives them with more columns."""
        self.paths, self.path, self.radius, self.setting, self.row, self.way = paths, path, radius, setting, row, way
        self.dice, self.more, self.numbers, self.room, many = dice, more, numbers, room, len(setting)
        self.done, self.at, self.used = (np.zeros(many, dtype=np.int64) for _ in range(3))
        self.taken, self.through, self.wants = (np.zeros(size, dtype=np.uint8) for size in (many * numbers, many, many))
        self.caught = np.zeros((many, room), dtype=np.int64)
        self.piece, self.step = (np.zeros((many, room), dtype=np.int64) if noted else None for _ in range(2))
        self.bins, self.tally = np.zeros((len(path), 2, 11, 4)), np.zeros((len(path), 3), dtype=np.int64)
        self.tally[:, 1] = 1

    def fly(self, flights: int) -> None:
        """On until every run has made that many flights."""
        particles = self.path.shape[1]
        while FLY(len(self.setting), particles, self.numbers, flights, old.PARTS, self.paths.pieces, self.room, *self.paths.tables[:2],
                  where(self.paths.tables[3]), self.paths.tables[2], *map(where, (self.path, self.radius, self.setting, self.row, self.way,
                                                                                self.dice)), self.dice.shape[1],
                  *map(where, (self.done, self.at, self.used, self.taken, self.through, self.caught, self.piece, self.step, self.bins,
                               self.tally, self.wants))):
            if (self.wants == 2).any():
                self.dice = self.more()
            short = np.flatnonzero(self.wants == 1)
            particle = self.done[short] % particles
            path, piece = self.path[self.setting[short], particle], self.at[short]
            for one, which in set(zip(path.tolist(), piece.tolist())):
                who = (path == one) & (piece == which)
                self.paths.give(one, which, None if self.way is None else np.unique(self.way[short[who], particle[who]]))


class ForB:
    """B: as pcf_design_trial.many, whose work it does: the repeats of one setting and seed."""

    def __init__(self) -> None:
        self.paths = {}

    def many(self, pieces: list, turn, radius: np.ndarray, dice: trial.Rows) -> tuple:
        """pieces: for each particle its path, as path_of() made it."""
        way = None if turn is None else np.ascontiguousarray(turn[:, :len(pieces)])
        name = dice.name[1:4], way is not None
        if name not in self.paths:                                                  # another board or draw: the old ones are done with
            self.paths = {key: one for key, one in self.paths.items() if key[0] == name[0]}
            self.paths[name] = Paths(None, way is not None), {}
        paths, found = self.paths[name]
        numbers = []
        for piece in pieces:
            start = piece.__defaults__[0]                                           # the starting number (ANY), or the path itself
            numbers.append(paths.number_of(start))
            found.setdefault(numbers[-1], piece)
        paths.find = lambda path, piece, wanted: found[path](piece, wanted)

        def more() -> np.ndarray:
            dice.more()
            return dice.values
        everyone = np.zeros(dice.repeats, dtype=np.int64)
        runs = Runs(paths, np.array([numbers]), np.ascontiguousarray(radius)[None], everyone, np.arange(dice.repeats), way, dice.values,
                    more, len(radius), len(pieces), False)
        runs.fly(len(pieces))
        return runs.caught, runs.bins[0, 0], (dice.repeats * len(pieces), *runs.tally[0].tolist())


class ForA:
    """A: as pcf_preview.fly. The trial asks for one run at a time; here they are only put on a list, and all of a board and draw are flown
    in one call as soon as the first result is needed (pcf_preview.Path_.kept)."""

    def __init__(self) -> None:
        self.plain, self.kept, self.jobs, self.name, self.dice = old.chances, old.Path_.kept, [], None, {}

    def chances(self, *name):
        if name[0] != 'CATCH':                                                      # headings, ties, invented draws
            return self.plain(*name)
        if name[1:4] != self.name:
            self.name, self.dice = name[1:4], {}
        if name not in self.dice:
            self.dice[name] = trial.Rows(name, 1)
        return name

    def fly(self, paths: list, kind: int, numbers: int, leave: int, dice: tuple, bins: list, told: list = None) -> list:
        self.jobs.append((paths, kind, numbers, leave, dice, bins, []))
        return self.jobs[-1][-1]

    def fly_all(self) -> None:
        jobs, self.jobs = self.jobs, []
        (first, _, numbers, leave, *_), rows = jobs[0], list(self.dice)
        known = {}

        def find(path: int, at: int, _) -> tuple:
            one = known[path]
            while len(one.rows) <= at:
                one.rows.append(one.piece(len(one.rows)))
                one.begins.append(one.begins[-1] + len(one.rows[-1]))
            return trial.fixed(one, at)

        def dice() -> np.ndarray:
            return np.vstack([self.dice[name].values for name in rows])

        def more() -> np.ndarray:
            for name in rows:
                self.dice[name].more()
            return dice()
        paths = Paths(find, False)
        path = np.array([[paths.number_of(one) for one in job[0]] for job in jobs])
        known.update({number: one for one, number in paths.names.items()})
        every = np.arange(len(jobs))
        runs = Runs(paths, path, np.array([job[0][0].radii[job[1]] for job in jobs]), every, np.array([rows.index(job[4]) for job in jobs]),
                    None, dice(), more, numbers, numbers - leave, True)
        runs.fly(len(first))                                                        # TOP; the other board's could come between
        runs.fly(numbers - leave)                                                   # and on, until WORST is left
        caught, piece, step = runs.caught.tolist(), runs.piece.tolist(), runs.step.tolist()
        for job, (its, kind, *_, bins, result) in enumerate(jobs):
            for end in range(2):
                for tenth, facts in enumerate(runs.bins[job, end].tolist()):
                    for fact, one in enumerate(facts):
                        bins[end][tenth][fact] += one if fact == 2 else int(one)
            for order, (number, at, step_) in enumerate(zip(caught[job], piece[job], step[job])):
                one = its[order % len(its)]
                place = one.begins[at] + step_ + 1
                one.furthest[kind] = max(one.furthest[kind], place)
                result.append((one, place, number))

    def __enter__(self) -> None:
        def kept(path: old.Path_) -> tuple:
            if self.jobs:
                self.fly_all()
            return self.kept(path)
        old.fly, old.chances, old.Path_.kept = self.fly, self.chances, kept

    def __exit__(self, *_) -> None:
        old.Path_.kept = self.kept


def rows_of(book: trial.Book) -> dict:
    """{table: its rows}, without the times of day."""
    tables = [name for name, in book.base.execute("SELECT name FROM sqlite_schema WHERE type = 'table' ORDER BY 1")]
    found = {name: sorted(book.base.execute(f'SELECT * FROM {name}').fetchall(), key=repr) for name in tables
             if name not in ('experiment', 'run', 'made', 'chance_bin')}
    found['chance_bin'] = book.base.execute('SELECT * FROM chance_bin ORDER BY 1, 2, 3, 4, 5, 6, 7').fetchall()
    return found


def alike(a: dict, b: dict) -> bool:
    return all(a[name] == b[name] for name in a if name != 'chance_bin') and len(a['chance_bin']) == len(b['chance_bin']) and all(
        one[:9] + one[10:] == two[:9] + two[10:] and abs(one[9] - two[9]) < 1e-6 for one, two in zip(a['chance_bin'], b['chance_bin']))


def main(draws_a: int, draws_b: int, repeats: int) -> None:
    folder, plain, spent = Path(tempfile.mkdtemp()), (old.fly, old.chances, trial.turned), {}
    for game in old.BOARDS:
        for what, draws, forms in (('A', draws_a, ('plain Python', 'the one routine in C')),
                                   ('B', draws_b, ('plain Python, side by side', 'the one routine in C'))):
            first = None
            for form in forms:
                shared = ForA() if what == 'A' else ForB()
                if what == 'B':
                    trial.turned = speed.shifted
                    trial.many = shared.many if 'C' in form else lambda *given: speed.many(*given, speed.in_numpy)
                book = trial.Book(folder / 'one.sqlite', game, f'R062{what}', 1 if what == 'A' else repeats)
                last = len(book.numbers) - 1
                if what == 'A' and 'C' in form:
                    with shared:
                        did = book.run(trial.WHOLE, last, last + 1 - draws)
                else:
                    did = book.run(trial.WHOLE, last, last + 1 - draws)
                old.fly, old.chances, trial.turned = plain
                its, each = rows_of(book), did['seconds'] / did['draws']
                first = first or its
                spent[what, form] = spent.get((what, form), 0) + each
                same = 'the same' if alike(first, its) else 'DIFFERENT'
                flights = f" ({len(its['flight']):,} flights)" if what == 'A' else ''
                print(f'{game}, {what}, {form}: {each:.2f} s a draw; rows {same}{flights}; checks {did["faults"] or "all sound"}',
                      flush=True)
    for (what, form), each in spent.items():
        print(f'BOTH GAMES, 201 draws, one worker, {what}, {form}: {each * 201 / 60:.1f} minutes; a new draw of each: {each:.1f} s')


if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 10000)
