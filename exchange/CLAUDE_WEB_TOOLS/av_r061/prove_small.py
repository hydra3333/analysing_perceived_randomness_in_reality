"""R-061, a small proving trial on FAIR INVENTED DRAWS ONLY: what do a fading surface, a rolling ball and a fitted line do to a forecast?

Nothing here asks whether any of them forecasts well. It asks whether they behave, how often they change the seven, and into what.
The surface is the reviewer's of turn 7: each number's dent halves in three draws, exp(-d^2/2) wide, divided by the same kernels over
every box that holds a number, so that equal dents make a flat sheet. The flat forecast is DIST, three arrows, STOPS, on 7x5 and 7x7.
Run from a_p_r_i_r_DEV with PYTHONPATH=src:src/methods:DB/system:DB/AV:   python3 -B prove_small.py <histories>"""
import sys

import numpy as np
from scipy.ndimage import label

import av_games
import av_invented
import av_rules

BOARDS = {'POWERBALL': (7, 5), 'OZLOTTO': (7, 7)}     # rows, columns
FADE, ARROWS = 2 ** (-1 / 3), 3
STEPS = [(down, across) for down in range(-6, 7) for across in range(-6, 7) if (down, across) != (0, 0)]


def surface(mains: np.ndarray, numbers: int, origins: np.ndarray) -> np.ndarray:
    """(origins, numbers): how deep each number's own dent is once the draw at each origin has been added."""
    dents, kept = np.zeros(numbers), []
    for draw in mains:
        dents = dents * FADE
        dents[draw] += 1
        kept.append(dents)
    return np.array(kept)[origins]


def depth_and_slope(at: np.ndarray, dents: np.ndarray, boxes: np.ndarray) -> tuple:
    """at: (sets, balls, 2) places, across and down. dents: (sets, numbers). (depth, slope towards the deeper)."""
    away = boxes[None, None] - at[:, :, None]
    kernel = np.exp(-.5 * (away ** 2).sum(axis=3))
    whole, held = kernel.sum(axis=2), (kernel * dents[:, None]).sum(axis=2)
    d_held = (kernel[..., None] * dents[:, None, :, None] * away).sum(axis=2)
    d_whole = (kernel[..., None] * away).sum(axis=2)
    return held / whole, (d_held * whole[..., None] - held[..., None] * d_whole) / whole[..., None] ** 2


def roll(at, speed, dents, boxes, far, strength: float, ticks: int) -> tuple:
    """Balls rolled for one draw interval; they stop dead against an edge. (where they end, every place they passed)."""
    at, speed, tick, path = at.copy(), speed.copy(), 1 / ticks, [at.copy()]
    pull = strength * depth_and_slope(at, dents, boxes)[1]
    for _ in range(ticks):
        speed += .5 * tick * pull
        at = at + tick * speed
        out = (at < 0) | (at > far)
        at, speed = np.clip(at, 0, far), np.where(out, 0, speed)
        pull = strength * depth_and_slope(at, dents, boxes)[1]
        speed += .5 * tick * pull
        path.append(at.copy())
    return at, np.stack(path, axis=2)


def sevens(goals: np.ndarray, boxes: np.ndarray) -> np.ndarray:
    """(sets, numbers) marks: the seven boxes given to seven goals, by the study's own rules (av_rules), ties and all."""
    cols = int(boxes[:, 0].max()) + 1
    place = np.floor(goals + .5).astype(int)
    given = place[:, :, 1] * cols + place[:, :, 0]
    given[given >= len(boxes)] = -1                  # a box without a number
    in_line = np.sort(given, axis=1)
    settle = (given < 0).any(axis=1) | (in_line[:, 1:] == in_line[:, :-1]).any(axis=1)
    distance = np.sqrt(((goals[settle][:, :, None] - boxes[None, None]) ** 2).sum(axis=3))
    given[settle] = av_rules._settle(distance, given[settle])
    marks = np.zeros((len(goals), len(boxes)), dtype=bool)
    np.put_along_axis(marks, given, True, axis=1)
    return marks


