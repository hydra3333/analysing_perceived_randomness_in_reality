"""The report settings: REPORT_SETTINGS.ini at a tree's root, read, checked, with its defaults.

What this file is for
    The owner chooses, in each tree, which formats of ranking report are written (text, CSV, workbook) and
    which sorts have a text file. That is the one kind of switch there is: nothing here switches a computation,
    every measure is always computed and is in the CSV and the workbook, and the yardsticks do not move. The
    file is the owner's own, like ENVIRONMENT.ini: an install or a copy never replaces it and a backup holds it.
    No file, or no line for a name, means the default. A name the file does not know, a value that is not on or
    off, or a name given twice refuses the reports of the run, with the names it knows.

Which part of the design it carries out
    doc/Predictive_Randomness_Reporting_Design_And_Specification_Amendment_A1_v0_5.md (RAT-74) A9 (settings),
    and A4 (which sorts have a text file by default); the code plan v0.2 section 5.

Which of the project's own modules it uses
    reporting.measures   sorts_of: the sorts of each game and whether each has a text file by default
    reporting.fair_laws  laws_of_game: the game's laws, from which its sorts are made

What uses it
    reporting/report_job.py, and the tests.
"""
from __future__ import annotations

import configparser
import hashlib
import json
import textwrap
from dataclasses import dataclass
from pathlib import Path

from reporting import fair_laws, measures
from research.windows_text import TEXT_ENCODING, TextRefused, text_of

# The file's name at the tree's root, and the example distributed beside it.
SETTINGS_NAME = 'REPORT_SETTINGS.ini'
EXAMPLE_NAME = 'REPORT_SETTINGS.example.ini'
# The two sections, and the formats the first may switch (all on by default).
FORMATS_SECTION, SORTS_SECTION = 'formats', 'text_sorts'
TEXT, CSV, WORKBOOK = 'text', 'csv', 'workbook'
FORMATS = (TEXT, CSV, WORKBOOK)
# The two values a line may have.
ON, OFF = 'on', 'off'
GAMES = ('POWERBALL', 'OZLOTTO')


class ReportSettingsRefused(ValueError):
    """The report settings file cannot be used. The message names the file, the line and the names known."""


@dataclass(frozen=True)
class ReportSettings:
    """What the reports of a tree are made in.

    formats: {format: True or False} for text, csv and workbook.
    text_sorts: {sort identity: True or False}, for every sort of both games; a sort of one game only (the
    Powerball barrel's) is simply not used by the other.
    source: where the settings came from, for the messages: the file's path, or 'the defaults'.
    """
    formats: dict
    text_sorts: dict
    source: str

    def wants(self, kind: str) -> bool:
        """True if a format is written, for example wants('csv')."""
        return self.formats[kind]

    def sorts_with_text(self, laws) -> tuple:
        """The sorts of a game's track table that have a text file, in the registry's order (A4)."""
        return tuple(sort for sort in measures.sorts_of(laws) if self.text_sorts[sort.identity])

    def method_sorts_with_text(self, laws) -> tuple:
        """The sorts of a game's method table that have a text file, in the registry's order (RAT-92 2.6)."""
        return tuple(sort for sort in measures.method_sorts_of(laws) if self.text_sorts[sort.identity])

    def digest(self) -> str:
        """One SHA-256 over every setting as it is in force, so that the reports can note what they were made
        in. For example 'ab12...'."""
        text = json.dumps({'formats': self.formats, 'text_sorts': self.text_sorts}, sort_keys=True)
        return hashlib.sha256(text.encode(TEXT_ENCODING)).hexdigest()

    def text_digest(self) -> str:
        """The same over the text sorts alone: a text report holds one rank column for each sort with a text
        file, so a change of them changes every text report and nothing else."""
        return hashlib.sha256(json.dumps(self.text_sorts, sort_keys=True).encode(TEXT_ENCODING)).hexdigest()


def every_sort() -> dict:
    """{sort identity: on by default}, for every sort of either game, the track table's and then the method
    table's, in the registry's order."""
    found = {}
    for sorts_of in (measures.sorts_of, measures.method_sorts_of):
        for game_id in GAMES:
            for sort in sorts_of(fair_laws.laws_of_game(game_id)):
                found.setdefault(sort.identity, sort.default_on)
    return found


