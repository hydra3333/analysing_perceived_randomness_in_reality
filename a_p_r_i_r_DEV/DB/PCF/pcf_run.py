"""PCF_A: the command of PCF's experiment A (R-062A, the single prediction).

What this file is for
    PCF_A.bat starts this file with the tree's own Python. One rule holds for every start: if there is no database, one
    is begun; otherwise what is missing of what PCF_LISTS.ini asks for is made. New draws are taken in, the tickets
    whose draws are known are scored, and the next draw is forecast. Then the run's own work is checked and its report
    made, and only then does the run count as finished; one that was stopped before is finished by the next start. If
    nothing is new, it says so and ends. REPORT makes the report again, and nothing else.
    The draws are worked out by the project's own workers, one draw a task, and with one worker in this process. This
    program alone writes, and it alone speaks. It writes nothing in the tree and takes no lock of it; its own databases
    are held until it ends.

Which part of the specification it carries out
    exchange/PCF/DESIGN/PCF_DESIGN.md, sections 4, 5 and 13; of exchange/PCF/PCF_BASELINE.md GRD-2, SED-3, DBS-1, DBS-4,
    LIF-1, LIF-2, LIF-4 and RUN-1 to RUN-5 (RAT-206).

Which of the project's own modules it uses
    pcf_rules, pcf_flight, pcf_draw, pcf_source, pcf_database, pcf_memory, pcf_report    PCF itself
    db_build                 TREE_ROOT, stamp_now, wrapped
    infrastructure.shared.settings         read_settings, experiment_folder
    infrastructure.shared.command_times    Clock, date_and_time
    research.work_pool, research.processor_layout    the workers, and where they run
    research.windows_text    set_up_standard_streams, TextRefused

What uses it
    DB/PCF/PCF_A.bat and the tests.
"""
from __future__ import annotations

import configparser
import contextlib
import hashlib
import platform
import secrets
import sqlite3
import sys
import time
from dataclasses import dataclass
from datetime import datetime, timedelta
from pathlib import Path

if str(Path(__file__).resolve().parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent))

import pcf_source                                                       # noqa: E402  (it sets the import path)
import numpy as np                                                      # noqa: E402
import db_build                                                         # noqa: E402
import db_checks                                                        # noqa: E402
from infrastructure.shared.command_times import Clock, date_and_time    # noqa: E402
from infrastructure.shared.settings import SettingsRefused, experiment_folder, read_settings    # noqa: E402
from research import processor_layout                                   # noqa: E402
from research.windows_text import TextRefused, set_up_standard_streams  # noqa: E402
from research.work_pool import MOST_WORKERS, PoolFatal, Workers         # noqa: E402

import pcf_database                                                     # noqa: E402
import pcf_draw                                                         # noqa: E402
import pcf_flight                                                       # noqa: E402
import pcf_memory                                                       # noqa: E402
import pcf_report                                                       # noqa: E402
import pcf_rules as rules                                               # noqa: E402

USAGE = 'PCF_A.bat REAL | REPORT [a database] | INVENTED a number from 1, for example INVENTED 6202 | FRESH'
HERE = Path(__file__).resolve().parent
LISTS = HERE / 'PCF_LISTS.ini'
# PCF's folder in the experiments' folder, and A's in it; the one for invented draws in that.
EXPERIMENT_FOLDER, FOLDER_OF_A, INVENTED_FOLDER = 'R_062_PCF', 'R062A', 'INVENTED'
REAL, INVENTED, FRESH, REPORT = 'REAL', 'INVENTED', 'FRESH', 'REPORT'
# The parts of the lists' file, and the names in them. GAME is no loop: each game has a database of its own.
PART_A, PART_REPORT, PART_DIAGNOSTICS, GAME = 'A_SINGLE_PREDICTION', 'REPORT', 'DIAGNOSTICS', 'GAME'
LIMITS = ('SECOND_CHOICES', 'DEEPER_CHOICES', 'BEST_ENTRIES', 'FAVOURITES_OF_THE_BEST')
CHECK_MEMORY, YES_OR_NO = 'CHECK_MEMORY', {'TRUE': True, 'FALSE': False}
# The words that each list may hold; seeds and shares are whole numbers.
WORDS = {GAME: tuple(rules.BOARDS), rules.START: rules.STARTING_NUMBERS_TYPES,
         rules.LENGTH: rules.PRIOR_HISTORY_LENGTHS, rules.VECTOR: rules.INITIAL_VECTOR_TYPES,
         rules.CIRCLE: tuple(rules.CIRCLES), rules.SEED: tuple(rules.SEEDS), rules.SHARE: tuple(range(1, 101))}
