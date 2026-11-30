"""The workbook of a draw's ranking report: Rankings, Legends, Fair reference and the game's numbers worksheet.

What this file is for
    For the owner to sort, filter and look. A workbook holds these sheets for one game through one draw:
      At a glance     the short view of the Rankings sheet, first: every track, fixed columns, the agreed sorts'
                      ranks with their Z, two counts of tests at 2 or beyond (amendment A1, RAT-95, section 3);
      Rankings        the same rows and values as the CSV (ranking_reports.table_values), numbers as numbers, as an
                      Excel table with filters, its heading row and the two identity columns frozen; each
                      measure's columns together and shaded as a group, the owner's MR1-T in bright yellow, the
                      rank columns of the agreed sorts in orange; opened in the order of MR1-T's ranks; the
                      headline Z (and Powerball's cross-check) in a text colour of its own, here and on At a glance;
      Methods         the method table (reporting/method_reports.py): one row a method, MR5, MR5.FROZEN, MR10,
                      MR10.BOTTOM and MR11, the same values as the method CSV, as an Excel table with filters,
                      each measure's columns shaded as a group, numbers shown by kind;
      Hit rates       MR16 (reporting/hit_rates.py): one row for each track and kind of success, its rate, the
                      exact interval, the Z, what 3 sigma needs and the power, as an Excel table with filters;
      Draw detail, Draw detail (methods)
                      (reporting/draw_detail.py) one row for each scored draw of each track, and of each method,
                      with the block of 50 draws and the running totals of hits above luck, as Excel tables;
      Legends         what a rank is, the opening order and the colours; every column by its own heading; every
                      measure, sort, tag and rule, with a worked example for every sort, and the warning never
                      to average sigmas, ranks or chances;
      Fair reference  the game's divisions and their chances, MR16's fair rates, luck's expectations, what the
                      tails and Z mean, and the yardsticks with their scopes;
      <Game> Numbers  for each method and readout: the numbers actually drawn at the draw, the method's stored
                      forecast for that draw, the stored prize division it won, and its stored forecast for the
                      next draw, with the matches highlighted. A sheet for looking; it scores nothing.
    No formula is written anywhere: every cell holds a value the reporting part worked out. The workbook is made
    with XlsxWriter, in memory, with a fixed creation time, so that the same records give the same bytes; Excel
    is not needed to make it. Nothing here reads a workbook back.

Which part of the design it carries out
    doc/Predictive_Randomness_Reporting_Design_And_Specification_Amendment_A1_v0_5.md (RAT-74) A8.3 (the workbook's
    sheets; no formula recomputes a figure) and A1 (draw numbers only; no date);
    doc/Predictive_Randomness_Reporting_Numbers_Worksheets_Addition_v0_4.md (RAT-80), sections 2 to 6 and the ten
    readings of its section 10; the code plan v0.2 section 7; the reviewer's list for slice S4 (decision log entry
    443: common CSV and Excel table definitions, and Legends from them); the presentation slice agreed after the
    owner's stage 1.5 review (decision log entries 470 to 472): display formats, groups and colours, the opening
    order, the Legends by heading. Presentation only: no value, rank or tag is changed by any of it. The phase 2
    design, RAT-92 (doc/Predictive_Randomness_Reporting_Phase_2_Addition_v0_3.md), sections 3 and 4: the Hit rates
    sheet, the Methods sheet, their Legends, and luck's figures of MR5 and MR11 on the Fair reference; section 4.2
    and amendment A1 (RAT-95) section 4: the two Draw detail sheets; A1 sections 2, 3 and 6: the shading of each
    Z on the Rankings, Methods and At a glance sheets (reporting/shading.py), the lines under them, At a glance;
    the headline Z's text colours, its reading and the colour key (the owner's decision, decision log entry 505,
    agreed by the reviewer with two wording qualifications, entry 506).

Which of the project's own modules it uses
    evaluation.divisions       the game's rules for the Fair reference: the barrels' sizes and which matches win
                               which division (read, never changed; no prize table is written here)
    reporting.hit_rates        the hit-rate table's values and column definitions (MR16)
    reporting.method_reports   the method table's values, column definitions and worked examples
    reporting.draw_detail      the two Draw detail sheets' values, column definitions and worked examples
    reporting.shading          the shading of each Z and the lines under each shaded table
    reporting.ranking_reports  the table's values, the column definitions, the legends' words, the worked examples
    reporting.measures         the registry of measures and sorts, the yardsticks
    reporting.track_table      the readouts and the names of their keys in a stored line
    research.forecast_engine   the words a stored forecast line uses for its status and reason
    research.game_state        MAIN_BARREL

What uses it
    reporting/report_job.py, and the tests.
"""
from __future__ import annotations

import io
import math
import textwrap
from datetime import datetime
from fractions import Fraction

from evaluation import divisions
from reporting import draw_detail, hit_rates, measures, method_reports, ranking_reports, shading, track_table
from research.forecast_engine import FORECAST, INSUFFICIENT_HISTORY, METHOD_FAILED
from research.game_state import MAIN_BARREL

# What the Legends say of the numbers a workbook holds, and of sorting them by hand (the reviewer's S4-C01).
# XlsxWriter writes a number into the file to 16 significant digits, one fewer than a float can need, so a value
# here may differ from the CSV's in its last digit; Excel itself then works with about 15.
NUMBERS_PRECISION_WORDS = (
    'Every cell holds a value the reporting part worked out; there is no formula. The file holds each number to 16 '
    'significant digits (the CSV holds every digit), and Excel itself works with and shows about 15. The rank '
    'columns are the ranks, and sorting a value column yourself is not the same thing. A rank can also rest on a '
    'second key (after Z, the total above luck); MR0 is ordered by the wins of Division 1, then Division 2 and so '
    'on, then by prize rarity, which no single column holds; a bracketed figure is placed by a provisional key and '
    'may be tagged "order not resolved"; a rate or a total above luck is made from two columns; and an exact tie '
    'is decided on exact figures that a rounded number does not show.')
# The sheets' names; the numbers worksheet's name is the owner's for each game (RAT-80 section 2).
RANKINGS_SHEET, LEGENDS_SHEET, FAIR_SHEET = 'Rankings', 'Legends', 'Fair reference'
HIT_RATES_SHEET = 'Hit rates'
# The columns of the Hit rates sheet that say which row it is; they are put first and frozen.
HIT_RATE_IDENTITY = ('line', 'readout', 'event')
METHODS_SHEET = 'Methods'
# The At a glance sheet (amendment A1 section 3): its name, the row its table starts at (under its title and its
# words), its two counts, and its words at the top (A1 6D).
GLANCE_SHEET, GLANCE_TOP = 'At a glance', 3
GLANCE_COUNTS = ('tests_at_plus_2', 'tests_at_minus_2')
# About how many characters of the words at the top of At a glance stand on one line of their merged cell, for
# the row's height (the cell spans the whole table; a lower figure only leaves room to spare).
GLANCE_WRAP_AT = 150
GLANCE_COUNT_WORDS = {
    'tests_at_plus_2': 'of the track\'s distinct tests, how many stand 2 or more above luck, by the end of the figure '
                       'nearer nought (all its tests, not only those shown here)',
    'tests_at_minus_2': 'the same, 2 or more below luck'}
GLANCE_WORDS = ('What this sheet is. The short view of the Rankings sheet: every track (each method\'s TOP ticket and '
                'its WORST ticket), one row each, with the columns most worth a first look; every figure is copied '
                'from the Rankings sheet. Rank 1 is first in that list. The colours are explained under the table: '
                'the headline Z (dark red text), the key to the colours, and the shading of the Z columns. The '
                'two counts say in how many of the track\'s tests it stands 2 or more from luck, '
                'above and below, out of all its tests, not only those shown. Sort by any column with its drop-down. '
                'It is a descriptive order. It selects nothing.')
TRACK_DETAIL_SHEET, METHOD_DETAIL_SHEET = 'Draw detail', 'Draw detail (methods)'
METHOD_IDENTITY = ('line',)
NUMBERS_SHEET = {'POWERBALL': 'Powerball Numbers', 'OZLOTTO': 'OZLOTTO Numbers'}
# The creation time every workbook is given, so that the same records give the same bytes. It is not a time of
# making: that is in made_times.csv, like every report's.
FIXED_CREATED = datetime(2026, 1, 1)
# The two columns of the Rankings sheet that say which track a row is; they are put first and frozen.
IDENTITY_COLUMNS = ('line', 'readout')
# How a number cell shows its value, by the kind of its column (ranking_reports); the cell holds the full value.
# Chances in one scientific form, so that their exponents can be compared down a column.
NUMBER_FORMATS = {ranking_reports.COUNT: '0', ranking_reports.FIGURE: '0.000', ranking_reports.RATE: '0.00000',
                  ranking_reports.CHANCE: '0.000E+00', ranking_reports.LOG: '0.000', ranking_reports.SIGMA: '0.00',
                  ranking_reports.PROBABILITY: '0.000000000000'}
