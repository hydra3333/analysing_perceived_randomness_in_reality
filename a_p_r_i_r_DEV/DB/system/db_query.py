"""DB_QUERY: run a file of the owner's SQL against a results database, and print the answer or save it as a CSV.

What this file is for
    DB_QUERY.bat <database> my_query.sql [--readonly] [--csv out.csv] [--memory [--save | --save-as new.sqlite]]
    starts this file with the tree's own Python. The SQL may ask, and may create, fill and change the owner's own
    tables; loading his saved work into a newer build is this command with that file (DB_SAVE.bat ... MINE).

    All or nothing, for the database. The tool begins one transaction, runs the file's statements one by one inside
    it, and ends it. While they run, SQLite is told to refuse any statement that would begin, commit or roll back a
    transaction, set a savepoint, attach or detach a database, or change a setting that cannot change inside a
    transaction. Before the commit no row may refer to a parent that is not there, and each view the file itself made
    is tried. On any fault up to there everything is undone and the database is as it was. Once the commit is made the
    work is kept, whatever fails afterwards, and every message from then on says so: what is so is known at each step
    (Progress) and never assumed. A view of the owner's that the file
    did not make is not tried: an unfinished experiment elsewhere stops nothing.
    What this catches is what SQLite can see. A supplied table that keeps its names and changes its meaning in a
    later definition passes; the definition's version is how that is seen.

    --csv writes the answer of the one statement that returns rows. It goes to a temporary file, written and closed
    before the commit, which gets its name only after it. It replaces only an earlier file whose name ends .csv, and
    never the database or the SQL file. --readonly is for SQL one did not write, after reading it; it is not a
    sandbox. --memory works on a copy in memory, kept only with --save or --save-as and only when every statement
    succeeded.

    The screen shows when the run started and ended and how long it took, and the time of each statement (the owner's
    request, decision log entries 1446 and 1447): on the screen only, never in a CSV file or a database.

Which part of the specification it carries out
    doc/Predictive_Randomness_R052_Delivery_And_Working_Design_v0_8.md (RAT-193), section 4, command 2;
    doc/Predictive_Randomness_R052_Model_And_Loader_Design_v0_8.md (RAT-193), section 8 (loading saved work).

Which of the project's own modules it uses
    db_build                      TREE_ROOT, stamp_now, wrapped
    db_session                    connect, save, save_as, refuse_name; DatabaseRefused
    db_times                      the start, the end and the elapsed time, of the run and of each statement
    research.windows_text         set_up_standard_streams

What uses it
    DB/DB_QUERY.bat, db_save.py (the CSV's form), and the tests.
"""
from __future__ import annotations

import argparse
import os
import re
import sqlite3
import sys
import time
from dataclasses import dataclass
from pathlib import Path

# DB/system goes at the front of Python's import path; db_build then puts the tree's two code folders there.
SYSTEM_FOLDER = Path(__file__).resolve().parent
if str(SYSTEM_FOLDER) not in sys.path:
    sys.path.insert(0, str(SYSTEM_FOLDER))

import db_build                                             # noqa: E402
import db_session                                           # noqa: E402
import db_times                                             # noqa: E402
from db_session import DatabaseRefused                      # noqa: E402

USAGE = ('DB_QUERY.bat <database> my_query.sql [--readonly] [--csv out.csv] [--memory [--save | --save-as '
         'new.sqlite]]')
# What the authoriser refuses while the file's statements run: the action, and what it is in words.
REFUSED_ACTIONS = {sqlite3.SQLITE_TRANSACTION: 'begins, commits or rolls back a transaction',
                   sqlite3.SQLITE_SAVEPOINT: 'sets, releases or rolls back to a savepoint',
                   sqlite3.SQLITE_ATTACH: 'attaches another database (or is a VACUUM)',
                   sqlite3.SQLITE_DETACH: 'detaches a database'}
