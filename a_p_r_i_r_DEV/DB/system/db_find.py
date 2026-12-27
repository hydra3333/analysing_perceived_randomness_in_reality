"""Which results database a command means, and what that file says of itself.

What this file is for
    Every command that works in a results database (R-052) is given <database>: a file's name or path, or a game's
    name. A game's name means the latest database of that game in the tree's DB folder, "latest" being by the stamp
    in the file's name and nothing else, among the files directly in DB whose names have exactly the form a build or
    a save gives. This file finds the file meant, says in words which it is, and reads the one row the build left in
    it. None is an error, and so is a name that does not exist or a file that is not a results database: nothing
    falls back silently, and nothing is ever created by opening.
    A saved copy of an older build has a newer stamp than a database built since through a later draw. The stamp
    wins, because the file saved last is where the owner's work is; and one line then says that a database through
    a later draw exists.

    One other kind of database is known here: that of the study AV (DB/AV), by its own mark. It is reached by its
    file's name or path alone; a game's name never means one (decision log, entry 1519).

Which part of the specification it carries out
    doc/Predictive_Randomness_R052_Delivery_And_Working_Design_v0_8.md (RAT-193), section 4, "Naming the database".

Which of the project's own modules it uses
    db_build     GAMES, stamp_now, DATABASE_NAME: the names a build gives
    db_writer    APPLICATION_ID: the facility's mark inside a database; is_free: a name with no companion file

What uses it
    db_session.py (every opening), db_save.py, and the tests.
"""
from __future__ import annotations

import os
import re
import sqlite3
import time
from dataclasses import dataclass
from pathlib import Path

import db_build
import db_writer

# The one form of a database's own name: the game, the last draw it holds, the stamp.
BUILT_FORM = re.compile(r'DB_(' + '|'.join(db_build.GAMES) + r')_d(\d+)_(\d{8}_\d{9})\.sqlite')
# The mark of a database of the study AV (the letters AV01), which DB/AV/av_definition.sql sets.
STUDY_ID = 0x41563031
# How long to wait before trying the next stamp when a name is taken: over a millisecond, the stamp's step.
NEXT_STAMP = 0.002


class DatabaseRefused(Exception):
    """A database cannot be opened, worked in or saved as asked. The words say what was found and what to do;
    nothing has been changed unless they say so."""


@dataclass(frozen=True)
class Found:
    """The database file a command means.

    path: the file.  how: how it was chosen, in words, for example 'the latest POWERBALL database in DB, by the
    stamp in its name'.  game_id: the game whose name was given, or None when a file was named.  later: a line
    saying that a database through a later draw exists, or None.
    """
    path: Path
    how: str
    game_id: str | None = None
    later: str | None = None


def built_databases(db_folder: Path, game_id: str) -> list:
    """The databases of one game directly in a DB folder whose names have the built form, the latest stamp last:
    [(stamp, draw, path), ...], for example [('20261223_025612347', 1596, <path>)]. A renamed file, a report, a
    file of another game and anything in a subfolder are not among them."""
    found = []
    for path in Path(db_folder).iterdir():
        form = BUILT_FORM.fullmatch(path.name)
        if form and form[1] == game_id and path.is_file():
            found.append((form[3], int(form[2]), path))
    return sorted(found)


def find(word: str, db_folder: Path) -> Found:
    """The database a word means: a game's name (in any case), else a file's name or path.

    word: for example 'POWERBALL', or 'my_copy.sqlite'. A name with no folder is looked for in the folder the
    command was started in, and then in DB.  db_folder: the tree's DB folder.
    Returns the Found. Refuses (DatabaseRefused) a game with no database there, and a name that does not exist.
    """
    game_id = word.upper()
    if game_id in db_build.GAMES:
        candidates = built_databases(db_folder, game_id)
        if not candidates:
            raise DatabaseRefused(f'there is no database of {game_id} in {db_folder}: no file there has a name of the '
                                  f'form DB_{game_id}_d<draw>_<date>_<time>.sqlite. DB_BUILD.bat {game_id} builds one; '
                                  f'a file you have renamed is reached by its own name.')
        _, draw, path = candidates[-1]
        _, furthest, further = max(candidates, key=lambda item: (item[1], item[0]))
        later = (f'NOTE: a database through a later draw is there too: {further.name} (through draw {furthest}). The '
                 f'one with the latest stamp in its name is used, which goes through draw {draw}; to use the other, '
                 f'give its name.' if furthest > draw else None)
        return Found(path, f'the latest {game_id} database in DB, by the stamp in its name', game_id, later)
    path = Path(word)
    if path.name == word and not path.is_file() and (Path(db_folder) / word).is_file():
        path = Path(db_folder) / word
    if not path.is_file():
        raise DatabaseRefused(f'there is no file {Path(os.path.abspath(path))}. Give a database\'s file name or path, '
                              f'or a game\'s name ({" or ".join(db_build.GAMES)}) for the latest database of that '
                              f'game in DB. Nothing was made.')
    return Found(Path(os.path.abspath(path)), 'the file you named')


