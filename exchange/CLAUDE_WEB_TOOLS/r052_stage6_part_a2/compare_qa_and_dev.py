"""R-052 stage 6, part A2: QA's databases beside DEV's, both built by the corrected software (entry 1462).

usage (from the repository's root): python3 -B exchange/CLAUDE_WEB_TOOLS/r052_stage6_part_a2/compare_qa_and_dev.py

It reads the owner's one screen under exchange/ and prints, for each game: the two sizes, how many tables have the same
rows in QA and DEV, and those that do not. It reads no database and no draw's numbers.
"""
import re
from pathlib import Path

SCREEN = Path('exchange/Owner_R052_Stage_6_Part_A2_20261225.txt')


def builds() -> dict:
    """{(role, game): {'bytes': n, 'rows': {table: n}}} of the build reports the screen shows."""
    found, role, key, rows = {}, None, None, None
    for line in SCREEN.read_text(encoding='ascii').splitlines():
        tree = re.search(r"The build's stamp: \d+_\d+\. The tree: (\w+),", line)
        size = re.match(r'The database: DB_([A-Z]+)_d\d+_\w+\.sqlite, ([\d,]+) bytes', line)
        if tree:
            role = tree.group(1)
        elif size:
            key = role, size.group(1)
            found[key] = {'bytes': int(size.group(2).replace(',', '')), 'rows': {}}
        elif line == 'THE ROWS OF EACH TABLE':
            rows = found[key]['rows']
        elif rows is not None:
            row = re.fullmatch(r'  (\w+) +([\d,]+)', line)
            if row:
                rows[row.group(1)] = int(row.group(2).replace(',', ''))
            else:
                rows = None
    return found


def main() -> None:
    found = builds()
    for game in ('POWERBALL', 'OZLOTTO'):
        qa, dev = found['QA', game], found['DEV', game]
        assert qa['rows'].keys() == dev['rows'].keys()
        apart = {table: (qa['rows'][table], rows) for table, rows in dev['rows'].items() if qa['rows'][table] != rows}
        print(f'{game}: bytes: QA {qa["bytes"]:,}; DEV {dev["bytes"]:,}; tables {len(dev["rows"])}; the same rows in '
              f'QA and DEV: {len(dev["rows"]) - len(apart)}')
        for table, (here, there) in apart.items():
            print(f'  {table:<20}{here:>12,}{there:>12,}')


main()
