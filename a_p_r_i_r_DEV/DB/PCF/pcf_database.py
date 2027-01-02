"""The database of PCF (R-062): one file for a game and an experiment, begun once and added to by every run.

What this file is for
    A Book is such a file, open and held by this run alone. It knows what the lists ask for and what is there already,
    so it can say what is missing; it writes each draw whole or not at all; it scores every ticket whose draw is known;
    and it asks the checks of pcf_checks.sql about the work of every run that is not finished. It works nothing out
    about a forecast: that comes ready from pcf_draw.py.
    Nothing is ever removed. A change that could alter a forecast (other rules, an earlier draw that was put right)
    begins a new file beside the old one, which is left as it is.

Which part of the specification it carries out
    exchange/PCF/DESIGN/PCF_DESIGN.md, sections 4, 11, 12 and 13; of exchange/PCF/PCF_BASELINE.md DBS-2 to DBS-4, LIF-1
    to LIF-5, EVD-4, EVD-5, EVD-7, RUN-2 and REP-14 (RAT-206).

Which of the project's own modules it uses
    pcf_rules, pcf_draw, pcf_source    the loops and seeds; the recipes and keys; the draws
    av_games, evaluation.divisions     the points of each division; the project's one classifier of a prize
    av_database              dictionary_of: the words before each table and view
    db_checks                read_checks
    infrastructure.shared.command_times    date_and_time
    research.windows_text    text_of, line_feeds_only

What uses it
    pcf_run.py, pcf_documents.py and the tests.
"""
from __future__ import annotations

import re
import sqlite3
from contextlib import contextmanager
from pathlib import Path

import pcf_source                                           # it sets the import path
import av_database
import av_games
import db_checks
import pcf_draw
import pcf_rules as rules
from evaluation.divisions import division
from infrastructure.shared.command_times import date_and_time
from pcf_draw import COMBINATION, FREQUENCY, LAST, PER_DRAW, Recipe
from research.windows_text import line_feeds_only, text_of

HERE = Path(__file__).resolve().parent
DEFINITION, CHECKS = HERE / 'pcf_definition.sql', HERE / 'pcf_checks.sql'
# The mark inside every database of PCF (PRAGMA application_id, the letters PCF1), which the definition sets.
APPLICATION_ID = 0x50434631
# The experiment that is built: A, the single prediction. Its files' names begin so.
SINGLE, SINGLE_NAME = 'R062A', 'R062A_SINGLE'
FIVE, FRESH = 'FIVE', 'FRESH'
# The version of how a ticket is scored. Raise it when that changes: every saved ticket is then scored again.
SCORING = 'PCF-S1'
# How a run of random numbers is named and made, to the letter, as it is kept with every database.
RANDOM = ('PCF|<use>|<game>|<barrel>|<target>|seed|<pulse>|block|<k>; SHA-256, highest byte first; PCG64; raw >> 11, '
          'x 2^-53; rows of 64')
# The ending of a file that is still being begun. Only a whole one gets its name.
BEING_BEGUN = '.being_begun'
# How many seconds to wait for a file that another program is using, before saying so.
WAIT = 2
# The check that is asked about the newest run alone: the lists in force are the request (LIF-1).
OF_THE_NEWEST = 'complete'
# How many faults of one check are told.
SHOWN = 5


def text(path: Path) -> str:
    """One of PCF's own text files, its lines ending in line feeds."""
    return line_feeds_only(text_of(path.read_bytes(), str(path)))


def newest(folder: Path, mark: str, game: str) -> Path | None:
    """The file of a game that was begun last, by the stamp in its name; None if there is none.
    mark: what stands between R062A_SINGLE and the game: '', 'FRESH_' or 'INVENTED_6202_'."""
    form = re.compile(re.escape(f'{SINGLE_NAME}_{mark}{game}_') + r'\d{8}_\d{9}\.sqlite')
    return max((path for path in folder.iterdir() if form.fullmatch(path.name)), key=lambda one: one.name, default=None)


def prizes(game: str) -> list:
    """The rows of prize: [(main numbers right, extra, division, points), ...]. extra: in Powerball 1 if the Powerball
    is right too; in Oz Lotto how many of the seven are supplementaries. Division 0: none is won."""
    points, rows = av_games.GAMES[game].points_table(), []
    for hits in range(av_games.SEVEN + 1):
        for extra in range(2 if game == rules.POWERBALL else min(3, av_games.SEVEN - hits) + 1):
            its = {'powerball_match': extra} if game == rules.POWERBALL else {'supplementary_matches': extra}
            won = division(game, hits, **its) or 0
            rows.append((hits, extra, won, int(points[won])))
    return rows


