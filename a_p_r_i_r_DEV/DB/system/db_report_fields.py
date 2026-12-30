"""The one rule that says what becomes of each column of the three ranking CSVs in a game's results database.

What this file is for
    The results database (R-052) holds every column of the three kinds of ranking CSV the reporting part writes
    for a draw: the tracks' (rank_<GAME>_d<draw>.csv), the methods' and the hit rates'. This file is the one
    place that says, for a heading of one of those files, which of five things becomes of it (it is part of the
    row's key; it is a fact of the file, stored once; it is checked and not stored; it is not imported; or it is
    stored on the row), which field holds it, and what type and emptiness that field has. It asks the tree's own
    reporting part for its columns, so that the answer is always about the software that is really there. It
    reads no report, no result and no tree's data, and writes nothing.

Which part of the specification it carries out
    doc/Predictive_Randomness_R052_Model_And_Loader_Design_v0_8.md (RAT-193), section 3 (names; the five
    dispositions), section 4.5 (types) and section 4.6 (the two wide tables are made from the reports' own column
    definitions, and a new report column cannot slip past).

Which of the project's own modules it uses
    reporting.ranking_reports   column_definitions: the track CSV's columns, each with its measure and its kind
    reporting.method_reports    columns: the method CSV's columns
    reporting.hit_rates         columns: the hit-rate CSV's columns
    reporting.measures          the registry of measures and sorts, for the tall views

What uses it
    infrastructure/deploy/db_definitions.py (DEV: it makes the wide tables and the tall views of the definitions, and
    holds the committed definitions equal to them), db_fit.py (the build compares the tree's reporting part with the
    definition before anything is loaded) and tests/test_research_db_definitions.py.
"""
from __future__ import annotations

from dataclasses import dataclass

from reporting import hit_rates, measures, method_reports, ranking_reports

# The two games, by the names the project uses everywhere.
GAMES = ('POWERBALL', 'OZLOTTO')
# The three kinds of ranking CSV, by the words the database's own account of coverage uses (rcv_kind).
TRACKS, METHODS, HIT_RATES = 'TRACKS', 'METHODS', 'HIT_RATES'
KINDS = (TRACKS, METHODS, HIT_RATES)
# The table that holds a kind's rows, and the three letters every field of that table begins with.
ROW_TABLE = {TRACKS: ('track_result', 'trk'), METHODS: ('method_result', 'mth'), HIT_RATES: ('hit_rate', 'hit')}
# The short name the dictionary uses for a kind's CSV as a source ("TRK: scored" is the track CSV's heading).
SOURCE_NAME = {TRACKS: 'TRK', METHODS: 'MTH', HIT_RATES: 'HIT'}
# The five things that can become of a heading (the design's section 3).
KEY = 'KEY'                         # part of the row's key, under the model's own name
ONCE = 'ONCE'                       # a fact of the file, the same on every row: validated, stored once
VALIDATED = 'VALIDATED'             # checked on every row and not stored
NOT_IMPORTED = 'NOT IMPORTED'       # read for the file's form only; its contents are never stored
ROW = 'ROW'                         # stored on the row, under the name field_of() gives
DISPOSITIONS = (KEY, ONCE, VALIDATED, NOT_IMPORTED, ROW)
# What the two checked-and-not-stored kinds of heading are checked against.
GAME_CHECK = (VALIDATED, 'must be this database\'s game (gam_id) on every row')
RETIRED_CHECK = (VALIDATED, 'must be "-" on every retained row: an included variant is not retired')
ROLE = (ONCE, 'rcv_file_tree_role')
# Each kind's headings that are NOT stored on the row by the rule, each with its disposition and the field that
# holds it or the words of what it is checked against. Every other heading is a ROW heading.
SPECIAL = {
    TRACKS: {
        'game': GAME_CHECK, 'draw': (KEY, 'trk_drw_number'), 'line': (KEY, 'trk_var_identity'),
        'readout': (KEY, 'trk_type'), 'tree_role': ROLE, 'tree_root': (ONCE, 'trr_tree_root'),
        'foreign_lists_ignored': (NOT_IMPORTED, 'it names omitted methods; only its heading is read'),
        'results_not_current_from': (ONCE, 'trr_results_not_current_from'), 'tracks': (ONCE, 'trr_tracks'),
        'tracks_with_scores': (ONCE, 'trr_tracks_with_scores'), 'tests_a_track': (ONCE, 'trr_tests_a_track'),
        'tests_in_scope': (ONCE, 'trr_tests_in_scope'),
        'yardstick_illustrative': (ONCE, 'trr_yardstick_illustrative'),
        'yardstick_list_one_end': (ONCE, 'trr_yardstick_list_one_end'),
        'yardstick_list_both_ends': (ONCE, 'trr_yardstick_list_both_ends'),
        'yardstick_game_both_ends': (ONCE, 'trr_yardstick_game_both_ends'),
        'retired_from': RETIRED_CHECK, 'retired_reason': RETIRED_CHECK},
    METHODS: {
        'game': GAME_CHECK, 'draw': (KEY, 'mth_drw_number'), 'line': (KEY, 'mth_var_identity'), 'tree_role': ROLE,
        'methods': (ONCE, 'mtr_methods'), 'methods_with_scores': (ONCE, 'mtr_methods_with_scores'),
        'tests_a_method': (ONCE, 'mtr_tests_a_method'), 'tests_in_scope': (ONCE, 'mtr_tests_in_scope'),
        'approximate_tests': (ONCE, 'mtr_approximate_tests'),
        'yardstick_illustrative': (ONCE, 'mtr_yardstick_illustrative'),
        'yardstick_list_one_end': (ONCE, 'mtr_yardstick_list_one_end'),
        'yardstick_list_both_ends': (ONCE, 'mtr_yardstick_list_both_ends'),
        'yardstick_game_both_ends': (ONCE, 'mtr_yardstick_game_both_ends'),
        'retired_from': RETIRED_CHECK, 'retired_reason': RETIRED_CHECK},
    HIT_RATES: {
        'game': GAME_CHECK, 'draw': (KEY, 'hit_drw_number'), 'line': (KEY, 'hit_var_identity'),
        'readout': (KEY, 'hit_type'), 'event': (KEY, 'hit_evt_id'), 'tree_role': ROLE,
        'event_title': (ONCE, 'evt_title'), 'same_test_as': (ONCE, 'evt_same_test_as_mea_id')}}