# The formats of the Fair reference sheet's figures: a division's chance, written out in full so that its size
# shows by where its digits begin (the owner's review: a form such as 7.435E-09 is too hard for many readers;
# twelve decimals show the rarest division of either game to four figures); "one in"; bits of surprise; an
# expectation a draw; a yardstick; a count. Each cell holds the full value.
CHANCE_FORMAT, ONE_IN_FORMAT, BITS_FORMAT, EXPECTATION_FORMAT = '0.000000000000', '#,##0.00', '0.00', '0.000'
YARDSTICK_FORMAT, COUNT_FORMAT = '0.00', '0'
# The Fair reference sheet's columns: the name of a line, three narrow columns for figures (the divisions' table
# has one kind of figure in each), and one more; a line's words are spread over the last four. Words are taken to
# wrap at WORDS_WRAP_AT characters, a little short of the four columns' width, when a row's height is worked out
# (Excel does not fit the height of a row whose cells are merged).
FAIR_WIDTHS = (34, 22, 22, 22, 54)
WORDS_WRAP_AT, LINE_HEIGHT = 100, 15
# The headings of the divisions' table on the Fair reference sheet, and of MR16's fair rates beneath it.
DIVISION_TABLE_HEADINGS = ('Division', 'Chance a draw', 'One in', 'Bits of surprise')
FAIR_RATE_HEADINGS = ('Event', 'Chance a draw', 'One in', 'What it is')
# What the Hit rates sheet is, at the head of its part of the Legends.
HIT_RATES_WORDS = ('One row for each track and kind of success (a yes-or-no event at a draw): its rate, the fair '
                   'rate, the Clopper-Pearson 95 per cent interval, both tails and the Z, the count a track would '
                   'need to reach 3 sigma over its own scored draws (k_3), and the power if its true rate were '
                   'constantly 1.5 or 2 times the fair rate. The interval is a constant-rate reference interval: no '
                   'coverage is claimed for varying, selected or adaptive rates; the powers hold for those two '
                   'constant rates only. Any prize, each division and the Powerball are the track table\'s own '
                   'tests under other names, counted once; at least 2, 3 and 4 main hits are tests of their own. '
                   'With a few hundred draws the intervals are wide: seeing that plainly keeps a striking count '
                   'from being over-read. Filter one event, then sort. ' + ranking_reports.HEADLINE)
# The sort whose ranks give the Rankings sheet its opening order of rows: the owner's own (decision log entries
# 471 and 472). Tracks that share a rank stay in method order.
OPENING_SORT = 'MR1-T'
# The fills of the Rankings sheet's columns, heading and cells alike. A measure's columns are shaded as a group,
# the groups in two pale shades by turns, so that the group boundaries show; the owner's measure is bright yellow.
OWNERS_MEASURE, OWNERS_FILL = 'MR1-T', '#FFFF00'
GROUP_FILLS = ('#F2F2F2', '#E6F0E6')
# A filled cell hides Excel's own grid lines, so each filled cell of the Rankings sheet has a thin border of this
# colour in their place.
GRID_COLOUR = '#BFBFBF'
# The agreed sorts of each game, whose rank columns are orange, the first the strongest shade; and the sort that
# shows a whole Powerball ticket in one column, whose rank column is pink. Each AI first chose three sorts from
# how the measures are built, without the results; the two then agreed (decision log entries 470 and 472).
AGREED_SORTS = {'POWERBALL': ('MR7.MAIN.Z', 'MR1.Z', 'MR7.PB.Z'), 'OZLOTTO': ('MR7.MAIN.Z', 'MR1.Z', 'MR4.ANY.Z')}
AGREED_FILLS = ('#FF8C00', '#FFA940', '#FFC680')
WHOLE_TICKET_SORT = {'POWERBALL': 'MR17.EQ.Z'}
WHOLE_TICKET_FILL = '#FF8FC7'
AGREED_LABEL = 'AGREED SORTS - preferred for detecting potential predictive advantages'
# The headline Z of each game (the owner's decision, decision log entry 505; the reviewer's agreement, entry 506;
# the colours and the place on At a glance revised by the owner after his look, entry 510): the measures whose Z
# cells (both ends) and their headings, on the At a glance and Rankings sheets only, are shown in a text colour of
# their own, not bold, each cell's fill and shading unchanged. The first measure of a game is its headline, in the
# first colour (dark red); a second is its main-barrel cross-check, in the second (dark blue). Both keep a contrast
# of at least 3.3 to 1 on every fill a Z cell can have (deep tan is the least) and stand apart from black text.
HEADLINE_Z = {'POWERBALL': ('MR17.EQ', 'MR7.MAIN'), 'OZLOTTO': ('MR7.MAIN',)}
HEADLINE_COLOURS = ('#AA2200', '#005B94')
HEADLINE_COLOUR_NAMES = ('dark red', 'dark blue')
# What the key and the Legends say of the headline's colour (the owner's direction, entry 510).
NOT_ADVERSE_WORDS = ('Dark red text does not mean an adverse result: it only marks the headline; the '
                     'sign of the Z says which way a figure points.')
# The other barrel of each game in the numbers worksheet: forecast in Powerball, drawn only in Oz Lotto.
POWERBALL_BARREL = track_table.POWERBALL_BARREL
SUPPLEMENTARIES_DRAWN = 3
# The background of each group of number cells, and the two highlights of a forecast number that was drawn
# (RAT-80 section 5): subtle for the groups, stronger for a match, each with text that reads well on it.
ACTUAL_FILL, FORECAST_FILL, NEXT_FILL = '#EDEDED', '#FFF8DC', '#E8E4F3'
MAIN_MATCH_FILL, MAIN_MATCH_TEXT = '#C6EFCE', '#006100'
SUPPLEMENTARY_MATCH_FILL, SUPPLEMENTARY_MATCH_TEXT = '#BDD7EE', '#1F4E78'
# The background of a "Won / Division" cell that holds a prize (a division that is not nought): pale gold.
PRIZE_FILL = '#FFD966'
# The kinds of match a forecast number can have with the numbers drawn.
MAIN_MATCH, SUPPLEMENTARY_MATCH = 'main', 'supplementary'
# Column widths of the numbers worksheet, in Excel's character units.
SEPARATOR_WIDTH, NUMBER_WIDTH, NAME_WIDTH, STATUS_WIDTH = 2, 6, 40, 44
# What the status cells say (RAT-80 reading 5), from stored facts only.
MADE_BEFORE = 'made before the result was on file'
MADE_AFTER = 'made after the result was on file (retrospective)'
NOT_SCORED = 'forecast not scored'
NOT_YET_MADE = 'not yet made'
NO_FORECAST_WORDS = {INSUFFICIENT_HISTORY: 'no forecast: too little history', METHOD_FAILED: 'no forecast: method '
                                                                                             'failed'}


class WorkbookFault(ValueError):
    """The records do not hold what a workbook needs (a draw that is not on file, a line that is not numbers).
    The message says what and where."""


# ---------------------------------------------------------------- the numbers worksheet's values

def actual_numbers(results, draw: int) -> tuple:
    """The numbers drawn at a draw, in the order the accepted results file holds them (RAT-80 reading 2): never
    the scoring representation, which sorts them and does not keep Oz Lotto's supplementaries.

    results: the game's ResultsOnFile.  draw: a draw on file.
    Returns (the seven main numbers, the others): the others are [the Powerball] for Powerball and the three
    supplementary numbers for Oz Lotto; for example ([31, 4, 17, 22, 9, 35, 12], [6]).
    Refuses (WorkbookFault) a draw that is not on file or a line whose fields are not whole numbers.
    """
    if not results.first_draw <= draw <= results.last_draw:
        raise WorkbookFault(f'{results.game_id}: draw {draw} is not on file (draws {results.first_draw} to '
                            f'{results.last_draw} are), so its numbers cannot be shown.')
    line = results.raw.split(b'\n')[1 + draw - results.first_draw].rstrip(b'\r').decode('ascii')
    fields = line.split(',')
    others = 1 if results.game_id == 'POWERBALL' else SUPPLEMENTARIES_DRAWN
    try:
        if int(fields[0]) != draw or len(fields) != 9 + others:
            raise ValueError('not the line of that draw')
        numbers = [int(field) for field in fields[2:]]
    except ValueError as fault:
        raise WorkbookFault(f'{results.game_id}: the accepted results line of draw {draw} cannot be read as '
                            f'numbers ({fault}). Run Run_Research.bat; if it recurs, report it.') from None
    return numbers[:7], numbers[7:]


def match_kind(barrel: str, number: int, actual_main, actual_others, has_powerball: bool):
    """Whether a forecast number was drawn, for the highlight only (RAT-80 section 5); it scores nothing.

    barrel: MAIN_BARREL or POWERBALL_BARREL, the barrel the number was forecast for.
    Returns MAIN_MATCH for a main number that is among the main numbers drawn, wherever it stands, and for a
    forecast Powerball that is the Powerball drawn; SUPPLEMENTARY_MATCH for an Oz Lotto main number that is among
    the supplementary numbers drawn; None otherwise. A match across barrels is not a match: a Powerball main
    number equal to the Powerball drawn, or a forecast Powerball equal to a main number drawn, gives None.
    """
    if barrel == MAIN_BARREL:
        if number in actual_main:
            return MAIN_MATCH
        return SUPPLEMENTARY_MATCH if not has_powerball and number in actual_others else None
    return MAIN_MATCH if has_powerball and [number] == list(actual_others) else None


