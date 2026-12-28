"""AV_RUN: the whole experiment of the study AV on each game's history, its databases and its report.

What this file is for
    AV_RUN.bat starts this file with the tree's own Python. INVENTED runs the experiment on one invented fair history
    of each game, to see how everything looks before any real draw is used: it is pure chance, and is called so
    everywhere. REAL runs it on the drawn history. Each game's draws become a new database in the DB folder
    (av_database), and the report is made afresh from the databases of this run (av_report).
    REAL takes EVERY draw there is, from the study's first draw to the last one in the results database of each game
    that goes furthest, READ-ONLY, and holds them to be whole (the owner, 28 December 2026: "all available draws in
    each game whenever I run it"). It changes no results database, takes no lock, and is run by hand only: the same
    draws and rules give the same figures every time. The first real run answers the main question; a later one, with
    more draws, is an update and no new test, and the report says so.
    An invented history from 1 to 9999 is one of those behind the chance file, so its totals must be that history's
    line there. That is checked and said: it shows that this PC and the cloud make the same of the same draws.

Which part of the specification it carries out
    exchange/Claude_Average_Vectors_And_Movies_Proposal_v0_5_20261227.md, sections 4.5, 4.6, 6.3 and 7.

Which of the project's own modules it uses
    av_games, av_rules, av_chance, av_invented, av_database, av_report    the study
    db_build                 DB_FOLDER, TREE_ROOT, IMPORT_FOLDERS
    db_find, db_session      built_databases, find, build_facts: the results databases of a game; open_file: read-only;
                             DatabaseRefused
    research.reader          results_on_file: the tree's own accepted results, their last draw and their SHA-256
    db_times                 the start, the end and the elapsed time
    research.settings        read_settings: the tree
    research.windows_text    set_up_standard_streams, TextRefused

What uses it
    DB/AV/AV_RUN.bat and the tests.
"""
from __future__ import annotations

import argparse
import hashlib
import sqlite3
import sys
from pathlib import Path

for _folder in (Path(__file__).resolve().parent, Path(__file__).resolve().parents[1] / 'system'):
    if str(_folder) not in sys.path:
        sys.path.insert(0, str(_folder))

import db_build                                                         # noqa: E402  (it sets the import path)
import db_checks                                                        # noqa: E402
import db_find                                                          # noqa: E402
import db_session                                                       # noqa: E402
import db_times                                                         # noqa: E402
from research.reader import ResultsRefused, results_on_file             # noqa: E402
from research.settings import SettingsRefused, read_settings            # noqa: E402
from research.windows_text import TextRefused, set_up_standard_streams  # noqa: E402

import av_chance                                                        # noqa: E402
import av_database                                                      # noqa: E402
import av_games                                                         # noqa: E402
import av_invented                                                      # noqa: E402
import av_report                                                        # noqa: E402
import av_rules                                                         # noqa: E402

USAGE = ('AV_RUN.bat INVENTED [a number from 1 to 9999] | REAL   [--game POWERBALL | OZLOTTO] [--worst assignment | '
         'density | off] [--if-needed, with REAL]')
# The words for WORST on the command line, and what each is in the database.
WORST_WORDS = {'assignment': av_rules.BY_COST, 'density': av_rules.BY_DENSITY, 'off': av_database.OFF}
# The invented history shown when no number is given.
FIRST_LOOK = 1
# The roles of the numbers read from a results database (drawn_number.dnm_role).
MAIN, SUPPLEMENTARY = 'MAIN', 'SUPPLEMENTARY'
EXIT_DONE, EXIT_NOT_DONE = 0, 2


class NotRun(Exception):
    """The experiment is not run. The words say what was found."""


def fingerprint(game: av_games.Game, mains: list, supplementaries: list) -> str:
    """The SHA-256 of some draws: a line for each, 'draw: main main ... + supplementary ...', in the order published."""
    lines = [f'{draw}: {" ".join(map(str, seven))} + {" ".join(map(str, more))}\n'
             for draw, seven, more in zip(range(game.first, game.last + 1), mains, supplementaries, strict=True)]
    return hashlib.sha256(''.join(lines).encode('ascii')).hexdigest()


