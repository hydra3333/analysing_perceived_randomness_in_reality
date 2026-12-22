"""R-052 field inventory, section 4: the arithmetic size ceilings, worked out so that the table can be rechecked.

Run from the repository root: python -I -B exchange/CLAUDE_WEB_TOOLS/r052/size_ceilings.py
Reads nothing and writes nothing. Ceilings only: 106 variants at every draw, minima and retirement ignored.
"""
VARIANTS = 106
GAMES = {'POWERBALL': dict(first=1144, last=1596, numbers=35 + 20, events=14),
         'OZLOTTO': dict(first=1474, last=1713, numbers=47, events=11)}
for game, g in GAMES.items():
    drawn = g['last'] - g['first'] + 1
    targets = VARIANTS * (drawn + 1)
    print(f'== {game}: draws with results {drawn} ({g["first"]} to {g["last"]}), next {g["last"] + 1}')
    print(f'TARGET lines          {targets:>12,}')
    print(f'number entries        {targets * g["numbers"]:>12,}')
    print(f'SCORE lines           {VARIANTS * drawn:>12,}')
    print(f'OV-1 lines            {2 * drawn:>12,}')
    print(f'H1 track rows         {2 * VARIANTS * drawn:>12,}')
    print(f'H1 method rows        {VARIANTS * drawn:>12,}')
    print(f'H1 hit-rate rows      {2 * VARIANTS * g["events"] * drawn:>12,}')