# The settings SQLite cannot change inside a transaction (it refuses, or passes over the change without a word); and
# the one that would undo --readonly in memory.
FIXED_SETTINGS = ('foreign_keys', 'journal_mode', 'synchronous', 'page_size', 'auto_vacuum', 'encoding', 'temp_store',
                  'locking_mode')
READONLY_SETTING = 'query_only'
# What may stand before a statement: blank space and comments.
BEFORE_A_STATEMENT = re.compile(r'(?:\s+|--[^\n]*(?:\n|\Z)|/\*.*?(?:\*/|\Z))*', re.DOTALL)
# How many rows are read at a time, and how many of the first set the widths of a printed table's columns.
ROWS_AT_A_TIME = 1000
# How a missing value (SQL's NULL) is shown on the screen, and the ending of the one kind of file --csv may replace.
NULL_SHOWN, CSV_ENDING = 'NULL', '.csv'
# How often a long statement looks for Ctrl+C, in steps of SQLite's own machine.
STEPS_BETWEEN_LOOKS = 200_000
# The stages of a run: its statements are being run; the commit is being made; it is made; a save from memory is being
# made; it is made.
RUNNING, COMMITTING, COMMITTED, SAVING, SAVED = 'RUNNING', 'COMMITTING', 'COMMITTED', 'SAVING', 'SAVED'
# A file of more statements than this (his saved work has one for every row) shows the time only of those that return
# rows or take SLOW_SECONDS or more.
EACH_TIMED, SLOW_SECONDS = 100, 1.0
# The most of a statement's own words quoted in a message.
WORDS_QUOTED = 70
# What is so whenever the file was not run whole.
NOTHING_KEPT = 'Nothing of the file was kept: the database is as it was before.'
# Exit codes: done; refused before anything was run; a fault, and nothing kept; the file was run whole and something
# after it failed, or was cut off (naming the CSV, saving from memory, a message), or it cannot be told whether it was.
EXIT_DONE, EXIT_REFUSED, EXIT_FAILED, EXIT_PART = 0, 2, 3, 4


class QueryFailed(Exception):
    """The file could not be run whole. The words say which statement, what was found and what to do; nothing of the
    file has been kept."""


@dataclass(frozen=True)
class Statement:
    """One statement of a file. number: its place in the file, from 1.  line: the line it begins on.  text: it."""
    number: int
    line: int
    text: str

    def named(self) -> str:
        """The statement in a message, for example 'statement 3 (line 12: "INSERT INTO my_notes VALUES (1)")'."""
        words = ' '.join(self.text.split())
        shown = words if len(words) <= WORDS_QUOTED else words[:WORDS_QUOTED] + '...'
        return f'statement {self.number} (line {self.line}: "{shown}")'


@dataclass
class Progress:
    """How far a run has come, so that whatever ends it, what is said is what is so.

    in_memory: whether the work is on a copy in memory.  changed: whether the file changed anything, once it has been
    run whole.  stage: one of those below, moved on before each step that cannot be undone and again after it.
    path: the file that holds a finished save; before that, the new file asked for by --save-as.
    """
    in_memory: bool = False
    changed: bool = False
    stage: str = RUNNING
    path: Path | None = None

    def words(self) -> str:
        """What is so now, and whether the file may be run again, for the message of an ending that was not the
        ordinary one."""
        again = (' Do not run the file again before you have looked: its changes would be made a second time.'
                 if self.changed else '')
        if self.stage == RUNNING:
            return NOTHING_KEPT
        if self.stage == COMMITTING:
            return ('It was stopped just as the work was being kept, and cannot tell whether it was. Look in the '
                    'database before you run the file again: its changes may be there.' if not self.in_memory else
                    NOTHING_KEPT)
        if self.stage == SAVED:
            return f'The file was run whole, and the work is SAVED in {self.path}.{again}'
        if self.stage == SAVING:
            return ('The file was run whole in memory, and the command was stopped while it was being saved. The '
                    'database it came from is whole, with the work in it or without it. Look there, and '
                    + (f'for {self.path}' if self.path else 'for a new file beside it')
                    + ', before you run the file again.')
        if self.in_memory:
            return ('The file was run whole in memory, and nothing was saved: the database file is as it was before. '
                    'The work in memory is gone with this command.')
        if not self.changed:
            return 'The file was run whole. It changed nothing in the database.'
        return f'The file was run whole, and its changes ARE KEPT in the database.{again}'


