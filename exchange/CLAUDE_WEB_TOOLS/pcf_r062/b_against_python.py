"""R-062B (PCF), on FAIR INVENTED DRAWS ONLY: B's own flying held to plain Python (the reviewer's turn 31, M5).

B keeps no flights, so A's being right says little of B's rows of random numbers, its 360 directions, its batches and its adding up. Here
the one C routine (pcf_fly.c) flies B's repeats in batches, each batch counted and then let go: counts, halves, bins, tally, first and last
ticket.
Beside it the plain Python reference (pcf_preview.fly) flies the same repeats one at a time, each along its own row.
  1. Few repeats, an odd number, batches of 128 with a ragged last one: EVERYTHING B keeps, by the reference too.
  2. 10,300 repeats in batches of 10,000: each flight's end, for the repeats about the seam and the last ones, flight by flight.
  3. Powerball 1 drawn every time, circles up to 14 boxes: lawful, and as far from ordinary as can be.
  4. The most memory, for 10,000 and for 50,000 repeats, each in a program of its own (not on Windows).
Boxes that are not there are marked infinity, not 9. Cloud, gcc.
Run as b_whole_speed.py:   python3 -B b_against_python.py"""
import subprocess
import sys

import numpy as np

import b_repeats
import b_whole_speed as speed
import one_routine
import pcf_design_trial as trial

old = trial.old


class Case:
    """One board, draw, way and circle, ready for both forms."""

    def __init__(self, book: trial.Book, board: old.Board, target: int, way: tuple, field: tuple, seed: int) -> None:
        number = book.numbers[0] + target
        known = board.before(target, number)
        weight = np.maximum(known['times'], 1) * board.numbers / (board.places * target)
        self.radius = field[1] * field[3] * (weight if field[2] else np.ones(board.numbers))
        self.board, self.rank, self.reach = board, known['rank'].tolist(), float(self.radius.max())
        start, length, vector = way
        self.launches = board.starts(target, known)[start, 'RECENT' if length == 'NOT_USED' else length][vector]
        self.any, self.name = vector == old.ANY, (book.game, board.name, number, 'seed', book.pulses[seed - 1][1])

    def path(self, particle: int, turn) -> old.Path_:
        """The path of a particle; under ANY in one of the 360 directions."""
        one, _, down, across, _ = self.launches[particle]
        if self.any:
            down, across = trial.heading(int(turn))
        far = old.hypot(down, across)
        angle, heading = (1., (old.sin(1.), old.cos(1.))) if far < 1e-12 else (old.atan2(down, across), (down / far, across / far))
        return old.Path_(1, self.board, one, angle, heading, [self.radius.tolist()], self.reach, self.rank)

    def in_c(self, repeats: int, size: int, traced: dict = None) -> dict:
        """All that B keeps, the repeats flown in batches and each batch let go. traced: {repeat: nothing yet}: filled with the ends of its
        flights."""
        particles, numbers, half = len(self.launches), self.board.numbers, repeats // 2
        found = {'counts': np.zeros(numbers, dtype=int), 'half': np.zeros(numbers, dtype=int), 'bins': np.zeros((11, 4)),
                 'tally': [0, 1, 0]}
        tables = {}
        fixed = {} if self.any else {one: self.path(one, None) for one in range(particles)}

        def find(path: int, piece: int, wanted) -> tuple:
            if self.any:
                near, number = speed.shifted(tables, self.board, self.launches[path][0], piece, wanted, self.rank, self.reach)
                return np.where(near == 9., np.inf, near), number
            return trial.fixed(fixed[path], piece)
        for begin in range(0, repeats, size):
            some = min(size, repeats - begin)
            dice, headings = (b_repeats.Batch((use, *self.name), begin, some) for use in ('CATCH', 'ANY'))
            way = np.ascontiguousarray(np.floor(360 * headings.values[:, :particles]).astype(np.int64)) if self.any else None

            def more(dice=dice) -> np.ndarray:
                dice.more()
                return dice.values
            paths = one_routine.Paths(find, self.any)
            path = np.array([[paths.number_of(one) for one in range(particles)]])
            runs = one_routine.Runs(paths, path, np.ascontiguousarray(self.radius)[None], np.zeros(some, dtype=np.int64),
                                    np.arange(some), way, dice.values, more, numbers, particles, traced is not None)
            runs.fly(particles)
            found['counts'] += np.bincount(runs.caught.ravel(), minlength=numbers)
            found['half'] += np.bincount(runs.caught[:max(0, half - begin)].ravel(), minlength=numbers)
            found['bins'] += runs.bins[0, 0]
            again, most, passed = runs.tally[0].tolist()
            found['tally'] = [found['tally'][0] + again, max(found['tally'][1], most), found['tally'][2] + passed]
            if begin == 0:
                found['first'] = runs.caught[0].tolist()
            found['last'] = runs.caught[-1].tolist()
            for repeat in [one for one in traced or () if begin <= one < begin + some]:
                row, traced[repeat] = repeat - begin, []
                for particle in range(particles):
                    number, piece, step = (int(one[row, particle]) for one in (runs.caught, runs.piece, runs.step))
                    near = paths.given[path[0, particle], piece][0][way[row, particle] if self.any else 0]
                    traced[repeat].append((number, piece, step - int(np.isinf(near[:step]).sum())))     # no empty boxes, as the reference
        return found

    def in_python(self, repeat: int, bins: list) -> tuple:
        """(the numbers caught; each flight's (number, piece, step); how many flights passed a taken circle) of one repeat, by the
        reference. Counting starts from 0."""
        catch, headings = (b_repeats.Batch((use, *self.name), repeat, 1) for use in ('CATCH', 'ANY'))

        def dice():
            at = 0
            while True:
                while at >= catch.values.shape[1]:
                    catch.more()
                yield float(catch.values[0, at])
                at += 1
        turns, told = np.floor(360 * headings.values[0, :len(self.launches)]).astype(int), []
        flights = old.fly([self.path(one, turns[one]) for one in range(len(self.launches))], 0, self.board.numbers,
                          self.board.numbers - len(self.launches), dice(), bins, told)
        ends = []
        for path, place, number in flights:
            piece = next(i for i in range(len(path.rows)) if path.begins[i] < place <= path.begins[i + 1])
            ends.append((number, piece, place - path.begins[piece] - 1))
        return [number for _, _, number in flights], ends, len({order for order, *_, what in told if what == 'TAKEN'})


