"""The ranking reports: the text reading view of one sort, and the CSV that holds everything, through one draw.

What this file is for
    A ranking report shows a game's tracks (each method's TOP and its WORST) as they stood at one draw, over
    their own scored draws, ordered by one criterion. Every text report has the same core columns, then the
    columns of the criterion it is ordered by, then one rank column for every sort that has a text file. At its
    top it says in plain words what it is, the game, the draw it runs to, the tree that made it, how many of
    its forecasts were made before their result was on file, the yardsticks and the standing words; underneath
    is the legend: every column, the criterion, a worked example from its first ranked line, what TOP and WORST
    mean, the game's divisions, every tag and what the report does not say. The CSV is rectangular: one row a
    track, every value of every measure, both tails with their logarithms, both sigmas, the signed Z and its
    bounds, a rank for every sort switched on or off, every tag; no prose rows. What each of its columns holds
    is said once for the game in a companion text file (csv_columns_text), made from the same definitions the CSV's
    header is made from, so that the two cannot drift apart (the reviewer's S3-C02). The values of each row are
    made once (table_values), as numbers and words; the CSV writes them as text and the workbook's Rankings sheet
    (reporting/workbook.py) writes the same values as cells, and its Legends sheet uses the same definitions.

    Nothing here computes a chance: the figures come from reporting/measures.py and reporting/fair_laws.py. The
    same records and settings give the same bytes. A tail below 1e-290 is shown as "<1e-290", the nominal limit;
    the sigma and Z beside it come from the conservative bound that is kept (the reviewer's recheck of S2), and
    the CSV holds that bound itself with its logarithm (the reviewer's S3-C01).

Which part of the design it carries out
    doc/Predictive_Randomness_Reporting_Design_And_Specification_Amendment_A1_v0_5.md (RAT-74) A1 (draw numbers
    only; descriptive words), A3 (tags), A6 (ranks), A7 (the yardsticks), A8.1 to A8.4 (the files, the reading
    view, the CSV, the introduction and the legend); the code plan v0.2 section 5; the reviewer's S3-C01 and
    S3-C02 of its reading of slice S3.

Which of the project's own modules it uses
    reporting.fair_laws    the game's laws, the kinds of figure, the reporting limit
    reporting.measures     the registry, each track's figures, the ranks, the yardsticks
    reporting.printouts    fixed (exact decimals), preamble (the lines every report begins with), as_table,
                           foreign_lists (the stored lists a report leaves out)
    reporting.track_table  the tags' words, the readouts

What uses it
    reporting/report_job.py, reporting/workbook.py, and the tests.
"""
from __future__ import annotations

import csv
import io
import math
import sys
import textwrap
from dataclasses import dataclass
from fractions import Fraction

from reporting import fair_laws, measures, track_table
from reporting.fair_laws import BOUND, BRACKET, EXACT
from reporting.printouts import as_table, fixed, foreign_lists, preamble

# Where a draw's ranking reports are, from the game's reports folder.
RANKINGS_FOLDER = 'rankings'
# The words every ranking report stands on (A1.2; A7).
HEADLINE = 'A descriptive order. It selects nothing.'
STANDING_WORDS = ('These are reference lines for a list fixed in advance and looked at once. This is a look back '
                  'over history, repeated at every draw, so they are not error bounds and nothing here is a finding.')
# What every legend says of the two readouts, and what no report says: in the text reports and the workbook.
TOP_AND_WORST_WORDS = (
    'TOP and WORST: a method ranks every number; TOP is its best seven, WORST its worst seven, from one ranking. A '
    'high place for TOP means its favoured numbers were drawn more than luck would usually allow; a high place for '
    'WORST means its least favoured numbers were. The foot of a list is the other end of the same order. TOP and '
    'WORST of one method depend on each other, and methods and criteria overlap: a track high on one list alone may '
    'be luck, or a pattern only that measure sees.')
NOT_SAID_WORDS = (
    'What this report does not say: that any method forecasts draws, that a place will repeat, or that any figure '
    'is more than a description of history. The methods and their design were chosen with the history in view, so '
    'every table is exploratory whatever its tag. Never average sigmas, ranks or chances across tracks or lists.')
# How a tail below the reporting limit is shown: its nominal limit (the kept bound is a little above it).
BELOW_LIMIT = '<1e-290'
# A rank whose order with another track is not resolved carries this mark in the rank columns.
UNRESOLVED_MARK = '*'
# The smallest chance a chance column holds as a number: the smallest normal 64-bit float (about 2.2e-308). Below
# it a float loses digits and then becomes nought, and Excel holds no number at all; the logarithm column still
# holds the chance. It is the number format's own limit, not a threshold of the science (the reviewer, H-2 v17).
SMALLEST_CHANCE_SHOWN = sys.float_info.min
# How wide the legend's lines are.
LEGEND_WIDTH = 110
# Below this many, "1 track in N" is written out in full; above it, as a power of ten.
COUNT_IN_FULL_BELOW = 1e15


def draw_folder(draw: int) -> str:
    """The folder of a draw's ranking reports, from the reports folder, for example 'rankings/d01593'."""
    return f'{RANKINGS_FOLDER}/d{draw:05d}'


def text_name(game_id: str, draw: int, sort) -> str:
    """The text report of one sort, for example
    'rankings/d01593/rank_POWERBALL_d01593_MR7_MAIN_Z_main_hits_against_luck.txt' (A8.1)."""
    identity = sort.identity.replace('.', '_').replace('-', '_')
    return f'{draw_folder(draw)}/rank_{game_id}_d{draw:05d}_{identity}_{sort.file_title}.txt'


def csv_columns_name(game_id: str) -> str:
    """The companion of a game's CSVs that says what every column holds, from the reports folder: one file for
    the game, for example 'rank_POWERBALL_csv_columns.txt'."""
    return f'rank_{game_id}_csv_columns.txt'


def workbook_name(game_id: str, draw: int) -> str:
    """The workbook of a draw, for example 'rankings/d01593/rank_POWERBALL_d01593.xlsx' (A8.1)."""
    return f'{draw_folder(draw)}/rank_{game_id}_d{draw:05d}.xlsx'


def csv_name(game_id: str, draw: int) -> str:
    """The CSV of a draw, for example 'rankings/d01593/rank_POWERBALL_d01593.csv'."""
    return f'{draw_folder(draw)}/rank_{game_id}_d{draw:05d}.csv'


# ---------------------------------------------------------------- numbers as text