def invented_source(game: av_games.Game, number: int) -> av_database.Source:
    """The draws of one invented fair history."""
    mains, supplementaries = av_invented.history(game, number)
    return av_database.Source(game, av_database.INVENTED, f'invented fair history {number}', mains, supplementaries,
                              fingerprint(game, mains, supplementaries), f'INVENTED_{number}')


def held_to_the_tree(game_id: str, name: str, ends: tuple, digest: str, accepted) -> None:
    """Hold a results database to the results its tree accepts now: it must have been built from exactly those, so that
    no draw is left out and none is used that the tree does not accept. Refuses (NotRun) if not, and says what to do.

    name: the file's.  ends: its last draw by its name, by its build record, and by its drawn numbers.  digest: the
    SHA-256 of the results it was built from.  accepted: results_on_file's answer for the game.
    """
    build, again, (named, recorded, newest) = f'DB_BUILD.bat {game_id} in the DB folder', 'then this again', ends
    if not named == recorded == newest:
        raise NotRun(f'{name} does not agree with itself: its name says that it ends at draw {named}, its build record '
                     f'{recorded}, and its drawn numbers {newest}. Move it out of the DB folder and run {build}, '
                     f'{again}')
    if newest < accepted.last_draw:
        raise NotRun(f'{game_id}: this tree\'s results go to draw {accepted.last_draw}, but its results database that '
                     f'goes furthest, {name}, only to {newest}. Run {build} first, {again}, so that every draw is used')
    if newest > accepted.last_draw:
        raise NotRun(f'{name} goes to draw {newest}, but this tree\'s accepted results only to {accepted.last_draw}. '
                     f'One of the two is not what it should be: see why before going on (were older results put back, '
                     f'or is the database another tree\'s?). If the results are right, move that database out of the '
                     f'DB folder and run {build}, {again}')
    if digest != accepted.sha256:
        raise NotRun(f'{name} was built from other results than this tree accepts now, though both end at draw '
                     f'{newest}: something in them has been put right since. Run {build} first, {again}')


