"""The owner's image-diffusion idea, iteration 2 (26 December 2026, 23:06): sub-pixels with PERCENT_FILL.

As subpixels.py, with his two changes: the black falls in a straight line from 100 per cent at the centre to
PERCENT_FILL (default 50) at the circle's edge; and partly contained sub-pixels are INCLUDED (his present lean).
It counts the sub-pixels each circle takes, in its own box and beyond it, and says where two occupied
neighbours' circles and sub-pixels meet. No draw is read. Run: python3 -I -B subpixels_iteration_2.py
"""
from math import hypot, sqrt

def taken(radius, reach=10):
    """Sub-pixels (1 x 1, by their lower corner) wholly or partly inside a circle centred on a box's centre (0, 0)."""
    whole, part = set(), set()
    for i in range(-reach, reach):
        for j in range(-reach, reach):
            far = hypot(max(abs(i), abs(i + 1)), max(abs(j), abs(j + 1)))
            near = hypot(0 if i < 0 < i + 1 else min(abs(i), abs(i + 1)), 0 if j < 0 < j + 1 else min(abs(j), abs(j + 1)))
            if far <= radius + 1e-9:
                whole.add((i, j))
            elif near < radius - 1e-9:
                part.add((i, j))
    return whole, part

def own(cells):
    return {c for c in cells if -5 <= c[0] < 5 and -5 <= c[1] < 5}

for name, radius in (("(a) inner circle", 5.0), ("(b) outer circle", 5 * sqrt(2))):
    whole, part = taken(radius)
    both = whole | part
    print(f"{name}: radius {radius:.3f}")
    print(f"  sub-pixels taken with partly contained ones INCLUDED: {len(both)} ({len(whole)} wholly, {len(part)} partly)")
    print(f"  of them in its own box: {len(own(both))}; beyond its own box: {len(both) - len(own(both))}")
    side = {(i + 10, j) for i, j in both}
    diagonal = {(i + 10, j + 10) for i, j in both}
    def touch(a, b):
        return any((i + di, j + dj) in b for i, j in a for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)))
    print(f"  a neighbour across a SIDE: circles {'overlap' if radius > 5 else 'touch at one point'}; "
          f"sub-pixels shared {len(both & side)}; edge to edge: {touch(both, side)}")
    print(f"  a neighbour across a CORNER: circles {'touch at one point' if radius > 5 else 'are %.2f apart' % (10 * sqrt(2) - 2 * radius)}; "
          f"sub-pixels shared {len(both & diagonal)}; edge to edge: {touch(both, diagonal)}")
for fill in (50, 75, 0):
    print(f"PERCENT_FILL {fill}: black at the centre 100%, half way out {100 - (100 - fill) / 2:.0f}%, at the edge {fill}%")
