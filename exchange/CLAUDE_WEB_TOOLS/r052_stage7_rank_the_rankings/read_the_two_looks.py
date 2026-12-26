"""Reads the two printed looks of rank_the_rankings.py that the owner sent, and works out four things about them.

usage (from the repository's root):
    python3 -B exchange/CLAUDE_WEB_TOOLS/r052_stage7_rank_the_rankings/read_the_two_looks.py
It reads the two texts alone: no database and no draw's numbers. The games are set beside one another, never pooled.
"""
from pathlib import Path

FILES = {game: Path(f'exchange/Owner_R052_Stage_7_Rank_The_Rankings_{game}_20261226.txt')
         for game in ('POWERBALL', 'OZLOTTO')}
REHEARSAL = Path(__file__).with_name('rehearsal_on_invented_draws_POWERBALL.txt')
ONE_IN_TWENTY = {'POWERBALL': 2.92, 'OZLOTTO': 2.75}        # luck's best Z in 1 set of 20, as each look prints it
LUCK = {'POWERBALL': 1.4, 'OZLOTTO': 49 / 47}


def table(path: Path) -> dict:
    """{ranking: (TOP 3, its Z, LIST's Z, PRIZES, its Z)}; None for a dash."""
    found = {}
    for line in path.read_text(encoding='ascii').splitlines():
        words = line.split()
        if len(words) > 10 and words[0].isdigit() and words[1].startswith('MR') and words[2].isdigit():
            found[words[1]] = tuple(None if words[at] == '-' else float(words[at]) for at in (4, 5, 7, 8, 9))
    return found


def tau(first: list, second: list) -> float:
    """Kendall's tau-b of two lists of figures: +1 the same order, 0 unrelated, -1 reversed."""
    sign = lambda a, b: (a > b) - (a < b)                    # noqa: E731
    pairs = [(sign(first[i], first[j]), sign(second[i], second[j])) for i in range(len(first)) for j in range(i)]
    untied = [sum(1 for pair in pairs if pair[side]) for side in (0, 1)]
    return sum(a * b for a, b in pairs) / (untied[0] * untied[1]) ** 0.5


looks = {game: table(path) for game, path in FILES.items()}
for game, rows in looks.items():
    distinct = len(set(rows.values()))
    errors = sorted(abs(top / z) for top, z, *_ in rows.values() if abs(z) >= 0.5)
    middle = errors[len(errors) // 2]
    print(f'{game}: {len(rows)} rankings, {distinct} with figures of their own')
    print(f'  TOP 3: {sum(1 for row in rows.values() if row[1] > 0)} of {len(rows)} above luck; beyond Z 2 either way: '
          f'{sum(1 for row in rows.values() if abs(row[1]) > 2)}')
    print(f'  one ranking\'s standard error is about {middle:.3f} hits a ticket, so it would have had to gain about '
          f'{ONE_IN_TWENTY[game] * middle:.2f} (of luck\'s {LUCK[game]:.2f}) to stand out from luck\'s best')
    low = min(rows, key=lambda name: rows[name][4])
    high = max(rows, key=lambda name: rows[name][4])
    print(f'  PRIZES: best Z {rows[high][4]:+.2f} ({high}); worst Z {rows[low][4]:+.2f} ({low})')
common = [name for name in looks['POWERBALL'] if name in looks['OZLOTTO']]
print(f'THE SAME RANKING IN BOTH GAMES: {len(common)} rankings; Kendall\'s tau of their TOP 3 Zs: '
      f'{tau([looks["POWERBALL"][n][1] for n in common], [looks["OZLOTTO"][n][1] for n in common]):+.2f}')
rehearsed = table(REHEARSAL)
low = min(rehearsed, key=lambda name: rehearsed[name][4])
print(f'FOR COMPARISON, on invented fair draws (the rehearsal, 129 draws): PRIZES\' worst Z was '
      f'{rehearsed[low][4]:+.2f} ({low})')
