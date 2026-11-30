"""The workbook's two Draw detail sheets: one row for each scored draw of each track, and of each method.

What this file is for
    The Rankings and Methods sheets give each track and method as totals through the report's draw. These two
    sheets give the draws behind those totals, so that the owner can filter, group and chart them himself in
    Excel: by a block of 50 draws, by a track, by a method. Nothing here is a new figure of luck; each row holds
    what the stored score line holds for that draw (or, for a method, what its stored ranking gives the numbers
    drawn), and two running totals.

    - **Draw detail (tracks):** one row for each scored draw of each track (a method's TOP or WORST ticket):
      the draw, its block, the line, the readout, whether the forecast was made before or after the result was on
      file, the main hits, the Powerball hit (Powerball) or the supplementary matches (Oz Lotto), the division,
      and the running totals of main hits, and of Powerball hits, above luck so far (amendment A1 section 4).
    - **Draw detail (methods):** one row for each scored draw of each method, so that a method's figure is never
      doubled into its two tracks' rows: for each barrel, the mean mid-rank and the mean frozen place of the
      numbers drawn, MR10's and MR10.BOTTOM's gains with luck's beside them, and D, TOP's hits less WORST's.

    A track's or a method's rows are its own scored draws up to the report's draw, and only those: a draw at which
    it was not scored has no row and nothing is filled in for it. The running totals are taken over those rows in
    draw-number order. Every row is checked against the track table's count of scored draws, so that the detail
    and the totals cannot disagree. The game's draw number is the only order; no date appears anywhere.

Which part of the design it carries out
    The phase 2 design, RAT-92 (doc/Predictive_Randomness_Reporting_Phase_2_Addition_v0_3.md), section 4 (the
    two detail sheets) and 4.2 (two sheets, not one; the block column anchored at multiples of 50; no pivot built;
    no CSV of them); its amendment A1, RAT-95 (doc/Predictive_Randomness_Reporting_Phase_2_Amendment_A1_v0_2.md),
    section 4 (the running totals: each track's own scored draws, the barrels apart, by draw number, nothing
    invented at gaps).

Which of the project's own modules it uses
    reporting.track_table     the readouts, the score keys, the barrels' names, TableFault
    reporting.method_table    the method table, its stored-list history and its per-draw figures
    reporting.ranking_reports Column and the kinds of value, shared with every other table
    research.forecast_engine  FORECAST: the word of a target line whose forecast was made

What uses it
    reporting/workbook.py, and the tests.
"""
from __future__ import annotations

from fractions import Fraction

from reporting import method_table
from reporting.ranking_reports import CORE_GROUP, COUNT, FIGURE, WORDS, Column
from reporting.track_table import MAIN_BARREL, POWERBALL_BARREL, SCORE_KEY, TableFault
from research.forecast_engine import FORECAST

# The size of a block of draws, and the draw numbers it is anchored at (multiples of this): a draw's block never
# changes from one report to the next (RAT-92 4.2).
BLOCK_SIZE = 50
# What the made column says of a forecast made before, and after, its result was on file.
MADE_BEFORE, MADE_AFTER = 'before', 'after'
# The two sheets' groups of columns: the draw and the track or method, then each barrel's.
BARREL_GROUP = {MAIN_BARREL: 'main barrel', POWERBALL_BARREL: 'Powerball barrel'}


def block_of(draw: int) -> str:
    """The block of 50 draws a draw falls in, named by its range: for example '1550-1599' for draws 1550 to 1599,
    and '0-49' for draws 1 to 49."""
    first = draw // BLOCK_SIZE * BLOCK_SIZE
    return f'{first}-{first + BLOCK_SIZE - 1}'


def counted_draws(state, through: int) -> list:
    """A method's scored draws as the track table counts them, up to and including a draw, rising: a target at or
    after its first target, before any retirement, whose forecast was made and has a score.

    state: one method's records (research/game_state.py).  through: the report's draw.
    Returns the draws, for example [1147, 1148, 1150].
    """
    retired_from = state.status.withdrawn_from
    found = []
    for draw in sorted(state.score_contents):
        facts = state.targets.get(draw)
        if (draw > through or draw < state.first_target or (retired_from is not None and draw >= retired_from)
                or facts is None or facts.status != FORECAST):
            continue
        found.append(draw)
    return found


# ---------------------------------------------------------------- the tracks' sheet

