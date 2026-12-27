"""Witnesses from the default invented preview. No page launch or project database required."""
import sys
from pathlib import Path

import numpy as np

root = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(root / 'a_p_r_i_r_DEV/DB/AV'))
import av_games
import av_invented
import av_rules
import av_walk

for game in av_games.GAMES.values():
    data = av_invented.history(game, 1)
    history = av_rules.History(data[0], game.numbers)
    setting = next(s for s in av_rules.settings(game.numbers)
                   if s.layout.rows == 7 and s.way == 'FAR' and s.arrows == 1 and s.edge == 'COMES_BACK')
    f = av_rules.forecasts(history, setting, np.arange(5, game.draws - 1), with_worst=False)
    print(game.id, setting.key)
    # picture() clips the endpoint on the two axes separately, room=1.5.
    cols, rows = setting.layout.cols, setting.layout.rows
    x, y = f.now % cols, f.now // cols
    dx = np.clip(x + f.across, -1.8, cols+.8) - x
    dy = np.clip(y + f.down, -1.8, rows+.8) - y
    wrong = abs(dx*f.down - dy*f.across) > 1e-8
    i, k = np.argwhere(wrong)[0]
    print('direction changed', wrong.sum(), 'of', wrong.size, 'example target', game.first_target+i,
          'from', f.now[i,k]+1, 'actual xy', f.across[i,k], f.down[i,k],
          'drawn xy', round(float(dx[i,k]), 2), round(float(dy[i,k]), 2))
    w = av_walk.walk(game, *data, with_worst=False)
    print('secondary BEST points', w.top.points.sum(axis=1).max())
    for i in range(len(w.chosen['FOLLOW_HITS'])):
        scores = [int(w.top.points[w.chosen[r][i], 50+i]) for r in av_walk.FOLLOWERS]
        if any(w.level[r][i,1]>1 and scores[k]==0 for k,r in enumerate(av_walk.FOLLOWERS)):
            print('example tie and no prize', game.first_followed+i, 'points by follower', scores)
            break
    for n in range(1,51):
        j = np.flatnonzero(w.top.hits[:,:n].sum(axis=1) == w.top.hits[:,:n].sum(axis=1).max())
        if n == 1 or n == 49:
            print('after', n, 'forecasts, leaders by hits', len(j), 'no choice yet')