def text_of_sql(path: Path) -> str:
    """The text of the owner's SQL file, its line endings untouched (a line end inside a quoted text is part of it).

    UTF-8, with or without the signature an editor may put first. Refuses (DatabaseRefused) a file that is not
    there, cannot be read, is not UTF-8, or holds a NUL character, at which SQLite would stop reading.
    """
    try:
        text = path.read_bytes().decode('utf-8-sig')
    except UnicodeDecodeError as fault:
        raise DatabaseRefused(f'{path} is not UTF-8 text at byte {fault.start + 1}. Save it as UTF-8 and run the '
                              f'command again.') from None
    except OSError as fault:
        raise DatabaseRefused(f'the SQL file {path} cannot be read ({type(fault).__name__}: {fault}).') from None
    if '\0' in text:
        raise DatabaseRefused(f'{path} holds a NUL character on line {text.count(chr(10), 0, text.index(chr(0))) + 1}, '
                              f'which no SQL file may (it may be saved as UTF-16). Save it as UTF-8 and run the '
                              f'command again.')
    return text


def statements_of(text: str) -> list:
    """A file's statements in order, as Statements, without the blank space and comments before each. Where one ends
    is SQLite's own rule, so a semicolon in a quoted text, a comment or a trigger's body ends nothing. The last may
    lack its semicolon."""
    found, start, line = [], 0, 1
    while True:
        begins = BEFORE_A_STATEMENT.match(text, start).end()
        line += text.count('\n', start, begins)
        if begins == len(text):
            return found
        end = text.find(';', begins)
        while end != -1 and not sqlite3.complete_statement(text[begins:end + 1]):
            end = text.find(';', end + 1)
        end = len(text) if end == -1 else end + 1
        if text[begins:end] != ';':
            found.append(Statement(len(found) + 1, line, text[begins:end]))
        line += text.count('\n', begins, end)
        start = end


def quoted_name(name: str) -> str:
    """A name as SQL writes it, whatever is in it: my table becomes "my table"."""
    return '"' + name.replace('"', '""') + '"'


def csv_field(value) -> str:
    """One value as a CSV field: a text quoted, a number not, NULL an empty field (so that NULL and an empty text can
    be told apart), a blob as the quoted text X'..' of its bytes."""
    if value is None:
        return ''
    if isinstance(value, bytes):
        value = f"X'{value.hex().upper()}'"
    return '"' + value.replace('"', '""') + '"' if isinstance(value, str) else repr(value)


def csv_line(values) -> bytes:
    """One line of a CSV file: UTF-8, ending CRLF."""
    return (','.join(csv_field(value) for value in values) + '\r\n').encode('utf-8', 'backslashreplace')


def shown(value) -> str:
    """A value as the screen shows it: NULL as a word, a blob as X'..', a text with its control characters written
    out, so that every row is one line."""
    if value is None:
        return NULL_SHOWN
    if isinstance(value, bytes):
        return f"X'{value.hex().upper()}'"
    if isinstance(value, str) and not value.isprintable():
        return ''.join(letter if letter.isprintable() else letter.encode('unicode_escape').decode('ascii')
                       for letter in value)
    return str(value)