# A fresh seed is as long as the five agreed ones.
FRESH_BYTES = 64
EXIT_DONE, EXIT_NOT_DONE = 0, 2


@dataclass(frozen=True)
class Asked:
    """What was asked for. kind: REAL, INVENTED, FRESH or REPORT.  number: the invented history's, else None.
    file: the database that REPORT is to be made from, as he wrote it; None for the newest of each game."""
    kind: str
    number: int | None = None
    file: str | None = None

    @property
    def mark(self) -> str:
        """What stands in the files' names before the game: '', 'INVENTED_6202_' or 'FRESH_'."""
        return {REAL: '', FRESH: 'FRESH_'}.get(self.kind, f'INVENTED_{self.number}_')


def asked_of(words: list) -> Asked:
    """The command line read. Refuses (Stopped) words it does not know."""
    first, *rest = [word.upper() for word in words] or ['']
    if first in (REAL, FRESH, REPORT) and not rest:
        return Asked(first)
    if first == REPORT and len(rest) == 1:
        return Asked(first, file=words[1])
    if first == INVENTED and len(rest) == 1 and rest[0].isdecimal() and int(rest[0]) > 0:
        return Asked(first, int(rest[0]))
    raise rules.Stopped(f'"{" ".join(words)}" is not a command. Usage: {USAGE}')


def read_lists(path: Path) -> tuple:
    """The lists' file read: (games, {loop: its values}, {limit of the report: its number}, whether to look at the
    memory), the values in the file's order. For example (['POWERBALL', 'OZLOTTO'], {'RADIUS_SHARE': [20, 60, 100],
    ...}, {'SECOND_CHOICES': 5, ...}, True).
    Refuses (Stopped) a part or a name that is missing or not known, an empty list, a value twice, and a word or number
    that a list may not hold, saying which."""
    reader = configparser.ConfigParser(interpolation=None)
    reader.optionxform = str                                            # the names are kept as they are written
    try:
        reader.read_string(pcf_database.text(path), str(path))
    except (OSError, TextRefused, configparser.Error) as fault:
        raise rules.Stopped(f'{path} cannot be read: {fault}. Put it right, or take it from Git.') from None
    parts = {PART_A: tuple(WORDS), PART_REPORT: LIMITS, PART_DIAGNOSTICS: (CHECK_MEMORY,)}
    for part in reader.sections():
        if part not in parts:
            raise rules.Stopped(f'{path} [{part}]: PCF knows no such part. Its parts are [{"], [".join(parts)}]. Put '
                                'its name right, or take it out with its lines.')
    for part, names in parts.items():
        there = set(reader[part]) if reader.has_section(part) else set()
        for name in sorted(there ^ set(names)):
            raise rules.Stopped(f'{path} [{part}] {name}: ' + (
                'PCF knows no such name. Take the line out.' if name in there else
                'this line is missing. Write it as the file in Git has it.'))
    lists = {}
    for name, known in WORDS.items():
        values = [value.strip() for value in reader[PART_A][name].split(',')]
        can = 'whole numbers from 1 to 100' if name == rules.SHARE else ', '.join(map(str, known))
        for value in values:
            if value not in map(str, known):
                raise rules.Stopped(f'{path} [{PART_A}] {name}: "{value}" is not a value it can have. It can have: '
                                    f'{can}.')
            if values.count(value) > 1:
                raise rules.Stopped(f'{path} [{PART_A}] {name}: "{value}" stands there twice. Take one out.')
        lists[name] = [next(one for one in known if str(one) == value) for value in values]
    limits = {}
    for name in LIMITS:
        value = reader[PART_REPORT][name].strip()
        if not value.isdecimal() or int(value) < 1:
            raise rules.Stopped(f'{path} [{PART_REPORT}] {name}: "{value}" is not a whole number from 1.')
        limits[name] = int(value)
    value = reader[PART_DIAGNOSTICS][CHECK_MEMORY].strip().upper()
    if value not in YES_OR_NO:
        raise rules.Stopped(f'{path} [{PART_DIAGNOSTICS}] {CHECK_MEMORY}: "{value}" is not a value it can have. It can '
                            f'have: {", ".join(YES_OR_NO)}.')
    return lists.pop(GAME), lists, limits, YES_OR_NO[value]


