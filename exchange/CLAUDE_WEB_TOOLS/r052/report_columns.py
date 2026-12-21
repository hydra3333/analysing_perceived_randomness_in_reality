"""R-052 field inventory: the columns of the three ranking CSVs, as the reviewed reporting code defines them.

Run from the repository root: python -I -B exchange/CLAUDE_WEB_TOOLS/r052/report_columns.py
Reads no data file and writes nothing. It imports the DEV tree's reporting code (a_p_r_i_r_DEV/src) and prints,
for each game, the file names of a draw's three CSVs and their columns in canonical order, so that the field
inventory and the coverage list of R-052 rest on the code itself.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SRC = ROOT / 'a_p_r_i_r_DEV' / 'src'
sys.path[:0] = [str(SRC), str(SRC / 'methods')]

from reporting import fair_laws, hit_rates, method_reports, ranking_reports  # noqa: E402


def names(cols):
    return [getattr(c, 'name', c[0] if isinstance(c, tuple) else c) for c in cols]


for game in ('POWERBALL', 'OZLOTTO'):
    laws = fair_laws.laws_of_game(game)
    tables = (
        ('track table (one row a track)', ranking_reports.csv_name(game, 1600) if hasattr(ranking_reports, 'csv_name')
         else 'rank_' + game + '_d01600.csv', names(ranking_reports.canonical_columns(laws))),
        ('method table (one row a method)', method_reports.file_name(game, 1600), names(method_reports.columns(laws))),
        ('hit rates', hit_rates.file_name(game, 1600), names(hit_rates.columns())),
    )
    print(f'== {game}')
    for what, file_name, cols in tables:
        print(f'-- {what}: {file_name}: {len(cols)} columns')
        line = ''
        for name in cols:
            piece = name + ', '
            if len(line) + len(piece) > 110:
                print('   ' + line.rstrip())
                line = ''
            line += piece
        if line:
            print('   ' + line.rstrip(', '))