def number_text(value, places: int = 3) -> str:
    """A figure as text with a fixed number of places: an exact fraction rounded exactly, a float as Python
    rounds it, a whole number as it is, None as '-'. For example number_text(Fraction(56)) is '56.000'."""
    if value is None:
        return '-'
    if isinstance(value, bool):
        return 'yes' if value else 'no'
    if isinstance(value, int):
        return str(value)
    if isinstance(value, Fraction):
        return fixed(value, places)
    return f'{value:.{places}f}'


def signed_text(value, places: int = 3) -> str:
    """number_text with a sign, for example '+7.000' or '-0.125'; '-' for None."""
    if value is None:
        return '-'
    text = number_text(value, places)
    return text if text.startswith('-') else '+' + text


def chance_text(log_value: float) -> str:
    """A chance from its natural logarithm, for example '0.0360', '2.41e-06', '1' and '0' for log -inf."""
    if log_value == -math.inf:
        return '0'
    if log_value >= 0.0:
        return '1'
    if log_value > math.log(1e-4):
        return f'{math.exp(log_value):.4f}'
    exponent = log_value / math.log(10.0)
    power = math.floor(exponent)
    mantissa = round(10.0 ** (exponent - power), 2)
    if mantissa >= 10.0:
        mantissa, power = mantissa / 10.0, power + 1
    return f'{mantissa:.2f}e{power:+03d}'.replace('e+', 'e')


def tail_text(log_low: float, log_high: float, kind: str) -> str:
    """One tail as a report shows it: one figure if exact, both bounds if a bracket ('0.0123 to 0.0131'), and
    the nominal limit '<1e-290' if the tail is known only to lie below it."""
    if kind == BOUND and log_low == -math.inf and log_high <= fair_laws.LOG_REPORTING_BOUND:
        return BELOW_LIMIT
    low, high = chance_text(log_low), chance_text(log_high)
    return low if low == high else f'{low} to {high}'


def z_text(low: float, high: float) -> str:
    """A signed Z, or its bounds where they differ at two places: '+1.80', '+1.79 to +1.81', '>= +36.40'."""
    def one(value: float) -> str:
        return 'inf' if value == math.inf else '-inf' if value == -math.inf else f'{value:+.2f}'
    if one(low) == one(high):
        return one(low)
    if high == math.inf:
        return f'>= {one(low)}'
    if low == -math.inf:
        return f'<= {one(high)}'
    return f'{one(low)} to {one(high)}'


def divisions_text(wins) -> str:
    """Prize wins by division as '7x1 8x4 9x9'; '-' for none."""
    return ' '.join(f'{number}x{count}' for number, count in enumerate(wins, start=1) if count) or '-'


# ---------------------------------------------------------------- one game at one draw

@dataclass(frozen=True)
class Table:
    """Everything a draw's reports need: the game's laws, the records (for the preamble), the draw, every
    track's figures in method order with TOP before WORST, every sort's placings, and the counts.

    measured: the Measured of each row.  placings: {sort identity: [Placing, ...]} for every sort.
    tests_in_scope: measures.tests_in_scope for the table.
    """
    laws: object
    records: object
    draw: int
    measured: list
    placings: dict
    tests_in_scope: int

    @property
    def tracks_with_scores(self) -> int:
        """How many tracks have at least one scored draw: the tracks a tested sort can rank."""
        return sum(1 for item in self.measured if item.row.scored_count > 0)

    @property
    def forecasts_before_and_after(self) -> tuple:
        """(scored forecasts made before their result was on file, after), over the table's methods: each
        method's count once, since a method's TOP and WORST are one forecast."""
        rows = [item.row for item in self.measured if item.row.readout == track_table.TOP]
        return sum(row.made_before_count for row in rows), sum(row.made_after_count for row in rows)


def make_table(laws, records, draw: int, rows: list, answers: dict) -> Table:
    """The Table of one draw, from its track rows and the laws' answers to them (fair_laws.answer)."""
    measured = measures.measure_rows(laws, rows, answers)
    return Table(laws=laws, records=records, draw=draw, measured=measured,
                 placings=measures.rank_all(laws, measured), tests_in_scope=measures.tests_in_scope(laws, rows))


def luck_of_main(table: Table, row) -> Fraction:
    """Fair draws' expectation of a track's main hits: n x 7 x 7 / N."""
    return row.scored_count * table.laws.main_mean


def core_cells(table: Table, row) -> list:
    """The core columns of one track (A8.2), after its place: the line and readout; scored, first, last and
    missing; the main barrel; the Powerball barrel (Powerball only); prizes; the last ten; before and after;
    OV-1 from; the tags."""
    laws, draws = table.laws, row.scored_count
    main_luck = luck_of_main(table, row) if draws else None
    cells = [row.identity, row.readout, draws, row.first_scored_draw or '-', row.last_scored_draw or '-',
             row.missing_count, row.main_hits if draws else '-', number_text(main_luck),
             number_text(Fraction(row.main_hits, draws) if draws else None),
             signed_text((row.main_hits - main_luck) / draws if draws else None)]
    if laws.powerball is not None:
        pb_luck = draws * laws.powerball if draws else None
        cells += [row.powerball_hits if draws else '-', number_text(pb_luck),
                  number_text(Fraction(row.powerball_hits, draws) if draws else None),
                  signed_text((row.powerball_hits - pb_luck) / draws if draws else None)]
    prize_luck = draws * (1 - laws.no_prize) if draws else None
    cells += [row.prizes if draws else '-', number_text(prize_luck), divisions_text(row.division_wins),
              ''.join(str(hits) for hits in row.last_main_hits) or '-', row.made_before_count,
              row.made_after_count, row.prevailing_from_draw if row.prevailing_from_draw is not None else '-',
              '; '.join(row.tags)]
    return cells


def core_headings(laws) -> list:
    """The short headings of the core columns, after '#'."""
    headings = ['line', 'readout', 'scored', 'first', 'last', 'missing', 'main hits', 'main luck', 'main/draw',
                'main excess/draw']
    if laws.powerball is not None:
        headings += ['PB hits', 'PB luck', 'PB/draw', 'PB excess/draw']
    return headings + ['prizes', 'prize luck', 'divisions', 'last ten', 'before', 'after', 'OV-1 from', 'tags']


def criterion_headings(sort) -> list:
    """The short headings of the columns of the criterion a report is ordered by."""
    if sort.measure == 'MR0':
        return ['best division', 'side reference P', 'MR1 bits/draw', 'order']
    if sort.measure == 'MR1-T':
        return ['MR1-T', 'order']
    if sort.measure == 'MR1':
        return ['bits', 'bits/draw', 'luck bits/draw', 'P_up', 'P_lo', 'Z', 'order']
    if sort.measure == 'MR17.EQ':
        return ['E', 'main part', 'PB part', 'P_up', 'P_lo', 'Z', 'order']
    return ['observed', 'luck', 'above luck', 'above/draw', 'P_up', 'P_lo', 'Z', 'order']


