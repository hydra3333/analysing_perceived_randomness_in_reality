"""PCF (R-062), step 5: a trial of the whole design's tables, on FAIR INVENTED DRAWS ONLY. Not the program: that is built at step 7a.

It fills the tables of pcf_definition.sql the way the real program will, for a few draws of each game:
  A, in three runs: run 1 makes the draws with a shortened list (RADIUS_SHARE 20 and 60%), the last of them not drawn yet; run 2, one
  draw later, scores that saved forecast, makes the next one, and adds 100% to the old draws, where wider circles meet new boxes on old
  paths; run 3 has nothing to do but its checks. Then the same draws made at once with the whole list, to compare.
  A run stopped between its last draw and its checks, with a fault in it: the next start must find it.
  B, for a few draws, in the same tables: every repeat with its own row of random numbers, ANY whole, to 1,000 boxes and on. And B with few
  repeats in two runs, seed 5 first and the others later, beside B made at once.
Then flights told by v_met beside the run, circle by circle; the checks of pcf_checks.sql, and each of them again with faults planted: mine
and those of the reviewer's turn 31.
The flying is the preview's (exchange/PCF/PREVIEW/pcf_preview.py); B's, many repeats at once, is written here.
Run from a_p_r_i_r_DEV with PYTHONPATH=src:src/methods:DB/AV:../exchange/PCF/PREVIEW:
    python3 -B ../exchange/PCF/DESIGN/pcf_design_trial.py <folder> <draws of A> <draws of B> [repeats]"""
import hashlib
import json
import platform
import re
import sqlite3
import sys
from datetime import datetime
from math import floor, pi
from pathlib import Path
from time import perf_counter

import numpy as np

import av_games
import av_invented
import pcf_preview as old
from evaluation.divisions import division

HERE = Path(__file__).resolve().parent
TEXT, CHECKS = (HERE / 'pcf_definition.sql').read_text('ascii'), (HERE / 'pcf_checks.sql').read_text('ascii')
THOUSANDS, BLOCK = 100_000, old.BLOCK
EACH = re.compile(r'-- check (\w+): [^\n]*\n(?:--[^\n]*\n)*((?:WITH|SELECT).*?);', re.S)
WHOLE = {'STARTING_NUMBERS_TYPE': old.STARTS, 'PRIOR_HISTORY_LENGTH_CONSIDERED': old.LENGTHS,
         'INITIAL_VECTOR_TYPE': (old.AVERAGE, old.REVERSED, old.SAME, old.ANY),
         'CIRCLE': tuple(dict.fromkeys(one[0] for one in old.FIELDS)), 'RADIUS_SHARE': (.2, .6, 1.), 'SEED': (1, 2, 3, 4, 5)}


def now() -> str:
    return datetime.now().isoformat(' ', 'seconds')


