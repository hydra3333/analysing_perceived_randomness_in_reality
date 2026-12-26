"""Holes kept (the owner, 26 December 2026, 23:28): check the blob line of each version. No draw is read.
For each pattern: how many separate blobs, and how many enclosed holes. Run: python3 -I -B check_holes.py"""
from math import exp, hypot, log, sqrt
STEP, PAD = 4, 8

def regions(cells):
    left, found = set(cells), []
    while left:
        stack, seen = [left.pop()], 1
        edge = False
        while stack:
            x, y = stack.pop()
            edge |= (x, y) == (0, 0)
            for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if q in left:
                    left.remove(q); stack.append(q); seen += 1
        found.append((seen, edge))
    return found

def check(boxes, radius, blend, margin=1.6):
    centres = [((n - 1) % 5 * 10 + 5, (n - 1) // 5 * 10 + 5) for n in boxes]
    inside, outside = set(), set()
    for i in range((50 + 2 * PAD) * STEP):
        for j in range((70 + 2 * PAD) * STEP):
            x, y = (i + .5) / STEP - PAD, (j + .5) / STEP - PAD
            f = -blend * log(sum(exp(-(hypot(x - a, y - b) - radius) / blend) for a, b in centres))
            (inside if f < margin else outside).add((i, j))
    holes = [round(size / STEP ** 2, 1) for size, edge in regions(outside) if not edge]
    return len(regions(inside)), holes

for name, radius, blend in (('(a) K 1.5', 5.0, 1.5), ('(b) K 1.5, as first drawn', 5 * sqrt(2), 1.5), ('(b) K 0.7, now', 5 * sqrt(2), .7)):
    for what, boxes in (('ring of 4 about box 13', (8, 12, 14, 18)), ('corner pair', (27, 33)), ('side pair', (13, 14)), ('L of three', (9, 13, 14))):
        blobs, holes = check(boxes, radius, blend)
        print(f'{name}: {what}: blobs {blobs}, holes {len(holes)}, hole areas in square units {holes}')
