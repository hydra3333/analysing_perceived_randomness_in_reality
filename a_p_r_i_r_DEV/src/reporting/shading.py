"""The shading of a Z: one fixed rule that marks how far each figure stands from luck, and the words under a table.

What this file is for
    The Rankings, Methods and At a glance sheets show a signed Z for every test of every track and method. This
    file decides, for each one, how it is shown, by one fixed rule stated in advance (amendment A1, RAT-95,
    section 2), and writes the plain lines that stand under each shaded table: the key, the count of shaded
    figures beside a reference for scale, each bold or blue figure in words, and what a shade might mean.

    The rule looks at one figure and nothing else, so nothing is forced: a sheet where nothing stands out has no
    shading. A figure's magnitude is taken conservatively: an exact figure by its absolute value; a bracket or a
    bound by its end nearer nought; an interval that straddles nought is nought (it has no direction). Every
    comparison is made on the unrounded figure.

        magnitude 2 or more        pale tan
        2.5 or more                tan
        3 or more                  deep tan and bold
        a valid crossing           blue and bold, in place of the tan

    A valid crossing: an exact law (an exact figure, a bound of an exact law, or MR1's or MR12's bracket) whose whole
    interval lies beyond the game's both-ends yardstick in one direction, of a track or method tagged "grid as
    declared". The approximate figures (MR5, MR10, MR10.BOTTOM) are in italics, are never blue, and are not
    shaded at all for a method with fewer than 30 scored draws. A figure is counted once, however many cells
    show it (its two Z-bound cells take one shade).

Which part of the design it carries out
    Amendment A1 of the phase 2 design, RAT-95 (doc/Predictive_Randomness_Reporting_Phase_2_Amendment_A1_v0_2.md),
    sections 2.1 to 2.5 and 6, with the reviewer's clarifications S4-C01 to S4-C03 (decision log entry 496). MR12
    (the phase 3 amendment, RAT-105, section 5) is shaded by the same rule, its bracket as MR1's.

Which of the project's own modules it uses
    reporting.measures         the registry of measures, the yardsticks
    reporting.fair_laws        the kinds of tails (exact, bracket, bound)
    reporting.ranking_reports  z_text, wrapped: the shared ways of writing a Z and words
    reporting.track_table      the grid tags and the readouts

What uses it
    reporting/workbook.py, and the tests.
"""
from __future__ import annotations

import math
from dataclasses import dataclass

from reporting import measures
from reporting.fair_laws import BOUND, BRACKET, EXACT
from reporting.ranking_reports import z_text
from reporting.track_table import GRID_AS_DECLARED

# The marks of the rule, least first: a magnitude at or above the first is pale tan, the second tan, the third deep
# tan and bold (A1 2.2; the owner's D1).
MARKS = (2.0, 2.5, 3.0)
# The fills of the three shades and of blue. Tan is the colour of the shading alone in the workbook.
SHADE_FILLS = {1: '#F6EBDA', 2: '#EBCFA3', 3: '#D9A960'}
BLUE_FILL = '#9DC3E6'
# The most bold and blue figures listed in words under a table, strongest first; the rest are counted.
LISTED_AT_MOST = 10
# How far an ideal standard-normal figure stands at each mark or beyond, either way: the reference for scale
# beside each count (an illustration, never a calibrated expectation; the reviewer's S4-C01).
REFERENCE_CHANCES = tuple(math.erfc(mark / math.sqrt(2.0)) for mark in MARKS)
# Which way a figure points, in words, by measure (A1 2.5): (positive, negative).
DIRECTIONS = {
    'MR1': ('rarer prizes than luck gives', 'commoner prizes than luck gives'),
    'MR4': ('more prizes of this kind than luck gives', 'fewer prizes of this kind than luck gives'),
    'MR7': ('more hits than luck gives', 'fewer hits than luck gives'),
    'MR12': ('more surprising main hits than luck gives', 'less surprising main hits than luck gives'),
    'MR8': ('a longer run of draws with 3 or more main hits than luck gives',
            'a shorter longest run than luck gives (not by itself inverse skill)'),
    'MR16': ('more such draws than luck gives', 'fewer such draws than luck gives'),
    'MR17': ('more hits than luck gives', 'fewer hits than luck gives'),
    'MR5': ('the numbers drawn stood nearer the top of its ranking', 'the numbers drawn stood nearer the foot of its '
                                                                     'ranking'),
    'MR10': ('the numbers drawn stood nearer the very top of its ranking', 'the numbers drawn stood further from the '
                                                                           'very top of its ranking'),
    'MR10.BOTTOM': ('the numbers drawn stood nearer the very foot of its ranking: an inverse placement',
                    'the numbers drawn stood further from the very foot of its ranking'),
    'MR11': ('its TOP ticket won more of the paired draws than its WORST ticket',
             'its WORST ticket won more of the paired draws than its TOP ticket')}
