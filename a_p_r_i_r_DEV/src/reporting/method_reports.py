"""The method table's files: its CSV, the CSV's companion text, and a text report for each method sort switched on.

What this file is for
    reporting/method_table.py works out one row a method (MR5, MR5.FROZEN, MR10, MR10.BOTTOM, MR11). This file
    writes them out, as ranking_reports.py writes the track table: one shared list of columns, each with its
    group, kind and words, from which the CSV's header, its companion text, the workbook's Methods sheet and its
    Legends are all made; and a text report for each method sort with a text file, with the same introduction,
    yardsticks and legend (with a worked example from its first ranked line) as every text report.

    The words keep what was agreed: MR5 and MR10 (both ends) are approximate, normal figures, not calibrated, and
    a line one of them crosses is a description; R3's simulation reference for them is not built (RAT-92 2.1,
    P2-D03, P2-D05). The yardsticks of a method list count its methods, and the game's line counts every test of
    the game, the tracks' and the methods' (RAT-92 section 7).

Which part of the design it carries out
    The phase 2 design, RAT-92 (doc/Predictive_Randomness_Reporting_Phase_2_Addition_v0_3.md), sections 2.3 to 2.6,
    3 (the method table's files) and 7; RAT-74 A7 (the yardsticks) and A8 (the reports).

Which of the project's own modules it uses
    reporting.method_table     the method table, its figures and words
    reporting.measures         the method measures and sorts, the yardsticks
    reporting.ranking_reports  Column, the kinds of value, the cells, the wrapping and the shared words
    reporting.printouts        preamble, as_table: the lines every report begins with, and a table as text
    evaluation.divisions       the barrels' sizes, for luck's figures a draw on the Fair reference

What uses it
    reporting/report_job.py, reporting/workbook.py, the tests.
"""
from __future__ import annotations

import csv
import io
from fractions import Fraction

from evaluation import divisions
from reporting import fair_laws, measures, method_table, ranking_reports
from reporting.measures import BY_RATE, BY_TOTAL, BY_Z
from reporting.printouts import as_table, preamble
from reporting.ranking_reports import (CHANCE, CORE_GROUP, COUNT, FIGURE, LOG, SIGMA, WORDS, Column, number_text,
                                       signed_text, tail_text, wrapped, z_text)

# What the method table's words say of an approximate figure, wherever one is shown.
APPROXIMATE_NOTE = ('Approximate: a normal figure, not calibrated. R3\'s simulation reference for it is not built. '
                    'A line it crosses is a description, not a crossing.')
# What every method report says of the unit.
UNIT_WORDS = ('One row a method: these measures belong to the method\'s whole ranking, or to its TOP and WORST '
              'pair, not to one ticket, so a method is never counted twice. Each method is measured over its own '
              'scored draws, at each of which both its tickets were scored.')


def file_name(game_id: str, draw: int) -> str:
    """The method CSV of a draw, for example 'rankings/d01593/rank_POWERBALL_d01593_methods.csv'."""
    return f'{ranking_reports.draw_folder(draw)}/rank_{game_id}_d{draw:05d}_methods.csv'


def columns_name(game_id: str) -> str:
    """The companion text of a game's method CSVs, for example 'rank_POWERBALL_methods_csv_columns.txt'."""
    return f'rank_{game_id}_methods_csv_columns.txt'


