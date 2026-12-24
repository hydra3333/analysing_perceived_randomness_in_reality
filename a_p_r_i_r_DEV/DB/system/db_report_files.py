"""A ranking CSV read whole and checked before a row of it is loaded: the seven checks, and its rows as fields.

What this file is for
    A game's results database (R-052) holds the ranking reports' own figures: the track CSV's, the method CSV's
    and the hit-rate CSV's of every draw whose file is there and current (db_report_state says which). This file
    reads one such file whole and makes the seven checks of the design before any row of it exists:
      1. its headings are exactly the set expected for this game and kind, none repeated, every row as wide;
      2. every row is of this game and this draw, and no key is repeated;
      3. its keys are exactly the keys the writer makes, worked out apart from the file: the reporting part's own
         population (the methods with a first target at or before the draw, those since retired included): TOP and
         WORST for each in the track file, one row for each in the method file, every event for each track in the
         hit-rate file;
      4. the file's own repeated facts are the same on every row, and its count of tracks or of methods is its rows;
      5. every reported rank lies between 1 and its own population (a hit rate's, within its event);
      6. every value has its column's form: a number, a draw, yes or no, "-", inf; in the hit-rate file the five
         cells from k_3 on say "not attainable at this n" all together or not at all, and an unscored track's
         figures are all "-";
      7. its counts agree with what the loaded forecasts and scores give through that draw by plain counting, for
         the variants kept.
    With them, the fair reference's own figures wherever the file gives one (luck's hits and prizes; an event's fair
    rate and its expectation) are the very numbers the reporting part writes. So a figure that would fail a check of
    the finished database, or a value that SQLite would refuse, is found here, and costs the one file alone.
    Then the owner's rule is applied: only the rows of included variants are kept, and every row left out must
    belong to an omitted one. The file's own counts and yardsticks are stored as reported; nothing is derived from
    the rows kept. A file that fails is left out, with which check failed in plain words, and only that file: the
    build goes on and the science never depends on it. It reads the file it is given; it writes nothing.

    A fault has two forms of words. Which check failed is kept in the database, and names no method. What was found,
    methods by name among it, is for the build's validation report alone.

    What these checks cannot see, said plainly: a figure the reporting code computes, such as a Z; and a different
    history with the same counts.

Which part of the specification it carries out
    doc/Predictive_Randomness_R052_Model_And_Loader_Design_v0_8.md (RAT-193), section 7.2A ("Valid"; the owner's
    rule; N1: one bad file is left out) and section 4.4 (the hit-rate table's two kinds of empty).

Which of the project's own modules it uses
    db_report_fields            the rule for a CSV's headings: what becomes of each, and the field it is kept in
    reporting.fair_laws         laws_of_game: the game's laws, for its columns and events
    reporting.hit_rates         events_of, NOT_ATTAINABLE: the events of the hit-rate file
    reporting.measures          binomial_chance: an event's fair chance
    reporting.ranking_reports   the kinds of column (words, a count, a figure), and csv_cell: a value as it is written

What uses it
    db_build.py (the build), and the tests.
"""
from __future__ import annotations

import csv
import io
import math
import re
from dataclasses import dataclass, field
from pathlib import Path

from reporting import fair_laws, hit_rates, measures, ranking_reports

import db_report_fields as fields
from db_report_fields import HIT_RATES, METHODS, TRACKS