def criterion_cells(sort, item, placing) -> list:
    """The criterion's own columns of one track: its figures, both tails and Z, or its own arithmetic for a
    description; then the place's tags (order not resolved; provisional key)."""
    order = '; '.join(placing.tags)
    values, figures = item.values, item.figures
    if sort.measure == 'MR0':
        side = values.get('MR0.side_reference')
        return [values.get('MR0.best_division') or '-',
                tail_text(side.log_up_low, side.log_up_high, side.kind) if side is not None else '-',
                number_text(values.get('MR1.bits_a_draw'), 4), order]
    if sort.measure == 'MR1-T':
        return [number_text(values.get('MR1-T'), 6), order]
    figure = figures.get(sort.measure)
    if figure is None:
        blanks = len(criterion_headings(sort)) - 1
        return ['-'] * blanks + [order]
    tails = figure.tails
    p_up = tail_text(tails.log_up_low, tails.log_up_high, tails.kind)
    p_lo = tail_text(tails.log_lo_low, tails.log_lo_high, tails.kind)
    z = z_text(*tails.signed_z_bounds)
    if sort.measure == 'MR1':
        return [number_text(values['MR1.bits'], 3), number_text(values['MR1.bits_a_draw'], 4),
                number_text(values['MR1.expected_bits_a_draw'], 4), p_up, p_lo, z, order]
    if sort.measure == 'MR17.EQ':
        return [signed_text(figure.observed, 4), signed_text(values['MR17.EQ.main_part'], 4),
                signed_text(values['MR17.EQ.powerball_part'], 4), p_up, p_lo, z, order]
    draws = item.row.scored_count
    return [figure.observed, number_text(figure.expected), signed_text(figure.excess),
            signed_text(figure.excess / draws, 4), p_up, p_lo, z, order]


def rank_text(placing) -> str:
    """A track's rank in a rank column: its number, '-' if unranked, with UNRESOLVED_MARK where its order with
    another track is not resolved."""
    text = str(placing.rank) if placing.rank is not None else '-'
    return text + (UNRESOLVED_MARK if measures.ORDER_NOT_RESOLVED in placing.tags else '')


def wrapped(text: str, indent: str = '') -> list:
    """A paragraph as lines of at most LEGEND_WIDTH characters."""
    return textwrap.wrap(text, LEGEND_WIDTH, initial_indent=indent, subsequent_indent=indent or '  ')


# ---------------------------------------------------------------- the introduction, yardsticks and legend

def ranked_count(placings) -> int:
    """How many tracks a sort ranks."""
    return sum(1 for placing in placings if placing.rank is not None)


def yardstick_lines(table: Table, sort, ranked: int) -> list:
    """The yardsticks of a report (A7), each with its scope, from what is actually in scope."""
    lines = []
    if sort.kind != measures.BY_Z:
        lines += wrapped('This list is a description, not an additional test. The reference lines below are those '
                         'of the Z sorts of this game, given so that its Z columns can be read; '
                         + ('MR1-T has no p-value.' if sort.measure == 'MR1-T' else
                            'MR0\'s side reference is not the p-value of its order.' if sort.measure == 'MR0'
                            else 'its own figure has no reference line.'))
    if not ranked:
        return lines + ['Yardsticks: no track is ranked, so no reference line is stated.']
    lines_of = measures.yardsticks(ranked, table.tests_in_scope)
    lines.append(f'Yardsticks (reference lines for the signed Z; tracks ranked in this list: {ranked}):')
    lines += wrapped(f'Illustrative: for {ranked} ideal independent one-sided tests the first is typically near '
                     f'{lines_of["illustrative"]:+.2f}. It is not an estimate for these tracks, which depend on '
                     f'each other.', '  ')
    lines += wrapped(f'Conditional reference for this list: 0.05 shared over its {ranked} tracks at one end is '
                     f'{lines_of["list_one_end"]:+.2f}; over both ends ({2 * ranked}) '
                     f'{lines_of["list_both_ends"]:+.2f}.', '  ')
    if lines_of['game_both_ends'] is not None:
        tests = measures.distinct_tests(table.laws)
        lines += wrapped(f'Conditional reference for the game: 0.05 shared over every distinct test of every measure '
                         f'computed for {table.laws.game_id}, its report switched on or off ({tests} a track, '
                         f'{table.tracks_with_scores} tracks with scores: {table.tests_in_scope} tests), at both '
                         f'ends: {lines_of["game_both_ends"]:+.2f}.', '  ')
    lines += wrapped(STANDING_WORDS, '  ')
    return lines


def introduction(table: Table, sort, shown: int, ranked: int) -> list:
    """The lines at the top of a text report (A8.4)."""
    game_id, draw = table.laws.game_id, table.draw
    before, after = table.forecasts_before_and_after
    lines = preamble(table.records, f'RANKING - {game_id} - through draw {draw} - {sort.identity}: {sort.title}',
                     draw, len({item.row.identity for item in table.measured}))
    lines.append(HEADLINE)
    lines += wrapped(f'Each method\'s TOP and WORST tracks, as they stood at draw {draw}, each over its own scored '
                     f'draws up to that draw, ordered by {sort.title} ({sort.identity}). Every forecast used earlier '
                     f'draws only. This is a look back over history: of the scored forecasts in these columns, '
                     f'{before} were made before their result was on file and {after} after.')
    lines.append(f'Tracks shown: {shown}; ranked: {ranked}; not ranked: {shown - ranked} (listed last).')
    return lines + yardstick_lines(table, sort, ranked)


def spread_of(laws, measure: str, draws: int):
    """Luck's spread (standard deviation) of a measure's total over n draws, for the approximate intuition of
    the worked example; None where it is not given."""
    if measure == 'MR7.MAIN':
        return math.sqrt(draws * float(laws.main_variance))
    if measure == 'MR7.PB':
        return math.sqrt(draws * float(laws.powerball_variance))
    if measure == 'MR17.SUM':
        return math.sqrt(draws * float(laws.main_variance + laws.powerball_variance))
    if measure == 'MR17.EQ':
        return math.sqrt(2.0)
    if measure == 'MR1':
        mean = sum(float(c) * w for c, w in zip(laws.division_chances, laws.division_bits))
        square = sum(float(c) * w * w for c, w in zip(laws.division_chances, laws.division_bits))
        return math.sqrt(draws * (square - mean * mean))
    numbers = next((m.division_numbers for m in measures.division_events(laws) if m.identity == measure), None)
    if numbers is None:
        return None
    chance = float(laws.division_set_chance(numbers))
    return math.sqrt(draws * chance * (1.0 - chance))


