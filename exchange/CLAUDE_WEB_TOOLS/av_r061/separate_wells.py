"""R-061, on FAIR INVENTED DRAWS ONLY: the owner's picture, each number its own hill or well, nothing divided out at the edges. Are his (a)
all hills, lower for the often drawn, (b) all wells, deeper for the often drawn, and (c) both, about the average, still one landscape?
Balls start at rest, one in every box, and roll one draw interval at a like strength. Run as prove_small.py, with this folder on the path."""
import numpy as np

import av_games
import av_invented
import av_rules


def pull(at, depth, boxes, wide):
    """The slope towards the deeper, of plain marks exp(-d^2 / 2 wide^2) added up."""
    away = boxes[None, None] - at[:, :, None]
    kernel = np.exp(-.5 * (away ** 2).sum(axis=3) / wide ** 2)
    return (kernel[..., None] * depth[:, None, :, None] * away).sum(axis=2) / wide ** 2


game, cols, rows = av_games.GAMES['POWERBALL'], 5, 7
boxes = np.stack([np.arange(35) % cols, np.arange(35) // cols], axis=1).astype(float)
far, mains = np.array([cols - 1., rows - 1.]), av_rules.History(av_invented.history(game, 1)[0], 35).mains
count = np.array([np.bincount(mains[:at + 1].ravel(), minlength=35) for at in range(100, 453, 10)], dtype=float)
count /= count.mean(axis=1, keepdims=True)
inside = np.flatnonzero((boxes[:, 0] % (cols - 1) > 0) & (boxes[:, 1] % (rows - 1) > 0))
kinds = {'(a) all hills': count - count.max(axis=1, keepdims=True) - .1, '(b) all wells': count, '(c) both': count - 1}
print('Powerball 7x5, all draws counted, no fading. A ball a quarter of a box to the right of a number: is it drawn in or pushed off?')
for wide in (.25, .5, 1.):
    print(f'marks {wide} of a box wide (numbers away from the edges, and all 35)')
    spot = np.repeat((boxes + [.25, 0])[None], len(count), axis=0)
    for what, depth in kinds.items():
        inward = pull(spot, depth, boxes, wide)[:, :, 0] < 0
        often = count > 1
        print(f'  {what:<14} drawn in: often drawn {100 * inward[:, inside][often[:, inside]].mean():3.0f}%, '
              f'seldom drawn {100 * inward[:, inside][~often[:, inside]].mean():3.0f}%;  all 35: {100 * inward.mean():3.0f}%')
