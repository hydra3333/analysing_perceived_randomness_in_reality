# Has every number of each barrel been drawn? A read-only count for the owner's question of 18 December 2026.
# Reads the two accepted results files given on the command line (the owner's own copies; never committed) and
# prints counts only. Anything worked out here from draw values is SUGGESTIVE, not a result of the project.
# Oz Lotto's supplementary numbers are not counted (rule MRD-03).
# Run: python -I -B count_coverage.py <POWERBALL_results_master.csv> <OZLOTTO_results_master.csv>
import csv
import sys
from collections import Counter


def report(name, size, draws):
    """draws: list of (draw number, [numbers of this barrel in that draw])."""
    count, complete_at = Counter(), None
    for number, values in draws:
        count.update(values)
        if complete_at is None and len(count) == size:
            complete_at = number
    missing = [j for j in range(1, size + 1) if count[j] == 0]
    low, high = min(count[j] for j in range(1, size + 1)), max(count.values())
    per = sum(len(v) for _, v in draws) / size
    print(f'{name}: {len(draws)} draws ({draws[0][0]} to {draws[-1][0]}); numbers never drawn: {missing or "none"}')
    print(f'   every number had appeared by draw {complete_at} (the {complete_at - draws[0][0] + 1}th draw on file)')
    print(f'   times drawn: fewest {low} (number {[j for j in range(1, size + 1) if count[j] == low]}),'
          f' most {high} (number {[j for j in count if count[j] == high]}), fair average {per:.1f}')
    # Edge cases for coordinates taken from a number's own history (added for the owner's second question):
    # age = draws since it last appeared; previous wait = the gap between its last two appearances.
    seen, twice_at, longest = {j: [] for j in range(1, size + 1)}, None, 0
    for index, (number, values) in enumerate(draws):
        for j in values:
            if seen[j]:
                longest = max(longest, index - seen[j][-1])
            seen[j].append(index)
        if twice_at is None and all(len(v) >= 2 for v in seen.values()):
            twice_at = index + 1
    end = len(draws)
    state = Counter((end - v[-1], v[-1] - v[-2]) for v in seen.values())
    print(f'   every number had appeared twice by the {twice_at}th draw on file;'
          f' longest wait between two appearances: {longest} draws')
    print(f'   after the last draw: longest current absence {max(end - v[-1] for v in seen.values())} draws')
    print(f'   after the last draw: the {size} numbers sit at {len(state)} distinct (age, previous wait) positions,'
          f' at most {max(state.values())} sharing one')


def rows(path):
    with open(path, newline='') as handle:
        return list(csv.DictReader(handle))


def main():
    pb, oz = rows(sys.argv[1]), rows(sys.argv[2])
    main_cols = [f'Drawn_{i}' for i in range(1, 8)]
    report('POWERBALL main barrel (7 of 35)', 35, [(int(r['Draw_Number']), [int(r[c]) for c in main_cols]) for r in pb])
    report('POWERBALL Powerball barrel (1 of 20)', 20, [(int(r['Draw_Number']), [int(r['Powerball'])]) for r in pb])
    report('OZLOTTO main barrel (7 of 47)', 47, [(int(r['Draw_Number']), [int(r[c]) for c in main_cols]) for r in oz])


if __name__ == '__main__':
    main()
