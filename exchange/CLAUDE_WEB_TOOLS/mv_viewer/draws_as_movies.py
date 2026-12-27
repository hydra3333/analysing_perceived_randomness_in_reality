"""The viewer of study MV, draws as movies of blobs: write one web page that plays a game's main numbers as a movie.

What this file is for
    The owner's GO of 27 December 2026 (decision log entry 1503). It reads the drawn main numbers of one game from the
    latest results database, READ-ONLY, puts them in a copy of viewer_page.html (beside this file), and writes that as
    one page to open in any browser. The page needs nothing else, sends nothing anywhere, and also plays invented
    draws. Nothing is calculated about the draws, and nothing in the database or the tree is changed.

        DB_PYTHON.bat <this file> POWERBALL D:\\DELETE_ME\\movie_POWERBALL.html
        DB_PYTHON.bat <this file> OZLOTTO D:\\DELETE_ME\\movie_OZLOTTO.html

    A page of that name is written afresh each time.

The temporary reserve (decided by the owner, entries 1501 and 1503)
    The first viewing ends at the draw FIRST_VIEWING gives. Later draws are not asked of the database, so they cannot be
    in the page. When what was seen has been discussed, the reserve is opened by the same command with the word
    WHOLE_HISTORY at its end, which makes a page of every draw.

What it checks before it writes: every draw from the game's first to the last asked for is there, once, with the right
    count of different numbers, all of them in the barrel. If not, it says which draw and writes nothing.

The paper: exchange/Claude_Draws_As_Movies_Concept_Paper_v0_3_20261227.md, section 7. The drawing is invented_movie_3's.
"""
import json
import sys
from pathlib import Path

FIRST_VIEWING = {'POWERBALL': 1446, 'OZLOTTO': 1634}
NAMES = {'POWERBALL': 'Powerball', 'OZLOTTO': 'Oz Lotto'}
FIRST_LAYOUT = {'POWERBALL': [7, 5], 'OZLOTTO': [7, 7]}
PAGE = Path(__file__).with_name('viewer_page.html')
PLACE = '/*THE DRAWS*/null'
USAGE = 'DB_PYTHON.bat draws_as_movies.py POWERBALL|OZLOTTO <page>.html [WHOLE_HISTORY]'


class CannotMake(Exception):
    """The page is not made; the words say why."""


def read_draws(database, whole: bool) -> dict:
    """What the page is given: the game, its count of numbers, and its draws as [draw, number, number, ...], in draw order
    and each in the order drawn (the viewer's "drawn order" pairing needs it). whole: True for every draw, False for the first viewing."""
    game, first = database.execute('SELECT gam_id, gam_first_drw_number FROM game').fetchone()
    last = database.execute('SELECT bld_last_drw_number FROM build').fetchone()[0]
    low, high, count = database.execute(
        "SELECT bar_low, bar_high, bar_drawn_count FROM barrel WHERE bar_id = 'MAIN'").fetchone()
    if not whole:
        last = min(last, FIRST_VIEWING[game])
    draws = {}
    for draw, number in database.execute(
            "SELECT dnm_drw_number, dnm_number FROM drawn_number WHERE dnm_role = 'MAIN' "
            'AND dnm_drw_number BETWEEN ? AND ? ORDER BY dnm_drw_number, dnm_drawn_order', (first, last)):
        draws.setdefault(draw, []).append(number)
    for draw in range(first, last + 1):
        numbers = draws.get(draw, [])
        if len(numbers) != count or len(set(numbers)) != count or not all(low <= n <= high for n in numbers):
            raise CannotMake(f'draw {draw} does not hold {count} different numbers from {low} to {high}')
    if low != 1 or not draws:
        raise CannotMake('the main barrel does not start at 1, or there is no draw to show')
    return {'game': game, 'name': NAMES[game], 'numbers': high, 'drawn': count, 'layout': FIRST_LAYOUT[game],
            'whole': whole, 'draws': [[draw, *draws[draw]] for draw in sorted(draws)]}


def make_page(facts: dict) -> str:
    """The page's text, with these draws in it."""
    page = PAGE.read_text(encoding='ascii')
    if page.count(PLACE) != 1:
        raise CannotMake(f'{PAGE.name} does not have the one place the draws go in')
    return page.replace(PLACE, json.dumps(facts, separators=(',', ':')))


def main(words: list) -> int:
    whole = words[2:] == ['WHOLE_HISTORY']
    if len(words) not in (2, 3) or words[0] not in NAMES or not words[1].lower().endswith('.html') or (
            len(words) == 3 and not whole):
        print(f'NOT MADE: usage: {USAGE}')
        return 2
    import db_session
    database = db_session.connect(words[0], readonly=True)
    try:
        facts = read_draws(database, whole)
        page = make_page(facts)
        Path(words[1]).write_text(page, encoding='ascii', newline='\n')
    except (CannotMake, OSError) as fault:
        print(f'NOT MADE: {fault}.')
        return 2
    finally:
        database.close()
    draws = facts['draws']
    print(f'\nMADE: {Path(words[1]).resolve()}')
    print(f'{facts["name"]}, main numbers, draws {draws[0][0]} to {draws[-1][0]}: {len(draws)} draws. '
          + ('The whole history.' if whole else 'The first viewing: later draws are not in this page.'))
    print('Open it in your browser. It starts with invented draws; "Show" changes to the real ones.')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
