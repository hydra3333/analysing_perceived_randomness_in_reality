"""R-052 stage 4, slice 2: the built definitions read against the design's sketch v0.3, object by object.

What this file is for
    The ratified design's sketch (model_sketch_v0_3.sql and one small file a game) was run and reviewed at stage
    3. The built definitions (a_p_r_i_r_DEV/DB/system/definition_<GAME>.sql) are meant to be that sketch carried
    over as it is, with the two wide tables and the four tall views in full width. This makes both in SQLite, in
    memory and empty, and shows, each as yes or NO:
      1. every table and view of the sketch is in the built definition, and nothing else is;
      2. every table and view but the six made parts has the very same SQL in both (so every key, reference,
         CHECK and view that stage 3 exercised is unchanged), v_draw_wide included;
      3. each of the two wide tables keeps every field the sketch showed, with the same type, the same NOT NULL
         and the same place in the key, and the same key;
      4. each of the four tall views has the sketch's fields, in the sketch's order;
      5. the built definition's version is one more than the sketch's, and the facility's mark is the same.
    It reads no tree and no result.
Which part of the specification it carries out
    doc/Predictive_Randomness_R052_Model_And_Loader_Design_v0_8.md, section 4.6 (the versioned SQL file is made
    once from the sketch and the reports' own columns).
Which of the project's own modules it uses
    none.
What uses it
    Nothing: it is evidence.   Run from the repository root:  python -I -B <this file>
"""
import sqlite3
import sys
from pathlib import Path

SKETCHES = Path('exchange/CLAUDE_WEB_TOOLS/r052')
BUILT = Path('a_p_r_i_r_DEV/DB/system')
GAMES = ('POWERBALL', 'OZLOTTO')
WIDE = ('track_result', 'method_result')
TALL = ('v_track_measure', 'v_track_rank', 'v_method_measure', 'v_method_rank')


def text_of(path: Path) -> str:
    """A file's text with line feeds."""
    return path.read_bytes().decode('utf-8').replace('\r\n', '\n')


def database_of(*texts: str):
    """An empty database, in memory, made from the SQL texts given, in order."""
    database = sqlite3.connect(':memory:')
    for text in texts:
        database.executescript(text)
    return database


def objects_of(database) -> dict:
    """{name: (type, SQL as SQLite keeps it)} of the tables and views."""
    return {name: (kind, sql) for kind, name, sql in database.execute(
        "SELECT type, name, sql FROM sqlite_master WHERE type IN ('table', 'view')")}


def fields_of(database, name: str) -> list:
    """[(field, type, NOT NULL, place in the key), ...] of a table or view."""
    return [(row[1], row[2], row[3], row[5]) for row in database.execute(f'PRAGMA table_info({name})')]


def main() -> int:
    """Print each finding for each game. Returns 0 if every line is yes, else 1."""
    results = []

    def show(words: str, right: bool) -> None:
        results.append(right)
        print(f'  {"yes" if right else "NO "}  {words}')

    print(f'SQLite {sqlite3.sqlite_version}')
    for game in GAMES:
        sketch = database_of(text_of(SKETCHES / 'model_sketch_v0_3.sql'),
                             text_of(SKETCHES / f'model_sketch_v0_3_{game}.sql'))
        built = database_of(text_of(BUILT / f'definition_{game}.sql'))
        old, new = objects_of(sketch), objects_of(built)
        print(f'{game}: the sketch has {len(old)} tables and views, the built definition {len(new)}')
        show('1. the same tables and views, by name and by kind',
             {name: kind for name, (kind, _) in old.items()} == {name: kind for name, (kind, _) in new.items()})
        same = [name for name in old if name not in WIDE + TALL]
        differing = [name for name in same if old[name][1] != new.get(name, ('', ''))[1]]
        show(f'2. the very same SQL for each of the other {len(same)} tables and views'
             + (': NOT ' + ', '.join(differing) if differing else ''), not differing)
        for table in WIDE:
            before, after = fields_of(sketch, table), fields_of(built, table)
            lost = [row[0] for row in before if row not in after]
            keys = [row[0] for row in before if row[3]] == [row[0] for row in after if row[3]]
            show(f'3. {table}: each of the sketch\'s {len(before)} fields is among the built {len(after)}, with its '
                 f'type, NOT NULL and key; the same key' + (': NOT ' + ', '.join(lost) if lost else ''),
                 not lost and keys)
        for view in TALL:
            before = [row[0] for row in fields_of(sketch, view)]
            after = [row[0] for row in fields_of(built, view)]
            show(f'4. {view}: the sketch\'s {len(before)} fields, in its order', before == after)
        versions = [database.execute('PRAGMA user_version').fetchone()[0] for database in (sketch, built)]
        marks = [database.execute('PRAGMA application_id').fetchone()[0] for database in (sketch, built)]
        show(f'5. the version moves from {versions[0]} to {versions[1]}; the facility\'s mark stays {marks[1]}',
             versions[1] == versions[0] + 1 and marks[0] == marks[1])
    print('DEFINITION AGAINST SKETCH - END - ' + ('every line yes' if all(results) else 'NOT every line yes'))
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main())