# The one field of a row table that no heading gives: the loader works it out from the file's own cells, named
# here by their headings (the design's section 4.4: two different empties told apart).
LOADER_FIELDS = {'hit_k_3_is_attainable': ('k_3', 'needed_rate', 'needed_ratio', 'power_1.5x', 'power_2x')}
# The headings whose cells say yes or no, stored as 1 or 0 (ranking_reports.table_values, method_reports.values
# and hit_rates.values each write 'yes' if row.low_n else 'no').
YES_NO_HEADINGS = ('low_n',)
# The headings of each kind in which the reporting part never writes "-" (read in the three writers named above:
# each is a count that is nought, not empty, for a track with no scored draw, or words always given): of a row, and
# (the second line of each) the file's own facts whose field is NOT NULL, and the role of the tree. The
# wins of a division, MR0.W<n>, are of that kind too (NEVER_EMPTY_BEGINNINGS). Every other ROW field may be
# empty: an empty cell there means what the reports' "-" meant, which the dictionary says for each field.
NEVER_EMPTY = {
    TRACKS: ('scored', 'expected_targets', 'missing', 'grid_tag', 'low_n', 'main_hits', 'pb_hits', 'prizes',
             'made_before', 'made_after',
             'tree_role', 'tree_root', 'tracks', 'tracks_with_scores', 'tests_a_track', 'tests_in_scope'),
    METHODS: ('scored', 'expected_targets', 'missing', 'grid_tag', 'low_n',
              'tree_role', 'methods', 'methods_with_scores', 'tests_a_method', 'tests_in_scope', 'approximate_tests'),
    HIT_RATES: ('scored', 'grid_tag', 'low_n',
                'tree_role')}
NEVER_EMPTY_BEGINNINGS = {TRACKS: ('MR0.W',), METHODS: (), HIT_RATES: ()}
# The types a field can have (every table is STRICT), and the part of a tested measure of a track whose field is
# REAL whatever the reporting part's kind for it: the design's pattern gives one type to every measure's
# "observed", a count for a measure that counts and bits or a score for MR1, MR12 and MR17.EQ.
INTEGER, REAL, TEXT = 'INTEGER', 'REAL', 'TEXT'
OBSERVED_PART = 'observed'
# How a sort's two columns end in a CSV's heading, and the word that takes their place in a field's name.
RANK_ENDING, TAGS_ENDING = '.rank', '.tags'
RANK_WORD, TAGS_WORD = 'RANKING', 'RANKTAGS'