def forecast_of(state, target: int, readout: str, has_powerball: bool) -> tuple:
    """A method's stored forecast for a target as one readout shows it: (the seven main numbers in stored
    order, the Powerball or None), or (None, None) when it has no forecast for that target. Stored order is best
    first for TOP and worst first for WORST; nothing is sorted (RAT-80 reading 3)."""
    facts = state.targets.get(target)
    retired_from = state.status.withdrawn_from
    if facts is None or facts.status != FORECAST or (retired_from is not None and target >= retired_from):
        return None, None
    key = track_table.SCORE_KEY[readout]
    powerball = facts.sets[POWERBALL_BARREL][key] if has_powerball else None
    return list(facts.sets[MAIN_BARREL][key]), (powerball[0] if powerball else None)


def status_of(state, target: int, wants_score: bool) -> str:
    """What a status cell says of a method's forecast for a target (RAT-80 reading 5), from stored facts only.

    wants_score: True for the draw the workbook runs to, whose forecast should have a score.
    For example 'made before the result was on file', 'retired from draw 1163', 'first target is draw 1150'.
    """
    retired_from = state.status.withdrawn_from
    if retired_from is not None and target >= retired_from:
        return f'retired from draw {retired_from}'
    if target < state.first_target:
        return f'first target is draw {state.first_target}'
    facts = state.targets.get(target)
    if facts is None:
        return NOT_YET_MADE
    if facts.status != FORECAST:
        return NO_FORECAST_WORDS.get(facts.reason, f'no forecast: {facts.reason}')
    words = MADE_AFTER if facts.result_on_file else MADE_BEFORE
    if wants_score and target not in state.score_contents:
        words += '; ' + NOT_SCORED
    return words


def number_rows(records, draw: int, has_powerball: bool) -> list:
    """The rows of the numbers worksheet: one for each readout of each method that has a target at or before
    the draw (the Rankings sheet's tracks), or whose first target is the next draw; in method order, TOP before
    WORST (RAT-80 reading 1).

    Each row is a dict: 'identity', 'title' (from the method's declaration), 'readout', 'forecast' and 'next'
    ((main numbers or None, Powerball or None)), 'division' (the stored division, 0 for no prize, None where
    there is no score), 'status' and 'next_status'.
    """
    rows = []
    for state in records.workable:
        if state.first_target > draw + 1:
            continue
        score = state.score_contents.get(draw)
        for readout in track_table.READOUTS:
            rows.append({
                'identity': state.variant.identity, 'title': str(state.variant.declaration.get('title', '')),
                'readout': readout, 'forecast': forecast_of(state, draw, readout, has_powerball),
                'next': forecast_of(state, draw + 1, readout, has_powerball),
                'division': score['divisions'][track_table.SCORE_KEY[readout]] if score is not None else None,
                'status': status_of(state, draw, True), 'next_status': status_of(state, draw + 1, False)})
    return rows


def numbers_key(game_id: str, has_powerball: bool) -> list:
    """The short key of the numbers worksheet (RAT-80 section 5): its headings, colours, highlighting, the order
    of a readout's numbers, and what an empty cell means. It is under the sheet's rows and in the Legends."""
    other = 'the Powerball drawn' if has_powerball else 'the three supplementary numbers drawn'
    lines = [
        f'Key to the {NUMBERS_SHEET[game_id]} sheet. A sheet for looking: it scores nothing and ranks nothing.',
        'The draw number above each group says which draw its numbers belong to: the draw this workbook runs to '
        '(current) and the draw after it (next). Draws are named by the game\'s own draw numbers.',
        f'Actual (grey): the seven main numbers drawn at the current draw, in the order the accepted results hold '
        f'them, and {other}; repeated on every row so that each forecast can be compared at a glance.',
        'Forecast (pale yellow): the method\'s stored numbers for the current draw. Next (pale lilac): its stored '
        'numbers for the next draw.',
        'Order of a readout\'s numbers: TOP is the method\'s best numbers, best first; WORST is its worst, worst '
        'first. Neither is a forecast of the order in which the balls are drawn.',
        'Green: a forecast main number that is among the main numbers drawn, wherever it stands in the row'
        + ('; a forecast Powerball that is the Powerball drawn. A main number equal to the Powerball, or a '
           'Powerball equal to a main number, is not a match.' if has_powerball else
           '. Blue: a forecast main number that is among the supplementary numbers drawn.'),
        'Next numbers are never highlighted, in any workbook: the next draw\'s result is not shown here.',
        'Won / Division: the prize division the current forecast won, as stored with its score; 0 is a scored '
        'forecast that won no prize. A prize (any division but 0) is shaded gold.',
        'An empty number or division cell means there is none to show; the status column beside it says why '
        '(no forecast, not scored, retired, not yet made, or a first target that comes later).',
        'Status: whether the forecast was made before its result was on file, or after it (a look back).']
    return lines


# ---------------------------------------------------------------- writing

def cell_value(value):
    """A value of the table as a cell holds it: a number as a number (an exact fraction as its float); words as
    words; 'inf' and '-inf' as words; yes and no; '-' for a value that is undefined."""
    if value is None:
        return '-'
    if isinstance(value, bool):
        return 'yes' if value else 'no'
    if isinstance(value, Fraction):
        value = float(value)
    if isinstance(value, float) and not math.isfinite(value):
        return 'inf' if value > 0 else '-inf'
    return value


def write_cell(sheet, row: int, column: int, value, cell_format=None) -> None:
    """Write one value as its own kind of cell: a number is never written as words, and words that look like a
    number (the last ten hits, say) are never written as a number."""
    value = cell_value(value)
    if isinstance(value, (int, float)):
        sheet.write_number(row, column, value, cell_format)
    else:
        sheet.write_string(row, column, str(value), cell_format)


def column_fills(laws) -> dict:
    """{column name: fill colour} of the Rankings sheet's columns that have one. The columns of a measure are
    shaded as a group, the groups in the two shades of GROUP_FILLS by turns, in the order of the columns; the
    owner's measure is OWNERS_FILL; the rank column of each agreed sort is one of AGREED_FILLS, the first the
    strongest, and that of the whole-ticket sort WHOLE_TICKET_FILL, each in place of its group's shade. The
    columns of the file and of the track have no fill.
    Refuses (WorkbookFault) if an agreed sort is not a sort of the game: its colour would mark nothing.
    """
    columns = ranking_reports.column_definitions(laws)
    fills, shade_of = {}, {}
    for column in columns:
        if column.group == ranking_reports.CORE_GROUP:
            continue
        if column.group not in shade_of:
            shade_of[column.group] = OWNERS_FILL if column.group == OWNERS_MEASURE else GROUP_FILLS[
                len([group for group in shade_of if group != OWNERS_MEASURE]) % len(GROUP_FILLS)]
        fills[column.name] = shade_of[column.group]
    marked = list(zip(AGREED_SORTS[laws.game_id], AGREED_FILLS))
    if laws.game_id in WHOLE_TICKET_SORT:
        marked.append((WHOLE_TICKET_SORT[laws.game_id], WHOLE_TICKET_FILL))
    for sort, fill in marked:
        if f'{sort}.rank' not in fills:
            raise WorkbookFault(f'{laws.game_id}: {sort} is marked as an agreed sort but is not a sort of the '
                                f'game. The reporting part is at fault; report it.')
        fills[f'{sort}.rank'] = fill
    return fills


def opening_order(header: list, rows: list) -> list:
    """The rows of the Rankings sheet in the order it opens in: by the rank of OPENING_SORT, the least first, a
    track the sort gives no rank last; tracks that share a rank in the order given (method order, TOP before
    WORST). The rows themselves are not changed. For example ranks [2, 1, None, 1] give rows 2, 4, 1, 3."""
    place = header.index(f'{OPENING_SORT}.rank')
    return sorted(rows, key=lambda row: (row[place] is None, row[place] if row[place] is not None else 0))


def cell_formats(book, fills: dict, kinds: dict, fonts: dict = None):
    """A function giving the format of a cell of a shaded table, made once a sheet: (column name, heading,
    shade) -> an XlsxWriter format. A column's fill, its text colour (fonts: {column name: colour}, for heading
    and cells alike), a cell's number format by its column's kind, and a Z cell's shade (shading.Shade: its fill
    in place of the column's, bold, italic); formats are shared between cells."""
    made, fonts = {}, fonts or {}

    def cell_format(name: str, heading: bool = False, shade=None):
        """The format of a column's cells, or of its heading: its fill and text colour, and for a cell its number
        format and shade."""
        properties = {'bold': True} if heading else {}
        if name in fills:
            properties.update(bg_color=fills[name], border=1, border_color=GRID_COLOUR)
        if name in fonts:
            properties['font_color'] = fonts[name]
        if not heading and kinds[name] in NUMBER_FORMATS:
            properties['num_format'] = NUMBER_FORMATS[kinds[name]]
        if shade is not None:
            properties.update(shade.properties())
        key = tuple(sorted(properties.items()))
        if key not in made:
            made[key] = book.add_format(properties)
        return made[key]
    return cell_format


def z_measure(name: str) -> str | None:
    """The measure whose Z a column holds, for example 'MR7.MAIN' for 'MR7.MAIN.Z_low'; None for another column."""
    for end in ('.Z_low', '.Z_high'):
        if name.endswith(end):
            return name[:-len(end)]
    return None