# The parts of a method measure's columns, as (the column's last part, kind, words).
FIGURE_PARTS = (
    ('observed_a_draw', FIGURE, 'the method\'s figure a draw: for MR5 the mean rank of the numbers drawn, for '
                                'MR5.FROZEN their mean frozen place, for MR10 and MR10.BOTTOM the mean gain, for '
                                'MR11 the mean of TOP\'s hits less WORST\'s'),
    ('expected_a_draw', FIGURE, 'luck\'s figure a draw beside it (for MR10 worked from the method\'s own ties)'),
    ('excess', FIGURE, 'the total above luck in the favourable direction (a lower rank or place, a greater gain, '
                       'more TOP wins than WORST wins): the second key of its Z sort'),
    ('kind', WORDS, '"exact" (MR5.FROZEN, MR11), "bound" (an exact law whose tail lies below what ordinary '
                    'arithmetic holds reliably: only bounds of it are known) or "approximate" (MR5, MR10, '
                    'MR10.BOTTOM: a normal figure, not calibrated)'),
    ('P_up_low', CHANCE, 'P_up, the chance under fair draws of a result at least as favourable, the observed '
                         'included: its lower bound (the same as its upper bound for an exact figure; "-" where '
                         'only an upper bound is known, and for an approximate figure)'),
    ('P_up_high', CHANCE, 'the upper bound of P_up: for a bound, the conservative bound itself'),
    ('log_P_up_low', LOG, 'the natural logarithm of P_up_low'),
    ('log_P_up_high', LOG, 'the natural logarithm of P_up_high'),
    ('P_lo_low', CHANCE, 'P_lo, the chance under fair draws of a result at least as unfavourable, the observed '
                         'included: its lower bound'),
    ('P_lo_high', CHANCE, 'the upper bound of P_lo'),
    ('log_P_lo_low', LOG, 'the natural logarithm of P_lo_low'),
    ('log_P_lo_high', LOG, 'the natural logarithm of P_lo_high'),
    ('Z_low', SIGMA, 'the signed Z, positive in the favourable direction, or its lower bound ("-inf" where it is '
                     'unbounded below). For an exact figure from its two tails; for an approximate one the normal '
                     'figure (total above luck over its fair spread), the same in both columns'),
    ('Z_high', SIGMA, 'the upper bound of the signed Z ("inf" where it is unbounded above); the same as Z_low for '
                      'an exact or approximate figure. A bound is placed in its sorts by its finite end'),
    ('Z_note', WORDS, 'why Z is "-" where it is ("no variance: every number was scored equally"; "no paired '
                      'scored draw"); "-" otherwise'))
# The extra columns of MR11.
PAIR_PARTS = (('top_wins', COUNT, 'the draws at which TOP\'s ticket had more hits than WORST\'s'),
              ('worst_wins', COUNT, 'the draws at which WORST\'s ticket had more hits than TOP\'s'),
              ('ties', COUNT, 'the draws at which both had as many hits; left out of the sign test'))


def fixed_columns() -> list:
    """The columns of the method CSV before the measures' own, as (name, kind, words)."""
    return [
        ('game', WORDS, 'the game, POWERBALL or OZLOTTO; the same on every row'),
        ('draw', COUNT, 'the draw the report runs to, by the game\'s own draw number; the same on every row'),
        ('tree_role', WORDS, 'the tree that made the report: DEV, QA or PROD'),
        ('methods', COUNT, 'how many methods the file holds: its rows'),
        ('methods_with_scores', COUNT, 'how many of them have at least one scored draw'),
        ('tests_a_method', COUNT, 'how many distinct tests against luck one method has in this table (10 for '
                                  'Powerball, 5 for Oz Lotto; the approximate ones counted)'),
        ('tests_in_scope', COUNT, 'every distinct test of the game, the tracks\' and the methods\', for every track '
                                  'and method with a scored draw: the count the game\'s yardstick is shared over'),
        ('approximate_tests', COUNT, 'how many of those tests have approximate figures (MR5, MR10 and MR10.BOTTOM, '
                                     'each barrel, of every method with a scored draw): a line crossed by one of '
                                     'them is a description, not a crossing'),
        ('yardstick_illustrative', SIGMA, 'for that many ideal independent one-sided tests as there are methods '
                                          'with scores, the typical greatest Z: an illustration, not an estimate for '
                                          'these methods, which depend on each other'),
        ('yardstick_list_one_end', SIGMA, '0.05 shared over the methods with scores at one end, as a Z'),
        ('yardstick_list_both_ends', SIGMA, 'the same shared over both ends'),
        ('yardstick_game_both_ends', SIGMA, '0.05 shared over every test of the game at both ends'),
        ('line', WORDS, 'the method and variant'),
        ('scored', COUNT, 'n: the method\'s scored draws up to the report\'s draw (both its tickets scored at each)'),
        ('first_scored', COUNT, 'its first scored draw'),
        ('last_scored', COUNT, 'its last scored draw'),
        ('expected_targets', COUNT, 'its expected targets from its declaration to the report\'s draw'),
        ('missing', COUNT, 'expected targets without a score'),
        ('missing_reasons', WORDS, 'why, with how many of each; "-" if none'),
        ('grid_tag', WORDS, '"grid as declared", or "selection unverified" when an expected target has no score; '
                            'the figures are shown either way'),
        ('low_n', WORDS, 'yes for fewer than 30 scored draws'),
        ('retired_from', COUNT, 'the draw it is retired from, if that is at or before the report\'s draw; "-" if not'),
        ('retired_reason', WORDS, 'why; "-" if not retired'),
        ('top_main_hits', COUNT, 'its TOP ticket\'s main hits, in total, for context'),
        ('worst_main_hits', COUNT, 'its WORST ticket\'s main hits, in total, for context'),
        ('tags', WORDS, 'its tags, as its tracks have them')]


