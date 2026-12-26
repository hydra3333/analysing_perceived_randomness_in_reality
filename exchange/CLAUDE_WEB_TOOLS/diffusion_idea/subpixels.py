"""The owner's image-diffusion idea, stage 1 (26 December 2026): the sub-pixels of one position box.

A position box is 10 x 10 units, cut into 10 x 10 sub-pixels of 1 x 1. Two circles share the box's centre:
(a) the inner circle, radius 5 (half the box's width): it touches the box at the four mid-points of its sides;
(b) the outer circle, radius 5 * sqrt(2) (half the box's diagonal): it passes through the box's four corners.
A sub-pixel is WHOLLY inside a circle when its farthest corner is, PARTLY when only its nearest point is.
The fill is 100 per cent black at the centre, falling in a straight line to 75 per cent black at the circle's edge.
No draw is read. Run: python3 -I -B subpixels.py
"""
from math import hypot, sqrt

def count(radius):
    whole = part = 0
    for i in range(-5, 5):
        for j in range(-5, 5):
            far = hypot(max(abs(i), abs(i + 1)), max(abs(j), abs(j + 1)))
            near = hypot(0 if i < 0 < i + 1 else min(abs(i), abs(i + 1)), 0 if j < 0 < j + 1 else min(abs(j), abs(j + 1)))
            if far <= radius + 1e-9:
                whole += 1
            elif near < radius - 1e-9:
                part += 1
    return whole, part, 100 - whole - part

def shade(distance, radius):
    return 100 - 25 * distance / radius

for name, radius in (("(a) inner circle", 5.0), ("(b) outer circle", 5 * sqrt(2))):
    whole, part, out = count(radius)
    print(f"{name}: radius {radius:.3f} units ({radius / 10:.3f} of the box's width)")
    print(f"  of the box's 100 sub-pixels: {whole} wholly inside, {part} partly inside, {out} wholly outside")
    print(f"  black at the centre 100%, at the middle of a side {shade(5, radius):.1f}%, at a corner "
          + (f"{shade(5 * sqrt(2), radius):.1f}%" if radius > 7 else "outside the circle"))
print("(b) reaches beyond its own box: by %.3f units past the middle of each side, into the four neighbours." % (5 * sqrt(2) - 5))
