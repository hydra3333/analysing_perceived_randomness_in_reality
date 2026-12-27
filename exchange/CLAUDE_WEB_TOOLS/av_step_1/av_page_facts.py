"""AV, step 1: what check_av_page.js holds the page to, read from the databases by SQL alone. INVENTED draws only.
Run: python3 -B av_page_facts.py <POWERBALL database> <OZLOTTO database> > facts.json"""
import json
import sqlite3
import sys

found = []
for path in sys.argv[1:]:
    data = sqlite3.connect(f'file:{path}?mode=ro', uri=True)
    first, targets, game = data.execute('SELECT run_first_target, run_last_draw - run_first_target + 1, run_game FROM run').fetchone()
    column = lambda sql: [row[0] for row in data.execute(sql)]                       # noqa: E731
    after, hard = first + 99, {'POWERBALL': '7x5', 'OZLOTTO': '7x7'}[game]
    fact = {'game': game, 'first': first, 'last': first + targets - 1, 'keys': column('SELECT cmb_key FROM combination ORDER BY cmb_id'),
            'hits': column('SELECT sum(fct_hits) FROM forecast GROUP BY fct_cmb_id ORDER BY fct_cmb_id'),
            'points': column('SELECT sum(fct_points) FROM forecast GROUP BY fct_cmb_id ORDER BY fct_cmb_id'),
            'worst': {rule: column(f"SELECT sum(wst_hits) FROM worst WHERE wst_rule = '{rule}' GROUP BY wst_cmb_id ORDER BY wst_cmb_id")
                      for rule in ('COST', 'DENSITY')},
            'landings': data.execute(
                'SELECT lnd_cmb_id, lnd_target - ?, lnd_number, lnd_trail_start, average_across, average_down, goal_col, goal_row, '
                'ifnull(l.lnd_wanted, 0), l.lnd_given FROM landing l JOIN combination c ON cmb_id = lnd_cmb_id JOIN v_landing v ON v.cmb_key = '
                'c.cmb_key AND v.lnd_target = l.lnd_target AND v.lnd_number = l.lnd_number WHERE l.lnd_target % 97 = 5'.replace(
                    'lnd_number, lnd_trail_start', 'l.lnd_number, l.lnd_trail_start').replace('lnd_target - ?', 'l.lnd_target - ?', 1), (first,)).fetchall(),
            'board': dict(zip(('after', 'key', 'hits'), data.execute(
                'SELECT fct_target, cmb_key, fct_hits_so_far FROM forecast JOIN combination ON cmb_id = fct_cmb_id WHERE fct_target = ? ORDER BY '
                'fct_hits_so_far DESC, fct_points_so_far DESC, cmb_id LIMIT 1', (after,)).fetchone())),
            'followers': {}, 'above': {},
            # the average arrows of some settings, in boxes, every draw and every position: the hardest to draw among them
            'arrows': [(m, place, number, across, down) for shape, rest in ((hard, 'FAR_X1_COMES_BACK'), (hard, 'FAR_X1_STOPS'),
                       ('1x35' if game == 'POWERBALL' else '1x47', 'FAR_X1_COMES_BACK'), (hard, 'DIST_X3_COMES_BACK'), (hard, 'TOGETHER_X1_STOPS'))
                       for m, place, number, across, down in data.execute(
                           'SELECT cmb_id, lnd_target - ?, lnd_number, 1.0 * lnd_across_sum / cmb_divisor, 1.0 * lnd_down_sum / cmb_divisor '
                           'FROM landing JOIN combination ON cmb_id = lnd_cmb_id WHERE cmb_key = ? ORDER BY 2, 3', (first, f'{shape}_{rest}'))],
            # what the leaders' followers take for the draw after the scoreboard's
            'takes': column(f'SELECT cmb_key FROM follower_choice JOIN combination ON cmb_id = fol_cmb_id WHERE fol_target = {after + 1} ORDER BY '
                            'fol_rule'),
            'repeats': column('SELECT total(repeats_last) FROM combination JOIN v_forecast USING (cmb_key) GROUP BY cmb_id ORDER BY cmb_id'),
            'divisions': column('SELECT by_division FROM v_final JOIN combination USING (cmb_key) ORDER BY cmb_id')}
    for rule in ('FOLLOW_HITS', 'FOLLOW_POINTS'):
        draws, hits, points = data.execute('SELECT count(*), sum(fct_hits), sum(fct_points) FROM follower_choice JOIN forecast ON fct_cmb_id = '
                                           'fol_cmb_id AND fct_target = fol_target WHERE fol_rule = ?', (rule,)).fetchone()
        last = data.execute('SELECT cmb_key FROM follower_choice JOIN combination ON cmb_id = fol_cmb_id WHERE fol_rule = ? ORDER BY fol_target '
                            'DESC LIMIT 1', (rule,)).fetchone()[0]
        fact['followers'][rule] = {'draws': draws, 'hits': hits, 'points': points, 'last': last}
    fact['differ'] = data.execute("SELECT count(*) FROM follower_choice a JOIN follower_choice b ON b.fol_target = a.fol_target AND b.fol_rule = "
                                  "'FOLLOW_POINTS' WHERE a.fol_rule = 'FOLLOW_HITS' AND a.fol_cmb_id <> b.fol_cmb_id").fetchone()[0]
    for score, mark in (('hits', {'POWERBALL': 662, 'OZLOTTO': 268}[game]), ('points', {'POWERBALL': 296, 'OZLOTTO': 12}[game])):
        fact['above'][score] = sum(value >= mark for value in fact[score])
    found.append(fact)
print(json.dumps(found))