# The two tracks of a method, as a CSV's "readout" names them.
TOP, WORST = 'TOP', 'WORST'
# What a CSV writes for a value that is undefined, and for yes and no.
EMPTY = '-'
YES_NO = {'yes': 1, 'no': 0}
# The forms a cell can have: a whole number; a number as Python writes a float (inf and -inf too).
WHOLE_NUMBER = re.compile(r'0|-?[1-9][0-9]*')
NUMBER = re.compile(r'-?(inf|[0-9]+(\.[0-9]+)?(e[-+]?[0-9]+)?)')
# The headings of the tables that hold a file's own facts, by kind, and the heading whose count is the file's rows.
RANKING_TABLE = {TRACKS: 'track_ranking', METHODS: 'method_ranking'}
ROWS_HEADING = {TRACKS: 'tracks', METHODS: 'methods'}
# The headings of the track file, the method file and the hit-rate file that the loader counts for itself.
SCORED, FIRST_SCORED, LAST_SCORED, EXPECTED = 'scored', 'first_scored', 'last_scored', 'expected_targets'
# The hit-rate file's four figures that an unscored track leaves empty, and the heading that says it is unscored.
UNSCORED_FIGURES = ('successes', 'rate', 'fair_rate', 'expected')
ATTAINABLE_FIELD = 'hit_k_3_is_attainable'
# The most names said of one kind of difference in a reason.
NAMES_SHOWN = 4
# The whole numbers a field can hold (SQLite's INTEGER has 64 bits, one of them the sign).
LEAST_WHOLE, GREATEST_WHOLE = -2 ** 63, 2 ** 63 - 1
# How a number that has no end is written; any other text that Python reads as one is a number too great to hold.
INFINITE = ('inf', '-inf')
# What each check is called where it is kept in the database (rcv_reason). These words name no method: the names of
# methods left out of a database appear in its validation report alone.
UNREADABLE, HEADINGS = 'it cannot be read as a CSV', 'its headings are not the set expected'
KEYS, FACTS, FORMS = ('its rows are not those due for this game and draw', 'its own facts do not agree with each other',
                      'a value is not of its column\'s form')
COUNTS, LUCK, OWNERS = ('its counts are not those of the forecasts and scores loaded',
                        'its figures for luck are not the fair reference\'s', 'it names a method it should not')


class FileFault(Exception):
    """A CSV failed one of the loader's checks; the file is left out, and only that file.

    check: which check, in the words kept in the database (one of those above). The exception's own words say what
    was found, methods by name among it, and are for the validation report alone.
    """

    def __init__(self, check: str, words: str) -> None:
        self.check = check
        super().__init__(words)


@dataclass
class Counted:
    """What the loaded forecasts and scores give one variant through a draw, by plain counting.

    expected: its targets from its first target through the draw.  scored: its scored draws; first and last: the
    first and the last of them, or None.  before, after: its scored forecasts made before, and after, the result
    was on file.  hits: {TOP or WORST: [main hits, Powerball hits]}.  wins: {TOP or WORST: [wins of division 1,
    ...]}.
    """
    expected: int = 0
    scored: int = 0
    first: int | None = None
    last: int | None = None
    before: int = 0
    after: int = 0
    hits: dict = field(default_factory=lambda: {TOP: [0, 0], WORST: [0, 0]})
    wins: dict = field(default_factory=dict)


class Tally:
    """The loader's own count of the stored science, walked once in draw order and reused for every file.

    It is fed the rows of the science as they are loaded (add_part: a variant's forecast, scoring and
    ticket_result rows), and then asked, in rising draw order, what each variant had through a draw (through).
    """

    def __init__(self, divisions: int) -> None:
        """divisions: how many prize divisions the game has."""
        self.divisions = divisions
        self.first_target, self.on_file, self.results = {}, {}, {}
        self.counted, self.walked_to = {}, None

    def add_part(self, part: dict) -> None:
        """Take in one part of db_rows.science_parts: only a variant's own rows are read."""
        for row in part.get('variant', ()):
            self.first_target[row['var_identity']] = row['var_first_target_drw_number']
        for row in part.get('forecast', ()):
            self.on_file[row['fct_var_identity'], row['fct_drw_number']] = row['fct_result_was_on_file']
        for row in part.get('ticket_result', ()):
            self.results.setdefault((row['tkr_var_identity'], row['tkr_drw_number']), {})[row['tkr_type']] = (
                row['tkr_main_matches'], row['tkr_powerball_matches'] or 0, row['tkr_division'])

    def through(self, draw: int) -> dict:
        """{variant: Counted} of every variant whose first target is at or before a draw. The draws must be asked
        for in rising order: the stored rows are walked once."""
        if self.walked_to is not None and draw < self.walked_to:
            raise ValueError(f'the tally was already walked to draw {self.walked_to}; draw {draw} is before it')
        start = min(self.first_target.values(), default=draw + 1) if self.walked_to is None else self.walked_to + 1
        for at in range(start, draw + 1):
            for identity, first in self.first_target.items():
                if at < first:
                    continue
                counted = self.counted.setdefault(identity, Counted(wins={TOP: [0] * self.divisions,
                                                                          WORST: [0] * self.divisions}))
                counted.expected += 1
                results = self.results.get((identity, at))
                if results is None:
                    continue
                counted.scored += 1
                counted.first = at if counted.first is None else counted.first
                counted.last = at
                if self.on_file.get((identity, at)):
                    counted.after += 1
                else:
                    counted.before += 1
                for readout, (main, powerball, division) in results.items():
                    counted.hits[readout][0] += main
                    counted.hits[readout][1] += powerball
                    if division:
                        counted.wins[readout][division - 1] += 1
        self.walked_to = draw           # a variant has a count here only once a draw at or after its first target
        return dict(self.counted)       # has been walked, so these are exactly the variants due by this draw


