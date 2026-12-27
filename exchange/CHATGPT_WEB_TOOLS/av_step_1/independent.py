"""Independent AV checks at f80cd574. Linux, Python with NumPy/SciPy, gcc. Only invented data in scratch."""
from pathlib import Path
import csv
import hashlib
import math
import sqlite3
import subprocess
import sys
import tempfile
from unittest import mock

root = Path(__file__).resolve().parents[3]
av = root / 'a_p_r_i_r_DEV/DB/AV'
sys.path.insert(0, str(av))
import av_run
import av_games
import av_chance
import av_invented
import av_report
import av_walk
import av_database
import db_checks
import db_writer
import numpy as np

c = root / 'exchange/CLAUDE_WEB_TOOLS/av_step_1/av_fair.c'


def invented(game, index):
    # Address each 64-bit word directly. Reject repeats within the same draw.
    modulus = 2**64
    line = 2 * index + int(game.numbers == 47)
    def balls():
        for i in range(1, 100000):
            x = (line * 0xd1342543de82ef95 + i * 0x9e3779b97f4a7c15) % modulus
            for shift, factor in [(30, 0xbf58476d1ce4e5b9), (27, 0x94d049bb133111eb)]:
                x = (x ^ (x // 2**shift)) * factor % modulus
            yield 1 + ((x ^ (x // 2**31)) // 2048 * game.numbers) // 2**53
    source = balls()
    rows = [[] for _ in range(game.draws)]
    for size in (7, 7 + game.supplementaries):
        for row in rows:
            while len(row) < size:
                ball = next(source)
                if ball not in row:
                    row.append(ball)
    return [r[:7] for r in rows], [r[7:] for r in rows]


def checks(tmp, game):
    raw = av / ('chance_' + game.id + '.csv')
    print(game.id, hashlib.sha256(raw.read_bytes()).hexdigest())
    lines = raw.read_text().splitlines()
    assert lines[8].endswith(hashlib.sha256(c.read_bytes()).hexdigest())
    head, *rows = csv.reader(lines[9:10009])
    assert len(rows) == 9999
    for i, row in enumerate(rows, 1):
        assert int(row[0]) == i and len(row) == 23
        assert all(row[1:15]) and all(bool(x) == (i <= 999) for x in row[15:])
    data = av_chance.read(game)
    for key, values in zip(head[1:], list(zip(*rows))[1:]):
        low = key.startswith('lowest') or key.endswith('_low')
        vals = [int(x) for x in values if x]
        assert vals == data.totals[key].tolist()
        if key.startswith('followers_same'):
            continue
        ordered = sorted(vals, reverse=not low)
        marks = []
        for denom in (20, 40):
            excluded = ordered[(len(vals)+1)//denom - 1]
            cutoff = excluded + (-1 if low else 1)
            if low and cutoff < 0:
                cutoff = None
            got = av_chance.cutoff(np.array(vals), 1/denom, low)
            assert got == cutoff, (key, got, cutoff)
            marks.append(cutoff)
        print(key, ordered[len(vals)//2], *marks)
    for h in [37, 999, 1000, 9143]:
        draws = invented(game, h)
        assert draws == av_invented.history(game, h)
        out = subprocess.check_output([str(tmp/'fair'), game.id, str(h), str(h), '999', 'S'], text=True)
        assert out.splitlines()[0] == lines[9+h]
        if h in (37, 9143):
            walked = av_walk.walk(game, *draws, with_worst=h <= 999)
            totals = av_walk.summary(walked)
            assert [str(totals.get(k, '')) for k in head[1:]] == rows[h-1][1:]
            # Re-select one target at a time. Add the scores only after each choice.
            a = np.zeros(len(walked.settings), dtype=int)
            b = a.copy()
            for t in range(game.targets):
                if t >= 50:
                    for rule, x, y in [('FOLLOW_HITS', a, b), ('FOLLOW_POINTS', b, a)]:
                        k = max(range(len(x)), key=lambda j: (x[j], y[j], -j))
                        assert k == walked.chosen[rule][t-50]
                a += walked.top.hits[:, t]
                b += walked.top.points[:, t]
        print(h, 'stream and C line match', 'Python totals and choices match' if h in (37, 9143) else '')
    row = rows[1999]
    row[1] = str(int(row[1]) + 1)
    lines[2009] = ','.join(row)
    (tmp / raw.name).write_text('\n'.join(lines)+'\n')
    edited = av_chance.read(game, tmp)
    print('changed best hits for line 2000 accepted', edited.totals['best_hits'][1999] == int(row[1]))


with tempfile.TemporaryDirectory() as temp:
    folder = Path(temp)
    subprocess.run(['gcc', '-O3', str(c), '-lm', '-o', str(folder/'fair')], check=True)
    for g in av_games.GAMES.values():
        checks(folder, g)
