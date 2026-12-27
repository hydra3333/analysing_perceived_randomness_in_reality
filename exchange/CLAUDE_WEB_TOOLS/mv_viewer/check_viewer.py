"""Check the viewer of study MV on INVENTED databases only. No real draw is read.
Run: python3 -I -B check_viewer.py
A small invented database is made in memory with the four tables the script reads (same names and fields), its draws
running past the first viewing's last draw. The chief check: change ONLY the draws of the reserve, and the page must be
byte for byte the same; its text must hold none of them."""
import json
import random
import re
import runpy
import sqlite3
from pathlib import Path

tool = runpy.run_path(str(Path(__file__).with_name('draws_as_movies.py')))
SIZE = {'POWERBALL': (1144, 1597, 35), 'OZLOTTO': (1474, 1714, 47)}
AGREED = {'POWERBALL': 1446, 'OZLOTTO': 1634}  # the first viewing's last draw (entry 1503), written here on its own


def invented(game, reserve_seed, spoil=None):
    first, last, high = SIZE[game]
    db = sqlite3.connect(':memory:')
    db.executescript('CREATE TABLE game (gam_id, gam_first_drw_number); CREATE TABLE build (bld_last_drw_number);'
                     'CREATE TABLE barrel (bar_id, bar_low, bar_high, bar_drawn_count);'
                     'CREATE TABLE drawn_number (dnm_drw_number, dnm_role, dnm_drawn_order, dnm_number);')
    db.execute('INSERT INTO game VALUES (?, ?)', (game, first))
    db.execute('INSERT INTO build VALUES (?)', (last,))
    db.execute("INSERT INTO barrel VALUES ('MAIN', 1, ?, 7)", (high,))
    early, late = random.Random(1), random.Random(reserve_seed)
    for draw in range(first, last + 1):
        numbers = (early if draw <= tool['FIRST_VIEWING'][game] else late).sample(range(1, high + 1), 7)
        if draw == spoil:
            numbers[0] = numbers[1]
        db.executemany("INSERT INTO drawn_number VALUES (?, 'MAIN', ?, ?)", [(draw, i, n) for i, n in enumerate(numbers, 1)])
        db.execute("INSERT INTO drawn_number VALUES (?, ?, 1, 1)", (draw, 'POWERBALL' if high == 35 else 'SUPPLEMENTARY'))
    return db


failed = 0
def check(words, good):
    global failed
    failed += not good
    print(('PASS' if good else 'FAIL') + ': ' + words)

for game, (first, last, high) in SIZE.items():
    cut = tool['FIRST_VIEWING'][game]
    check(f'{game}: the first viewing ends at draw {AGREED[game]}, as agreed', cut == AGREED[game])
    pages = [tool['make_page'](tool['read_draws'](invented(game, seed), False)) for seed in (2, 3)]
    check(f'{game}: two databases that differ only after draw {cut} give the same page, byte for byte', pages[0] == pages[1])
    given = json.loads(re.search(r'const GIVEN=(\{.*?\});', pages[0]).group(1))
    check(f'{game}: the page holds draws {first} to {cut} and no other ({len(given["draws"])})',
          [d[0] for d in given['draws']] == list(range(first, cut + 1)))
    check(f'{game}: no draw number of the reserve is anywhere in the page\'s text',
          not any(re.search(rf'\b{n}\b', pages[0]) for n in range(cut + 1, last + 2)))
    check(f'{game}: 7 different numbers a draw, 1 to {high}',
          all(len(d) == 8 and len(set(d[1:])) == 7 and 1 <= min(d[1:]) and max(d[1:]) <= high for d in given['draws']))
    drawn = invented(game, 2).execute("SELECT dnm_drw_number, dnm_drawn_order, dnm_number FROM drawn_number WHERE dnm_role "
                                      "= 'MAIN' AND dnm_drw_number <= ?", (cut,)).fetchall()
    check(f'{game}: each draw\'s numbers are in the order drawn',
          len(drawn) == 7 * len(given['draws']) and all(given['draws'][d - first][k] == n for d, k, n in drawn))
    whole = tool['read_draws'](invented(game, 2), True)
    check(f'{game}: WHOLE_HISTORY gives {first} to {last}', [d[0] for d in whole['draws']] == list(range(first, last + 1)))
    for spoil, words in ((cut - 5, 'a fault in the first viewing is refused'), (cut + 5, 'a fault in the reserve is not even seen')):
        try:
            tool['read_draws'](invented(game, 2, spoil), False); refused = False
        except Exception as fault:
            refused = str(fault).startswith(f'draw {spoil} does not hold')
        check(f'{game}: {words}', refused == (spoil < cut))
print('ALL PASS' if not failed else f'{failed} FAILED')
raise SystemExit(1 if failed else 0)
