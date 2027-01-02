"""The draws that PCF (R-062) forecasts from: the drawn history out of a results database, or an invented one.

What this file is for
    real() reads every draw of a game, from the project's first to the last there is, from its results database that
    goes furthest, read-only: the main numbers in the order they came out, the Powerball, and Oz Lotto's three
    supplementaries, which are for scoring alone. It holds the database to the tree's own accepted results, as the study
    AV does, and then every number it read, since a database can be written in after it was built. A draw that is
    missing, changed or not whole is a refusal, since a move across a gap would be wrong.
    invented() gives a fair history made up, which is pure chance: to see that everything works, and how it looks.

Which part of the specification it carries out
    exchange/PCF/DESIGN/PCF_DESIGN.md, section 4, points 2 and 3, and section 7; of exchange/PCF/PCF_BASELINE.md DRW-1,
    DRW-3, DRW-6 and DRW-7 (RAT-206).

Which of the project's own modules it uses
    pcf_rules                the boards, random_block
    av_games, av_invented    the games' first draws and numbers; invented fair histories
    av_run                   held_to_the_tree, NotRun: a results database must be built from what the tree accepts now
    db_build, db_find, db_session    DB_FOLDER; the results databases of a game; open_file, read-only
    db_rows                  draw_rows: the accepted results as the rows that a results database is built from
    research.reader          results_on_file: the tree's own accepted results

What uses it
    pcf_run.py, pcf_database.py, pcf_report.py and the tests.
"""
from __future__ import annotations

import hashlib
import sys
from dataclasses import dataclass
from pathlib import Path

for _folder in (Path(__file__).resolve().parent, Path(__file__).resolve().parents[1] / 'AV'):
    if str(_folder) not in sys.path:
        sys.path.insert(0, str(_folder))

import av_run                                                           # noqa: E402  (it sets the import path)
import av_games                                                         # noqa: E402
import av_invented                                                      # noqa: E402
import db_build                                                         # noqa: E402
import db_find                                                          # noqa: E402
import db_rows                                                          # noqa: E402
import db_session                                                       # noqa: E402
from research.reader import ResultsRefused, results_on_file             # noqa: E402

import pcf_rules as rules                                               # noqa: E402

REAL, INVENTED = 'REAL', 'INVENTED'
# The marked 200 draws of each game, the test draws: the last 200 there were when he decided (DRW-3). They never slide.
MARKED = {rules.POWERBALL: (1398, 1597), rules.OZLOTTO: (1515, 1714)}
# An invented history goes on for so many draws after the marked ones, so that there are later draws to look at too.
INVENTED_LATER = 2
# The roles of the numbers in a results database (drawn_number.dnm_role).
MAIN, POWERBALL, SUPPLEMENTARY = 'MAIN', 'POWERBALL', 'SUPPLEMENTARY'
# What is read of a drawn number there: the draw, the role, the place in the order they came out, and the number.
NUMBER = ('dnm_drw_number', 'dnm_role', 'dnm_drawn_order', 'dnm_number')


@dataclass(frozen=True)
class Source:
    """The draws of one game, each one from the first to the last.

    kind: REAL or INVENTED.  words: where they came from.  first: the first draw's number.
    history: {the barrel's name: its draws, oldest first, each its numbers from 0 in the order they came out}.
    extra: of each draw, Oz Lotto's three supplementaries, from 1, for scoring alone; none in Powerball."""
    game: str
    kind: str
    words: str
    first: int
    history: dict
    extra: list

    @property
    def last(self) -> int:
        """The last draw's number."""
        return self.first + len(self.extra) - 1

    @property
    def lines(self) -> list:
        """Each draw in one line, for example '1597: 3 31 7 12 1 28 20 + 5': the main numbers in the order they came
        out, then the Powerball or the supplementaries."""
        balls = self.history.get(rules.POWERBALL_BARREL)
        more = [[ball + 1 for ball in one] for one in balls] if balls else self.extra
        return [f'{draw}: {" ".join(str(one + 1) for one in seven)} + {" ".join(map(str, its))}'
                for draw, (seven, its) in enumerate(zip(self.history[rules.MAIN], more, strict=True), self.first)]

    @property
    def sha256(self) -> str:
        """The fingerprint of every draw, the Powerballs and supplementaries with them."""
        return hashlib.sha256('\n'.join(self.lines).encode('ascii')).hexdigest()


def invented(game: str, number: int) -> Source:
    """An invented fair history of a game, always the same for a number. Its draws have the numbers of the real ones."""
    facts = av_games.GAMES[game].through(MARKED[game][1] + INVENTED_LATER)
    mains, extra = av_invented.history(facts, number)
    history = {rules.MAIN: [[one - 1 for one in draw] for draw in mains]}
    for board in rules.BOARDS[game][1:]:
        names = (f'PCF|INVENTED|{number}|{game}|{board.name}|{draw}' for draw in range(facts.first, facts.last + 1))
        history[board.name] = [[int(board.numbers * rules.random_block(name, 0, 1)[0, 0])] for name in names]
    return Source(game, INVENTED, f'invented fair history {number}', facts.first, history, [list(one) for one in extra])