def print_answer(names: list, answer) -> None:
    """Print a statement's rows as a table, a part at a time. The first rows set the columns' widths; a longer value
    further down stands out of its column and is never cut. Numbers are set to the right."""
    rows, widths, count = answer.fetchmany(ROWS_AT_A_TIME), None, 0
    while widths is None or rows:
        cells = [[shown(value) for value in row] for row in rows]
        if widths is None:
            widths = [max(map(len, column)) for column in zip(names, *cells)]
            rule = '+' + '+'.join('-' * (width + 2) for width in widths) + '+'
            print(rule)
            print('|' + '|'.join(f' {name:<{width}} ' for name, width in zip(names, widths)) + '|')
            print(rule)
        for row, words in zip(rows, cells):
            print('|' + '|'.join(f' {word:>{width}} ' if isinstance(value, (int, float)) else f' {word:<{width}} '
                                 for value, word, width in zip(row, words, widths)) + '|')
        count += len(rows)
        rows = answer.fetchmany(ROWS_AT_A_TIME) if rows else rows
    print(rule)
    print(f'{count:,} row{"" if count == 1 else "s"}')


def write_answer(names: list, answer, file) -> int:
    """Write a statement's rows to an open CSV file, its headings first. Returns how many rows."""
    file.write(csv_line(names))
    count = 0
    for row in answer:
        file.write(csv_line(row))
        count += 1
    return count


class Refuser:
    """SQLite's authoriser while the file's statements run: it refuses what would end or leave the one transaction,
    and remembers why, for the message; and it notes each view the file makes. readonly: whether the setting that
    keeps a copy in memory unchanged is fixed too."""

    def __init__(self, readonly: bool) -> None:
        self.why = None
        self.views_made = set()
        self.fixed = FIXED_SETTINGS + ((READONLY_SETTING,) if readonly else ())

    def __call__(self, action, first, second, _schema, _within) -> int:
        """SQLite asks before each thing a statement would do. first, second: for a PRAGMA, its name and value; for a
        new view, its name. (A view that lasts only for the connection is another action, and is not noted.)"""
        if action == sqlite3.SQLITE_CREATE_VIEW:
            self.views_made.add(first.lower())
        why = REFUSED_ACTIONS.get(action)
        if action == sqlite3.SQLITE_PRAGMA and second is not None and first.lower() in self.fixed:
            why = f'changes the setting {first.lower()}'
        if why is None:
            return sqlite3.SQLITE_OK
        self.why = why
        return sqlite3.SQLITE_DENY


def say_time(statement: Statement, seconds: float, returned_rows: bool, how_many: int) -> None:
    """Show how long one statement took, its answer printed or written among it; in a file of how_many statements,
    more than EACH_TIMED, only where it returned rows or took SLOW_SECONDS."""
    if returned_rows or how_many <= EACH_TIMED or seconds >= SLOW_SECONDS:
        print(f'  statement {statement.number}: elapsed {db_times.elapsed(seconds)}', flush=True)


def run_statements(database, statements: list, readonly: bool, csv_file) -> set:
    """Run a file's statements in the transaction already begun, printing each answer, or writing the one answer to
    csv_file where it is given, and each one's time. Returns the names of the views the file made, in lower case.
    Refuses (QueryFailed)."""
    refuser, answers = Refuser(readonly), 0
    database.set_authorizer(refuser)
    try:
        for statement in statements:
            began = time.monotonic()
            try:
                answer = database.execute(statement.text)
                if answer.description is None:
                    say_time(statement, time.monotonic() - began, False, len(statements))
                    continue
                answers += 1
                names = [column[0] for column in answer.description]
                if csv_file is None:
                    print_answer(names, answer)
                elif answers == 1:
                    print(f'{write_answer(names, answer, csv_file):,} rows for the CSV file')
                else:
                    raise QueryFailed(f'{statement.named()} is a second statement that returns rows, and --csv takes '
                                      f'the answer of exactly one.')
                say_time(statement, time.monotonic() - began, True, len(statements))
            except sqlite3.Error as fault:
                if getattr(fault, 'sqlite_errorcode', None) == sqlite3.SQLITE_INTERRUPT:
                    raise KeyboardInterrupt from None       # Ctrl+C, seen by the look a long statement takes
                if refuser.why is not None:
                    raise QueryFailed(f'{statement.named()} {refuser.why}. DB_QUERY runs the whole file in one '
                                      f'transaction of its own, so that it is kept whole or not at all, and refuses '
                                      f'that. Take it out of the file, or do that work in the shell (DB_OPEN.bat) or '
                                      f'in a script (DB_PYTHON.bat).') from None
                raise QueryFailed(f'{statement.named()}: SQLite says "{fault}".') from None
    finally:
        database.set_authorizer(None)
    if csv_file is not None and answers == 0:
        raise QueryFailed('--csv takes the answer of exactly one statement that returns rows, and no statement of the '
                          'file returned any.')
    return refuser.views_made


