"""DEV's tool that makes the readable documents of each game's results database: the field report and the diagrams.

What this file is for
    Each game's results database (R-052) has two documents beside the guide, in the DB folder, and no hand writes
    either, so that neither can differ from the database:
      DB_FIELD_REPORT_<GAME>.md   every table, view and field: what one row is, the keys and references, the rules,
                                  and each field's type, origin, source and meaning;
      DB_DIAGRAMS_<GAME>.md       a diagram of each group of tables, every reference with both its ends, every unique
                                  key, the joins that are real and not enforced, and what each supplied view reads.
    The structure is read back from SQLite, which runs the game's definition in memory; the words are the
    dictionary source's; what SQL cannot say (what the build makes sure of, the joins not enforced, a view's own key)
    is in the small tables below, with the plain words the diagrams give. CHECK compares the committed documents with
    what this makes now and changes nothing; WRITE writes them. A test of the suite makes the same comparison, so a
    changed definition or dictionary without its documents cannot slip past.

Which part of the specification it carries out
    doc/Predictive_Randomness_R052_Model_And_Loader_Design_v0_8.md (RAT-193), sections 4.1 (the diagrams), 5.1 (the
    field report) and 5.4 (one source, and a readable report made from it).

Which of the project's own modules it uses
    db_definitions (deploy/)        where the definitions and the dictionary sources lie; the patterns of the wide
                                    tables' many like fields
    db_dictionary (DB/system/)      the reader of a dictionary source
    db_report_fields (DB/system/)   the columns of the ranking CSVs and the fields they become
    reporting.fair_laws             laws_of_game
    research.windows_text           project text read strictly and written CRLF, UTF-8

What uses it
    tests/test_research_db_documents.py, and the Claude web chat or the owner in DEV, after a change to a definition
    or a dictionary source:
        .venv\\Scripts\\python.exe -I -B infrastructure\\deploy\\db_documents.py CHECK
        .venv\\Scripts\\python.exe -I -B infrastructure\\deploy\\db_documents.py WRITE
    It is not part of a release; the documents it makes are (they are on the project's list).
"""
from __future__ import annotations

import re
import sqlite3
import sys
import textwrap
from dataclasses import dataclass, field
from pathlib import Path

if str(Path(__file__).resolve().parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent))

import db_definitions as definitions                                          # noqa: E402  (it sets the other paths)
import db_dictionary                                                          # noqa: E402
import db_report_fields as fields                                             # noqa: E402
from reporting import fair_laws, measures                                     # noqa: E402
from research import windows_text                                             # noqa: E402

TREE_ROOT = definitions.TREE_ROOT
# The two documents of a game, in the tree's DB folder.
DB_FOLDER = 'DB'
REPORT_NAME, DIAGRAMS_NAME = 'DB_FIELD_REPORT_{game}.md', 'DB_DIAGRAMS_{game}.md'
CHECK, WRITE = definitions.CHECK, definitions.WRITE
# The widest line of running text (a diagram's lines are as long as they are).
WIDTH = 118
# How the definition's comments mark a group of objects; a table that a CHECK holds to one row; and a field's own
# rule, on the field's own line.
GROUP_LINE = re.compile(r'-- -+ ([A-H])\. (.+)')
CREATE_LINE = re.compile(r'CREATE (?:TABLE|VIEW) (\w+) ')
SINGLE_ROW = re.compile(r'PRIMARY KEY CHECK \(\w+ = 1\)')
OWN_RULE = re.compile(r'^\s+(\w+)\s+(?:INTEGER|REAL|TEXT)\b.*?CHECK \((.+)\)\s*,?\s*(?:--.*)?$')
# What the origins of a dictionary entry mean, for the reader.
ORIGIN_WORDS = 'IN: copied. CALC: worked out at the build by reviewed code. LOADER: set by the build. VIEW: derived.'
# What the BUILD makes sure of in a reference, beyond what SQL enforces: (parent, child) -> words.
BUILD_CHECKS = {
    ('draw', 'drawn_number'): 'every number of each role for a draw through N; none at N + 1',
    ('draw', 'report_endpoint'): 'exactly one, for every draw of the database',
    ('supplied_object', 'dictionary'): 'every field of every supplied table and view, and no other',
    ('variant', 'variant_game'): 'one for each game the declaration supports; this game among them',
    ('draw', 'forecast'): 'none before any variant is due',
    ('variant', 'forecast'): 'exactly one for every draw from its first target through N + 1; none before',
    ('forecast', 'forecast_number'): 'every number of every barrel under a FORECAST; none under a NO_FORECAST',
    ('forecast_number', 'ticket_number'): 'a number is in the TOP ticket, in the WORST ticket, or in neither',
    ('forecast', 'scoring'): 'exactly one for a FORECAST through N; none for a NO_FORECAST; none at N + 1',
    ('scoring', 'ticket_result'): 'exactly two: TOP and WORST',
    ('scoring', 'method_draw_figure'): 'exactly one for each barrel of the game',
    ('report_endpoint', 'report_coverage'): 'exactly three: one for each kind of CSV',
    ('track_ranking', 'track_result'): 'two for each INCLUDED variant due by that draw; none if all were omitted',
    ('method_ranking', 'method_result'): 'one for each included variant due by that draw; none if all were omitted',
    ('event', 'hit_rate'): 'every event of the game for each track in a loaded hit-rate CSV',
    ('ov1_series', 'ov1_lambda'): 'exactly six',
    ('ov1_series', 'ov1_line'): 'every line of the file; none where the file is a header alone',
    ('ov1_line', 'ov1_log'): 'exactly six, on a line whose factor is one as on any other',
    ('ov1_lambda', 'ov1_log'): 'one for each line of the series',
    ('ov1_line', 'ov1_weight'): 'exactly one for each number of the main barrel',
    ('ov1_line', 'ov1_member'): 'the cohort as stored',
    ('ov1_line', 'ov1_computed_in'): 'the audit\'s roles as stored'}
