"""Claude's own check of the reviewer's claims of 27 December 2026 (its paper, commit 1bcd3d57), written apart from its
script. No real draw is read. Run: python3 -I -B check_the_review.py"""
from itertools import combinations, product
from math import comb, exp, hypot, sqrt
R = sqrt(.5)

def movie_count(cx, cy, tol):
    """Sub-pixels (p = 10) of a circle standing at box centre (cx, cy), by the movie's own expression."""
    n = 0
    for b in range(-10, 100):
        for a in range(-10, 100):
            nx = max(abs((a + .5) / 10 - cx) - .5 / 10, 0); ny = max(abs((b + .5) / 10 - cy) - .5 / 10, 0)
            n += nx * nx + ny * ny < .7071067811865476 ** 2 - tol
    return n
for tol in (0, 1e-9):
    print(f'1. sub-pixels of a standing outer circle, tolerance {tol}: {sorted({movie_count(c + .5, r + .5, tol) for r in range(7) for c in range(5)})} (meant: 180)')

A, B, C = [tuple(int(i // 7 == k) for i in range(35)) for k in range(3)]
def average(history, successor):
    past, now = history[:-1], history[-1]
    w = [exp(-sum((p - q) ** 2 for p, q in zip(x, now)) / 2) for x in past]
    seen = [history[i + 1] if successor else x for i, x in enumerate(past)]
    return sum(v for v, x in zip(w, seen) if x == B) / sum(w)
for name, h in (('A B C A', (A, B, C, A)), ('A C B A', (A, C, B, A))):
    print(f'2. {name}: weight on B, averaging the frames themselves {average(h, False):.6f}, averaging what followed {average(h, True):.6f}')

def groups(s, cols=7):
    left, sizes = set(s), []
    while left:
        stack, n = [left.pop()], 0
        while stack:
            r, c = divmod(stack.pop() - 1, cols); n += 1
            for q in [q for q in left if abs((q - 1) // cols - r) <= 1 and abs((q - 1) % cols - c) <= 1]:
                left.remove(q); stack.append(q)
        sizes.append(n)
    return len(sizes), max(sizes)
halves = {0: [], 1: []}
for bits in product((0, 1), repeat=3):
    halves[sum(bits) % 2].append((20, 29, 31, 33) + tuple(p[b] for p, b in zip(((4, 1), (6, 2), (18, 8)), bits)))
def tally(sets, k): return sorted(c for s in sets for c in combinations(sorted(s), k))
print('3. same singles', tally(halves[0], 1) == tally(halves[1], 1), 'same pairs', tally(halves[0], 2) == tally(halves[1], 2),
      *(f'; {n}: mean groups {sum(groups(s)[0] for s in v) / 4}, mean largest {sum(groups(s)[1] for s in v) / 4}' for n, v in (('even', halves[0]), ('odd', halves[1]))))

for name, rows, cols, n, length in (('Powerball 7x5', 7, 5, 35, 302), ('Oz Lotto 7x7', 7, 7, 47, 160)):
    deg = [sum(1 for j in range(n) if j != i and abs(i // cols - j // cols) <= 1 and abs(i % cols - j % cols) <= 1) for i in range(n)]
    print(f'4. {name}: fair mean TOUCH a transition {49 * (n + sum(deg)) / n ** 2:.3f}; expected cases in {length} transitions, by occupied neighbours 0 to 6:')
    for s in (0, 1):
        row = [length * sum(comb(d, h) * comb(n - 1 - d, 7 - s - h) for d in deg if 7 - s - h >= 0) / comb(n, 7) for h in range(7)]
        print('    ', 'occupied' if s else 'empty   ', ' '.join(f'{v:.2f}' for v in row))
