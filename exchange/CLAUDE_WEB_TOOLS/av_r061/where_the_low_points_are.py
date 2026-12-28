"""R-061, on FAIR INVENTED DRAWS ONLY: are the last draw's numbers low points of the sheet; and what does one setting of the ball cost?
Run as prove_small.py, with this folder on PYTHONPATH too."""
import time

import numpy as np

import av_games
import av_invented
import av_rules
from prove_small import BOARDS, depth_and_slope, roll, sevens, surface

for name, (rows, cols) in BOARDS.items():
    game = av_games.GAMES[name]
    boxes = np.stack([np.arange(game.numbers) % cols, np.arange(game.numbers) // cols], axis=1).astype(float)
    far, origins = np.array([cols - 1., rows - 1.]), np.arange(av_games.FIRST_TARGET_PLACE - 1, game.draws - 1)
    lowest, spent, times = [], [], 10
    for number in range(1, times + 1):
        mains = av_rules.History(av_invented.history(game, number)[0], game.numbers).mains
        dents, now = surface(mains, game.numbers, origins), mains[origins]
        everywhere = np.repeat(boxes[None], len(now), axis=0)
        depth = depth_and_slope(everywhere, dents, boxes)[0]
        near = np.abs(boxes[:, None] - boxes[None]).max(axis=2) <= 1
        low = np.stack([depth[:, at] >= depth[:, near[at]].max(axis=1) for at in range(game.numbers)], axis=1)
        lowest.append(np.take_along_axis(low, now, axis=1).sum(axis=1).mean())
        for balls in ('seven', 'every box'):
            began = time.perf_counter()
            first = boxes[now] if balls == 'seven' else everywhere
            end, _ = roll(first, np.zeros_like(first), dents, boxes, far, 16, 64)
            if balls == 'seven':
                sevens(end, boxes)
            spent.append(time.perf_counter() - began)
    print(f'{name}: of the last draw\'s seven, {np.mean(lowest):.2f} are deeper than every box beside them')
    print(f'   one setting on 999 histories, one core: seven balls {999 * np.mean(spent[::2]) / 60:.0f} minutes, '
          f'a ball in every box {999 * np.mean(spent[1::2]) / 60:.0f} minutes')
