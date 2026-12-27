"""Average vectors (the owner's wording of 27 December 2026, 14:53): three draws, two arrows, their average. How often
does the forecast place fall exactly between two boxes, so that a rule must choose? INVENTED fair draws only. Pairing:
least total distance, repeats standing still. Run: python3 -I -B two_arrows_between_boxes.py   (numpy, scipy)"""
import numpy as np
from scipy.optimize import linear_sum_assignment

rng = np.random.default_rng(1)
for name, cols, numbers in (('Powerball 7x5', 5, 35), ('Oz Lotto 7x7', 7, 47)):
    row, col = np.divmod(np.arange(numbers), cols)
    spot = np.stack([col, row], 1)

    def companions(a, b):
        far = np.hypot(*(spot[a][:, None] - spot[b]).transpose(2, 0, 1))
        return linear_sum_assignment(np.where(a[:, None] == b, -1e5, far))[1]

    between = seen = 0
    for _ in range(4000):
        one, two, three = (np.sort(rng.choice(numbers, 7, replace=False)) for _ in range(3))
        first, second = companions(one, two), companions(two, three)
        for i in range(7):
            seen += 1
            between += bool(((spot[three[second[first[i]]]] - spot[one[i]]) % 2).any())
    print(f'{name}: {100 * between / seen:.0f} in 100 averages of two arrows end exactly between boxes')