def track_columns(laws) -> list:
    """Every column of the Draw detail sheet of tracks, in the sheet's order, as Column (name, group, kind, words)."""
    found = [Column('draw', CORE_GROUP, COUNT, 'the draw, by the game\'s own draw number'),
             Column('block', CORE_GROUP, WORDS, f'the block of {BLOCK_SIZE} draws the draw falls in, named by its '
                                                f'range (1550-1599); a draw\'s block never changes'),
             Column('line', CORE_GROUP, WORDS, 'the method and variant'),
             Column('readout', CORE_GROUP, WORDS, 'TOP or WORST: which of the method\'s two tickets'),
             Column('made', CORE_GROUP, WORDS, f'"{MADE_BEFORE}" or "{MADE_AFTER}": whether the forecast was made '
                                               f'before or after the draw\'s result was on file'),
             Column('main_hits', BARREL_GROUP[MAIN_BARREL], COUNT, 'the ticket\'s main numbers that were drawn')]
    if laws.powerball is not None:
        found.append(Column('powerball_hit', BARREL_GROUP[POWERBALL_BARREL], COUNT,
                            'whether the ticket\'s Powerball was the one drawn: 1 or 0'))
    else:
        found.append(Column('supplementary_matches', BARREL_GROUP[MAIN_BARREL], COUNT,
                            'the ticket\'s main numbers that are among the supplementary numbers drawn'))
    found.append(Column('division', CORE_GROUP, COUNT, 'the prize division the ticket won; 0 is no prize'))
    found.append(Column('main_above_luck_so_far', BARREL_GROUP[MAIN_BARREL], FIGURE,
                        'the track\'s main hits so far, at its own scored draws up to and including this one, less '
                        'luck\'s expectation of them (7 x 7 / N a draw): a running total, for charting'))
    if laws.powerball is not None:
        found.append(Column('powerball_above_luck_so_far', BARREL_GROUP[POWERBALL_BARREL], FIGURE,
                            'the same for the Powerball barrel (1 in 20 a draw), apart from the main barrel'))
    return found


def track_values(laws, records, rows) -> tuple:
    """Every row of the Draw detail sheet of tracks through a draw.

    laws: the game's fair-draw laws (luck's expectations a draw).  records: the game's records.  rows: the track
    table's rows at the report's draw (TrackTable.through), which fix the draw and each track's scored count.
    Returns (header, rows), the rows in method order, TOP before WORST, then by draw.
    Refuses (TableFault) a track whose detail rows are not as many as its scored draws in the track table, or
    whose hits do not add up to the track table's: the detail would then not be what the totals rest on.
    """
    header = [column.name for column in track_columns(laws)]
    has_powerball = laws.powerball is not None
    states = {state.variant.identity: state for state in records.workable}
    found = []
    for row in rows:
        state = states[row.identity]
        key = SCORE_KEY[row.readout]
        draws = counted_draws(state, row.endpoint_draw)
        main_total, powerball_total = 0, 0
        for count, draw in enumerate(draws, start=1):
            score = state.score_contents[draw]
            main_hits = score['matches'][MAIN_BARREL][key]
            main_total += main_hits
            cells = [draw, block_of(draw), row.identity, row.readout,
                     MADE_AFTER if state.targets[draw].result_on_file else MADE_BEFORE, main_hits]
            if has_powerball:
                hit = score['matches'][POWERBALL_BARREL][key]
                powerball_total += hit
                cells.append(hit)
            else:
                cells.append(score.get('supplementary_matches', {}).get(key))
            cells += [score['divisions'][key], main_total - count * laws.main_mean]
            if has_powerball:
                cells.append(powerball_total - count * laws.powerball)
            found.append(cells)
        if len(draws) != row.scored_count or main_total != row.main_hits or (
                has_powerball and powerball_total != row.powerball_hits):
            raise TableFault(f'{laws.game_id}: {row.identity} {row.readout}: {len(draws)} detail rows with '
                             f'{main_total} main hits, but {row.scored_count} scored draws with {row.main_hits} in '
                             f'the track table, through draw {row.endpoint_draw}. The reporting part is at fault; '
                             f'report it.')
    return header, found


# ---------------------------------------------------------------- the methods' sheet