def real_source(game: av_games.Game, tree_folder: Path) -> av_database.Source:
    """The drawn history from the study's first draw to the last there is, from the game's results database that goes
    furthest; of those that go as far, the latest by the stamp in its name.

    game: of av_games.GAMES; the Source's own goes to that last draw. Refuses (NotRun) where the tree's own accepted
    results cannot be read as such; a database that held_to_the_tree refuses; one that ends before the draws of
    av_games.GAMES or past those that luck was worked out for; and one in which a draw is missing or not whole. And
    whatever db_find refuses.
    """
    tree_root = read_settings(Path(tree_folder)).tree_root
    try:
        accepted = results_on_file(tree_root, game.id)
    except (ResultsRefused, OSError) as fault:
        raise NotRun(f'{game.id}: this tree\'s accepted results cannot be read, so nothing says which draws there '
                     f'are. Put that right first: {fault}') from None
    built = db_find.built_databases(tree_root / db_build.DB_FOLDER, game.id)
    _, named, path = max(built, key=lambda one: (one[1], one[0])) if built else (None, None, game.id)
    found = db_find.find(str(path), tree_root / db_build.DB_FOLDER)     # it refuses a game without a database
    database, name = db_session.open_file(found.path, readonly=True, isolation_level=None), found.path.name
    try:
        facts = db_find.build_facts(database, found)
        if facts['bld_gam_id'] != game.id:
            raise NotRun(f'{name} says inside that it is of another game than {game.id}')
        newest = database.execute('SELECT max(dnm_drw_number) FROM drawn_number WHERE dnm_role = ?',
                                  (MAIN,)).fetchone()[0]
        held_to_the_tree(game.id, name, (named, facts['bld_last_drw_number'], newest), facts['bld_results_sha256'],
                         accepted)
        if not game.last <= newest <= game.last + av_games.FURTHER:
            raise NotRun(f'{name}: its last draw is {newest}. What luck gives has been worked out for runs that end at '
                         f'any draw from {game.last} to {game.last + av_games.FURTHER}; past that, Claude must first '
                         f'make the file {av_chance.file_name(game.id, True)} longer')
        game = game.through(newest)
        drawn = {draw: {MAIN: [], SUPPLEMENTARY: []} for draw in range(game.first, game.last + 1)}
        for draw, role, number in database.execute(
                'SELECT dnm_drw_number, dnm_role, dnm_number FROM drawn_number WHERE dnm_drw_number BETWEEN ? AND ? '
                'AND dnm_role IN (?, ?) ORDER BY dnm_drw_number, dnm_role, dnm_drawn_order',
                (game.first, game.last, MAIN, SUPPLEMENTARY)):
            drawn[draw][role].append(number)
    finally:
        database.close()
    for draw, numbers in drawn.items():
        for role, count in ((MAIN, av_games.SEVEN), (SUPPLEMENTARY, game.supplementaries)):
            if len(numbers[role]) != count:
                raise NotRun(f'{name}: draw {draw} has {len(numbers[role])} numbers of the role {role}, not {count}. '
                             f'The study needs every draw from {game.first} to {game.last}')
        both = numbers[MAIN] + numbers[SUPPLEMENTARY]
        if len(set(both)) != len(both) or min(both) < 1 or max(both) > game.numbers:
            raise NotRun(f'{name}: draw {draw} does not hold different numbers from 1 to {game.numbers}')
    mains, supplementaries = ([numbers[role] for numbers in drawn.values()] for role in (MAIN, SUPPLEMENTARY))
    return av_database.Source(game, av_database.REAL, f'{name} (accepted results, version {accepted.version})', mains,
                              supplementaries, fingerprint(game, mains, supplementaries), f'd{game.last}')


def held_to_the_chance_file(path: Path, game: av_games.Game, number: int) -> str:
    """Hold an invented history's totals to its own line of the chance file. Returns what to say. Refuses (NotRun) if
    any differs: this PC and the cloud then do not make the same of the same draws."""
    chance = av_chance.read(game)
    database = sqlite3.connect(f'{path.resolve().as_uri()}?mode=ro', uri=True)
    try:
        ours = dict(database.execute('SELECT bes_total, bes_value FROM beside_luck'))
    finally:
        database.close()
    theirs = {name: int(chance.histories[name][number - 1]) for name in ours if number <= len(chance.histories[name])}
    differ = [f'{name}: {ours[name]} here, {value} there' for name, value in theirs.items() if ours[name] != value]
    if differ:
        raise NotRun(f'{game.id}: invented history {number} does not give here what it gave in the cloud: '
                     f'{"; ".join(differ)}. Nothing this PC works out can be laid beside the chance file until that is '
                     f'understood')
    return f'its {len(theirs)} totals are those of history {number} in the chance file: this PC and the cloud agree'


def arguments_of(words: list) -> argparse.Namespace:
    """The command line read: kind, number, games, worst, if_needed. Refuses (NotRun) words it does not know."""
    def refuse(message):
        """argparse's own ending, made this program's refusal."""
        raise NotRun(f'{message}. Usage: {USAGE}')
    reader = argparse.ArgumentParser(add_help=False, allow_abbrev=False)
    reader.error = refuse
    reader.add_argument('kind', type=str.upper, choices=(av_database.INVENTED, av_database.REAL))
    reader.add_argument('number', nargs='?', type=int)
    reader.add_argument('--game', type=str.upper, choices=tuple(av_games.GAMES))
    reader.add_argument('--worst', type=str.lower, choices=tuple(WORST_WORDS), default='assignment')
    reader.add_argument('--if-needed', action='store_true')
    asked = reader.parse_args(words)
    if asked.number is not None and asked.kind == av_database.REAL:
        refuse('a number goes with INVENTED: it says which invented history')
    if asked.if_needed and asked.kind != av_database.REAL:
        refuse('--if-needed goes with REAL')
    if asked.number is not None and not 1 <= asked.number <= av_chance.HISTORIES:
        refuse(f'there is no invented history {asked.number}: they are numbered 1 to {av_chance.HISTORIES}')
    asked.number = asked.number or FIRST_LOOK
    asked.games = [av_games.GAMES[asked.game]] if asked.game else list(av_games.GAMES.values())
    return asked