def write_table_rows(book, sheet, table_name: str, header: list, rows: list, order: list, cell_format, shade_of,
                     top: int = 0) -> None:
    """Write a shaded table's heading and rows from row `top`, as an Excel table with filters: the columns in
    `order` (indexes into header), each Z cell shaded by shade_of(row, measure) (a Shade or None)."""
    if rows:
        sheet.add_table(top, 0, top + len(rows), len(header) - 1,
                        {'name': table_name, 'style': 'Table Style Light 1', 'autofilter': True,
                         'columns': [{'header': header[index], 'header_format': cell_format(header[index], True)}
                                     for index in order]})
    else:
        for column, index in enumerate(order):
            sheet.write_string(top, column, header[index], cell_format(header[index], True))
    measures_of = [z_measure(header[index]) for index in order]
    for row_number, row in enumerate(rows, start=top + 1):
        for column, index in enumerate(order):
            measure = measures_of[column]
            shade = shade_of(row, measure) if measure is not None else None
            write_cell(sheet, row_number, column, row[index], cell_format(header[index], shade=shade))


def write_words_below(book, sheet, first_row: int, lines: list) -> None:
    """Lines under a table, one a row in the first column, from first_row (after the sheet's columns are fitted,
    so that they do not widen it). A line given as (words, colour) is written in that text colour; any other in
    the default colour; an empty line is left empty."""
    formats = {None: book.add_format({})}
    for offset, line in enumerate(lines):
        words, colour = line if isinstance(line, tuple) else (line, None)
        if words:
            if colour not in formats:
                formats[colour] = book.add_format({'font_color': colour})
            sheet.write_string(first_row + offset, 0, words, formats[colour])


def headline_fonts(laws) -> dict:
    """{column name: text colour} of the headline Z's cells of the game (HEADLINE_Z): both ends of each measure's
    signed Z, the headline in the first of HEADLINE_COLOURS, a cross-check in the second.
    Refuses (WorkbookFault) if a headline measure has no Z columns in the Rankings sheet: its colour would mark
    nothing."""
    names = {column.name for column in ranking_reports.column_definitions(laws)}
    fonts = {}
    for measure, colour in zip(HEADLINE_Z[laws.game_id], HEADLINE_COLOURS):
        for end in ('Z_low', 'Z_high'):
            if f'{measure}.{end}' not in names:
                raise WorkbookFault(f'{laws.game_id}: {measure} is named as a headline Z but has no {end} column. '
                                    f'The reporting part is at fault; report it.')
            fonts[f'{measure}.{end}'] = colour
    return fonts


def one_in(chance: float) -> int:
    """The whole number n of "about 1 time in n" for a chance; for example 22 for 0.0455."""
    return round(1.0 / chance)


def headline_lines(laws, tracks_with_scores: int) -> list:
    """The lines under the At a glance and Rankings tables that say how to read the headline Z, as (words,
    colour): the headline's lines in its colour, a cross-check's line in its own. The figures for scale are those
    of an ideal standard-normal figure (shading.REFERENCE_CHANCES), with the reviewer's qualifications (decision
    log entry 506)."""
    by_identity = {measure.identity: measure for measure in measures.measures_of(laws)}
    headline, *checks = HEADLINE_Z[laws.game_id]
    colour = HEADLINE_COLOURS[0]
    more, fewer = shading.DIRECTIONS[headline.split('.')[0]]
    beyond_two, beyond_three = shading.REFERENCE_CHANCES[0], shading.REFERENCE_CHANCES[-1]
    among = (f' (about {beyond_two * tracks_with_scores:.1f} of the {tracks_with_scores} tracks with scores here)'
             if tracks_with_scores else '')
    lines = [(f'THE HEADLINE Z ({HEADLINE_COLOUR_NAMES[0]} text): {headline}.Z, {by_identity[headline].title}. Its two '
              f'cells, Z_low and Z_high, are the two ends of one figure (equal when it is exact): how far the '
              f'track\'s result stands from what luck gives.', colour),
             (f'How to read it: 0 is exactly luck; a positive Z means {more}, a negative one {fewer}. Within about 1 '
              f'either way is ordinary.', colour),
             (f'For scale: an ideal standard-normal figure stands beyond 2 either way about 1 time in '
              f'{one_in(beyond_two)}{among}, and beyond 3 about 1 time in {one_in(beyond_three)}. These are ideal '
              f'references for scale, not calibrated expectations for these figures. A blue fill is the rare '
              f'alarm (the shading lines below).', colour),
             ('A track\'s TOP ticket positive together with its WORST ticket negative would be a particularly '
              'interesting potential predictive pattern; the reverse, a potential inverse-predictive pattern. Even '
              '3 or more is a place to look, not a finding.', colour)]
    for check, check_colour, name in zip(checks, HEADLINE_COLOURS[1:], HEADLINE_COLOUR_NAMES[1:]):
        lines.append((f'THE MAIN-BARREL CROSS-CHECK ({name} text): {check}.Z, {by_identity[check].title}. Each barrel '
                      f'contributes equally to the fair-draw variance of {headline}, so a main-only advantage may '
                      f'appear weaker there than in {check}.Z.', check_colour))
    return lines


def colour_key_lines(laws) -> list:
    """The key to the colours of the At a glance sheet, under its table."""
    agreed = ', '.join(AGREED_SORTS[laws.game_id])
    lines = [f'THE COLOURS. Yellow: {OWNERS_MEASURE}.rank, the owner\'s own top-division score (it has no Z). Orange: '
             f'the rank columns of the agreed sorts, {agreed}, the first the strongest shade.']
    if laws.game_id in WHOLE_TICKET_SORT:
        lines.append(f'Pink: {WHOLE_TICKET_SORT[laws.game_id]}.rank, the whole ticket in one column.')
    texts = [f'{name.capitalize()} TEXT: the {"headline Z" if place == 0 else "main-barrel cross-check"}, '
             f'{measure}.Z.' for place, (measure, name) in enumerate(zip(HEADLINE_Z[laws.game_id],
                                                                         HEADLINE_COLOUR_NAMES))]
    lines.append(' '.join(texts) + ' ' + NOT_ADVERSE_WORDS)
    lines.append('Blue FILL of a Z cell: the rare statistical alarm of the shading rule; pale tan, tan and deep tan '
                 'fills: the other shades. All explained below. The colours are aids to finding a column. They are '
                 'not findings and select nothing.')
    return lines


def write_rankings(book, table) -> None:
    """The Rankings sheet: the CSV's values, the two identity columns first, as a table with filters; each
    number shown in the format of its column's kind, each measure's columns filled as column_fills() says, each
    Z shaded by the rule of reporting/shading.py, the headline Z's cells in their text colours (headline_fonts),
    the rows in the opening order, and under the table how to read the headline Z and the lines of the shading.
    No value differs from the CSV's."""
    header, rows = ranking_reports.table_values(table)
    rows = opening_order(header, rows)
    kinds = {column.name: column.kind for column in ranking_reports.column_definitions(table.laws)}
    cell_format = cell_formats(book, column_fills(table.laws), kinds, headline_fonts(table.laws))
    shades, eligible = shading.track_shades(table)
    line, readout = header.index('line'), header.index('readout')
    order = [header.index(name) for name in IDENTITY_COLUMNS]
    order += [index for index in range(len(header)) if index not in order]
    sheet = book.add_worksheet(RANKINGS_SHEET)
    write_table_rows(book, sheet, 'Rankings', header, rows, order, cell_format,
                     lambda row, measure: shades.get((row[line], row[readout]), {}).get(measure))
    sheet.freeze_panes(1, len(IDENTITY_COLUMNS))
    sheet.autofit()
    lists = measures.yardsticks(table.tracks_with_scores, table.tests_in_scope)
    below = headline_lines(table.laws, table.tracks_with_scores) + ['']
    below += shading.summary_lines(eligible, lists['list_both_ends'], lists['game_both_ends'], 'track')
    write_words_below(book, sheet, len(rows) + 2, below)


def group_fills(columns) -> dict:
    """{column name: fill} of a table whose measures' columns are shaded as groups, in the two shades of
    GROUP_FILLS by turns, in the order of the columns; the columns of the file and of the line have none."""
    fills, shade_of = {}, {}
    for column in columns:
        if column.group == ranking_reports.CORE_GROUP:
            continue
        shade_of.setdefault(column.group, GROUP_FILLS[len(shade_of) % len(GROUP_FILLS)])
        fills[column.name] = shade_of[column.group]
    return fills


def write_methods(book, methods) -> None:
    """The Methods sheet: the method CSV's values (method_reports.values), the line first, as a table with
    filters, in method order; each number shown in the format of its column's kind, each measure's columns
    shaded as a group, each Z shaded by the rule of reporting/shading.py (approximate figures in italics), and
    under the table the lines of the shading. No value differs from the CSV's."""
    header, rows = method_reports.values(methods)
    columns = method_reports.columns(methods.laws)
    cell_format = cell_formats(book, group_fills(columns), {column.name: column.kind for column in columns})
    shades, eligible = shading.method_shades(methods)
    line = header.index('line')
    order = [header.index(name) for name in METHOD_IDENTITY]
    order += [index for index in range(len(header)) if index not in order]
    sheet = book.add_worksheet(METHODS_SHEET)
    write_table_rows(book, sheet, 'Methods', header, rows, order, cell_format,
                     lambda row, measure: shades.get(row[line], {}).get(measure))
    sheet.freeze_panes(1, len(METHOD_IDENTITY))
    sheet.autofit()
    lists = measures.yardsticks(methods.methods_with_scores, methods.tests_in_scope)
    write_words_below(book, sheet, len(rows) + 2, shading.summary_lines(
        eligible, lists['list_both_ends'], lists['game_both_ends'], 'method'))