def one_in(log_value: float) -> str:
    """How rare a tail is, as '1 track in N', from the tail's natural logarithm: N written out below a thousand
    million million ('1 track in 28'; '1 track in 134,490,400'), and as a power of ten above it ('1 track in
    3.16e45'), worked from the logarithm so that a tail too small for a float is still a figure. A tail of 1 or
    more is '1 track in 1'."""
    if log_value >= 0.0:
        return '1 track in 1'
    exponent = -log_value / math.log(10.0)
    if exponent < math.log10(COUNT_IN_FULL_BELOW):
        return f'1 track in {math.exp(-log_value):,.0f}'
    power = math.floor(exponent)
    mantissa = round(10.0 ** (exponent - power), 2)
    if mantissa >= 10.0:
        mantissa, power = mantissa / 10.0, power + 1
    return f'1 track in {mantissa:.2f}e{power}'


def worked_example(table: Table, sort, placings) -> list:
    """A worked example from the first ranked line of a report, with its actual reference (A8.4); 'No track has
    an applicable value' when none is ranked."""
    first = next((placing for placing in placings if placing.rank is not None), None)
    if first is None:
        return ['Worked example: no track has an applicable value.']
    item = table.measured[first.row_index]
    row, values, draws = item.row, item.values, item.row.scored_count
    who = f'{row.identity} {row.readout}, the first ranked line, over {draws} scored draws'
    if sort.measure == 'MR0':
        best = values.get('MR0.best_division')
        side = values.get('MR0.side_reference')
        text = (f'{who}: divisions {divisions_text(row.division_wins)}. The list is ordered by Division 1 wins, then '
                f'Division 2 wins, and so on, then by MR1 bits a draw ({number_text(values["MR1.bits_a_draw"], 4)}).')
        if best is not None and side is not None:
            text += (f' Side reference: by luck, the chance of at least one Division {best} or better in {draws} '
                     f'draws is {tail_text(side.log_up_low, side.log_up_high, side.kind)}; it is not the p-value of '
                     f'the order.')
        return wrapped('Worked example: ' + text)
    if sort.measure == 'MR1-T':
        wins = row.division_wins
        return wrapped(f'Worked example: {who}: (0.90 x {wins[0]} + 0.07 x {wins[1]} + 0.03 x {wins[2]}) / {draws} '
                       f'= {number_text(values["MR1-T"], 6)}. A declared preference: it has no chance and no Z.')
    figure = item.figures[sort.measure]
    tails = figure.tails
    if sort.kind == measures.BY_RATE:
        return wrapped(f'Worked example: {who}: ({figure.observed} - {number_text(figure.expected)}) / {draws} = '
                       f'{signed_text(figure.excess / draws, 4)} a draw above luck.')
    if sort.kind == measures.BY_TOTAL and sort.measure == 'MR17.EQ':
        return wrapped(f'Worked example: {who}: E = main part + PB part = '
                       f'{signed_text(values["MR17.EQ.main_part"], 4)} + '
                       f'{signed_text(values["MR17.EQ.powerball_part"], 4)} = {signed_text(figure.observed, 4)}. '
                       f'E itself is not Z.')
    if sort.kind == measures.BY_TOTAL:
        return wrapped(f'Worked example: {who}: {figure.observed} - {number_text(figure.expected)} = '
                       f'{signed_text(figure.excess)} in total above luck.')
    if sort.kind == measures.BY_VALUE:
        return wrapped(f'Worked example: {who}: {number_text(values["MR1.bits"], 3)} bits of surprise in total, '
                       f'over {draws} draws: {number_text(values["MR1.bits_a_draw"], 4)} bits a draw, against '
                       f'luck\'s {number_text(values["MR1.expected_bits_a_draw"], 4)} a draw.')
    low, high = tails.signed_z_bounds
    if high > 0.0:
        side, log_low, log_high, words = 'P_up', tails.log_up_low, tails.log_up_high, 'at least this well'
    elif low < 0.0:
        side, log_low, log_high, words = 'P_lo', tails.log_lo_low, tails.log_lo_high, 'at most this well'
    else:
        return wrapped(f'Worked example: {who}: neither tail is below a half, so its signed Z is 0.')
    reference = {EXACT: 'exact', BRACKET: 'a bracket of two exact bounds', BOUND: 'a bound'}[tails.kind]
    if tails.kind == EXACT:
        luck = f'by luck about {one_in(log_low)} would do {words} ({side} = {chance_text(log_low)})'
    elif log_low == -math.inf:              # known only to lie below the limit: no "between" can be stated
        luck = (f'by luck fewer than {one_in(fair_laws.LOG_REPORTING_LIMIT)} would do {words} ({side} '
                f'{tail_text(log_low, log_high, tails.kind)}: below what ordinary arithmetic holds reliably)')
    else:
        luck = (f'by luck between {one_in(log_high)} and {one_in(log_low)} would do {words} ({side} '
                f'{tail_text(log_low, log_high, tails.kind)})')
    text = f'Worked example: {who}: {luck}; that is Z = {z_text(low, high)} (its reference is {reference}).'
    spread = spread_of(table.laws, sort.measure, draws)
    if spread:
        excess = float(figure.excess) if sort.measure != 'MR1' else values['MR1.bits'] - draws * values[
            'MR1.expected_bits_a_draw']
        text += (f' As intuition only, and approximate: luck\'s spread here is about {spread:.3f}, and the track is '
                 f'{excess / spread:+.2f} spreads from luck\'s expectation; the exact tail above is the reference.')
    return wrapped(text)


