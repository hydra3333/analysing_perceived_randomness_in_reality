"""R-052 stage 6, part B: what the 3900X's PROD holds, from the file the owner sent (entry 1470).

usage (from the repository's root): python3 -B exchange/CLAUDE_WEB_TOOLS/r052_stage6_part_b/check_part_b.py

It compares, reading two texts under exchange/ and DEV's software as it stands here:
  1. PROD's installed record with DEV's software: the four parts it names and every method's fingerprint;
  2. each build report: the release and fingerprint of the database software, the reports not loaded, the conditions;
  3. the rows of every table: PROD's two builds with each other, and with QA's build of part A4.
It reads no database and no draw's numbers. It ends with 1 if anything is not as it should be.
"""
import json
import re
import sys
from pathlib import Path

DEV = Path('a_p_r_i_r_DEV').resolve()
sys.path[:0] = [str(DEV), str(DEV / 'src'), str(DEV / 'src' / 'methods'), str(DEV / 'deploy')]
import db_lists                                             # noqa: E402
from installer import db_delivery                           # noqa: E402
from research import code_identity, installed_record        # noqa: E402

PROD = Path('exchange/Owner_R052_Stage_6_Part_B_PROD_20261226.txt').read_text(encoding='ascii')
QA = Path('exchange/Owner_R052_Stage_6_Part_A4_20261226.txt').read_text(encoding='ascii')
RELEASE = 'RELEASE_3900X_20261226_002644'
FAULTS = []


def check(words: str, so) -> None:
    print(f'  {"yes" if so else "NO "}  {words}')
    if not so:
        FAULTS.append(words)


def builds(text: str) -> list:
    """The build reports in a text: [{'game', 'stamp', 'bytes', 'rows', 'text'}]."""
    found = []
    for part in re.split(r'^(?=DB_BUILD - [A-Z]+ - A NEW DATABASE WAS BUILT)', text, flags=re.M)[1:]:
        rows = part[part.index('THE ROWS OF EACH TABLE'):].split('\n\n')[0]
        found.append({'game': part.split(' ')[2], 'stamp': re.search(r"stamp: (\d+_\d+)", part).group(1),
                      'bytes': int(re.search(r'sqlite, ([\d,]+) bytes', part).group(1).replace(',', '')),
                      'rows': dict(re.findall(r'^  (\w+) +([\d,]+)$', rows, re.M)), 'text': ' '.join(part.split())})
    return found


def main() -> int:
    record = json.loads(PROD[PROD.index('{\n "format"'):PROD.index('\n}\n') + 2])
    print('1. PROD\'s installed record beside DEV\'s software')
    check(f'the release is {RELEASE}', record['release']['name'] == RELEASE)
    parts = {'engine': code_identity.infrastructure_fingerprint(DEV), 'updater': code_identity.updater_fingerprint(DEV),
             'reporting': code_identity.reporting_fingerprint(DEV),
             'launchers': code_identity.launchers_fingerprint(DEV)}
    for name, value in parts.items():
        check(f'{name}: {value[:12]}', record['parts'][name] == value)
    methods = installed_record.methods_now(DEV)
    check(f'{len(record["methods"])} methods, each with the fingerprint of DEV\'s software',
          record['methods'] == methods and len(methods) == 106)
    project, _ = db_lists.read_both(DEV)
    database = db_delivery.fingerprint_of(db_lists.digests_of(DEV, project))
    print('2. The build reports')
    prod, qa = builds(PROD), {found['game']: found for found in builds(QA)}
    check(f'{len(prod)} reports of PROD, {len(qa)} of QA', (len(prod), len(qa)) == (4, 2))
    for found in prod:
        text = found['text']
        check(f'{found["game"]} {found["stamp"]}, {found["bytes"]:,} bytes: PROD\'s; the software {database[:12]} from '
              f'the release; 0 files of 0 draws not loaded; five conditions passed; 106 variants, none left out',
              'The tree: PROD, G:\\a_p_r_i_r_PROD' in text and f'fingerprint {database} over 52 files' in text
              and f'installed from the release {RELEASE}, and checked' in text
              and 'NOT LOADED: 0 files of 0 draws' in text and len(re.findall(r'(?<=: )passed\.', text)) == 5
              and 'INCLUDED: 106 variants' in text and 'LEFT OUT, AND WHY: 0 ' in text)
    print('3. The rows of every table')
    for game in ('POWERBALL', 'OZLOTTO'):
        first, second = (found for found in prod if found['game'] == game)
        check(f'{game}: the two builds agree in all {len(first["rows"])} tables and in size',
              (first['rows'], first['bytes']) == (second['rows'], second['bytes']))
        check(f'{game}: PROD and QA agree in all {len(second["rows"])} tables (PROD {second["bytes"]:,} bytes, QA '
              f'{qa[game]["bytes"]:,})', second['rows'] == qa[game]['rows'])
    print('ALL AS IT SHOULD BE' if not FAULTS else f'NOT AS IT SHOULD BE: {FAULTS}')
    return 1 if FAULTS else 0


sys.exit(main())