def columns(laws) -> list:
    """Every column of a game's method CSV and Methods sheet, in the file's order: the fixed columns, then each
    measure's own columns together, its figures and then the rank and tags of each of its sorts."""
    found = [Column(name, CORE_GROUP, kind, words) for name, kind, words in fixed_columns()]
    sorts = measures.method_sorts_of(laws)
    for measure in measures.method_measures_of(laws):
        parts = list(FIGURE_PARTS) + (list(PAIR_PARTS) if measure.identity.startswith('MR11') else [])
        found += [Column(f'{measure.identity}.{part}', measure.identity, kind,
                         f'{measure.identity} ({measure.title}): {words}') for part, kind, words in parts]
        for sort in sorts:
            if sort.measure == measure.identity:
                found += [Column(f'{sort.identity}.rank', measure.identity, COUNT,
                                 f'the sort {sort.identity} ({sort.title}): the method\'s competition rank (1, 1, 3; 1 '
                                 f'is first in the sort\'s order); "-" where it is undefined for the method'),
                          Column(f'{sort.identity}.tags', measure.identity, WORDS,
                                 f'the sort {sort.identity} ({sort.title}): "provisional key" where the method is '
                                 f'placed by one end of a bound; "-" otherwise')]
    return found


def figure_cells(figure, extra: bool) -> list:
    """The values of one method measure of one method, in the order of FIGURE_PARTS (and PAIR_PARTS)."""
    if figure is None:
        return [None] * (len(FIGURE_PARTS) + (len(PAIR_PARTS) if extra else 0))
    tails = figure.tails
    cells = [figure.observed, figure.expected, figure.excess, figure.kind if tails is None else tails.kind]
    if tails is not None:                   # both ends of each tail, as the track table keeps them
        for low, high in ((tails.log_up_low, tails.log_up_high), (tails.log_lo_low, tails.log_lo_high)):
            low_p, low_log = ranking_reports.chance_and_log(low, tails.kind, False)
            high_p, high_log = ranking_reports.chance_and_log(high, tails.kind, True)
            cells += [low_p, high_p, low_log, high_log]
        cells += list(tails.signed_z_bounds) if figure.z is not None else [None, None]
    else:
        cells += [None] * 8 + [figure.z, figure.z]
    cells += [figure.undefined or '-']
    if extra:
        cells += [figure.extra.get(name) for name, _, _ in PAIR_PARTS]
    return cells


def values(table) -> tuple:
    """Every value of the method table of a draw, made once for the CSV and the Methods sheet.

    Returns (header, rows): the column names and one row a method, in method order. Refuses (ValueError) a row
    whose values do not match the columns.
    """
    laws, records = table.laws, table.records
    header = [column.name for column in columns(laws)]
    sorts = measures.method_sorts_of(laws)
    by_index = {sort.identity: {p.row_index: p for p in table.placings[sort.identity]} for sort in sorts}
    yard = measures.yardsticks(table.methods_with_scores, table.tests_in_scope)
    common = [laws.game_id, table.draw, records.role, len(table.methods), table.methods_with_scores,
              measures.distinct_method_tests(laws), table.tests_in_scope,
              measures.approximate_method_tests(laws) * table.methods_with_scores] + [
        yard[key] for key in ('illustrative', 'list_one_end', 'list_both_ends', 'game_both_ends')]
    rows = []
    for index, method in enumerate(table.methods):
        top = method.top
        cells = common + [top.identity, top.scored_count, top.first_scored_draw, top.last_scored_draw,
                          top.expected_count, top.missing_count,
                          '; '.join(f'{reason} x{times}' for reason, times in top.missing_by_reason) or '-',
                          top.grid_tag, 'yes' if top.low_n else 'no', top.retired_from_draw,
                          top.retired_reason or '-', top.main_hits if top.scored_count else None,
                          method.worst_main_hits if top.scored_count else None, '; '.join(top.tags) or '-']
        for measure in measures.method_measures_of(laws):
            cells += figure_cells(method.figures.get(measure.identity), measure.identity.startswith('MR11'))
            for sort in sorts:
                if sort.measure == measure.identity:
                    placing = by_index[sort.identity][index]
                    cells += [placing.rank, '; '.join(placing.tags) or '-']
        if len(cells) != len(header):           # the columns and the cells are made apart: they must agree
            raise ValueError(f'{laws.game_id} draw {table.draw}: a method row of {len(cells)} values under '
                             f'{len(header)} columns. The reporting part is at fault; report it.')
        rows.append(cells)
    return header, rows