def real(game: str, tree_root: Path) -> Source:
    """The drawn history of a game, from the first draw that the project goes by to the last there is, out of the
    game's results database that goes furthest; of those that go as far, the latest.

    Refuses (Stopped): a tree whose own results cannot be read; no results database, or one that is behind the tree's
    results or was built from others; one in which a draw is missing or is not as the tree's results have it; a draw
    that is not whole; and a history that ends before the last of the marked 200."""
    try:
        accepted = results_on_file(tree_root, game)
    except (ResultsRefused, OSError) as fault:
        raise rules.Stopped(f'{game}: this tree\'s accepted results cannot be read, so nothing says which draws there '
                            f'are. Put that right first: {fault}') from None
    db_folder = tree_root / db_build.DB_FOLDER
    built = db_find.built_databases(db_folder, game)
    _, named, path = max(built, key=lambda one: (one[1], one[0])) if built else (None, None, game)
    try:
        found = db_find.find(str(path), db_folder)                      # it refuses a game without a database
        database = db_session.open_file(found.path, readonly=True, isolation_level=None)
        try:
            facts = db_find.build_facts(database, found)
            newest = database.execute('SELECT max(dnm_drw_number) FROM drawn_number WHERE dnm_role = ?',
                                      (MAIN,)).fetchone()[0]
            av_run.held_to_the_tree(game, found.path.name, (named, facts['bld_last_drw_number'], newest),
                                    facts['bld_results_sha256'], accepted)
            rows = sorted(database.execute(f'SELECT {", ".join(NUMBER)} FROM drawn_number').fetchall())
        finally:
            database.close()
        held_to_the_numbers(game, found.path.name, rows, accepted)
    except (av_run.NotRun, db_find.DatabaseRefused, db_rows.LoadRefused) as fault:
        raise rules.Stopped(str(fault)) from None
    words = f'{found.path.name} (accepted results, version {accepted.version})'
    return from_rows(game, words, av_games.GAMES[game].first, newest, [(*one[:2], one[3]) for one in rows])


def held_to_the_numbers(game: str, name: str, rows: list, accepted) -> None:
    """Hold every number that was read to the results the tree accepts: its draw, its kind, its place in the order and
    itself. name: the database's.  rows: [(draw, role, place, number), ...], sorted.  accepted: results_on_file's
    answer. Refuses (Stopped) with the first draw that is not the same, and what each of the two has."""
    wanted = sorted(tuple(one[column] for column in NUMBER) for one in db_rows.draw_rows(accepted)['drawn_number'])
    if rows == wanted:
        return
    draw = min(set(rows) ^ set(wanted))[0]
    has, should = (', '.join(f'{role} {" ".join(str(one[3]) for one in its if one[:2] == (draw, role))}'
                             for role in sorted({one[1] for one in its if one[0] == draw})) or 'nothing'
                   for its in (rows, wanted))
    raise rules.Stopped(f'{name}: draw {draw} of {game} is not there as this tree\'s accepted results have it. It has: '
                        f'{has}. The results: {should}. So it was changed after it was built. It is left as it is. Run '
                        f'DB_BUILD.bat {game} in the DB folder for a new one beside it, then this again')


def from_rows(game: str, words: str, first: int, last: int, rows: list) -> Source:
    """The Source of a real history. rows: [(draw, role, number), ...], a draw's numbers of a role in the order they
    came out, as the accepted results have them. Refuses (Stopped) a draw with a number twice or one that is not in the
    barrel, and a history that ends before the last of the marked 200 draws."""
    drawn = {draw: {MAIN: [], POWERBALL: [], SUPPLEMENTARY: []} for draw in range(first, last + 1)}
    for draw, role, number in rows:
        drawn[draw][role].append(number)
    main, *others = rules.BOARDS[game]
    barrels = (MAIN, main.numbers), (SUPPLEMENTARY, main.numbers), (POWERBALL, others[0].numbers if others else 0)
    for draw, its in drawn.items():
        one_barrel = its[MAIN] + its[SUPPLEMENTARY]
        if len(set(one_barrel)) < len(one_barrel) or not all(
                1 <= one <= numbers for role, numbers in barrels for one in its[role]):
            raise rules.Stopped(f'{words}: draw {draw} of {game} cannot be: it has the numbers {its}. This tree\'s '
                                f'accepted results have them so. Nothing was changed. Put the results right, run '
                                f'DB_BUILD.bat {game} in the DB folder, then this again.')
    if last < MARKED[game][1]:
        raise rules.Stopped(f'{words}: its last draw is {last}, and the 200 test draws of {game} end at '
                            f'{MARKED[game][1]}. Bring this tree\'s results up to date, run DB_BUILD.bat {game}, then '
                            f'this again.')
    history = {board.name: [[one - 1 for one in its[role]] for its in drawn.values()]
               for board, role in zip(rules.BOARDS[game], (MAIN, POWERBALL))}
    return Source(game, REAL, words, first, history, [its[SUPPLEMENTARY] for its in drawn.values()])