# A few plain words beside a key field in its box, in the owner's own terms where they differ from the database's
# (decision log, entries 1450 and 1456). Few and short, so that the boxes stay easy to read.
FIELD_WORDS = {
    'drw_number': 'a draw record', 'dnm_number': 'an official drawn number', 'var_identity': 'a per-method variant',
    'fnm_number': 'any number of the barrel', 'fnm_frozen_place': '1 is its best',
    'tkn_type': 'TOP or WORST prediction', 'tkn_number': 'a predicted number',
    'tkr_type': 'TOP or WORST prediction', 'rep_drw_number': 'as at this draw', 'trr_drw_number': 'as at this draw',
    'trk_drw_number': 'as at this draw', 'trk_type': 'TOP or WORST predictions',
    'mtr_drw_number': 'as at this draw', 'mth_drw_number': 'as at this draw', 'hit_drw_number': 'as at this draw',
    'hit_type': 'TOP or WORST predictions'}
# What a table is, in the same plain words, said above the diagram it is drawn in.
TABLE_WORDS = {
    'draw': 'a draw record, drawn or yet to be drawn',
    'drawn_number': 'the official as-drawn draw results, a number a row; never a predicted number',
    'variant': 'a per-method variant',
    'forecast': 'a variant\'s prediction for a draw, or the record that it made none',
    'forecast_number': 'the score and the place the variant gave every number',
    'ticket_number': 'the predicted numbers of its TOP prediction (the numbers it ranks highest) and of its WORST '
                     'prediction (those it ranks lowest). A ticket is a prediction, never the numbers drawn',
    'scoring': 'that the prediction was compared with the draw\'s official results',
    'ticket_result': 'how each of the two predictions did: its matches and its division',
    'report_coverage': 'whether each ranking report as at a draw was loaded, and why not',
    'track_result': 'a track as at a draw. A track is one variant\'s TOP predictions, or its WORST ones, followed '
                    'through the draws, so a variant has two',
    'method_result': 'one variant as a whole, as at a draw: its ranking, its TOP prediction and its WORST',
    'hit_rate': 'how often a track had each kind of success, as at a draw'}
# Joins that are real and not enforced: (from, to, on, why not enforced).
LOGICAL_JOINS = (
    ('forecast, scoring', 'results_version', 'the results version and its SHA-256, together',
     'a repaired ledger can lack an old version; the gap is shown (v_results_version_unmatched), never invented'),
    ('ov1_member', 'variant', 'ovm_variant_identity = var_identity',
     'an old cohort can name a variant since retired, which has no row here'),
    ('ticket_result', 'track_result', 'draw, variant and type',
     'a draw\'s own result beside the report through that draw: related, neither the other\'s parent'),
    ('ticket_result', 'division', 'tkr_division = dvn_number', '0 means scored and no prize, and is no division'),
    ('track_result, method_result', 'measure, sort', 'the measure\'s or the sort\'s name inside the field\'s own name',
     'it is a name and not a value; the tall views make it a value'),
    ('hit_rate', 'report_coverage', 'hit_drw_number = rcv_drw_number, with rcv_kind HIT_RATES',
     'the kind is a constant of the table, not a field of it'),
    ('variant_game', 'game', 'vgm_game = gam_id', 'the other game has no row in this game\'s database'),
    ('build', 'results_version', 'bld_rsv_version = rsv_version', 'the build itself makes sure of it'),
    ('report_inventory', 'draw', 'rin_reported_to_drw_number = drw_number',
     'an inventory can name a draw this database does not hold; it is stored as found'),
    ('v_track_measure, v_method_measure', 'measure', 'the view\'s mea_id = mea_id', 'a view has no enforced key'),
    ('v_track_rank, v_method_rank', 'sort', 'the view\'s srt_id = srt_id', 'a view has no enforced key'))