def some(names) -> str:
    """A few of some names and how many there are, for example '3: a, b, c'."""
    names = sorted(str(name) for name in names)
    return f'{len(names)}: {", ".join(names[:NAMES_SHOWN])}{" ..." if len(names) > NAMES_SHOWN else ""}'


def read_rows(path: Path, kind: str, columns: list) -> list:
    """Check 1: read a CSV whole and return its rows, each {heading: cell}.

    columns: the kind's fields.report_columns for the game. Refuses (FileFault) a file that cannot be read as text,
    whose headings are not exactly the set expected (none missing, none unknown, none repeated), or that has a row
    of another width than its heading row, or no row at all.
    """
    try:
        text = Path(path).read_bytes().decode('utf-8')
        table = list(csv.reader(io.StringIO(text, newline=''), strict=True))
    except (OSError, UnicodeDecodeError, csv.Error) as fault:
        raise FileFault(UNREADABLE, f'the file cannot be read as a CSV ({type(fault).__name__}: {fault})') from None
    if len(table) < 2:
        raise FileFault(UNREADABLE, 'the file holds no row beneath its headings')
    header, expected = table[0], [column.name for column in columns]
    if len(set(header)) != len(header) or set(header) != set(expected):
        found = [f'missing ({some(set(expected) - set(header))})' if set(expected) - set(header) else '',
                 f'not known ({some(set(header) - set(expected))})' if set(header) - set(expected) else '',
                 'a heading is there twice' if len(set(header)) != len(header) else '']
        raise FileFault(HEADINGS, 'its headings are not the set expected for this game and kind: '
                        + '; '.join(part for part in found if part))
    for number, row in enumerate(table[1:], 2):
        if len(row) != len(header):
            raise FileFault(HEADINGS, f'line {number} has {len(row)} cells under {len(header)} headings')
    return [dict(zip(header, row)) for row in table[1:]]


def key_of(kind: str, row: dict) -> tuple:
    """A row's key: (method, track) in the track file, (method,) in the method file, (method, track, event) in
    the hit-rate file."""
    if kind == TRACKS:
        return row['line'], row['readout']
    return (row['line'],) if kind == METHODS else (row['line'], row['readout'], row['event'])


def check_keys(kind: str, rows: list, game_id: str, draw: int, population: list, events: tuple) -> None:
    """Checks 2 and 3: every row of this game and draw, no key twice, and the keys exactly those the writer makes.

    population: the methods with a first target at or before the draw, in the reporting part's own population.
    events: the game's hit-rate events. Refuses (FileFault), naming missing and unexpected keys.
    """
    wrong = [number for number, row in enumerate(rows, 2) if row['game'] != game_id or row['draw'] != str(draw)]
    if wrong:
        raise FileFault(KEYS, f'line {wrong[0]} is of another game or draw than {game_id} draw {draw}')
    keys = [key_of(kind, row) for row in rows]
    if len(set(keys)) != len(keys):
        twice = {key for key in keys if keys.count(key) > 1}
        raise FileFault(KEYS, f'a key is there twice ({some("/".join(key) for key in twice)})')
    if kind == TRACKS:
        due = {(identity, readout) for identity in population for readout in (TOP, WORST)}
    elif kind == METHODS:
        due = {(identity,) for identity in population}
    else:
        due = {(identity, readout, event.identity) for identity in population for readout in (TOP, WORST)
               for event in events}
    if set(keys) != due:
        found = [f'missing ({some("/".join(key) for key in due - set(keys))})' if due - set(keys) else '',
                 f'not expected ({some("/".join(key) for key in set(keys) - due)})' if set(keys) - due else '']
        raise FileFault(KEYS, 'its rows are not those the reporting part makes for this draw: '
                        + '; '.join(part for part in found if part))