def program() -> str:
    """What makes the forecasts, for the run's row: the rules, and the fingerprints of the C file and of PCF's programs.
    For example 'PCF-1; pcf_flight.dll 0a1b2c3d4e5f6071; programs 8192a3b4c5d6e7f8'."""
    def print_of(*files) -> str:
        """The first 16 characters of the SHA-256 of some files."""
        return hashlib.sha256(b''.join(file.read_bytes() for file in files)).hexdigest()[:16]
    sources = sorted((*HERE.glob('pcf_*.py'), *HERE.glob('pcf_*.c'), *HERE.glob('pcf_*.sql')))
    return f'{rules.RULES}; {pcf_flight.FILE.name} {print_of(pcf_flight.FILE)}; programs {print_of(*sources)}'


def versions() -> str:
    """The versions that could change a last digit, for the run's row."""
    return (f'Python {platform.python_version()}, NumPy {np.__version__}, SQLite {sqlite3.sqlite_version}, '
            f'{platform.system()} {platform.machine()}')


def open_book(folder: Path, asked: Asked, source: pcf_source.Source, say) -> pcf_database.Book:
    """The database to go on with, held; a new one if there is none, or if the last one cannot be gone on with: a draw
    put right since, or other rules. Each FRESH start makes a new one with a seed of its own, unless the last was not
    finished. Says which it is."""
    fresh = asked.kind == FRESH
    seeds = {} if fresh else rules.SEEDS
    path = pcf_database.newest(folder, asked.mark, source.game)
    if path:
        book = pcf_database.Book(path, source.game, source.kind, fresh)
        try:
            why = book.why_another(source, seeds)
            if not why and fresh and book.last_draw() is not None and not book.unfinished():
                why = 'a fresh seed has a database of its own'
        except BaseException:
            book.close()
            raise
        if not why:
            if fresh:
                say(f'{source.game}: the last fresh start was not finished. It is gone on with, with the seed it has.')
            return book
        book.close()
        say(f'{source.game}: {path.name} is left as it is: {why}. A new database is begun beside it.')
    else:
        say(f'{source.game}: there is no database of this kind in {folder} yet. One is begun.')
    if fresh:
        seeds = {rules.FRESH_SEED: (date_and_time(), secrets.token_hex(FRESH_BYTES).upper())}
    path = folder / f'{pcf_database.SINGLE_NAME}_{asked.mark}{source.game}_{db_build.stamp_now()}.sqlite'
    pcf_database.begin(path, source, seeds, fresh)
    return pcf_database.Book(path, source.game, source.kind, fresh)


def progress(say, began: float, done: int, whole: int, words: str) -> None:
    """One line for one finished piece of work, with the time gone, the time left and when it should end.
    began: when the work began, by time.monotonic().  done, whole: pieces.  words: which piece it was."""
    gone = time.monotonic() - began
    left = gone / done * (whole - done)
    clock = [str(timedelta(seconds=round(seconds))).rjust(8, '0') for seconds in (gone, left)]
    ends = (datetime.now() + timedelta(seconds=left)).strftime('%H:%M:%S')
    say(f'Completed={done:,}/{whole:,} ({100 * done / whole:.2f}%) Elapsed={clock[0]} Remaining={clock[1]} ETA={ends} '
        f'{words}')


def make(books: dict, sources: dict, missing: dict, runs: dict, settings, memory: pcf_memory.Memory, say) -> None:
    """Forecast every draw that has something missing, one game after the other, and write each as it comes, in order.
    books, sources, missing, runs: for each game its Book, its Source, {draw: recipes missing} and its run's number.
    memory: looks at the memory after each draw, if he wants it.
    Refuses (Stopped) what the rules refuse; a worker's failure passes through (PoolFatal)."""
    whole, done, began = sum(map(len, missing.values())), 0, time.monotonic()
    count, record = settings.worker_count, []
    plan, _ = processor_layout.announce(settings, count, say, MOST_WORKERS)
    with Workers(count, say=say, placement=plan, record=record) as workers:
        processor_layout.say_applied(say, plan, record, count, True)
        for game, its in missing.items():
            book = books[game]
            workers.share(pcf_draw.shared_name(game), book.shared(sources[game]))
            tasks = (memory.task('pcf_draw', 'work', book.task(game, draw, recipes), f'{game} {draw}')
                     for draw, recipes in its.items())
            with contextlib.closing(workers.run(tasks, f'PCF {game}', len(its))) as replies:
                for (draw, recipes), (_, reply) in zip(its.items(), replies, strict=True):
                    if not reply.ok:
                        raise rules.Stopped(reply.error_text if reply.error_type == rules.Stopped.__name__ else (
                            f'{game} {draw} could not be worked out. Tell Claude:\n{reply.error_trace}'))
                    book.write(runs[game], draw, memory.taken(reply.value))
                    memory.look()
                    done += 1
                    progress(say, began, done, whole, f'Game={game} Draw={draw} Predictions={len(recipes):,} '
                                                      f'File={book.path.stat().st_size / 1e6:,.0f}MB')
            workers.drop(pcf_draw.shared_name(game))


