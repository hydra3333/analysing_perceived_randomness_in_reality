"""SubConcept B2, the tight blob, as Claude defines it for the owner to accept or change (27 December 2026).

Roll a disc of radius r round the OUTSIDE of a group's circles (radius R). The blob is all the disc can never cover.
Its outline lies ON the outer circles, with a concave arc of radius r wherever the disc bridges two of them. It never
enters a circle; a circle the disc cannot reach has no part of the outline. (Morphology calls it a closing.)
Lengths are shares of p, the box's width. No draw is read. Run: python3 -I -B tight_blob.py
"""
from math import hypot, sqrt

def cover(x, y, centres, big):
    """Distance from (x, y) to the nearest place the disc's centre can stand (every circle's centre >= big away)."""
    free = lambda a, b: all(hypot(a - c, b - d) >= big - 1e-9 for c, d in centres)
    if free(x, y):
        return 0.0
    spots = []
    for i, (c, d) in enumerate(centres):
        h = hypot(x - c, y - d)
        if h > 1e-9:
            spots.append((c + (x - c) * big / h, d + (y - d) * big / h))
        for e, f in centres[:i]:
            g = hypot(e - c, f - d)
            if g < 2 * big:
                k = sqrt(big * big - g * g / 4)
                for s in (1, -1):
                    spots.append(((c + e) / 2 - s * k * (f - d) / g, (d + f) / 2 + s * k * (e - c) / g))
    return min((hypot(x - a, y - b) for a, b in spots if free(a, b)), default=1e9)

def regions(cells):
    left, found = set(cells), []
    while left:
        start = left.pop(); stack, seen, edge = [start], 1, start == (0, 0)
        while stack:
            x, y = stack.pop()
            for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if q in left:
                    left.remove(q); stack.append(q); seen += 1; edge |= q == (0, 0)
        found.append((seen, edge))
    return found

PATTERNS = (('ring of 4 about box 13', (8, 12, 14, 18)), ('corner pair', (27, 33)), ('side pair', (13, 14)),
            ('L of three', (9, 13, 14)), ('block of 9: box 13 is inner', (7, 8, 9, 12, 13, 14, 17, 18, 19)))
for name, share in (('(a) inner', 0.5), ('(b) outer', sqrt(2) / 2)):
    print(f'{name}: circles R = {share:.3f} p. One blob across a corner needs r > {max(0, (0.5 - share ** 2) / (2 * share)):.3f} p; '
          f'the hole of a ring of 4 needs r < {1 - share:.3f} p')
for p in (10, 20):
    step = 2.0 if p == 10 else 1.0
    for name, share, r in (('(a).B2', 0.5, 0.4), ('(b).B2', sqrt(2) / 2, 0.2)):
        for what, boxes in PATTERNS:
            centres = [(((n - 1) % 5 + .5) * p, ((n - 1) // 5 + .5) * p) for n in boxes]
            R, inside, outside, bad = share * p, set(), set(), 0
            for i in range(int(7 * p * step)):
                for j in range(int(9 * p * step)):
                    x, y = (i + .5) / step - p, (j + .5) / step - p
                    out = cover(x, y, centres, R + r * p) < r * p - 1e-9
                    bad += out and any(hypot(x - c, y - d) < R - 1e-6 for c, d in centres)
                    (outside if out else inside).add((i, j))
            holes = [round(size / step ** 2 / p ** 2, 2) for size, edge in regions(outside) if not edge]
            print(f'p {p} {name} r {r} p: {what}: blobs {len(regions(inside))}, holes {len(holes)} (areas in boxes {holes}), points inside a circle but outside the blob {bad}')