def method_legend_lines(methods) -> list:
    """The Legends' part for the Methods sheet: what it is, every column by its own heading, the method measures,
    and the method sorts with a worked example from the first ranked line of each."""
    laws = methods.laws
    columns = method_reports.columns(laws)
    by_name = {column.name: column for column in columns}
    in_sheet_order = list(METHOD_IDENTITY) + [column.name for column in columns if column.name not in METHOD_IDENTITY]
    lines = [('', ''), (f'THE {METHODS_SHEET.upper()} SHEET (MR5, MR5.FROZEN, MR10, MR10.BOTTOM, MR11): every column '
                        f'by its own heading, in the sheet\'s order', None),
             (f'What the {METHODS_SHEET} sheet is', method_reports.UNIT_WORDS + ' ' + method_reports.APPROXIMATE_NOTE)]
    lines += [(f'{name} ({METHODS_SHEET})', by_name[name].words + '.') for name in in_sheet_order]
    lines += [('', ''), ('THE METHOD MEASURES: what each one computes', None)]
    lines += [(f'{measure.identity} (the measure)', f'{measure.title}: {measure.meaning}')
              for measure in measures.method_measures_of(laws)]
    lines += [('', ''), ('THE METHOD SORTS: each ordering of the methods, with a worked example from its first ranked '
                         'line', None)]
    for sort in measures.method_sorts_of(laws):
        example = ' '.join(line.strip() for line in method_reports.worked_example(
            methods, sort, methods.placings[sort.identity]))
        lines.append((f'{sort.identity} (the sort)', f'{sort.title}. {example}'))
    return lines


def write_detail(book, name: str, table_name: str, header: list, rows: list, columns: list, frozen: int) -> None:
    """One Draw detail sheet: its rows as an Excel table with filters, in the order given, each number shown in
    the format of its column's kind, the heading row and the first `frozen` columns frozen. No value differs from
    what reporting/draw_detail.py gives."""
    kinds = {column.name: column.kind for column in columns}
    sheet = book.add_worksheet(name)
    bold = book.add_format({'bold': True})
    formats = {kind: book.add_format({'num_format': shown}) for kind, shown in NUMBER_FORMATS.items()}
    if rows:
        sheet.add_table(0, 0, len(rows), len(header) - 1,
                        {'name': table_name, 'style': 'Table Style Light 1', 'autofilter': True,
                         'columns': [{'header': heading, 'header_format': bold} for heading in header]})
    else:
        for column, heading in enumerate(header):
            sheet.write_string(0, column, heading, bold)
    cell_formats = [formats.get(kinds[heading]) for heading in header]
    for row_number, row in enumerate(rows, start=1):
        for column, value in enumerate(row):
            write_cell(sheet, row_number, column, value, cell_formats[column])
    sheet.freeze_panes(1, frozen)
    sheet.autofit()


def write_draw_details(book, table, methods) -> None:
    """The two Draw detail sheets: one row for each scored draw of each track, and of each method."""
    laws = table.laws
    header, rows = draw_detail.track_values(laws, table.records, [item.row for item in table.measured])
    write_detail(book, TRACK_DETAIL_SHEET, 'DrawDetail', header, rows, draw_detail.track_columns(laws), 4)
    header, rows = draw_detail.method_values(methods)
    write_detail(book, METHOD_DETAIL_SHEET, 'MethodDrawDetail', header, rows, draw_detail.method_columns(laws), 3)


def shading_legend_lines(laws, columns: dict) -> list:
    """The Legends' part for the shading and the At a glance sheet: the rule in plain words, the reference for
    scale, what a shade might mean, and every column of At a glance by its own heading."""
    lines = [('', ''), ('THE SHADING OF THE Z COLUMNS (Rankings, Methods, At a glance)', None),
             ('The rule', shading.KEY_WORDS), ('The counts under each table', shading.SCALE_WORDS),
             ('What a shade might mean', shading.MEANING_WORDS),
             ('', ''), (f'THE {GLANCE_SHEET.upper()} SHEET: every column by its own heading', None),
             (f'What the {GLANCE_SHEET} sheet is', GLANCE_WORDS)]
    for name in glance_columns(laws):
        words = GLANCE_COUNT_WORDS[name] if name in GLANCE_COUNT_WORDS else columns[name].words
        lines.append((f'{name} ({GLANCE_SHEET})', words + '.'))
    return lines


def detail_legend_lines(laws) -> list:
    """The Legends' part for the two Draw detail sheets: what they are, every column by its own heading, and the
    worked examples of their use."""
    lines = [('', ''), (f'THE {TRACK_DETAIL_SHEET.upper()} SHEETS: one row for each scored draw of each track, and of '
                        f'each method', None),
             ('What they are', 'The draws behind the totals of the Rankings and Methods sheets, for filtering, '
                               'grouping and charting. A track\'s or a method\'s rows are its own scored draws up to '
                               'the report\'s draw: a draw at which it was not scored has no row. The rows stand in '
                               'method order, TOP before WORST, then by draw number. No date appears anywhere.')]
    for sheet, columns in ((TRACK_DETAIL_SHEET, draw_detail.track_columns(laws)),
                           (METHOD_DETAIL_SHEET, draw_detail.method_columns(laws))):
        lines += [(f'{column.name} ({sheet})', column.words + '.') for column in columns]
    lines += [(f'{title} (Draw detail)', words) for title, words in draw_detail.WORKED_EXAMPLES]
    return lines


def glance_columns(laws) -> list:
    """The fixed columns of the At a glance sheet (A1 section 3), as names of the Rankings sheet's columns and,
    last, its two counts: who, scored, hits and luck, prizes, the headline Z (both ends of each HEADLINE_Z
    measure, together, just before the divisions; the owner, entry 510), each division's wins, the best division,
    MR1-T's rank, and each agreed sort's rank with both ends of its signed Z where that is not already shown."""
    names = ['line', 'readout', 'scored', 'main_hits', 'main_luck']
    if laws.powerball is not None:
        names += ['pb_hits', 'pb_luck']
    headline = [f'{measure}.{end}' for measure in HEADLINE_Z[laws.game_id] for end in ('Z_low', 'Z_high')]
    names += ['prizes', 'prize_luck'] + headline
    names += [f'MR0.W{number}' for number in range(1, len(laws.division_chances) + 1)]
    names += ['MR0.best_division', 'MR1-T.rank']
    by_identity = {sort.identity: sort for sort in measures.sorts_of(laws)}
    for identity in AGREED_SORTS[laws.game_id] + ((WHOLE_TICKET_SORT[laws.game_id],)
                                                   if laws.game_id in WHOLE_TICKET_SORT else ()):
        measure = by_identity[identity].measure
        names += [f'{identity}.rank'] + [name for name in (f'{measure}.Z_low', f'{measure}.Z_high')
                                         if name not in headline]
    return names + list(GLANCE_COUNTS)


def write_at_a_glance(book, table) -> None:
    """The At a glance sheet, the workbook's first: every track in the Rankings sheet's opening order, its fixed
    columns copied from the Rankings sheet's values, the two counts of tests at 2 or beyond, the colours of the
    Rankings sheet on its rank columns, the shading on its Z columns and the headline Z's text colours; above,
    what it is; under it, how to read the headline Z, the key to the colours, the game, the draw, the tree, the
    tracks and the lines of the shading, which concern the whole track table."""
    laws = table.laws
    header, rows = ranking_reports.table_values(table)
    rows = opening_order(header, rows)
    names = glance_columns(laws)
    missing = [name for name in names if name not in header and name not in GLANCE_COUNTS]
    if missing:
        raise WorkbookFault(f'{laws.game_id}: the At a glance sheet names columns the Rankings sheet does not '
                            f'have: {", ".join(missing)}. The reporting part is at fault; report it.')
    counts = shading.counts_at_two(table)
    line, readout = header.index('line'), header.index('readout')
    shown = [[row[header.index(name)] for name in names[:-len(GLANCE_COUNTS)]]
             + list(counts[(row[line], row[readout])]) for row in rows]
    kinds = {column.name: column.kind for column in ranking_reports.column_definitions(laws)}
    kinds.update({name: ranking_reports.COUNT for name in GLANCE_COUNTS})
    fills = {name: fill for name, fill in column_fills(laws).items() if name.endswith('.rank')}
    cell_format = cell_formats(book, fills, kinds, headline_fonts(laws))
    shades, eligible = shading.track_shades(table)
    sheet = book.add_worksheet(GLANCE_SHEET)
    bold = book.add_format({'bold': True})
    write_table_rows(book, sheet, 'AtAGlance', names, shown, list(range(len(names))), cell_format,
                     lambda row, measure: shades.get((row[0], row[1]), {}).get(measure), top=GLANCE_TOP)
    sheet.freeze_panes(GLANCE_TOP + 1, 2)
    sheet.autofit()                         # the table's columns first, so that the words above do not widen them
    sheet.write_string(0, 0, f'AT A GLANCE - {laws.game_id} - through draw {table.draw}', bold)
    sheet.merge_range(1, 0, 1, len(names) - 1, GLANCE_WORDS, book.add_format({'text_wrap': True, 'valign': 'top'}))
    sheet.set_row(1, LINE_HEIGHT * len(textwrap.wrap(GLANCE_WORDS, GLANCE_WRAP_AT)))
    lists = measures.yardsticks(table.tracks_with_scores, table.tests_in_scope)
    below = headline_lines(laws, table.tracks_with_scores) + [''] + colour_key_lines(laws) + ['']
    below += [f'Game: {laws.game_id}. Runs to draw: {table.draw}. Tree: {table.records.role}. Tracks: '
             f'{len(table.measured)}; with scores: {table.tracks_with_scores}. The lines below concern the whole '
             f'track table behind this sheet (every test of every track), not only the columns shown.', '']
    below += shading.summary_lines(eligible, lists['list_both_ends'], lists['game_both_ends'], 'track')
    write_words_below(book, sheet, GLANCE_TOP + len(shown) + 2, below)


