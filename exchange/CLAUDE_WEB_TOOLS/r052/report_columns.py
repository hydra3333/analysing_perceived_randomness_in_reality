"""R-052 field inventory: the columns of the three ranking CSVs, as the reviewed reporting code defines them.

Run from the repository root: python -I -B exchange/CLAUDE_WEB_TOOLS/r052/report_columns.py
Reads no data file and writes nothing. It imports the DEV tree's reporting code (a_p_r_i_r_DEV/src) and prints,
for each game, the file names of a draw's three CSVs and their columns, so that the field inventory and the
coverage list of R-052 rest on the code itself.

Corrected 22 December 2026 (the reviewer's F13, exchange/ChatGPT_R052_Structure_And_Inventory_Review_20261222.md):
the track table's columns are now printed in the CSV's physical order (ranking_reports.csv_header), not the
logical order of canonical_columns, which differs from it (first at Powerball column 38 and Oz Lotto column 34).
The script also prints where the two orders first differ. The first output, report_columns_output_20261222.txt,
shows the logical order and is kept as it was; this version's output is report_columns_output_20261222_v2.txt.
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
    logical = names(ranking_reports.canonical_columns(laws))
    physical = list(ranking_reports.csv_header(laws))
    assert sorted(logical) == sorted(physical) and len(set(physical)) == len(physical)
    first = next(i for i, (a, b) in enumerate(zip(logical, physical)) if a != b)
    tables = (
        ('track table (one row a track), physical CSV order', ranking_reports.csv_name(game, 1600)
         if hasattr(ranking_reports, 'csv_name') else 'rank_' + game + '_d01600.csv', physical),
        ('method table (one row a method)', method_reports.file_name(game, 1600), names(method_reports.columns(laws))),
        ('hit rates', hit_rates.file_name(game, 1600), names(hit_rates.columns())),
    )
    print(f'== {game}')
    print(f'track table: same {len(physical)} names in both orders; first difference at column {first + 1}: '
          f'logical {logical[first]}, physical {physical[first]}')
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