@dataclass(frozen=True)
class Heading:
    """What becomes of one heading of a ranking CSV.

    heading: the CSV's own column heading, for example 'MR7.MAIN.Z.rank'.  disposition: one of DISPOSITIONS.
    field: the field that holds it, for example 'trk_RANKING_MR7_MAIN_Z'; None for VALIDATED and NOT IMPORTED.
    note: for those two, what the heading is checked against or why it is not kept; '' otherwise.
    sql_type: INTEGER, REAL or TEXT for a ROW field; None otherwise (a KEY or ONCE field has its type in the
    definition, written by hand).  never_empty: True for a ROW field that is NOT NULL.
    check: the rule a ROW field's value must keep, as the words that follow the field's name in a CHECK, for
    example '>= 1' or 'IN (0, 1)'; '' for none.
    """
    heading: str
    disposition: str
    field: str | None
    note: str
    sql_type: str | None
    never_empty: bool
    check: str


def stem_of(identity: str) -> str:
    """A heading's, a measure's or a sort's part of a field's name: '.' and '-' written '_'; for example
    stem_of('MR4.B.2-3.Z') is 'MR4_B_2_3_Z'."""
    return identity.replace('.', '_').replace('-', '_')


def field_of(acronym: str, heading: str) -> str:
    """The field a ROW heading becomes: the table's acronym first, '.' and '-' written '_'; a sort's rank column
    <sort>.rank becomes <acronym>_RANKING_<sort> and its tags column <acronym>_RANKTAGS_<sort> (the owner's
    pattern). For example field_of('trk', 'MR7.MAIN.Z_low') is 'trk_MR7_MAIN_Z_low' and
    field_of('trk', 'MR4.B.2-3.Z.rank') is 'trk_RANKING_MR4_B_2_3_Z'."""
    for ending, word in ((RANK_ENDING, RANK_WORD), (TAGS_ENDING, TAGS_WORD)):
        if heading.endswith(ending):
            return f'{acronym}_{word}_{stem_of(heading[:-len(ending)])}'
    return f'{acronym}_{stem_of(heading)}'


def report_columns(laws, kind: str) -> list:
    """The columns the tree's reporting part gives a kind of CSV for a game, in the file's order, each a
    ranking_reports.Column (its name, the measure it belongs to or 'core', its kind and its words).

    laws: the game's fair laws (reporting.fair_laws.laws_of_game).  kind: TRACKS, METHODS or HIT_RATES.
    Returns for example [Column('game', 'core', 'words', ...), ...]. Refuses (ValueError) another kind.
    """
    if kind == TRACKS:
        return ranking_reports.column_definitions(laws)
    if kind == METHODS:
        return method_reports.columns(laws)
    if kind == HIT_RATES:
        return hit_rates.columns()
    raise ValueError(f'"{kind}" is not a kind of ranking CSV: the kinds are {", ".join(KINDS)}. The caller is at '
                     f'fault; report it.')


def type_and_check(kind: str, column) -> tuple:
    """The type of the field a ROW column becomes, and the rule its value must keep.

    kind: the kind of CSV.  column: one of report_columns().
    Returns (type, check), for example ('INTEGER', '>= 1') for a sort's rank, ('INTEGER', 'IN (0, 1)') for low_n,
    ('TEXT', '') for words, ('INTEGER', '') for a count and ('REAL', '') for every other number; a tested
    measure's "observed" of a track is REAL whatever it counts (OBSERVED_PART).
    """
    if column.name.endswith(RANK_ENDING):
        return INTEGER, '>= 1'
    if column.name in YES_NO_HEADINGS:
        return INTEGER, 'IN (0, 1)'
    if kind == TRACKS and column.name == f'{column.group}.{OBSERVED_PART}':
        return REAL, ''
    if column.kind == ranking_reports.WORDS:
        return TEXT, ''
    if column.kind == ranking_reports.COUNT:
        return INTEGER, ''
    return REAL, ''


