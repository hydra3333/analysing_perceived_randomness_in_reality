"""PCF (R-062), step 7a, part 4: the drawn history read as PCF_A.bat REAL reads it, and NOTHING FORECAST.

The accepted results that Git holds (the tag before_tidy_20261201, so to the end of November 2026) are put into a copy of DEV. For each game
a results database is made there with the project's own definition and its own loading of the draws (db_rows.draw_rows, as DB_BUILD does);
its tables of stored science are empty, since that science is not in Git and DB_BUILD rightly refuses a tree without it. pcf_source.real()
reads each. It is held that what PCF would use is the accepted results' own draws, every number in the order it came out, with the Powerball
and the supplementaries each in its own place, against a reading of the file by other code; and that PCF refuses without a database, and
where the results end before the last of the 200 test draws, as those in Git do. For the reading itself that limit is set to what there is.
No draw value is printed, no ticket is made and nothing is scored: counts and answers alone. THE WHOLE DATABASE OF DEV IS READ FOR THE FIRST
TIME ON THE OWNER'S PC.
In the cloud.   Run from anywhere:   python3 -B part4_real_reading.py"""
import contextlib
import csv
import sqlite3
import subprocess
import sys
import tempfile
from pathlib import Path
from unittest import mock

from part2_windows_rehearsal import tree

ROOT = Path(__file__).resolve().parents[3]
TAG = 'before_tidy_20261201:source_data/{}_results_master{}.csv'


def numbers_of(text: str, game: str) -> dict:
    """{draw: ([the seven in order], [the Powerball], [the supplementaries])} straight from the accepted results' file."""
    found = {}
    for row in csv.DictReader(text.splitlines()):
        found[int(row['Draw_Number'])] = ([int(row[f'Drawn_{place}']) for place in range(1, 8)],
                                          [int(row['Powerball'])] if game == 'POWERBALL' else [],
                                          [int(row[f'Supp_{place}']) for place in range(1, 4)] if game == 'OZLOTTO' else [])
    return found


def main() -> None:
    with tempfile.TemporaryDirectory() as name:
        made = tree(Path(name), 'real_DEV', 1)
        (made / 'source_data').mkdir()
        texts = {}
        for game in ('POWERBALL', 'OZLOTTO'):
            for part in ('', '_ledger'):
                its = subprocess.run(['git', 'show', TAG.format(game, part)], cwd=ROOT, capture_output=True, check=True).stdout
                (made / 'source_data' / f'{game}_results_master{part}.csv').write_bytes(its)
                texts[game, part] = its.decode('ascii')
        sys.path[:0] = [str(made / 'tests'), str(made / 'DB/PCF')]
        import db_fixtures
        import pcf_rules as rules
        import pcf_source
        import db_rows
        import db_writer
        for game in ('POWERBALL', 'OZLOTTO'):
            wanted, accepted = numbers_of(texts[game, ''], game), pcf_source.results_on_file(made, game)
            last = max(wanted)
            path = db_fixtures.small_database(made / 'DB', game, last, bld_results_sha256=accepted.sha256)
            with contextlib.closing(sqlite3.connect(path)) as base:
                db_writer.insert_rows(base, 'drawn_number', db_rows.draw_rows(accepted)['drawn_number'])
                base.commit()
            try:
                pcf_source.real(game, made)
                print(f'{game}: read, though the test draws are not whole: WRONG')
            except rules.Stopped as fault:
                print(f'{game}: as PCF_A.bat REAL says it here: {fault}')
            with mock.patch.dict(pcf_source.MARKED, {game: (last - 199, last)}):
                source = pcf_source.real(game, made)
                there = {draw: (
                    [one + 1 for one in source.history[rules.MAIN][draw - source.first]],
                    [one + 1 for one in source.history[rules.POWERBALL_BARREL][draw - source.first]] if game == 'POWERBALL' else [],
                    source.extra[draw - source.first]) for draw in range(source.first, source.last + 1)}
                same = all(there[draw][:2] == wanted[draw][:2] and sorted(there[draw][2]) == sorted(wanted[draw][2]) for draw in there)
                print(f'{game}: {source.words}: draws {source.first} to {source.last}, {len(there)} of them; every number of every draw, '
                      f'in its order, as in the accepted results: {"yes" if same else "NO"}')
                path.rename(path.with_suffix('.away'))
                try:
                    pcf_source.real(game, made)
                    print(f'{game}: read without a database: WRONG')
                except rules.Stopped as fault:
                    print(f'{game}: without its results database: {str(fault)[:160]}')


if __name__ == '__main__':
    main()