# The supplied views: view -> (its own key, what it reads, how its rows are made). A view stores nothing and SQLite
# enforces no key of it; the tests hold each key unique in a built database, and each list equal to what the SQL reads.
VIEW_CONTRACTS = {
    'v_draw_wide': (('vdw_drw_number',), ('draw', 'drawn_number'),
                    'every draw, a pending one too, with its numbers gathered onto the one row'),
    'v_draw_sorted': (('vds_drw_number', 'vds_sorted_place'), ('drawn_number',),
                      'the main numbers only, numbered in rising order within a draw'),
    'v_target_coverage': (('vtc_drw_number', 'vtc_var_identity'), ('variant', 'draw', 'forecast', 'scoring'),
                          'EVERY pair of an included variant and a draw, with its forecast and its scoring joined on '
                          'where they exist; nothing is left out, so the rows are the variants times the draws'),
    'v_forecast_number_hit': (('vfh_drw_number', 'vfh_var_identity', 'vfh_bar_id', 'vfh_number'),
                              ('forecast_number', 'draw', 'drawn_number'),
                              'every number of every FORECAST, with the drawn numbers joined on twice (as a number of '
                              'its own barrel; as a supplementary); neither join can match more than one row'),
    'v_ticket_number_hit': (('vth_drw_number', 'vth_var_identity', 'vth_bar_id', 'vth_type', 'vth_position'),
                            ('ticket_number', 'v_forecast_number_hit'), 'every number of every ticket, in its order'),
    'v_forecast_number_rank': (('vfr_drw_number', 'vfr_var_identity', 'vfr_bar_id', 'vfr_number'),
                               ('forecast_number',),
                               'every number of every FORECAST, ranked within its forecast and barrel'),
    'v_track_division_running': (('vdr_var_identity', 'vdr_type', 'vdr_drw_number', 'vdr_dvn_number'),
                                 ('ticket_result', 'division'),
                                 'every scored ticket with every division of the game, counted in draw order within '
                                 'the track: each row counts that draw and earlier ones, never later. The scored '
                                 'tickets are multiplied by the divisions'),
    'v_track_running': (('vtr_var_identity', 'vtr_type', 'vtr_drw_number'), ('ticket_result', 'barrel'),
                        'every scored ticket, added up in draw order within its track'),
    'v_track_measure': (('vtm_drw_number', 'vtm_var_identity', 'vtm_type', 'vtm_mea_id'), ('track_result',),
                        'the rows of the wide table times the tested measures'),
    'v_track_rank': (('vtk_drw_number', 'vtk_var_identity', 'vtk_type', 'vtk_srt_id'), ('track_result',),
                     'the rows of the wide table times the SORTS: a measure with three sorts gives three rows, which '
                     'is why ranks are kept out of v_track_measure'),
    'v_method_measure': (('vmm_drw_number', 'vmm_var_identity', 'vmm_mea_id'), ('method_result',),
                         'the rows of the wide table times the measures of a whole method'),
    'v_method_rank': (('vmk_drw_number', 'vmk_var_identity', 'vmk_srt_id'), ('method_result',),
                      'the rows of the wide table times the sorts of a whole method'),
    'v_at_a_glance_counts': (('vag_drw_number', 'vag_var_identity', 'vag_type'), ('v_track_measure', 'measure'),
                             'the tall view\'s rows of TESTED measures, gathered to one row a track and draw'),
    'v_ov1_line_numeric': (('von_ovs_id', 'von_drw_number'), ('ov1_line',), 'every line of both series'),
    'v_fair_one_in': (('vfo_what', 'vfo_key'), ('game', 'division', 'main_hit_chance', 'event'),
                      'the four tables\' fair chances, one after another'),
    'v_results_version_unmatched': (('vru_record', 'vru_drw_number', 'vru_var_identity'),
                                    ('forecast', 'scoring', 'results_version'),
                                    'the forecasts and the scores whose version and digest have no ledger line; '
                                    'normally no row at all'),
    'v_dictionary_report': (('vdc_table', 'vdc_field'), ('dictionary', 'supplied_object'),
                            'every row of the dictionary, with its table\'s own words joined on')}


# Where the model repeats or combines on purpose (paper A, section 4.3): (the fields, what is repeated or combined, why,
# which value is the authority and what keeps them in step). Not each is a departure from third normal form.
REPEATED_ON_PURPOSE = (
    (('drw_has_drawn_results',), 'follows from the last accepted draw', 'the owner asked for a real field',
     'the accepted results; the build fails on any difference'),
    (('trk_MR7_MAIN_Z_low', 'trk_MR7_MAIN_excess_sigma_low'),
     'in the two wide tables, the sigmas and Z of every exact measure follow from its logarithms',
     'they are the reports\' own values', 'the CSV, each cell loaded as written and none recalculated'),
    (('mdf_mean_mid_rank', 'mdf_mean_frozen_place'), 'follow from the totals beside them',
     'they are the figures the workbook shows', 'the totals; the build checks each mean against its own'),
    (('gam_fair_any_prize_FRACTION', 'bar_fair_top_wins_FRACTION'),
     'the exact text p/q beside its number, for every _FRACTION field', 'exactness kept, and a number to compute with',
     'the text; the build makes the number from it'),
    (('trk_tags', 'trk_missing_reasons', 'mth_tags'), 'several words in one cell, as in every tags field',
     'kept as reported; splitting them would be a new reading', 'the CSV'),
    (('var_family', 'var_name'), 'the two parts of var_identity', 'to select by family',
     'the identity; a rule of the table holds the three together'),
    (('fnm_frozen_place',), 'the stored order beside the score, from which it does not follow where scores are tied',
     'tied scores are ordered once and frozen',
     'the forecast\'s own line; the build checks that the places run from 1 to the barrel\'s size'),
    (('dnm_is_supplementary', 'dnm_is_powerball', 'dnm_bar_id'), 'follow from dnm_role',
     'flags the owner asked for, and a joining field', 'the role; rules of the table hold them to it'),
    (('hit_k_3_is_attainable',), 'follows from the cells after it', 'tells two different empties apart',
     'the file\'s cells; rules of the table and the build hold them together'),
    (('hit_scored', 'hit_grid_tag', 'hit_low_n'), 'facts of a track, repeated on each of its events',
     'the CSV has them so', 'the CSV; the build checks that they are the same on every event of a track at a draw'))


