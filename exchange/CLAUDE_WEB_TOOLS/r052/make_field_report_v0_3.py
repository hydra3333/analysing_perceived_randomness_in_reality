"""R-052 stage 3: write the compact field report of the model sketch v0.3, from the sketch and its seed.

What this file is for
    For every table and view: what one row is; its keys as ordered groups; every reference it makes, by number;
    the rules that hold across its fields; and for every field its type, its place in the primary key, whether it
    may be empty and what empty then means, the rule it must satisfy (its CHECK), its origin, its source and its
    meaning. The structure is read back from SQLite; the words are the dictionary seed's. A view's fields take
    their type and emptiness from the view's contract in the seed, not from SQLite, which cannot tell them; the
    check holds each stated type against the planted rows. For a view: its logical key, what it reads and how its
    rows are made, from the reader's contracts. Both games' forms of v_draw_wide are printed.
Which part of the design it carries out
    exchange/Claude_R052_Stage_3_Model_And_Loader_Design_v0_4_20261223.md, section 5; R-052-DMD.
Which of the project's own modules it uses
    sketch_reader_v0_3 (beside this file).
What uses it
    Nothing: its printed output is exchange/Claude_R052_Stage_3_Field_Report_v0_3_20261223.md.
    Run from the repository root:  python -I -B exchange/CLAUDE_WEB_TOOLS/r052/make_field_report_v0_3.py > <that file>
"""
import re
import sys
import textwrap
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sketch_reader_v0_3 as reader      # noqa: E402

# A field's own CHECK, as the sketch writes it on the field's line.
CHECK_ON_LINE = re.compile(r'^\s+(\w+)\s+(?:INTEGER|REAL|TEXT)\b.*?CHECK \((.+)\)\s*,?\s*(?:--.*)?$')


def fill(words: str, indent: str = '') -> str:
    """Words wrapped to the records' 120 characters, each line after the first indented."""
    return textwrap.fill(words, 118, subsequent_indent=indent, break_long_words=False, break_on_hyphens=False)


def main() -> int:
    """Print the report. Returns 0."""
    database = reader.open_sketch()
    things, references = reader.read_sketch(database)
    seed = reader.seed()
    rules = {}
    for line in reader.SKETCH.read_text(encoding='utf-8').splitlines():
        if CHECK_ON_LINE.match(line):
            rules[CHECK_ON_LINE.match(line)[1]] = CHECK_ON_LINE.match(line)[2]
    oz_things, _ = reader.read_sketch(reader.open_sketch('OZLOTTO'), 'OZLOTTO')
    oz_wide = next(thing for thing in oz_things if thing.name == 'v_draw_wide')
    print('# R-052 stage 3: the compact field report of the model sketch v0.3\n')
    print(fill('Made by `exchange/CLAUDE_WEB_TOOLS/r052/make_field_report_v0_3.py` from `model_sketch_v0_3.sql`, the '
               'two games\' own files and `dictionary_seed_v0_3.py`: the structure is read back from SQLite, the '
               'words are the seed\'s. Read with paper A v0.4, sections 4.4 (the fields easy to misread) and 5; the '
               'keys and references are drawn in `exchange/Claude_R052_Stage_3_DMD_v0_3_20261223.md`, whose '
               'reference numbers (R01 ...) are used here.'))
    print('\n' + fill('**How a field is written:** its name and type; "key n of m" if it is part of the primary '
                      'key; "may be empty" with what empty means, or nothing if it never is; the rule it must '
                      'satisfy; then its origin (IN copied, CALC worked out at the build by reviewed code, LOADER '
                      'set by the loader, VIEW derived), its source, and its meaning, with its unit where that is '
                      'not plain. The short names of sources are explained at the head of the seed. The two wide '
                      'tables and the tall views show one measure as the pattern (paper A, section 5.3, has the '
                      'two patterns, a track\'s and a method\'s); `map_report_headings_v0_3_output.txt` gives every '
                      'real heading of every CSV and what becomes of it. A view\'s field gives its stated logical '
                      'type; its emptiness is said only where it can be empty.'))
    shown = ''
    for thing in things:
        if thing.group != shown:
            print(f'\n## {thing.group}')
            shown = thing.group
        kind = 'view' if thing.kind == 'view' else 'table held to one row' if thing.single_row else 'table'
        print('\n' + fill(f'### `{thing.name}` ({thing.acronym}, a {kind}): {thing.words}'))
        print()
        if thing.kind == 'table':
            keys = ['(' + ', '.join(key) + ')' for key in thing.unique_keys]
            print(fill('Primary key ' + keys[0] + ('; also unique: ' + '; '.join(keys[1:]) if keys[1:] else '') + '.'))
            made = [f'R{r.number:02} to `{r.parent}` by ({", ".join(r.child_fields)})' for r in references
                    if r.child == thing.name]
            if made:
                print(fill('References: ' + '; '.join(made) + '.'))
            across, joined = [], ''
            for line in thing.sql.splitlines():
                joined = joined + ' ' + line.strip() if joined else line.strip() if line.strip().startswith(
                    'CHECK (') else ''
                if joined and joined.count('(') == joined.count(')'):
                    across.append(joined.rstrip(',')[len('CHECK ('):-1])
                    joined = ''
            if across:
                print(fill('Rules across its fields: ' + '; '.join(f'`{rule}`' for rule in across) + '.'))
            print()
        else:
            key, reads, made = reader.VIEW_CONTRACTS[thing.name]
            print(fill(f'Logical key ({", ".join(key)}). Reads: {", ".join(reads)}. Rows: {made}.'))
            print()
        size = len(thing.unique_keys[0]) if thing.unique_keys else 0
        both = thing.fields + ([f for f in oz_wide.fields if f not in thing.fields] if thing.name == 'v_draw_wide'
                               else [])
        for name, declared, not_null, place in both:
            origin, source, meaning, unit, null_means, view_type = seed[name]
            words = f'- `{name}` ' + (declared if thing.kind == 'table' else view_type)
            if place:
                words += f', key {place} of {size}'
            if thing.kind == 'view' and null_means or thing.kind == 'table' and not not_null:
                words += f', may be empty ({null_means})'
            words += f'. {origin}, from {source}. {meaning[0].upper() + meaning[1:]}'
            words += '' if words.endswith('.') else '.'
            if unit:
                words += f' Unit: {unit}.'
            if name in rules:
                words += f' Must satisfy: {rules[name]}.'
            print(fill(words, '  '))
    print('\nEND.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