def check_repeated_facts(kind: str, rows: list, headings: list, events: tuple) -> None:
    """Check 4: the file's own facts are the same on every row; its count of tracks or methods is its rows; in the
    hit-rate file each event's title and measure are the registry's. Refuses (FileFault)."""
    by_event = {event.identity: (event.title, event.measure) for event in events}
    for item in headings:
        if item.disposition in (fields.KEY, fields.ROW) or item.heading in ('retired_from', 'retired_reason'):
            continue
        if kind == HIT_RATES and item.heading in ('event_title', 'same_test_as'):
            continue
        if len({row[item.heading] for row in rows}) != 1:
            raise FileFault(FACTS, f'"{item.heading}" is a fact of the file and is not the same on every row')
    if kind == HIT_RATES:
        for number, row in enumerate(rows, 2):
            if (row['event_title'], row['same_test_as']) != by_event.get(row['event']):
                raise FileFault(FACTS, f'line {number}: the title or the measure of {row["event"]} is not the '
                                       f'game\'s own')
    elif rows[0][ROWS_HEADING[kind]] != str(len(rows)):
        raise FileFault(FACTS, f'its "{ROWS_HEADING[kind]}" says {rows[0][ROWS_HEADING[kind]]} and it has '
                               f'{len(rows)} rows')


def check_forms(kind: str, rows: list, columns: list) -> None:
    """Checks 5 and 6: every value has its column's form, and every rank lies between 1 and its population.

    Refuses (FileFault), naming the line and the heading.
    """
    kinds = {column.name: column.kind for column in columns}
    five = fields.LOADER_FIELDS[ATTAINABLE_FIELD]
    population = len(rows) if kind != HIT_RATES else len({(row['line'], row['readout']) for row in rows})
    for number, row in enumerate(rows, 2):
        where = f'line {number}'
        not_attainable = [row[heading] == hit_rates.NOT_ATTAINABLE for heading in five] if kind == HIT_RATES else []
        if any(not_attainable) and not all(not_attainable):
            raise FileFault(FORMS, f'{where}: "{hit_rates.NOT_ATTAINABLE}" is in some of the five cells from k_3 and '
                                   f'not in all')
        if kind == HIT_RATES and row[SCORED] == '0' and any(row[heading] != EMPTY for heading in UNSCORED_FIGURES
                                                            + five):
            raise FileFault(FORMS, f'{where}: an unscored track has a figure where "-" is due')
        if kind == HIT_RATES and row[SCORED] != '0' and any(row[heading] == EMPTY for heading in UNSCORED_FIGURES
                                                            + five):
            raise FileFault(FORMS, f'{where}: a scored track has "-" where a figure is due')
        for heading, cell in row.items():
            if cell == EMPTY:
                if fields.is_never_empty(kind, heading):
                    raise FileFault(FORMS, f'{where}: "{heading}" is "-", which the reporting part never writes there')
                continue
            if any(not_attainable) and heading in five:
                continue
            if heading in fields.YES_NO_HEADINGS:
                sound = cell in YES_NO
            elif kinds[heading] == ranking_reports.WORDS:
                sound = bool(cell)
            elif kinds[heading] == ranking_reports.COUNT:
                sound = is_whole(cell)
            else:
                sound = NUMBER.fullmatch(cell) is not None and (cell in INFINITE or math.isfinite(float(cell)))
            if not sound:
                raise FileFault(FORMS, f'{where}: "{heading}" holds "{cell[:40]}", which is not of its column\'s '
                                       f'form')
            if heading.endswith(fields.RANK_ENDING) and not 1 <= int(cell) <= population:
                raise FileFault(FORMS, f'{where}: the rank {cell} under "{heading}" is not between 1 and its '
                                       f'population of {population}')


