"""PCF (R-062), step 2, the preview: a sample of A (R-062A, single prediction) on FAIR INVENTED DRAWS, whole, in the draft tables.

Throwaway: it is here so that the tables, the SQL and the reports can be looked at filled, and is not the program. It follows the baseline
v0.8: 276 settings, five seeds, TOP and then WORST by going on, the Powerball's own board, ANY, a number never drawn counted as drawn once
for the weighting, circles in the order of T-1 (whole millionths of a box, then the tie order, then row and column), and a draw written
whole or not at all. Two controls beside them, LAST and FREQUENCY. It makes the marked 200 draws, two after them and the next one, not yet
drawn.
Run from a_p_r_i_r_DEV with PYTHONPATH=src:DB/AV:
    python3 -B ../exchange/PCF/PREVIEW/pcf_preview.py <folder for the databases> [POWERBALL | OZLOTTO] [how many targets, the last ones]"""
import hashlib
import json
import platform
import random
import sqlite3
import sys
import time
from datetime import datetime
from math import atan2, ceil, cos, floor, hypot, pi, sin
from pathlib import Path

import numpy as np

import av_games
import av_invented
from evaluation.divisions import division

HERE = Path(__file__).resolve().parent
SEEDS = HERE.parents[1] / 'CLAUDE_WEB_TOOLS' / 'pcf_r062' / 'nist_seeds' / 'the_five_seeds.json'
# The invented histories. Oz Lotto's was chosen because one number has not come before the first of its 200 draws: his rule at work.
HISTORY, SINCE, MARKED = {'POWERBALL': 6202, 'OZLOTTO': 6216}, 2, 200
MILLION, PIECE, LIMIT, LAUNCHES, BLOCK = 1_000_000, 12, 1000, 1000, 64
PARTS = ceil(LIMIT / PIECE)
BOARDS = {'POWERBALL': ((1, 'MAIN', 35, 7, 5, 7), (2, 'POWERBALL', 20, 4, 5, 1)), 'OZLOTTO': ((1, 'MAIN', 47, 7, 7, 7),)}
STARTS, LENGTHS = ('LAST_DRAW', 'MOST_DRAWN', 'LEAST_DRAWN'), ('RECENT', 'ALL')
AVERAGE, REVERSED, SAME, ANY = 'EXIT_PLACE_AVERAGE', 'EXIT_PLACE_AVERAGE_REVERSED', 'SAME_NUMBER_AVERAGE', 'ANY'
WAYS = [(start, length, vector) for start in STARTS for length in LENGTHS for vector in (AVERAGE, REVERSED, SAME, ANY)
        if (start, length, vector) != ('LAST_DRAW', 'ALL', ANY)]
WAYS[WAYS.index(('LAST_DRAW', 'RECENT', ANY))] = ('LAST_DRAW', 'NOT_USED', ANY)
FIELDS = [(f'{size}_radius_{"weighted" if weighted else "unweighted"}', .5 if size == 'small' else .5 ** .5, weighted, share)
          for size in ('small', 'large') for weighted in (0, 1) for share in (.2, .6, 1.)]


def chances(*words):
    """One run of random numbers from 0 to 1, by name: blocks of 64, each from the SHA-256 of its name."""
    block = 0
    while True:
        name = '|'.join(str(word) for word in ('PCF', *words, 'block', block))
        raw = np.random.PCG64(int.from_bytes(hashlib.sha256(name.encode('ascii')).digest(), 'big')).random_raw(BLOCK)
        yield from ((raw >> np.uint64(11)) * 2. ** -53).tolist()
        block += 1


def first(many: int, *words) -> list:
    run = chances(*words)
    return [next(run) for _ in range(many)]