def build_facts(database, found: Found) -> dict:
    """What a database says of the build that made it: its build table's one row, {field: value}, for example
    {'bld_gam_id': 'POWERBALL', 'bld_last_drw_number': 1596, 'bld_stamp': '20261223_025612347', ...}.

    database: a connection to it.  found: the file, for the messages.
    Refuses (DatabaseRefused) a file that is not a results database of this facility, one whose build row is gone,
    and one of another game than the name asked for.
    """
    try:
        mark = database.execute('PRAGMA application_id').fetchone()[0]
        if mark != db_writer.APPLICATION_ID:
            raise DatabaseRefused(f'{found.path} is not a results database: it lacks the mark that DB_BUILD.bat leaves '
                                  f'in every database it builds. Nothing was done with it.')
        answer = database.execute('SELECT * FROM build')
        rows = answer.fetchall()
    except sqlite3.Error as fault:
        raise DatabaseRefused(f'{found.path} cannot be read as a results database: SQLite says "{fault}". If another '
                              f'program is working in it, close that first. Nothing was changed.') from None
    if len(rows) != 1:
        raise DatabaseRefused(f'{found.path}: its build table holds {len(rows)} rows, not the one row its build left, '
                              f'so nothing says what it was built from. Build a new database, or open this one with '
                              f'the SQLite shell directly.')
    facts = dict(zip((column[0] for column in answer.description), rows[0]))
    if found.game_id is not None and facts['bld_gam_id'] != found.game_id:
        raise DatabaseRefused(f'{found.path} is named as a database of {found.game_id}, but inside it says '
                              f'{facts["bld_gam_id"]}. No other file was taken in its place. Give a file\'s name, or '
                              f'rename that file.')
    return facts


def study_facts(database, found: Found) -> dict | None:
    """What a database of the study AV says of itself: its run table's one row, {field: value}; None for any other
    file, which build_facts then looks at.

    database: a connection to it.  found: the file. A file reached by a game's name is never taken for the study's,
    whatever it holds. Refuses (DatabaseRefused) one with the study's mark whose run row is not there.
    """
    try:
        if found.game_id is not None or database.execute('PRAGMA application_id').fetchone()[0] != STUDY_ID:
            return None
        answer = database.execute('SELECT * FROM run')
        rows = answer.fetchall()
    except sqlite3.Error as fault:
        raise DatabaseRefused(f'{found.path} cannot be read: SQLite says "{fault}". If another program is working in '
                              f'it, close that first. Nothing was changed.') from None
    if len(rows) != 1:
        raise DatabaseRefused(f'{found.path} has the mark of the study AV, but its run table holds {len(rows)} rows, '
                              f'not the one its making left. Make a new one with AV_RUN.bat.')
    return dict(zip((column[0] for column in answer.description), rows[0]))


def new_database_path(folder: Path, facts: dict) -> Path:
    """A free name of the built form for a saved copy, by the PC's time now: DB_<GAME>_d<N>_<stamp now>.sqlite. Free:
    neither a file nor a companion file of one lies there.

    folder: where it will lie.  facts: build_facts of the database being saved; the game and the draw are its own.
    """
    while True:
        path = Path(folder) / db_build.DATABASE_NAME.format(game=facts['bld_gam_id'], draw=facts['bld_last_drw_number'],
                                                            stamp=db_build.stamp_now())
        if db_writer.is_free(path):
            return path
        time.sleep(NEXT_STAMP)
