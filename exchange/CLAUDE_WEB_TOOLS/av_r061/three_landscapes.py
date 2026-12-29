"""R-061, on FAIR INVENTED DRAWS ONLY: are (a) hills alone, lower for the often drawn, (b) valleys alone, deeper for the often drawn, and
(c) hills below the average count and valleys above it, one landscape? The shape is prove_small.py's, corrected for the edges, with the counts
of all draws so far and no fading. Run as prove_small.py, with this folder on PYTHONPATH too."""
import numpy as np

import av_games
import av_invented
import av_rules
from prove_small import BOARDS, depth_and_slope, roll, sevens

for name, (rows, cols) in BOARDS.items():
    game = av_games.GAMES[name]
    boxes = np.stack([np.arange(game.numbers) % cols, np.arange(game.numbers) // cols], axis=1).astype(float)
    far, mains = np.array([cols - 1., rows - 1.]), av_rules.History(av_invented.history(game, 1)[0], game.numbers).mains
    count = np.array([np.bincount(mains[:at + 1].ravel(), minlength=game.numbers) for at in range(100, len(mains) - 1, 5)], dtype=float)
    now, average = mains[100:len(mains) - 1:5], count.mean(axis=1, keepdims=True)
    depths = {'(a) hills alone': count - count.max(axis=1, keepdims=True) - 1, '(b) valleys alone': count, '(c) both': count - average}
    at = np.random.default_rng(1).uniform(0, far, (len(now), 40, 2))
    slopes = {what: depth_and_slope(at, depth / average, boxes)[1] for what, depth in depths.items()}
    ends = {what: roll(boxes[now], np.zeros((len(now), 7, 2)), depth / average, boxes, far, 60., 64)[0] for what, depth in depths.items()}
    print(f'{name}: {len(now)} forecasts, 7 balls each from rest')
    for what in depths:
        print(f'  {what:<18} greatest difference of slope from (b) {np.abs(slopes[what] - slopes["(b) valleys alone"]).max():.1e}; '
              f'sevens unlike (b)\'s: {(sevens(ends[what], boxes) != sevens(ends["(b) valleys alone"], boxes)).any(axis=1).sum()}')
    turned = roll(boxes[now], np.zeros((len(now), 7, 2)), -count / average, boxes, far, 60., 64)[0]
    print(f'  the reverse, the often drawn high: sevens unlike (b)\'s: '
          f'{(sevens(turned, boxes) != sevens(ends["(b) valleys alone"], boxes)).any(axis=1).sum()}')
