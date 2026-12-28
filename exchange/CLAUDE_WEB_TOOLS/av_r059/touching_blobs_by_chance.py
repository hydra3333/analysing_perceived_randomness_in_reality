"""In FAIR draws, how often does a BLOB, numbers that touch each other in the matrix (diagonals too), move as one block onto the next draw?
And if the block is then taken to move on by the same step again, how many of its numbers does the draw after hold? INVENTED DRAWS ONLY.

Any slide counts, across and down, but none at all; what leaves the matrix is lost. Run: python3 -B <this file>"""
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
    largest, again, stays = np.zeros(TRIPLES, dtype=int), 0, 0
    for down in range(1 - rows, rows):
        for across in range(1 - cols, cols):
            if (down, across) == (0, 0):
                continue
            blobs, _ = label(slid(one, down, across) & two, structure=TOUCH)
            sizes = np.bincount(blobs.ravel())
            sizes[0] = 0
            size = sizes[blobs]
            largest = np.maximum(largest, size.max(axis=(1, 2)))
            carried = slid(size >= 3, down, across)
            again, stays = again + (carried & three).sum(), stays + carried.sum()
    print(f'{name}, matrix {rows}x{cols}, {TRIPLES:,} fair pairs: a touching blob moves as one block onto the next draw: ' + ', '.join(
        f'{many} or more numbers in {np.mean(largest >= many):.1%}' for many in (2, 3, 4, 5)))
    print(f'  every such block of 3 or more moved on by the same step: {again / stays:.1%} of its numbers are in the draw after; '
          f'any number has {7 / numbers:.1%}')