@dataclass
class Reference:
    """One enforced reference: the child's fields, in sequence, and the parent's fields they join.

    number: as the documents name it (R01 ...).  parent_required: every child field is NOT NULL, so the parent is
    exactly one, not none or one.  at_most_one_child: the child's fields hold one of its unique keys, or it is a
    table of one row.  identifying: every child field is part of the child's primary key."""
    number: int
    parent: str
    child: str
    child_fields: list
    parent_fields: list
    parent_required: bool
    at_most_one_child: bool
    identifying: bool


@dataclass
class Thing:
    """A table or a view of a definition.  kind: 'table' or 'view'.  group: for example 'B. the accepted results'.
    fields: [(name, type, never empty, its place in the primary key or 0)]; a view's type is '' (the dictionary has
    it).  unique_keys: each a list of fields in order, the primary key first.  single_row: held to one row."""
    name: str
    kind: str
    group: str
    sql: str
    fields: list = field(default_factory=list)
    unique_keys: list = field(default_factory=list)
    single_row: bool = False


@dataclass
class Model:
    """A game's definition and its dictionary, read.  rules: {field: the rule on its own line}.  version: the
    definition's.  by_hand: the dictionary without its made entries, whose words the patterns hold."""
    game: str
    version: int
    things: list
    references: list
    rules: dict
    dictionary: object
    by_hand: object

    def of_kind(self, kind: str) -> list:
        """The tables, or the views, in the definition's order."""
        return [thing for thing in self.things if thing.kind == kind]

    def groups(self) -> list:
        """The groups of the tables, in order, each once."""
        return list(dict.fromkeys(thing.group for thing in self.of_kind('table')))


def fill(words: str, indent: str = '') -> str:
    """Words wrapped to WIDTH at whole words, each line after the first indented."""
    return textwrap.fill(words, WIDTH, subsequent_indent=indent, break_long_words=False, break_on_hyphens=False)


def unique_keys_of(database, thing: Thing) -> list:
    """A table's unique keys, each a list of fields in order: the primary key, then the others."""
    key = [row[0] for row in sorted((f for f in thing.fields if f[3]), key=lambda f: f[3])]
    keys = [key] if key else []
    for index in database.execute(f'PRAGMA index_list({thing.name})').fetchall():
        if index[2] and index[3] == 'u':
            keys.append([row[2] for row in database.execute(f'PRAGMA index_info({index[1]})')])
    return keys


def references_of(database, thing: Thing, first: int) -> list:
    """A table's enforced references as SQLite reports them, in the order they are written, numbered from first."""
    found = {}
    for row in database.execute(f'PRAGMA foreign_key_list({thing.name})'):
        found.setdefault(row[0], (row[2], []))[1].append((row[1], row[3], row[4]))
    never_empty, made = {f[0] for f in thing.fields if f[2]}, []
    for identity in sorted(found, reverse=True):                # SQLite numbers them from the last written
        parent, pairs = found[identity]
        child = [pair[1] for pair in sorted(pairs)]
        made.append(Reference(first + len(made), parent, thing.name, child, [pair[2] for pair in sorted(pairs)],
                              set(child) <= never_empty,
                              thing.single_row or any(set(key) <= set(child) for key in thing.unique_keys),
                              bool(thing.unique_keys) and set(child) <= set(thing.unique_keys[0])))
    return made


def read_model(game: str, tree_root: Path = TREE_ROOT) -> Model:
    """A game's definition, run in memory and read back, with its dictionary source.

    Refuses as the readers it uses do: db_definitions.DefinitionRefused, db_dictionary.DictionaryRefused,
    windows_text.TextRefused; and sqlite3.Error for a definition that is not valid SQL."""
    text = definitions.text_at(definitions.file_of(tree_root, definitions.DEFINITION_NAME, game))
    source = definitions.text_at(definitions.file_of(tree_root, definitions.DICTIONARY_NAME, game))
    group, groups, rules = '', {}, {}
    for line in text.split('\n'):
        if GROUP_LINE.match(line):
            group = '. '.join(GROUP_LINE.match(line).groups())
        elif CREATE_LINE.match(line):
            groups[CREATE_LINE.match(line)[1]] = group
        elif OWN_RULE.match(line):
            rules[OWN_RULE.match(line)[1]] = OWN_RULE.match(line)[2]
    things, references = [], []
    database = sqlite3.connect(':memory:')
    try:
        database.executescript(text)
        for kind, name, sql in database.execute("SELECT type, name, sql FROM sqlite_master WHERE type IN ('table', "
                                                "'view') ORDER BY type, rowid").fetchall():
            thing = Thing(name, kind, groups[name], sql, single_row=bool(SINGLE_ROW.search(sql)))
            thing.fields = [(row[1], row[2], bool(row[3]) or bool(row[5]), row[5])
                            for row in database.execute(f'PRAGMA table_info({name})')]
            if kind == 'table':
                thing.unique_keys = unique_keys_of(database, thing)
                references += references_of(database, thing, len(references) + 1)
            things.append(thing)
        version = database.execute('PRAGMA user_version').fetchone()[0]
    finally:
        database.close()
    return Model(game, version, things, references, rules, db_dictionary.read_dictionary(source),
                 db_dictionary.read_dictionary(definitions.hand_text(source)))


