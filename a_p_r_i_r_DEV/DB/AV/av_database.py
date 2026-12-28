"""The database of the study AV: a new file for one history of one game, filled, checked, and only then named.

What this file is for
    make() runs the whole experiment on a history (av_walk) and writes everything of it, from each draw to each score,
    into a new SQLite file made from av_definition.sql: the paths, the goals, the boxes, the sevens, the scores, WORST,
    the followers' choices, where forecasts fell, and this history's totals beside luck. Then every check of
    av_checks.sql is asked of the finished database. One that fails is removed and the finding said. It never writes
    over a file.

Which part of the specification it carries out
    exchange/Claude_Average_Vectors_And_Movies_Proposal_v0_5_20261227.md, sections 4.1 to 4.4, and 2.2 (the look at
    the centre's movement).

Which of the project's own modules it uses
    av_games, av_rules, av_walk     the games, the rules, the whole experiment on a history
    av_chance                       what luck gives, and how a total is laid beside it
    av_invented                     Stream: the shuffled orders of the look at the centre
    db_build                        stamp_now
    db_checks, db_writer            read_checks; claim, open_claimed, check_findings, name_it: a new file, checked
    research.windows_text           text_of, line_feeds_only

What uses it
    av_run.py and the tests.
"""
from __future__ import annotations

import re
import sqlite3
import sys
import time
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import scipy

import av_chance
import av_games
import av_invented
import av_rules
import av_walk

SYSTEM_FOLDER = Path(__file__).resolve().parents[1] / 'system'
if str(SYSTEM_FOLDER) not in sys.path:
    sys.path.insert(0, str(SYSTEM_FOLDER))

import db_build                                                         # noqa: E402  (it sets the import path)
import db_checks                                                        # noqa: E402
import db_writer                                                        # noqa: E402
from research.windows_text import line_feeds_only, text_of              # noqa: E402

AV_FOLDER = Path(__file__).resolve().parent
DEFINITION, CHECKS = AV_FOLDER / 'av_definition.sql', AV_FOLDER / 'av_checks.sql'
# The mark inside every database of the study (PRAGMA application_id, the letters AV01), which the definition sets, and
# which the DB commands know it by.
APPLICATION_ID = 0x41563031
# The kinds of history, and the word for WORST left out.
REAL, INVENTED, OFF = 'REAL', 'INVENTED', 'OFF'
# How a place is written in the database: by av_walk's name for it.
SHOWN_KINDS = {'K0': 'INSIDE', 'K1': 'EDGE', 'K2': 'CORNER', 'KE': 'BESIDE_EMPTY'}
END_OF_A_LINE, EMPTY = 'END', 'EMPTY'
# The setting's number for a place that is the same for every setting of a matrix.
EVERY_SETTING = -1
# The totals whose low values are the remarkable ones; and the one main question.
LOW_TOTALS = ('lowest_hits', 'lowest_points')
MAIN_TOTAL = 'best_hits'
NOT_JUDGED = ('followers_same_combination', 'followers_same_seven')
# A result luck gives no more often than this is called out of the ordinary, by itself.
ONE_IN_TWENTY = .05
# The parts of the work here, as they are timed; and every part, in the order it is shown.
READING, WRITING, WHERE = 'reading the chance files', 'writing the database', 'counting where forecasts fell'
CENTRE, CHECKING = 'the look at the centre', 'checking the database'
NEXT = 'forecasting the next draw'
PARTS = (READING, av_walk.PAIRING, av_rules.PATHS, av_rules.SETTLING, av_rules.WORST_BY_COST, av_rules.WORST_BY_DENSITY,
         av_walk.SCORING, av_walk.FOLLOWING, NEXT, WHERE, CENTRE, WRITING, CHECKING)
# What a combination's own forecast is called where it stands among the rules of WORST.
TOP = 'TOP'
# The look at the centre: how many shuffled orders, which of them the low and high marks are (1 in 40 each way), and the
# number of the stream they are shuffled by.
ORDERS, MARK, SHUFFLED_BY = 999, 25, 0


