"""How big would the chance file be (proposal v0.4, 4.5)? Stand-in figures only: no draw, real or invented, is used.

For each game: one line for each of 9,999 histories with 20 whole-number figures; and for each combination, each of 4
stages, one line for each box and for each of 4 kinds of box, with an average and a spread.
Then, for each trial database named on the command line (made by trial_database.py), its size inside a backup ZIP.
"""
import gzip
import io
import random
import sys
import zipfile
from pathlib import Path

HISTORIES, FIGURES, STAGES, KINDS = 9999, 20, 4, 4
# game: (combinations, boxes of all its matrices together, matrices)
GAMES = {'POWERBALL': (500, 350, 10), 'OZLOTTO': (600, 564, 12)}

random.seed(1)
total = total_zipped = 0
for game, (combinations, boxes, matrices) in GAMES.items():
    lines = ['history,' + ','.join(f'figure_{i}' for i in range(FIGURES))]
    lines += [f'{h},' + ','.join(str(random.randint(5, 700)) for _ in range(FIGURES)) for h in range(1, HISTORIES + 1)]
    places = [str(n + 1) for n in range(boxes // matrices)] + [f'K{k}' for k in range(KINDS)]
    lines += [f'{c},{stage},{place},{random.uniform(50, 130):.3f},{random.uniform(5, 15):.3f}'
              for c in range(1, combinations + 1) for stage in range(STAGES) for place in places]
    text = '\r\n'.join(lines).encode('ascii')
    zipped = len(gzip.compress(text, 9))
    total, total_zipped = total + len(text), total_zipped + zipped
    print(f'{game}: {len(lines):,} lines, {len(text) / 1e6:.1f} MB as text, {zipped / 1e6:.1f} MB zipped')
print(f'both: {total / 1e6:.1f} MB as text, {total_zipped / 1e6:.1f} MB zipped')
for name in sys.argv[1:]:
    database, held = Path(name), io.BytesIO()
    with zipfile.ZipFile(held, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        archive.write(database, database.name)
    print(f'{database.name}: {database.stat().st_size / 1e6:.0f} MB, {held.tell() / 1e6:.0f} MB in a backup ZIP')