def csv_report(table) -> str:
    """The method CSV of the table's draw: its column names, then one row a method; no prose rows."""
    header, rows = values(table)
    out = io.StringIO()
    writer = csv.writer(out, lineterminator='\n')
    writer.writerow(header)
    writer.writerows([ranking_reports.csv_cell(value) for value in row] for row in rows)
    return out.getvalue()


def columns_text(laws) -> str:
    """The companion text of a game's method CSVs: what the table is, its measures, and every column by its own
    name, in the file's order. One for the game."""
    lines = [f'THE COLUMNS OF THE METHOD CSV - {laws.game_id}', '']
    lines += wrapped(f'This file explains every column of rankings/d<draw>/rank_{laws.game_id}_d<draw>_methods.csv. '
                     f'Each of those files holds one row for each method, as it stood at the draw the file runs to. '
                     f'The first line is the column names; there are no other lines of words.') + ['']
    lines += wrapped(UNIT_WORDS) + ['']
    lines += wrapped('How to read it: every figure is a description of history, looked back on. '
                     + ranking_reports.HEADLINE + ' ' + APPROXIMATE_NOTE + ' Never average sigmas, ranks or '
                     'chances across methods or lists.') + ['']
    lines.append('THE MEASURES')
    for measure in measures.method_measures_of(laws):
        lines += wrapped(f'{measure.identity} ({measure.title}): {measure.meaning}', '  ')
    lines += ['', 'EVERY COLUMN, by its own name, in the file\'s order']
    group = None
    for column in columns(laws):
        if column.group != group:
            group = column.group
            lines += ['', 'The columns of the file and of the method:' if group == CORE_GROUP
                      else f'The columns of {group}:']
        lines += wrapped(f'{column.name}: {column.words}.', '  ')
    lines += [''] + wrapped('Values: numbers in full precision; "-" for a value that is undefined (never nought); '
                            '"inf" and "-inf" for an unbounded end; yes and no.')
    return '\n'.join(lines) + '\n'


# ---------------------------------------------------------------- the text reports

def tag_lines() -> list:
    """Every tag a method report can show, for its legend: the track reports' own words, with "order not
    resolved" and "provisional key" said of a method's bound (a method figure is never a bracket)."""
    lines = ['Tags:']
    for words in ranking_reports.tag_words():
        if words.startswith(measures.ORDER_NOT_RESOLVED):
            words = (f'{measures.ORDER_NOT_RESOLVED}: the method\'s figure is a bound that overlaps another '
                     f'method\'s; their order is not resolved.')
        if words.startswith(measures.PROVISIONAL_KEY):
            words = f'{measures.PROVISIONAL_KEY}: the method is placed by the finite end of its bound.'
        lines += wrapped(words, '  ')
    return lines


def figure_text(figure, pair: bool = False) -> list:
    """The criterion's columns of one method in a text report: its figure a draw, luck's, both tails (exact
    figures, with a bound shown as a bound) and Z; for MR11 (pair) also TOP's wins, WORST's wins and the ties."""
    if figure is None:
        return ['-'] * (8 if pair else 5)
    if figure.tails is not None:
        tails = figure.tails
        p_up = tail_text(tails.log_up_low, tails.log_up_high, tails.kind)
        p_lo = tail_text(tails.log_lo_low, tails.log_lo_high, tails.kind)
        z = z_text(*tails.signed_z_bounds) if figure.z is not None else '-'
    else:
        p_up = p_lo = '-'
        z = f'{figure.z:+.2f} (approx.)' if figure.z is not None else '-'
    cells = [number_text(figure.observed, 4), number_text(figure.expected, 4), p_up, p_lo, z]
    if pair:
        cells = cells[:2] + [figure.extra[name] for name, _, _ in PAIR_PARTS] + cells[2:]
    return cells


