"""MR16, the hit rates: for each track and each kind of success, its rate, an exact interval, and what 3 sigma needs.

What this file is for
    A success here is a yes-or-no event at a draw: any prize, each prize division, at least 2, 3 or 4 main hits,
    the Powerball picked. For each track and each event this file gives how often the track had it, the fair
    rate beside it, the Clopper-Pearson 95 per cent interval for the rate, both tails and the signed Z, the
    count a track would need to reach 3 sigma over its own scored draws (k_3), the rate that is, and the power:
    how often a track whose true rate were constantly 1.5 times, or 2 times, the fair rate would reach that count.
    With a few hundred draws the intervals are wide; seeing that plainly keeps striking counts from being
    over-read. It vetoes nothing and selects nothing.

    Every event's tails are the track table's own: any prize is MR4.ANY, each division is MR4.C.1 or MR4.X.d, the
    Powerball is MR7.PB, and at least 2, 3 or 4 main hits are MR16.M2 to MR16.M4 (reporting/measures.py). So no
    event is a second test of the same thing, and the yardsticks count each test once. The Z rank of an event is
    the rank of its measure's Z sort in the track table. The rank by the interval's lower bound (R3's descriptive
    order, "the rate the data most surely supports") is worked here. The interval is a constant-rate reference
    interval: it has guaranteed coverage only for independent draws with one common rate, and no coverage is
    claimed for varying, selected or adaptive rates. The powers hold only for those two constant rates.

Which part of the design it carries out
    The phase 2 design, RAT-92 (doc/Predictive_Randomness_Reporting_Phase_2_Addition_v0_3.md), sections 2.2 (the
    events, the figures and the edges, with the reviewer's P2-D01), 2.6 (the sort by the lower bound and its
    second key) and 3 (the hit-rate table); R3 v0.5 section 17.6, MR16.

Which of the project's own modules it uses
    reporting.fair_laws        binomial_log_tails, log_combinations: the exact tails, in logarithms
    reporting.measures         main_hit_events, binomial_chance, canonical_measure: the events and their chances
    reporting.ranking_reports  Column and the kinds of value; csv_cell, chance_and_log, wrapped: one way of
                               writing a value, a chance and a legend for every CSV

What uses it
    reporting/report_job.py (the hit-rate CSV and its companion text), reporting/workbook.py (the Hit rates
    sheet and its Legends), the tests.
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from fractions import Fraction

from scipy.special import betaincinv, ndtr

import csv
import io

from reporting import fair_laws, measures, ranking_reports
from reporting.ranking_reports import CHANCE, COUNT, FIGURE, LOG, PROBABILITY, RATE, SIGMA, WORDS, Column

# The level k_3 is set at: the upper tail of a standard normal at 3 (R3 17.5.3: 0.00134990), in logarithms.
THREE_SIGMA = 3.0
LOG_THREE_SIGMA_TAIL = math.log(ndtr(-THREE_SIGMA))
# The two constant rates the power is shown for, as multiples of the fair rate (R3 17.6, MR16).
POWER_FACTORS = (Fraction(3, 2), Fraction(2))
# The confidence of the interval, and each end's share of what it leaves out.
INTERVAL_CONFIDENCE = 0.95
INTERVAL_TAIL = (1.0 - INTERVAL_CONFIDENCE) / 2.0
# What the k_3 columns say where even a success at every draw would not reach 3 sigma (the reviewer's P2-D01).
NOT_ATTAINABLE = 'not attainable at this n'


@dataclass(frozen=True)
class Event:
    """One kind of success of MR16.

    identity: for example 'MR16.ANYDIV', 'MR16.PD9' (a Powerball division), 'MR16.OD3' (an Oz Lotto division),
    'MR16.M3' or 'MR16.PB'.  title: a few words, for example 'Division 9 exactly'.
    measure: the identity of the track table's measure that counts it, for example 'MR4.X.9'.
    new_test: True for MR16.M2 to MR16.M4, the events that are tests of their own; False for those that are
    another measure's test under another name.
    """
    identity: str
    title: str
    measure: str
    new_test: bool


@dataclass(frozen=True)
class HitRate:
    """One track's figures for one event (one row of the hit-rate table).

    row_index: which track of the table it is.  event: the Event.  draws: n, the track's scored draws.
    successes: k, the draws with the event; None (with every other figure None) for a track with no scored draw.
    chance: p, the fair rate a draw (exact).  interval: (lower, upper) of the 95 per cent interval for the rate.
    tails: the event's Tails (both inclusive tails under fair draws).  needed: k_3, the least k that reaches
    3 sigma over n draws, or None where even k = n does not.  powers: the chance of reaching k_3 if the true
    rate were constantly 1.5 p, and 2 p (None where k_3 is None).
    """
    row_index: int
    event: Event
    draws: int
    successes: int | None
    chance: Fraction
    interval: tuple | None
    tails: object
    needed: int | None
    powers: tuple | None

    @property
    def rate(self):
        """k / n, an exact fraction; None for a track with no scored draw."""
        return None if self.successes is None else Fraction(self.successes, self.draws)

    @property
    def expected(self):
        """n p, luck's expectation of k: an exact fraction."""
        return self.draws * self.chance

    @property
    def needed_rate(self):
        """k_3 / n, the observed rate a result must reach to be 3 sigma over n draws; None where unattainable."""
        return None if self.needed is None else Fraction(self.needed, self.draws)

    @property
    def needed_ratio(self):
        """k_3 / (n p), how many times luck's rate that is; None where unattainable."""
        return None if self.needed is None else Fraction(self.needed) / self.expected


