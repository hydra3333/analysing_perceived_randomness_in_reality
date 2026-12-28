"""In FAIR draws, how often does a BLOB, numbers that touch each other in the matrix (diagonals too), move as one block onto the next draw?
The blob may be a touching PART of what lies together: the rest of it need not move.
And if the block is then taken to move on by the same step again, how many of its numbers does the draw after hold? INVENTED DRAWS ONLY.

Any slide counts, across and down, but none at all; what leaves the matrix is lost. Corrected on 29 December 2026 (the reviewer's turn 4):
a number carried on to one of Oz Lotto's two boxes without a number had counted as a miss. Run: python3 -B <this file>"""
import numpy as np
from scipy.ndimage import label

TRIPLES, dice = 40_000, np.random.default_rng(20261228)
TOUCH = np.zeros((3, 3, 3), dtype=int)
TOUCH[1] = 1                                    # neighbours within a draw, never from one draw to another


def draws(numbers: int, rows: int, cols: int) -> np.ndarray:
    """TRIPLES fair draws, each a matrix of False and True."""
    flat = np.zeros((TRIPLES, rows * cols), dtype=bool)
    np.put_along_axis(flat, np.argpartition(dice.random((TRIPLES, numbers)), 7, axis=1)[:, :7], True, axis=1)
    return flat.reshape(TRIPLES, rows, cols)


def slid(matrix: np.ndarray, down: int, across: int) -> np.ndarray:
    """Every matrix moved by one step; what leaves it is lost."""
    rows, cols = matrix.shape[1:]
    moved = np.zeros_like(matrix)
    moved[:, max(0, down):rows + min(0, down), max(0, across):cols + min(0, across)] = \
        matrix[:, max(0, -down):rows - max(0, down), max(0, -across):cols - max(0, across)]
    return moved


for name, numbers, rows, cols in (('POWERBALL', 35, 7, 5), ('OZLOTTO', 47, 7, 7)):
    one, two, three = (draws(numbers, rows, cols) for _ in range(3))
    real = (np.arange(rows * cols) < numbers).reshape(rows, cols)           # Oz Lotto's 7x7 has two boxes with no number
    most, told = np.zeros(TRIPLES, dtype=int), np.zeros_like(one)
    again = stays = lost = whole = full = 0
    for down in range(1 - rows, rows):
        for across in range(1 - cols, cols):
            if (down, across) == (0, 0):
                continue
            blobs, _ = label(slid(one, down, across) & two, structure=TOUCH)
            sizes = np.bincount(blobs.ravel())
            sizes[0] = 0
            size = sizes[blobs]
            most = np.maximum(most, size.max(axis=(1, 2)))
            carried = slid(size >= 3, down, across)
            lost, carried = lost + (carried & ~real).sum(), carried & real
            again, stays, told = again + (carried & three).sum(), stays + carried.sum(), told | carried
            for blob in np.flatnonzero(sizes >= 3):             # few: the whole blob, every box of it a number
                at = np.argwhere(blobs == blob) + (0, down, across)
                if (at[:, 1:] >= 0).all() and (at[:, 1] < rows).all() and (at[:, 2] < cols).all() and real[at[:, 1], at[:, 2]].all():
                    whole, full = whole + 1, full + three[at[:, 0], at[:, 1], at[:, 2]].all()
    print(f'{name}, matrix {rows}x{cols}, {TRIPLES:,} fair pairs: a touching part of one draw is laid whole on the next by some step: '
          + ', '.join(f'{many} or more numbers in {np.mean(most >= many):.1%}' for many in (2, 3, 4, 5)))
    seen, some = most >= 3, told.any(axis=(1, 2))
    said, right = told.sum(axis=(1, 2)), (told & three).sum(axis=(1, 2))
    rate = right[some].sum() / said[some].sum()
    print(f'  carried on by the same step, each number told once a draw: a forecast after {some.sum() / seen.sum():.0%} of the sightings, '
          f'of {said[some].mean():.1f} numbers on average; {rate:.1%} of them come, give or take '
          f'{(rate * (1 - rate) / said[some].sum()) ** .5:.1%}; any number has {7 / numbers:.1%}')
    print(f'  counted once for every step, as at first: {again / stays:.1%} (with the {lost} that fell on boxes without a number among the '
          f'misses: {again / (stays + lost):.1%}); the whole blob again, where it could: {full} of {whole}')