# The words of a figure's kind, in the lines under a table.
KIND_WORDS = {EXACT: 'exact', BOUND: 'a bound of an exact law', BRACKET: 'a bracket of two exact bounds'}
APPROXIMATE = 'approximate'

# The plain words the shaded tables carry (A1 section 6; the reviewer's correction of 6C, entry 498).
KEY_WORDS = ('What the shading means. Each Z says how far a figure stands from what luck gives: 0 is exactly luck. '
             'Pale tan: 2 or more from nought, either way. Tan: 2.5 or more. Deep tan and bold: 3 or more. Blue and '
             'bold: beyond the game\'s yardstick (the strictest line in these reports), on an exact or safely '
             'bounded figure of a method or track whose draws were fixed in advance (grid as declared). A bracket '
             'or a bound is judged by its end nearer nought. Italics mark an approximate figure (MR5, MR10, '
             'MR10.BOTTOM): a description, never blue, and not shaded for a method with fewer than 30 scored draws.')
REFERENCE_WORDS = ('Each "for scale" count is an illustration for scale: what that many ideal, independent standard-'
                   'normal figures would give. It is not a calibrated expectation for this collection of exact '
                   'discrete, approximate and selection-unverified figures, which depend on one another.')
SCALE_WORDS = ('How busy should this be? Even if every method were pure luck, some figures would be shaded: the '
               'reference beside each count is what that many ideal, independent figures would give, for scale. These '
               'figures are not independent (a method\'s measures are views of one ranking; a track\'s are worked from '
               'the same hits), so the count seen can swing well away from the reference without meaning anything. '
               'No chance is put on a count.')
MEANING_WORDS = ('Most shaded figures are luck. The direction of a shaded figure depends on the measure concerned. If '
                 'the relationship were genuine, it might reveal predictive or inverse-predictive information. Read '
                 'the figure according to its measure\'s definition. Before reading anything into one, ask: is it '
                 'exact? Does the method\'s other barrel, or its TOP against WORST, point the same way? On the Draw '
                 'detail sheet, did it build steadily or come in one streak? These reports look back over the same '
                 'history at every draw, and the methods were designed with that history in view: a shade is a place '
                 'to look, not a finding.')


@dataclass(frozen=True)
class Shade:
    """How one Z is shown: level 0 (plain) to 3 (deep tan and bold); blue for a valid crossing; approximate for
    italics."""
    level: int
    blue: bool
    approximate: bool

    def properties(self) -> dict:
        """The cell properties of this shade, for XlsxWriter: a fill, bold and italic as the rule has them; {} for
        a plain exact figure."""
        found = {}
        if self.blue:
            found.update(bg_color=BLUE_FILL, bold=True)
        elif self.level:
            found['bg_color'] = SHADE_FILLS[self.level]
            if self.level == len(MARKS):
                found['bold'] = True
        if self.approximate:
            found['italic'] = True
        return found


