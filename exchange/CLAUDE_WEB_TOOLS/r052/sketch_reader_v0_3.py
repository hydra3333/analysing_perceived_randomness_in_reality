"""R-052 stage 3: read the model sketch v0.3 back from SQLite, for the check and the two generators.

What this file is for
    One piece of shared code (coding practices, section 5): check_model_sketch_v0_3.py, make_dmd_v0_3.py and
    make_field_report_v0_3.py all need the sketch's tables, views, fields, keys and references as SQLite itself
    reports them, and the few words the sketch's comments carry (each object's group, acronym and one-line meaning).
    The sketch is one common file and one small file for each game (the view whose fields differ by game).
Which part of the design it carries out
    exchange/Claude_R052_Stage_3_Model_And_Loader_Design_v0_4_20261223.md, sections 4 and 5.
Which of the project's own modules it uses
    dictionary_seed_v0_3 (beside this file): every field's origin, source and meaning, and a view field's type.
What uses it
    The three programs named above. It reads the sketch and nothing else; it touches no tree and no result.
"""
import importlib.util
import re
import sqlite3
from dataclasses import dataclass, field
from pathlib import Path

HERE = Path(__file__).resolve().parent
# The sketch this reader reads: the common file, each game's own file, and the seed of its dictionary.
GAMES = ('POWERBALL', 'OZLOTTO')
SKETCH = HERE / 'model_sketch_v0_3.sql'
GAME_SKETCH = {game: HERE / f'model_sketch_v0_3_{game}.sql' for game in GAMES}
SEED_FILE = HERE / 'dictionary_seed_v0_3.py'
# The group the supplied views belong to, for a view that lies in a game's own file.
VIEW_GROUP = 'H. supplied views (each derived; none stores)'
# How the sketch's comments mark a group of objects, and an object's acronym and meaning.
GROUP_LINE = re.compile(r'-- -+ ([A-H])\. (.+)')
OBJECT_LINE = re.compile(r'CREATE (TABLE|VIEW) (\w+) (?:\(|AS)\s*-- (\w+): (.+)')
# A table that can hold one row only: its key is one field that a CHECK holds at 1.
SINGLE_ROW = re.compile(r'PRIMARY KEY CHECK \(\w+ = 1\)')
# The supplied views' contracts: view -> (its logical key, what it reads, how its rows are made). A view stores
# nothing and has no enforced key; the check holds each key unique on planted rows and each list of sources true.
VIEW_CONTRACTS = {
    'v_draw_sorted': (['vds_drw_number', 'vds_sorted_place'], ['drawn_number'],
                      'the main numbers only, numbered in rising order within a draw'),
    'v_target_coverage': (['vtc_drw_number', 'vtc_var_identity'], ['variant', 'draw', 'forecast', 'scoring'],
                          'EVERY pair of an included variant and a draw (a cross join), with its forecast and its '
                          'scoring joined on where they exist; nothing is left out, so the row count is variants '
                          'times draws'),
    'v_forecast_number_hit': (['vfh_drw_number', 'vfh_var_identity', 'vfh_bar_id', 'vfh_number'],
                              ['forecast_number', 'draw', 'drawn_number'],
                              'every number of every FORECAST, with the drawn numbers joined on twice (as a number '
                              'of its own barrel; as a supplementary); neither join can match more than one row'),
    'v_ticket_number_hit': (['vth_drw_number', 'vth_var_identity', 'vth_bar_id', 'vth_type', 'vth_position'],
                            ['ticket_number', 'v_forecast_number_hit'], 'every number of every ticket, in its order'),
    'v_forecast_number_rank': (['vfr_drw_number', 'vfr_var_identity', 'vfr_bar_id', 'vfr_number'],
                               ['forecast_number'],
                               'every number of every FORECAST, ranked within its forecast and barrel'),
    'v_track_division_running': (['vdr_var_identity', 'vdr_type', 'vdr_drw_number', 'vdr_dvn_number'],
                                 ['ticket_result', 'division'],
                                 'every scored ticket crossed with every division of the game, counted in draw '
                                 'order within the track: each row counts that draw and earlier ones, never later'),
    'v_track_running': (['vtr_var_identity', 'vtr_type', 'vtr_drw_number'], ['ticket_result', 'barrel'],
                        'every scored ticket, added up in draw order within its track'),
    'v_track_measure': (['vtm_drw_number', 'vtm_var_identity', 'vtm_type', 'vtm_mea_id'], ['track_result'],
                        'one row of the wide table for each tested measure (a UNION ALL, made by the tool that '
                        'makes the wide table): rows are the wide rows times the tested measures'),
    'v_track_rank': (['vtk_drw_number', 'vtk_var_identity', 'vtk_type', 'vtk_srt_id'], ['track_result'],
                     'one row of the wide table for each SORT: a measure with three sorts gives three rows, which '
                     'is why ranks are kept out of v_track_measure'),
    'v_method_measure': (['vmm_drw_number', 'vmm_var_identity', 'vmm_mea_id'], ['method_result'],
                         'one row of the wide table for each method measure'),
    'v_method_rank': (['vmk_drw_number', 'vmk_var_identity', 'vmk_srt_id'], ['method_result'],
                      'one row of the wide table for each method sort'),
    'v_at_a_glance_counts': (['vag_drw_number', 'vag_var_identity', 'vag_type'], ['v_track_measure', 'measure'],
                             'the tall view\'s rows of TESTED measures, grouped to one row a track and draw'),
    'v_ov1_line_numeric': (['von_ovs_id', 'von_drw_number'], ['ov1_line'], 'every line of both series'),
    'v_fair_one_in': (['vfo_what', 'vfo_key'], ['game', 'division', 'main_hit_chance', 'event'],
                      'the four tables\' fair chances, one after another'),
    'v_results_version_unmatched': (['vru_record', 'vru_drw_number', 'vru_var_identity'],
                                    ['forecast', 'scoring', 'results_version'],
                                    'the forecasts and the scores whose version and digest have no ledger line; '
                                    'normally no row at all'),
    'v_dictionary_report': (['vdc_table', 'vdc_field'], ['dictionary', 'supplied_object'],
                            'every dictionary row with its table\'s own words joined on'),
    'v_draw_wide': (['vdw_drw_number'], ['draw', 'drawn_number'],
                    'every draw, pending ones too, with its numbers gathered onto the one row')}