def events_of(laws) -> tuple:
    """Every event of MR16 for a game, in R3's order: any prize, each division (Division 1 first), at least 2, 3
    and 4 main hits, and for Powerball the Powerball. Fourteen for Powerball, eleven for Oz Lotto."""
    count = len(laws.division_chances)
    letter = 'P' if laws.powerball is not None else 'O'
    found = [Event('MR16.ANYDIV', 'any prize', 'MR4.ANY', False)]
    for number in range(1, count + 1):
        found.append(Event(f'MR16.{letter}D{number}', f'Division {number} exactly',
                           measures.canonical_measure(laws, f'MR4.X.{number}'), False))
    found += [Event(event.identity, event.title, event.identity, True) for event in measures.main_hit_events()]
    if laws.powerball is not None:
        found.append(Event('MR16.PB', 'the Powerball picked', 'MR7.PB', False))
    return tuple(found)


def interval_of(successes: int, draws: int) -> tuple:
    """The Clopper-Pearson 95 per cent interval for a rate, from k successes in n draws: (lower, upper), with a
    lower bound of exactly 0 for k = 0 and an upper bound of exactly 1 for k = n; for example about
    (0.10355, 0.16864) for 60 in 449. A constant-rate reference interval (see the header)."""
    lower = 0.0 if successes == 0 else float(betaincinv(successes, draws - successes + 1, INTERVAL_TAIL))
    upper = 1.0 if successes == draws else float(betaincinv(successes + 1, draws - successes, 1.0 - INTERVAL_TAIL))
    return lower, upper


class Thresholds:
    """k_3 and the two powers for each (n, p) asked, each worked once and kept for the table being made."""

    def __init__(self) -> None:
        """Nothing is worked out until it is asked for."""
        self.combinations = {}
        self.at_least = {}

    def log_at_least(self, draws: int, chance: Fraction):
        """log P(X >= k) for k = 0 .. n, X binomial with n draws at an exact chance strictly between 0 and 1."""
        if (draws, chance) not in self.at_least:
            if draws not in self.combinations:
                self.combinations[draws] = fair_laws.log_combinations(draws)
            self.at_least[(draws, chance)] = fair_laws.binomial_log_tails(draws, chance, self.combinations[draws])[0]
        return self.at_least[(draws, chance)]

    def needed(self, draws: int, chance: Fraction) -> int | None:
        """k_3: the least k with P(X >= k) at most the 3-sigma tail, X binomial(n, p); None if no k up to n is.
        For example 79 for 449 Powerball draws and at least 3 main hits; 1 for Division 1."""
        at_least = self.log_at_least(draws, chance)
        return next((successes for successes in range(draws + 1)
                     if at_least[successes] <= LOG_THREE_SIGMA_TAIL), None)

    def powers(self, draws: int, chance: Fraction, needed: int) -> tuple:
        """The chance of at least `needed` successes in n draws if the true rate were constantly 1.5 p, and 2 p
        (each capped at certainty); for example about (0.75, 1.00) for 449 Powerball draws, 3 or more main
        hits. A description of those two constant rates only."""
        found = []
        for factor in POWER_FACTORS:
            rate = factor * chance
            found.append(1.0 if rate >= 1 else math.exp(float(self.log_at_least(draws, rate)[needed])))
        return tuple(found)


