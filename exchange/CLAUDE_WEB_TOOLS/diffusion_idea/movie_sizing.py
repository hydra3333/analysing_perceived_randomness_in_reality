"""The image-diffusion idea: what a movie of FAIR, INVENTED draws looks like in blobs, and what a frame-order test
could see. No real draw is read. Run: python3 -I -B movie_sizing.py   (numpy and scipy; a few minutes)

1. Blobs in one frame (boxes touching across sides or corners form a group; a hole is an empty region, joined
   across sides, that does not reach the frame's edge). By box, so the same for circles (a) and (b).
2. The frame-order test. Two figures between consecutive frames: OVERLAP (boxes occupied in both) and TRANSPORT (the
   least total distance, in boxes, that moves one frame's seven onto the other's: the straight-line morph).
   Yardstick: the same frames in shuffled order. Planted world: each of the seven, with chance q, goes to a random
   free box touching its old one (sides or corners), otherwise anywhere free.
"""
import numpy as np
from scipy.optimize import linear_sum_assignment

SEED, FRAMES, SHUFFLES, WORLDS = 20261227, 60000, 199, 100
rng = np.random.default_rng(SEED)
BARRELS = (('Powerball 7x5', 7, 5, 35, 452), ('Oz Lotto 7x7', 7, 7, 47, 240))

def groups(cells, corners):
    left, out = set(cells), []
    steps = [(a, b) for a in (-1, 0, 1) for b in (-1, 0, 1) if (a or b) and (corners or not (a and b))]
    while left:
        stack = [left.pop()]; got = set(stack)
        while stack:
            r, c = stack.pop()
            for a, b in steps:
                q = (r + a, c + b)
                if q in left:
                    left.remove(q); stack.append(q); got.add(q)
        out.append(got)
    return out

def distances(rows, cols, n):
    r, c = np.divmod(np.arange(n), cols)
    return np.hypot(r[:, None] - r, c[:, None] - c)

def pair_table(draws, dist):
    k = len(draws)
    move = np.zeros((k, k)); same = np.zeros((k, k))
    for i in range(k):
        for j in range(i):
            cost = dist[np.ix_(draws[i], draws[j])]
            a, b = linear_sum_assignment(cost)
            move[i, j] = move[j, i] = cost[a, b].sum()
            same[i, j] = same[j, i] = (cost == 0).sum()
    return move, same

def order_p(table, low):
    k = len(table)
    real = table[np.arange(1, k), np.arange(k - 1)].mean()
    null = np.empty(SHUFFLES)
    for s in range(SHUFFLES):
        o = rng.permutation(k); null[s] = table[o[1:], o[:-1]].mean()
    hits = (null <= real).sum() if low else (null >= real).sum()
    return (1 + hits) / (1 + SHUFFLES)

def world(n, k, near, q):
    out = [rng.choice(n, 7, replace=False)]
    for _ in range(k - 1):
        used = []
        for x in out[-1]:
            free = [y for y in near[x] if y not in used] if rng.random() < q else []
            used.append(int(rng.choice(free)) if free else int(rng.choice([y for y in range(n) if y not in used])))
        out.append(np.array(used))
    return out

for name, rows, cols, n, length in BARRELS:
    board = [(i // cols, i % cols) for i in range(n)]
    blobs = np.zeros(8, int); big = np.zeros(8, int); hole = 0
    padded = {(r, c) for r in range(-1, rows + 1) for c in range(-1, cols + 1)}
    for _ in range(FRAMES):
        s = {board[i] for i in rng.choice(n, 7, replace=False)}
        g = groups(s, True); blobs[len(g)] += 1; big[max(map(len, g))] += 1
        hole += len(groups(padded - s, False)) > 1
    print(f'{name}: fair, {FRAMES} invented frames')
    print('  blobs in a frame, 1 to 7, per cent:', ' '.join(f'{100 * v / FRAMES:.1f}' for v in blobs[1:]), f'; mean {(blobs * np.arange(8)).sum() / FRAMES:.2f}')
    print('  boxes in the largest blob, 1 to 7, per cent:', ' '.join(f'{100 * v / FRAMES:.1f}' for v in big[1:]))
    print(f'  frames with at least one hole: {100 * hole / FRAMES:.2f} per cent, about {length * hole / FRAMES:.1f} in {length} draws')
    dist = distances(rows, cols, n)
    near = [np.flatnonzero((dist[i] > 0) & (dist[i] < 1.5)) for i in range(n)]
    for q in (0.0, 0.05, 0.1, 0.15, 0.2, 0.3):
        t = o = 0; moves = []
        for _ in range(WORLDS):
            move, same = pair_table(world(n, length, near, q), dist)
            moves.append(move[np.arange(1, length), np.arange(length - 1)].mean())
            t += order_p(move, True) <= .05; o += order_p(same, False) <= .05
        print(f'  q {q:.2f}: mean transport {np.mean(moves):.2f} boxes; caught at 1 in 20: TRANSPORT {t} of {WORLDS}, OVERLAP {o} of {WORLDS}', flush=True)