@dataclass
class Reference:
    """One enforced reference: the child's fields, in sequence, and the parent's fields they join."""
    number: int
    parent: str
    child: str
    child_fields: list
    parent_fields: list
    parent_required: bool       # True if every child field is NOT NULL: the parent is exactly one, not none or one
    at_most_one_child: bool     # True if the child's fields hold one of its unique keys, or it is a one-row table
    identifying: bool           # True if every child field is part of the child's primary key


@dataclass
class Thing:
    """A table or a view of the sketch. fields: [(name, type, not_null, place in the primary key or 0)]; a view's
    field has '' for its type here (the seed states it)."""
    name: str
    kind: str
    group: str
    acronym: str
    words: str
    sql: str
    fields: list = field(default_factory=list)
    unique_keys: list = field(default_factory=list)     # each a list of field names in order; the primary key first
    single_row: bool = False                            # True for a table that a CHECK holds to one row


def seed() -> dict:
    """The dictionary seed's entries: {field: (origin, source, meaning, unit, null_means, view_type)}."""
    spec = importlib.util.spec_from_file_location('dictionary_seed_v0_3', SEED_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.seed()


def sketch_text(game: str) -> str:
    """The whole sketch of one game as one text: the common file, then that game's own file."""
    return SKETCH.read_text(encoding='utf-8') + '\n' + GAME_SKETCH[game].read_text(encoding='utf-8')


def open_sketch(game: str = 'POWERBALL'):
    """A new database in memory with one game's sketch run in it. Returns the connection, foreign keys on."""
    database = sqlite3.connect(':memory:')
    database.executescript(sketch_text(game))
    database.execute('PRAGMA foreign_keys = ON')
    return database


def read_sketch(database, game: str = 'POWERBALL') -> tuple:
    """What the sketch holds. Returns (things, references): the tables and then the views, each in the sketch's
    own order, and every enforced reference, numbered in that order, for example Reference(5, 'forecast',
    'forecast_number', ['fnm_drw_number', 'fnm_var_identity'], ['fct_drw_number', 'fct_var_identity'], True, False,
    True)."""
    group, marks = '', {}
    for line in sketch_text(game).splitlines():
        if GROUP_LINE.match(line):
            group = GROUP_LINE.match(line)[1] + '. ' + GROUP_LINE.match(line)[2]
        elif OBJECT_LINE.match(line):
            kind, name, acronym, words = OBJECT_LINE.match(line).groups()
            marks[name] = (VIEW_GROUP if kind == 'VIEW' else group, acronym, words)
    things, references = [], []
    rows = database.execute("SELECT type, name, sql FROM sqlite_master WHERE type IN ('table', 'view') "
                            "ORDER BY type, rowid").fetchall()
    for kind, name, sql in rows:
        thing = Thing(name, kind, *marks[name], sql)
        thing.fields = [(row[1], row[2], bool(row[3]) or bool(row[5]), row[5])
                        for row in database.execute(f'PRAGMA table_info({name})')]
        key = [row[0] for row in sorted((f for f in thing.fields if f[3]), key=lambda f: f[3])]
        thing.unique_keys = [key] if key else []
        for index in database.execute(f'PRAGMA index_list({name})').fetchall():
            if index[2] and index[3] == 'u':
                thing.unique_keys.append([row[2] for row in database.execute(f'PRAGMA index_info({index[1]})')])
        thing.single_row = kind == 'table' and bool(SINGLE_ROW.search(sql))
        things.append(thing)
    for thing in (t for t in things if t.kind == 'table'):
        found = {}
        for row in database.execute(f'PRAGMA foreign_key_list({thing.name})'):
            found.setdefault(row[0], (row[2], []))[1].append((row[1], row[3], row[4]))
        not_null = {f[0] for f in thing.fields if f[2]}
        for identity in sorted(found, reverse=True):         # SQLite numbers them from the last written
            parent, pairs = found[identity]
            child_fields = [pair[1] for pair in sorted(pairs)]
            references.append(Reference(
                len(references) + 1, parent, thing.name, child_fields, [pair[2] for pair in sorted(pairs)],
                set(child_fields) <= not_null,
                thing.single_row or any(set(key) <= set(child_fields) for key in thing.unique_keys),
                bool(thing.unique_keys) and set(child_fields) <= set(thing.unique_keys[0])))
    return things, references