def named(recipe: Recipe) -> tuple:
    """What a recipe is, whatever numbers its parts have in a database: (kind, way, field, seed)."""
    return recipe.kind, recipe.way, recipe.field, recipe.seed


def asked_for(lists: dict) -> list:
    """Every recipe that the lists ask for, as named() gives it, the two controls last. lists: {a loop's name: its
    values}; the shares are whole percentages."""
    ways = rules.ways(lists[rules.START], lists[rules.LENGTH], lists[rules.VECTOR])
    fields = rules.fields(lists[rules.CIRCLE], lists[rules.SHARE])
    return [(COMBINATION, way, field, seed) for way in ways for field in fields for seed in lists[rules.SEED]] + [
        (kind, None, None, None) for kind in (LAST, FREQUENCY)]


def begin(path: Path, source: pcf_source.Source, seeds: dict, fresh: bool) -> None:
    """A new database for a history: its tables, their words, what it is, the barrels, the prizes and the seeds.
    seeds: {number: (the pulse's time, its value)}. It gets its name only when it is whole."""
    making, definition = path.with_name(path.name + BEING_BEGUN), text(DEFINITION)
    making.unlink(missing_ok=True)                          # one of this name can only be this program's own beginning
    base = sqlite3.connect(making, isolation_level=None)
    try:
        base.executescript(f'BEGIN;\n{definition}\nCOMMIT;')
        base.execute('BEGIN')
        base.executemany('INSERT INTO dictionary VALUES (?,?,?)', [
            (one, column, words) for one, column, _, words in av_database.dictionary_of(definition)])
        base.execute('INSERT INTO experiment VALUES (1,?,?,?,?,1,1,?,?,?,?,?)', (
            SINGLE, source.game, source.kind, FRESH if fresh else FIVE, *pcf_source.MARKED[source.game], rules.RULES,
            RANDOM, date_and_time()))
        base.executemany('INSERT INTO barrel VALUES (?,?,?,?,?,?)', [
            (one.key, one.name, one.numbers, one.rows, one.cols, one.particles) for one in rules.BOARDS[source.game]])
        base.executemany('INSERT INTO prize VALUES (?,?,?,?)', prizes(source.game))
        base.executemany('INSERT INTO seed VALUES (?,?,?)', [(number, *its) for number, its in seeds.items()])
        base.execute('COMMIT')
    finally:
        base.close()
    making.rename(path)


def what_it_is(base: sqlite3.Connection, path: Path, wanted: list | None) -> dict:
    """{column: value} of a database's one row of experiment. wanted: [the experiment, the game, REAL or INVENTED, FIVE
    or FRESH] as its name has it; None where it is only to be a database of A. Refuses (Stopped) another."""
    if base.execute('PRAGMA application_id').fetchone()[0] != APPLICATION_ID:
        raise rules.Stopped(f'{path} is no database of PCF: its mark is another. It was not touched. Move it out of '
                            f'that folder, then start this again.')
    answer = base.execute('SELECT * FROM experiment')
    facts = dict(zip((column[0] for column in answer.description), answer.fetchone()))
    its = [facts[name] for name in ('exp_id', 'exp_game', 'exp_kind', 'exp_seeds')]
    if its != (wanted or [SINGLE, *its[1:]]):
        raise rules.Stopped(f'{path} is a database of {", ".join(its)}, and '
                            + (f'by its name it would be of {", ".join(wanted)}. It was not touched. Give it its own '
                               f'name back, or move it out of that folder, then start this again.' if wanted else
                               f'this command is for {SINGLE}. It was not touched.'))
    return facts


def cannot_be_read(path: Path, fault: sqlite3.Error) -> rules.Stopped:
    """What is said of a database that SQLite cannot open."""
    return rules.Stopped(f'{path} cannot be worked in: SQLite says "{fault}". Another start of this command, or '
                         f'another program, may have it open: close that, then start this again. Nothing was changed.')