@dataclass(frozen=True)
class Shaded:
    """One figure eligible for shading, for the lines under its table.

    who: the track ('E_901/A TOP') or the method ('E_901/A').  measure, title: the measure and its words.
    low, high: the bounds of its signed Z (equal for an exact or approximate figure).  kind: EXACT, BOUND,
    BRACKET or APPROXIMATE.  scored: its scored draws.  shade: its Shade.
    """
    who: str
    measure: str
    title: str
    low: float
    high: float
    kind: str
    scored: int
    shade: Shade


def magnitude(low: float, high: float) -> float:
    """How far a figure stands from nought, conservatively: the end of its interval nearer nought, or nought for
    an interval that straddles it. For example 2.4 for (2.4, 2.4), 3.1 for (3.1, inf), 2.0 for (-5.0, -2.0) and
    0.0 for (-0.5, 1.2)."""
    if low > 0.0:
        return low
    if high < 0.0:
        return -high
    return 0.0


def shade_of(low: float, high: float, approximate: bool, grid_as_declared: bool, yardstick) -> Shade:
    """The Shade of one figure by the rule of A1 2.2 and 2.3.

    low, high: the bounds of its signed Z, unrounded.  approximate: True for MR5, MR10 and MR10.BOTTOM.
    grid_as_declared: its track's or method's grid tag.  yardstick: the game's both-ends yardstick, or None.
    For example (3.2, 3.2) gives level 3; (4.5, inf) of an exact law, grid as declared, beside 4.26, gives blue.
    """
    size = magnitude(low, high)
    level = sum(1 for mark in MARKS if size >= mark)
    blue = (not approximate and grid_as_declared and yardstick is not None and size > yardstick)
    return Shade(level=level, blue=blue, approximate=approximate)


def direction_words(measure: str, low: float, high: float) -> str:
    """Which way a figure points, in its measure's own words; 'no established direction' for an interval that
    straddles nought."""
    base = 'MR10.BOTTOM' if measure.startswith('MR10.BOTTOM') else measure.split('.')[0]
    positive, negative = DIRECTIONS[base]
    if low > 0.0:
        return positive
    if high < 0.0:
        return negative
    return 'no established direction'


def game_yardstick(table) -> float | None:
    """The game's both-ends yardstick of a track or method table, from what is actually in scope."""
    return measures.yardsticks(1, table.tests_in_scope)['game_both_ends']


# ---------------------------------------------------------------- the two tables

def track_shades(table) -> tuple:
    """The shading of the track table of a draw: ({(line, readout): {measure: Shade}}, [Shaded, ...]).

    Every defined Z of every tested measure of every track (each test once); every track figure is an exact law
    (exact, a bracket or a bound), so none is approximate.
    """
    yardstick = game_yardstick(table)
    tested = {measure.identity: measure.title for measure in measures.measures_of(table.laws) if measure.tested}
    by_track, eligible = {}, []
    for item in table.measured:
        row = item.row
        mine = by_track.setdefault((row.identity, row.readout), {})
        for measure, figure in item.figures.items():
            if measure not in tested:
                continue
            low, high = figure.tails.signed_z_bounds
            shade = shade_of(low, high, False, row.grid_tag == GRID_AS_DECLARED, yardstick)
            mine[measure] = shade
            eligible.append(Shaded(f'{row.identity} {row.readout}', measure, tested[measure], low, high,
                                   figure.tails.kind, row.scored_count, shade))
    return by_track, eligible


def method_shades(methods) -> tuple:
    """The shading of the method table of a draw: ({line: {measure: Shade}}, [Shaded, ...]).

    An approximate figure of a method with fewer than 30 scored draws is shown in italics but neither shaded nor
    counted (S4-C01); an undefined Z has no shade.
    """
    yardstick = game_yardstick(methods)
    titles = {measure.identity: measure.title for measure in measures.method_measures_of(methods.laws)}
    by_method, eligible = {}, []
    for method in methods.methods:
        top = method.top
        mine = by_method.setdefault(top.identity, {})
        for measure, figure in method.figures.items():
            if figure.z is None:
                continue
            approximate = figure.tails is None
            low, high = (figure.z, figure.z) if approximate else figure.tails.signed_z_bounds
            if approximate and top.low_n:
                mine[measure] = Shade(level=0, blue=False, approximate=True)
                continue
            shade = shade_of(low, high, approximate, top.grid_tag == GRID_AS_DECLARED, yardstick)
            mine[measure] = shade
            eligible.append(Shaded(top.identity, measure, titles[measure], low, high,
                                   APPROXIMATE if approximate else figure.tails.kind, top.scored_count, shade))
    return by_method, eligible