def check_before_commit(database, views_made: set) -> None:
    """What must hold before the commit where the file changed something: no row refers to a parent that is not there,
    and each view the file made, and left there, can be used here. (A view made again word for word is one the file
    made: what it reads may have changed.) Refuses (QueryFailed), naming the table or the view."""
    broken = database.execute('PRAGMA foreign_key_check').fetchone()
    if broken is not None:
        raise QueryFailed(f'a row of the table {broken[0]} (rowid {broken[1]}) refers to a row of {broken[2]} that is '
                          f'not there, for example a variant since retired. Put that right in the file and run it '
                          f'again.')
    for name, in database.execute("SELECT name FROM main.sqlite_master WHERE type = 'view'").fetchall():
        if name.lower() not in views_made:
            continue
        try:
            database.execute(f'SELECT * FROM main.{quoted_name(name)} LIMIT 0')
        except sqlite3.Error as fault:
            raise QueryFailed(f'the view {name}, which the file makes, cannot be used in this database: SQLite says '
                              f'"{fault}". It may name a table or a field that this build does not have.') from None


def state_of(database) -> tuple:
    """What moves when a database is changed on this connection: its count of rows changed, and its schema's own
    number."""
    return database.total_changes, database.execute('PRAGMA schema_version').fetchone()[0]


def run_file(database, statements: list, readonly: bool, progress: Progress, csv_file=None) -> None:
    """Run a file's statements all or nothing: one transaction that this begins and ends.

    database: a Session with no transaction of Python's own (isolation_level None).  statements: statements_of's.
    progress: moved on here; its changed says at the end whether the file changed anything.
    csv_file: an open file for the one answer, closed here before the commit; or None to print every answer.
    Says what was done. Refuses (QueryFailed) on any fault up to the commit, with everything undone. What ends it
    after the commit (Ctrl+C, a screen that cannot be written to) passes through, and progress says what is kept.
    """
    database.set_progress_handler(lambda: 0, STEPS_BETWEEN_LOOKS)   # Python then sees a Ctrl+C in a long statement
    try:
        database.execute('BEGIN')
        before = state_of(database)
        views_made = run_statements(database, statements, readonly, csv_file)
        after = state_of(database)
        if after != before:
            check_before_commit(database, views_made)
        if csv_file is not None:
            csv_file.flush()
            os.fsync(csv_file.fileno())
            csv_file.close()                # whatever closing can find wrong is found while all can still be undone
        progress.changed, progress.stage = after != before, COMMITTING
        database.execute('COMMIT')
        progress.stage = COMMITTED
    except BaseException as fault:
        undone = database.in_transaction
        if undone:
            database.execute('ROLLBACK')
        if undone or isinstance(fault, sqlite3.Error):
            progress.stage = RUNNING        # the commit was never made, or SQLite refused it: all of it is undone
        if isinstance(fault, sqlite3.Error):
            raise QueryFailed(f'the work could not be kept: SQLite says "{fault}".') from None
        if isinstance(fault, OSError):
            raise QueryFailed(f'the answer could not be written: {type(fault).__name__}: {fault}.') from None
        raise
    said = f'{len(statements)} statement{"" if len(statements) == 1 else "s"} run'
    if not progress.changed:
        print(f'{said}; nothing in the database was changed.')
        return
    print(f'{said} whole; rows added, changed or removed: {after[0] - before[0]:,}'
          + ('; tables, views or other objects made, changed or dropped.' if after[1] != before[1] else '.'))