class NotMade(Exception):
    """The database is not made. The words say what was found; no file of it is left."""


class Laps:
    """Times a run's parts. lap(part) gives a part all the time since the lap before, so that every moment is counted
    once, whoever shares the work. seconds: {part: its seconds}."""

    def __init__(self) -> None:
        self.seconds, self.ended = dict.fromkeys(PARTS, 0.), time.perf_counter()

    def lap(self, part: str) -> None:
        """Say that a part of the work has just ended."""
        now = time.perf_counter()
        self.seconds[part] += now - self.ended
        self.ended = now


@dataclass(frozen=True)
class Source:
    """The draws a database is made from.

    game: av_games.Game.  kind: REAL or INVENTED.  words: where they came from.  mains, supplementaries: every draw's,
    in the order published.  sha256: their fingerprint.  name: the middle of the file's name, 'd1597' or 'INVENTED_1'.
    """
    game: av_games.Game
    kind: str
    words: str
    mains: list
    supplementaries: list
    sha256: str
    name: str


def _text(path: Path) -> str:
    """A file of the study's own as text, its lines ending in line feeds."""
    return line_feeds_only(text_of(path.read_bytes(), str(path)))


def dictionary_of(definition: str) -> list:
    """The dictionary, read from the words before each table and view: [(object, column, place, meaning), ...], the
    object's own line with an empty column and place 0. Refuses (NotMade) a table or view without its words."""
    found = []
    for block, name in re.findall(r'((?:^--.*\n)+)CREATE (?:TABLE|VIEW) (\w+)', definition, re.MULTILINE):
        said = re.sub(r'\n--\s{5,}', ' ', '\n' + block).strip('\n').split('\n')
        while said and not said[0].startswith(f'-- {name}: '):      # the file's own opening words, before the first
            said.pop(0)
        if not said:
            raise NotMade(f'{DEFINITION.name}: {name} has no words of its own before it')
        head, columns = said[0], [line for line in said[1:] if re.match(r'--   \w+: ', line)]
        head += ''.join(' ' + line.removeprefix('--').strip() for line in said[1:] if line not in columns)
        found.append((name, '', 0, head.split(': ', 1)[1]))
        found += [(name, *re.match(r'--   (\w+): ', line).groups(), place, line.split(': ', 1)[1])
                  for place, line in enumerate(columns, 1)]
    return found


def seven_text(sevens: np.ndarray) -> list:
    """Each seven as the database writes it, '03 04 05 09 25 32 35'. sevens: (many, 7) from 0, in any order."""
    return [' '.join(f'{number:02d}' for number in seven) for seven in (np.sort(sevens, axis=1) + 1).tolist()]


def _rows(database, table: str, rows) -> None:
    """Write rows, each with every column of the table in its order."""
    rows = list(rows)
    if rows:
        database.executemany(f'INSERT INTO {table} VALUES ({", ".join("?" * len(rows[0]))})', rows)