def to_read(path: Path, wanted: list | None) -> tuple:
    """A finished database opened for reading alone: (the connection, its facts). wanted: as what_it_is() has it.
    Refuses (Stopped) what it refuses, and a database with a run that was not finished."""
    base = sqlite3.connect(path.resolve().as_uri() + '?mode=ro', uri=True, timeout=WAIT)
    try:
        facts = what_it_is(base, path, wanted)
        if base.execute('SELECT 1 FROM run WHERE run_ended IS NULL').fetchone() or not base.execute(
                'SELECT 1 FROM run').fetchone():
            raise rules.Stopped(f'{path} has a run that was not finished, so there is nothing sound to report yet. '
                                f'Start the command that makes it again; it finishes it and makes its report.')
    except sqlite3.Error as fault:
        base.close()
        raise cannot_be_read(path, fault) from None
    except BaseException:
        base.close()
        raise
    return base, facts


class Book:
    """One database of A, open and held by this run alone.

    path: the file.  facts: {column: value} of its one row of experiment.  recipes: {number: Recipe}, all it knows.
    numbers: {named(recipe): its number}.  source: the draws, once take_in() has been called."""

    def __init__(self, path: Path, game: str, kind: str, fresh: bool) -> None:
        """Open a database and hold it until close(). game, kind, fresh: what its name says it is: of which game, REAL
        or INVENTED, and whether of a fresh seed. Refuses (Stopped) one that another program is using, one that is no
        database of PCF, and one that is another than its name says."""
        self.path, self.base = path, sqlite3.connect(path, timeout=WAIT, isolation_level=None)
        try:
            self.base.execute('PRAGMA locking_mode = EXCLUSIVE')
            self.base.execute('BEGIN EXCLUSIVE')                            # the lock stays when this is over
            self.base.execute('COMMIT')
            self.base.execute('PRAGMA foreign_keys = ON')
            self.facts = what_it_is(self.base, path, [SINGLE, game, kind, FRESH if fresh else FIVE])
            self.read_recipes()
        except sqlite3.Error as fault:
            self.base.close()
            raise cannot_be_read(path, fault) from None
        except BaseException:
            self.base.close()
            raise

    def close(self) -> None:
        """Let the file go."""
        self.base.close()

    def one(self, sql: str, *values):
        """The first value of a question's first row; None if it has no row."""
        row = self.base.execute(sql, values).fetchone()
        return None if row is None else row[0]

    @contextmanager
    def whole(self):
        """Around what is written together: all of it, or nothing."""
        self.base.execute('BEGIN IMMEDIATE')
        try:
            yield
        except BaseException:
            self.base.execute('ROLLBACK')
            raise
        self.base.execute('COMMIT')

    def read_recipes(self) -> None:
        """The ways, kinds of circle and recipes that the database knows, with their numbers."""
        self.ways = {rules.Way(*its): key for key, *its in self.base.execute('SELECT * FROM way ORDER BY way_id')}
        self.fields = {rules.Field(circle, size, bool(weighted), share): key for key, circle, size, weighted, share
                       in self.base.execute('SELECT * FROM field ORDER BY fld_id')}
        ways, fields = ({key: one for one, key in its.items()} for its in (self.ways, self.fields))
        self.recipes = {
            number: Recipe(kind, ways.get(way), way, fields.get(field), field, seed)
            for number, kind, way, field, seed in self.base.execute('SELECT * FROM recipe ORDER BY rcp_id')}
        self.numbers = {named(one): number for number, one in self.recipes.items()}

    # ---------------------------------------------------------------------------- what is there, and what is missing

    def last_draw(self) -> int | None:
        """The last draw that the database holds; None if it holds none yet."""
        return self.one('SELECT MAX(drw_number) FROM draw')

    def why_another(self, source: pcf_source.Source, seeds: dict) -> str | None:
        """Why this database cannot be gone on with, in words; None if it can. Other rules, other seeds of the same
        numbers, or an earlier draw that is not what it was: each could alter a forecast (LIF-5). Refuses (Stopped) if
        it knows later draws than the source."""
        last = self.last_draw()
        if last is not None and last > source.last:
            raise rules.Stopped(f'{self.path.name} knows the draws of {source.game} to {last}, but {source.words} goes '
                                f'only to {source.last}. Nothing was changed. See why before going on: were older '
                                f'results put back, or is this database another tree\'s?')
        if self.facts['exp_rules'] != rules.RULES:
            return f'it was made by the rules {self.facts["exp_rules"]}, and these are {rules.RULES}'
        kept = {number: its for number, *its in self.base.execute('SELECT * FROM seed')}
        for number, its in kept.items():
            if number in seeds and list(seeds[number]) != its:
                return f'its seed {number} is another'
        drawn = {}
        for draw, number in self.base.execute('SELECT dwn_drw_number, dwn_number FROM drawn ORDER BY 1, dwn_place'):
            drawn.setdefault(draw, []).append(number - 1)
        balls = source.history.get(rules.POWERBALL_BARREL)
        for draw, ball in self.base.execute('SELECT drw_number, drw_powerball FROM draw ORDER BY 1'):
            at = draw - source.first
            if at < 0 or drawn[draw] != source.history[rules.MAIN][at] or balls and balls[at] != [ball - 1]:
                return f'draw {draw} has been put right since, and it shapes the forecasts after it'
        return None

    def missing(self, lists: dict, last: int) -> dict:
        """{draw: [named recipe, ...]} of every prediction that the lists ask for and that is not there, for the draws
        from the first of the marked 200 to the one after `last`."""
        there, wanted = {}, asked_for(lists)
        for draw, recipe in self.base.execute('SELECT prd_tgt_number, prd_rcp_id FROM prediction'):
            there.setdefault(draw, set()).add(recipe)
        numbers, found = [self.numbers.get(one) for one in wanted], {}
        for draw in range(self.facts['exp_first_marked'], last + 2):
            have = there.get(draw, set())
            its = [one for one, number in zip(wanted, numbers) if number not in have]
            if its:
                found[draw] = its
        return found

    def unfinished(self) -> list:
        """The numbers of the runs that were not finished: scored, checked and reported."""
        return [number for number, in self.base.execute('SELECT run_id FROM run WHERE run_ended IS NULL ORDER BY 1')]

    def other_extras(self, source: pcf_source.Source) -> list:
        """The draws whose supplementaries are not what the database has."""
        kept = {}
        for draw, number in self.base.execute('SELECT * FROM scoring_only'):
            kept.setdefault(draw, set()).add(number)
        return [draw for draw, in self.base.execute('SELECT drw_number FROM draw')
                if kept.get(draw, set()) != set(source.extra[draw - source.first])]

    def scored_otherwise(self) -> bool:
        """Whether the saved scores were made by other scoring rules than these."""
        before = self.one('SELECT run_scoring FROM run ORDER BY run_id DESC LIMIT 1')
        return before not in (None, SCORING) or self.base.execute(
            'SELECT * FROM prize ORDER BY 1, 2').fetchall() != prizes(self.facts['exp_game'])

    def news(self, lists: dict, source: pcf_source.Source) -> list:
        """What a run would have to do, in words; [] if there is nothing new."""
        found, last, missing = [], self.last_draw(), self.missing(lists, source.last)
        if self.unfinished():
            found.append('an earlier run was not finished')
        if last is None or last < source.last:
            found.append(f'draws to take in: {source.last - (source.first - 1 if last is None else last):,}')
        if missing:
            found.append(f'draws to forecast: {len(missing):,}, with {sum(map(len, missing.values())):,} predictions')
        if self.other_extras(source):
            found.append('supplementaries were put right: scores to make again')
        if self.scored_otherwise():
            found.append('the scoring has changed: every score to make again')
        if self.one(f'SELECT COUNT(*) {UNSCORED}'):
            found.append('tickets to score')
        return found

    # ------------------------------------------------------------------------------------------------ a run

    def begin_run(self, lists: dict, source: pcf_source.Source, program: str, versions: str, workers: int) -> tuple:
        """Write a new run with its lists, the draws that are new, and the recipes that are new, all together.
        program, versions: what made it, in words. Supplementaries put right, and another scoring, are taken in here,
        and the scores that they touch are made again. Returns (the run's number, how many scores were made again)."""
        again, scored = None if self.scored_otherwise() else self.other_extras(source), 0
        with self.whole():
            run = self.one('SELECT COALESCE(MAX(run_id), 0) + 1 FROM run')
            self.base.execute('INSERT INTO run VALUES (?,?,?,?,?,?,?,?,?,NULL)', (
                run, source.words, source.last, source.sha256, program, SCORING, versions, workers, date_and_time()))
            self.base.executemany('INSERT INTO asked VALUES (?,?,?)', [
                (run, loop, str(value)) for loop in rules.LOOPS for value in lists[loop]])
            self.take_in(source)
            for name in asked_for(lists):
                if name not in self.numbers:
                    self.add_recipe(*name)
            if again is None or again:
                self.base.executemany('INSERT INTO prize VALUES (?,?,?,?) ON CONFLICT DO UPDATE SET prz_division = '
                                      'excluded.prz_division, prz_points = excluded.prz_points', prizes(source.game))
                scored = self.write_scores(run, source, again)
        return run, scored

    def take_in(self, source: pcf_source.Source) -> None:
        """The draws that the database does not have yet, and every supplementary that was put right."""
        last, put = self.last_draw(), self.base.executemany
        new = range(source.first if last is None else last + 1, source.last + 1)
        balls = source.history.get(rules.POWERBALL_BARREL)
        put('INSERT INTO draw VALUES (?,?)', [
            (draw, balls[draw - source.first][0] + 1 if balls else None) for draw in new])
        put('INSERT INTO drawn VALUES (?,?,?)', [
            (draw, place, number + 1) for draw in new
            for place, number in enumerate(source.history[rules.MAIN][draw - source.first], 1)])
        others = self.other_extras(source)
        put('DELETE FROM scoring_only WHERE sco_drw_number = ?', [(draw,) for draw in others])
        put('INSERT INTO scoring_only VALUES (?,?)', [
            (draw, number) for draw in others for number in source.extra[draw - source.first]])

    def add_recipe(self, kind: str, way, field, seed) -> None:
        """A recipe that the database does not know yet, and its way and kind of circle if they are new too. Each gets
        the next number, which never changes."""
        put = self.base.execute
        if way is not None and way not in self.ways:
            self.ways[way] = len(self.ways) + 1
            put('INSERT INTO way VALUES (?,?,?,?)', (self.ways[way], *way))
        if field is not None and field not in self.fields:
            self.fields[field] = len(self.fields) + 1
            put('INSERT INTO field VALUES (?,?,?,?,?)', (
                self.fields[field], field.circle, field.size, int(field.weighted), field.share))
        number, its = len(self.recipes) + 1, Recipe(kind, way, self.ways.get(way), field, self.fields.get(field), seed)
        put('INSERT INTO recipe VALUES (?,?,?,?,?)', (number, kind, its.way_id, its.field_id, seed))
        self.recipes[number], self.numbers[named(its)] = its, number

    def shared(self, source: pcf_source.Source) -> pcf_draw.Shared:
        """What the workers need of this game, for every draw."""
        pulses = {number: pulse for number, _, pulse in self.base.execute('SELECT * FROM seed')}
        return pcf_draw.Shared(source.game, source.first, source.history, self.recipes, pulses)

    def task(self, game: str, draw: int, missing: list) -> tuple:
        """The arguments of pcf_draw.work() for one draw. missing: its recipes, named; for an old draw with what it has
        already."""
        its_keys = draw * PER_DRAW, draw * PER_DRAW + PER_DRAW - 1
        fresh = self.one('SELECT 1 FROM target WHERE tgt_number = ?', draw) is None
        paths = {tuple(its): key for key, *its in self.base.execute(
            'SELECT pth_id, pth_brl_id, pth_number, pth_down, pth_across FROM path WHERE pth_id BETWEEN ? AND ?',
            its_keys)}
        sets = {}
        for launches, board, *heading in self.base.execute(
                'SELECT stt_lcs_id, stt_brl_id, pth_down, pth_across FROM start JOIN path ON pth_id = stt_pth_id '
                'WHERE stt_lcs_id BETWEEN ? AND ? ORDER BY stt_particle', its_keys):
            sets.setdefault(launches, {}).setdefault(board, []).append(rules.Heading(*heading))
        return game, draw, [self.numbers[one] for one in missing], fresh, paths, sets

    def write(self, run: int, draw: int, rows: dict) -> None:
        """Write a draw's work, whole or not at all. rows: as pcf_draw.work() gives them. A box that an old path has
        already is left as it is; bins are added to those of the same circles."""
        with self.whole():
            self.base.executemany('INSERT INTO target VALUES (?,?)', rows['target'])
            made = draw * PER_DRAW + run
            self.base.execute('INSERT INTO made VALUES (?,?,?,?)', (made, draw, run, date_and_time()))
            for name in pcf_draw.TABLES[1:]:
                its = rows[name]
                if name == 'prediction':
                    its = [(key, target, recipe, made, launches) for key, target, recipe, launches in its]
                if its:
                    self.base.executemany(f'INSERT INTO {name} VALUES ({",".join("?" * len(its[0]))})'
                                          f'{WHEN_THERE.get(name, "")}', its)

    def write_scores(self, run: int, source: pcf_source.Source, draws=()) -> int:
        """Score tickets and write it. draws: the draws whose tickets are all scored again; () for those without a score
        alone; None for every ticket there is. Returns how many were scored. Not in a transaction of its own."""
        if draws is None:
            tickets = self.base.execute(TICKETS).fetchall()
        elif draws:
            tickets = [one for draw in draws for one in self.base.execute(f'{TICKETS} WHERE drw_number = ?', (draw,))]
        else:
            tickets = self.base.execute(f'{COLUMNS} {UNSCORED}').fetchall()
        mains, balls = source.history[rules.MAIN], source.history.get(rules.POWERBALL_BARREL)
        rows = []
        for prediction, end, seven, ball, draw in tickets:
            at, its = draw - source.first, {int(one) - 1 for one in seven.split()}
            now, last = set(mains[at]), set(mains[at - 1])
            extra = int([ball - 1] == balls[at]) if balls else len(its & {one - 1 for one in source.extra[at]})
            rows.append((prediction, end, run, len(its & now), extra, len(its & last), len(its & last & now)))
        self.base.executemany('INSERT OR REPLACE INTO score VALUES (?,?,?,?,?,?,?)', rows)
        return len(rows)

    def faults(self, lists: dict) -> list:
        """What the checks find about the work of every run that is not finished: [(run, check, its words, rows), ...];
        [] when all is sound. rows: the first few that are at fault.  lists: those the newest run was given. What it has
        kept of them is looked at first, since the check of what is missing goes by it."""
        found, runs = [], self.unfinished()
        kept = set(self.base.execute('SELECT ask_loop, ask_value FROM asked WHERE ask_run_id = ?', runs[-1:]))
        odd = sorted(kept ^ {(loop, str(value)) for loop in rules.LOOPS for value in lists[loop]})
        if odd:
            found.append((runs[-1], 'asked', 'The lists kept with the run are those it was given', odd[:SHOWN]))
        for check in db_checks.read_checks(text(CHECKS)):
            for run in runs[-1:] if check.name == OF_THE_NEWEST else runs:
                its = {'run': run, 'first': self.facts['exp_first_marked']}
                rows = self.base.execute(check.sql, its).fetchmany(SHOWN)
                if rows:
                    found.append((run, check.name, check.words.removeprefix(db_checks.FIRST_WORDS).strip(), rows))
        rows = self.base.execute('PRAGMA foreign_key_check').fetchmany(SHOWN)
        if rows:
            found.append((runs[-1], 'keys', 'Every key leads to a row that is there', rows))
        return found

    def finish(self) -> None:
        """Say of every run that was not finished that it is: its work is scored, checked and reported. An older one
        that was stopped is closed with it, also where its own lists asked for more (LIF-1)."""
        with self.whole():
            self.base.execute('UPDATE run SET run_ended = ? WHERE run_ended IS NULL', (date_and_time(),))


# The tickets of draws that are known: what is asked of them, where they are; and those of them that have no score.
COLUMNS = 'SELECT tkt_prd_id, tkt_end, tkt_numbers, tkt_powerball, drw_number'
KNOWN = (f'FROM draw JOIN prediction ON prd_id BETWEEN drw_number * {PER_DRAW} AND drw_number * {PER_DRAW} + '
         f'{PER_DRAW - 1} JOIN ticket ON tkt_prd_id = prd_id')
UNSCORED = f'{KNOWN} LEFT JOIN score ON scr_prd_id = tkt_prd_id AND scr_end = tkt_end WHERE scr_prd_id IS NULL'
TICKETS = f'{COLUMNS} {KNOWN}'
# What happens to a row that is there already, in the two tables where that can be: when circles are added to an old
# draw.
WHEN_THERE = {
    'path_box': ' ON CONFLICT DO NOTHING',
    'chance_bin': ' ON CONFLICT DO UPDATE SET bin_asked = bin_asked + excluded.bin_asked, bin_caught = bin_caught + '
                  'excluded.bin_caught, bin_expected = bin_expected + excluded.bin_expected, bin_taken = bin_taken + '
                  'excluded.bin_taken'}