def write_hit_rates(book, table) -> None:
    """The Hit rates sheet: the hit-rate CSV's values (hit_rates.values), the three identity columns first, as a
    table with filters, each number shown in the format of its column's kind. No value differs from the CSV's."""
    header, rows = hit_rates.values(table)
    kinds = {column.name: column.kind for column in hit_rates.columns()}
    order = [header.index(name) for name in HIT_RATE_IDENTITY]
    order += [index for index in range(len(header)) if index not in order]
    sheet = book.add_worksheet(HIT_RATES_SHEET)
    bold = book.add_format({'bold': True})
    formats = {kind: book.add_format({'num_format': shown}) for kind, shown in NUMBER_FORMATS.items()}
    if rows:
        sheet.add_table(0, 0, len(rows), len(header) - 1,
                        {'name': 'HitRates', 'style': 'Table Style Light 1', 'autofilter': True,
                         'columns': [{'header': header[index], 'header_format': bold} for index in order]})
    else:
        for column, index in enumerate(order):
            sheet.write_string(0, column, header[index], bold)
    for row_number, row in enumerate(rows, start=1):
        for column, index in enumerate(order):
            write_cell(sheet, row_number, column, row[index], formats.get(kinds[header[index]]))
    sheet.freeze_panes(1, len(HIT_RATE_IDENTITY))
    sheet.autofit()


def write_lines(book, sheet, lines, across: int = 1) -> None:
    """Write a sheet of words. Each item of lines is one row:
      (what, None)             a heading (bold);
      (what, words)            a name and its words;
      (what, number, format)   a name and a number shown in that number format (the cell holds the full value);
      [cell, cell, ...]        a row of a table: each cell words, None (empty) or (number, format); a row of
                               words alone is the table's heading row (bold).
    across: how many columns, from the second, a line's words are spread over (merged), with the row's height
    worked out from the words; 1 for words in the second column alone, whose height Excel fits itself.
    """
    bold, wrap = book.add_format({'bold': True}), book.add_format({'text_wrap': True, 'valign': 'top'})
    name_format = book.add_format({'text_wrap': True, 'valign': 'top'})
    bold_right, formats = book.add_format({'bold': True, 'align': 'right'}), {}

    def number_format(shown: str):
        """The format of a number cell shown in this number format."""
        if shown not in formats:
            formats[shown] = book.add_format({'valign': 'top', 'num_format': shown})
        return formats[shown]

    for row, line in enumerate(lines):
        if isinstance(line, list):
            heading = all(isinstance(cell, str) for cell in line)
            for column, cell in enumerate(line):
                if isinstance(cell, tuple):
                    write_cell(sheet, row, column, cell[0], number_format(cell[1]))
                elif cell is not None:
                    sheet.write_string(row, column, cell, (bold_right if column else bold) if heading else None)
            continue
        what, words, *shown = line
        if words is None:
            sheet.write_string(row, 0, what, bold)
        elif not isinstance(words, str):
            sheet.write_string(row, 0, what, name_format)
            write_cell(sheet, row, 1, words, number_format(shown[0]) if shown else None)
        elif across > 1 and words:
            sheet.write_string(row, 0, what, name_format)
            sheet.merge_range(row, 1, row, across, words, wrap)
            height = len(textwrap.wrap(words, WORDS_WRAP_AT))
            if height > 1:
                sheet.set_row(row, LINE_HEIGHT * height)
        else:
            sheet.write_string(row, 0, what, name_format)
            sheet.write_string(row, 1, words, wrap)


def rank_words(table) -> str:
    """What a rank is, for the Legends, with the number of tracks this sheet holds (not a fixed number)."""
    tracks = len(table.measured)
    return (f'A rank is a track\'s place in one sort; 1 is first in that sort\'s order. This sheet holds {tracks} '
            f'tracks (each method has two: its TOP ticket and its WORST), all ranked together, so here a rank can '
            f'be as great as {tracks}; that number is not fixed, and changes when a method is added or retired. '
            f'Ranks are competition ranks: tracks share a rank only when their ranking keys are exactly equal (the '
            f'figure the sort orders by, and any second key it has), and the tracks that share one take up the '
            f'places after it, so the next rank is higher by as many: 76, 76, 76, 79. The numbers left out are '
            f'those places, not tracks left out. A rank of "-" means that the sort is undefined for the track (it '
            f'has no scored draw, say), or that its order could not be given (see the tags).')


def opening_words() -> str:
    """How the Rankings sheet's rows are ordered when the workbook is opened, for the Legends."""
    return (f'The Rankings sheet opens with its rows in the order of {OPENING_SORT}.rank, the owner\'s top-division '
            f'score, the least rank first; tracks that share a rank stand in method order, TOP before WORST. While '
            f'no track has won Division 1, 2 or 3 every track with a scored draw shares rank 1, and those rows are '
            f'then in method order. A track the sort gives no rank ("-") stands after all the ranked ones. '
            f'Any other order is made by sorting a column with its drop-down, which sorts by that column alone; '
            f'how Excel then orders tracks that share a value is Excel\'s own affair and is not promised here. '
            f'The opening order selects nothing.')


def colour_words(laws) -> str:
    """What the fills of the Rankings sheet's columns mean, for the Legends."""
    agreed = ', '.join(AGREED_SORTS[laws.game_id])
    words = (f'Each measure\'s columns stand together and are shaded as a group, in two pale shades by turns, so '
             f'that the groups can be told apart. Bright yellow: {OWNERS_MEASURE}, the owner\'s own top-division '
             f'score. Orange, the first the strongest shade: the rank columns of the {AGREED_LABEL}: {agreed}. '
             f'They are independent initial choices of the two AI chats, followed by agreement through '
             f'discussion, made from how the measures are built and not from any result: sorts in which a '
             f'predictive advantage, if there were one, would be likeliest to show. They do not say that a track '
             f'ranked high has one, and no sort is the most sensitive to every kind of departure from luck.')
    if laws.game_id in WHOLE_TICKET_SORT:
        words += (f' MR7.PB.Z is coarse: one number in 20 a draw gives few hits and many shared ranks. Pink: '
                  f'the rank column of {WHOLE_TICKET_SORT[laws.game_id]}, both barrels with an equal say: the '
                  f'whole ticket in one column, beside the two barrels\' own.')
    for place, (measure, name) in enumerate(zip(HEADLINE_Z[laws.game_id], HEADLINE_COLOUR_NAMES)):
        words += (f' {name.capitalize()} text (At a glance and Rankings): the Z_low and Z_high cells, and their '
                  f'headings, of {measure}.Z, the {"headline Z" if place == 0 else "main-barrel cross-check"}; not '
                  f'bold, the cell\'s fill and shading unchanged.')
    words += (' ' + NOT_ADVERSE_WORDS + ' Blue text is not the blue fill: a blue fill on a Z cell is the rare '
              'statistical alarm of the shading rule.')
    return words + ' The colours are aids to finding a column. They are not findings and select nothing.'