def yardstick_lines(table, sort, ranked: int, approximate: bool) -> list:
    """The yardsticks of a method report (A7), each with its scope, from what is actually in scope."""
    lines = []
    if sort.kind != BY_Z:
        lines += wrapped('This list is a description, not an additional test. The reference lines below are those '
                         'of the method Z sorts of this game, given so that its Z columns can be read.')
    if not ranked:
        return lines + ['Yardsticks: no method is ranked, so no reference line is stated.']
    lines_of = measures.yardsticks(ranked, table.tests_in_scope)
    lines.append(f'Yardsticks (reference lines for the signed Z; methods ranked in this list: {ranked}):')
    lines += wrapped(f'Illustrative: for {ranked} ideal independent one-sided tests the first is typically near '
                     f'{lines_of["illustrative"]:+.2f}. It is not an estimate for these methods, which depend on '
                     f'each other.', '  ')
    lines += wrapped(f'Conditional reference for this list: 0.05 shared over its {ranked} methods at one end is '
                     f'{lines_of["list_one_end"]:+.2f}; over both ends ({2 * ranked}) '
                     f'{lines_of["list_both_ends"]:+.2f}.', '  ')
    lines += wrapped(f'Conditional reference for the game: 0.05 shared over every distinct test of every measure '
                     f'computed for {table.laws.game_id}, the tracks\' and the methods\' ({table.tests_in_scope} '
                     f'tests), at both ends: {lines_of["game_both_ends"]:+.2f}.', '  ')
    lines += wrapped(ranking_reports.approximate_words(table.laws, table.methods_with_scores), '  ')
    if approximate:
        lines += wrapped(APPROXIMATE_NOTE, '  ')
    lines += wrapped(ranking_reports.STANDING_WORDS, '  ')
    return lines


def worked_example(table, sort, placings) -> list:
    """A worked example from the first ranked line of a method report, with its actual reference."""
    first = next((placing for placing in placings if placing.rank is not None), None)
    if first is None:
        return ['Worked example: no method has an applicable value.']
    method = table.methods[first.row_index]
    figure = method.figures[sort.measure]
    who = f'{method.top.identity}, the first ranked line, over {method.top.scored_count} scored draws'
    if sort.kind == BY_RATE:
        above = signed_text(figure.observed - figure.expected, 4)
        return wrapped(f'Worked example: {who}: a gain of {number_text(figure.observed, 4)} a draw, against '
                       f'luck\'s {number_text(figure.expected, 4)}: {above} a draw above luck.')
    if sort.kind == BY_TOTAL:
        return wrapped(f'Worked example: {who}: {number_text(figure.observed, 4)} a draw, against luck\'s '
                       f'{number_text(figure.expected, 4)}.')
    if figure.tails is None:
        return wrapped(f'Worked example: {who}: total above luck {signed_text(figure.excess, 3)}, over its fair '
                       f'spread, gives Z = {figure.z:+.2f}. {APPROXIMATE_NOTE}')
    tails = figure.tails
    luck = ranking_reports.tail_luck(tails, 'at least as favourable', 'at least as unfavourable', 'method')
    if luck is None:
        return wrapped(f'Worked example: {who}: neither tail is below a half, so its signed Z is 0.')
    reference = 'exact' if tails.kind == fair_laws.EXACT else 'a bound of an exact law'
    return wrapped(f'Worked example: {who}: {luck}; that is Z = {z_text(*tails.signed_z_bounds)} (its reference '
                   f'is {reference}).')