def defaults() -> ReportSettings:
    """The settings when there is no file: every format on; the sorts of A4's choice with a text file."""
    return ReportSettings(formats={kind: True for kind in FORMATS}, text_sorts=every_sort(), source='the defaults')


def settings_from_text(text: str, source: str) -> ReportSettings:
    """The settings a file's text gives, on top of the defaults.

    text: the file's text.  source: where it came from, for the messages.
    Returns the ReportSettings. Refuses (ReportSettingsRefused): a text the INI reader rejects (a name given
    twice included); a section other than [formats] and [text_sorts], the INI reader's own [DEFAULT] section
    included (it would give its lines to every section, or hide an unknown name: the reviewer's S3-C03); a name
    the section does not know; a value other than on or off. Each message lists what is known.
    """
    parser = configparser.ConfigParser(interpolation=None, delimiters=('=',), strict=True)
    parser.optionxform = str
    try:
        parser.read_string(text, source=source)
    except configparser.Error as error:
        raise ReportSettingsRefused(f'{source}: not a readable settings file ({error}). Correct it by hand; '
                                    f'{EXAMPLE_NAME} shows every name with its default.') from None
    if parser.defaults():
        raise ReportSettingsRefused(f'{source}: [{parser.default_section}] is not a section of the report settings '
                                    f'(it holds: {", ".join(parser.defaults())}). The sections are '
                                    f'[{FORMATS_SECTION}] and [{SORTS_SECTION}]; put each line under one of them.')
    known = {FORMATS_SECTION: {kind: True for kind in FORMATS}, SORTS_SECTION: every_sort()}
    chosen = {section: dict(values) for section, values in known.items()}
    for section in parser.sections():
        if section not in known:
            raise ReportSettingsRefused(f'{source}: [{section}] is not a section of the report settings. The '
                                        f'sections are [{FORMATS_SECTION}] and [{SORTS_SECTION}].')
        for name, value in parser.items(section):
            if name not in known[section]:
                raise ReportSettingsRefused(f'{source} [{section}] {name}: not a name of this section. The names '
                                            f'it knows are: {", ".join(known[section])}.')
            value = value.strip()
            if value not in (ON, OFF):
                raise ReportSettingsRefused(f'{source} [{section}] {name} = {value}: the value must be {ON} or '
                                            f'{OFF}.')
            chosen[section][name] = value == ON
    return ReportSettings(formats=chosen[FORMATS_SECTION], text_sorts=chosen[SORTS_SECTION], source=source)


def read_settings(tree_root: Path) -> ReportSettings:
    """A tree's report settings: its REPORT_SETTINGS.ini on top of the defaults, or the defaults if there is no
    file. Refuses (ReportSettingsRefused) as settings_from_text does, and a file that is not project text (UTF-8
    without a signature or a NUL)."""
    path = Path(tree_root) / SETTINGS_NAME
    if not path.is_file():
        return defaults()
    try:
        text = text_of(path.read_bytes(), str(path))
    except TextRefused as refusal:
        raise ReportSettingsRefused(f'{refusal} Correct it by hand.') from None
    return settings_from_text(text, str(path))


# What each format switch is, for the example file.
FORMAT_WORDS = {
    TEXT: ('The text reports: one plain-text file for each sort switched on below, for every draw reported. Each '
           'is a reading view: the core columns, the columns of the criterion it is ordered by, a rank column for '
           'every sort of its table switched on, an introduction with the yardsticks, and a legend underneath. A '
           'sort of the track table gives a RANKING report (one row a track); a sort of the method table (MR5 on) '
           'a METHOD RANKING report (one row a method).'),
    CSV: ('The CSVs: three files for every draw reported. The track table, one row a track, with every value of '
          'every measure, both tails and their logarithms, both sigmas, the signed Z and a rank for every sort; '
          'the hit rates (MR16), one row for each track and kind of success; and the method table, one row a '
          'method (MR5, MR5.FROZEN, MR10, MR10.BOTTOM, MR11), with a rank for every method sort. Each has a '
          'companion text naming every column. Nothing in them depends on the sorts chosen below.'),
    WORKBOOK: ('The Excel workbook, nine sheets: At a glance (the short view, first); Rankings, Methods and Hit rates '
               '(the three CSVs as tables to sort and filter; on At a glance, Rankings and Methods each Z is shaded '
               'by how far it stands from luck); Legends; the game\'s Fair reference; the numbers sheet; and the two '
               'Draw detail sheets (one row for each scored draw of each track, and of each method). One is kept for '
               'the latest draw of each game, and for every draw asked for by DRAW n or by ALL --workbooks.')}
