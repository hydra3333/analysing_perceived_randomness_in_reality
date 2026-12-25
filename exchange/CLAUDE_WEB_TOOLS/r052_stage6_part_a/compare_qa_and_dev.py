"""R-052 stage 6, part A: QA's databases beside DEV's, from what the owner's two screens printed (entry 1460).

usage (from the repository's root): python3 -B exchange/CLAUDE_WEB_TOOLS/r052_stage6_part_a/compare_qa_and_dev.py

It reads three text files under exchange/ and prints: each game's table rows in QA and in DEV where they differ, how
many tables agree, the two sizes and their difference, and what stage 5's trial measured for the report tables in DEV's
database. It reads no database and no draw's numbers.
"""
import re
from pathlib import Path

EXCHANGE = Path('exchange')
QA = EXCHANGE / 'Owner_R052_Stage_6_Part_A_QA_20261225.txt'
DEV = EXCHANGE / 'Owner_R052_Stage_6_DEV_Build_After_Part_A_20261225.txt'
TRIAL = EXCHANGE / 'Owner_R052_Stage_5_Trial_Report_20261225.txt'
REPORT_TABLES = ('track_result', 'hit_rate', 'method_result')
GIB = 2 ** 30


def builds(path: Path) -> dict:
    """{game: {'bytes': n, 'rows': {table: n}}} of the build reports a screen shows."""
    found, game, rows = {}, None, None
    for line in path.read_text(encoding='ascii').splitlines():
        size = re.match(r'The database: DB_([A-Z]+)_d\d+_\w+\.sqlite, ([\d,]+) bytes', line)
        if size:
            game = size.group(1)
            found[game] = {'bytes': int(size.group(2).replace(',', '')), 'rows': {}}
        elif line == 'THE ROWS OF EACH TABLE':
            rows = found[game]['rows']
        elif rows is not None:
            row = re.fullmatch(r'  (\w+) +([\d,]+)', line)
            if row:
                rows[row.group(1)] = int(row.group(2).replace(',', ''))
            else:
                rows = None
    return found


def measured(game: str) -> dict:
    """{table: bytes} the trial's shell measured in DEV's database of the game, for REPORT_TABLES."""
    text = TRIAL.read_text(encoding='ascii')
    part = text[text.index(f'==== R-052 TRIAL - {game} '):]
    sizes = {}
    for table in REPORT_TABLES:
        number, unit = re.search(rf'^ +([\d.]+) (GB|MB)  {table}$', part, re.M).groups()
        sizes[table] = float(number) * (GIB if unit == 'GB' else 2 ** 20)
    return sizes


def main() -> None:
    qa, dev = builds(QA), builds(DEV)
    for game in ('POWERBALL', 'OZLOTTO'):
        q, d = qa[game], dev[game]
        same = [t for t in d['rows'] if q['rows'][t] == d['rows'][t]]
        print(f'{game}: {len(d["rows"])} tables; the same rows in QA and DEV: {len(same)}')
        print(f'  {"table":<20}{"QA":>12}{"DEV":>12}')
        for table, rows in d['rows'].items():
            if q['rows'][table] != rows:
                print(f'  {table:<20}{q["rows"][table]:>12,}{rows:>12,}')
        apart = d['bytes'] - q['bytes']
        print(f'  bytes: QA {q["bytes"]:,}; DEV {d["bytes"]:,}; apart {apart:,} = {apart / GIB:.2f} GiB')
        sizes = measured(game)
        print(f'  stage 5 measured in DEV: ' + ' + '.join(f'{t} {s / GIB:.2f}' for t, s in sizes.items())
              + f' = {sum(sizes.values()) / GIB:.2f} GiB (as printed, rounded)')
        print()


main()
