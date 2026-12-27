"""AV, after the whole-build review: did any result move? Every table of two databases of each game, row by row in the
order kept, the one made by the reviewed code (f80cd574) and the one made by the corrected code, both of invented fair
history 1. Run: python3 -B same_results.py <DB folder before> <DB folder after>"""
import hashlib
import sqlite3
import sys
from pathlib import Path

for game in ('POWERBALL', 'OZLOTTO'):
    before, after = (sqlite3.connect(f'{next(Path(folder).glob(f"AV_{game}_INVENTED_1_*.sqlite")).resolve().as_uri()}?mode=ro', uri=True)
                     for folder in sys.argv[1:3])
    for table, in before.execute("SELECT name FROM sqlite_schema WHERE type = 'table' AND name NOT GLOB 'sqlite_*'").fetchall():
        prints, rows = [], 0
        for database in (before, after):
            digest, rows = hashlib.sha256(), 0
            for row in database.execute(f'SELECT * FROM {table}'):
                digest.update(repr(row).encode())
                rows += 1
            prints.append(digest.hexdigest())
        print(f'{game:9s} {table:16s} {rows:9,d} rows  {"the same" if prints[0] == prints[1] else "DIFFERS"}')