def column_legend(laws, sort) -> list:
    """The legend of every column a text report prints, one by one."""
    entries = [('#', 'the place in this list (a competition rank: 1, 1, 3; "-" for a track the sort does not rank)'),
               ('line, readout', 'the method and variant; TOP or WORST'),
               ('scored, first, last', 'n, the track\'s scored draws up to this draw; its first and last scored draw'),
               ('missing', 'expected targets without a score (the reasons are in the tags)'),
               ('main hits, main luck', 'main-barrel numbers drawn, in total; fair draws\' expectation of that '
                                        'total (7 x 7 / N a draw)'),
               ('main/draw, main excess/draw', 'main hits a draw; above luck a draw')]
    if laws.powerball is not None:
        entries.append(('PB hits, PB luck, PB/draw, PB excess/draw', 'the same for the Powerball barrel (one '
                                                                     'number in 20 a draw)'))
    entries += [('prizes, prize luck', 'draws with a prize of any division; fair draws\' expectation of that'),
                ('divisions', 'wins by division: "7x1 8x4 9x9" is one win of Division 7, four of Division 8 and nine '
                              'of Division 9'),
                ('last ten', 'main-barrel hits at the latest ten scored draws, oldest first'),
                ('before, after', 'scored forecasts made before and after their result was on file'),
                ('OV-1 from', 'the first draw of the method in the prevailing OV-1 series'),
                ('tags', 'see the tags below')]
    for heading in criterion_headings(sort):
        entries.append((heading, CRITERION_WORDS.get(heading, '')))
    entries.append(('rank columns', f'the track\'s rank in each sort with a text file, headed by the sort; '
                                    f'"{UNRESOLVED_MARK}" marks an order not resolved'))
    lines = ['Columns:']
    for heading, words in entries:
        lines += wrapped(f'{heading}: {words}', '  ')
    return lines


# What each criterion column means, for the legend.
CRITERION_WORDS = {
    'observed': 'the measure\'s total over the track\'s scored draws',
    'luck': 'fair draws\' expectation of that total over the same number of draws',
    'above luck': 'observed less luck',
    'above/draw': 'observed less luck, a draw',
    'P_up': 'the chance under fair draws of at least the observed total (inclusive)',
    'P_lo': 'the chance under fair draws of at most the observed total (inclusive)',
    'Z': 'the signed Z: the excess sigma of P_up less the deficit sigma of P_lo; a sigma is nought where its tail '
         'is a half or more. Bounds are shown where the figure is a bracket or a bound',
    'order': '"order not resolved" where this track\'s bracket overlaps another\'s; "provisional key" where its '
             'place comes from one finite end of a bracket',
    'bits': 'the total bits of surprise of the prizes won',
    'bits/draw': 'those bits a draw',
    'luck bits/draw': 'fair draws\' expectation of bits a draw',
    'E': 'MR17.EQ\'s score: the main part plus the PB part',
    'main part': '(main hits - 1.4 n) / sqrt(n x 392/425)',
    'PB part': '(PB hits - n/20) / sqrt(n x 0.0475)',
    'best division': 'the best division the track has won, or "-"',
    'side reference P': 'by luck, the chance of at least one win of that division or better in n draws; a side '
                        'reference only',
    'MR1 bits/draw': 'MR1 bits a draw, the second key of the order',
    'MR1-T': '(0.90 x Division 1 wins + 0.07 x Division 2 wins + 0.03 x Division 3 wins) a draw'}


def legend(table: Table, sort, placings) -> list:
    """The legend under a text report's table (A8.4)."""
    laws = table.laws
    measure = next(m for m in measures.measures_of(laws) if m.identity == sort.measure)
    lines = ['', 'LEGEND', '']
    lines += column_legend(laws, sort)
    lines += ['', f'The criterion: {sort.identity}, {sort.title}.']
    lines += wrapped(f'{measure.identity} ({measure.title}): {measure.meaning}', '  ')
    if measure.aliases:
        lines += wrapped(f'The same event is also named {", ".join(measure.aliases)}: one test, one set of figures.',
                         '  ')
    if sort.kind == measures.BY_Z:
        lines += wrapped('Its Z: positive where the track did better than luck would usually allow, negative where '
                         'worse; greatest first. Ties on Z are ordered by the total above luck; a rank is shared '
                         'only by a true tie.', '  ')
    lines += [''] + worked_example(table, sort, placings)
    lines += [''] + wrapped(TOP_AND_WORST_WORDS)
    lines += [''] + division_lines(laws)
    lines += [''] + tag_lines()
    lines += [''] + wrapped(NOT_SAID_WORDS)
    return lines


def odds_text(odds: Fraction) -> str:
    """Odds as text with thousands marked: whole odds exactly, others to two places, for example '134,490,400'
    and '43.98'."""
    if odds.denominator == 1:
        return f'{odds.numerator:,}'
    whole, places = fixed(odds, 2).split('.')
    return f'{int(whole):,}.{places}'


def division_lines(laws) -> list:
    """The game's divisions with their chances a draw, for the legend."""
    lines = [f'The divisions of {laws.game_id}, with their chance a draw under fair draws:']
    parts = [f'Division {number}: 1 in {odds_text(1 / chance)}'
             for number, chance in enumerate(laws.division_chances, start=1)]
    parts.append(f'any prize: 1 in {odds_text(1 / (1 - laws.no_prize))}')
    return lines + wrapped('; '.join(parts) + '.', '  ')


def tag_lines() -> list:
    """Every tag a report can show, for a text report's legend."""
    lines = ['Tags:']
    for words in tag_words():
        lines += wrapped(words, '  ')
    return lines


def tag_words() -> tuple:
    """What every tag a report can show means, one sentence group a tag: for the text legends and the workbook."""
    return (f'{track_table.GRID_AS_DECLARED}: every expected target from the method\'s declaration to this '
                  f'draw has a score.',
                  f'{track_table.SELECTION_UNVERIFIED}: some expected target has no score, with the reason and how '
                  f'many: no forecast, too little history inside the declared grid, a forecast not scored, no line, '
                  f'or retired. The figures are shown either way.',
                  f'{track_table.LOW_N_TAG}: fewer than {track_table.LOW_N_BELOW} scored draws.',
                  'RETIRED from draw n: the method is retired from that draw, with its reason.',
                  f'{measures.ORDER_NOT_RESOLVED}: the track\'s figure is a bracket that overlaps another track\'s; '
                  f'their order is not resolved.',
                  f'{measures.PROVISIONAL_KEY}: the track is placed by one finite end of its bracket.',
                  f'A tail shown as "{BELOW_LIMIT}" lies below what ordinary arithmetic holds reliably. The '
                  f'figure kept for it is an upper bound of the tail, so its sigma is a lower bound. Where that tail '
                  f'is P_up, the signed Z is shown as ">= +x": at least that. Where it is P_lo, the signed Z is shown '
                  f'as "<= -x": at most that.',
                  'A value that is undefined is shown as "-", never as nought.')


# ---------------------------------------------------------------- the files

