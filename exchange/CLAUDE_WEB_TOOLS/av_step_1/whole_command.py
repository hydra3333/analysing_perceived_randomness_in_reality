"""AV, step 1: the whole command, both games at their full length, in a scratch tree. NO REAL DRAW IS READ.

INVENTED is run as the owner will run it. REAL is run on results databases made here from INVENTED draws, with 40 draws
more than there were when the study was approved, so that every step of a later real run is taken: the reading, luck over
as many draws, the databases, the report. What it prints says REAL because the command cannot know better; the draws are made up.
Run from a_p_r_i_r_DEV: PYTHONPATH=src:src/methods:tests:DB/system:DB/AV python3 -B <this file> <an empty folder>"""
import contextlib
import random
import re
import sqlite3
import sys
from pathlib import Path

sys.path[:0] = ['src', 'src/methods', 'tests', 'DB/system', 'DB/AV']
import research_fixtures as fx                              # noqa: E402
import av_games                                             # noqa: E402
import av_run                                               # noqa: E402
from db_fixtures import small_database                      # noqa: E402
from test_research_db_build import copy_db                  # noqa: E402

tree = fx.make_tree(Path(sys.argv[1]) / 'tree')
copy_db(tree)
for game in av_games.GAMES.values():
    path, dice = small_database(tree / 'DB', game.id, game.last + 40), random.Random(20261227)
    with contextlib.closing(sqlite3.connect(path)) as database:
        for draw in range(game.first, game.last + 41):
            seven = dice.sample(range(1, game.numbers + 1), 7 + game.supplementaries)
            rows = [(draw, 'MAIN', order, 0, 0, 'MAIN', n) for order, n in enumerate(seven[:7], 1)]
            rows += [(draw, 'SUPPLEMENTARY', order, 1, 0, 'MAIN', n) for order, n in enumerate(seven[7:], 1)]
            if game.id == 'POWERBALL':
                rows.append((draw, 'POWERBALL', 1, 0, 1, 'POWERBALL', dice.randint(1, 20)))
            database.executemany('INSERT INTO drawn_number (dnm_drw_number, dnm_role, dnm_drawn_order, dnm_is_supplementary, '
                                 'dnm_is_powerball, dnm_bar_id, dnm_number) VALUES (?, ?, ?, ?, ?, ?, ?)', rows)
        database.commit()
bad = 0
for words in (['INVENTED'], ['REAL']):
    print('>>> AV_RUN.bat ' + ' '.join(words), flush=True)
    bad += av_run.main(words, tree) != 0
    print()
folder = tree / 'DB'
for name in ('AV_REPORT_INVENTED.txt', 'AV_REPORT_REAL.txt'):
    text = (folder / name).read_text(encoding='ascii')
    print(f'>>> the first lines of {name}')
    print('\n'.join(text.split('\n')[:22]))
    print()
sys.exit(bad)