def is_whole(cell: str) -> bool:
    """Whether a cell is a whole number that a field can hold. A longer one is not turned into a number to see."""
    return (WHOLE_NUMBER.fullmatch(cell) is not None and len(cell) <= len(str(LEAST_WHOLE))
            and LEAST_WHOLE <= int(cell) <= GREATEST_WHOLE)


def whole(cell: str) -> int | None:
    """A cell that is a whole number or "-", as a number or None."""
    return None if cell == EMPTY else int(cell)


def check_counts(kind: str, rows: list, counted: dict, included: set, laws) -> None:
    """Check 7: the file's counts against the loader's own plain count of the loaded forecasts and scores, for the
    variants kept. Refuses (FileFault), naming the line, the heading, what the file says and what was counted."""
    for number, row in enumerate(rows, 2):
        identity = row['line']
        if identity not in included:
            continue
        tally, readout = counted[identity], row.get('readout')
        due = {SCORED: tally.scored}
        if kind != HIT_RATES:
            due.update({FIRST_SCORED: tally.first, LAST_SCORED: tally.last, EXPECTED: tally.expected})
        if kind == TRACKS:
            due.update({'main_hits': tally.hits[readout][0], 'made_before': tally.before, 'made_after': tally.after})
            if laws.powerball is not None:
                due['pb_hits'] = tally.hits[readout][1]
            due.update({f'MR0.W{place}': wins for place, wins in enumerate(tally.wins[readout], 1)})
        if kind == METHODS and tally.scored:
            due.update({'top_main_hits': tally.hits[TOP][0], 'worst_main_hits': tally.hits[WORST][0]})
        for heading, value in due.items():
            if whole(row[heading]) != value:
                raise FileFault(COUNTS, f'line {number} ({identity}): "{heading}" says {row[heading]}, and the '
                                        f'forecasts and scores loaded give {EMPTY if value is None else value}')


def check_luck(kind: str, rows: list, laws) -> None:
    """The fair reference's own figures, wherever the file gives one, against the very text the reporting part
    writes: in the track file luck's main hits, Powerball hits and prizes, each the track's scored draws times the
    fair figure a draw; in the hit-rate file each event's fair rate, and its expectation. A track with no scored draw
    has "-" in each. Refuses (FileFault), naming the line. It is a check of the writer's own form: the same number
    written another way (with noughts at its end, say) is refused too, which says nothing against the figure. (The
    checks on the finished database hold the same figures once more, against its own reference.)"""
    if kind == METHODS:
        return
    if kind == TRACKS:
        a_draw = {'main_luck': laws.main_mean, 'prize_luck': 1 - laws.no_prize}
        if laws.powerball is not None:
            a_draw['pb_luck'] = laws.powerball
    chances = {event.identity: measures.binomial_chance(laws, event.measure) for event in hit_rates.events_of(laws)}
    for number, row in enumerate(rows, 2):
        draws = int(row[SCORED])
        due = ({heading: draws * figure for heading, figure in a_draw.items()} if kind == TRACKS else
               {'fair_rate': chances[row['event']], 'expected': draws * chances[row['event']]})
        for heading, figure in due.items():
            written = EMPTY if draws == 0 else ranking_reports.csv_cell(figure)
            if row[heading] != written:
                raise FileFault(LUCK, f'line {number}: "{heading}" says {row[heading]}, where {written} is due for '
                                      f'{draws} scored draws')


def value_of(item, cell: str):
    """A cell as the value of its field: "-" empty; yes and no 1 and 0; a whole number; a number made from the
    cell's text by Python's own conversion, so that it is the report's own to the last bit; words as they are."""
    if cell == EMPTY:
        return None
    if item.heading in fields.YES_NO_HEADINGS:
        return YES_NO[cell]
    if item.sql_type == fields.INTEGER:
        return int(cell)
    return float(cell) if item.sql_type == fields.REAL else cell


