"""R-052 stage 3: read the model sketch v0.2 back from SQLite, for the check and the two generators.

What this file is for
    One piece of shared code (coding practices, section 5): check_model_sketch_v0_2.py, make_dmd.py and
    make_field_report_v0_2.py all need the sketch's tables, views, fields, keys and references as SQLite itself
    reports them, and the few words the sketch's comments carry (each object's group, acronym and one-line meaning).
Which part of the design it carries out
    exchange/Claude_R052_Stage_3_Model_And_Loader_Design_v0_3_20261223.md, sections 4 and 5.
Which of the project's own modules it uses
    dictionary_seed_v0_2 (beside this file): every field's origin, source and meaning.
What uses it
    The three programs named above. It reads the sketch and nothing else; it touches no tree and no result.
"""
import importlib.util
import re
import sqlite3
from dataclasses import dataclass, field
from pathlib import Path

HERE = Path(__file__).resolve().parent
# The sketch this reader reads, and the seed of its dictionary.
SKETCH = HERE / 'model_sketch_v0_2.sql'
SEED_FILE = HERE / 'dictionary_seed_v0_2.py'
# How the sketch's comments mark a group of objects, and an object's acronym and meaning.
GROUP_LINE = re.compile(r'-- -+ ([A-H])\. (.+)')
OBJECT_LINE = re.compile(r'CREATE (TABLE|VIEW) (\w+) (?:\(|AS)\s*-- (\w+): (.+)')


@dataclass
class Reference:
    """One enforced reference: the child's fields, in sequence, and the parent's fields they join."""
    number: int
    parent: str
    child: str
    child_fields: list
    parent_fields: list
    parent_required: bool       # True if every child field is NOT NULL: the parent is exactly one, not none or one
    at_most_one_child: bool     # True if the child's fields hold one of its unique keys
    identifying: bool           # True if every child field is part of the child's primary key


@dataclass
class Thing:
    """A table or a view of the sketch. fields: [(name, type, not_null, place in the primary key or 0)]."""
    name: str
    kind: str
    group: str
    acronym: str
    words: str
    sql: str
    fields: list = field(default_factory=list)
    unique_keys: list = field(default_factory=list)     # each a list of field names in order; the primary key first


def seed() -> dict:
    """The dictionary seed's entries: {field: (origin, source, meaning, unit, null_means)}."""
    spec = importlib.util.spec_from_file_location('dictionary_seed_v0_2', SEED_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.seed()


def open_sketch():
    """A new database in memory with the sketch run in it. Returns the connection, foreign keys on."""
    database = sqlite3.connect(':memory:')
    database.executescript(SKETCH.read_text(encoding='utf-8'))
    database.execute('PRAGMA foreign_keys = ON')
    return database


def read_sketch(database) -> tuple:
    """What the sketch holds. Returns (things, references): the tables and views in the sketch's own order, and
    every enforced reference, numbered in that order, for example Reference(5, 'forecast', 'forecast_number',
    ['fnm_drw_number', 'fnm_var_identity'], ['fct_drw_number', 'fct_var_identity'], True, False, True)."""
    group, marks = '', {}
    for line in SKETCH.read_text(encoding='utf-8').splitlines():
        if GROUP_LINE.match(line):
            group = ' '.join(GROUP_LINE.match(line).groups()[0:1]) + '. ' + GROUP_LINE.match(line)[2]
        elif OBJECT_LINE.match(line):
            _, name, acronym, words = OBJECT_LINE.match(line).groups()
            marks[name] = (group, acronym, words)
    things, references = [], []
    rows = database.execute("SELECT type, name, sql FROM sqlite_master WHERE type IN ('table', 'view') "
                            "ORDER BY rowid").fetchall()
    for kind, name, sql in rows:
        thing = Thing(name, kind, *marks[name], sql)
        thing.fields = [(row[1], row[2], bool(row[3]) or bool(row[5]), row[5])
                        for row in database.execute(f'PRAGMA table_info({name})')]
        key = [row[0] for row in sorted((f for f in thing.fields if f[3]), key=lambda f: f[3])]
        thing.unique_keys = [key] if key else []
        for index in database.execute(f'PRAGMA index_list({name})').fetchall():
            if index[2] and index[3] == 'u':
                thing.unique_keys.append([row[2] for row in database.execute(f'PRAGMA index_info({index[1]})')])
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
                any(set(key) <= set(child_fields) for key in thing.unique_keys),
                bool(thing.unique_keys) and set(child_fields) <= set(thing.unique_keys[0])))
    return things, references
