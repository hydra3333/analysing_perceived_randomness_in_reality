"""Reads worst_trial's lines (pb.txt, oz.txt): what 200 fair histories give for LOWEST and for WORST."""
import statistics as st
import sys

NAMES = ('LOWEST, hits', 'LOWEST, points', 'WORST by cost: lowest total', 'WORST by cost: highest total',
         'WORST by density: lowest total', 'WORST by density: highest total')
for game, name, forecasts, n in (('Powerball', sys.argv[1], 448, 35), ('Oz Lotto', sys.argv[2], 235, 47)):
    rows = [tuple(map(int, line.split())) for line in open(name)]
    print(f'{game}: {len(rows)} invented fair histories. One seven by itself: {forecasts * 49 / n:.0f} hits')
    for i, what in enumerate(NAMES):
        v = sorted(r[i] for r in rows)
        low = 'lowest' in what or 'LOWEST' in what
        # inclusive tails, the real history counted among the invented (the reviewer's correction of 27 December): a value
        # luck reaches in more than 1 history in 20 is no mark, however low it is
        rare = [x for x in set(v) if (1 + sum((y <= x) if low else (y >= x) for y in v)) / (1 + len(v)) <= .05]
        mark = f'{"at or below" if low else "at or above"} {max(rare) if low else min(rare)}' if rare else 'no attainable cutoff'
        print(f'  {what:33s} usual {st.median(v):5.0f}; 1 in 20: {mark}'
              + (f'; nought in {100 * sum(x == 0 for x in v) / len(v):.0f} of 100 histories' if 'points' in what else ''))