def said(what: str, marks, flat, last, before) -> None:
    """One line: how alike to LAST and to the flat forecast; and what the numbers changed from the flat one are."""
    new = marks & ~flat
    share = (new & last).sum() / max(new.sum(), 1)
    print(f'  {what:<44}{(marks & last).sum(axis=1).mean():5.2f}{(marks & flat).sum(axis=1).mean():7.2f}'
          f'{100 * (new.any(axis=1)).mean():7.0f}%{100 * share:8.0f}%{100 * (new & before).sum() / max(new.sum(), 1):8.0f}%')


def carried_on(mains: np.ndarray, rows: int, cols: int, numbers: int) -> list:
    """For each three draws A, B, C where 3 or more touching numbers of A land whole on B: (distinct numbers one step on, hits in C)."""
    grid = np.zeros((len(mains), rows * cols), dtype=bool)
    np.put_along_axis(grid, mains, True, axis=1)
    found, grid = [], grid.reshape(-1, rows, cols)
    for one, two, three in zip(grid, grid[1:], grid[2:], strict=False):
        to = set()
        for down, across in STEPS:
            landed = np.zeros_like(two)
            here = {(row + down, col + across) for row, col in np.argwhere(one)}
            for row, col in here:
                if 0 <= row < rows and 0 <= col < cols and two[row, col]:
                    landed[row, col] = True
            if landed.sum() >= 3:
                blobs, many = label(landed, structure=np.ones((3, 3)))
                for blob in range(1, many + 1):
                    cells = np.argwhere(blobs == blob)
                    if len(cells) >= 3:
                        to |= {(row + down, col + across) for row, col in cells}
        numbers_to = [(row, col) for row, col in to if 0 <= row < rows and 0 <= col < cols and row * cols + col < numbers]
        if to:
            found.append((len(numbers_to), sum(three[cell] for cell in numbers_to)))
    return found