# ---- The diagrams. ----

def marks_of(thing: Thing, references: list) -> dict:
    """{field: 'PK', 'FK', 'UK' or a combination} for a table's key fields, in the table's own field order."""
    primary = thing.unique_keys[0] if thing.unique_keys else []
    other = {name for key in thing.unique_keys[1:] for name in key}
    foreign = {name for reference in references if reference.child == thing.name for name in reference.child_fields}
    marks = {}
    for name, *_ in thing.fields:
        held = [word for word, there in (('PK', name in primary), ('FK', name in foreign), ('UK', name in other))
                if there]
        if held:
            marks[name] = ', '.join(held)
    return marks


def joined_parts(model: Model, group: str) -> list:
    """The tables of a group in the parts that are drawn apart, so that each diagram is small enough to read, as lists
    of names in the definition's order: the group's tables that are joined to one another, directly or through others,
    go together; one joined only to tables of other groups is a part by itself; those that refer to nothing and that
    nothing of the group refers to are one last part."""
    names = [thing.name for thing in model.of_kind('table') if thing.group == group]
    parts, children = [[name] for name in names], {reference.child for reference in model.references}
    for reference in model.references:
        if reference.child in names and reference.parent in names:
            meeting = [part for part in parts if reference.parent in part or reference.child in part]
            parts = [part for part in parts if part not in meeting] + [sum(meeting, [])]
    parts = sorted((sorted(part, key=names.index) for part in parts), key=lambda part: names.index(part[0]))
    alone = [part[0] for part in parts if len(part) == 1 and part[0] not in children]
    return [part for part in parts if part[0] not in alone] + ([alone] if alone else [])


def overview_lines(model: Model) -> list:
    """The whole model on one diagram, names and references only. The tables that have children in more than one group
    would cross it with lines, so their children are listed under it."""
    of_table = {thing.name: thing for thing in model.of_kind('table')}
    pairs = list(dict.fromkeys((reference.parent, reference.child) for reference in model.references))
    hubs = [name for name in of_table if len({of_table[child].group for parent, child in pairs if parent == name}) > 1]
    drawn = [(parent, child) for parent, child in pairs if parent not in hubs]
    lines = [fill('An arrow goes from a parent to its child. '
                  + ' and '.join(', '.join(f'`{name}`' for name in hubs).rsplit(', ', 1))
                  + ' are parents of tables in several groups; their children are listed below, not drawn. A table '
                  'that is not here has no arrow to show.'), '', '```mermaid', 'flowchart LR',
             *[f'    {parent} --> {child}' for parent, child in drawn], '```', '']
    return lines + [fill(f'- `{hub}` is a parent of: ' + ', '.join(child for parent, child in pairs if parent == hub)
                         + '.', '  ') for hub in hubs]


def link_line(reference: Reference) -> str:
    """One reference as a line of a Mermaid diagram: its two ends, whether it is identifying, and as its label its
    number and the joining fields at both ends, each pair on a line of its own."""
    label = '<br/>'.join([f'R{reference.number:02}', *(f'{above} = {below}' for above, below in zip(
        reference.parent_fields, reference.child_fields))])
    return (f'    {reference.parent} {"||" if reference.parent_required else "|o"}'
            f'{"--" if reference.identifying else ".."}{"o|" if reference.at_most_one_child else "o{"} '
            f'{reference.child} : "{label}"')


def part_diagram(model: Model, names: list) -> list:
    """The Crow's Foot diagram (Mermaid) of the tables named, with their key fields, as lines."""
    lines = ['```mermaid', 'erDiagram']
    lines += [link_line(reference) for reference in model.references if reference.child in names]
    for thing in [thing for thing in model.of_kind('table') if thing.name in names]:
        kinds = {name: kind for name, kind, *_ in thing.fields}
        lines.append(f'    {thing.name} {{')
        lines += [f'        {kinds[name]} {name} {mark}' + (f' "{FIELD_WORDS[name]}"' if name in FIELD_WORDS else '')
                  for name, mark in marks_of(thing, model.references).items()]
        lines.append('    }')
    return lines + ['```']


def plain_lines(names: list) -> list:
    """What the tables of a diagram are, in plain words, as lines; [] if none of them has any."""
    said = [fill(f'- `{name}`: {TABLE_WORDS[name]}.', '  ') for name in names if name in TABLE_WORDS]
    return ['In plain words:', '', *said, ''] if said else []


def reference_lines(model: Model, names: list) -> list:
    """Every enforced reference of the tables named, with both its ends, as lines."""
    single, lines = {thing.name for thing in model.things if thing.single_row}, []
    for reference in [reference for reference in model.references if reference.child in names]:
        parents = 'exactly one parent' if reference.parent_required else 'no parent or one'
        children = 'at most one child' if reference.at_most_one_child else 'any number of children'
        lines += ['', fill(f'**R{reference.number:02}. `{reference.parent}` to `{reference.child}`.** A child has '
                           f'{parents}; a parent has {children}'
                           + (' (the child table holds one row at most)' if reference.child in single else '')
                           + f'. {"Identifying" if reference.identifying else "Not identifying"}.'), '']
        lines += [f'- `{above}` = `{below}`' for above, below in zip(reference.parent_fields, reference.child_fields)]
        words = BUILD_CHECKS.get((reference.parent, reference.child))
        if words:
            lines.append(fill(f'- The build makes sure of: {words}.', '  '))
    return lines


