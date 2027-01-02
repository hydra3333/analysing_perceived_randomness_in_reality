"""PCF (R-062), step 5: holds PCF_DESIGN.md to the baseline and to the files beside it.

  - every requirement of ../PCF_BASELINE.md stands once in the design's section 15, and no other code does;
  - every point T-, and every I-, of ../PCF_OPEN_ITEMS.md is named in the design;
  - every table, view and column that the design names in backquotes is in pcf_definition.sql, and every file it names is there, or is
    one that section 7 says is to be made;
  - the numbers of tables, views, columns and checks it gives are the true ones.
Run from this folder:   python3 -B pcf_design_check.py"""
import re
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    design = (HERE / 'PCF_DESIGN.md').read_bytes().decode('ascii').replace('\r\n', '\n')
    baseline, items = ((HERE.parent / name).read_bytes().decode('ascii').replace('\r\n', '\n') for name in ('PCF_BASELINE.md',
                                                                                                          'PCF_OPEN_ITEMS.md'))
    wrong = []
    codes = re.findall(r'^- \*\*([A-Z]{3}-\d+) \[', baseline, re.M)
    place = design[design.index('## 15.'):design.index('## 16.')]
    rows = [line.split('|')[1] for line in place.split('\n') if line.startswith('| ') and not line.startswith('| Requirements')]
    named = [code for row in rows for code in re.findall(r'[A-Z]{3}-\d+', row)]
    wrong += [f'not in section 15: {code}' for code in codes if code not in named]
    wrong += [f'not in the baseline: {code}' for code in named if code not in codes]
    wrong += [f'twice in section 15: {code}' for code in set(named) if named.count(code) > 1]
    points = set(re.findall(r'^- \*\*([TI]-\d+)[a-z]?\.', items, re.M))
    told = set()
    for kind, first, last in re.findall(r'\b([TI])-(\d+)(?: to (?:[TI]-)?(\d+))?', design):
        told |= {f'{kind}-{one}' for one in range(int(first), int(last or first) + 1)}
    wrong += [f'open item not named: {one}' for one in sorted(points - told)]
    base = sqlite3.connect(':memory:')
    base.executescript((HERE / 'pcf_definition.sql').read_text('ascii'))
    kinds = dict(base.execute("SELECT name, type FROM sqlite_schema WHERE type IN ('table', 'view')"))
    columns = {(name, row[1]) for name in kinds for row in base.execute(f'PRAGMA table_info({name})')}
    known = set(kinds) | {column for _, column in columns} | {f'{name}.{column}' for name, column in columns}
    for one in set(re.findall(r'`((?:v_|[a-z]{3}_)[a-z_]+(?:\.[a-z_]+)?)`', design)) - known:
        if not re.search(r'\.(py|sql|md|txt|c|dll)$', one):
            wrong.append(f'no such table, view or column: {one}')
    to_make = set(re.findall(r'`([\w]+\.(?:py|sql|md|txt|ini|bat|c|dll))`', design[design.index('## 7.'):design.index('## 8.')]))
    there = {path.name for path in HERE.parents[2].rglob('*') if path.is_file() and '.git' not in path.parts} | {'ENVIRONMENT.ini'}
    for one in set(re.findall(r'`(?:[\w./]+/)?([\w]+\.(?:py|sql|md|txt|ini|bat|c))`', design)) - to_make - there:
        wrong.append(f'no such file: {one}')
    checks = len(re.findall(r'^-- check \w+: ', (HERE / 'pcf_checks.sql').read_text('ascii'), re.M))
    tables = sum(kind == 'table' for kind in kinds.values())
    truth = f'{tables} tables, the dictionary among them, {len(kinds) - tables} views and {len(columns)} fields'
    wrong += [f'the design does not say: {words}' for words in (truth, f'{checks} questions') if words not in ' '.join(design.split())]
    print(f'{len(codes)} requirements, {len(points)} open points; {truth}; {checks} checks. Wrong: {len(wrong)}')
    print('\n'.join(f'  {one}' for one in wrong))


if __name__ == '__main__':
    main()