# What each kind of sort orders by and how to read it, for the example file.
KIND_WORDS = {
    measures.BY_Z: ('Ordered by the signed Z of the measure, greatest first: positive where the track did better '
                    'than luck would usually allow, negative where worse. Z comes from the exact chance under fair '
                    'draws of doing at least (or at most) as well; ties are ordered by the total above luck. Read it '
                    'against the yardsticks printed with it: with many tracks and many measures, a few large Zs are '
                    'expected from luck alone.'),
    measures.BY_RATE: ('Ordered by the measure a draw above luck\'s expectation, greatest first. A description, not '
                       'an additional test: it does not allow for how many draws a track has, so a short history '
                       'can stand high by chance.'),
    measures.BY_TOTAL: ('Ordered by the measure\'s total above luck\'s expectation, greatest first. A description, '
                        'not an additional test: a longer history can gather a larger total.'),
    measures.BY_VALUE: ('Ordered by the measure\'s own value a draw, greatest first. A description: the value is '
                        'shown as it is, with no chance attached to the order.'),
    measures.BY_DIVISIONS: ('After the divisions, ties are ordered by prize rarity a draw. A description: its side '
                            'reference (the chance by luck of the best division won, or better, at least once) is '
                            'not the p-value of the order.')}
# What each kind of sort of the method table orders by and how to read it (RAT-92 2.6).
METHOD_KIND_WORDS = {
    measures.BY_Z: ('A sort of the method table, one row a method. Ordered by the signed Z of the measure, greatest '
                    'first: positive in the favourable direction. For MR5.FROZEN and MR11 Z comes from an exact '
                    'chance; for MR5, MR10 and MR10.BOTTOM it is a normal figure, approximate and not calibrated, and '
                    'a yardstick it crosses is a description. Ties are ordered by the total above luck.'),
    measures.BY_RATE: ('A sort of the method table. Ordered by the gain a draw above luck, worked from the method\'s '
                       'own ties, greatest first. A description, not an additional test.'),
    measures.BY_TOTAL: ('A sort of the method table. MR5: the mean rank of the numbers drawn, least first; MR11: the '
                        'mean of TOP\'s hits less WORST\'s, greatest first. A description, not an additional test.')}
# The one sort whose words differ from its kind's: E is on the fair-draw scale already.
EQUAL_SAY_RAW_WORDS = ('Ordered by E itself, greatest first. A description, not an additional test: E is already on '
                       'the fair-draw scale, but it is not Z and no chance is attached to the order.')


def games_of_sort(identity: str) -> str:
    """Which games a sort applies to, in words, for example 'both games' or 'Powerball only'."""
    found = [game_id for game_id in GAMES if any(sort.identity == identity for sort in
                                                 measures.sorts_of(fair_laws.laws_of_game(game_id))
                                                 + measures.method_sorts_of(fair_laws.laws_of_game(game_id)))]
    return 'both games' if len(found) == 2 else f'{GAME_WORDS[found[0]]} only'


# The games' names as the example file writes them.
GAME_WORDS = {'POWERBALL': 'Powerball', 'OZLOTTO': 'Oz Lotto'}


def alias_words(identity: str) -> str:
    """The sentence that names the other identities of a sort's measure, game by game where they differ: MR4.ANY
    is also MR4.C.9 in Powerball and MR4.C.7 in Oz Lotto, whose last divisions differ (the reviewer's S3-C03).
    '' for a measure with no other name."""
    found = {}
    for game_id in GAMES:
        laws = fair_laws.laws_of_game(game_id)
        sort = next((s for s in measures.sorts_of(laws) if s.identity == identity), None)
        if sort is not None:
            measure = next(m for m in measures.measures_of(laws) if m.identity == sort.measure)
            if measure.aliases:
                found[game_id] = ', '.join(measure.aliases)
    if not found:
        return ''
    if len(set(found.values())) == 1:
        names = next(iter(found.values()))
    else:
        names = ' and '.join(f'{names} in {GAME_WORDS[game_id]}' for game_id, names in found.items())
    return f' The same event is also named {names}; it is one test, not two.'