def diagrams_text(model: Model) -> str:
    """The whole of a game's diagrams document, with line feeds."""
    lines = [f'# The diagrams and keys of {model.game}\'s results database', '',
             fill(f'Definition version {model.version}. Made by DEV\'s tool `db_documents.py` from '
                  f'`system/definition_{model.game}.sql`, read back from SQLite; never edited by hand. What each field '
                  f'means is in `DB_FIELD_REPORT_{model.game}.md`; how to work in a database is in `DB_README.md`. '
                  'GitHub draws the diagrams when this file is opened there; a plain text editor shows their text.'),
             '', '## 1. How to read it', '']
    lines += [fill('- ' + words, '  ') for words in (
        '`||` exactly one; `|o` none or one; `o{` any number; `o|` none or one. The parent is on the left.',
        'A solid line: every joining field is part of the child\'s primary key (identifying). A dashed line: not.',
        'A line\'s label is the reference\'s number and the fields it joins, the parent\'s first. Under each diagram '
        'is every reference in it again, in words, with what each end can have.',
        'The diagrams show what SQLite ENFORCES. What the build makes sure of beyond that (exactly two, exactly six) '
        'is said under the diagram, and is not drawn.',
        'PK, FK and UK mark the fields of the primary key, of a reference (a foreign key) and of another unique key, '
        'in the table\'s own field order. Section 4 gives each key\'s own order.',
        'Some fields have a few plain words beside them, and some diagrams a list above them, in the owner\'s own '
        'terms: a ticket is a prediction, and "as at" a draw is a report that runs through it.',
        'Every box is a table. The supplied views are drawn apart, in section 6.',
        'A table drawn in a group that is not its own is the parent of a table there; it is shown without fields.')]
    lines += ['', '## 2. The whole model, names only', '', *overview_lines(model), '',
              '## 3. The tables in detail: each group\'s keys and references']
    for group in model.groups():
        lines += ['', f'### {group}']
        for names in joined_parts(model, group):
            lines += ['', '#### ' + ', '.join(f'`{name}`' for name in names), '', *plain_lines(names),
                      *part_diagram(model, names),
                      *reference_lines(model, names)]
    lines += ['',
              '## 4. Every unique key, fields in order', '']
    for thing in model.of_kind('table'):
        keys = ['(' + ', '.join(key) + ')' for key in thing.unique_keys]
        lines.append(fill(f'- `{thing.name}`: primary key {keys[0]}'
                          + ('; also unique: ' + '; '.join(keys[1:]) if keys[1:] else '') + '.', '  '))
    lines += ['', '## 5. Joins that are real and not enforced', '']
    lines += [fill(f'- `{source}` to `{target}`, on {on}. Not enforced: {why}.', '  ')
              for source, target, on, why in LOGICAL_JOINS]
    lines += ['', '## 6. The supplied views: what each reads, its own key, and how its rows are made', '', '```mermaid',
              'flowchart LR']
    views = model.of_kind('view')
    lines += [f'    {source} --> {view.name}' for view in views for source in VIEW_CONTRACTS[view.name][1]]
    lines += ['```', '']
    for view in views:
        key, reads, made = VIEW_CONTRACTS[view.name]
        lines.append(fill(f'- `{view.name}`: {model.dictionary.objects[view.name][1]}. **Its own key:** '
                          f'{", ".join(key)}. **Reads:** {", ".join(reads)}. **Rows:** {made}.', '  '))
    lines += ['', '## 7. Where the model repeats or combines on purpose', '',
              fill('The model starts from third normal form: each fact once, in the table whose key it depends on. '
                   'These are the places where it repeats or combines on purpose. Most depart from that form; not all: '
                   'a frozen place, for one, does not follow from tied scores.'), '']
    lines += [fill(f'- {", ".join(f"`{name}`" for name in names)}: {what}. Why: {why}. The authority: {authority}.',
                   '  ') for names, what, why, authority in REPEATED_ON_PURPOSE]
    return '\n'.join(lines) + '\n'


# ---- The field report. ----

def entry_words(entry, may_be_empty: bool, rule: str) -> str:
    """What the report says of a field after its name, type and key: its emptiness, origin, source, meaning, unit and
    rule. For example ', may be empty (DEV). LOADER, from records/INSTALLED.json. The release last applied ...'."""
    words = f', may be empty ({entry.null_means})' if may_be_empty else ''
    words += f'. {entry.origin}' + ('' if entry.source == '-' else f', from {entry.source}')
    words += f'. {entry.meaning[0].upper()}{entry.meaning[1:]}'
    words += '' if words.endswith('.') else '.'
    words += f' Unit: {entry.unit}.' if entry.unit else ''
    return words + (f' Must satisfy: `{rule}`.' if rule else '')


def field_line(model: Model, thing: Thing, item: tuple) -> str:
    """One field of a table or a view, as the report has it."""
    name, declared, never_empty, place = item
    entry = model.dictionary.entries[name]
    of_table = thing.kind == 'table'
    empty = not never_empty if of_table else bool(entry.null_means)
    return fill(f'- `{name}` {declared if of_table else entry.view_type}'
                + (f', key {place} of {len(thing.unique_keys[0])}' if place else '')
                + entry_words(entry, empty, model.rules.get(name, '')), '  ')