def run(asked: Asked, tree_folder: Path, say, screen) -> None:
    """The whole of a start: read, see what is new, make it, score, check, report. screen: gives what was said so far.
    Refuses (Stopped, and what the project's own readers refuse) with nothing half written."""
    settings = read_settings(Path(tree_folder))
    say(f'The {settings.role} tree at {settings.tree_root}. Nothing is written in it.')
    games, lists, limits, check_memory = read_lists(LISTS)
    memory = pcf_memory.Memory(check_memory)
    folder = experiment_folder(settings, EXPERIMENT_FOLDER) / FOLDER_OF_A
    if asked.kind == REPORT:
        report_again(asked, games, folder, limits, memory, say, screen)
        return
    rules.check_random_numbers()
    pcf_flight.check_flight()
    if asked.kind == INVENTED:
        folder /= INVENTED_FOLDER
    folder.mkdir(parents=True, exist_ok=True)
    if asked.kind == FRESH:
        lists[rules.SEED] = [rules.FRESH_SEED]
    sources = {game: pcf_source.invented(game, asked.number) if asked.kind == INVENTED
               else pcf_source.real(game, settings.tree_root) for game in games}   # all, before anything is made
    books = {}
    try:
        for game, source in sources.items():
            say(f'{game}: draws {source.first} to {source.last}, from {source.words}'
                + ('. INVENTED: pure chance.' if asked.kind == INVENTED else '.'))
            books[game] = open_book(folder, asked, source, say)
        if go_on(books, sources, lists, settings, memory, say):
            report([(book.path, book.base) for book in books.values()], folder, limits, memory, say, screen)
            for book in books.values():
                book.finish()
    finally:
        for book in books.values():
            book.close()


def go_on(books: dict, sources: dict, lists: dict, settings, memory: pcf_memory.Memory, say) -> bool:
    """Make what is new in the databases that are open, score it and check it. Returns whether there was anything new.
    Refuses (Stopped) if a check finds something: the run then stays unfinished, and the next start says it again."""
    new = {game: book.news(lists, sources[game]) for game, book in books.items()}
    for game, its in new.items():
        say(f'{game}: {books[game].path}')
        say(f'{game}: ' + ('; '.join(its) + '.' if its else 'nothing new.'))
    books = {game: book for game, book in books.items() if new[game]}
    if not books:
        say('Nothing new: every prediction that the lists ask for is there, and every ticket of a known draw has its '
            'score.')
        return False
    missing = {game: book.missing(lists, sources[game].last) for game, book in books.items()}
    runs = {game: book.begin_run(lists, sources[game], program(), versions(), settings.worker_count)
            for game, book in books.items()}
    if any(missing.values()):
        make(books, sources, missing, {game: run for game, (run, _) in runs.items()}, settings, memory, say)
    for game, book in books.items():
        run, again = runs[game]
        with book.whole():
            scored = book.write_scores(run, sources[game])
        say(f'{game}: {scored + again:,} tickets scored' + (f', {again:,} of them again' if again else '')
            + '. Now its work is checked.')
    faults = {game: book.faults(lists) for game, book in books.items()}
    for game, found in faults.items():
        for number, name, words, rows in found:
            say(f'{game}: CHECK {name}, run {number}: NOT SO: {words}. At fault, the first of them: {rows}')
    if any(faults.values()):
        raise rules.Stopped('The work does not fit together: see the checks above. The run is not finished, and no '
                            'page is made. Nothing was removed. Tell Claude. Once the cause is known, move that '
                            'database aside and start again: all of it can be made again.')
    for game, book in books.items():
        say(f'{game}: every check is sound. {book.path.name}: {book.path.stat().st_size / 1e6:,.0f} MB, '
            f'{book.one("SELECT COUNT(*) FROM prediction"):,} predictions.')
    return True