def hit_rates(table) -> list:
    """Every row of the hit-rate table of a draw: for each track of the table, in its order, each event of the
    game, in events_of's order. A track with no scored draw has a row for each event with no figures.

    table: the ranking_reports.Table of the draw. Each event's tails are those of its measure in the table.
    Refuses (KeyError) if a measure an event reads is not among a scored track's figures.
    """
    laws, thresholds, found = table.laws, Thresholds(), []
    events = events_of(laws)
    for row_index, item in enumerate(table.measured):
        draws = item.row.scored_count
        for event in events:
            chance = measures.binomial_chance(laws, event.measure)
            if not item.figures:
                found.append(HitRate(row_index, event, draws, None, chance, None, None, None, None))
                continue
            figure = item.figures[event.measure]
            needed = thresholds.needed(draws, chance)
            found.append(HitRate(row_index, event, draws, figure.observed, chance,
                                 interval_of(figure.observed, draws), figure.tails, needed,
                                 None if needed is None else thresholds.powers(draws, chance, needed)))
    return found


def bound_key(rate: HitRate) -> tuple:
    """A row's two keys in the rank by lower bound: (the interval's lower end, the signed Z), both exact floats
    of exact figures, compared by equality alone; for example (0.0, 0.0) for no prize at all."""
    return rate.interval[0], rate.tails.signed_z_bounds[0]


def bound_ranks(rates: list) -> dict:
    """The rank of each row by its interval's lower bound within its event, greatest first; then its signed Z,
    greatest first (RAT-92 section 2.6). Competition ranks; a rank is shared by rows whose two keys are equal,
    whatever their k and n: no prize over 40 draws and over 90 both have a lower bound of 0 and a Z of 0, and
    share a rank (the reviewer's P2-S1-C01). Rows that share a rank stand in the table's order. Rows with no
    figure are unranked.

    Returns {(event identity, row index): rank or None}.
    """
    ranks = {}
    for event in dict.fromkeys(rate.event for rate in rates):
        ranked = [rate for rate in rates if rate.event == event and rate.successes is not None]
        ranked.sort(key=lambda rate: (-bound_key(rate)[0], -bound_key(rate)[1], rate.row_index))
        place = 0
        for position, rate in enumerate(ranked):
            if position == 0 or bound_key(ranked[position - 1]) != bound_key(rate):
                place = position + 1
            ranks[(event.identity, rate.row_index)] = place
        for rate in rates:
            if rate.event == event and rate.successes is None:
                ranks[(event.identity, rate.row_index)] = None
    return ranks


# ---------------------------------------------------------------- the CSV, its companion text, the sheet's columns

def file_name(game_id: str, draw: int) -> str:
    """The hit-rate CSV of a draw, from the reports folder, for example
    'rankings/d01593/rank_POWERBALL_d01593_hit_rates.csv'."""
    return f'{ranking_reports.draw_folder(draw)}/rank_{game_id}_d{draw:05d}_hit_rates.csv'


def columns_name(game_id: str) -> str:
    """The companion text of a game's hit-rate CSVs, for example 'rank_POWERBALL_hit_rates_csv_columns.txt'."""
    return f'rank_{game_id}_hit_rates_csv_columns.txt'


