"""In FAIR draws, how often does a draw look as if part of it had slid as one block to the next? INVENTED DRAWS ONLY.

For pairs of independent fair draws on one matrix: slide the first by every whole step across and down but none at all (what leaves
the matrix is lost) and count how many of its numbers land on numbers of the second. Kept: the best slide of each pair.
Also: how many land by one slide fixed beforehand. Run: python3 -B <this file>"""
import numpy as np

PAIRS, dice = 200_000, np.random.default_rng(20261228)
for name, numbers, rows, cols in (('POWERBALL', 35, 7, 5), ('OZLOTTO', 47, 7, 7)):
    def draws() -> np.ndarray:
        """PAIRS fair draws, each a filled matrix of 0 and 1."""
        flat = np.zeros((PAIRS, rows * cols), dtype=np.int8)
        np.put_along_axis(flat, np.argpartition(dice.random((PAIRS, numbers)), 7, axis=1)[:, :7], 1, axis=1)
        return flat.reshape(PAIRS, rows, cols)
    one, two, best, slides = draws(), draws(), np.zeros(PAIRS, dtype=int), 0
    for down in range(1 - rows, rows):
        for across in range(1 - cols, cols):
            if (down, across) != (0, 0):
                here = one[:, max(0, -down):rows - max(0, down), max(0, -across):cols - max(0, across)]
                there = two[:, max(0, down):rows - max(0, -down), max(0, across):cols - max(0, -across)]
                landed, slides = (here * there).sum(axis=(1, 2)), slides + 1
                best = np.maximum(best, landed)
                if (down, across) == (0, 1):
                    fixed = landed
    print(f'{name}, matrix {rows}x{cols}, {slides} slides, {PAIRS:,} fair pairs')
    print('  numbers that move together by the BEST slide: ' + ', '.join(f'{many} or more in {np.mean(best >= many):.1%}' for many in range(2, 7)))
    print('  by ONE slide fixed beforehand (one box right): ' + ', '.join(f'{many} or more in {np.mean(fixed >= many):.1%}' for many in range(2, 6)))