class Writer:
    """Writes one history's experiment as av_walk makes it. database: a new one.  source: a Source.  chance: its
    game's.  lap: Laps' own, to time it."""

    def __init__(self, database, source: Source, chance: av_chance.Chance, lap) -> None:
        self.lap = lap
        self.database, self.source, self.game, self.chance = database, source, source.game, chance
        self.history = av_rules.History(source.mains, self.game.numbers)
        self.scorer = av_walk.Scorer(self.game, source.mains, source.supplementaries)
        self.targets = np.arange(self.game.first_target, self.game.last + 1)
        self.layouts, self.settings = av_rules.layouts(self.game.numbers), av_rules.settings(self.game.numbers)
        self.back = None                                    # the links of the matrix and pairing in hand

    def frame(self) -> None:
        """The matrices, boxes, settings and draws: what every forecast stands on."""
        game, database, centres = self.game, self.database, []
        for place, layout in enumerate(self.layouts):
            _rows(database, 'layout', [(layout.name, place, layout.rows, layout.cols,
                                        layout.rows * layout.cols - game.numbers,
                                        f'{layout.cols}x1' if layout.rows == 1 else None)])
            kinds = av_walk.box_kinds(layout)
            box = np.arange(game.numbers)
            col, row = box % layout.cols, box // layout.cols
            side = np.minimum.reduce([np.minimum(at, length - 1 - at) for at, length in
                                      ((col, layout.cols), (row, layout.rows)) if length > 1])
            _rows(database, 'box', ((layout.name, n + 1, int(col[n]), int(row[n]),
                                     self.kind_name(layout, av_walk.KINDS[int(kinds[:3, n].argmax())]), int(side[n]),
                                     int(kinds[3, n])) for n in range(game.numbers)))
            sums = [(self.history.mains % layout.cols).sum(axis=1), (self.history.mains // layout.cols).sum(axis=1)]
            centres += [(layout.name, game.first + at, int(a), int(b)) for at, (a, b) in enumerate(zip(*sums))]
        _rows(database, 'combination',
              ((place, s.key, 'TOGETHER' if s.way == av_rules.TOGETHER else 'APART', s.layout.name, s.way, s.arrows,
                s.edge, s.divisor) for place, s in enumerate(self.settings)))
        _rows(database, 'draw', ((game.first + at, int(at >= av_games.FIRST_TARGET_PLACE)) for at in range(game.draws)))
        _rows(database, 'drawn', ((game.first + at, number, order) for at, seven in enumerate(self.source.mains)
                                  for order, number in enumerate(seven, 1)))
        _rows(database, 'scoring_only', ((game.first + at, number) for at, more in
                                         enumerate(self.source.supplementaries) for number in more))
        _rows(database, 'centre', centres)

    @staticmethod
    def kind_name(layout: av_rules.Layout, kind: str) -> str:
        """A kind of box as the database writes it: a line has ENDs where another matrix has EDGEs."""
        return END_OF_A_LINE if kind == 'K1' and layout.rows == 1 else SHOWN_KINDS.get(kind, kind)

    def keep(self, place: int | None, found) -> None:
        """Take what av_walk.walk makes, as it makes it: a matrix and pairing's links, or a setting's Forecasts."""
        if place is None:
            self.links(*found)
        else:
            self.setting(place, found)
        self.lap(WRITING)

    def links(self, layout: av_rules.Layout, way: str, answer: tuple) -> None:
        """Every arrow of one matrix and pairing."""
        back, had_equal = answer
        self.back = back
        mains = self.history.mains + 1
        companion = np.take_along_axis(mains[:-1], back[1:], axis=1)
        _rows(self.database, 'link',
              ((layout.name, way, self.game.first + at, *pair, int(had_equal[at]))
               for at in range(1, self.game.draws) for pair in zip(mains[at].tolist(), companion[at - 1].tolist())))

    def setting(self, place: int, found: av_rules.Forecasts) -> None:
        """One setting's every position, its forecasts and scores, its WORST, and where its forecasts fell."""
        together = found.setting.way == av_rules.TOGETHER
        shape = found.now.shape
        columns = [np.full(shape, place), np.repeat(self.targets[:, None], shape[1], axis=1), found.now + 1,
                   found.start + 1, found.across, found.down, found.goal_across, found.goal_down, found.wanted + 1,
                   found.given + 1]
        rows = np.stack(columns, axis=2).reshape(-1, len(columns)).tolist()
        for row in rows:
            row[3] = None if together else row[3]
            row[8] = row[8] or None                         # an empty box was wanted
        _rows(self.database, 'landing', rows)
        hits, more, division, points = self.scorer.score(found.given)
        _rows(self.database, 'forecast',
              zip([place] * len(hits), self.targets.tolist(), seven_text(found.given),
                  found.settled.astype(int).tolist(), hits.tolist(), more.tolist(), division.tolist(), points.tolist(),
                      np.cumsum(hits).tolist(),
                  np.cumsum(points).tolist()))
        for rule, sevens in found.worst.items():
            scores = [score.tolist() for score in self.scorer.score(sevens)]
            _rows(self.database, 'worst',
                  zip([place] * len(sevens), self.targets.tolist(), [rule] * len(sevens), seven_text(sevens), *scores,
                      found.worst_equal[rule].astype(int).tolist(), found.worst_by_number[rule].astype(int).tolist()))
        self.lap(WRITING)
        self.next_draw(place, found)
        self.lap(NEXT)
        fell = av_walk.setting_places(found, self.scorer.main)
        self.lap(WHERE)
        self.places(found.setting.layout, place, str(place), fell)

    def next_draw(self, place: int, found: av_rules.Forecasts) -> None:
        """What one setting gives for the draw after the last one, which nobody has seen: its TOP, and its WORST by the
        rules that were made. The same calculation as for every other draw, from the last draw there is."""
        coming = av_rules.forecasts(self.history, found.setting, [self.game.draws - 1],
                                    None if found.setting.way == av_rules.TOGETHER else self.back, bool(found.worst))
        _rows(self.database, 'next_forecast', [(place, selection, *seven_text(sevens))
                                               for selection, sevens in {TOP: coming.given, **coming.worst}.items()])

    def places(self, layout: av_rules.Layout, setting: int, luck_name: str, stages: dict) -> None:
        """Where forecasts fell, beside luck. stages: av_walk's counts.  luck_name: the setting's in the chance file."""
        boxes = av_walk.box_kinds(layout).sum(axis=1)
        rows = []
        for stage, counts in stages.items():
            for at, times in counts.items():
                kind = at in av_walk.KINDS
                many = int(boxes[av_walk.KINDS.index(at)]) if kind else 1 if at.isdigit() and at != '0' else None
                if (kind and not many) or (at == '0' and stage != av_walk.WANTED):
                    continue                                # the matrix has no such boxes, or none can be empty here
                rows.append((layout.name, setting, stage, EMPTY if at == '0' else self.kind_name(layout, at), many,
                             times, *self.chance.usual_place(luck_name, stage, at)))
        _rows(self.database, 'place', rows)

    def after(self, whole: av_walk.Walk) -> dict:
        """What needs the whole walk: the followers, the places by matrix, luck, the totals beside it, the look at the
        centre. Returns the totals, av_walk.summary's."""
        for place, layout in enumerate(self.layouts):
            self.places(layout, EVERY_SETTING, f'M{place}', av_walk.matrix_places(self.history, layout))
        for follower in av_walk.FOLLOWERS:
            _rows(self.database, 'follower_choice',
                  ((follower, self.game.first_followed + at, int(chosen), *map(int, level))
                   for at, (chosen, level) in enumerate(zip(whole.chosen[follower], whole.level[follower]))))
        for name, invented in self.chance.totals.items():
            values, times = np.unique(invented, return_counts=True)
            _rows(self.database, 'luck', zip([name] * len(values), values.tolist(), times.tolist()))
        totals = av_walk.summary(whole)
        _rows(self.database, 'beside_luck', (beside_luck(self.chance, name, value) for name, value in totals.items()
                                             if name not in NOT_JUDGED))
        self.lap(WRITING)
        looks = [row for layout in self.layouts for row in centre_look(self.game, self.history, layout)]
        self.lap(CENTRE)
        _rows(self.database, 'centre_look', looks)
        return totals


def beside_luck(chance: av_chance.Chance, name: str, value: int) -> tuple:
    """One total laid beside luck: a row of the table beside_luck."""
    invented, low = chance.totals[name], name in LOW_TOTALS or name.endswith('_low')
    as_extreme, share, uncertainty = av_chance.tail(invented, value, low)
    return (name, value, 'LOW' if low else 'HIGH', int(name == MAIN_TOTAL), float(np.median(invented)),
            av_chance.cutoff(invented, ONE_IN_TWENTY, low), as_extreme, len(invented), share, uncertainty)


def centre_look(game: av_games.Game, history: av_rules.History, layout: av_rules.Layout) -> list:
    """Whether one movement of a matrix's centre agrees with the next, across and down, beside the same draws in
    shuffled orders: rows of the table centre_look. A direction in which nothing ever moves gives no figure."""
    stream, orders = av_invented.Stream(game, SHUFFLED_BY), []
    for _ in range(ORDERS):
        order = list(range(game.draws))
        for last in range(game.draws - 1, 0, -1):
            other = stream.below(last + 1)
            order[last], order[other] = order[other], order[last]
        orders.append(order)

    def figure(places: np.ndarray) -> np.ndarray:
        """For each order of the draws: the sum of (movement x the next) over the sum of the movements squared."""
        moved = np.diff(places, axis=1)
        squares = (moved * moved).sum(axis=1)
        return np.where(squares > 0, (moved[:, 1:] * moved[:, :-1]).sum(axis=1) / np.maximum(squares, 1), np.nan)
    rows = []
    for direction, length, at in (('ACROSS', layout.cols, history.mains % layout.cols),
                                  ('DOWN', layout.rows, history.mains // layout.cols)):
        if length == 1:
            continue
        places = at.sum(axis=1)
        found, shuffled = figure(places[None, :])[0], np.sort(figure(places[np.array(orders)]))
        values = [None if np.isnan(value) else float(value)
                  for value in (found, np.median(shuffled), shuffled[MARK - 1], shuffled[ORDERS - MARK])]
        rows.append((layout.name, direction, *values, ORDERS))
    return rows


def make(source: Source, folder: Path, worst: str, say=print) -> Path:
    """Make a game's database from one history.

    source: the draws.  folder: where it goes, the tree's DB folder.  worst: the rule of WORST shown first (av_rules.
    BY_COST or BY_DENSITY), or OFF to leave WORST out.  say: what each line is said with.
    Returns its path, AV_<GAME>_<name>_<stamp>.sqlite. Refuses (NotMade, or av_chance.ChanceRefused before any work),
    leaving no file of it.
    """
    laps, game, chance = Laps(), source.game, av_chance.read(source.game)
    laps.lap(READING)
    definition = _text(DEFINITION)
    checks = db_checks.read_checks(_text(CHECKS))
    stamp = db_build.stamp_now()
    working = Path(folder) / f'AV_{game.id}_MAKING_{stamp}.sqlite'
    final = Path(folder) / f'AV_{game.id}_{source.name}_{stamp}.sqlite'
    db_writer.claim(working)
    try:
        database = db_writer.open_claimed(working, definition)
        try:
            _rows(database, 'dictionary', dictionary_of(definition))
            _rows(database, 'run', [(
                game.id, source.kind, source.words, game.first, game.last, game.first_target, game.first_followed,
                source.sha256, av_rules.RULES, chance.facts['sha256'], chance.facts['sha256_by_length'], worst,
                int(game.powerball_assumed), stamp,
                f'Python {sys.version.split()[0]}, NumPy {np.__version__}, SciPy {scipy.__version__}, SQLite '
                f'{sqlite3.sqlite_version}')])
            writer = Writer(database, source, chance, laps.lap)
            writer.frame()
            laps.lap(WRITING)
            writer.after(av_walk.walk(game, source.mains, source.supplementaries, worst != OFF, writer.keep, laps.lap))
            database.execute('ANALYZE')
            database.commit()
            laps.lap(WRITING)
            found = db_writer.check_findings(database, checks)
            if found:
                raise NotMade(f'{game.id}: the finished database failed its own checks: ' + '; '.join(found))
            laps.lap(CHECKING)
            parts = {part: seconds for part, seconds in laps.seconds.items() if seconds}
            _rows(database, 'run_part', parts.items())
            database.commit()
        finally:
            database.close()
        db_writer.name_it(working, final)
    except (db_writer.BuildFailed, sqlite3.Error, FileExistsError) as fault:
        raise NotMade(f'{game.id}: {type(fault).__name__}: {fault}') from None
    finally:
        working.unlink(missing_ok=True)
    for part, seconds in (*parts.items(), ('all of it', sum(parts.values()))):
        say(f'    {part:<32s} {seconds:7.1f} s')
    return final