def columns() -> list:
    """Every column of the hit-rate CSV and of the workbook's Hit rates sheet, in the file's order, each a
    ranking_reports.Column with its kind and its words. The header, the companion text and the sheet's Legends
    are all made from this list."""
    found = [
        ('game', WORDS, 'the game, POWERBALL or OZLOTTO; the same on every row'),
        ('draw', COUNT, 'the draw the report runs to, by the game\'s own draw number; the same on every row'),
        ('tree_role', WORDS, 'the tree that made the report: DEV, QA or PROD'),
        ('line', WORDS, 'the method and variant whose ticket this is'),
        ('readout', WORDS, 'TOP or WORST: the ticket of the method\'s best or worst numbers'),
        ('scored', COUNT, 'n: the track\'s scored draws up to the report\'s draw'),
        ('grid_tag', WORDS, '"grid as declared", or "selection unverified" when an expected target has no score; '
                            'the figures are shown either way'),
        ('low_n', WORDS, 'yes for fewer than 30 scored draws'),
        ('event', WORDS, 'the kind of success: MR16.ANYDIV (any prize), MR16.PDd or MR16.ODd (Division d exactly, '
                         'Powerball or Oz Lotto), MR16.M2, MR16.M3, MR16.M4 (at least 2, 3, 4 main hits at a draw), '
                         'MR16.PB (the Powerball picked)'),
        ('event_title', WORDS, 'the event in a few words'),
        ('same_test_as', WORDS, 'the measure of the track table whose tails these are: the same test, counted once '
                                'in the yardsticks. For MR16.M2 to M4 it is the event itself, a test of its own'),
        ('successes', COUNT, 'k: the track\'s scored draws with the event'),
        ('rate', RATE, 'k / n: the track\'s rate of the event a draw'),
        ('fair_rate', PROBABILITY, 'p: the exact chance of the event a draw under fair draws, the same for every '
                                   'ticket'),
        ('expected', FIGURE, 'n x p: luck\'s expectation of k'),
        ('interval_low', PROBABILITY, 'the lower end of the Clopper-Pearson 95 per cent interval for the rate: 0 '
                                      'for k = 0'),
        ('interval_high', PROBABILITY, 'its upper end: 1 for k = n. A constant-rate reference interval: its '
                                       'coverage holds only for independent draws with one common rate, and none is '
                                       'claimed for varying, selected or adaptive rates'),
        ('P_up', CHANCE, 'the chance under fair draws of at least k in n draws, k included; "-" where it is too '
                         'small for a number to hold, its logarithm beside it holding it'),
        ('log_P_up', LOG, 'the natural logarithm of P_up'),
        ('P_lo', CHANCE, 'the chance under fair draws of at most k in n draws, k included'),
        ('log_P_lo', LOG, 'the natural logarithm of P_lo'),
        ('excess_sigma', SIGMA, 'P_up as a one-sided normal sigma; nought where P_up is a half or more'),
        ('deficit_sigma', SIGMA, 'P_lo as a one-sided normal sigma; nought where P_lo is a half or more'),
        ('Z', SIGMA, 'the signed Z: the excess sigma less the deficit sigma. Exact (binomial)'),
        ('Z.rank', COUNT, 'the track\'s rank in the event\'s Z sort of the track table (the sort of same_test_as): '
                          'a competition rank, 1 the greatest; "-" for a track with no scored draw'),
        ('Z.tags', WORDS, 'that sort\'s tags for the track; "-" if none'),
        ('k_3', COUNT, 'the least k that reaches 3 sigma over n draws (P_up at most 0.0013499); "' + NOT_ATTAINABLE
                       + '" where even k = n does not'),
        ('needed_rate', RATE, 'k_3 / n: the observed rate a result must reach to be 3 sigma over this many draws. '
                              'Not the smallest true advantage the draws can detect'),
        ('needed_ratio', FIGURE, 'k_3 / (n x p): how many times luck\'s rate that is'),
        ('power_1.5x', PROBABILITY, 'the chance of reaching k_3 if the track\'s true rate were constantly 1.5 '
                                    'times the fair rate. A description of that one constant rate only'),
        ('power_2x', PROBABILITY, 'the same if the true rate were constantly 2 times the fair rate'),
        ('interval_low.rank', COUNT, 'the track\'s rank within the event by the interval\'s lower end, greatest '
                                     'first, then by Z: the rate the data most surely supports (R3\'s descriptive '
                                     'order). Shared by tracks whose lower end and Z are both equal')]
    return [Column(name, ranking_reports.CORE_GROUP, kind, words) for name, kind, words in found]