def rules_across(sql: str) -> list:
    """The rules of a table that hold across its fields: each CHECK that begins a line of its own, however many lines
    it runs over."""
    found, joined = [], ''
    for line in sql.split('\n'):
        line = line.strip()
        joined = f'{joined} {line}' if joined else line if line.startswith('CHECK (') else ''
        if joined and joined.count('(') == joined.count(')'):
            found.append(joined.rstrip(',')[len('CHECK ('):-1])
            joined = ''
    return found


def patterned_fields(model: Model, kind: str) -> dict:
    """The many like fields of a wide table: {field: (the pattern that has its words, the measure or sort)}, for
    example {'trk_MR7_MAIN_Z_low': ('trk.Z_low', 'MR7.MAIN'), ...}. A field with an entry by hand is not among them."""
    laws = fair_laws.laws_of_game(model.game)
    columns = fields.report_columns(laws, kind)
    tested = fields.track_measures(laws) if kind == fields.TRACKS else fields.method_measures(laws)
    found = {}
    for column, item in zip(columns, fields.headings_of(kind, columns)):
        if item.disposition == fields.ROW and item.field not in model.by_hand.entries:
            key, _, name = definitions._pattern_and_name(kind, column, tested)
            found[item.field] = (key, name)
    return found


def only_in_the_wide_table(model: Model, table: str) -> list:
    """The fields of a wide table that no tall view gives, in order: they are read in the wide table alone."""
    read = {word for view in model.of_kind('view') if VIEW_CONTRACTS[view.name][1] == (table,)
            for word in re.findall(r'\w+', view.sql)}
    thing = next(thing for thing in model.things if thing.name == table)
    return [name for name, _, _, place in thing.fields if name not in read and not place]


def wide_lines(model: Model, thing: Thing, kind: str) -> list:
    """The fields of a wide table: those with words of their own, in full; then the patterns the others follow; then
    every one of those by name, under its measure or its sort."""
    patterned = patterned_fields(model, kind)
    types = {name: declared for name, declared, *_ in thing.fields}
    laws = fair_laws.laws_of_game(model.game)
    registry = ([*measures.measures_of(laws), *measures.sorts_of(laws)] if kind == fields.TRACKS else
                [*measures.method_measures_of(laws), *measures.method_sorts_of(laws)])
    words = {item.identity: item.title + (f'. {item.meaning}' if hasattr(item, 'meaning') else '')
             for item in registry}
    own = [item for item in thing.fields if item[0] not in patterned]
    lines = [field_line(model, thing, item) for item in own]
    acronym = model.dictionary.objects[thing.name][0]
    lines += ['', fill(f'**The other {len(patterned)} fields follow {len({key for key, _ in patterned.values()})} '
                       'patterns,** one for each part of a measure and two for a sort. In a field\'s name the '
                       'measure\'s or sort\'s own name has "_" for each "." and "-".'), '']
    for key in dict.fromkeys(key for key, _ in patterned.values()):
        part, entry = key.split('.', 1)[1], model.dictionary.patterns[key]
        example = next(name for name, (held, _) in patterned.items() if held == key)
        shape = (f'{acronym}_{fields.RANK_WORD}_<sort>' if part == 'rank' else
                 f'{acronym}_{fields.TAGS_WORD}_<sort>' if part == 'tags' else f'{acronym}_<measure>_{part}')
        lines.append(fill(f'- `{shape}` {types[example]}'
                          + entry_words(entry, bool(entry.null_means),
                                        model.rules.get(example, '').replace(example, shape)), '  '))
    lines += ['', '**Each measure, with what it measures in the reports\' own words, and each sort; and its fields:**',
              '']
    under = {}
    for name, (_, owner) in patterned.items():
        under.setdefault(owner, []).append(name)
    lines += [fill(f'- **{owner}**, {words[owner].rstrip(".")}. Fields: '
                   + ', '.join(f'`{name}`' for name in names) + '.', '  ')
              for owner, names in under.items()]
    alone = only_in_the_wide_table(model, thing.name)
    view = 'v_track_measure` and `v_track_rank' if kind == fields.TRACKS else 'v_method_measure` and `v_method_rank'
    return lines + ['', fill(f'**Only here.** The tall views `{view}` give the parts that every measure has, and the '
                             'ranks. These are read in this table alone: ' + ', '.join(f'`{name}`' for name in alone)
                             + '.')]


def thing_lines(model: Model, thing: Thing) -> list:
    """One table or view of the field report, as lines: what one row is, its keys and references, and its fields."""
    acronym, words = model.dictionary.objects[thing.name]
    kind = 'view' if thing.kind == 'view' else 'table held to one row' if thing.single_row else 'table'
    lines = ['', f'### `{thing.name}`', '', fill(f'A {kind}; its fields begin `{acronym}_`. **One row is** {words}.')]
    if thing.kind == 'view':
        key, reads, made = VIEW_CONTRACTS[thing.name]
        lines.append(fill(f'Its own key: ({", ".join(key)}). Reads: {", ".join(reads)}. Rows: {made}.'))
    else:
        keys = ['(' + ', '.join(key) + ')' for key in thing.unique_keys]
        lines.append(fill(f'Primary key {keys[0]}'
                          + ('; also unique: ' + '; '.join(keys[1:]) if keys[1:] else '') + '.'))
        made = [f'R{r.number:02}, ({", ".join(r.child_fields)}) = `{r.parent}` ({", ".join(r.parent_fields)})'
                for r in model.references if r.child == thing.name]
        used = [f'`{r.child}` (R{r.number:02})' for r in model.references if r.parent == thing.name]
        lines += [fill('Refers to: ' + '; '.join(made) + '.')] if made else []
        lines += [fill('Referred to by: ' + ', '.join(used) + '.')] if used else []
        rules = rules_across(thing.sql)
        if rules:
            lines.append(fill('Rules across its fields: ' + '; '.join(f'`{rule}`' for rule in rules) + '.'))
    wide = {table: kind for kind, (table, _) in fields.ROW_TABLE.items() if table in definitions.DEFINITION_PARTS}
    return lines + [''] + (wide_lines(model, thing, wide[thing.name]) if thing.name in wide else
                           [field_line(model, thing, item) for item in thing.fields])


