"""Draw the owner's image-diffusion idea, stage 1, as he described it on 26 December 2026, for him to check.

One frame of 7 rows by 5 columns (the 35 numbers of Powerball's main barrel, filled row by row), with seven
INVENTED occupied boxes (no draw is read), shown twice: (a) inner circles, (b) outer circles; and one position box
enlarged, with its 10 x 10 sub-pixels marked wholly inside, partly inside or outside the inner circle.
The fade from 100 per cent black at the centre to 75 per cent black at the edge is drawn as five flat rings.
Run: python3 -I -B draw_frame.py > frame_7x5.svg
"""
from math import hypot, sqrt

OCCUPIED = (3, 9, 13, 14, 22, 27, 35)          # invented, for the picture only
CELL, ROWS, COLS = 36, 7, 5
RINGS = ((1.0, '#404040'), (0.66, '#202020'), (0.33, '#000000'))
out = ['<svg width="100%" viewBox="0 0 680 392" role="img" xmlns="http://www.w3.org/2000/svg">',
       '<title>One 7 by 5 frame with seven occupied boxes, as inner and outer circles</title>',
       '<desc>Two copies of a frame of 35 numbered boxes in 7 rows of 5. Seven invented boxes are occupied. On the left '
       'each occupied box holds a circle that touches the middle of its sides. On the right each circle passes through '
       'the corners of its box and spills into the neighbouring boxes. A third panel enlarges one box into 100 '
       'sub-pixels and marks 60 wholly inside the inner circle, 28 partly inside and 12 outside.</desc>']

def grid(x0, y0, across, down, step):
    lines = ''.join(f'M{x0 + k * step} {y0}v{down * step}' for k in range(across + 1))
    lines += ''.join(f'M{x0} {y0 + k * step}h{across * step}' for k in range(down + 1))
    return f'<path d="{lines}" fill="none" stroke="#878787" stroke-width="0.5"/>'

def frame(x0, y0, radius, title, note):
    out.append(f'<text class="th" x="{x0}" y="44">{title}</text>')
    out.append(f'<rect x="{x0}" y="{y0}" width="{COLS * CELL}" height="{ROWS * CELL}" fill="#FFFFFF"/>')
    out.append(grid(x0, y0, COLS, ROWS, CELL))
    centre = {n: (x0 + (n - 1) % COLS * CELL + CELL // 2, y0 + (n - 1) // COLS * CELL + CELL // 2)
              for n in range(1, ROWS * COLS + 1)}
    out.append('<g text-anchor="middle">')
    for n, (cx, cy) in centre.items():
        if n not in OCCUPIED:
            out.append(f'<text class="ts" style="fill:#5E5E5E" x="{cx}" y="{cy + 4}">{n}</text>')
    out.append('</g>')
    for part, shade in RINGS:
        for n in OCCUPIED:
            out.append(f'<circle cx="{centre[n][0]}" cy="{centre[n][1]}" r="{radius * part:.1f}" fill="{shade}"/>')
    out.append('<g text-anchor="middle">')
    for n in OCCUPIED:
        out.append(f'<text class="ts" style="fill:#FFFFFF" x="{centre[n][0]}" y="{centre[n][1] + 4}">{n}</text>')
    out.append('</g>')
    out.append(f'<text class="ts" x="{x0}" y="352">{note}</text>')

frame(50, 70, CELL / 2, '(a) Inner circles', 'Radius 5 of a 10-unit box')
frame(270, 70, CELL * sqrt(2) / 2, '(b) Outer circles', 'Radius 7.07 of a 10-unit box')

X0, Y0, S = 490, 70, 15
out.append(f'<text class="th" x="{X0}" y="44">One box, 100 sub-pixels</text>')
out.append(f'<rect x="{X0}" y="{Y0}" width="{10 * S}" height="{10 * S}" fill="#FFFFFF"/>')
for j in range(-5, 5):
    kinds = []
    for i in range(-5, 5):
        far = hypot(max(abs(i), abs(i + 1)), max(abs(j), abs(j + 1)))
        near = hypot(min(abs(i), abs(i + 1)), min(abs(j), abs(j + 1)))
        kinds.append('#444444' if far <= 5 + 1e-9 else ('#B3B3B3' if near < 5 - 1e-9 else ''))
    start = 0
    for i in range(1, 11):
        if i == 10 or kinds[i] != kinds[start]:
            if kinds[start]:
                out.append(f'<rect x="{X0 + start * S}" y="{Y0 + (j + 5) * S}" width="{(i - start) * S}" height="{S}" '
                           f'fill="{kinds[start]}"/>')
            start = i
out.append(grid(X0, Y0, 10, 10, S))
out.append(f'<circle cx="{X0 + 75}" cy="{Y0 + 75}" r="75" fill="none" stroke="#D85A30" stroke-width="1.5"/>')
for k, (fill, words) in enumerate((('#444444', 'Wholly inside: 60'), ('#B3B3B3', 'Partly inside: 28'), ('#FFFFFF', 'Outside: 12'))):
    y = 244 + k * 24
    out.append(f'<rect x="{X0}" y="{y}" width="14" height="14" fill="{fill}" stroke="#878787" stroke-width="0.5"/>')
    out.append(f'<text class="ts" x="{X0 + 22}" y="{y + 7}" dominant-baseline="central">{words}</text>')
out.append(f'<text class="ts" x="{X0}" y="352">Inner circle, radius 5</text>')
out.append('</svg>')
print('\n'.join(out))