def counts_at_two(table) -> dict:
    """For At a glance: {(line, readout): (tests at +2 or beyond, tests at -2 or beyond)} over each track's tested
    measures, each once, by the conservative end (an interval straddling nought counts in neither)."""
    tested = {measure.identity for measure in measures.measures_of(table.laws) if measure.tested}
    found = {}
    for item in table.measured:
        plus = minus = 0
        for measure, figure in item.figures.items():
            if measure in tested:
                low, high = figure.tails.signed_z_bounds
                plus += low >= MARKS[0]
                minus += high <= -MARKS[0]
        found[(item.row.identity, item.row.readout)] = (plus, minus)
    return found


# ---------------------------------------------------------------- the lines under a table

def summary_lines(eligible: list, list_yardstick, yardstick, unit: str) -> list:
    """The lines under a shaded table (A1 2.4): the key, the counts beside the reference for scale, the bold and
    blue figures in words, strongest first, and what a shade might mean.

    eligible: the table's Shaded.  list_yardstick, yardstick: the list's and the game's both-ends yardsticks, or
    None.  unit: 'track' or 'method'.
    Returns plain strings, one a line.
    """
    count = len(eligible)
    shaded = [sum(1 for item in eligible if item.shade.level >= level) for level in (1, 2, 3)]
    blue = sum(1 for item in eligible if item.shade.blue)
    scale = [count * chance for chance in REFERENCE_CHANCES]
    blue_scale = None if yardstick is None else count * math.erfc(yardstick / math.sqrt(2.0))
    lines = [KEY_WORDS, '',
             f'Figures eligible for shading in this table: {count} (each test of each {unit} with a defined Z, once).',
             f'Shaded (2 or more from nought): {shaded[0]}; for scale, {count} ideal independent figures would give '
             f'about {scale[0]:.1f}.',
             f'Tan or stronger (2.5 or more): {shaded[1]}; for scale, about {scale[1]:.1f}.',
             f'Deep tan and bold (3 or more): {shaded[2]}; for scale, about {scale[2]:.1f}.',
             f'Blue (beyond the game\'s yardstick{"" if yardstick is None else f" of {yardstick:.2f}"}, exact or '
             f'safely bounded, grid as declared): {blue}'
             + ('.' if blue_scale is None else f'; for scale, about {blue_scale:.4f}.'),
             REFERENCE_WORDS, SCALE_WORDS, '']
    strong = sorted((item for item in eligible if item.shade.blue or item.shade.level == len(MARKS)),
                    key=lambda item: -magnitude(item.low, item.high))
    lines.append('The bold and blue figures, strongest first:' if strong else
                 'The bold and blue figures: none in this table.')
    for item in strong[:LISTED_AT_MOST]:
        kind = APPROXIMATE if item.kind == APPROXIMATE else KIND_WORDS[item.kind]
        scale_words = ('' if list_yardstick is None or yardstick is None else
                       f' For scale: this list\'s yardstick {list_yardstick:.2f}, the game\'s {yardstick:.2f}.')
        lines.append(f'{"BLUE: " if item.shade.blue else ""}{item.who}: {item.measure} ({item.title}): '
                     f'{direction_words(item.measure, item.low, item.high)}; Z {z_text(item.low, item.high)}, '
                     f'{kind}; {item.scored} scored draws.{scale_words}')
    if len(strong) > LISTED_AT_MOST:
        lines.append(f'... and {len(strong) - LISTED_AT_MOST} more.')
    return lines + ['', MEANING_WORDS]
