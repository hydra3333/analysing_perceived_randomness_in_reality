"""R-052 stage 6, part C: what the i5's PROD holds, from the file the owner sent (entry 1472).

usage (from the repository's root): python3 -B exchange/CLAUDE_WEB_TOOLS/r052_stage6_part_c/check_part_c.py

It compares, reading texts under exchange/ and DEV's software as it stands here:
  1. the i5 PROD's installed record with DEV's software: the four parts it names and every method's fingerprint;
  2. each build report: the release and fingerprint of the database software, the reports not loaded, the conditions;
  3. the rows of every table beside the 3900X PROD's (part B): the only difference allowed is results_version, whose
     rows are the results versions each tree has had, so it must equal the version number the report itself gives.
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

I5 = Path('exchange/Owner_R052_Stage_6_Part_C_PROD_I5_20261226.txt').read_text(encoding='ascii')
B = Path('exchange/Owner_R052_Stage_6_Part_B_PROD_20261226.txt').read_text(encoding='ascii')
RELEASE = 'RELEASE_3900X_20261226_002644'
MEASURED = {'POWERBALL': ('20261226_010011871', 1_004_400_640), 'OZLOTTO': ('20261226_010549339', 380_731_392)}
FAULTS = []


def check(words: str, so) -> None:
    print(f'  {"yes" if so else "NO "}  {words}')
    if not so:
        FAULTS.append(words)


def builds(text: str) -> list:
    """The build reports in a text: [{'game', 'stamp', 'bytes', 'version', 'rows', 'text'}]."""
    found = []
    for part in re.split(r'^(?=DB_BUILD - [A-Z]+ - A NEW DATABASE WAS BUILT)', text, flags=re.M)[1:]:
        rows = part[part.index('THE ROWS OF EACH TABLE'):].split('\n\n')[0]
        rows = {name: int(count.replace(',', '')) for name, count in re.findall(r'^  (\w+) +([\d,]+)$', rows, re.M)}
        found.append({'game': part.split(' ')[2], 'stamp': re.search(r'stamp: (\d+_\d+)', part).group(1),
                      'bytes': int(re.search(r'sqlite, ([\d,]+) bytes', part).group(1).replace(',', '')),
                      'version': int(re.search(r'\(results version (\d+)\)', part).group(1)),
                      'rows': rows, 'text': ' '.join(part.split())})
    return found


def main() -> int:
    record = json.loads(I5[I5.index('{\n "format"'):I5.index('\n}\n') + 2])
    print('1. The i5 PROD\'s installed record beside DEV\'s software')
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
    i5, big = builds(I5), {found['game']: found for found in builds(B)}
    check(f'{len(i5)} reports of the i5, one for each game', sorted(found['game'] for found in i5) == sorted(MEASURED))
    for found in i5:
        text = found['text']
        check(f'{found["game"]} {found["stamp"]}, {found["bytes"]:,} bytes: the i5 PROD\'s; the software '
              f'{database[:12]} from the release; 0 files of 0 draws not loaded; five conditions passed; 106 variants, '
              f'none left out',
              'The tree: PROD, E:\\a_p_r_i_r\\a_p_r_i_r_PROD, on the PC I4670' in text
              and f'fingerprint {database} over 52 files' in text
              and f'installed from the release {RELEASE}, and checked' in text
              and 'NOT LOADED: 0 files of 0 draws' in text and len(re.findall(r'(?<=: )passed\.', text)) == 5
              and 'INCLUDED: 106 variants' in text and 'LEFT OUT, AND WHY: 0 ' in text)
        check(f'{found["game"]}: it is the build that was measured (entry 1471)',
              MEASURED[found['game']] == (found['stamp'], found['bytes']))
    print('3. The rows of every table, beside the 3900X\'s PROD')
    for found in i5:
        other = big[found['game']]
        differ = {name: (found['rows'].get(name), other['rows'].get(name))
                  for name in sorted(found['rows'].keys() | other['rows'].keys())
                  if found['rows'].get(name) != other['rows'].get(name)}
        print(f'       {found["game"]}: {len(found["rows"])} tables, {sum(found["rows"].values()):,} rows (the 3900X\'s '
              f'{sum(other["rows"].values()):,}); different, (i5, 3900X): {differ or "none"}')
        check(f'{found["game"]}: only results_version differs', list(differ) == ['results_version'])
        check(f'{found["game"]}: and its rows are each tree\'s own number of results versions, i5 {found["version"]}, '
              f'3900X {other["version"]}', (found['rows']['results_version'], other['rows']['results_version'])
              == (found['version'], other['version']))
    print('ALL AS IT SHOULD BE' if not FAULTS else f'NOT AS IT SHOULD BE: {FAULTS}')
    return 1 if FAULTS else 0


sys.exit(main())