def trial(name: str, histories: int) -> None:
    """Everything, for one game."""
    game, (rows, cols) = av_games.GAMES[name], BOARDS[name]
    boxes = np.stack([np.arange(game.numbers) % cols, np.arange(game.numbers) // cols], axis=1).astype(float)
    far, origins = np.array([cols - 1., rows - 1.]), np.arange(av_games.FIRST_TARGET_PLACE - 1, game.draws - 1)
    layout, held, carried = av_rules.Layout(rows, cols, game.numbers), [], []
    for number in range(1, histories + 1):
        history = av_rules.History(av_invented.history(game, number)[0], game.numbers)
        found = av_rules.forecasts(history, av_rules.Setting(layout, 'DIST', ARROWS, 'STOPS'), origins, with_worst=False)
        held.append((history.mains[origins], np.stack([found.across, found.down], axis=2) / ARROWS, found.given,
                     surface(history.mains, game.numbers, origins), history.mains[origins - 1]))
        carried.append(carried_on(history.mains, rows, cols, game.numbers))
    now, arrow, given, dents, then = (np.concatenate(part) for part in zip(*held, strict=True))
    flat, last, before = np.zeros((3, len(now), game.numbers), dtype=bool)
    for marks, which in ((flat, given), (last, now), (before, then)):
        np.put_along_axis(marks, which, True, axis=1)
    start = boxes[now]
    print(f'\n=== {name} {rows}x{cols}: {histories} fair invented histories, {len(now)} forecasts')
    print('A. THE SAME STEP ONCE MORE, for blobs of 3 or more that moved whole')
    many, m, hits = np.mean([(len(one), sum(a for a, _ in one), sum(b for _, b in one)) for one in carried], axis=0)
    p = 7 / game.numbers
    unit = np.mean([sum(a * p * (1 - p) * (game.numbers - a) / (game.numbers - 1) for a, _ in one) for one in carried]) ** .5
    print(f'  a history has {many:.1f} chances and {m:.1f} numbers forecast in all; hits {hits:.1f}, '
          f'by luck {m * p:.1f}, one unit {unit:.1f}')
    print(f'  to be likely (4 in 5) to pass a mark of .0125, blobs must carry on well enough to hit about {m * p + 3.08 * unit:.0f}')
    print('B. AND C. THE SURFACE. In the seven: like LAST, like the flat; how often it changes the flat; of the numbers put in, '
          'how many\n   were in the last draw, and in the draw before it')
    said('LAST itself', last, flat, last, before)
    said('the flat arrow itself', flat, flat, last, before)
    goal = np.clip(start + arrow, 0, far)
    slope = depth_and_slope(goal, dents, boxes)[1]
    push = slope / (1 + np.sqrt((slope ** 2).sum(axis=2, keepdims=True)))
    print(f'  (a push at the goal is {np.sqrt((push ** 2).sum(axis=2)).mean():.2f} of a box on average)')
    said('one push at the goal (turn 7)', sevens(np.clip(start + arrow + push, 0, far), boxes), flat, last, before)
    older = (dents - last) / FADE
    slope = depth_and_slope(goal, older, boxes)[1]
    push = slope / (1 + np.sqrt((slope ** 2).sum(axis=2, keepdims=True)))
    said('   the same, the last draw\'s dents left out', sevens(np.clip(start + arrow + push, 0, far), boxes), flat, last, before)
    assert (sevens(goal, boxes) == flat).all(), 'no push must give the flat forecast back exactly'
    print('  (checked: with no push, and with balls on a flat sheet, every seven is the flat forecast\'s)')
    for strength in (0, 1, 4, 16, 64, -4):
        end, path = roll(start, arrow, dents, boxes, far, strength, 64)
        marks = sevens(end, boxes)
        said(f'balls from the last draw, strength {strength}', marks, flat, last, before)
        assert strength or (marks == flat).all()
        if strength:
            finer = sevens(roll(start, arrow, dents, boxes, far, strength, 128)[0], boxes)
            nudged = sevens(roll(start, arrow + .05, dents, boxes, far, strength, 64)[0], boxes)
            passed = np.round(path).astype(int)
            cells = [len(set(map(tuple, one.reshape(-1, 2)))) for one in passed[::7]]
            print(f'      boxes passed over {np.mean(cells):.1f}; the seven changed by halving the tick '
                  f'{100 * (finer != marks).any(axis=1).mean():.0f}%, by a twentieth of a box of speed '
                  f'{100 * (nudged != marks).any(axis=1).mean():.0f}%')
    for strength in (4, 16):
        said(f'balls from the last draw, at rest, strength {strength}',
             sevens(roll(start, np.zeros_like(start), dents, boxes, far, strength, 64)[0], boxes), flat, last, before)
    everywhere = np.repeat(boxes[None], len(now), axis=0)
    depth = depth_and_slope(everywhere, dents, boxes)[0]
    deepest = depth >= np.sort(depth, axis=1)[:, -7][:, None]
    said('the seven deepest boxes (a heat map)', deepest, flat, last, before)
    for strength in (4, 16):
        end, _ = roll(everywhere, np.zeros_like(everywhere), dents, boxes, far, strength, 64)
        crowd = np.exp(-2 * ((end[:, :, None] - boxes[None, None]) ** 2).sum(axis=3)).sum(axis=1)
        most = crowd >= np.sort(crowd, axis=1)[:, -7][:, None]
        said(f'a ball at rest in every box, strength {strength}', most, flat, last, before)
        print(f'      of its seven, {(most & deepest).sum(axis=1).mean():.2f} are among the seven deepest')


def lines() -> None:
    """What a straight line fitted to the last places, read one draw on, is made of: the weight of each place, and of each arrow."""
    print('D. A LINE FITTED TO THE LAST PLACES, READ ONE DRAW ON (oldest first). It is a sum of the places by these weights:')
    for places in (3, 4, 5, 6):
        weights = np.array([np.polyval(np.polyfit(np.arange(places), one, 1), places) for one in np.eye(places)])
        arrows = np.cumsum(-weights[:-1])                 # the goal less the present place, as a sum of arrows
        print(f'  {places} places: {np.round(weights, 3) + 0.}; from where it is now, the arrows by {np.round(arrows, 3) + 0.}')


if __name__ == '__main__':
    print('FAIR INVENTED DRAWS ONLY. A trial of how these ideas behave; it says nothing of the real draws.')
    lines()
    for each in BOARDS:
        trial(each, int(sys.argv[1]))
