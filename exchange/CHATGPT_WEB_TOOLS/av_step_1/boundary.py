"""AV at f80cd574. Exercise only a reader against a purpose-built invented SQLite fixture.
No command entry point. No project results. Independently check the follower distribution.
"""
import math
import sqlite3
import sys
import tempfile
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import numpy as np

root = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(root / 'a_p_r_i_r_DEV/DB/AV'))
import av_run
import av_games
import av_chance
import av_invented
import db_session
import db_status
import db_writer


def check_range(game, folder):
    last = game.last
    path = folder / 'DB' / f'DB_{game.id}_d{last+1}_20261227_123456789.sqlite'
    db = sqlite3.connect(path)
    db.execute(f'PRAGMA application_id={db_writer.APPLICATION_ID}')
    db.execute('CREATE TABLE build AS SELECT ? bld_gam_id, ? bld_last_drw_number, 1 bld_rsv_version, '
               "'invented' bld_results_sha256, 'DEV' bld_tree_role, 'here' bld_tree_root, 'stamp' bld_stamp",
               (game.id, last + 1))
    db.execute('CREATE TABLE drawn_number(dnm_drw_number, dnm_role, dnm_drawn_order, dnm_number)')
    mains, more = av_invented.history(game, 81)
    for role, rows in [('MAIN', mains), ('SUPPLEMENTARY', more)]:
        for i, row in enumerate(rows + [rows[0]], game.first):
            db.executemany('INSERT INTO drawn_number VALUES (?,?,?,?)',
                           [(i, role, pos, n) for pos, n in enumerate(row, 1)])
    db.commit()
    observed = []
    def status(settings, facts):
        observed.append(facts['bld_last_drw_number'])
        return (1, 'invented')

    settings = SimpleNamespace(tree_root=folder, role='DEV')
    # Spy instead of any accepted-file access. Only db_session's settings and comparison inputs are substituted.
    cmp = (('accepted results', ('bld_rsv_version', 'bld_results_sha256'), status),)
    with patch.object(db_session, 'read_settings', return_value=settings), patch.object(db_status, 'COMPARISONS', cmp):
        first = av_run.real_source(game, folder)
        assert (first.mains, first.supplementaries) == (mains, more)
        db.execute('UPDATE drawn_number SET dnm_number=-1 WHERE dnm_drw_number>?', (last,))
        db.commit()
        assert av_run.real_source(game, folder) == first
        db.execute('UPDATE drawn_number SET dnm_drawn_order=8-dnm_drawn_order '
                   'WHERE dnm_drw_number=? AND dnm_role=?', (last, 'MAIN'))
        db.commit()
        assert av_run.real_source(game, folder).sha256 != first.sha256
        print(game.id, 'outside edit ignored, last draw order edit detected. Status callback saw', observed)
    db.close()


def check_law(game):
    # Hold the draw fixed. Count all possible tickets by their intersections with the two winning sets.
    n, s = game.numbers, game.supplementaries
    counts = np.zeros((2, 19), dtype=np.int64)
    for h in range(8):
        for b in range(min(7-h, s)+1):
            many = math.comb(7, h) * math.comb(s, b) * math.comb(n-7-s, 7-h-b)
            points = [0, 0, 1, 2, 4, 5, 7, 18][h] if n == 35 else [0, 0, 0, int(b>0), 2, 3+(b>0), 5+(b>0), 14][h]
            counts[0, h] += many
            counts[1, points] += many
    for score, count in zip(['hits', 'points'], counts):
        assert sum(count) == math.comb(n, 7)
        draws = 398 if n == 35 else 185
        law = np.array([1.])
        for _ in range(draws):
            law = np.convolve(law, np.trim_zeros(count, 'b') / sum(count))
        assert np.allclose(law, av_chance.fair_law(game, score, draws), rtol=1e-10, atol=1e-14)
        print(game.id, score, 'exact-law 5% mark', next(k for k in range(len(law)) if law[k:].sum() <= .05))


with tempfile.TemporaryDirectory() as folder:
    (Path(folder)/'DB').mkdir()
    for game in av_games.GAMES.values():
        check_range(game, Path(folder))
        check_law(game)
