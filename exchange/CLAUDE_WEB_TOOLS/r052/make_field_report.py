"""Make the compact field report of the R-052 model sketch from the sketch itself, so that the two cannot differ.

The structure (fields, types, keys, what may be empty, what refers to what) is read back from SQLite after the sketch
has been run in memory; the words are the comments the sketch carries beside its tables and fields.
Run from the repository root:  python -I -B exchange/CLAUDE_WEB_TOOLS/r052/make_field_report.py > <the report>
"""
import re
import sqlite3
import sys
from pathlib import Path

SKETCH = Path(__file__).resolve().parent / 'model_sketch_v0_1.sql'
SECTION = re.compile(r'-- -+ ([A-H]\. .+)')
TABLE = re.compile(r'CREATE (TABLE|VIEW) (\w+) (?:\(|AS)\s*-- (?:(\w+): )?(.+)')
FIELD = re.compile(r'\s+(\w+)\s+(?:INTEGER|REAL|TEXT)\b[^-]*(?:-- (.+))?')


def main() -> int:
    """Print the report as Markdown. Returns 0."""
    text = SKETCH.read_text(encoding='utf-8')
    database = sqlite3.connect(':memory:')
    database.executescript(text)
    notes, order, section = {}, [], ''
    for line in text.splitlines():
        if SECTION.match(line):
            section = SECTION.match(line)[1]
        elif TABLE.match(line):
            kind, name, acronym, words = TABLE.match(line).groups()
            order.append((section, kind, name, acronym, words))
        elif FIELD.match(line) and FIELD.match(line)[2]:
            notes[FIELD.match(line)[1]] = FIELD.match(line)[2].strip()
    print('# R-052 stage 3: the compact field report of the model sketch v0.1\n')
    print('Made by `exchange/CLAUDE_WEB_TOOLS/r052/make_field_report.py` from `model_sketch_v0_1.sql`: the structure')
    print('is read back from SQLite, the words are the sketch\'s own comments. Read with the design paper.')
    print('**Key:** PK n, the field\'s place in the primary key; U, part of another unique key; "may be empty": the')
    print('field can be NULL. A blank note means the name says it; section 5 of the paper explains the difficult ones.')
    shown = ''
    for section, kind, name, acronym, words in order:
        if section != shown:
            print(f'\n## {section}')
            shown = section
        print(f'\n**`{name}`** ({"view" if kind == "VIEW" else acronym}): {words}\n')
        print('| Field | Type | Key | May be empty | Refers to | Note |\n|---|---|---|---|---|---|')
        refers = {}
        for row in database.execute(f'PRAGMA foreign_key_list({name})'):
            refers[row[3]] = f'`{row[2]}.{row[4]}`'
        unique = set()
        for index in database.execute(f'PRAGMA index_list({name})').fetchall():
            if index[2] and index[3] == 'u':
                unique |= {row[2] for row in database.execute(f'PRAGMA index_info({index[1]})')}
        for _, field, kind_of, not_null, _, key in database.execute(f'PRAGMA table_info({name})').fetchall():
            marks = ' '.join(mark for mark in (f'PK {key}' if key else '', 'U' if field in unique else '') if mark)
            print(f'| `{field}` | {kind_of or "-"} | {marks} | {"" if not_null or key else "yes"} | '
                  f'{refers.get(field, "")} | {notes.get(field, "")} |')
    return 0


if __name__ == '__main__':
    sys.exit(main())