def values(table) -> tuple:
    """Every value of the hit-rate table of a draw, made once for the CSV and the workbook.

    Returns (header, rows): the column names and one row for each track and event, each value a whole number,
    a float, an exact fraction, words, or None where it is undefined. Refuses (ValueError) a row whose values do
    not match the columns.
    """
    laws, records = table.laws, table.records
    header = [column.name for column in columns()]
    rates = hit_rates(table)
    by_bound = bound_ranks(rates)
    by_sort = {}
    rows = []
    for rate in rates:
        item = table.measured[rate.row_index]
        row = item.row
        sort = f'{rate.event.measure}.Z'
        if sort not in by_sort:
            by_sort[sort] = {placing.row_index: placing for placing in table.placings[sort]}
        placing = by_sort[sort][rate.row_index]
        cells = [laws.game_id, table.draw, records.role, row.identity, row.readout, rate.draws, row.grid_tag,
                 'yes' if row.low_n else 'no', rate.event.identity, rate.event.title, rate.event.measure]
        if rate.successes is None:
            cells += [None] * 4 + [None] * 2 + [None] * 7 + [placing.rank, '; '.join(placing.tags) or '-'] + \
                [None] * 5 + [by_bound[(rate.event.identity, rate.row_index)]]
        else:
            tails = rate.tails
            up, up_log = ranking_reports.chance_and_log(tails.log_up_low, tails.kind, False)
            lo, lo_log = ranking_reports.chance_and_log(tails.log_lo_low, tails.kind, False)
            needed = [NOT_ATTAINABLE] * 5 if rate.needed is None else [rate.needed, rate.needed_rate,
                                                                       rate.needed_ratio, *rate.powers]
            cells += [rate.successes, rate.rate, rate.chance, rate.expected, *rate.interval, up, up_log, lo, lo_log,
                      tails.excess_sigma_bounds[0], tails.deficit_sigma_bounds[0], tails.signed_z_bounds[0],
                      placing.rank, '; '.join(placing.tags) or '-'] + needed + [
                by_bound[(rate.event.identity, rate.row_index)]]
        if len(cells) != len(header):           # the columns and the cells are made apart: they must agree
            raise ValueError(f'{laws.game_id} draw {table.draw}: a hit-rate row of {len(cells)} values under '
                             f'{len(header)} columns. The reporting part is at fault; report it.')
        rows.append(cells)
    return header, rows


def csv_report(table) -> str:
    """The hit-rate CSV of the table's draw: its column names, then one row for each track and event; no prose
    rows."""
    header, rows = values(table)
    out = io.StringIO()
    writer = csv.writer(out, lineterminator='\n')
    writer.writerow(header)
    writer.writerows([ranking_reports.csv_cell(value) for value in row] for row in rows)
    return out.getvalue()


def columns_text(laws) -> str:
    """The companion text of a game's hit-rate CSVs: what the table is, its events, and every column by its own
    name, in the file's order. One for the game."""
    wrapped = ranking_reports.wrapped
    lines = [f'THE COLUMNS OF THE HIT-RATE CSV - {laws.game_id}', '']
    lines += wrapped(f'This file explains every column of rankings/d<draw>/rank_{laws.game_id}_d<draw>_hit_rates.csv '
                     f'(MR16). Each of those files holds one row for each track (a method\'s TOP ticket, or its '
                     f'WORST) and each kind of success, as it stood at the draw the file runs to. A success is a '
                     f'yes-or-no event at a draw. The first line is the column names; there are no other lines of '
                     f'words.') + ['']
    lines += wrapped('How to read it: every figure is a description of history, looked back on. '
                     + ranking_reports.HEADLINE + ' The intervals are wide with a few hundred draws: seeing that '
                     'plainly keeps a striking count from being over-read. Never average sigmas, ranks or chances '
                     'across tracks or events.') + ['']
    lines += wrapped('Counted once: any prize is the track table\'s MR4.ANY, each division its MR4 event, and the '
                     'Powerball its MR7.PB: the same tests under other names, with the same tails. At least 2, 3 '
                     'and 4 main hits (MR16.M2, M3, M4) are tests of their own, and are also in the track table.')
    lines += ['', 'THE EVENTS']
    for event in events_of(laws):
        chance = measures.binomial_chance(laws, event.measure)
        lines += wrapped(f'{event.identity}: {event.title}; a fair chance of {float(chance):.6g} a draw; '
                         f'{"a test of its own" if event.new_test else "the same test as " + event.measure}.', '  ')
    lines += ['', 'EVERY COLUMN, by its own name, in the file\'s order']
    for column in columns():
        lines += wrapped(f'{column.name}: {column.words}.', '  ')
    lines += [''] + wrapped('Values: numbers in full precision; "-" for a value that is undefined (never nought), '
                            'as for a track with no scored draw; yes and no.')
    return '\n'.join(lines) + '\n'