def sort_words(identity: str) -> str:
    """The plain-English description of one sort for the example file: what its measure is, what the sort orders
    by and how to read it, any qualification, which games it applies to, and its default."""
    for game_id in GAMES:
        laws = fair_laws.laws_of_game(game_id)
        sort = next((s for s in measures.sorts_of(laws) + measures.method_sorts_of(laws) if s.identity == identity),
                    None)
        if sort is not None:
            break
    measure = next(m for m in measures.measures_of(laws) + measures.method_measures_of(laws)
                   if m.identity == sort.measure)
    words = f'{sort.identity}: {sort.title}. The measure, {measure.identity} ({measure.title}): {measure.meaning}'
    words += alias_words(identity)
    if measure.unit == measures.METHOD:
        words += ' ' + METHOD_KIND_WORDS[sort.kind]
    else:
        words += ' ' + (EQUAL_SAY_RAW_WORDS if sort.identity == 'MR17.EQ.RAW' else KIND_WORDS[sort.kind])
    words += f' Applies to {games_of_sort(identity)}. Default: {ON if sort.default_on else OFF}.'
    return words


def comment_lines(words: str) -> list:
    """A paragraph as comment lines of at most 110 characters, each beginning '; '."""
    return ['; ' + line for line in textwrap.wrap(words, 108)]


def example_text() -> str:
    """The text of REPORT_SETTINGS.example.ini: every setting with its default and, above it, what it is, in
    plain words, so that the file can be read without another document (the owner's requirement for S3). The
    example distributed in a tree is this text; a test holds them together."""
    lines = ['; REPORT_SETTINGS.example.ini - the example of a tree\'s report settings (RAT-74 A9).',
             ';']
    for paragraph in (
            'What this file is for: it chooses which reports are written. To change them, copy this file to '
            'REPORT_SETTINGS.ini beside it, in the same tree, and change the lines you want. Each tree has its own '
            'REPORT_SETTINGS.ini; an install or a copy from another tree never replaces it, and a backup holds it.',
            'How to switch a setting: each setting is one line, its name, an equals sign and on or off, for example '
            '"MR7.MAIN.Z = on". Only on and off are allowed. A line left out, or no REPORT_SETTINGS.ini at all, '
            'means the default shown in this example. A name the reports do not know, a value other than on or off, '
            'or a name given twice is refused: the reports of that run are not made, and the message lists the names '
            'that are known. A line beginning ";" is a comment.',
            'What a switch does and does not do: the switches choose report outputs only. Nothing here changes a '
            'computation: every measure is always computed for every track, the CSV and the workbook always hold all '
            'of them, and the yardsticks (the reference lines for Z) do not move when a sort is switched on or off. '
            'A change of these settings makes the affected reports again at the next run, and nothing else.',
            'Words used below: a track is one method\'s TOP or its WORST ticket; the track table has one row a '
            'track (80 for 40 methods). Some measures belong to a method\'s whole ranking, or to its TOP and WORST '
            'together: they make the method table, one row a method. Luck means fair draws. Every figure is a '
            'description of history, looked back on; nothing here is a finding.'):
        lines += comment_lines(paragraph) + [';']
    lines[-1:] = ['', f'[{FORMATS_SECTION}]', '; The formats written for every draw reported. Default: all on.', '']
    for kind in FORMATS:
        lines += comment_lines(FORMAT_WORDS[kind] + f' Default: {ON}.') + [f'{kind} = {ON}', '']
    lines += [f'[{SORTS_SECTION}]']
    lines += comment_lines('Which sorts have a text file, and so a rank column in every text report of its table. A '
                           'sort is one ordering of the table of tracks or, from MR5 on, of the table of methods. The '
                           'CSVs and the workbook hold every sort whatever is chosen here. Several sorts of one '
                           'measure are one test. A sort of the Powerball barrel is used for Powerball only; in Oz '
                           'Lotto it has no effect.')
    lines.append('')
    for identity, default_on in every_sort().items():
        lines += comment_lines(sort_words(identity)) + [f'{identity} = {ON if default_on else OFF}', '']
    return '\n'.join(lines).rstrip('\n') + '\n'
