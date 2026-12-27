"""What would keeping WORST cost an AV database? Stand-in numbers only: one row a combination, draw forecast and rule."""
import random
import sqlite3
import zipfile
from pathlib import Path

random.seed(1)
for game, combinations, draws, first, numbers in (('POWERBALL', 500, 448, 1150, 35), ('OZLOTTO', 600, 235, 1480, 47)):
    file = Path(f'/tmp/w/worst_{game}.sqlite')
    file.unlink(missing_ok=True)
    database = sqlite3.connect(file)
    database.execute('CREATE TABLE worst (wst_rule INTEGER, wst_cmb_id INTEGER, wst_target INTEGER, wst_n1 INTEGER, wst_n2 INTEGER, wst_n3 '
                     'INTEGER, wst_n4 INTEGER, wst_n5 INTEGER, wst_n6 INTEGER, wst_n7 INTEGER, wst_hits INTEGER, wst_supps INTEGER, wst_division '
                     'INTEGER, wst_points INTEGER, wst_tie_at_edge INTEGER, wst_hits_so_far INTEGER, wst_points_so_far INTEGER, '
                     'PRIMARY KEY (wst_rule, wst_cmb_id, wst_target)) WITHOUT ROWID')
    database.executemany(f'INSERT INTO worst VALUES ({",".join("?" * 17)})',
                         ((r, c, first + t, *sorted(random.sample(range(1, numbers + 1), 7)), random.randint(0, 4), 0, 0, 0,
                           random.randint(0, 1), t, t) for r in (1, 2) for c in range(1, combinations + 1) for t in range(draws)))
    database.commit()
    database.close()
    with zipfile.ZipFile('/tmp/w/z.zip', 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        z.write(file)
    print(f'{game}: both rules {file.stat().st_size / 1e6:.0f} MB, {Path("/tmp/w/z.zip").stat().st_size / 1e6:.0f} MB in a backup ZIP')