# The parts of each barrel's columns on the methods' sheet, as (the column's last part, kind, words).
METHOD_PARTS = (
    ('mean_mid_rank', FIGURE, 'the mean place of the numbers drawn in the method\'s whole ranking, numbers scored '
                              'equally sharing the middle of their places (MR5; luck gives (N + 1) / 2)'),
    ('mean_frozen_place', FIGURE, 'the same in the frozen ranking as stored (MR5.FROZEN)'),
    ('MR10_gain', FIGURE, 'the top-weighted gain of the numbers drawn (MR10)'),
    ('MR10_luck', FIGURE, 'luck\'s expectation of that gain, from the method\'s own ties'),
    ('MR10_BOTTOM_gain', FIGURE, 'the bottom-weighted gain of the numbers drawn (MR10.BOTTOM)'),
    ('MR10_BOTTOM_luck', FIGURE, 'luck\'s expectation of that gain, from the method\'s own ties'),
    ('D', COUNT, 'D: the TOP ticket\'s hits less the WORST ticket\'s at this draw (MR11)'))


def method_columns(laws) -> list:
    """Every column of the Draw detail sheet of methods, in the sheet's order."""
    found = [Column('draw', CORE_GROUP, COUNT, 'the draw, by the game\'s own draw number'),
             Column('block', CORE_GROUP, WORDS, f'the block of {BLOCK_SIZE} draws the draw falls in'),
             Column('line', CORE_GROUP, WORDS, 'the method and variant')]
    barrels = (MAIN_BARREL, POWERBALL_BARREL) if laws.powerball is not None else (MAIN_BARREL,)
    for barrel in barrels:
        channel = method_table.CHANNEL[barrel]
        found += [Column(f'{channel}.{part}', BARREL_GROUP[barrel], kind, f'{BARREL_GROUP[barrel]}: {words}')
                  for part, kind, words in METHOD_PARTS]
    return found


def method_values(methods) -> tuple:
    """Every row of the Draw detail sheet of methods through the method table's draw.

    methods: the draw's method_table.MethodTable, whose history holds each method's figures draw by draw.
    Returns (header, rows), the rows in method order, then by draw; a method's rows are exactly the scored draws
    its figures are taken over (method_table.method_count).
    """
    laws = methods.laws
    header = [column.name for column in method_columns(laws)]
    barrels = (MAIN_BARREL, POWERBALL_BARREL) if laws.powerball is not None else (MAIN_BARREL,)
    history = methods.history
    found = []
    for method in methods.methods:
        top = method.top
        if not top.scored_count:
            continue
        count = method_table.method_count(history, top)
        draws, items = history.by_method[top.identity][0], history.items[top.identity]
        for draw, item in zip(draws[:count], items[:count]):
            cells = [draw, block_of(draw), top.identity]
            for barrel in barrels:
                one = item[barrel]
                picked = history.sizes[barrel][1]
                cells += [one.rank_total / picked, Fraction(one.place_total, picked), one.gains[False][0],
                          one.gains[False][1], one.gains[True][0], one.gains[True][1], one.difference]
            found.append(cells)
    return header, found


# ---------------------------------------------------------------- the Legends' words

WORKED_EXAMPLES = (
    ('One block', 'To look at one stretch of 50 draws, use the drop-down of the block column and choose it (for '
                  'example 1550-1599). The rows of every track, or method, in that block remain.'),
    ('A pivot of block by readout', 'Insert a PivotTable from the Draw detail table, with block as its rows, readout '
                                    'as its columns and the sum of main_hits as its values: the main hits of all '
                                    'TOP tickets and all WORST tickets, block by block. Filter line first to see one '
                                    'method. Compare a sum with luck\'s expectation (the Fair reference gives it a '
                                    'draw), never with another block\'s Z.'),
    ('Never average a Z, a rank or a chance', 'A Z, a chance or a rank in a list (a league or sort placing) '
                                              'belongs to the list and the number of draws it was worked over: an '
                                              'average of them over blocks, tracks or methods is no figure of '
                                              'anything. Add counts, and compare the total with luck\'s expectation '
                                              'over the same draws. The per-draw mean mid-ranks and frozen places of '
                                              'the methods\' sheet are different: their mean over a method\'s draws '
                                              'is its MR5 and MR5.FROZEN figure.'),
    ('Charting a running total', 'Filter one line and one readout, select the draw column and '
                                 'main_above_luck_so_far, and insert an XY (scatter) chart with lines, so that the '
                                 'draw numbers stand on a numeric axis and a gap of draws keeps its width. The values '
                                 'are given only at the track\'s own scored draws; nothing is filled in between them. '
                                 'A line that climbs steadily and one that jumps once can end at the same total.'))