def fact_of(column, cell: str):
    """A fact of the file as its value: a count a whole number, words as they are, any other a number; "-"
    empty."""
    if cell == EMPTY:
        return None
    if column.kind == ranking_reports.COUNT:
        return int(cell)
    return cell if column.kind == ranking_reports.WORDS else float(cell)


def rows_of(kind: str, rows: list, headings: list, columns: list, draw: int, included: set, omitted: set) -> dict:
    """The owner's rule, then the fields: only the rows of included variants are kept, and every row left out must
    belong to an omitted one.

    Returns {table: [row, ...]}: the file's own facts first (track_ranking or method_ranking: one row), then its
    rows (track_result, method_result or hit_rate). Refuses (FileFault) a row of a variant that is neither included
    nor omitted, and a kept row that says its variant is retired.
    """
    acronym = fields.ROW_TABLE[kind][1]
    unknown = {row['line'] for row in rows} - included - omitted
    if unknown:
        raise FileFault(OWNERS, f'it has rows of variants that are neither included nor left out by name '
                                f'({some(unknown)})')
    kept = [row for row in rows if row['line'] in included]
    retired = [row['line'] for row in kept if (row.get('retired_from', EMPTY), row.get('retired_reason', EMPTY))
               != (EMPTY, EMPTY)]
    if retired:
        raise FileFault(OWNERS, f'a variant kept is said by the file to be retired ({some(retired)})')
    found = {}
    if kind in RANKING_TABLE:
        by_name = {column.name: column for column in columns}
        facts = {item.field: fact_of(by_name[item.heading], rows[0][item.heading]) for item in headings
                 if item.disposition == fields.ONCE and item.field.startswith(('trr_', 'mtr_'))}
        found[RANKING_TABLE[kind]] = [{f'{"trr" if kind == TRACKS else "mtr"}_drw_number': draw, **facts}]
    stored = [item for item in headings if item.disposition == fields.ROW]
    five = fields.LOADER_FIELDS[ATTAINABLE_FIELD]
    made = []
    for row in kept:
        values = {f'{acronym}_drw_number': draw, f'{acronym}_var_identity': row['line']}
        if kind != METHODS:
            values[f'{acronym}_type'] = row['readout']
        if kind == HIT_RATES:
            values['hit_evt_id'] = row['event']
            attainable = None if row['successes'] == EMPTY else int(row['k_3'] != hit_rates.NOT_ATTAINABLE)
            values[ATTAINABLE_FIELD] = attainable
        for item in stored:
            cell = row[item.heading]
            values[item.field] = (None if kind == HIT_RATES and item.heading in five
                                  and cell == hit_rates.NOT_ATTAINABLE else value_of(item, cell))
        made.append(values)
    found[fields.ROW_TABLE[kind][0]] = made
    return found


def examine(path: Path, kind: str, game_id: str, draw: int, population: list, counted: dict, included: set,
            omitted: set) -> tuple:
    """Read one CSV whole, make the seven checks, apply the owner's rule, and give its rows.

    path: the file.  kind: TRACKS, METHODS or HIT_RATES.  draw: the draw it runs through.  population: the methods
    the reporting part gives a row through that draw.  counted: Tally.through(draw).  included, omitted: the
    roster's variants, by identity.
    Returns ({table: rows}, the role the file says it was made in). Refuses (FileFault) with which check failed.
    """
    laws = fair_laws.laws_of_game(game_id)
    columns = fields.report_columns(laws, kind)
    headings = fields.headings_of(kind, columns)
    events = hit_rates.events_of(laws)
    rows = read_rows(path, kind, columns)
    check_keys(kind, rows, game_id, draw, population, events)
    check_repeated_facts(kind, rows, headings, events)
    check_forms(kind, rows, columns)
    check_counts(kind, rows, counted, included, laws)
    check_luck(kind, rows, laws)
    return rows_of(kind, rows, headings, columns, draw, included, omitted), rows[0]['tree_role']
