"""Average vectors: build a TRIAL companion database from ONE INVENTED history of each game, measure it, check it, and time
the example questions. Run: python3 -I -B trial_database.py <av_walk, built> <a folder for the databases>"""
import math
import sqlite3
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAIRINGS = ('DIST', 'SQUARES', 'DRAWN', 'FAR', 'ANY')
DIVISIONS = {'POWERBALL': {2: 9, 3: 8, 4: 6, 5: 5, 6: 3, 7: 1}}
folder = Path(sys.argv[2])
folder.mkdir(parents=True, exist_ok=True)


def division(game, hits, extra):
    if game == 'POWERBALL':
        return DIVISIONS[game].get(hits, 0)
    return {7: 1, 6: 2 if extra else 3, 5: 4 if extra else 5, 4: 6, 3: 7 if extra else 0}.get(hits, 0)


def points(game, prize):
    top = 9 if game == 'POWERBALL' else 7
    return 0 if not prize else 2 * top if prize == 1 else top + 1 - prize


for game, numbers, draws, first in (('POWERBALL', 35, 454, 1144), ('OZLOTTO', 47, 241, 1474)):
    begun = time.time()
    path = folder / f'AV_{game}_INVENTED.sqlite'
    path.unlink(missing_ok=True)
    data = sqlite3.connect(path)
    data.executescript('PRAGMA journal_mode = OFF; PRAGMA synchronous = OFF;' + (HERE / 'trial_schema.sql').read_text())
    last = first + draws - 1
    data.execute('INSERT INTO run VALUES (?,?,?,?,?,?,?,?)', (game, 'INVENTED, seed 21', first, last, first + 6, first + 56, 'proposal v0.3', time.ctime()))
    shapes = [(r, math.ceil(numbers / r)) for r in range(1, numbers) if math.ceil(numbers / math.ceil(numbers / r)) == r]
    names = [f'{r}x{c}' for r, c in shapes]
    for (r, c), name in zip(shapes, names):
        data.execute('INSERT INTO layout VALUES (?,?,?,?,?)', (name, r, c, r * c - numbers, f'{numbers}x1' if r == 1 else None))
        empty = [(n // c, n % c) for n in range(numbers, r * c)]
        for n in range(numbers):
            row, col = n // c, n % c
            sides = [min(v, size - 1 - v) for v, size in ((col, c), (row, r)) if size > 1]
            data.execute('INSERT INTO box VALUES (?,?,?,?,?,?,?)', (name, n + 1, col, row, sum(s == 0 for s in sides), min(sides),
                         int(any(abs(row - a) <= 1 and abs(col - b) <= 1 for a, b in empty))))
    keys, m = [], 0
    for name in names:
        for way in range(5):
            for x in range(1, 6):
                for edge in ('COMES_BACK', 'STOPS'):
                    motion = 'TOGETHER' if way == 4 else 'APART'
                    keys.append((motion, name, PAIRINGS[way], x, edge))
                    data.execute('INSERT INTO combination VALUES (?,?,?,?,?,?,?)', (m, f'{name}_{"TOGETHER" if way == 4 else PAIRINGS[way]}_X{x}_{edge}', *keys[-1]))
                    m += 1
    history, extra = {}, {}
    links, lands, sevens = [], [], {}
    process = subprocess.Popen([sys.argv[1], str(numbers), str(draws), '1', '21', '0', '0', 'ROWS'], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
    put_links = 'INSERT INTO link VALUES (?,?,?,?,?,?)'
    put_lands = 'INSERT INTO landing VALUES (?,?,?,?,?,?,?,?,?,?)'
    for line in process.stdout:
        w = line.split()
        if w[0] == 'DRAW':
            t = int(w[1])
            history[t], extra[t] = [int(v) for v in w[2:9]], {int(v) for v in w[9:]}
            data.execute('INSERT INTO draw VALUES (?,?,?)', (first + t, t, int(t >= 6)))
            data.executemany('INSERT INTO drawn VALUES (?,?,?)', [(first + t, n, k) for k, n in enumerate(history[t], 1)])
            data.executemany('INSERT INTO scoring_only VALUES (?,?)', [(first + t, n) for n in extra[t]])
        elif w[0] == 'LINK':
            links.append((names[int(w[1])], PAIRINGS[int(w[2])], first + int(w[3]), int(w[4]), int(w[5]), int(w[6])))
        else:
            m, t = int(w[1]), int(w[2])
            if t < draws:
                wanted, given = int(w[9]), int(w[10])
                lands.append((m, first + t, int(w[3]), int(w[4]) or None, int(w[5]), int(w[6]), float(w[7]), float(w[8]), wanted or None, given))
                seven = sevens.setdefault((m, t), [[], 0])
                seven[0].append(given)
                seven[1] |= wanted != given
                if len(lands) > 200000:
                    data.executemany(put_lands, lands)
                    lands = []
    data.executemany(put_links, links)
    data.executemany(put_lands, lands)
    so_far, table = {}, []
    for (m, t), (given, settled) in sorted(sevens.items()):
        hits, more = len(set(given) & set(history[t])), len(set(given) & extra[t])
        prize = division(game, hits, more)
        a, b = so_far.get(m, (0, 0))
        so_far[m] = a + hits, b + points(game, prize)
        table.append((m, first + t, ' '.join(f'{n:02d}' for n in sorted(given)), int(settled), hits, more, prize, points(game, prize), *so_far[m]))
    data.executemany('INSERT INTO forecast VALUES (?,?,?,?,?,?,?,?,?,?)', table)
    for rule, one, two in (('FOLLOW_HITS', 'fct_hits_so_far', 'fct_points_so_far'), ('FOLLOW_POINTS', 'fct_points_so_far', 'fct_hits_so_far')):
        data.execute(f"""INSERT INTO follower_choice
            WITH before AS (SELECT fct_target + 1 AS target, fct_cmb_id AS id, {one} AS one, {two} AS two, max({one}) OVER w AS top FROM forecast
                            WHERE fct_target + 1 >= {first + 56} AND fct_target < {last} WINDOW w AS (PARTITION BY fct_target)),
                 level AS (SELECT *, max(two) OVER (PARTITION BY target) AS top_two FROM before WHERE one = top)
            SELECT '{rule}', target, min(id) FILTER (WHERE two = top_two), count(*), count(*) FILTER (WHERE two = top_two) FROM level GROUP BY target""")
    data.commit()
    data.execute('ANALYZE')
    data.commit()
    built = time.time() - begun
    print(f'== {game}: built in {built:.0f} s; {path.stat().st_size / 1e6:.0f} MB')
    for (name,) in data.execute("SELECT name FROM sqlite_schema WHERE type = 'table' AND name NOT LIKE 'sqlite%'").fetchall():
        size = data.execute('SELECT sum(pgsize) FROM dbstat WHERE name = ?', (name,)).fetchone()[0]
        print(f'   {name:18s}{data.execute(f"SELECT count(*) FROM {name}").fetchone()[0]:10,d} rows {size / 1e6:8.1f} MB')
    key, target = '7x5_DIST_X3_COMES_BACK' if numbers == 35 else '7x7_DIST_X3_COMES_BACK', first + 100
    questions = (
        ('1a. where did each of the seven of one forecast come from, stage by stage?', f"SELECT lnd_number, lnd_trail_start, round(average_across, 3), round(average_down, 3), round(raw_col, 3), round(raw_row, 3), round(lnd_goal_col, 3), round(lnd_goal_row, 3), lnd_wanted, lnd_given, round(goal_to_given, 3), was_drawn FROM v_landing WHERE cmb_key = '{key}' AND lnd_target = {target} ORDER BY lnd_number"),
        ('1b. its trails, step by step', f"SELECT lnd_number, step_back, from_number, to_number, had_equal FROM v_trail WHERE cmb_key = '{key}' AND lnd_target = {target} ORDER BY lnd_number, step_back"),
        ('2. on which draws did the two edge rules differ, and which did better?', f"SELECT count(*), sum(comes_back_hits), sum(stops_hits) FROM v_two_edges WHERE cmb_lay_id = '{key[:3]}' AND cmb_pairing = 'DIST' AND cmb_arrows = 3"),
        ('3. where the followers differed: who led before, how settled, what each earned', "SELECT a.fol_target, a.followed, a.its_hits_before, a.settled_by, a.hits_earned, a.points_earned, b.followed, b.its_points_before, b.settled_by, b.hits_earned, b.points_earned FROM v_follower a JOIN v_follower b ON b.fol_target = a.fol_target AND b.fol_rule = 'FOLLOW_POINTS' WHERE a.fol_rule = 'FOLLOW_HITS' AND a.followed <> b.followed ORDER BY a.fol_target LIMIT 3"),
        ('4a. which combinations gave the same seven on one draw?', f"SELECT fct_seven, count(*), group_concat(cmb_key, ', ') FROM forecast JOIN combination ON cmb_id = fct_cmb_id WHERE fct_target = {target} GROUP BY fct_seven HAVING count(*) > 1 ORDER BY 2 DESC LIMIT 1"),
        ('4b. how often did each merely repeat the last draw?', "SELECT cmb_arrows, round(100.0 * avg(fct_seven = (SELECT group_concat(printf('%02d', dwn_number), ' ' ORDER BY dwn_number) FROM drawn WHERE dwn_drw_number = fct_target - 1)), 1) FROM forecast JOIN combination ON cmb_id = fct_cmb_id GROUP BY cmb_arrows"),
        ('5. the scoreboard after one draw', f"SELECT * FROM v_scoreboard WHERE fct_target = {target} ORDER BY place_by_hits LIMIT 2"),
        ('6. final table, best first', "SELECT cmb_key, sum(fct_hits), sum(fct_points), sum(fct_division > 0) FROM forecast JOIN combination ON cmb_id = fct_cmb_id GROUP BY cmb_id ORDER BY 2 DESC, 3 DESC LIMIT 2"),
        ('7. edges: where did one combination\'s forecasts fall, against the boxes of that kind?', f"SELECT given_ends, times_given, times_drawn, boxes_of_that_kind FROM v_where WHERE cmb_key = '{key}'"),
        ('8. edges: every combination at once (the largest question)', "SELECT given_ends, count(*), sum(was_drawn) FROM v_landing WHERE cmb_lay_id <> '1x35' GROUP BY given_ends"),
        ('9. sides passed: how often and how far, one combination', f"SELECT count(*), round(max(past_left), 2), round(max(past_right), 2), round(max(past_top), 2), round(max(past_bottom), 2) FROM v_crossing WHERE cmb_key = '{key}'"),
    )
    for words, sql in questions:
        begun = time.time()
        answer = data.execute(sql).fetchall()
        print(f'-- {words}  [{time.time() - begun:.2f} s]')
        for row in answer[:7]:
            print('     ' + ' | '.join(str(v)[:90] for v in row))
    count = len(keys)
    checks = (
        ('forecasts: one a combination and target', f'SELECT count(*) = {count * (draws - 6)} FROM forecast'),
        ('landings: seven a forecast', f'SELECT count(*) = {7 * count * (draws - 6)} FROM landing'),
        ('seven different boxes, and the forecast is those boxes', "SELECT count(*) = 0 FROM (SELECT group_concat(printf('%02d', lnd_given), ' ' ORDER BY lnd_given) AS s, lnd_cmb_id AS c, lnd_target AS t, count(DISTINCT lnd_given) AS n FROM landing GROUP BY 2, 3) JOIN forecast ON fct_cmb_id = c AND fct_target = t WHERE s <> fct_seven OR n <> 7"),
        ('every trail begins where its links say', 'SELECT count(*) = 0 FROM v_trail JOIN combination USING (cmb_key) JOIN landing l ON l.lnd_cmb_id = cmb_id AND l.lnd_target = v_trail.lnd_target AND l.lnd_number = v_trail.lnd_number WHERE step_back = cmb_arrows AND from_number <> lnd_trail_start'),
        ('hits counted again from the draws', 'SELECT count(*) = 0 FROM (SELECT lnd_cmb_id c, lnd_target t, sum(EXISTS (SELECT 1 FROM drawn WHERE dwn_drw_number = lnd_target AND dwn_number = lnd_given)) h FROM landing GROUP BY 1, 2) JOIN forecast ON fct_cmb_id = c AND fct_target = t WHERE h <> fct_hits'),
        ('a follower earns only what its choice earned', 'SELECT sum(hits_earned) = (SELECT sum(fct_hits) FROM follower_choice JOIN forecast ON fct_cmb_id = fol_cmb_id AND fct_target = fol_target) FROM v_follower'),
    )
    for words, sql in checks:
        begun = time.time()
        print(('PASS: ' if data.execute(sql).fetchone()[0] else 'FAIL: ') + words + f'  [{time.time() - begun:.1f} s]')
    data.close()