def report(databases: list, folder: Path, limits: dict, memory: pcf_memory.Memory, say, screen) -> None:
    """Make the report of some databases, one for each game, and say where it is. databases: [(path, open database),
    ...].  folder: where its folder for reports lies.  memory: what was seen of it is said when the page and the text
    are made, so that the ZIP has it too."""
    def said() -> list:
        """All that the screen said, the memory at the end."""
        for line in memory.lines():
            say(line)
        return screen()
    say('Now the report: up to a minute for each game.')
    path = pcf_report.make(databases, folder, limits, said, memory.look)
    say(f'REPORT: {path}, {path.stat().st_size / 1e3:,.0f} KB. Open it, and in it the page that ends in .html.')


def report_again(asked: Asked, games: list, folder: Path, limits: dict, memory: pcf_memory.Memory, say,
                 screen) -> None:
    """REPORT: make the report again from the newest real database of each game on the lists, or from the one he named;
    of that one it is looked at only that it is A's and finished, since he chose it himself.
    Nothing is forecast or scored, the databases are only read, and their checks are not made again: a database is
    finished only when they were sound. Refuses (Stopped) where there is none, and one that is not finished."""
    if asked.file:
        places = Path(asked.file), folder / asked.file, folder / INVENTED_FOLDER / asked.file
        found = {path: None for path in places if path.is_file()}
        if not found:
            raise rules.Stopped(f'There is no file {asked.file}. Give a database\'s whole path, in quotes if it has '
                                f'spaces, or the name of one that lies in {folder}')
        found = dict(list(found.items())[:1])
    else:
        found = {}
        for game in games:
            path = pcf_database.newest(folder, '', game) if folder.is_dir() else None
            if not path:
                raise rules.Stopped(f'There is no real database of {game} in {folder} yet. PCF_A.bat REAL makes it.')
            found[path] = [pcf_database.SINGLE, game, pcf_source.REAL, pcf_database.FIVE]
    databases = []
    try:
        for path, wanted in found.items():
            base, facts = pcf_database.to_read(path, wanted)
            databases.append((path, base))
            say(f'{facts["exp_game"]}: {path}, {facts["exp_kind"]} draws, '
                + ('the five seeds.' if facts['exp_seeds'] == pcf_database.FIVE else 'one fresh seed.'))
        report(databases, databases[0][0].parent, limits, memory, say, screen)
    finally:
        for _, base in databases:
            base.close()


def say_line(line: str) -> None:
    """Print one line at once."""
    print(line, flush=True)


def main(words: list, tree_folder: Path = db_build.TREE_ROOT, say=say_line) -> int:
    """Run the command. words: what follows PCF_A.bat.  tree_folder: the tree (the tests give an invented one).
    say: what prints a line. Returns 0 when all is done or nothing is new, 2 when it is not; what was finished before a
    refusal or a stop stays, and the next start goes on from there."""
    clock, code, said = Clock(), EXIT_NOT_DONE, []

    def tell(line: str) -> None:
        """Say a line, and keep it for the report's ZIP."""
        said.append(line)
        say(line)
    try:
        asked = asked_of(words)
        tell(f'PCF_A - START - probabilistic capture fields, the single prediction, {" ".join(words)}. Started '
             f'{clock.started}.')
        run(asked, tree_folder, tell, lambda: said)
        code = EXIT_DONE
    except KeyboardInterrupt:
        tell('STOPPED with Ctrl+C. Every draw that was finished stays. Start the same command again to go on.')
    except PoolFatal as fault:
        tell(f'NOT DONE: the workers failed: {fault} Every draw that was finished stays. Start the same command again.')
    except (rules.Stopped, SettingsRefused, TextRefused, db_checks.ChecksRefused, sqlite3.Error, OSError) as fault:
        for line in db_build.wrapped([f'NOT DONE: {str(fault).rstrip(".")}.']):
            tell(line)
    tell(f'{clock.words()}\nPCF_A - END' + ('' if code == EXIT_DONE else ' - NOT DONE: see above.'))
    return code


if __name__ == '__main__':
    set_up_standard_streams()
    sys.exit(main(sys.argv[1:]))