def is_never_empty(kind: str, heading: str) -> bool:
    """Whether the reporting part never writes "-" under a heading of a kind of CSV, so that its field is
    NOT NULL. For example is_never_empty(TRACKS, 'MR0.W3') and is_never_empty(METHODS, 'scored') are True, and
    is_never_empty(TRACKS, 'first_scored') is False."""
    return heading in NEVER_EMPTY[kind] or heading.startswith(NEVER_EMPTY_BEGINNINGS[kind] or ('\x00',))


def headings_of(kind: str, columns: list) -> list:
    """What becomes of every heading of one kind of CSV, in the file's order.

    kind: TRACKS, METHODS or HIT_RATES.  columns: that kind's report_columns().
    Returns a list of Heading, one for each column. Refuses (ValueError), naming the headings, if a heading is
    there twice, if a heading SPECIAL names is not among the columns, or if two stored fields would be the same
    name when case is not regarded (SQLite does not regard it): each means the reporting part and this rule no
    longer fit, and the definition needs a new version.
    """
    acronym = ROW_TABLE[kind][1]
    special = SPECIAL[kind]
    names = [column.name for column in columns]
    twice = sorted({name for name in names if names.count(name) > 1})
    absent = sorted(set(special) - set(names))
    if twice or absent:
        raise ValueError(f'The {kind} CSV\'s columns do not fit the database\'s rule for them: '
                         + '; '.join(part for part in (
                             'a heading is there twice: ' + ', '.join(twice) if twice else '',
                             'a heading the rule names is not there: ' + ', '.join(absent) if absent else '') if part)
                         + '. The reporting part has changed: the definition needs a new version.')
    found = []
    for column in columns:
        if column.name in special:
            disposition, where = special[column.name]
            holds = disposition in (KEY, ONCE)
            found.append(Heading(column.name, disposition, where if holds else None, '' if holds else where, None,
                                 False, ''))
        else:
            sql_type, check = type_and_check(kind, column)
            found.append(Heading(column.name, ROW, field_of(acronym, column.name), '', sql_type,
                                 is_never_empty(kind, column.name), check))
    stored = [item.field.lower() for item in found if item.disposition in (KEY, ROW)]
    same = sorted({name for name in stored if stored.count(name) > 1})
    if same:
        raise ValueError(f'The {kind} CSV\'s columns give two stored fields the same name when case is not '
                         f'regarded: {", ".join(same)}. The reporting part has changed: the definition needs a new '
                         f'version.')
    return found


def row_fields(kind: str, columns: list) -> list:
    """The ROW headings of one kind of CSV, in the file's order: the fields the rule gives the row table beyond
    its key. For example the track table's begin with Heading('scored', 'ROW', 'trk_scored', '', 'INTEGER', True,
    '')."""
    return [item for item in headings_of(kind, columns) if item.disposition == ROW]


def track_measures(laws) -> list:
    """The identities of a game's TESTED measures of a track, in the registry's order: those that have the
    seventeen parts of ranking_reports.TAIL_PARTS in the track CSV. For example ['MR1', 'MR4.C.1', ...]."""
    return [measure.identity for measure in measures.measures_of(laws) if measure.tested]


def track_sorts(laws) -> list:
    """The identities of a game's sorts of the track table, in the registry's order, for example
    ['MR0', 'MR1.RAW', 'MR1.Z', ...]."""
    return [sort.identity for sort in measures.sorts_of(laws)]


def method_measures(laws) -> list:
    """The identities of a game's measures of a whole method, in the registry's order, for example
    ['MR5.MAIN', 'MR5.PB', ...]."""
    return [measure.identity for measure in measures.method_measures_of(laws)]


def method_sorts(laws) -> list:
    """The identities of a game's sorts of the method table, in the registry's order, for example
    ['MR5.MAIN.RAW', 'MR5.MAIN.Z', ...]."""
    return [sort.identity for sort in measures.method_sorts_of(laws)]


def track_parts() -> list:
    """The parts of a tested measure of a track, in the file's order: ['observed', 'expected', 'kind', ...]."""
    return [part for part, _ in ranking_reports.TAIL_PARTS]


def method_parts() -> list:
    """The parts every measure of a whole method has, in the file's order: ['observed_a_draw', ..., 'Z_note'].
    MR11's three more (method_reports.PAIR_PARTS) are fields of the wide table only."""
    return [part for part, _, _ in method_reports.FIGURE_PARTS]
