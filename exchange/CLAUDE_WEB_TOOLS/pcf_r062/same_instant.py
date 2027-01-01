"""R-062 (PCF), on FAIR INVENTED DRAWS ONLY: how near to each other circles on one path are reached, and whether rounding the distance to a
millionth of a box tells every true tie from every other pair (joint turn 26; open items, T-1).

Reads the two databases that a_whole.py makes:   python3 -B same_instant.py <folder>"""
import sqlite3
import sys

GAPS = """SELECT SUM(gap < 1e-9), SUM(gap < 1e-9 AND ROUND(flown, 6) <> ROUND(before, 6)),
                 SUM(gap < 1e-9 AND ROUND(flown, 9) <> ROUND(before, 9)), MAX(CASE WHEN gap < 1e-9 THEN gap END),
                 SUM(gap >= 1e-9 AND gap < 1e-6), SUM(gap >= 1e-9 AND ROUND(flown, 6) = ROUND(before, 6)),
                 MIN(CASE WHEN gap >= 1e-9 THEN gap END), COUNT(*)
          FROM (SELECT flown, LAG(flown) OVER w AS before, flown - LAG(flown) OVER w AS gap FROM path_box
                WINDOW w AS (PARTITION BY path, launch ORDER BY flown))
          WHERE before IS NOT NULL"""

for name in ('POWERBALL', 'OZLOTTO'):
    base = sqlite3.connect(f'{sys.argv[1]}/R062A_{name}.sqlite')
    ties, parted, parted9, widest, near, joined, least, pairs = base.execute(GAPS).fetchone()
    print(f'{name}: {pairs:,} neighbours on a path. Less than 1e-9 of a box apart: {ties:,}, the widest {widest:.1e}; of these {parted9:,} '
          f'are parted by rounding to 9 places and {parted:,} by rounding to 6')
    print(f'  from 1e-9 to 1e-6 apart: {near:,}; not that near but joined by rounding to 6 places: {joined:,}; the nearest true '
          f'neighbours are {least:.1e} apart', flush=True)