def already_run(source: av_database.Source, db_folder: Path) -> str | None:
    """The newest of this folder's study databases made from exactly these real draws by these rules; None if there is
    none that can be read."""
    for path in sorted(db_folder.glob(f'AV_{source.game.id}_{source.name}_*.sqlite'), reverse=True):
        try:
            database = db_session.open_file(path, readonly=True, isolation_level=None)
            try:
                held = database.execute('SELECT run_kind, run_draws_sha256, run_rules FROM run').fetchone()
            finally:
                database.close()
        except (db_find.DatabaseRefused, sqlite3.Error):
            continue
        if held == (av_database.REAL, source.sha256, av_rules.RULES):
            return path.name
    return None


def run(asked: argparse.Namespace, tree_folder: Path) -> None:
    """Make each game's database, then the report of them, saying each as it is made. asked: arguments_of's."""
    db_folder = read_settings(Path(tree_folder)).tree_root / db_build.DB_FOLDER
    invented, made = asked.kind == av_database.INVENTED, []
    sources = [invented_source(game, asked.number) if invented else real_source(game, tree_folder)
               for game in asked.games]
    if asked.if_needed:
        held = [already_run(source, db_folder) for source in sources]
        if all(held):
            print(f'There is no new draw since {" and ".join(held)}, so nothing was run.')
            return
    for game, source in zip(asked.games, sources, strict=True):         # both are at hand before anything is made
        print(f'{game.id}: draws {game.first} to {source.game.last}, from {source.words}'
              + ('. INVENTED: pure chance.' if invented else ''), flush=True)
        path = av_database.make(source, db_folder, WORST_WORDS[asked.worst])
        print(f'  made: {path.name} ({path.stat().st_size / 1e6:.0f} MB); every check passed', flush=True)
        if invented:
            print(f'  {held_to_the_chance_file(path, game, asked.number)}', flush=True)
        made.append(path)
    clock = db_times.Clock()
    page, text = av_report.make(made, db_folder, asked.kind)
    print(f'  made: {page.name}, and in short {text.name} ({clock.so_far()}). Open {page} in your browser.')
    if asked.kind == av_database.INVENTED:
        print('When you have read it, these can go: ' + ', '.join(path.name for path in (*made, page, text))
              + f'\n  (in {db_folder}). Each backup of this tree carries them until then.')
    else:
        print('Keep these. A later run makes new ones, with names of their own.')


def main(words: list, tree_folder: Path = db_build.TREE_ROOT) -> int:
    """Run the command. words: what follows AV_RUN.bat.  tree_folder: the tree (the tests give an invented one).
    Returns 0 when all was made, 2 when it was not; what was made before a refusal stays, and is named."""
    clock = db_times.Clock()
    try:
        asked = arguments_of(words)
        print(f'AV_RUN - START - average vectors, {asked.kind} draws. Started {clock.started}.', flush=True)
        run(asked, tree_folder)
        code = EXIT_DONE
    except (NotRun, av_database.NotMade, av_chance.ChanceRefused, av_report.NotReported, db_find.DatabaseRefused,
            db_checks.ChecksRefused, SettingsRefused, TextRefused, sqlite3.Error, OSError) as fault:
        for line in db_build.wrapped([f'NOT DONE: {str(fault).rstrip(".")}.']):
            print(line)
        code = EXIT_NOT_DONE
    print(f'{clock.words()}\nAV_RUN - END' + ('' if code == EXIT_DONE else ' - NOT DONE: see above.'))
    return code


if __name__ == '__main__':
    set_up_standard_streams()
    sys.exit(main(sys.argv[1:]))
