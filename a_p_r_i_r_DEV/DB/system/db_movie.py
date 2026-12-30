"""DB_MOVIE: write the page that plays each game's draws as a movie of blobs, from the latest results databases.

What this file is for
    DB_MOVIE.bat starts this file with the tree's own Python, and DB_BUILD.bat runs DB_MOVIE.bat after a build that
    made every database asked for (the owner's word of 27 December 2026, decision log entry 1509). For each game that
    has a database in the tree's DB folder it reads the drawn main numbers from the latest one, by the stamp in its
    name, READ-ONLY, and puts them in a copy of movie_page.txt. The one page, DB/DB_MOVIE.html, holds every game, with
    a list at its top to choose which is shown; it needs nothing else and is opened in any browser. It is made afresh
    each time under the same name, and is for this PC: it is never committed or installed.
    It writes nothing else, changes no database, takes no lock, and calculates nothing about the draws. A page is for
    looking: whatever is seen in it is suggestive only.

    What it checks before it writes: the draws are exactly those from the game's first to its database's last, each
    with the right count of different main numbers, all of them in the barrel, in the places drawn from 1 up. If
    anything is wrong, or a database cannot be read, it says what and writes nothing. The new page is written beside
    the old one and takes its place only when it is whole, so the page made before stays as it was until then.

Which of the project's own modules it uses
    db_build                              DB_FOLDER, GAMES, TREE_ROOT, IMPORT_FOLDERS
    db_find                               built_databases: whether a game has a database; DatabaseRefused
    db_session                            connect: the latest database of a game, read-only
    infrastructure.shared.command_times   the start, the end and the elapsed time
    infrastructure.shared.settings        read_settings: the tree
    research.windows_text                 text_of, line_feeds_only, text_bytes, set_up_standard_streams

What uses it
    DB/DB_MOVIE.bat (and through it DB/DB_BUILD.bat), and the tests.
"""
from __future__ import annotations

import json
import sqlite3
import sys
from pathlib import Path

SYSTEM_FOLDER = Path(__file__).resolve().parent
if str(SYSTEM_FOLDER) not in sys.path:
    sys.path.insert(0, str(SYSTEM_FOLDER))

import db_build                                                         # noqa: E402  (it sets the import path)
import db_find                                                          # noqa: E402
import db_session                                                       # noqa: E402
from infrastructure.shared import command_times  # noqa: E402
from infrastructure.shared.settings import SettingsRefused, read_settings  # noqa: E402
from research.windows_text import (TextRefused, line_feeds_only, set_up_standard_streams,    # noqa: E402
                                   text_bytes, text_of)

# The page as it is before the draws are in it, and the one place in it that they take.
TEMPLATE = SYSTEM_FOLDER / 'movie_page.txt'
PLACE = '/*THE GAMES*/null'
# The page made, in the tree's DB folder: always this name, made afresh each time.
PAGE_NAME = 'DB_MOVIE.html'
# What its name ends with until it is whole; Git ignores such a file.
WRITING = '.writing'
# How a game is written on the page, and the layout (rows x columns) it shows when a single one is wanted first.
SHOWN_NAMES = {'POWERBALL': 'Powerball', 'OZLOTTO': 'Oz Lotto'}
FIRST_LAYOUTS = {'POWERBALL': '7x5', 'OZLOTTO': '7x7'}
# The main barrel's name in a database (barrel.bar_id), and the role of a main number (drawn_number.dnm_role).
MAIN = 'MAIN'
USAGE = 'DB_MOVIE.bat (it takes no words)'
EXIT_MADE, EXIT_NOT_MADE = 0, 2


class NotMade(Exception):
    """The page is not made. The words say what was found."""