def text_report(table: Table, sort, text_sorts) -> str:
    """The text report of one sort through the table's draw.

    sort: the Sort it is ordered by.  text_sorts: the sorts with a text file, each a rank column.
    Returns the text (lines ending LF; the writer makes them CRLF).
    """
    placings = table.placings[sort.identity]
    by_row = {identity: {p.row_index: p for p in table.placings[identity]} for identity in
              [s.identity for s in text_sorts]}
    headings = ['#'] + core_headings(table.laws) + criterion_headings(sort) + [s.identity for s in text_sorts]
    rows = []
    for placing in placings:
        item = table.measured[placing.row_index]
        rows.append([placing.rank if placing.rank is not None else '-'] + core_cells(table, item.row)
                    + criterion_cells(sort, item, placing)
                    + [rank_text(by_row[s.identity][placing.row_index]) for s in text_sorts])
    lines = introduction(table, sort, len(placings), ranked_count(placings))
    return '\n'.join(lines + [''] + as_table(headings, rows) + legend(table, sort, placings)) + '\n'


# What each of a tested measure's columns holds, as (the column's last part, words): <measure>.<part>.
TAIL_PARTS = (
    ('observed', 'what was observed: the measure\'s total over the track\'s scored draws (for MR1 the total bits of '
                 'surprise; for MR17.EQ the score E)'),
    ('expected', 'fair draws\' expectation of that total over the same number of draws (nought for E)'),
    ('kind', 'how the two tails are known: "exact" (one figure each); "bracket" (MR1: a lower and an upper bound '
             'that enclose the true tail); "bound" (a tail known only to lie below the reporting limit)'),
    ('P_up_low', 'P_up is the chance under fair draws of at least the observed total, the observed included. This '
                 'is its lower bound: equal to P_up_high when exact; "-" when only an upper bound is known. In '
                 'each of the four chance columns "-" is also written where the chance is positive but smaller '
                 'than an ordinary number or an Excel cell can hold (about 2.2e-308): the chance is not nought, '
                 'and the logarithm column beside it holds it'),
    ('P_up_high', 'the upper bound of P_up. For kind "bound" it is the bound actually kept: 1e-290 and one part in '
                  'a million more, which allows for rounding; the text reports show it as "<1e-290"'),
    ('log_P_up_low', 'the natural logarithm of P_up_low; it holds tails too small for an ordinary number'),
    ('log_P_up_high', 'the natural logarithm of P_up_high'),
    ('P_lo_low', 'P_lo is the chance under fair draws of at most the observed total, the observed included. This is '
                 'its lower bound, as for P_up_low'),
    ('P_lo_high', 'the upper bound of P_lo, as for P_up_high'),
    ('log_P_lo_low', 'the natural logarithm of P_lo_low'),
    ('log_P_lo_high', 'the natural logarithm of P_lo_high'),
    ('excess_sigma_low', 'the excess sigma is P_up as a one-sided normal sigma, and nought where P_up is a half or '
                         'more. This is its lower bound (from P_up_high)'),
    ('excess_sigma_high', 'the upper bound of the excess sigma (from P_up_low); "inf" where P_up has no lower bound'),
    ('deficit_sigma_low', 'the deficit sigma is P_lo as a one-sided normal sigma, and nought where P_lo is a half '
                          'or more. This is its lower bound (from P_lo_high)'),
    ('deficit_sigma_high', 'the upper bound of the deficit sigma (from P_lo_low); "inf" where P_lo has no lower '
                           'bound'),
    ('Z_low', 'the signed Z is the excess sigma less the deficit sigma: positive where the track did better than '
              'luck would usually allow, negative where worse. This is its lower bound; "-inf" where an extreme '
              'deficit leaves it unbounded below'),
    ('Z_high', 'the upper bound of the signed Z; equal to Z_low when exact; "inf" where an extreme excess leaves it '
               'unbounded above'))
# What each of a sort's columns holds: <sort>.<part>.
RANK_PARTS = (
    ('rank', 'the track\'s competition rank in that sort (1, 1, 3; 1 is the greatest); "-" where the sort is '
             'undefined for the track or its order could not be given. Every sort is ranked, whether or not it has '
             'a text file'),
    ('tags', '"order not resolved" where the track\'s bracket overlaps another track\'s, so that their order is not '
             'known; "provisional key" where it is placed by one finite end of its bracket; "-" otherwise'))