def write_legends(book, table, methods) -> None:
    """The Legends sheet: what a rank is, the opening order and the colours; every column of the Rankings, Hit
    rates and Methods sheets by its own heading, in the sheet's order; every measure, sort (with a worked
    example), tag and rule. From the definitions the CSVs' headers and their companion texts are made from."""
    laws = table.laws
    columns = {column.name: column for column in ranking_reports.column_definitions(laws)}
    in_sheet_order = list(IDENTITY_COLUMNS) + [name for name in columns if name not in IDENTITY_COLUMNS]
    lines = [(f'LEGENDS - {laws.game_id} - through draw {table.draw}', None),
             ('How to read', ranking_reports.HEADLINE + ' ' + ranking_reports.NOT_SAID_WORDS),
             ('Ranks', rank_words(table)),
             ('The order of the rows', opening_words()),
             ('The colours', colour_words(laws)),
             ('The headline Z', ' '.join(words for words, _ in headline_lines(laws, table.tracks_with_scores))),
             ('Numbers in this workbook', NUMBERS_PRECISION_WORDS),
             ('TOP and WORST', ranking_reports.TOP_AND_WORST_WORDS),
             ('', ''), ('EVERY COLUMN OF THE RANKINGS SHEET, by its own heading, in the sheet\'s order (the CSV has '
                        'the same columns)', None)]
    lines += [(name, columns[name].words + '.') for name in in_sheet_order]
    hit_rate_columns = {column.name: column for column in hit_rates.columns()}
    lines += [('', ''), (f'THE {HIT_RATES_SHEET.upper()} SHEET (MR16): every column by its own heading, in the '
                         f'sheet\'s order', None),
              ('What it is', HIT_RATES_WORDS)]
    lines += [(f'{name} ({HIT_RATES_SHEET})', hit_rate_columns[name].words + '.') for name in
              list(HIT_RATE_IDENTITY) + [name for name in hit_rate_columns if name not in HIT_RATE_IDENTITY]]
    lines += method_legend_lines(methods)
    lines += detail_legend_lines(laws)
    lines += shading_legend_lines(laws, columns)
    lines += [('', ''), ('THE MEASURES: what each one computes', None)]
    for measure in measures.measures_of(laws):
        words = f'{measure.title}: {measure.meaning}'
        if measure.aliases:
            words += f' The same event is also named {", ".join(measure.aliases)}: one test.'
        lines.append((f'{measure.identity} (the measure)', words))
    lines += [('', ''), ('THE SORTS: each ordering of the tracks, with a worked example from its first ranked line',
                        None)]
    for sort in measures.sorts_of(laws):
        example = ' '.join(line.strip() for line in ranking_reports.worked_example(
            table, sort, table.placings[sort.identity]))
        lines.append((f'{sort.identity} (the sort)', f'{sort.title}. {example}'))
    lines += [('', ''), ('TAGS', None)]
    lines += [('', ' '.join(line.strip() for line in ranking_reports.wrapped(words)))
              for words in ranking_reports.tag_words()]
    lines += [('', ''), (f'THE {NUMBERS_SHEET[laws.game_id].upper()} SHEET', None)]
    lines += [('', words) for words in numbers_key(laws.game_id, laws.powerball is not None)]
    sheet = book.add_worksheet(LEGENDS_SHEET)
    write_lines(book, sheet, lines)
    sheet.set_column(0, 0, 34)
    sheet.set_column(1, 1, 120)


def qualification_words(game_id: str, division_number: int) -> str:
    """Which matches win a division, in words, worked from the game's own rule (evaluation.divisions): every
    combination of main matches and the other match is classified by divisions.division, and those that give
    this division are put into words. For example 'Division 7: 5 main numbers without the Powerball' for
    Powerball and 'Division 2: 6 main numbers and at least 1 supplementary number' for Oz Lotto."""
    powerball = game_id == divisions.POWERBALL
    possible, winning = {}, {}
    for main, other in divisions.classification_cells(game_id):
        won = divisions.division(game_id, main, other) if powerball else divisions.division(
            game_id, main, supplementary_matches=other)
        possible.setdefault(main, set()).add(other)
        if won == division_number:
            winning.setdefault(main, set()).add(other)
    parts = []
    for main in sorted(winning, reverse=True):
        others = winning[main]
        if others == possible[main]:
            parts.append(f'{main} main numbers')
        elif powerball:
            parts.append(f'{main} main numbers ' + ('and the Powerball' if others == {1} else 'without the Powerball'))
        elif others == {0}:
            parts.append(f'{main} main numbers and no supplementary number')
        elif others == possible[main] - {0}:
            parts.append(f'{main} main numbers and at least 1 supplementary number')
        else:
            parts.append(f'{main} main numbers and {" or ".join(str(n) for n in sorted(others))} supplementary numbers')
    return f'Division {division_number}: ' + '; or '.join(parts)


def rule_lines(game_id: str) -> list:
    """The game's rules for the Fair reference (A8.3; the reviewer's S4-C02): how a draw is made, what a ticket
    is, and which matches win each division, from the constants and the rule of evaluation.divisions."""
    pool, entry = divisions.MAIN_POOL[game_id], divisions.ENTRY_SIZE
    if game_id == divisions.POWERBALL:
        draw = (f'{entry} main numbers are drawn from a barrel of {pool} (1 to {pool}), and 1 Powerball from a '
                f'separate barrel of {divisions.PB_POOL} (1 to {divisions.PB_POOL}).')
        ticket = (f'{entry} main numbers and 1 Powerball. A main number is matched only against the main numbers '
                  f'drawn, and the Powerball only against the Powerball drawn.')
    else:
        draw = (f'{entry} main numbers are drawn from a barrel of {pool} (1 to {pool}), and then '
                f'{divisions.SUPP_COUNT} supplementary numbers from the {pool - entry} that remain.')
        ticket = (f'{entry} main numbers. A ticket has no supplementary numbers of its own: a supplementary match '
                  f'is one of the ticket\'s main numbers among the supplementary numbers drawn.')
    lines = [('THE RULES OF THE GAME', None), ('A draw', draw), ('A ticket', ticket),
             ('A prize', 'A ticket wins at most one division at a draw: the highest it qualifies for.')]
    lines += [('Wins', qualification_words(game_id, number))
              for number in range(1, divisions.DIVISION_COUNT[game_id] + 1)]
    return lines


def write_fair_reference(book, table, methods) -> None:
    """The Fair reference sheet: the game's rules, a table of its divisions (each one's chance a draw written out
    in full, "one in" and bits of surprise), luck's expectations a draw, what the tails and Z mean, and the
    yardsticks with their scopes."""
    laws = table.laws
    lines = [(f'FAIR REFERENCE - {laws.game_id}', None),
             ('What this is', 'What fair draws give, worked from the game\'s rules alone: nothing here is fitted to '
                              'any result.'),
             ('', '')] + rule_lines(laws.game_id) + [
             ('', ''), ('THE DIVISIONS: the chance a draw of each, for one ticket of seven numbers'
                        + (' and one Powerball' if laws.powerball is not None else ''), None)]
    # A table, one row a division, so that each column holds one kind of figure and can be read straight down.
    lines.append(list(DIVISION_TABLE_HEADINGS))
    for number, chance in enumerate(laws.division_chances, start=1):
        lines.append([f'Division {number}', (float(chance), CHANCE_FORMAT), (float(1 / chance), ONE_IN_FORMAT),
                      (laws.division_bits[number - 1], BITS_FORMAT)])
    any_prize = 1 - laws.no_prize
    lines += [['Any prize', (float(any_prize), CHANCE_FORMAT), (float(1 / any_prize), ONE_IN_FORMAT)],
              ('', ''), ('MR16: THE FAIR RATE OF EACH KIND OF SUCCESS, the same for every ticket', None),
              list(FAIR_RATE_HEADINGS)]
    for event in hit_rates.events_of(laws):
        chance = measures.binomial_chance(laws, event.measure)
        lines.append([event.identity, (float(chance), CHANCE_FORMAT), (float(1 / chance), ONE_IN_FORMAT),
                      event.title if event.new_test else f'{event.title}: the same test as {event.measure}'])
    lines += [('', ''), ('LUCK\'S EXPECTATIONS A DRAW', None),
              ('Main hits', float(laws.main_mean), EXPECTATION_FORMAT)]
    if laws.powerball is not None:
        lines.append(('Powerball hits', float(laws.powerball), EXPECTATION_FORMAT))
    lines += [('Prizes of any division', float(1 - laws.no_prize), EXPECTATION_FORMAT),
              ('Bits of surprise (MR1)', laws.expected_bits_a_draw, EXPECTATION_FORMAT)]
    for measure in measures.method_measures_of(laws):
        luck = method_reports.expected_of(laws, measure.identity)
        if luck is not None:
            lines.append((f'{measure.identity}: {measure.title}', float(luck), EXPECTATION_FORMAT))
        if measure.identity.startswith('MR11'):
            wins, losses, ties = method_reports.pair_chances_of(laws, measure.identity)
            lines += [(f'{measure.identity}: the chance a draw that TOP has more hits', float(wins), CHANCE_FORMAT),
                      (f'{measure.identity}: the chance a draw that WORST has more hits', float(losses),
                       CHANCE_FORMAT),
                      (f'{measure.identity}: the chance a draw of a tie', float(ties), CHANCE_FORMAT)]
    lines += [('MR10, MR10.BOTTOM', 'Luck\'s gain a draw depends on each method\'s own ties, so it is shown on '
                                    'the method\'s own row of the Methods sheet.'),
              ('', ''), ('THE TAILS AND Z', None)]
    lines += [(name, ranking_reports.CRITERION_WORDS[name] + '.') for name in ('P_up', 'P_lo', 'Z')]
    yard = measures.yardsticks(table.tracks_with_scores, table.tests_in_scope)
    tracks, tests = table.tracks_with_scores, table.tests_in_scope
    lines += [('', ''), ('THE YARDSTICKS: reference lines for the signed Z', None),
              ('Tracks with scores', tracks, COUNT_FORMAT),
              ('Distinct tests a track', measures.distinct_tests(laws), COUNT_FORMAT),
              ('Tests in scope', tests, COUNT_FORMAT),
              (f'Illustrative: the typical greatest of {tracks} ideal independent one-sided tests',
               yard['illustrative'], YARDSTICK_FORMAT),
              (f'This list: 0.05 shared over {tracks} tracks at one end', yard['list_one_end'], YARDSTICK_FORMAT),
              (f'This list: 0.05 shared over both ends ({2 * tracks})', yard['list_both_ends'], YARDSTICK_FORMAT),
              ('Methods with scores', methods.methods_with_scores, COUNT_FORMAT),
              ('Distinct tests a method', measures.distinct_method_tests(laws), COUNT_FORMAT),
              ('Tests with approximate figures', measures.approximate_method_tests(laws) * methods.methods_with_scores,
               COUNT_FORMAT),
              (f'The game: 0.05 shared over all {tests} tests (the tracks\' and the methods\') at both ends',
               yard['game_both_ends'], YARDSTICK_FORMAT),
              ('What they are', ranking_reports.STANDING_WORDS + ' The illustrative line is not an estimate for '
                                'these tracks, which depend on each other. '
                                + ranking_reports.approximate_words(laws, methods.methods_with_scores))]
    sheet = book.add_worksheet(FAIR_SHEET)
    write_lines(book, sheet, lines, across=len(FAIR_WIDTHS) - 1)
    for column, width in enumerate(FAIR_WIDTHS):
        sheet.set_column(column, column, width)


