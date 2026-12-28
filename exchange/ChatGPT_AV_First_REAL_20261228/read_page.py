"""Descriptive reading of the owner-supplied AV page. Python -B read_page.py <html>.
Print aggregate scores only. No HTML execution, DB access or writes.
Uses the page's division and points lookups. Not an independent test of prize rules.
"""
import base64
import itertools
import json
import sys

with open(sys.argv[1], encoding='utf8') as source:
    line = next(line for line in source if line.startswith('const HELD = '))
data = json.JSONDecoder().raw_decode(line.split(' = ', 1)[1])[0]
print(data['kind'], data['decision'][1])
print('Descriptive only. Counts in order TOP, WORST cost, WORST density.')
for game in data['games']:
    n = game['targets']
    print(game['shown'], game['first_target'], game['run']['run_last_draw'], n, 'scored')
    print('Follower targets', game['followed'], 'best TOP hits', game['best'])
    for name, row in game['beside'].items():
        print(name, row['bes_value'], 'usual', row['bes_usual'], 'chance', row['bes_chance'])
    main = [set(row[1:]) for row in game['draws'][6:]]
    extra = [set(row) for row in game['supplementaries'][6:]]
    assert len(main) == len(extra) == n
    keys = [f'{shape}_{way}_X{a}_{edge}' for (shape, _, _), way, a, edge in itertools.product(
        game['layouts'], game['ways'], range(1, 6), game['edges'])]
    rows = []
    for kind, packed in enumerate((game['given'], game['worst']['COST'], game['worst']['DENSITY'])):
        raw = base64.b64decode(packed)
        assert len(raw) == len(keys) * n * 7
        for m in range(len(keys)):
            hits = points = 0
            for t in range(n):
                j = 7 * (m * n + t)
                chosen = set(raw[j:j+7])
                assert len(chosen) == 7
                h = len(main[t] & chosen)
                hits += h
                division = game['division_table'][h][len(extra[t] & chosen)]
                points += game['points_table'][division]
            rows.append((hits, points, m, kind))
    for f, score in enumerate(('hits', 'points')):
        for k, prefix in enumerate(('best_', 'worst_cost_', 'worst_density_')):
            best = max(r[f] for r in rows if r[3] == k)
            assert best == game['beside'][prefix + score + ('_high' if k else '')]['bes_value']
        for kinds in ((0, 1, 2), (0, 1), (0, 2)):
            order = sorted((r for r in rows if r[3] in kinds), key=lambda r: (-r[f], -r[1-f], r[2], r[3]))
            print(score, kinds, 'first', keys[order[0][2]], 'cut', order[49][f])
            for label, subset in [('50', order[:50]), ('ties', [r for r in order if r[f] >= order[49][f]])]:
                print(label, [sum(r[3] == k for r in subset) for k in kinds])