def fixed_columns(laws) -> list:
    """The CSV's columns before the measures' and the sorts' own, in the file's order, each with what it holds:
    [(name, words), ...]; for example ('scored', 'n: how many draws ...'). The header and the companion text are
    both made from this list."""
    powerball = laws.powerball is not None
    columns = [
        ('game', 'the game, POWERBALL or OZLOTTO; the same on every row'),
        ('draw', 'the draw the report runs to, by the game\'s own draw number; the same on every row. Every track '
                 'is shown as it stood at that draw'),
        ('tree_role', 'the tree that made the report: DEV, QA or PROD'),
        ('tree_root', 'that tree\'s folder'),
        ('foreign_lists_ignored', 'stored results that are left out of this report: those of a method that is not '
                                  'installed in this tree, and those of an installed method whose lists are held, '
                                  'each with which it is; "none" if there are none; the same on every row'),
        ('results_not_current_from', 'the draw from which the accepted results are marked not current, with the '
                                     'reason (no report is made for that draw or a later one); "-" if none is'),
        ('tracks', 'how many tracks the file holds: its rows. A track is one method\'s TOP ticket or its WORST'),
        ('tracks_with_scores', 'how many of them have at least one scored draw'),
        ('tests_a_track', 'how many distinct tests against luck one track has in this game (identical events once; '
                          'several sorts of one measure once)'),
        ('tests_in_scope', 'tests_a_track times tracks_with_scores: every test this file holds'),
        ('yardstick_illustrative', 'a reference line for Z: the typical greatest Z of as many ideal independent '
                                   'one-sided tests as there are tracks with scores. Not an estimate for these '
                                   'tracks, which depend on each other'),
        ('yardstick_list_one_end', 'a reference line for Z: 0.05 shared over the tracks with scores, at one end of '
                                   'one list'),
        ('yardstick_list_both_ends', 'the same shared over both ends of one list'),
        ('yardstick_game_both_ends', 'the same shared over every test in scope, at both ends. The yardsticks are '
                                     'reference lines for a list looked at once; they are not error bounds'),
        ('line', 'the method and its variant, as family/variant'),
        ('readout', 'TOP (the method\'s best numbers) or WORST (its worst), from the one ranking it makes'),
        ('scored', 'n: how many draws the track has a score for, up to this draw. Every figure of the track is over '
                   'these draws'),
        ('first_scored', 'the first draw it has a score for; "-" if none'),
        ('last_scored', 'the last draw it has a score for; "-" if none'),
        ('expected_targets', 'how many draws its declaration says it should have forecast, up to this draw'),
        ('missing', 'how many of those have no score'),
        ('missing_reasons', 'why, each reason with its count; "-" if nothing is missing'),
        ('grid_tag', '"grid as declared" if nothing is missing; "selection unverified" if anything is. The figures '
                     'are given either way'),
        ('low_n', 'yes if the track has fewer than 30 scored draws'),
        ('retired_from', 'the draw the method is retired from, if that draw is this one or an earlier one; "-" '
                         'otherwise'),
        ('retired_reason', 'the reason given for the retirement; "-" otherwise'),
        ('main_hits', 'main-barrel numbers of the ticket that were drawn, in total'),
        ('main_luck', 'fair draws\' expectation of main_hits (7 x 7 / the barrel\'s size, a draw)'),
        ('main_a_draw', 'main_hits a draw'),
        ('main_excess_a_draw', 'main_hits less main_luck, a draw')]
    if powerball:
        columns += [('pb_hits', 'how often the ticket\'s Powerball was the one drawn'),
                    ('pb_luck', 'fair draws\' expectation of pb_hits (one in 20, a draw)'),
                    ('pb_a_draw', 'pb_hits a draw'),
                    ('pb_excess_a_draw', 'pb_hits less pb_luck, a draw')]
    columns += [('prizes', 'draws at which the ticket would have won a prize of any division'),
                ('prize_luck', 'fair draws\' expectation of prizes'),
                ('divisions', 'the wins by division in short: "7x1 8x4" is one win of Division 7 and four of '
                              'Division 8; "-" if none')]
    columns += [(f'MR0.W{number}', f'wins of exactly Division {number}')
                for number in range(1, len(laws.division_chances) + 1)]
    columns += [('last_ten', 'main-barrel hits at each of the latest ten scored draws, oldest first; "-" if none'),
                ('made_before', 'scored forecasts that were made before their result was on file'),
                ('made_after', 'scored forecasts that were made after it (a look back)'),
                ('ov1_from', 'the first draw from which the method is counted in the prevailing OV-1 series; "-" if '
                             'none'),
                ('tags', 'every tag of the track together: LOW_N; RETIRED from draw n, with its reason; the grid '
                         'tag, with its reasons'),
                ('MR0.best_division', 'the best division the track has won; "-" if none'),
                ('MR0.side_reference.P_up_low', 'a side reference only: by luck, the chance of at least one win of '
                                                'that division or better in n draws (lower bound). It is not the '
                                                'p-value of MR0\'s order'),
                ('MR0.side_reference.P_up_high', 'the upper bound of the same'),
                ('MR1.bits', 'the total bits of surprise of the prizes won'),
                ('MR1.bits_a_draw', 'those bits a draw'),
                ('MR1.expected_bits_a_draw', 'fair draws\' expectation of bits a draw'),
                ('MR1-T', '(0.90 x Division 1 wins + 0.07 x Division 2 wins + 0.03 x Division 3 wins) a draw: the '
                          'owner\'s declared preference; it has no chance and no Z')]
    if powerball:
        columns += [('MR17.EQ.main_part', 'the main barrel\'s part of E: (main hits - 1.4 n) / sqrt(n x 392/425)'),
                    ('MR17.EQ.powerball_part', 'the Powerball barrel\'s part of E: (pb hits - n/20) / sqrt(n x '
                                               '0.0475)')]
    return columns


def tail_columns(identity: str) -> list:
    """The CSV columns of one tested measure, for example 'MR7.MAIN.observed', ..., 'MR7.MAIN.Z_high'."""
    return [f'{identity}.{part}' for part, _ in TAIL_PARTS]


def csv_header(laws) -> list:
    """Every column name of a game's CSV, in order: the fixed columns, each tested measure's, each sort's."""
    header = [name for name, _ in fixed_columns(laws)]
    for measure in measures.measures_of(laws):
        if measure.tested:
            header += tail_columns(measure.identity)
    for sort in measures.sorts_of(laws):
        header += [f'{sort.identity}.{part}' for part, _ in RANK_PARTS]
    return header


def csv_columns_text(laws) -> str:
    """The companion of a game's ranking CSVs: what every column holds, in plain words. One text for the game,
    the same whatever draw a CSV runs to; made from the definitions the header is made from."""
    game_id = laws.game_id
    lines = [f'THE COLUMNS OF THE RANKING CSV - {game_id}', '']
    for paragraph in (
            f'This file explains every column of rankings/d<draw>/rank_{game_id}_d<draw>.csv. Each of those files '
            f'holds one row for each track (a method\'s TOP ticket, or its WORST), as it stood at the draw the file '
            f'runs to, with every figure the reporting part computes: nothing is left out because a report is '
            f'switched off. The first line of a CSV is the column names; there are no other lines of words.',
            'How values are written: numbers in full precision; "-" for a value that is undefined (never nought); '
            '"inf" and "-inf" for a bound that is unbounded; yes and no. Draws are named by the game\'s own draw '
            'numbers; no date is used anywhere.',
            f'How to read it: every figure is a description of history, looked back on. {HEADLINE} The methods and '
            f'their design were chosen with the history in view. Never average sigmas, ranks or chances across '
            f'tracks or lists.'):
        lines += wrapped(paragraph) + ['']
    lines.append('THE COLUMNS OF THE FILE AND OF EACH TRACK, in the file\'s order')
    for name, words in fixed_columns(laws):
        lines += wrapped(f'{name}: {words}.', '  ')
    lines += [''] + wrapped('EACH MEASURE THAT IS TESTED AGAINST LUCK has seventeen columns, named '
                            '<measure>.<part>, for example MR7.MAIN.Z_low. The parts:')
    for part, words in TAIL_PARTS:
        lines += wrapped(f'{part}: {words}.', '  ')
    lines += ['', 'THE MEASURES']
    for measure in measures.measures_of(laws):
        words = f'{measure.identity} ({measure.title}): {measure.meaning}'
        if measure.aliases:
            words += f' The same event is also named {", ".join(measure.aliases)}: one test, one set of columns.'
        if not measure.tested:
            words += ' It has no <measure>.<part> columns; its figures are among the columns above.'
        lines += wrapped(words, '  ')
    lines += [''] + wrapped('EACH SORT has two columns, named <sort>.<part>, for example MR7.MAIN.Z.rank. The '
                            'parts:')
    for part, words in RANK_PARTS:
        lines += wrapped(f'{part}: {words}.', '  ')
    lines += [''] + wrapped('THE SORTS (each is one ordering of the table; several sorts of one measure are one '
                            'test)')
    for sort in measures.sorts_of(laws):
        lines += wrapped(f'{sort.identity}: {sort.title}.', '  ')
    return '\n'.join(lines) + '\n'