def number_columns(has_powerball: bool) -> list:
    """The columns of the numbers worksheet, in the owner's order (RAT-80 sections 3 and 4), each as (heading,
    group, index): group is 'separator', 'identity', 'title', 'readout', 'actual', 'actual_other', 'forecast',
    'forecast_other', 'division', 'next', 'next_other', 'status' or 'next_status'; index is the number's place in
    its group."""
    separator = [('', 'separator', 0)]
    columns = separator + [('Method ID', 'identity', 0), ('Method name', 'title', 0), ('Readout', 'readout', 0)]
    columns += separator + [(f'Actual {place}', 'actual', place - 1) for place in range(1, 8)]
    if has_powerball:
        columns.append(('Actual PB', 'actual_other', 0))
    else:
        columns += [(f'Supp {place}', 'actual_other', place - 1) for place in range(1, SUPPLEMENTARIES_DRAWN + 1)]
    columns += separator + [(f'Forecast {place}', 'forecast', place - 1) for place in range(1, 8)]
    if has_powerball:
        columns.append(('Forecast PB', 'forecast_other', 0))
    columns += separator + [('Division', 'division', 0)]
    columns += separator + [(f'Next {place}', 'next', place - 1) for place in range(1, 8)]
    if has_powerball:
        columns.append(('Next PB', 'next_other', 0))
    return columns + separator + [('Current status', 'status', 0), ('Next status', 'next_status', 0)]


def write_numbers(book, table) -> None:
    """The game's numbers worksheet (RAT-80): two bold heading rows, one row for each readout of each method,
    numbers as numbers, the matches of the current forecast and every prize won highlighted by fixed cell formats
    (no conditional formatting and no formula), both heading rows and the method's columns frozen, and the key
    underneath."""
    laws, records, draw = table.laws, table.records, table.draw
    game_id, has_powerball = laws.game_id, laws.powerball is not None
    actual_main, actual_others = actual_numbers(records.results, draw)
    rows = number_rows(records, draw, has_powerball)
    columns = number_columns(has_powerball)
    sheet = book.add_worksheet(NUMBERS_SHEET[game_id])
    centred = {'align': 'center', 'valign': 'vcenter'}
    heading = book.add_format({'bold': True, 'text_wrap': True, **centred})
    words = book.add_format({'valign': 'top'})
    wrapped = book.add_format({'valign': 'top', 'text_wrap': True})
    plain = {'actual': book.add_format({'bg_color': ACTUAL_FILL, **centred}),
             'forecast': book.add_format({'bg_color': FORECAST_FILL, **centred}),
             'next': book.add_format({'bg_color': NEXT_FILL, **centred}),
             'division': book.add_format(centred),
             'prize': book.add_format({'bg_color': PRIZE_FILL, 'bold': True, **centred})}
    highlight = {MAIN_MATCH: book.add_format({'bg_color': MAIN_MATCH_FILL, 'font_color': MAIN_MATCH_TEXT,
                                              'bold': True, **centred}),
                 SUPPLEMENTARY_MATCH: book.add_format({'bg_color': SUPPLEMENTARY_MATCH_FILL, 'bold': True,
                                                       'font_color': SUPPLEMENTARY_MATCH_TEXT, **centred})}

    def span(*groups) -> tuple:
        """(first column, last column) of the columns of some groups."""
        found = [index for index, (_, group, _) in enumerate(columns) if group in groups]
        return found[0], found[-1]

    # Heading row 1: the identifying text over the method's columns, and each group's draw number over the group.
    first, last = span('identity', 'title', 'readout')
    sheet.merge_range(0, first, 0, last, f'{game_id} Current Draw: {draw}    {game_id} Next Draw: {draw + 1}', heading)
    for groups, value in ((('actual', 'actual_other'), draw), (('forecast', 'forecast_other'), draw),
                          (('next', 'next_other'), draw + 1)):
        first, last = span(*groups)
        sheet.merge_range(0, first, 0, last, value, heading)
    sheet.write_string(0, span('division')[0], 'Won', heading)
    sheet.set_row(0, 32)
    # Heading row 2: each column's own short heading.
    for column, (name, group, _) in enumerate(columns):
        if group != 'separator':
            sheet.write_string(1, column, name, heading)

    def write_number(row: int, column: int, number, cell_format) -> None:
        """A number cell, or an empty cell of the same colour where there is no number to show."""
        if number is None:
            sheet.write_blank(row, column, None, cell_format)
        else:
            sheet.write_number(row, column, number, cell_format)

    for row_number, row in enumerate(rows, start=2):
        for column, (_, group, place) in enumerate(columns):
            if group in ('identity', 'readout', 'status', 'next_status'):
                sheet.write_string(row_number, column, row[group], wrapped if 'status' in group else words)
            elif group == 'title':
                sheet.write_string(row_number, column, row['title'], wrapped)
            elif group == 'actual':
                write_number(row_number, column, actual_main[place], plain['actual'])
            elif group == 'actual_other':
                write_number(row_number, column, actual_others[place], plain['actual'])
            elif group == 'division':         # a prize (a division that is not nought) is shaded
                write_number(row_number, column, row['division'], plain['prize' if row['division'] else 'division'])
            elif group in ('forecast', 'forecast_other'):
                main, other = row['forecast']
                barrel = MAIN_BARREL if group == 'forecast' else POWERBALL_BARREL
                number = (main[place] if main is not None else None) if group == 'forecast' else other
                kind = match_kind(barrel, number, actual_main, actual_others, has_powerball) \
                    if number is not None else None
                write_number(row_number, column, number, highlight[kind] if kind else plain['forecast'])
            elif group in ('next', 'next_other'):           # never highlighted: the next result is not shown
                main, other = row['next']
                number = (main[place] if main is not None else None) if group == 'next' else other
                write_number(row_number, column, number, plain['next'])
    for line_number, line in enumerate(numbers_key(game_id, has_powerball), start=len(rows) + 3):
        sheet.write_string(line_number, span('identity')[0], line, words)
    for column, (_, group, _) in enumerate(columns):
        longest = max([len(row[group]) for row in rows] + [10]) if group in ('identity', 'readout') else 0
        width = {'separator': SEPARATOR_WIDTH, 'title': NAME_WIDTH, 'status': STATUS_WIDTH,
                 'next_status': STATUS_WIDTH, 'identity': longest + 2, 'readout': longest + 2,
                 'division': NUMBER_WIDTH + 3}.get(group, NUMBER_WIDTH + (3 if 'other' in group else 0))
        sheet.set_column(column, column, width)
    sheet.freeze_panes(2, span('readout')[1] + 1)


def workbook_bytes(table, methods) -> bytes:
    """The workbook of a table's draw, as the bytes of an .xlsx file.

    table: the ranking_reports.Table of the draw, with its game's records.  methods: the draw's
    method_table.MethodTable.
    Returns the file's bytes; the same records and settings give the same bytes.
    Refuses: ImportError if XlsxWriter is not in the tree's Python (the caller says what to do); WorkbookFault if
    the records do not hold what the numbers worksheet needs.
    """
    import xlsxwriter                       # here, so that a tree without it still makes every other report
    buffer = io.BytesIO()
    book = xlsxwriter.Workbook(buffer, {'in_memory': True, 'strings_to_numbers': False,
                                        'strings_to_formulas': False, 'strings_to_urls': False})
    book.set_properties({'title': f'Rankings - {table.laws.game_id} - through draw {table.draw}',
                         'created': FIXED_CREATED,
                         'comments': 'A descriptive order. It selects nothing. No formula: every cell is a value.'})
    if (methods.laws.game_id, methods.draw) != (table.laws.game_id, table.draw):
        raise WorkbookFault(f'{table.laws.game_id} draw {table.draw}: the method table given is of '
                            f'{methods.laws.game_id} draw {methods.draw}. The reporting part is at fault; report it.')
    write_at_a_glance(book, table)
    write_rankings(book, table)
    write_methods(book, methods)
    write_hit_rates(book, table)
    write_legends(book, table, methods)
    write_fair_reference(book, table, methods)
    write_numbers(book, table)
    write_draw_details(book, table, methods)
    book.close()
    return buffer.getvalue()