def game_facts(database) -> dict:
    """What the page is given of one game: {'game': 'POWERBALL', 'name': 'Powerball', 'numbers': 35, 'layout': '7x5',
    'database': <the file's name>, 'draws': [[1144, 3, 17, ...], ...]}, the draws in draw order and each draw's seven
    main numbers in the order drawn.

    database: a db_session.Session on the game's database. Refuses (NotMade) a draw that is missing or not whole.
    """
    name, game = database.found.path.name, database.facts['bld_gam_id']
    first = database.execute('SELECT gam_first_drw_number FROM game').fetchone()[0]
    last = database.facts['bld_last_drw_number']
    low, high, count = database.execute('SELECT bar_low, bar_high, bar_drawn_count FROM barrel WHERE bar_id = ?',
                                        (MAIN,)).fetchone()
    drawn = {draw: [] for draw in range(first, last + 1)}
    for draw, place, number in database.execute('SELECT dnm_drw_number, dnm_drawn_order, dnm_number FROM drawn_number '
                                                'WHERE dnm_role = ? ORDER BY dnm_drw_number, dnm_drawn_order', (MAIN,)):
        if draw not in drawn:
            raise NotMade(f'{name}: it holds main numbers of draw {draw}, outside its draws {first} to {last}')
        drawn[draw].append(number)
        if place != len(drawn[draw]):
            raise NotMade(f'{name}: draw {draw} does not have its main numbers in the places 1 to {count}')
    for draw, numbers in drawn.items():
        if len(numbers) != count or len(set(numbers)) != count or min(numbers) < low or max(numbers) > high:
            raise NotMade(f'{name}: draw {draw} does not hold {count} different main numbers from {low} to {high}')
    return {'game': game, 'name': SHOWN_NAMES[game], 'numbers': high, 'layout': FIRST_LAYOUTS[game], 'database': name,
            'draws': [[draw, *drawn[draw]] for draw in sorted(drawn)]}


def page_text(games: list) -> str:
    """The page with these games in it. games: game_facts of each. Refuses (NotMade) a template without its place."""
    template = line_feeds_only(text_of(TEMPLATE.read_bytes(), str(TEMPLATE)))
    if template.count(PLACE) != 1:
        raise NotMade(f'{TEMPLATE} does not have the one place the draws go in. Install a release that carries DB '
                      f'again (in DEV: take it from Git)')
    return template.replace(PLACE, json.dumps(games, separators=(',', ':')))


def make_page(tree_folder: Path) -> Path:
    """Make the tree's page from its latest databases, saying which each game's is. Returns the page's path.

    tree_folder: the tree. Refuses (NotMade, or the refusal of what it uses), having written nothing.
    """
    db_folder = read_settings(Path(tree_folder)).tree_root / db_build.DB_FOLDER
    games = []
    for game in db_build.GAMES:
        if not db_find.built_databases(db_folder, game):
            print(f'  {game}: it has no database in {db_folder}, so it is not in the page.')
            continue
        database = db_session.connect(game, readonly=True, say=lambda line: None, tree_folder=tree_folder)
        try:
            facts = game_facts(database)
            print(f'  {game}: draws {facts["draws"][0][0]} to {facts["draws"][-1][0]}, from {facts["database"]}'
                  + (f'\n  {database.found.later}' if database.found.later else ''))
        finally:
            database.close()
        games.append(facts)
    if not games:
        raise NotMade('there is no database to make it from. DB_BUILD.bat builds one')
    page = db_folder / PAGE_NAME
    working = page.with_name(PAGE_NAME + WRITING)
    try:
        working.write_bytes(text_bytes(page_text(games)))
        working.replace(page)
    finally:
        working.unlink(missing_ok=True)
    return page


def main(words: list, tree_folder: Path = db_build.TREE_ROOT) -> int:
    """Run the command. words: what follows DB_MOVIE.bat: nothing.  tree_folder: the tree (the tests give an invented
    one). Returns 0 when the page was made, 2 when it was not."""
    if words:
        print(f'REFUSED: usage: {USAGE}')
        return EXIT_NOT_MADE
    clock = command_times.Clock()
    print(f'DB_MOVIE - START - the page that plays the draws as movies. Started {clock.started}.', flush=True)
    try:
        page = make_page(tree_folder)
        print(f'  Made: {page}. Open it in your browser.')
        code = EXIT_MADE
    except (NotMade, SettingsRefused, TextRefused, db_find.DatabaseRefused, sqlite3.Error, OSError) as fault:
        print(f'NOT MADE: {str(fault).rstrip(".")}. No page was written; one made before is as it was.')
        code = EXIT_NOT_MADE
    print(f'{clock.words()}\nDB_MOVIE - END')
    return code


if __name__ == '__main__':
    set_up_standard_streams()
    sys.exit(main(sys.argv[1:]))