def cases(book: trial.Book) -> list:
    """Unlike each other on purpose: closed loops (ALL), ANY, the smallest and the largest circles, weighted or not."""
    target = len(book.numbers) - 1
    wanted = (('LAST_DRAW', 'ALL', old.AVERAGE), 0), (('LAST_DRAW', 'NOT_USED', old.ANY), 0), (('LEAST_DRAWN', 'ALL', old.ANY), 11), \
        (('MOST_DRAWN', 'RECENT', old.REVERSED), 11), (('LEAST_DRAWN', 'RECENT', old.SAME), 4), (('MOST_DRAWN', 'ALL', old.ANY), 8)
    return [Case(book, board, target, way, old.FIELDS[field], i % 5 + 1) for board in book.boards for i, (way, field) in enumerate(wanted)]


def all_of_it(case: Case, repeats: int, size: int) -> bool:
    """Whether everything that B keeps is the same by both."""
    ours, bins = case.in_c(repeats, size), [[[0, 0, 0., 0] for _ in range(11)] for _ in range(2)]
    caught, launches, passed = [], [], 0
    for repeat in range(repeats):
        its, ends, by = case.in_python(repeat, bins)
        caught.append(its)
        passed += by
        launches += [piece // old.PARTS + 1 for _, piece, _ in ends]
    counts, half = (np.bincount(np.array(some, dtype=int).ravel(), minlength=case.board.numbers)
                    for some in (caught, caught[:repeats // 2]))
    theirs = np.array(bins[0])
    return (ours['counts'] == counts).all() and (ours['half'] == half).all() and ours['first'] == caught[0] and ours['last'] == caught[-1] \
        and (ours['bins'][:, [0, 1, 3]] == theirs[:, [0, 1, 3]]).all() and np.abs(ours['bins'][:, 2] - theirs[:, 2]).max() < 1e-6 \
        and ours['tally'] == [sum(one > 1 for one in launches), max(launches), passed]


def main() -> None:
    for game in old.BOARDS:
        book = trial.Book(speed.Path(speed.tempfile.mkdtemp()) / 'b.sqlite', game, 'R062B', 1)
        its = cases(book)
        good = sum(all_of_it(case, 301, 128) for case in its)
        print(f'{game}: 301 repeats in batches of 128, all that B keeps: {good} of {len(its)} settings the same as the reference',
              flush=True)
        wrong = flights = 0
        for case in its:
            traced = {one: None for one in (*range(3), *range(9960, 10040), *range(10280, 10300))}
            case.in_c(10300, 10000, traced)
            for repeat, ends in traced.items():
                theirs = case.in_python(repeat, [[[0, 0, 0., 0] for _ in range(11)] for _ in range(2)])[1]
                wrong, flights = wrong + (ends != theirs), flights + len(ends)
        print(f'{game}: 10,300 repeats in batches of 10,000, {flights:,} flights about the seam and at the ends, each end by piece and '
              f'box: {wrong} repeats differ', flush=True)
    book = trial.Book(speed.Path(speed.tempfile.mkdtemp()) / 'b.sqlite', 'POWERBALL', 'R062B', 1)
    board = old.Board('POWERBALL', old.BOARDS['POWERBALL'][1], np.zeros((len(book.numbers), 1), dtype=int))
    its = [Case(book, board, len(book.numbers) - 1, way, old.FIELDS[11], 1) for way in old.WAYS]
    print(f'Powerball 1 drawn every time, circles up to {max(one.reach for one in its):.1f} boxes: '
          f'{sum(all_of_it(case, 301, 128) for case in its)} of {len(its)} ways the same as the reference', flush=True)
    for repeats in (10000, 50000):
        print(subprocess.run([sys.executable, '-B', __file__, str(repeats)], check=True, capture_output=True, text=True).stdout.strip())


def memory(repeats: int) -> None:
    import resource
    book = trial.Book(speed.Path(speed.tempfile.mkdtemp()) / 'b.sqlite', 'OZLOTTO', 'R062B', 1)
    for case in cases(book):
        case.in_c(repeats, 10000)
    print(f'{repeats:,} repeats in batches of 10,000, a few settings, each batch counted and let go: at most '
          f'{resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024:.0f} MB')


if __name__ == '__main__':
    memory(int(sys.argv[1])) if len(sys.argv) > 1 else main()