def source_names(tree_root: Path, game: str) -> list:
    """The short names of sources, as the dictionary source's own head explains them, one line for each."""
    text = definitions.text_at(definitions.file_of(tree_root, definitions.DICTIONARY_NAME, game))
    lines, inside = [], False
    for line in text.split('\n'):
        if line.startswith('# THE SHORT NAMES USED FOR SOURCES'):
            inside = True
        elif inside and not line.startswith('#   '):
            break
        elif inside:
            lines.append(line[4:].rstrip())
    return lines


def report_text(model: Model, tree_root: Path = TREE_ROOT) -> str:
    """The whole of a game's field report, with line feeds."""
    count = sum(len(thing.fields) for thing in model.things)
    lines = [f'# The field report of {model.game}\'s results database', '',
             fill(f'Definition version {model.version}: {len(model.of_kind("table"))} tables, '
                  f'{len(model.of_kind("view"))} supplied views, {count:,} fields. Made by DEV\'s tool '
                  f'`db_documents.py` from `system/definition_{model.game}.sql` and '
                  f'`system/dictionary_{model.game}.txt`; never edited by hand. The same words are in every built '
                  f'database: `SELECT * FROM v_dictionary_report`. The keys and references are drawn in '
                  f'`DB_DIAGRAMS_{model.game}.md`, whose numbers (R01 ...) are used here. The fields that are easy to '
                  'misread are in `DB_README.md`.'), '',
             fill('**How a field is written:** its name and type; "key n of m" if it is in the primary key; "may be '
                  'empty" with what empty (NULL) means, or nothing if it never is; its origin and source; its meaning; '
                  'its unit where that is not plain; the rule it must satisfy. No field has a default: the '
                  'build writes every value.'), '', ORIGIN_WORDS, '',
             '**The short names of sources:**', '', '```text', *source_names(tree_root, model.game), '```']
    shown = ''
    for thing in model.things:
        if thing.group != shown:
            shown = thing.group
            lines += ['', f'## {shown}']
        lines += thing_lines(model, thing)
    return '\n'.join(lines) + '\n'


# ---- The command. ----

def documents(game: str, tree_root: Path = TREE_ROOT) -> dict:
    """The two documents of a game as this tool makes them now: {file name: text with line feeds}."""
    model = read_model(game, tree_root)
    return {REPORT_NAME.format(game=game): report_text(model, tree_root),
            DIAGRAMS_NAME.format(game=game): diagrams_text(model)}


def differences(game: str, tree_root: Path = TREE_ROOT) -> list:
    """The names of a game's documents that are not there or not what this tool makes now; [] if both are right."""
    return [name for name, text in documents(game, tree_root).items()
            if not (tree_root / DB_FOLDER / name).is_file()
            or (tree_root / DB_FOLDER / name).read_bytes() != windows_text.text_bytes(text)]


def main(arguments: list, tree_root: Path = TREE_ROOT) -> int:
    """Run the command. arguments: [CHECK] or [WRITE]; CHECK if none is given.
    Returns 0 if the documents are right (CHECK) or were written (WRITE), 1 if CHECK found one that is not, 2 if the
    command or a file is refused."""
    windows_text.set_up_standard_streams()
    say = windows_text.say_line
    word = arguments[0].upper() if arguments else CHECK
    if word not in (CHECK, WRITE) or len(arguments) > 1:
        say(f'REFUSED: the command is "{CHECK}" (compare, change nothing) or "{WRITE}" (write the documents). Nothing '
            f'was done.')
        return 2
    say(f'DB DOCUMENTS - START - {word} in {tree_root}: the field report and the diagrams of each game.')
    try:
        wrong = {game: differences(game, tree_root) for game in fields.GAMES}
        if word == WRITE:
            for game, names in wrong.items():
                made = documents(game, tree_root)
                for name in names:
                    (tree_root / DB_FOLDER / name).write_bytes(windows_text.text_bytes(made[name]))
                    say(f'  written: {name}')
            wrong = {}
    except (ValueError, sqlite3.Error) as fault:                # each reader's own refusal is a ValueError
        say(f'REFUSED: {type(fault).__name__}: {fault}')
        say('DB DOCUMENTS - END - refused; see the line above.')
        return 2
    names = [name for found in wrong.values() for name in found]
    for name in names:
        say(f'  DIFFERENT: {name}')
    say('DB DOCUMENTS - END - the documents are '
        + ('NOT what the definitions and dictionaries give now: run WRITE.' if names else
           'exactly what the definitions and dictionaries give.'))
    return 1 if names else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