def text_report(table, sort, text_sorts) -> str:
    """The text report of one method sort through the table's draw.

    sort: the method Sort it is ordered by.  text_sorts: the method sorts with a text file, each a rank column.
    Returns the text (lines ending LF; the writer makes them CRLF).
    """
    laws, placings = table.laws, table.placings[sort.identity]
    measure = next(m for m in measures.method_measures_of(laws) if m.identity == sort.measure)
    approximate = any(method.figures.get(sort.measure) is not None
                      and method.figures[sort.measure].kind == method_table.APPROXIMATE_WORDS
                      for method in table.methods)
    by_index = {s.identity: {p.row_index: p for p in table.placings[s.identity]} for s in text_sorts}
    pair = sort.measure.startswith('MR11')
    headings = (['#', 'line', 'scored', 'first', 'last', 'missing', 'TOP hits', 'WORST hits', 'a draw',
                 'luck a draw'] + (['TOP wins', 'WORST wins', 'ties'] if pair else []) + ['P_up', 'P_lo', 'Z', 'tags']
                + [s.identity for s in text_sorts])
    rows = []
    for placing in placings:
        method = table.methods[placing.row_index]
        top = method.top
        rows.append([placing.rank if placing.rank is not None else '-', top.identity, top.scored_count,
                     top.first_scored_draw or '-', top.last_scored_draw or '-', top.missing_count,
                     top.main_hits if top.scored_count else '-',
                     method.worst_main_hits if top.scored_count else '-']
                    + figure_text(method.figures.get(sort.measure), pair)
                    + ['; '.join(top.tags + placing.tags)]
                    + [ranking_reports.rank_text(by_index[s.identity][placing.row_index]) for s in text_sorts])
    ranked = sum(1 for placing in placings if placing.rank is not None)
    title = f'METHOD RANKING - {laws.game_id} - through draw {table.draw} - {sort.identity}: {sort.title}'
    lines = preamble(table.records, title, table.draw, len(table.methods))
    lines.append(ranking_reports.HEADLINE)
    lines += wrapped(f'Each method as it stood at draw {table.draw}, ordered by {sort.title} ({sort.identity}). '
                     + UNIT_WORDS + ' Every forecast used earlier draws only. This is a look back over history.')
    lines.append(f'Methods shown: {len(placings)}; ranked: {ranked}; not ranked: {len(placings) - ranked} (listed '
                 f'last).')
    lines += yardstick_lines(table, sort, ranked, approximate)
    legend = ['', 'LEGEND', '']
    legend += wrapped('#: the place in this list (a competition rank: 1, 1, 3; "-" for a method the sort does not '
                      'rank). line: the method and variant. scored, first, last, missing: its scored draws, the first '
                      'and last, and expected targets without a score. TOP hits, WORST hits: each ticket\'s main hits '
                      'in total, for context. a draw, luck a draw: the criterion\'s figure a draw and luck\'s. '
                      + ('TOP wins, WORST wins, ties: the paired draws at which TOP\'s ticket had more hits, WORST\'s '
                         'had more, and both had as many (ties are left out of the sign test). ' if pair else '')
                      + 'P_up, P_lo: an exact figure\'s two tails (P_up the favourable end; "<1e-290" for a tail '
                      'known only to lie below that); "-" for an approximate one. Z: the signed Z, positive in the '
                      'favourable direction (">= +x" where only a bound is known). Then one rank column for each '
                      'method sort with a text file.')
    legend += ['', f'The criterion: {sort.identity}, {sort.title}.']
    legend += wrapped(f'{measure.identity} ({measure.title}): {measure.meaning}', '  ')
    if sort.kind == BY_Z:
        legend += wrapped('Greatest Z first; ties on Z are ordered by the total above luck; a rank is shared only '
                          'by a true tie (equal keys of exact figures; for a bound, the same law and the same '
                          'observed total).', '  ')
    legend += [''] + worked_example(table, sort, placings)
    legend += [''] + wrapped(ranking_reports.TOP_AND_WORST_WORDS)
    legend += [''] + tag_lines()
    legend += [''] + wrapped(ranking_reports.NOT_SAID_WORDS)
    return '\n'.join(lines + [''] + as_table(headings, rows) + legend) + '\n'


def expected_of(laws, measure: str):
    """Luck's figure a draw of a method measure where it is the same for every method (MR5, MR5.FROZEN, MR11), for
    the Fair reference; None for MR10, whose luck depends on the method's ties. For example 18 for MR5.MAIN in
    Powerball."""
    if measure.startswith('MR11'):
        return Fraction(0)
    if measure.startswith('MR5'):
        size = divisions.PB_POOL if measure.endswith('.PB') else divisions.MAIN_POOL[laws.game_id]
        return Fraction(size + 1, 2)
    return None


def pair_chances_of(laws, measure: str) -> tuple:
    """For MR11 of a barrel, the chances under fair draws at one draw that TOP's ticket has more hits than WORST's,
    that WORST's has more, and of a tie (exact): for the Fair reference. A Powerball ticket holds one number of the
    Powerball barrel, a main ticket seven of the main barrel."""
    if measure.endswith('.PB'):
        return method_table.top_against_worst_chances(divisions.PB_POOL, 1)
    return method_table.top_against_worst_chances(divisions.MAIN_POOL[laws.game_id], divisions.ENTRY_SIZE)