def same_file(first: Path, second: Path) -> bool:
    """True if two paths are one file, whatever they are called."""
    try:
        return os.path.samefile(first, second)
    except OSError:
        return False


def check_csv_name(path: Path, database_path: Path, sql_path: Path) -> None:
    """Refuse (DatabaseRefused) a --csv name that is the database or the SQL file, under any name; any other existing
    file whose name does not end .csv, or that is no ordinary file; and a name whose folder is not there."""
    for other, what in ((database_path, 'the database'), (sql_path, 'the SQL file')):
        if same_file(path, other):
            raise DatabaseRefused(f'--csv {path} is {what} itself, and is not written over. Give another name.')
    if os.path.lexists(path) and not (path.is_file() and path.name.lower().endswith(CSV_ENDING)):
        raise DatabaseRefused(f'--csv {path} is already there and is not a file whose name ends {CSV_ENDING}, so it is '
                              f'not written over. Give another name.')
    if not path.parent.is_dir():
        raise DatabaseRefused(f'there is no folder {path.parent} to write {path.name} in.')


def run_to_csv(database, statements: list, readonly: bool, progress: Progress, path: Path, sql_path: Path) -> int:
    """Run a file with its one answer saved as a CSV. Returns the exit code. The answer is written to a temporary file
    before the commit and gets its name after it. Refuses (QueryFailed) up to the commit, with no temporary file left
    and nothing kept."""
    working = path.with_name(f'{path.name}.{db_build.stamp_now()}.writing')
    try:
        file = open(working, 'xb')
    except OSError as fault:
        raise QueryFailed(f'the answer could not be written to {working}: {type(fault).__name__}: {fault}.') from None
    try:
        with file:
            run_file(database, statements, readonly, progress, file)
    except BaseException:
        if progress.stage == RUNNING:
            working.unlink(missing_ok=True)
        else:
            print(f'The answer is whole, in {working}.')
        raise
    try:
        check_csv_name(path, database.found.path, sql_path)         # once more: it may have come since the start
        os.replace(working, path)
    except (OSError, DatabaseRefused) as fault:
        kept = ('' if not progress.changed else ' What the file changed is in memory still, and is kept only by a save '
                'below.' if progress.in_memory else ' What the file changed in the database IS KEPT, so do not run it '
                'again to get the answer: give this file its name by hand.')
        for line in db_build.wrapped([f'THE ANSWER IS NOT IN {path}: it could not be given that name ({fault}). The '
                                      f'answer is whole, in {working}.{kept}']):
            print(line)
        return EXIT_PART
    print(f'SAVED: the answer is in {path}.')
    return EXIT_DONE


def arguments_of(words: list) -> argparse.Namespace:
    """The command line read: database, sql, readonly, csv, memory, save, save_as. Refuses (DatabaseRefused) words it
    does not know, and options that do not go together."""
    def refuse(message):
        """argparse's own ending, made this program's refusal."""
        raise DatabaseRefused(f'{message}. Usage: {USAGE}')

    reader = argparse.ArgumentParser(add_help=False, allow_abbrev=False)
    reader.error = refuse
    reader.add_argument('database')
    reader.add_argument('sql')
    for name in ('--readonly', '--memory', '--save'):
        reader.add_argument(name, action='store_true')
    reader.add_argument('--csv')
    reader.add_argument('--save-as')
    asked = reader.parse_args(words)
    saves = [name for name, given in (('--save', asked.save), ('--save-as', asked.save_as is not None)) if given]
    if len(saves) > 1:
        refuse('--save and --save-as are given together: choose one')
    if saves and asked.readonly:
        refuse(f'{saves[0]} is refused with --readonly: nothing can have changed')
    if saves and not asked.memory:
        refuse(f'{saves[0]} is for work done in memory: give --memory with it. Without --memory, what the file does is '
               f'kept in the database itself')
    return asked


