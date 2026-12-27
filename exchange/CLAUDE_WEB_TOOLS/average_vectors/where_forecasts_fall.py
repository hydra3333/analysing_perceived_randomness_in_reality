"""Where do the forecasts fall? (the owner's thought of 27 December 2026, relayed 18:41: do averaged vectors steer away from
the edges?) INVENTED fair draws only, 200 histories of each game. A figure is the share of forecasts in a kind of box
divided by that kind's share of the boxes: 1.00 is even. Run: python3 -I -B where_forecasts_fall.py <the built program>

Kinds, by the rectangle: a side counts only where the matrix is more than one box long that way. corner: at an end both
ways; edge: at an end one way; inside: neither. The boxes beside the empty ones are not a side.
Sides crossed: how often a goal lies past a side, in 100 forecasts; one that lies past two counts twice."""
import math
import subprocess
import sys

import numpy as np

WAYS = ('least distance', 'least squares', 'drawn order', 'greatest distance', 'all together')
STAGES = ('occupied', 'wanted', 'given', 'given and drawn')
HISTORIES = 200
for name, numbers, draws, shown in (('Powerball', 35, 454, ((7, 5), (6, 6), (3, 12))), ('Oz Lotto', 47, 241, ((7, 7), (6, 8), (4, 12)))):
    text = subprocess.run([sys.argv[1], str(numbers), str(draws), str(HISTORIES), '77', '0', '0', 'SPACE'], capture_output=True, text=True, check=True).stdout
    shapes = [(r, math.ceil(numbers / r)) for r in range(1, numbers) if math.ceil(numbers / math.ceil(numbers / r)) == r]
    count = np.zeros((len(shapes) * 50, 4, numbers + 1))
    off = np.zeros((len(shapes) * 50, 4))
    for line in text.splitlines():
        w = line.split()
        if w[0] == 'SPACE':
            count[int(w[1]), int(w[2]), int(w[3])] = int(w[4])
        else:
            off[int(w[1])] = [int(v) for v in w[2:]]
    forecasts = HISTORIES * (draws - 6) * 7
    print(f'== {name}: {HISTORIES} fair histories')
    for rows, cols in shown:
        place = shapes.index((rows, cols))
        kind = np.array([(cols > 1 and n % cols in (0, cols - 1)) + (rows > 1 and n // cols in (0, rows - 1)) for n in range(numbers)])
        share = [np.mean(kind == k) for k in range(3)]
        print(f'-- {rows}x{cols}: {(kind == 0).sum()} inside, {(kind == 1).sum()} edge, {(kind == 2).sum()} corner'
              + (f', {rows * cols - numbers} empty' if rows * cols > numbers else ''))
        print(f'   {"way":18s}{"x":>2s} | sides crossed |{"comes back: wanted in/ed/co":>30s}{"given in/ed/co":>20s} |{"stops: wanted in/ed/co":>26s}{"given in/ed/co":>20s}')
        for way in range(5):
            for x in (1, 2, 5):
                line = f'   {WAYS[way]:18s}{x:2d} |'
                for edge in (0, 1):
                    m = ((place * 5 + way) * 5 + x - 1) * 2 + edge
                    if not edge:
                        line += f'{100 * off[m].sum() / forecasts:9.1f}     |'
                    for stage, width in ((1, 30 - 4 * edge), (2, 20)):
                        figures = [count[m, stage, 1:][kind == k].sum() / forecasts / share[k] for k in range(3)]
                        line += ' '.join(f'{f:.2f}' for f in figures).rjust(width)
                    line += ' |' if not edge else ''
                print(line)
        m = ((place * 5) * 5 + 1) * 2
        print('   hits a forecast, by where it was given (least distance, x = 2, comes back; even is '
              f'{7 / numbers:.3f}): ' + ', '.join(f'{w} {count[m, 3, 1:][kind == k].sum() / count[m, 2, 1:][kind == k].sum():.3f}'
                                                    for k, w in enumerate(('inside', 'edge', 'corner'))))