class Board:
    """A barrel with its history: draws x places, numbers from 0."""

    def __init__(self, game: str, facts: tuple, draws: np.ndarray) -> None:
        self.game, (self.id, self.name, self.numbers, self.rows, self.cols, self.places), self.draws = game, facts, draws
        at, size = np.stack([draws // self.cols, draws % self.cols], axis=2), np.array([self.rows, self.cols])
        step = (at[1:] - at[:-1] + size // 2) % size - size // 2
        self.step = np.where(2 * np.abs(step) == size, 0, step).astype(float)
        self.marks = np.zeros((len(draws), self.numbers), dtype=int)
        np.put_along_axis(self.marks, draws, 1, axis=1)

    def before(self, target: int, number: int) -> dict:
        """All that is known of every number from the draws before the target. target: its place in the history."""
        order = np.argsort(first(self.numbers, 'TIE', self.game, self.name, number), kind='stable')
        rank, last = np.empty(self.numbers, dtype=int), [(None, None)] * self.numbers
        rank[order] = np.arange(1, self.numbers + 1)
        for when in range(target):
            for place, one in enumerate(self.draws[when]):
                last[one] = (when, place)
        return {'times': self.marks[:target].sum(axis=0), 'recent': self.marks[max(0, target - 25):target].sum(axis=0), 'rank': rank,
                'last': last}

    def starts(self, target: int, known: dict) -> dict:
        """{(start, length): {vector: [(number, place, down, across, flag), ...]}}, by the draws before the target alone."""
        found, steps = {}, self.step[:target - 1]
        for length in LENGTHS:
            fade = .5 ** (np.arange(target - 2, -1, -1) / 3) if length == 'RECENT' else np.ones(target - 1)
            places = (fade[:, None, None] * steps).sum(axis=0) / fade.sum()
            for start in STARTS:
                if start == 'LAST_DRAW':
                    seven = self.draws[target - 1]
                else:
                    count = known['recent' if length == 'RECENT' else 'times']
                    seven = np.lexsort((known['rank'], -count if start == 'MOST_DRAWN' else count))[:self.places]
                vectors = {vector: [] for vector in (AVERAGE, REVERSED, SAME, ANY)}
                for order, number in enumerate(seven.tolist()):
                    _, last = known['last'][number]
                    place, flag = (order, 'NEVER_DRAWN') if last is None else (order if start == 'LAST_DRAW' else last, None)
                    when, where = np.nonzero(self.draws[:target - 1] == number)
                    moves = steps[when, where]
                    weight = .5 ** (np.arange(len(moves) - 1, -1, -1) / 3) if length == 'RECENT' else np.ones(len(moves))
                    own = (weight[:, None] * moves).sum(axis=0) / weight.sum() if len(moves) else places[place]
                    for vector, one, used, said in (
                            (AVERAGE, places[place], place + 1, flag), (REVERSED, -places[place], place + 1, flag),
                            (SAME, own, None if len(moves) else place + 1, None if len(moves) else 'BORROWED')):
                        nought = hypot(*one) < 1e-12
                        vectors[vector].append((number, used, float(one[0]) + 0., float(one[1]) + 0., 'NO_DIRECTION' if nought else said))
                    vectors[ANY].append((number, None, 0., 0., None))
                found[start, length] = vectors
        return found


class Path_:
    """A path with its turns: the boxes near it, in the order they are asked, found piece by piece; and what each kind of circle meets."""

    def __init__(self, key: int, board: Board, number: int, angle: float, heading: tuple, radii: list, reach: float, rank: list) -> None:
        self.key, self.board, self.number, self.angle, self.heading = key, board, number, angle, heading
        self.radii, self.reach, self.rank, self.rows, self.begins = radii, reach, rank, [], [0]
        self.met, self.furthest = [[] for _ in radii], [0] * len(radii)

    def piece(self, at: int) -> list:
        """[(launch, millionths, tie rank, row, col, number, near), ...] of the next 12 boxes of flight."""
        launch, part, board = at // PARTS, at % PARTS, self.board
        down, across = self.heading if not launch else (sin(self.angle + launch), cos(self.angle + launch))
        low, high = PIECE * MILLION * part, min(PIECE * (part + 1), LIMIT) * MILLION
        ends = [(down * d, across * d) for d in (low / MILLION, high / MILLION)]
        rows = np.arange(floor(min(e[0] for e in ends) - self.reach) - 1, ceil(max(e[0] for e in ends) + self.reach) + 2)
        cols = np.arange(floor(min(e[1] for e in ends) - self.reach) - 1, ceil(max(e[1] for e in ends) + self.reach) + 2)
        row, col = (one.ravel() for one in np.meshgrid(rows, cols, indexing='ij'))
        along, near = row * down + col * across, np.abs(row * across - col * down)
        whole = np.floor(along * MILLION + .5).astype(np.int64)
        number = (self.number // board.cols + row) % board.rows * board.cols + (self.number % board.cols + col) % board.cols
        keep = (along > 0) & (whole <= high) & ((whole > low) | (part == 0)) & (near < self.reach) & (number < board.numbers)
        row, col, near, whole, number = row[keep], col[keep], near[keep], whole[keep], number[keep]
        near, rank = np.where(near < 1e-9, 0., near), np.array(self.rank)[number]
        order = np.lexsort((col, row, rank, whole))
        return list(zip([launch + 1] * len(order), whole[order].tolist(), rank[order].tolist(), row[order].tolist(), col[order].tolist(),
                        number[order].tolist(), near[order].tolist()))

    def circles(self, kind: int, at: int) -> list:
        """[(place among the path's boxes, chance, number), ...] of one kind of circle in one piece."""
        known = self.met[kind]
        while len(known) <= at:
            now = len(known)
            if now == len(self.rows):
                self.rows.append(self.piece(now))
                self.begins.append(self.begins[-1] + len(self.rows[-1]))
            radius, begin = self.radii[kind], self.begins[now] + 1
            known.append([(begin + i, 1 - one[6] / radius[one[5]], one[5]) for i, one in enumerate(self.rows[now])
                          if one[6] < radius[one[5]]])
        return known[at]

    def kept(self) -> tuple:
        """The boxes that some flight met, and where each box is, by its place."""
        found, where, reached = [], {}, [(far, radius) for far, radius in zip(self.furthest, self.radii) if far]
        for begin, rows in zip(self.begins, self.rows):
            for place, one in enumerate(rows, begin + 1):
                if any(place <= far and one[6] < radius[one[5]] for far, radius in reached):
                    found.append((self.key, *one[:5], one[5] + 1, one[6]))
                    where[place] = one
        return found, where


def fly(paths: list, kind: int, numbers: int, leave: int, dice, bins: dict, told: list = None) -> list:
    """The flights [(path, place where it ended, number), ...] until `leave` numbers are left.
    bins: [end][tenth][asked, caught, the sum of their chances, taken]."""
    taken, flights = [False] * numbers, []
    while len(flights) < numbers - leave:
        path, at, caught = paths[len(flights) % len(paths)], 0, None
        sorted_ = bins[len(flights) >= len(paths)]
        while caught is None:
            if at == LAUNCHES * PARTS:
                raise SystemExit('STOPPED: a particle was not caught in 1,000 launches')
            for place, chance, number in path.circles(kind, at):
                one = sorted_[10 if chance == 1 else int(10 * chance)]
                if taken[number]:
                    what, one[3] = 'TAKEN', one[3] + 1
                else:
                    what = 'CAUGHT' if next(dice) < chance else 'MISSED'
                    one[0], one[2] = one[0] + 1, one[2] + chance
                if told is not None:
                    told.append((len(flights) + 1, number + 1, chance, what))
                if what == 'CAUGHT':
                    one[1], caught = one[1] + 1, place
                    break
            at += 1
        taken[number] = True
        flights.append((path, caught, number))
        path.furthest[kind] = max(path.furthest[kind], caught)
    return flights


def begin(base: sqlite3.Connection, game: str, numbers: list, seeds: list) -> None:
    """The tables, the dictionary and the lists: what never changes."""
    text = (HERE / 'pcf_definition.sql').read_text('ascii')
    base.executescript(text)
    from pcf_documents import dictionary
    base.executemany('INSERT INTO dictionary VALUES (?,?,?)', dictionary(text))
    first_marked = numbers[-1] - SINCE - MARKED + 1
    base.execute('INSERT INTO experiment VALUES (?,?,?,?,?,?,?,?,?)', (
        'R062A', game, 'INVENTED', 1, 1, first_marked, first_marked + MARKED - 1, 'baseline v0.8, preview',
        datetime.now().isoformat(' ', 'seconds')))
    base.executemany('INSERT INTO barrel VALUES (?,?,?,?,?,?)', BOARDS[game])
    points = av_games.GAMES[game].points_table()
    for hits in range(8):
        for more in range(2 if game == 'POWERBALL' else min(3, 7 - hits) + 1):
            won = division(game, hits, powerball_match=more) if game == 'POWERBALL' else division(game, hits, supplementary_matches=more)
            base.execute('INSERT INTO prize VALUES (?,?,?,?)', (hits, more, won or 0, int(points[won or 0])))
    base.executemany('INSERT INTO seed VALUES (?,?,?)', [(i + 1, *one) for i, one in enumerate(seeds)])
    base.executemany('INSERT INTO way VALUES (?,?,?,?)', [(i + 1, *one) for i, one in enumerate(WAYS)])
    base.executemany('INSERT INTO field VALUES (?,?,?,?,?)', [(i + 1, *one) for i, one in enumerate(FIELDS)])
    recipes = [(way + 1, kind + 1, seed + 1, None) for way in range(len(WAYS)) for kind in range(len(FIELDS)) for seed in range(len(seeds))]
    recipes += [(None, None, None, 'LAST'), (None, None, None, 'FREQUENCY')]
    base.executemany('INSERT INTO recipe VALUES (?,?,?,?,?)', [(i + 1, *one) for i, one in enumerate(recipes)])
    base.commit()


def score(ticket: list, ball, drawn: list, also: list, real_ball, last: list, game: str) -> tuple:
    hits = len(set(ticket) & set(drawn))
    return hits, int(ball == real_ball) if game == 'POWERBALL' else len(set(ticket) & set(also)), len(set(ticket) & set(last)), \
        len(set(ticket) & set(last) & set(drawn))


def main(folder: Path, game: str, only: int = None) -> None:
    game_ = av_games.GAMES[game].through(av_games.GAMES[game].last + SINCE)
    mains, more = av_invented.history(game_, HISTORY[game])
    numbers, mains = list(range(game_.first, game_.last + 1)), np.array(mains) - 1
    balls = [int(20 * one) for one in first(len(mains), 'INVENTED POWERBALLS', HISTORY[game])]
    boards = [Board(game, facts, mains if facts[0] == 1 else np.array(balls)[:, None]) for facts in BOARDS[game]]
    seeds = [(one['timeStamp'], one['outputValue']) for one in json.loads(SEEDS.read_text())['seeds']]
    file = folder / f'R062A_SINGLE_{game}_INVENTED_PREVIEW.sqlite'
    file.unlink(missing_ok=True)
    sys.path.insert(0, str(HERE))
    base = sqlite3.connect(file)
    begin(base, game, numbers, seeds)
    base.executemany('INSERT INTO draw VALUES (?,?)', [(number, ball + 1 if game == 'POWERBALL' else None)
                                                       for number, ball in zip(numbers, balls)])
    base.executemany('INSERT INTO drawn VALUES (?,?,?)', [(number, place + 1, one + 1) for number, seven in zip(numbers, mains.tolist())
                                                          for place, one in enumerate(seven)])
    base.executemany('INSERT INTO scoring_only VALUES (?,?)', [(number, one) for number, three in zip(numbers, more) for one in three])
    print_ = hashlib.sha256(json.dumps([numbers, mains.tolist(), balls]).encode()).hexdigest()
    base.execute('INSERT INTO run VALUES (1,?,?,?,?,?,NULL)', (f'invented history {HISTORY[game]}', numbers[-1], print_,
                 f'Python {platform.python_version()}, NumPy {np.__version__}, SQLite {sqlite3.sqlite_version}',
                 datetime.now().isoformat(' ', 'seconds')))
    base.commit()
    targets = list(range(len(numbers) - SINCE - MARKED, len(numbers) + 1))[-(only or MARKED + SINCE + 1):]
    keys, begun, samples, pick = {'path': 0, 'set': 0, 'prediction': 0}, time.perf_counter(), {}, random.Random(1)
    for done, target in enumerate(targets, 1):
        one_target(base, game, boards, target, numbers, mains, more, balls, seeds, keys, samples, pick)
        base.commit()
        if done % 20 == 0 or done == len(targets):
            took = time.perf_counter() - begun
            left = took / done * (len(targets) - done)
            print(f'Completed={done}/{len(targets)} ({100 * done / len(targets):.1f}%) Elapsed={took:.0f}s Remaining={left:.0f}s '
                  f'Game={game} Target={numbers[0] + target} Size={file.stat().st_size / 1e6:,.0f}MB', flush=True)
    base.execute("UPDATE run SET run_ended = ? WHERE run_id = 1", (datetime.now().isoformat(' ', 'seconds'),))
    base.commit()
    base.execute('ANALYZE')
    base.commit()
    wrong = circles = swapped = noticed = 0
    for prediction, by_board in samples.items():
        for board, told in by_board.items():
            got = base.execute('SELECT order_of_capture, number, chance, outcome FROM v_met JOIN barrel ON brl_name = barrel '
                               'WHERE prediction = ? AND brl_id = ? '
                               'ORDER BY order_of_capture, launch, millionths, tie_rank, box_row, box_col', (prediction, board)).fetchall()
            circles += len(told)
            wrong += differ(got, told)
            pair = next((i for i in range(len(told) - 1) if told[i][0] == told[i + 1][0] and told[i][1] != told[i + 1][1]), None)
            if pair is not None:                                             # planted: two circles of one flight, the wrong way round
                swapped += 1
                noticed += differ(got, told[:pair] + [told[pair + 1], told[pair]] + told[pair + 2:])
    print(f'{game}: {len(samples)} predictions told by v_met and set beside the run, in order: {circles:,} circles met, '
          f'{wrong} boards that differ; two circles put the wrong way round on purpose: noticed in {noticed} of {swapped} boards; '
          f'foreign keys broken: {len(base.execute("PRAGMA foreign_key_check").fetchall())}; {file.stat().st_size / 1e6:,.0f} MB')


def differ(got: list, told: list) -> bool:
    """Whether what the view tells is not what the run did, circle by circle in the order met."""
    return len(got) != len(told) or any(a[:2] != b[:2] or a[3] != b[3] or abs(a[2] - b[2]) > 1e-9 for a, b in zip(got, told))


def one_target(base, game, boards, target, numbers, mains, more, balls, seeds, keys, samples, pick) -> None:
    number, known_draw = numbers[0] + target, target < len(numbers)
    base.execute('INSERT INTO target VALUES (?,1,?,?,?)', (number, target, numbers[-1], datetime.now().isoformat(' ', 'seconds')))
    sets, every, rows, paths_all = {}, [], [], []
    for way, (start, length, vector) in enumerate(WAYS):
        for seed in range(len(seeds)) if vector == ANY else (None,):
            keys['set'] += 1
            sets[way, seed] = keys['set']
            every.append((keys['set'], number, way + 1, None if seed is None else seed + 1))
    base.executemany('INSERT INTO launch_set VALUES (?,?,?,?)', every)
    flights, left_all, bins = {}, {}, {}
    for board in boards:
        known = board.before(target, number)
        base.executemany('INSERT INTO number_before VALUES (?,?,?,?,?,?,?,?)', [
            (number, board.id, one + 1, int(known['times'][one]), int(known['recent'][one]), None if when is None else numbers[when],
             None if place is None else place + 1, int(known['rank'][one])) for one, (when, place) in enumerate(known['last'])])
        weight = np.maximum(known['times'], 1) * board.numbers / (board.places * target)
        radii = [(size * share * (weight if weighted else np.ones(board.numbers))).tolist() for _, size, weighted, share in FIELDS]
        reach, paths, rank = max(map(max, radii)), {}, known['rank'].tolist()

        def path(one: int, down: float, across: float) -> Path_:
            far = hypot(down, across)
            angle = 1. if far < 1e-12 else atan2(down, across)
            heading = (sin(1.), cos(1.)) if far < 1e-12 else (down / far, across / far)
            if (one, heading) not in paths:
                keys['path'] += 1
                paths[one, heading] = Path_(keys['path'], board, one, angle, heading, radii, reach, rank)
            return paths[one, heading]
        ways, headings = board.starts(target, known), {}
        for seed, (_, pulse) in enumerate(seeds):
            turned = [(floor(360 * one) + .5) * pi / 180 for one in first(board.places, 'ANY', game, board.name, number, 'seed', pulse)]
            headings[seed] = [(sin(one), cos(one)) for one in turned]
        for way, (start, length, vector) in enumerate(WAYS):
            chosen = ways[start, 'RECENT' if length == 'NOT_USED' else length][vector]
            for seed in range(len(seeds)) if vector == ANY else (None,):
                its = [(one, place, *(headings[seed][i] if vector == ANY else (down, across)), flag)
                       for i, (one, place, down, across, flag) in enumerate(chosen)]
                fly_on = [path(one, down, across) for one, _, down, across, _ in its]
                rows.extend((sets[way, seed], board.id, i + 1, place, down, across, flag, along.key)
                            for i, ((_, place, down, across, flag), along) in enumerate(zip(its, fly_on)))
                for with_ in range(len(seeds)) if seed is None else (seed,):
                    for kind in range(len(FIELDS)):
                        recipe = (way * len(FIELDS) + kind) * len(seeds) + with_ + 1
                        sorted_ = bins.setdefault((way + 1, kind + 1, board.id), [[[0, 0, 0., 0] for _ in range(11)] for _ in range(2)])
                        told = samples.setdefault(keys['prediction'] + recipe, {}).setdefault(board.id, []) \
                            if (recipe * 7919 + target) % 2503 == 0 else None
                        dice = chances('CATCH', game, board.name, number, 'seed', seeds[with_][1])
                        flights[recipe, board.id] = fly(fly_on, kind, board.numbers, board.places, dice, sorted_, told)
        where = {}
        base.executemany('INSERT INTO path VALUES (?,?,?,?,?,?)', [(one.key, number, board.id, one.number + 1, *one.heading)
                                                                   for one in paths.values()])
        for one in paths.values():
            found, where[one.key] = one.kept()
            base.executemany('INSERT INTO path_box VALUES (?,?,?,?,?,?,?,?)', found)
        paths_all.append(where)
    base.executemany('INSERT INTO start VALUES (?,?,?,?,?,?,?,?)', rows)
    count, tickets, scores, flown, made = len(WAYS) * len(FIELDS) * len(seeds), [], [], [], []
    last, drawn = mains[target - 1].tolist(), mains[target].tolist() if known_draw else None

    def ticket(key: int, end: str, seven: list, ball) -> None:
        tickets.append((key, end, ' '.join(str(one + 1) for one in sorted(seven)), ball + 1 if game == 'POWERBALL' else None))
        if known_draw:
            scores.append((key, end, *score(seven, ball, drawn, [one - 1 for one in more[target]], balls[target], last, game)))
    for recipe in range(1, count + 1):
        key, (way, rest) = keys['prediction'] + recipe, divmod(recipe - 1, len(FIELDS) * len(seeds))
        made.append((key, number, recipe, sets[way, rest % len(seeds) if WAYS[way][2] == ANY else None]))
        ends = []
        for board, where in zip(boards, paths_all):
            its = flights[recipe, board.id]
            for order, (path_, place, one) in enumerate(its, 1):
                box = where[path_.key][place]
                flown.append((key, board.id, order, box[0], box[1], box[3], box[4], one + 1))
            caught = [one for _, _, one in its]
            ends.append((caught[:board.places], [one for one in range(board.numbers) if one not in set(caught)]))
        for i, end in enumerate(('TOP', 'WORST')):
            ticket(key, end, ends[0][i], ends[1][i][0] if len(ends) > 1 else None)
    for i, control in enumerate(('LAST', 'FREQUENCY'), 1):
        key = keys['prediction'] + count + i
        made.append((key, number, count + i, None))
        orders = [np.lexsort((board.before(target, number)['rank'], -board.marks[:target].sum(axis=0))).tolist() for board in boards]
        if control == 'LAST':
            ticket(key, 'TOP', last, balls[target - 1])
        else:
            ticket(key, 'TOP', orders[0][:7], orders[1][0] if len(orders) > 1 else None)
            ticket(key, 'WORST', orders[0][-7:], orders[1][-1] if len(orders) > 1 else None)
    keys['prediction'] += count + 2
    base.executemany('INSERT INTO prediction VALUES (?,?,?,?)', made)
    base.executemany('INSERT INTO flight VALUES (?,?,?,?,?,?,?,?)', flown)
    base.executemany('INSERT INTO ticket VALUES (?,?,?,?)', tickets)
    base.executemany('INSERT INTO score VALUES (?,?,?,?,?,?)', scores)
    base.executemany('INSERT INTO chance_bin VALUES (?,?,?,?,?,?,?,?,?,?)', [
        (number, *key, 'WORST' if end else 'TOP', tenth, one[0], one[1], one[2], one[3]) for key, both in bins.items()
        for end, tenths in enumerate(both) for tenth, one in enumerate(tenths) if one[0] or one[3]])


if __name__ == '__main__':
    for game_name in [sys.argv[2]] if len(sys.argv) > 2 else list(BOARDS):
        main(Path(sys.argv[1]), game_name, int(sys.argv[3]) if len(sys.argv) > 3 else None)