def main(words: list, tree_folder: Path = db_build.TREE_ROOT) -> int:
    """Run the command. words: what follows DB_QUERY.bat.  tree_folder: the tree (the tests give an invented one).
    Returns the exit code: 0 done; 2 refused before anything was run; 3 a fault, and nothing kept; 4 the file was run
    whole and what came after it (naming the CSV, the save from memory, a message) failed or was cut off, or it
    cannot be told whether it was run whole: the screen says which."""
    database, progress, clock = None, Progress(), db_times.Clock()
    try:
        asked = arguments_of(words)
        sql_path = Path(os.path.abspath(asked.sql))
        statements = statements_of(text_of_sql(sql_path))
        if not statements:
            raise DatabaseRefused(f'{sql_path} holds no SQL statement.')
        save_path = Path(os.path.abspath(asked.save_as)) if asked.save_as is not None else None
        csv_path = Path(os.path.abspath(asked.csv)) if asked.csv is not None else None
        if save_path is not None:
            if save_path == csv_path:
                raise DatabaseRefused(f'--csv and --save-as both name {save_path}. Give two names.')
            db_session.refuse_name(save_path, database=True)
        database = db_session.connect(asked.database, memory=asked.memory, readonly=asked.readonly,
                                      isolation_level=None, tree_folder=tree_folder)
        if csv_path is not None:
            check_csv_name(csv_path, database.found.path, sql_path)
        print(f'DB_QUERY - START - {sql_path}')
        print(f'Started {clock.started}.', flush=True)
        progress.in_memory, code = asked.memory, EXIT_DONE
        if csv_path is not None:
            code = run_to_csv(database, statements, asked.readonly, progress, csv_path, sql_path)
        else:
            run_file(database, statements, asked.readonly, progress)
        if asked.memory:
            code = max(code, keep_from_memory(database, asked, save_path, progress))
        print(clock.words())
        print('DB_QUERY - END - ' + ('done.' if code == EXIT_DONE else 'NOT ALL DONE: see above.'))
        return code
    except DatabaseRefused as refusal:
        print(f'REFUSED: {refusal}')
        return EXIT_REFUSED
    except QueryFailed as failure:
        for line in db_build.wrapped([f'DB_QUERY - END - NOT DONE: {failure}', NOTHING_KEPT, clock.words()]):
            print(line)
        return EXIT_FAILED
    except (KeyboardInterrupt, OSError) as ending:
        why = ('STOPPED by Ctrl+C.' if isinstance(ending, KeyboardInterrupt) else
               f'STOPPED by a fault: {type(ending).__name__}: {ending}.')
        for line in db_build.wrapped([f'DB_QUERY - END - {why}', progress.words(), clock.words()]):
            print(line)
        return EXIT_FAILED if progress.words() == NOTHING_KEPT else EXIT_PART
    finally:
        if database is not None:
            database.close()


def keep_from_memory(database, asked, save_path: Path | None, progress: Progress) -> int:
    """After a file run whole in memory: save as asked, or say that what it changed was not kept. Returns the exit
    code."""
    try:
        if asked.save or save_path is not None:
            progress.stage, progress.path = SAVING, save_path
            try:
                if asked.save:
                    db_session.save(database)
                else:
                    db_session.save_as(database, save_path)
            finally:                            # whatever ended it: once the file is in its place, the work is saved
                if database.saved is not None:
                    progress.stage, progress.path = SAVED, database.saved
        elif progress.changed:
            print('The work was done in memory, and what it changed was NOT KEPT: neither --save nor --save-as was '
                  'given.')
    except DatabaseRefused as refusal:
        for line in db_build.wrapped([f'NOT SAVED: {refusal}', 'The work done in memory is gone with this command. Run '
                                      'it again when that is put right.']):
            print(line)
        return EXIT_PART
    return EXIT_DONE


if __name__ == '__main__':
    from research.windows_text import set_up_standard_streams
    set_up_standard_streams()
    sys.exit(main(sys.argv[1:]))
