"""R-061, on INVENTED DRAWS ONLY: could one count of low or high ground see anything, if there were something to see?

THE COUNT. The sheet of turn 7 (a dent halves in three draws; exp(-d^2 / 2); divided by the same kernels). Before each draw, every
number has a depth. The seven drawn are laid against all: their depths less the mean of all, added over the draws, over the root of its
variance for seven taken blind. Above 0: low ground (draws come near recent ones). Below: high ground. WHOLE counts a number's own dent
too (how lately it came itself); NEIGHBOURS leaves its own dent out, so that only its place on the board can speak.
PLANTED WORLDS: each of the seven, with chance q, moves to a box that touches (or, AVOIDS, never lands on or beside any of the last
seven with chance q); otherwise it is drawn afresh.   python3 -B could_one_count_see_it.py"""
import numpy as np

GAMES = {'Powerball 7x5': (7, 5, 35, 453), 'Oz Lotto 7x7': (7, 7, 47, 240)}
FADE, FIRST, MANY, MARK = 2 ** (-1 / 3), 6, 400, 2.24      # the mark: .025 a game, either way


def near_table(rows: int, cols: int, numbers: int) -> tuple:
    """(distances squared, whether two boxes touch), number by number."""
    at = np.array([divmod(one, cols) for one in range(numbers)])
    gap = np.abs(at[:, None] - at[None])
    return (gap ** 2).sum(axis=2), gap.max(axis=2) == 1


def world(rng, numbers: int, draws: int, touch, moves: float, avoids: float) -> np.ndarray:
    """(draws, numbers) marks."""
    marks = np.zeros((draws, numbers), dtype=bool)
    marks[0, rng.choice(numbers, 7, replace=False)] = True
    for draw in range(1, draws):
        last, now = np.flatnonzero(marks[draw - 1]), marks[draw]
        close = marks[draw - 1] | touch[last].any(axis=0)
        for one in last:
            free = np.flatnonzero(touch[one] & ~now) if rng.random() < moves else np.flatnonzero(~now & ~close) \
                if rng.random() < avoids else np.flatnonzero(~now)
            now[rng.choice(free if len(free) else np.flatnonzero(~now))] = True
    return marks


def counts(marks: np.ndarray, square: np.ndarray, fade: float = FADE) -> tuple:
    """(WHOLE, NEIGHBOURS): each a score with a spread of about 1 in fair draws."""
    numbers, kernel = marks.shape[1], np.exp(-.5 * square)
    others, dents, sums = kernel - np.eye(numbers), np.zeros(numbers), np.zeros((2, 2))
    for draw in range(len(marks)):
        if draw >= FIRST:
            for which, k in enumerate((kernel, others)):
                depth = k @ dents / k.sum(axis=1)
                sums[which] += (depth[marks[draw]].sum() - 7 * depth.mean(), 7 * (1 - 7 / numbers) * depth.var(ddof=1))
        dents = dents * fade + marks[draw]
    return tuple(sums[:, 0] / np.sqrt(sums[:, 1]))


for name, (rows, cols, numbers, draws) in GAMES.items():
    square, touch = near_table(rows, cols, numbers)
    print(f'{name}, {draws} draws, {MANY} invented histories a line. How often the count passes its mark of .025, either way')
    print('  world                          WHOLE: mean, spread, passes      NEIGHBOURS: mean, spread, passes')
    for what, moves, avoids in (('fair', 0, 0), ('moves to a touching box, 1 in 20', .05, 0), ('... 1 in 10', .1, 0),
                                ('... 1 in 5', .2, 0), ('avoids the last ones, 1 in 10', 0, .1), ('... 1 in 5', 0, .2)):
        rng = np.random.default_rng(20261229)
        found = np.array([counts(world(rng, numbers, draws, touch, moves, avoids), square) for _ in range(MANY)])
        print(f'  {what:<34}' + '      '.join(f'{one.mean():+6.2f} {one.std():5.2f} {100 * (np.abs(one) > MARK).mean():5.0f}%      '
                                              for one in found.T))
rows, cols, numbers, draws = GAMES['Powerball 7x5']
square, touch = near_table(rows, cols, numbers)
print('Powerball, 1 in 10 moves to a touching box: the mean count (WHOLE, NEIGHBOURS) by how fast a dent fades, 200 histories a line')
for half in (1, 3, 10):
    rng = np.random.default_rng(1)
    found = np.array([counts(world(rng, numbers, draws, touch, .1, 0), square, 2 ** (-1 / half)) for _ in range(200)])
    print(f'  halves in {half:2} draws: {found[:, 0].mean():+.2f} {found[:, 1].mean():+.2f}')
