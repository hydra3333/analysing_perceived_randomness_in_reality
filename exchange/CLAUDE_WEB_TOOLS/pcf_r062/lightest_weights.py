"""R-062 (PCF): his weighting on the REAL draws, counts only (his question of 1 January 2027, 23:54). SUGGESTIVE; no forecast is made.

Weight = times drawn / times expected, over every draw before the target (baseline, WGT-1). A number never drawn has a weight of nought, so
no circle. Told for the marked 200 targets: how often that happens, and how light and how heavy the weights get. No drawn number is printed.
Reads the results files last kept in Git, at the tag before_tidy_20261201, which end some draws before the last of the 200; a number once
drawn stays drawn, so none can be never drawn after that either. Run from the repository's top folder:   python3 -B lightest_weights.py"""
import csv
import io
import subprocess

FIRST = {'POWERBALL': (1144, 1398, 1597), 'OZLOTTO': (1474, 1515, 1714)}
MAIN = [f'Drawn_{place}' for place in range(1, 8)]
BARRELS = {'POWERBALL': (('main numbers', 35, MAIN), ('the Powerball', 20, ['Powerball'])), 'OZLOTTO': (('main numbers', 47, MAIN),)}

for game, (first, start, end) in FIRST.items():
    text = subprocess.run(['git', 'show', f'before_tidy_20261201:source_data/{game}_results_master.csv'], capture_output=True, check=True)
    draws = {int(row['Draw_Number']): row for row in csv.DictReader(io.StringIO(text.stdout.decode('utf-8-sig')))}
    last = max(draws)
    assert all(draw in draws for draw in range(first, last + 1))
    for name, size, columns in BARRELS[game]:
        never, told = [], {}
        for target in range(first + 1, min(end, last + 1) + 1):
            times = [0] * (size + 1)
            for draw in range(first, target):
                for column in columns:
                    times[int(draws[draw][column])] += 1
            expected = len(columns) * (target - first) / size
            if 0 in times[1:]:
                never.append((target, times[1:].count(0)))
            if target in (start, min(end, last + 1)):
                told[target] = (min(times[1:]) / expected, max(times[1:]) / expected, min(times[1:]), expected)
        inside = [one for one in never if one[0] >= start]
        print(f'{game}, {name}: targets {start} to {min(end, last + 1)} looked at; in {len(inside)} of them is some number still '
              f'never drawn. The last target with one: {never[-1][0] if never else "none"}')
        for target, (least, most, fewest, expected) in told.items():
            print(f'  before draw {target}: weights from {least:.2f} to {most:.2f}; the least drawn number came {fewest} times, '
                  f'{expected:.1f} expected')