def csv_cell(value) -> str:
    """One value of a row as the CSV holds it: words as they are; a whole number as it is; a float as its
    shortest exact text and an exact fraction as its float's; 'inf' and '-inf' for unbounded ends; yes and no;
    '-' for None, which is a value that is undefined."""
    if value is None:
        return '-'
    if isinstance(value, str):
        return value
    if isinstance(value, bool):
        return 'yes' if value else 'no'
    if isinstance(value, int):
        return str(value)
    value = float(value)
    if value == math.inf:
        return 'inf'
    if value == -math.inf:
        return '-inf'
    return repr(value)


def chance_and_log(log_value: float, kind: str, upper: bool) -> tuple:
    """(the chance, its natural logarithm) for a pair of columns, as they are kept: the upper end of a bound is
    the conservative bound itself (a little above 1e-290), never its nominal limit. Undefined (None, None) for the
    unknown lower end of a bound.

    A chance that is positive but smaller than SMALLEST_CHANCE_SHOWN cannot be held by the number of both formats
    (only an exact binomial tail of an extreme history can be so small): it is undefined, never nought, and its
    logarithm holds it: (None, its logarithm). A chance that is truly nought (a logarithm of -inf: the lower
    bound of a bracket, say) is 0.0 with -inf.
    """
    if kind == BOUND and not upper and log_value == -math.inf:
        return None, None
    if log_value == -math.inf:
        return 0.0, log_value
    chance = math.exp(log_value)
    return (None if chance < SMALLEST_CHANCE_SHOWN else chance), log_value


def tail_cells(figure) -> list:
    """The values of one tested measure of one track, in the order of TAIL_PARTS; all undefined for a track the
    measure has no figure for."""
    if figure is None:
        return [None] * len(TAIL_PARTS)
    tails = figure.tails
    cells = [figure.observed, figure.expected, tails.kind]
    for low, high in ((tails.log_up_low, tails.log_up_high), (tails.log_lo_low, tails.log_lo_high)):
        low_p, low_log = chance_and_log(low, tails.kind, False)
        high_p, high_log = chance_and_log(high, tails.kind, True)
        cells += [low_p, high_p, low_log, high_log]
    for pair in (tails.excess_sigma_bounds, tails.deficit_sigma_bounds, tails.signed_z_bounds):
        cells += [pair[0], pair[1]]
    return cells


def table_values(table: Table) -> tuple:
    """Every value of the table's draw, made once for the CSV and for the workbook's Rankings sheet.

    Returns (header, rows): the column names (csv_header) and one row a track in the table's order, each value a
    whole number, a float, an exact fraction, words, or None where it is undefined. What the text reports say of
    foreign lists and of results not current is in columns here. Refuses (ValueError) a row whose values do not
    match the header.
    """
    laws, records = table.laws, table.records
    tested = [m.identity for m in measures.measures_of(laws) if m.tested]
    sorts = measures.sorts_of(laws)
    yard = measures.yardsticks(table.tracks_with_scores, table.tests_in_scope)
    header = csv_header(laws)
    by_row = {sort.identity: {p.row_index: p for p in table.placings[sort.identity]} for sort in sorts}
    not_current = f'{records.cutoff[0]} ({records.cutoff[1]})' if records.cutoff is not None else '-'
    common = [laws.game_id, table.draw, records.role, str(records.tree_root),
              '; '.join(foreign_lists(records)) or 'none', not_current, len(table.measured),
              table.tracks_with_scores, measures.distinct_tests(laws), table.tests_in_scope] + [
        yard[key] for key in ('illustrative', 'list_one_end', 'list_both_ends', 'game_both_ends')]
    rows = []
    for index, item in enumerate(table.measured):
        row, values, draws = item.row, item.values, item.row.scored_count
        main_luck = luck_of_main(table, row) if draws else None
        cells = common + [row.identity, row.readout, draws, row.first_scored_draw, row.last_scored_draw,
                          row.expected_count, row.missing_count,
                          '; '.join(f'{reason} x{times}' for reason, times in row.missing_by_reason) or '-',
                          row.grid_tag, 'yes' if row.low_n else 'no', row.retired_from_draw,
                          row.retired_reason or '-', row.main_hits, main_luck,
                          Fraction(row.main_hits, draws) if draws else None,
                          (row.main_hits - main_luck) / draws if draws else None]
        if laws.powerball is not None:
            pb_luck = draws * laws.powerball if draws else None
            cells += [row.powerball_hits, pb_luck, Fraction(row.powerball_hits, draws) if draws else None,
                      (row.powerball_hits - pb_luck) / draws if draws else None]
        side = values.get('MR0.side_reference')
        side_cells = [None, None]
        if side is not None:
            side_cells = [chance_and_log(side.log_up_low, side.kind, False)[0],
                          chance_and_log(side.log_up_high, side.kind, True)[0]]
        cells += [row.prizes, draws * (1 - laws.no_prize) if draws else None,
                  divisions_text(row.division_wins)] + list(row.division_wins)
        cells += [''.join(str(hits) for hits in row.last_main_hits) or '-', row.made_before_count,
                  row.made_after_count, row.prevailing_from_draw, '; '.join(row.tags) or '-',
                  values.get('MR0.best_division')] + side_cells
        cells += [values.get('MR1.bits'), values.get('MR1.bits_a_draw'), values.get('MR1.expected_bits_a_draw'),
                  values.get('MR1-T')]
        if laws.powerball is not None:
            cells += [values.get('MR17.EQ.main_part'), values.get('MR17.EQ.powerball_part')]
        for identity in tested:
            cells += tail_cells(item.figures.get(identity))
        for sort in sorts:
            placing = by_row[sort.identity][index]
            cells += [placing.rank, '; '.join(placing.tags) or '-']
        if len(cells) != len(header):           # the header and the cells are made apart: they must agree
            raise ValueError(f'{laws.game_id} draw {table.draw}: a row of {len(cells)} values under a header of '
                             f'{len(header)} columns. The reporting part is at fault; report it.')
        rows.append(cells)
    return header, rows


def csv_report(table: Table) -> str:
    """The CSV of the table's draw: its column names, then one row a track with every value (table_values) as
    text; no prose rows (A8.3)."""
    header, rows = table_values(table)
    out = io.StringIO()
    writer = csv.writer(out, lineterminator='\n')
    writer.writerow(header)
    writer.writerows([csv_cell(value) for value in row] for row in rows)
    return out.getvalue()
