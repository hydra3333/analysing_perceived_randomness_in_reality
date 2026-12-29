"""R-062 (PCF): THE OWNER'S OWN PICTURE (29 December 2026, 16:39), beside the one lottery the two AIs had written. FAIR INVENTED DRAWS ONLY.

HIS: a particle flies straight on. Round each number is a field, strongest at its centre and nothing at its radius. Each time the path
crosses the field of a free number, chance is asked ONCE, at the closest point: caught, or not. If not, it flies on, past the edge by a
rule (WRAPPED: in again at the other side; BOUNCED: back off the edge), until a field catches it. So a capture is certain; which number
is not. Here the chance at a distance d is peak x (1 - (d / radius)^2). The number it starts from: ASKED like any other, or LEFT ALONE
at the start.
THE ONE LOTTERY: all free numbers' closeness to a path of fixed length is added up and one number is drawn, once (design_questions.py).
Settings are for this trial only.   Run as design_questions.py, with this folder on PYTHONPATH too."""
import numpy as np

import av_games
import av_invented
from design_questions import BOARDS, TARGETS, boxes, capture, first_seven, step_of, weights_of

TICKETS, FAR = 2000, 60.


def crossings(start, step, at, size, radius: float, peak: float, edge: str, own: bool) -> tuple:
    """The fields a path crosses, in order: (numbers, chances, how far along). The board is laid out again and again, so the path is
    straight: copied side by side for WRAPPED, each copy a mirror image of the next for BOUNCED."""
    length = np.sqrt((step ** 2).sum())
    if length < 1e-9:                                                   # no movement: the nearest free number has it
        order = np.argsort(((at - start) ** 2).sum(axis=1), kind='stable')
        return order, np.ones(len(at)), np.zeros(len(at))
    way, reach = step / length, int(FAR / size.min()) + 2
    tiles = np.stack(np.meshgrid(np.arange(-reach, reach + 1), np.arange(-reach, reach + 1), indexing='ij'), axis=-1).reshape(-1, 1, 2)
    placed = np.where((tiles % 2 == 1) & (edge == 'BOUNCED'), size - 1 - at, at) + tiles * size
    away = placed - start
    along = away @ way
    off = np.sqrt(np.maximum((away ** 2).sum(axis=2) - along ** 2, 0))
    met = (off < radius) & (along > (-1e-9 if own else 1e-9)) & (along < FAR)
    numbers = np.broadcast_to(np.arange(len(at)), met.shape)[met]
    order = np.argsort(along[met], kind='stable')
    return numbers[order], (peak * (1 - (off[met] / radius) ** 2))[order], along[met][order]


def seven_times(paths: list, numbers: int, rng) -> tuple:
    """((tickets, 7) numbers; fields asked before the capture; how far it flew; how many were never caught)."""
    free, taken = np.ones((TICKETS, numbers), dtype=bool), np.empty((TICKETS, 7), dtype=int)
    asked, flown, lost = [], [], 0
    for turn, (who, chance, along) in enumerate(paths):
        open_to = free[:, who]
        hit = (rng.random((TICKETS, len(who))) < chance) & open_to
        caught, first = hit.any(axis=1), hit.argmax(axis=1)
        taken[:, turn] = np.where(caught, who[first], -1)
        for one in np.flatnonzero(~caught):                              # never caught: any free number (counted, so it can be judged)
            taken[one, turn] = rng.choice(np.flatnonzero(free[one]))
        lost += (~caught).sum()
        asked.append((np.cumsum(open_to, axis=1)[np.arange(TICKETS), first])[caught].mean())
        flown.append(along[first][caught].mean())
        free[np.arange(TICKETS), taken[:, turn]] = False
    return taken, np.mean(asked), np.mean(flown), lost


print('FAIR INVENTED DRAWS ONLY. Powerball 7x5, two histories, every 4th of the last 200 targets; the TOP seven of each.')
print(f'{"his picture":<46}{"fields":>8}{"boxes":>7}{"caught":>9}{"like":>7}{"like the":>10}{"never":>8}')
print(f'{"radius, chance at the centre, edge, start":<46}{"asked":>8}{"flown":>7}{"at start":>9}{"LAST":>7}{"lottery":>10}{"caught":>8}')
at, size = boxes('POWERBALL'), np.array(BOARDS['POWERBALL'], dtype=float)
for radius, peak, edge, own in ((1., .5, 'WRAPPED', True), (1., .5, 'WRAPPED', False), (1., .5, 'BOUNCED', False),
                                (1., .9, 'WRAPPED', False), (1., .2, 'WRAPPED', False), (.6, .5, 'WRAPPED', False)):
    kept = []
    for history in (1, 2):
        draws = np.array(av_invented.history(av_games.GAMES['POWERBALL'], history)[0]) - 1
        for target in range(len(draws) - TARGETS, len(draws), 4):
            three, last = at[draws[target - 3:target]], draws[target - 1]
            rng = np.random.default_rng([history, target])
            paths = [crossings(three[2][one], step_of(three)[one], at, size, radius, peak, edge, own) for one in range(7)]
            taken, asked, flown, lost = seven_times(paths, 35, rng)
            top = first_seven(np.bincount(taken.ravel(), minlength=35))
            lottery = first_seven(capture(weights_of(three, at)[1], rng.random((1000, 7)))[1].mean(axis=0))
            kept.append((asked, flown, 100 * (taken == last).mean(), len(top & set(last.tolist())), len(top & lottery),
                         100 * lost / taken.size))
    mean = np.mean(kept, axis=0)
    setting = f'{radius}, {peak:.0%}, {edge}, start {"asked" if own else "left alone"}'
    print(f'{setting:<46}{mean[0]:>8.1f}{mean[1]:>7.1f}{mean[2]:>8.0f}%'
          f'{mean[3]:>7.2f}{mean[4]:>10.2f}{mean[5]:>7.1f}%')
print('(LAST and the lottery: numbers shared, of 7; by luck 1.40. The lottery is the closest-approach rule on the flat board.)')