class Book:
    """One database, with the draws it may know of so far."""

    def __init__(self, file: Path, game: str, experiment: str, repeats: int) -> None:
        file.unlink(missing_ok=True)
        self.file, self.game, self.experiment, self.repeats = file, game, experiment, repeats
        game_ = av_games.GAMES[game].through(av_games.GAMES[game].last + old.SINCE)
        mains, self.more = av_invented.history(game_, old.HISTORY[game])
        self.numbers, self.mains = list(range(game_.first, game_.last + 1)), np.array(mains) - 1
        self.balls = [int(20 * one) for one in old.first(len(mains), 'INVENTED POWERBALLS', old.HISTORY[game])]
        self.pulses = [(one['timeStamp'], one['outputValue']) for one in json.loads(old.SEEDS.read_text())['seeds']]
        self.boards = [old.Board(game, facts, self.mains if facts[0] == 1 else np.array(self.balls)[:, None])
                       for facts in old.BOARDS[game]]
        self.base = base = sqlite3.connect(file)
        base.executescript(TEXT)
        base.execute('PRAGMA foreign_keys = ON')
        from pcf_documents import dictionary
        base.executemany('INSERT INTO dictionary VALUES (?,?,?)', dictionary(TEXT))
        last = self.numbers[-1] - old.SINCE
        base.execute('INSERT INTO experiment VALUES (1,?,?,?,?,?,?,?,?,?,?,?)', (
            experiment, game, 'INVENTED', 'FIVE', repeats, int(experiment == 'R062A'), last - old.MARKED + 1, last, 'design trial',
            'PCF|<use>|<game>|<barrel>|<target>|seed|<pulse>|block|<k>; SHA-256; PCG64; raw >> 11, x 2^-53; rows of 64', now()))
        base.executemany('INSERT INTO barrel VALUES (?,?,?,?,?,?)', old.BOARDS[game])
        points = av_games.GAMES[game].points_table()
        for hits in range(8):
            for extra in range(2 if game == 'POWERBALL' else min(3, 7 - hits) + 1):
                won = (division(game, hits, powerball_match=extra) if game == 'POWERBALL'
                       else division(game, hits, supplementary_matches=extra)) or 0
                base.execute('INSERT INTO prize VALUES (?,?,?,?)', (hits, extra, won, int(points[won])))
        base.commit()
        self.known, self.samples = 0, {}

    def learn(self, through: int) -> None:
        """Take in the draws up to a place in the history, as the source held them then."""
        for at in range(self.known, through):
            number = self.numbers[at]
            self.base.execute('INSERT INTO draw VALUES (?,?)', (number, self.balls[at] + 1 if self.game == 'POWERBALL' else None))
            self.base.executemany('INSERT INTO drawn VALUES (?,?,?)',
                                  [(number, place + 1, int(one) + 1) for place, one in enumerate(self.mains[at])])
            self.base.executemany('INSERT INTO scoring_only VALUES (?,?)', [(number, one) for one in self.more[at]])
        self.known = through

    def begin_run(self, lists: dict) -> int:
        """A row for the run and its lists; the values of the loops that are new, and the recipes they bring, get the next numbers."""
        base = self.base
        key = base.execute('SELECT COUNT(*) + 1 FROM run').fetchone()[0]
        digest = hashlib.sha256(json.dumps([self.numbers[:self.known], self.mains[:self.known].tolist()]).encode()).hexdigest()
        base.execute('INSERT INTO run VALUES (?,?,?,?,?,?,?,1,?,NULL)', (
            key, 'invented', self.numbers[self.known - 1], digest, 'trial', 'trial',
            f'Python {platform.python_version()}, NumPy {np.__version__}, SQLite {sqlite3.sqlite_version}, {platform.system()}', now()))
        base.executemany('INSERT INTO asked VALUES (?,?,?)',
                         [(key, loop, str(round(100 * one) if loop == 'RADIUS_SHARE' else one)) for loop, its in lists.items()
                          for one in its])

        def known(table: str, columns: str, row: tuple) -> int:
            """The key of a row of a list, made if it is new."""
            where = ' AND '.join(f'{one} IS ?' for one in columns.split(','))
            first = base.execute(f"SELECT name FROM pragma_table_info('{table}') WHERE pk = 1").fetchone()[0]
            found = base.execute(f'SELECT {first} FROM {table} WHERE {where}', row).fetchone()
            if found:
                return found[0]
            made = base.execute(f'SELECT COALESCE(MAX({first}), 0) + 1 FROM {table}').fetchone()[0]
            base.execute(f'INSERT INTO {table} ({first},{columns}) VALUES (?{",?" * len(row)})', (made, *row))
            return made
        for one in lists['SEED']:
            base.execute('INSERT INTO seed VALUES (?,?,?) ON CONFLICT DO NOTHING', (one, *self.pulses[one - 1]))
        names, fields = 'way_starting_numbers_type,way_prior_history_length_considered,way_initial_vector_type', {}
        ways = {way: known('way', names, way) for way in old.WAYS if way[0] in lists['STARTING_NUMBERS_TYPE']
                and way[1] in (*lists['PRIOR_HISTORY_LENGTH_CONSIDERED'], 'NOT_USED') and way[2] in lists['INITIAL_VECTOR_TYPE']}
        for name, size, weighted, share in old.FIELDS:
            if name in lists['CIRCLE'] and share in lists['RADIUS_SHARE']:
                field = name, size, weighted, share
                fields[field] = known('field', 'fld_circle,fld_size,fld_weighted,fld_share', field)
        columns, recipes = 'rcp_kind,rcp_way_id,rcp_fld_id,rcp_sed_id', {}
        for way, way_id in ways.items():
            for field, field_id in fields.items():
                for seed in lists['SEED']:
                    recipes[known('recipe', columns, ('COMBINATION', way_id, field_id, seed))] = (way, way_id, field, field_id, seed)
        self.pools = {}
        if self.experiment == 'R062B' and len(lists['SEED']) == 5:
            for way, way_id in ways.items():
                for field, field_id in fields.items():
                    self.pools[way_id, field_id] = known('recipe', columns, ('FIVE_SEEDS', way_id, field_id, None))
        self.controls = {kind: known('recipe', columns, (kind, None, None, None)) for kind in ('LAST', 'FREQUENCY')}
        self.recipes = recipes
        return key

    def run(self, lists: dict, through: int, first: int) -> dict:
        """One start of the command, when the source holds the draws up to `through`: what is missing from target `first` on,
        and the next."""
        begun, base, self.first = perf_counter(), self.base, first
        self.learn(through)
        key, made = self.begin_run(lists), 0
        for target in range(first, through + 1):
            have = {one for one, in base.execute('SELECT prd_rcp_id FROM prediction WHERE prd_id BETWEEN ? AND ?',
                                                 (self.numbers[0] * THOUSANDS + target * THOUSANDS,
                                                  self.numbers[0] * THOUSANDS + target * THOUSANDS + THOUSANDS - 1))}
            missing = {one: facts for one, facts in self.recipes.items() if one not in have}
            if missing:
                self.one_draw(key, target, missing, not have)
                base.commit()
                made += 1
        scored = self.score(key)
        unfinished = [one for one, in base.execute('SELECT run_id FROM run WHERE run_ended IS NULL ORDER BY 1')]
        faults = {name: many for one in unfinished for name, many in self.faults(one).items()}
        if not faults:                                              # the real program writes the report before this line
            base.executemany('UPDATE run SET run_ended = ? WHERE run_id = ?', [(now(), one) for one in unfinished])
        base.commit()
        return {'run': key, 'draws': made, 'scored': scored, 'seconds': perf_counter() - begun, 'faults': faults}

    def faults(self, key: int) -> dict:
        """{check: how many faults} of those that find any; the keys too."""
        its = {'run': key, 'first': self.numbers[0] + self.first}
        found = {name: len(self.base.execute(words, its).fetchall()) for name, words in EACH.findall(CHECKS)}
        found['keys'] = len(self.base.execute('PRAGMA foreign_key_check').fetchall())
        return {name: many for name, many in found.items() if many}

    def score(self, key: int) -> int:
        """Score every saved ticket whose draw is known and that has no score yet."""
        rows = []
        for prediction, end, seven, ball, target in self.base.execute(
                'SELECT tkt_prd_id, tkt_end, tkt_numbers, tkt_powerball, prd_tgt_number FROM draw JOIN prediction ON prd_id BETWEEN '
                'drw_number * 100000 AND drw_number * 100000 + 99999 JOIN ticket ON tkt_prd_id = prd_id LEFT JOIN score ON '
                'scr_prd_id = tkt_prd_id AND scr_end = tkt_end WHERE scr_prd_id IS NULL'):
            at = target - self.numbers[0]
            its = {int(one) for one in seven.split()}
            drawn, last = (set((self.mains[one] + 1).tolist()) for one in (at, at - 1))
            extra = int(ball == self.balls[at] + 1) if ball else len(its & set(self.more[at]))
            rows.append((prediction, end, key, len(its & drawn), extra, len(its & last), len(its & last & drawn)))
        self.base.executemany('INSERT INTO score VALUES (?,?,?,?,?,?,?)', rows)
        return len(rows)

    def one_draw(self, key: int, target: int, missing: dict, fresh: bool) -> None:
        """Everything of one draw that the lists ask for and is not there. fresh: the draw has nothing at all yet."""
        base, number = self.base, self.numbers[0] + target
        top = number * THOUSANDS
        if fresh:
            base.execute('INSERT INTO target VALUES (?,?)', (number, target))
        base.execute('INSERT INTO made VALUES (?,?,?,?)', (top + key, number, key, now()))
        paths = {(brl, one, down, across): path for path, brl, one, down, across in base.execute(
            'SELECT pth_id, pth_brl_id, pth_number, pth_down, pth_across FROM path WHERE pth_id BETWEEN ? AND ?',
            (top, top + THOUSANDS - 1))}
        put = {name: [] for name in ('launch_set', 'path', 'start', 'path_box', 'prediction', 'flight', 'ticket', 'chance_bin',
                                     'capture_count', 'flight_tally', 'example_ticket')}
        keeps, results, fields = self.experiment == 'R062A', {}, list(dict.fromkeys(facts[2:4] for facts in missing.values()))
        for board in self.boards:
            known = board.before(target, number)
            if fresh:
                base.executemany('INSERT INTO number_before VALUES (?,?,?,?,?,?,?,?)', [
                    (number, board.id, one + 1, int(known['times'][one]), int(known['recent'][one]),
                     None if when is None else self.numbers[when], None if place is None else place + 1, int(known['rank'][one]))
                    for one, (when, place) in enumerate(known['last'])])
            weight = np.maximum(known['times'], 1) * board.numbers / (board.places * target)
            radii = [(field[1] * field[3] * (weight if field[2] else np.ones(board.numbers))).tolist() for field, _ in fields]
            rank, reach, held = known['rank'].tolist(), max(map(max, radii)), {}

            def path(one: int, down: float, across: float) -> old.Path_:
                far = old.hypot(down, across)
                nought = far < 1e-12
                heading = (old.sin(1.), old.cos(1.)) if nought else (down / far, across / far)
                name = (board.id, one + 1, *heading)
                if name not in held:
                    if name not in paths:
                        paths[name] = top + len(paths) + 1
                        put['path'].append((paths[name], number, *name))
                    held[name] = old.Path_(paths[name], board, one, 1. if nought else old.atan2(down, across), heading, radii, reach, rank)
                return held[name]
            ways, tables, sets, dice = board.starts(target, known), {}, {}, {}
            for recipe, (way, way_id, field, field_id, seed) in missing.items():
                (start, length, vector), kind, pulse = way, fields.index((field, field_id)), self.pulses[seed - 1][1]
                its = ways[start, 'RECENT' if length == 'NOT_USED' else length][vector]
                name = ('CATCH', self.game, board.name, number, 'seed', pulse)
                if vector == old.ANY:
                    turns = [floor(360 * one) for one in old.first(board.places, 'ANY', *name[1:])]
                    its = [(one, None, *heading(turn), None) for (one, *_), turn in zip(its, turns)]
                chosen = way_id * 1000 + (seed if vector == old.ANY else 0)
                if chosen not in sets and (keeps or vector != old.ANY):
                    sets[chosen] = [path(one, down, across) for one, _, down, across, _ in its]
                    if board.id == 1:
                        put['launch_set'].append((top + chosen, number, way_id, seed if vector == old.ANY else None))
                    for particle, (one, place, down, across, flag) in enumerate(its, 1):
                        own = vector == old.SAME and flag != 'BORROWED' and known['last'][one][0] is not None and place is None
                        put['start'].append((top + chosen, board.id, particle, None if own or vector == old.ANY else place, down, across,
                                             int(vector == old.SAME and place is not None), int(flag == 'NO_DIRECTION'),
                                             sets[chosen][particle - 1].key))
                if keeps:
                    bins = results.setdefault(('bins', way_id, field_id, 0, board.id),
                                              [[[0, 0, 0., 0] for _ in range(11)] for _ in range(2)])
                    told = self.samples.setdefault((top + recipe, board.id), []) if (recipe * 7919 + target) % 211 == 0 else None
                    results[recipe, board.id] = old.fly(sets[chosen], kind, board.numbers, board.places, old.chances(*name),
                                                        bins, told)
                    continue
                if seed not in dice:
                    dice[seed] = Rows(name, self.repeats), Rows(('ANY', *name[1:]), self.repeats)
                catch, headings = dice[seed]
                if vector == old.ANY:
                    turn = np.floor(360 * headings.values[:, :board.places]).astype(int)
                    pieces = [lambda at, used, one=one: turned(tables, board, one, at, used, rank, reach)
                              for one, *_ in its]
                else:
                    turn, pieces = None, [lambda at, used, one=one: fixed(one, at) for one in sets[chosen]]
                results[recipe, board.id], bins, tally = many(pieces, turn, np.array(radii[kind]), catch)
                results['bins', way_id, field_id, seed, board.id] = [bins, None]
                put['flight_tally'].append((top + recipe, board.id, *tally))
            if keeps:
                where = {}
                for one in held.values():
                    found, where[one.key] = one.kept()
                    put['path_box'] += found
                for recipe in missing:
                    for order, (path_, place, one) in enumerate(results[recipe, board.id], 1):
                        box = where[path_.key][place]
                        put['flight'].append((top + recipe, board.id, order, box[0], box[1], box[3], box[4], one + 1))
        self.tickets(key, target, missing, fresh, results, put)
        for name, both in results.items():
            if name[0] == 'bins':
                for end, tenths in zip(('TOP', 'WORST'), both):
                    put['chance_bin'] += [(number, *name[1:], end, tenth, int(one[0]), int(one[1]), float(one[2]), int(one[3]))
                                          for tenth, one in enumerate(tenths if tenths is not None else ()) if one[0] or one[3]]
        again = ' ON CONFLICT DO NOTHING'
        for name, rows in put.items():
            if rows:
                base.executemany(f'INSERT INTO {name} VALUES ({",".join("?" * len(rows[0]))})' + (
                    again if name in ('launch_set', 'start', 'path_box') else ' ON CONFLICT DO UPDATE SET bin_asked = bin_asked + '
                    'excluded.bin_asked, bin_caught = bin_caught + excluded.bin_caught, bin_expected = bin_expected + '
                    'excluded.bin_expected, bin_taken = bin_taken + excluded.bin_taken' if name == 'chance_bin' else ''), rows)
        self.pool(key, target)

    def tickets(self, key: int, target: int, missing: dict, fresh: bool, results: dict, put: dict) -> None:
        """The predictions, and TOP and WORST of each."""
        number, pb = self.numbers[0] + target, len(self.boards) > 1
        top = number * THOUSANDS

        def one(recipe: int, sets, ends: dict) -> None:
            put['prediction'].append((top + recipe, number, recipe, top + key, sets))
            for end, (seven, ball) in ends.items():
                put['ticket'].append((top + recipe, end, words(seven), int(ball) + 1 if pb else None))

        def words(seven) -> str:
            return ' '.join(str(one + 1) for one in sorted(int(one) for one in seven))
        ranks = [board.before(target, number)['rank'] for board in self.boards]
        for recipe, (way, way_id, _, field_id, seed) in missing.items():
            lcs = top + way_id * 1000 + (seed if way[2] == old.ANY else 0)
            if self.experiment == 'R062A':
                caught = [[one for _, _, one in results[recipe, board.id]] for board in self.boards]
                left = [[one for one in range(board.numbers) if one not in set(its)] for board, its in zip(self.boards, caught)]
                one(recipe, lcs, {'TOP': (caught[0][:7], caught[1][0] if pb else None),
                                  'WORST': (left[0], left[1][0] if pb else None)})
                continue
            orders = []
            for board, rank in zip(self.boards, ranks):
                caught = results[recipe, board.id]
                whole, half = (np.bincount(its.ravel(), minlength=board.numbers) for its in (caught, caught[:len(caught) // 2]))
                put['capture_count'] += [(top + recipe, board.id, i + 1, int(a), int(b)) for i, (a, b) in enumerate(zip(whole, half))]
                orders.append(np.lexsort((rank, -whole)))
            for which, at in (('FIRST', 0), ('LAST', -1)):
                put['example_ticket'].append((top + recipe, which, words(results[recipe, 1][at]),
                                              int(results[recipe, 2][at, 0]) + 1 if pb else None))
            one(recipe, None if way[2] == old.ANY else lcs, both(orders, pb))
        if fresh:
            orders = [np.lexsort((rank, -board.marks[:target].sum(axis=0))) for board, rank in zip(self.boards, ranks)]
            one(self.controls['LAST'], None, {'TOP': (self.mains[target - 1], self.balls[target - 1])})
            one(self.controls['FREQUENCY'], None, both(orders, pb))


    def pool(self, key: int, target: int) -> None:
        """B's five seeds added up, wherever all five are there and their sum is not."""
        base, number, pb = self.base, self.numbers[0] + target, len(self.boards) > 1
        top, ranks = number * THOUSANDS, [board.before(target, number)['rank'] for board in self.boards]
        singles = {}
        for recipe, (_, way_id, _, field_id, _) in self.recipes.items():
            singles.setdefault((way_id, field_id), []).append(top + recipe)
        for name, recipe in self.pools.items():
            if base.execute('SELECT 1 FROM prediction WHERE prd_id = ?', (top + recipe,)).fetchone():
                continue
            orders = []
            for board, rank in zip(self.boards, ranks):
                counted = np.array([many_ for many_, in base.execute(
                    f"SELECT SUM(cnt_times) FROM capture_count WHERE cnt_prd_id IN ({','.join(map(str, singles[name]))}) AND "
                    'cnt_brl_id = ? GROUP BY cnt_number ORDER BY cnt_number', (board.id,))])
                orders.append(np.lexsort((rank, -counted)))
            base.execute('INSERT INTO prediction VALUES (?,?,?,?,NULL)', (top + recipe, number, recipe, top + key))
            base.executemany('INSERT INTO ticket VALUES (?,?,?,?)', [
                (top + recipe, end, ' '.join(str(one + 1) for one in sorted(seven.tolist())), int(ball) + 1 if pb else None)
                for end, (seven, ball) in both(orders, pb).items()])


def both(orders: list, pb: bool) -> dict:
    """{'TOP': (seven, Powerball), 'WORST': ...}: the first and the last of each order."""
    return {'TOP': (orders[0][:7], orders[1][0] if pb else None), 'WORST': (orders[0][-7:], orders[1][-1] if pb else None)}


def heading(turn: int) -> tuple:
    angle = (turn + .5) * pi / 180
    return old.sin(angle), old.cos(angle)


class Rows:
    """One run of random numbers for many repeats: each block is one generator, and repeat r goes along row r. Row 1 is A's own run."""

    def __init__(self, name: tuple, repeats: int) -> None:
        self.name, self.repeats, self.values = name, repeats, np.zeros((repeats, 0))
        self.more()

    def more(self) -> None:
        words = '|'.join(str(word) for word in ('PCF', *self.name, 'block', self.values.shape[1] // BLOCK))
        raw = np.random.PCG64(int.from_bytes(hashlib.sha256(words.encode('ascii')).digest(), 'big')).random_raw(BLOCK * self.repeats)
        self.values = np.hstack([self.values, ((raw >> np.uint64(11)) * 2. ** -53).reshape(self.repeats, BLOCK)])


def fixed(path: old.Path_, at: int) -> tuple:
    """(how near, number) of the boxes of one piece of a path, each 1 x boxes."""
    kept = path.__dict__.setdefault('arrays', {})
    if at not in kept:
        rows = path.piece(at)
        kept[at] = np.array([[one[6] for one in rows]]), np.array([[one[5] for one in rows]], dtype=int)
    return kept[at]


def turned(tables: dict, board: old.Board, number: int, at: int, used: np.ndarray, rank: list, reach: float) -> tuple:
    """The same for the 360 directions of ANY: 360 x boxes, made for the directions in use; infinity where there is none."""
    near, label, made = tables.setdefault((number, at), (np.full((360, 1), np.inf), np.zeros((360, 1), dtype=int), set()))
    wanted = set(used.tolist()) - made
    if wanted:
        rows = {}
        for turn in wanted:
            down, across = heading(turn)
            rows[turn] = old.Path_(0, board, number, old.atan2(down, across), (down, across), [], reach, rank).piece(at)
        width = max(near.shape[1], max(map(len, rows.values())))
        more = [np.full((360, width), fill) for fill in (np.inf, 0)]
        more[0][:, :near.shape[1]], more[1][:, :label.shape[1]] = near, label
        near, label = more[0], more[1].astype(int)
        for turn, its in rows.items():
            near[turn, :len(its)], label[turn, :len(its)] = [one[6] for one in its], [one[5] for one in its]
        tables[number, at] = near, label, made | wanted
    return near, label


def many(pieces: list, turn, radius: np.ndarray, dice: Rows) -> tuple:
    """Every repeat's flights: (caught: repeats x particles; bins: 11 x [asked, caught, expected, taken]; the tally of flights).
    pieces: for each particle, (piece, directions in use) -> (how near, number). turn: each repeat's directions, or None."""
    repeats, particles = dice.repeats, len(pieces)
    taken, caught = np.zeros((repeats, len(radius)), dtype=bool), np.zeros((repeats, particles), dtype=int)
    used, bins, again, most, passed = np.zeros(repeats, dtype=int), np.zeros((11, 4)), 0, 1, 0
    for particle, piece in enumerate(pieces):
        flying, at, through = np.arange(repeats), 0, np.zeros(repeats, dtype=bool)
        while len(flying):
            if at and at % old.PARTS == 0:
                again, most = again + (len(flying) if at == old.PARTS else 0), max(most, at // old.PARTS + 1)
            way = turn[flying, particle] if turn is not None else np.zeros(len(flying), dtype=int)
            near, number = piece(at, np.unique(way))
            for step in range(near.shape[1]):
                off, label = near[way, step], number[way, step]
                met = np.flatnonzero(off < radius[label])
                if not len(met):
                    continue
                who, what = flying[met], label[met]
                chance = 1 - off[met] / radius[what]
                tenth, free = np.where(chance == 1, 10, (10 * chance).astype(int)), ~taken[who, what]
                bins[:, 3] += np.bincount(tenth[~free], minlength=11)
                through[who[~free]] = True
                who, what, chance, tenth, met = who[free], what[free], chance[free], tenth[free], met[free]
                if not len(who):
                    continue
                while used[who].max() >= dice.values.shape[1]:
                    dice.more()
                hit = dice.values[who, used[who]] < chance
                used[who] += 1
                bins[:, 0] += np.bincount(tenth, minlength=11)
                bins[:, 1] += np.bincount(tenth[hit], minlength=11)
                bins[:, 2] += np.bincount(tenth, weights=chance, minlength=11)
                caught[who[hit], particle], taken[who[hit], what[hit]] = what[hit], True
                flying, way = np.delete(flying, met[hit]), np.delete(way, met[hit])
                if not len(flying):
                    break
            at += 1
        passed += int(through.sum())
    return caught, bins, (repeats * particles, again, most, passed)


def replayed(book: Book) -> str:
    """Some flights told by v_met, circle by circle in the order met, beside what the run did; then two circles of each put the wrong way
    round on purpose. Those of run 1 were flown before the wider circles were added."""
    circles = wrong = swapped = noticed = 0
    for (prediction, board), told_ in book.samples.items():
        got = book.base.execute(
            'SELECT order_of_capture, number, chance, outcome FROM v_met JOIN barrel ON brl_name = barrel WHERE prediction = ? AND '
            'brl_id = ? ORDER BY order_of_capture, launch, millionths, tie_rank, box_row, box_col', (prediction, board)).fetchall()
        circles, wrong = circles + len(told_), wrong + old.differ(got, told_)
        at = next((i for i in range(len(told_) - 1) if told_[i][0] == told_[i + 1][0] and told_[i][1] != told_[i + 1][1]), None)
        if at is not None:
            swapped += 1
            noticed += old.differ(got, told_[:at] + [told_[at + 1], told_[at]] + told_[at + 2:])
    early = sum(made == 1 for made, in book.base.execute('SELECT mad_run_id FROM prediction JOIN made ON mad_id = prd_mad_id WHERE prd_id '
                                                         f'IN ({",".join(str(one) for one, _ in book.samples)})'))
    return (f'{len(book.samples)} boards of flights told by v_met, {early} predictions of them made before the wider circles came: '
            f'{circles:,} circles in order, {wrong} boards differ; two circles swapped on purpose: noticed in {noticed} of {swapped}')


def told(base: sqlite3.Connection) -> dict:
    """{table: a fingerprint of its rows}, by what the rows say: without the times of day, the runs, and the numbers of paths and recipes,
    which come in the order of making."""
    names, found = 'starting_numbers, history, vector, circle, share, seed', {}
    joined = 'JOIN prediction ON prd_id = {} JOIN v_recipe ON recipe = prd_rcp_id'
    for name, words in {
            'ticket': f'SELECT {names}, kind, target, "end", numbers, powerball, hits, extra, points FROM v_ticket',
            'start': f'SELECT prd_tgt_number, {names}, barrel, particle, start_number, place_used, borrowed, no_direction, down, across, '
                     f"heading_down, heading_across FROM v_start {joined.format('prediction')}",
            'flight': f'SELECT prd_tgt_number, {names}, flt_brl_id, flt_order, flt_launch, flt_millionths, flt_row, flt_col, flt_number '
                      f"FROM flight {joined.format('flt_prd_id')}",
            'chance_bin': 'SELECT bin_tgt_number, way_starting_numbers_type, way_prior_history_length_considered, '
                          'way_initial_vector_type, fld_circle, fld_share, bin_brl_id, bin_end, bin_tenth, bin_asked, bin_caught, '
                          'ROUND(bin_expected, 6), bin_taken FROM chance_bin JOIN way ON way_id = bin_way_id '
                          'JOIN field ON fld_id = bin_fld_id'}.items():
        rows = sorted(map(repr, base.execute(words)))
        found[name] = len(rows), hashlib.sha256('\n'.join(rows).encode()).hexdigest()
    return found


# Faults to plant, one at a time: (what it is, the check that must notice it, or 'the table' where the table itself must refuse it): SQL.
# {A}, {B}: the last prediction that has flights, or counts. {NEXT}: the last one not scored yet. Most of the second half is the reviewer's,
# turn 31.
LAST_BIN = ('(bin_tgt_number, bin_way_id, bin_fld_id, bin_seed, bin_brl_id, bin_end, bin_tenth) = (SELECT bin_tgt_number, bin_way_id, '
            'bin_fld_id, bin_seed, bin_brl_id, bin_end, bin_tenth FROM chance_bin WHERE bin_asked > bin_caught '
            'ORDER BY bin_tgt_number DESC LIMIT 1)')
IN_A = {
    ('launches of another way', 'belongs'):
        'UPDATE prediction SET prd_lcs_id = prd_lcs_id + 1000 WHERE prd_id = (SELECT MIN(prd_id) FROM prediction JOIN made ON '
        'mad_id = prd_mad_id WHERE mad_run_id = :run AND prd_lcs_id IS NOT NULL)',
    ('a flight is missing', 'flights'): 'DELETE FROM flight WHERE (flt_prd_id, flt_brl_id, flt_order) = ({A}, 1, 3)',
    ('a flight ended elsewhere', 'endings'): 'UPDATE flight SET flt_col = flt_col + 1 WHERE (flt_prd_id, flt_brl_id, flt_order) = '
                                             '({A}, 1, 2)',
    ('TOP is not what was caught', 'tickets'): "UPDATE ticket SET tkt_numbers = '1 2 3 4 5 6 7' WHERE tkt_end = 'TOP' AND tkt_prd_id = {A}",
    ('a number twice in a ticket', 'sevens'): "UPDATE ticket SET tkt_numbers = '1 1 3 4 5 6 7' WHERE tkt_end = 'TOP' AND tkt_prd_id = {A}",
    ('a tie place twice', 'ties'): 'UPDATE number_before SET nbf_tie_rank = 1 WHERE nbf_tgt_number = {A} / 100000 AND nbf_brl_id = 1 AND '
                                   'nbf_number = (SELECT MAX(nbf_number) FROM number_before WHERE nbf_tie_rank = 2 AND nbf_brl_id = 1 AND '
                                   'nbf_tgt_number = {A} / 100000)',
    ('a catch too many in the bins', 'bins'): f'UPDATE chance_bin SET bin_caught = bin_caught + 1 WHERE {LAST_BIN}',
    ('hits counted wrongly', 'scores'): "UPDATE score SET scr_hits = scr_hits + 1 WHERE (scr_prd_id, scr_end) = (SELECT MAX(scr_prd_id), "
                                        "'TOP' FROM score)",
    ('a score is missing', 'missing'): "DELETE FROM score WHERE (scr_prd_id, scr_end) = (SELECT MAX(scr_prd_id), 'TOP' FROM score)",
    ('WORST of a ticket not scored yet is missing', 'sevens'): "DELETE FROM ticket WHERE tkt_end = 'WORST' AND tkt_prd_id = {NEXT}",
    ('a whole prediction not scored yet is missing', 'complete'): ('DELETE FROM flight WHERE flt_prd_id = {NEXT}',
                                                                   'DELETE FROM prediction WHERE prd_id = {NEXT}'),
    ('a recipe that was asked for is missing', 'complete'): 'DELETE FROM recipe WHERE rcp_id = 700',
    ('a control is missing at the next draw', 'complete'): "DELETE FROM prediction WHERE prd_id = (SELECT MAX(prd_id) FROM prediction JOIN "
                                                           "recipe ON rcp_id = prd_rcp_id WHERE rcp_kind = 'LAST')",
    ("a particle's start is missing", 'starts'):
        'DELETE FROM start WHERE (stt_lcs_id, stt_brl_id, stt_particle) = (SELECT prd_lcs_id, 1, 3 FROM prediction WHERE prd_id = {NEXT})',
    ('an ending outside its circle', 'endings'):
        'UPDATE path_box SET pbx_near = 5.5 WHERE (pbx_pth_id, pbx_launch, pbx_millionths, pbx_row, pbx_col) = (SELECT stt_pth_id, '
        'flt_launch, flt_millionths, flt_row, flt_col FROM flight JOIN prediction ON prd_id = flt_prd_id JOIN start ON stt_lcs_id = '
        'prd_lcs_id AND stt_brl_id = 1 AND stt_particle = 2 WHERE flt_prd_id = {A} AND flt_brl_id = 1 AND flt_order = 2)',
    ("a prediction tied to another draw's work", 'the table'): 'UPDATE prediction SET prd_mad_id = (SELECT MIN(mad_id) FROM made) WHERE '
                                                               'prd_id = {NEXT}',
    ("ANY's launches without their seed", 'belongs'):
        'UPDATE launch_set SET lcs_id = lcs_id - lcs_sed_id, lcs_sed_id = NULL WHERE lcs_id = '
        '(SELECT MAX(lcs_id) FROM launch_set WHERE lcs_sed_id IS NOT NULL)',
    ('all bins of one board and end are missing', 'bins'): "DELETE FROM chance_bin WHERE bin_tgt_number = {A} / 100000 AND bin_brl_id = 1 "
                                                           "AND bin_end = 'TOP'",
    ('a catch moved from one circle to another', 'bins'): (
        f'UPDATE chance_bin SET bin_caught = bin_caught + 1 WHERE {LAST_BIN}',
        'UPDATE chance_bin SET bin_caught = bin_caught - 1 WHERE (bin_tgt_number, bin_way_id, bin_fld_id, bin_seed, bin_brl_id, bin_end, '
        'bin_tenth) = (SELECT bin_tgt_number, bin_way_id, bin_fld_id, bin_seed, bin_brl_id, bin_end, bin_tenth FROM chance_bin WHERE '
        'bin_caught > 0 AND bin_way_id = 2 ORDER BY bin_tgt_number DESC LIMIT 1)'),
    ('more catches than tries in a bin', 'the table'): f'UPDATE chance_bin SET bin_caught = bin_asked + 1 WHERE {LAST_BIN}',
    ('a number of WORST is not whole', 'sevens'): "UPDATE ticket SET tkt_numbers = '1.5 ' || SUBSTR(tkt_numbers, INSTR(tkt_numbers, ' ') "
                                                  "+ 1) WHERE tkt_end = 'WORST' AND tkt_prd_id = {NEXT}",
    ('how many of the last draw came again is wrong', 'scores'):
        'UPDATE score SET scr_hits_from_last = scr_hits_from_last - 1 WHERE (scr_prd_id, scr_end) = (SELECT scr_prd_id, scr_end FROM score '
        'WHERE scr_hits_from_last > 0 AND scr_run_id = :run LIMIT 1)',
    ('a score at a draw that is not known', 'scores'): "INSERT INTO score SELECT tkt_prd_id, tkt_end, :run, 0, 0, 0, 0 FROM ticket WHERE "
                                                       "tkt_prd_id = {NEXT} AND tkt_end = 'TOP'",
}
IN_B = {
    ('a count too many', 'counts'): 'UPDATE capture_count SET cnt_times = cnt_times + 1 WHERE (cnt_prd_id, cnt_brl_id, cnt_number) = '
                                    '({B}, 1, 5)',
    ("the five seeds' TOP is not the highest counts", 'ranks'): "UPDATE ticket SET tkt_numbers = '1 2 3 4 5 6 7' WHERE tkt_end = 'TOP' AND "
                                                                "tkt_prd_id = {POOL}",
    ('a number twice in a ticket', 'sevens'): "UPDATE ticket SET tkt_numbers = '1 1 3 4 5 6 7' WHERE tkt_end = 'TOP' AND tkt_prd_id = {B}",
    ('hits counted wrongly', 'scores'): "UPDATE score SET scr_hits = scr_hits + 1 WHERE (scr_prd_id, scr_end) = (SELECT MAX(scr_prd_id), "
                                        "'TOP' FROM score)",
    ('a count of the first half is negative', 'the table'): 'UPDATE capture_count SET cnt_times_first_half = -5 WHERE (cnt_prd_id, '
                                                            'cnt_brl_id, cnt_number) = ({B}, 1, 5)',
    ('the first half counted wrongly', 'counts'):
        'UPDATE capture_count SET cnt_times_first_half = cnt_times_first_half - 1 WHERE (cnt_prd_id, cnt_brl_id, cnt_number) = (SELECT '
        'cnt_prd_id, 1, cnt_number FROM capture_count WHERE cnt_prd_id = {B} AND cnt_brl_id = 1 AND cnt_times_first_half > 0 LIMIT 1)',
    ('one of the five seeds is missing under their sum', 'ranks'): (
        'DELETE FROM capture_count WHERE cnt_prd_id = {B}', 'DELETE FROM recipe WHERE rcp_id = {B} % 100000'),
    ("the five seeds' sum is missing", 'complete'): 'DELETE FROM prediction WHERE prd_id = {POOL}',
    ('the first and last ticket are missing', 'kept'): 'DELETE FROM example_ticket WHERE ext_prd_id = {B}',
    ('the tally of the flights is missing', 'kept'): 'DELETE FROM flight_tally WHERE tly_prd_id = {B}',
}
# What the tables themselves must refuse.
REFUSED = {
    'a second row of experiment': "INSERT INTO experiment SELECT 2, exp_id, exp_game, exp_kind, exp_seeds, exp_repeats, exp_keeps_flights, "
                                  "exp_first_marked, exp_last_marked, exp_rules, exp_random, exp_begun FROM experiment",
    'the same combination twice': "INSERT INTO recipe SELECT 90001, rcp_kind, rcp_way_id, rcp_fld_id, rcp_sed_id FROM recipe "
                                  "WHERE rcp_id = 1",
    'a second control of a kind': "INSERT INTO recipe VALUES (90002, 'LAST', NULL, NULL, NULL)",
    'a control with a seed': "INSERT INTO recipe VALUES (90003, 'FREQUENCY', NULL, NULL, 1)",
    'a combination without a seed': "INSERT INTO recipe VALUES (90004, 'COMBINATION', 1, 1, NULL)",
    'a prediction whose number is not its own':
        'INSERT INTO prediction SELECT prd_id + 1, prd_tgt_number, prd_rcp_id, prd_mad_id, prd_lcs_id FROM prediction '
        'WHERE prd_id = (SELECT MAX(prd_id) FROM prediction)',
    'the same recipe twice at a draw': 'INSERT INTO prediction SELECT * FROM prediction LIMIT 1',
}


def planted(book: Book, key: int, faults: dict) -> str:
    """Each fault planted by itself and taken back; what became of them."""
    base, missed, refused, noticed = book.base, [], 0, 0
    places = {'A': 'SELECT MAX(flt_prd_id) FROM flight', 'B': 'SELECT MAX(cnt_prd_id) FROM capture_count',
              'NEXT': 'SELECT MAX(prd_id) FROM prediction WHERE prd_lcs_id IS NOT NULL',
              'POOL': "SELECT MAX(prd_id) FROM prediction JOIN recipe ON rcp_id = prd_rcp_id WHERE rcp_kind = 'FIVE_SEEDS'"}
    where = {name: base.execute(words).fetchone()[0] for name, words in places.items()}
    base.commit()
    for (what, by), words in faults.items():
        base.execute('PRAGMA foreign_keys = OFF')                                   # a loose end is for the other checks to see too
        try:
            for one in (words,) if isinstance(words, str) else words:
                changed = base.execute(one.format(**where), {'run': key} if ':run' in one else {}).rowcount
                if changed < 1:
                    missed.append(f'{what}: NOTHING WAS CHANGED')
            found = book.faults(key)
            noticed += by in found
            if by not in found:
                missed.append(f'{what}: {by} did not notice it; noticed by {list(found) or "none"}')
        except sqlite3.IntegrityError as fault:
            refused += by == 'the table'
            if by != 'the table':
                missed.append(f'{what}: refused by the table ({fault})')
        base.rollback()
    base.execute('PRAGMA foreign_keys = ON')
    return f'{len(faults)}: {noticed} noticed by the check meant for it, {refused} refused by the table itself; missed: {missed or "none"}'


def stopped(folder: Path, game: str) -> str:
    """A run stopped after its last draw was written and before it was scored and checked, with one ticket wrong; then started again, and
    once more when the ticket is right again."""
    book = Book(folder / 'stopped.sqlite', game, 'R062A', 1)
    last = len(book.numbers)
    book.learn(last)
    book.first, key = last - 1, book.begin_run(WHOLE)
    for target in (last - 1, last):
        book.one_draw(key, target, book.recipes, True)
        book.base.commit()
    wrong = book.base.execute("SELECT tkt_prd_id, tkt_numbers FROM ticket WHERE tkt_end = 'TOP' AND "
                              'tkt_prd_id = (SELECT MAX(flt_prd_id) FROM flight)').fetchone()
    book.base.execute("UPDATE ticket SET tkt_numbers = '1 2 3 4 5 6 7' WHERE tkt_end = 'TOP' AND tkt_prd_id = ?", wrong[:1])
    after = book.run(WHOLE, last, last - 1)
    open_ = book.base.execute('SELECT COUNT(*) FROM run WHERE run_ended IS NULL').fetchone()[0]
    book.base.execute("UPDATE ticket SET tkt_numbers = ? WHERE tkt_end = 'TOP' AND tkt_prd_id = ?", wrong[::-1])
    again = book.run(WHOLE, last, last - 1)
    left = book.base.execute('SELECT COUNT(*) FROM run WHERE run_ended IS NULL').fetchone()[0]
    return (f"the next start made {after['draws']} draws, scored {after['scored']:,} tickets and found {after['faults'] or 'nothing'}, "
            f"with {open_} runs still unfinished; put right: {again['faults'] or 'all sound'}, {left} unfinished")


def in_two(folder: Path, game: str) -> str:
    """B with few repeats, an odd number of them: seed 5 alone, then all five, beside all five at once."""
    books = [Book(folder / f'two{one}.sqlite', game, 'R062B', 301) for one in range(2)]
    last = len(books[0].numbers)
    lists = {**WHOLE, 'CIRCLE': WHOLE['CIRCLE'][2:], 'RADIUS_SHARE': (.6,)}
    first = books[0].run({**lists, 'SEED': (5,)}, last, last - 1)
    second = books[0].run(lists, last, last - 1)
    at_once = books[1].run(lists, last, last - 1)
    names = 'starting_numbers, history, vector, circle, share, seed, kind'
    asks = (f'SELECT {names}, target, "end", numbers, powerball, hits, points FROM v_ticket',
            f'SELECT {names}, prediction / 100000, barrel, place, number, times, times_first_half FROM v_count JOIN prediction ON '
            'prd_id = prediction JOIN v_recipe ON recipe = prd_rcp_id')
    same = all(sorted(map(repr, books[0].base.execute(ask))) == sorted(map(repr, books[1].base.execute(ask))) for ask in asks)
    return (f"seed 5 first, the others and the sum later: checks {first['faults'] or 'all sound'}, {second['faults'] or 'all sound'}; "
            f"beside B made at once ({at_once['faults'] or 'all sound'}), its tickets and counts are {'the same' if same else 'DIFFERENT'}")


def main(folder: Path, draws_a: int, draws_b: int, repeats: int) -> None:
    for game in old.BOARDS:
        print(f'=== {game}')
        short = {**WHOLE, 'RADIUS_SHARE': (.2, .6)}
        a = Book(folder / f'R062A_SINGLE_{game}_DESIGN_TRIAL.sqlite', game, 'R062A', 1)
        last = len(a.numbers)
        for what, lists, through in (('the short list', short, last - 1), ('one draw later, the whole list', WHOLE, last),
                                     ('again', WHOLE, last)):
            did = a.run(lists, through, last - draws_a)
            print(f"  A, run {did['run']}, {what}: {did['draws']} draws worked on, {did['scored']:,} tickets scored, "
                  f"{did['seconds']:.1f} s; checks: {did['faults'] or 'all sound'}")
        whole = Book(folder / f'R062A_WHOLE_{game}_DESIGN_TRIAL.sqlite', game, 'R062A', 1)
        did = whole.run(WHOLE, last, last - draws_a)
        one, two = told(a.base), told(whole.base)
        print(f"  A made at once: {did['seconds']:.1f} s; checks {did['faults'] or 'all sound'}; beside the one made in pieces: "
              + '; '.join(f'{name} {one[name][0]:,} rows, {"the same" if one[name] == two[name] else "DIFFERENT"}'
                          for name in one))
        print('  When made: ' + '; '.join(f'{part}, result {then}: {many_:,}' for part, then, many_ in a.base.execute(
            'SELECT part, result_then, COUNT(*) FROM v_ticket GROUP BY 1, 2')))
        worst = a.base.execute('''SELECT MAX(ABS(d - down)), MAX(ABS(a - across)), COUNT(*) FROM (
            SELECT v_start.down, v_start.across, SUM(move.share * move.down) AS d, SUM(move.share * move.across) AS a
            FROM v_start JOIN v_source_move AS move ON move.prediction = v_start.prediction AND move.barrel = v_start.barrel
                 AND move.particle = v_start.particle
            WHERE v_start.prediction IN (SELECT MIN(prd_id) FROM prediction JOIN recipe ON rcp_id = prd_rcp_id
                                         JOIN way ON way_id = rcp_way_id
                                         WHERE way_initial_vector_type <> 'ANY' GROUP BY prd_tgt_number, way_id)
            GROUP BY v_start.prediction, v_start.barrel, v_start.particle)''').fetchone()
        print(f'  The moves behind a direction, by SQL (v_source_move), averaged again: {worst[2]:,} particles, the largest '
              f'difference {max(worst[0], worst[1]):.1e} of a box')
        print(f'  {replayed(a)}')
        print(f'  Faults planted in A, one at a time, {planted(a, 2, IN_A)}')
        print(f'  A run stopped before its checks, with one ticket wrong: {stopped(folder, game)}')
        refused = []
        for name, words in REFUSED.items():
            try:
                a.base.execute(words)
                refused.append(name)
            except sqlite3.IntegrityError:
                pass
            a.base.rollback()
        print(f'  What the tables must refuse: {len(REFUSED)}; let through: {refused or "none"}')
        sizes(whole, draws_a + 1)
        b = Book(folder / f'R062B_AGGREGATED_{game}_DESIGN_TRIAL.sqlite', game, 'R062B', repeats)
        did = b.run(WHOLE, last - 1, last - draws_b)
        print(f"  B, {repeats:,} repeats: {did['draws']} draws in {did['seconds']:.0f} s, {did['seconds'] / did['draws']:.0f} s a draw; "
              f"checks {did['faults'] or 'all sound'}")
        print(f'  Faults planted in B, one at a time, {planted(b, 1, IN_B)}')
        print(f'  B with 301 repeats in two runs: {in_two(folder, game)}')
        whole.base.execute('ATTACH ? AS b', (str(b.file),))
        same = whole.base.execute('''SELECT COUNT(*), SUM(ext_numbers = tkt_numbers AND ext_powerball IS tkt_powerball)
            FROM b.example_ticket JOIN b.prediction AS p ON p.prd_id = ext_prd_id JOIN b.v_recipe AS r ON r.recipe = p.prd_rcp_id
            JOIN main.v_recipe AS s ON s.kind = r.kind AND s.starting_numbers = r.starting_numbers AND s.history = r.history
                 AND s.vector = r.vector AND s.circle = r.circle AND s.share = r.share AND s.seed = r.seed
            JOIN main.ticket ON tkt_prd_id = p.prd_tgt_number * 100000 + s.recipe AND tkt_end = 'TOP'
            WHERE ext_which = 'FIRST' ''').fetchone()
        print(f"  B's first repeat beside A's TOP, the Powerball too: {same[1]:,} of {same[0]:,} the same, ANY among them")
        five = b.base.execute("SELECT MIN(prd_id) FROM prediction JOIN recipe ON rcp_id = prd_rcp_id "
                              "WHERE rcp_kind = 'FIVE_SEEDS'").fetchone()[0]
        begun = perf_counter()
        order = [one for one, in b.base.execute(
            "SELECT number FROM v_count WHERE prediction = ? AND barrel = 'MAIN' ORDER BY place", (five,))]
        ticket = dict(b.base.execute('SELECT tkt_end, tkt_numbers FROM ticket WHERE tkt_prd_id = ?', (five,)))
        good = [' '.join(map(str, sorted(its))) for its in (order[:7], order[-7:])] == [ticket['TOP'], ticket['WORST']]
        took, edges = perf_counter() - begun, b.base.execute('SELECT * FROM v_edge WHERE prediction = ?', (five,))
        print(f'  The five seeds added up, by SQL (v_count): its first and last seven {"are" if good else "ARE NOT"} the saved '
              f'tickets; {1000 * took:.1f} thousandths of a second. Its edges (v_edge): '
              + '; '.join(' '.join(map(str, one[1:])) for one in edges))
        sizes(b, draws_b)


def sizes(book: Book, draws: int) -> None:
    """How large the tables are, and what 200 draws and the next would take."""
    book.base.commit()
    found = book.base.execute('SELECT name, SUM(pgsize) FROM dbstat GROUP BY 1 ORDER BY 2 DESC LIMIT 6').fetchall()
    whole = book.file.stat().st_size
    print(f'  {book.experiment}: {whole / 1e6:.0f} MB for {draws} draws, so about {whole / draws * 201 / 1e6:,.0f} MB for 201: '
          + ', '.join(f'{name} {size / 1e6:.1f}' for name, size in found))


if __name__ == '__main__':
    main(Path(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]) if len(sys.argv) > 4 else 10000)
