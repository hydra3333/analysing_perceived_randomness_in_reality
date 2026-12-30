"""DB_SAVE: back up a results database's schema, one table, everything, or the owner's own work alone.

What this file is for
    DB_SAVE.bat <database> SCHEMA | TABLE <name> | ALL | MINE [<file to write>] starts this file with the tree's own
    Python. It reads the database and writes one new file; it never writes over a file, and changes nothing.
        SCHEMA         an .sql file that makes the same empty database
        TABLE <name>   the rows of one table (or view) as a CSV, its headings first
        ALL            the whole database as a second file, sound and consistent even while it is in use
        MINE           the owner's own work as an .sql file: his tables, their rows, his indexes, views and triggers
    His work is every object the build did not make: the database carries the list of those it did
    (supplied_object). The file of MINE goes into a newer build with DB_QUERY.bat <the new one> <that file>, which
    keeps it whole or not at all.

    Each value is written so that it reads back the same: NULL, an empty text, quotes, line ends, blobs, large whole
    numbers, infinite values, and decimals, each of which is tried against SQLite as it is written. What cannot be
    carried faithfully (a virtual table, whose rows lie in tables SQLite keeps for itself) stops MINE, which then
    says so and offers ALL.
    What MINE does not carry is said by the tool and written at the head of the file: rows the owner added or changed
    in supplied tables, changes to a supplied table's or view's own definition, and the hidden row numbers of a table
    that names no whole-number key of its own.

Which part of the specification it carries out
    doc/Predictive_Randomness_R052_Delivery_And_Working_Design_v0_8.md (RAT-193), section 4, command 3;
    doc/Predictive_Randomness_R052_Model_And_Loader_Design_v0_8.md (RAT-193), section 8 (backing up and carrying
    forward, and the contract of the file of his own work).

Which of the project's own modules it uses
    db_build                              TREE_ROOT, stamp_now, wrapped
    db_find                               new_database_path
    db_query                              quoted_name, write_answer (the CSV's form)
    db_session                            connect, sound_copy, refuse_name; DatabaseRefused
    db_writer                             name_it: a rename that never replaces a file
    infrastructure.shared.command_times   the start, the end and the elapsed time of the run
    research.windows_text                 set_up_standard_streams

What uses it
    DB/DB_SAVE.bat and the tests.
"""
from __future__ import annotations

import os
import re
import sqlite3
import sys
from contextlib import contextmanager
from pathlib import Path

SYSTEM_FOLDER = Path(__file__).resolve().parent
if str(SYSTEM_FOLDER) not in sys.path:
    sys.path.insert(0, str(SYSTEM_FOLDER))

import db_build                                             # noqa: E402
import db_find                                              # noqa: E402
import db_session                                           # noqa: E402
from infrastructure.shared import command_times  # noqa: E402
import db_writer                                            # noqa: E402
from db_query import quoted_name, write_answer              # noqa: E402
from db_session import DatabaseRefused                      # noqa: E402

USAGE = 'DB_SAVE.bat <database> SCHEMA | TABLE <name> | ALL | MINE [<file to write>]'
SCHEMA, TABLE, ALL, MINE = 'SCHEMA', 'TABLE', 'ALL', 'MINE'
# The names of the files made where none is given, in DB: what it is, the game and the draw, and the PC's time now.
FILE_NAMES = {SCHEMA: 'SCHEMA_{game}_d{draw}_{stamp}.sql', TABLE: 'TABLE_{name}_{game}_d{draw}_{stamp}.csv',
              MINE: 'MY_WORK_{game}_d{draw}_{stamp}.sql'}
# The order objects are written in: rows go in before the indexes, views and triggers that would slow or change them.
KIND_ORDER = ('table', 'index', 'view', 'trigger')
# The names SQLite may give the hidden row number of a table; one a field has taken is no longer it.
ROW_NUMBER_NAMES = ('rowid', '_rowid_', 'oid')
# How a decimal is written, tried in this order until SQLite reads the very same value back.
DECIMAL_FORMS = (repr, '{:.17e}'.format, '{:.25e}'.format)
INFINITY = '9e999'
# A character written as an escape in a text: a control character, which an editor or Git might change or not show.
CONTROL_CHARACTER = re.compile('[\x01-\x1f\x7f]')
NOT_CARRIED = ('Not carried: rows you added or changed in supplied tables, any change to a supplied table\'s or '
               'view\'s own definition, and the hidden row numbers (rowid) of a table that names no INTEGER PRIMARY '
               'KEY.')
EXIT_DONE, EXIT_REFUSED = 0, 2


class RawText(bytes):
    """A text value as its bytes in the database, told apart from a blob, which arrives as plain bytes."""


@contextmanager
def new_file(path: Path):
    """A new file, written under a working name beside its own and named only when it is whole: `with new_file(path)
    as file:`. A name in use is never written over, and nothing is left if the block fails."""
    db_session.refuse_name(path)
    working = path.with_name(f'{path.name}.{db_build.stamp_now()}.writing')
    try:
        file = open(working, 'xb')
    except OSError as fault:                # not made, so what lies at that name is not this command's to remove
        raise DatabaseRefused(f'{path} could not be written, and nothing was saved: {type(fault).__name__}: '
                              f'{fault}.') from None
    try:
        with file:
            yield file
        db_writer.name_it(working, path)
    except OSError as fault:
        raise DatabaseRefused(f'{path} could not be written, and nothing was saved: {type(fault).__name__}: '
                              f'{fault}.') from None
    finally:
        working.unlink(missing_ok=True)


def objects_of(database) -> list:
    """Every object of a database that has SQL of its own, in the order to write them: [(kind, name, sql), ...]. The
    tables SQLite makes and keeps for a virtual table are left out: making that table makes them."""
    kept_by_sqlite = {row[1] for row in database.execute('PRAGMA table_list') if row[2] == 'shadow'}
    found = [row for row in database.execute("SELECT type, name, sql FROM sqlite_master WHERE sql IS NOT NULL AND "
                                             "name NOT LIKE 'sqlite\\_%' ESCAPE '\\' ORDER BY rowid")
             if row[1] not in kept_by_sqlite]
    return sorted(found, key=lambda row: KIND_ORDER.index(row[0]))


def ended(sql: str) -> str:
    """An object's SQL as a whole statement. One that ends in a comment has its semicolon on a line of its own."""
    return f'{sql};' if sqlite3.complete_statement(f'{sql};') else f'{sql}\r\n;'


def text_literal(raw: bytes) -> str:
    """A text as SQL that reads back as the very same bytes. raw: its bytes in the database (UTF-8).

    Plain text is quoted; one with control characters is given them as escapes, for example unistr('a\\u000ab'); one
    with a NUL, or whose bytes are not UTF-8, is written as its bytes."""
    try:
        text = raw.decode('utf-8')
    except UnicodeDecodeError:
        text = '\0'
    if '\0' in text:
        return f"CAST(X'{raw.hex().upper()}' AS TEXT)"
    quoted = "'" + text.replace("'", "''") + "'"
    if CONTROL_CHARACTER.search(text) is None:
        return quoted
    escaped = CONTROL_CHARACTER.sub(lambda found: f'\\u{ord(found[0]):04x}', quoted.replace('\\', '\\\\'))
    return f'unistr({escaped})'


def literal(database, value) -> str:
    """A value as SQL that reads back the same, of the same kind. value: as read with RawText for texts.
    Refuses (DatabaseRefused) a decimal that SQLite would read back as another."""
    if value is None:
        return 'NULL'
    if isinstance(value, RawText):
        return text_literal(value)
    if isinstance(value, bytes):
        return f"X'{value.hex().upper()}'"
    if isinstance(value, int):
        return str(value)
    if value in (float('inf'), float('-inf')):
        return INFINITY if value > 0 else f'-{INFINITY}'
    for written in DECIMAL_FORMS:
        if database.execute(f'SELECT {written(value)} = ?', (value,)).fetchone()[0]:
            return written(value)
    raise DatabaseRefused(f'the value {value!r} cannot be written so that SQLite reads the same back. Save the whole '
                          f'database instead: DB_SAVE.bat <database> ALL.')


def row_statements(database, table: str):
    """Each row of a table as an INSERT, in the order of its hidden row numbers where it has them. Generated fields
    are left out: the table makes them itself."""
    fields = [row[1] for row in database.execute(f'PRAGMA table_xinfo({quoted_name(table)})') if row[6] == 0]
    without_rowid = next(row[4] for row in database.execute(f'PRAGMA table_list({quoted_name(table)})')
                         if row[0] == 'main')
    taken = {field.lower() for field in fields}
    number = next((name for name in ROW_NUMBER_NAMES if name not in taken and not without_rowid), None)
    names = ', '.join(map(quoted_name, fields))
    reading = database.cursor()
    database.text_factory = RawText
    try:
        for row in reading.execute(f'SELECT {names} FROM {quoted_name(table)}'
                                   + (f' ORDER BY {number}' if number else '')):
            yield (f'INSERT INTO {quoted_name(table)} ({names}) VALUES ('
                   + ', '.join(literal(database, value) for value in row) + ');')
    finally:
        database.text_factory = str


def next_number_statements(database, table: str) -> list:
    """For a table with AUTOINCREMENT, what gives the new one the same last number used; [] for any other."""
    if database.execute("SELECT count(*) FROM sqlite_master WHERE name = 'sqlite_sequence'").fetchone()[0] == 0:
        return []
    name = text_literal(table.encode('utf-8'))
    return [f'DELETE FROM sqlite_sequence WHERE name = {name};\r\nINSERT INTO sqlite_sequence (name, seq) VALUES '
            f'({name}, {last});' for last, in database.execute('SELECT seq FROM sqlite_sequence WHERE name = ?',
                                                               (table,))]


def comment_lines(lines: list) -> str:
    """Lines as SQL comments at the head of a file; a name with a line end in it is written on one line
    (wrapped makes it a space)."""
    return ''.join(f'-- {line}\r\n' for line in db_build.wrapped(lines))


def where_from(database) -> list:
    """The two lines at the head of a saved file: the database it is from, and the build that made its data."""
    facts = database.facts
    return [f'from the database {database.found.path.name}, built {facts["bld_stamp"]} in {facts["bld_tree_role"]}: '
            f'{facts["bld_gam_id"]} through draw {facts["bld_last_drw_number"]}, definition version '
            f'{facts["bld_definition_version"]}']


def save_schema(database, path: Path) -> list:
    """Write the schema alone. Returns what to say of it."""
    objects = objects_of(database)
    with new_file(path) as file:
        file.write((comment_lines(['The schema alone, by DB_SAVE.bat: run in an empty database, it makes the same '
                                   'empty database.'] + where_from(database)) + '\r\n').encode('utf-8'))
        for setting in ('application_id', 'user_version'):
            value = database.execute(f'PRAGMA {setting}').fetchone()[0]
            file.write(f'PRAGMA {setting} = {value};\r\n'.encode('utf-8'))
        for _, _, sql in objects:
            file.write(f'\r\n{ended(sql)}\r\n'.encode('utf-8'))
    counts = [f'{sum(kind == wanted for kind, _, _ in objects)} {word}' for wanted, word in
              zip(KIND_ORDER, ('tables', 'indexes', 'views', 'triggers'))]
    return [f'The schema: {", ".join(counts)}.']


def table_named(database, name: str) -> str:
    """The table or view a name means, in any case, as the database spells it. Refuses (DatabaseRefused) none."""
    found = database.execute("SELECT name FROM sqlite_master WHERE type IN ('table', 'view') AND name = ? COLLATE "
                             "NOCASE", (name,)).fetchone()
    if found is None:
        raise DatabaseRefused(f'{database.found.path.name} has no table or view named {name}. Nothing was written.')
    return found[0]


def save_table(database, table: str, path: Path) -> list:
    """Write one table's or view's rows as a CSV. Returns what to say of it."""
    answer = database.execute(f'SELECT * FROM {quoted_name(table)}')
    with new_file(path) as file:
        count = write_answer([column[0] for column in answer.description], answer, file)
    return [f'{table}: {count:,} rows, with a line of headings. Text is quoted, numbers are not, and NULL is an empty '
            f'field.']


def save_everything(database, path: Path) -> list:
    """Write the whole database as a second file. Returns what to say of it."""
    db_session.refuse_name(path, database=True)
    with db_session.sound_copy(database, path) as working:
        db_writer.name_it(working, path)
    return ['The whole database, your work in it. It keeps the stamp of the build that made its data.']


def leans_on_an_index(database, table: str) -> set:
    """The tables, in lower case, that a table refers to by a FOREIGN KEY to fields that are neither their PRIMARY KEY
    nor UNIQUE in their own definition: such a reference works only once a separate unique index is made."""
    references, leant_on = {}, set()
    for number, _, parent, _, field, *_ in database.execute(f'PRAGMA foreign_key_list({quoted_name(table)})'):
        references.setdefault((number, parent), []).append(field)
    for (_, parent), fields in references.items():
        if None in fields:                  # it names no field: the parent's PRIMARY KEY is meant
            continue
        wanted = {field.lower() for field in fields}
        there = database.execute(f'PRAGMA table_info({quoted_name(parent)})').fetchall()
        key = {row[1].lower() for row in there if row[5]}
        own = [{part[2].lower() for part in database.execute(f'PRAGMA index_info({quoted_name(index[1])})')}
               for index in database.execute(f'PRAGMA index_list({quoted_name(parent)})').fetchall()
               if index[2] and index[3] in ('u', 'pk')]
        if there and wanted not in [key, *own]:
            leant_on.add(parent.lower())
    return leant_on


def has_rows(database, table: str) -> bool:
    """Whether a table holds any row."""
    return database.execute(f'SELECT 1 FROM {quoted_name(table)} LIMIT 1').fetchone() is not None


def has_no_key_behind_it(database, table: str) -> bool:
    """Whether a table has a FOREIGN KEY to fields that no key of any kind makes unique, by SQLite's own word (its
    "foreign key mismatch"): no row can be put in such a table, and no check of the database's references passes."""
    try:
        database.execute(f'PRAGMA foreign_key_check({quoted_name(table)})').fetchone()
        return False
    except sqlite3.OperationalError as fault:
        if 'foreign key mismatch' in str(fault):
            return True
        raise


def his_objects(database) -> list:
    """The owner's own objects, as objects_of gives them: each whose kind and name are not in the build's own list.
    Refuses (DatabaseRefused) a database without that list, one with nothing of his, and one with work that this file
    cannot carry faithfully: a virtual table, a reference with no key behind it, or rows whose reference only a
    separate index makes possible."""
    try:
        supplied = set(database.execute('SELECT sob_type, sob_name FROM supplied_object'))
    except sqlite3.Error as fault:
        raise DatabaseRefused(f'the build\'s own list of what it made cannot be read (SQLite says "{fault}"), so your '
                              f'work cannot be told from the supplied. Save everything: DB_SAVE.bat <database> '
                              f'ALL.') from None
    his = [row for row in objects_of(database) if row[:2] not in supplied]
    if not his:
        raise DatabaseRefused(f'there is nothing of yours in {database.found.path.name}: every table, view, index and '
                              f'trigger in it is the build\'s. Nothing was written.')
    virtual = [row[1] for row in database.execute('PRAGMA table_list') if row[2] == 'virtual']
    if virtual:
        raise DatabaseRefused(f'{", ".join(virtual)}: a virtual table cannot be carried faithfully as SQL, so nothing '
                              f'was written. Save everything instead: DB_SAVE.bat <database> ALL.')
    tables = [name for kind, name, _ in his if kind == 'table']
    keyless = [name for name in tables if has_no_key_behind_it(database, name)]
    if keyless:
        raise DatabaseRefused(f'{", ".join(keyless)}: a FOREIGN KEY refers to fields that nothing makes unique, '
                              f'neither a PRIMARY KEY, nor UNIQUE, nor a unique index. SQLite takes no row of such a '
                              f'table, and no database it is in passes the check of its references, so the file of '
                              f'your work could not be loaded and nothing was written. Put the reference right, or '
                              f'save everything instead: DB_SAVE.bat <database> ALL.')
    filled = {name.lower() for name in tables if has_rows(database, name)}      # whose rows the file would write
    leaning = [name for name in tables if (parents := leans_on_an_index(database, name))
               and filled & {name.lower(), *parents}]
    if leaning:
        raise DatabaseRefused(f'{", ".join(leaning)}: a FOREIGN KEY refers to fields that are unique only by a '
                              f'separate CREATE UNIQUE INDEX, and rows of yours are in the one table or the other. '
                              f'The file of your work makes indexes after the rows, and SQLite takes no row of '
                              f'either before that index is there, so nothing was written. Save everything instead: '
                              f'DB_SAVE.bat <database> ALL. (Or make those fields UNIQUE in their own table.)')
    return his


def save_mine(database, path: Path) -> list:
    """Write the owner's own work: his tables, their rows, then his indexes, views and triggers. Returns what to say
    of it, which is also written at the head of the file."""
    his = his_objects(database)
    names = {kind: [name for found, name, _ in his if found == kind] for kind in KIND_ORDER}
    says = []
    if names['table']:
        says.append(f'Tables, which are HISTORY: they hold what they held in that database, whatever build they are '
                    f'put into: {", ".join(names["table"])}.')
    if names['view']:
        says.append(f'Views, which read the NEW data of the build they are put into: {", ".join(names["view"])}.')
    if names['index']:
        says.append(f'Indexes: {", ".join(names["index"])}.')
    if names['trigger']:
        says.append(f'Triggers, carried as written and not tried: {", ".join(names["trigger"])}.')
    says.append(NOT_CARRIED)
    rows = 0
    with new_file(path) as file:
        def write(text: str) -> None:
            file.write(f'{text}\r\n'.encode('utf-8'))
        write(comment_lines(['The owner\'s own work, by DB_SAVE.bat ... MINE. To put it into another build: '
                             'DB_QUERY.bat <that database> <this file>, which keeps it whole or not at all.']
                            + where_from(database) + says))
        write('PRAGMA defer_foreign_keys = ON;')        # so that rows may come before the rows they refer to
        for kind, name, sql in his:
            if kind == 'table':
                write(ended(sql))
        for name in names['table']:
            for statement in row_statements(database, name):
                write(statement)
                rows += 1
            for statement in next_number_statements(database, name):
                write(statement)
        for kind, name, sql in his:
            if kind != 'table':
                write(ended(sql))
    return [f'Your own work: {len(his)} objects, {rows:,} rows.'] + says


def asked_for(words: list) -> tuple:
    """The command line read: (database, kind, table name or None, the file to write or None). Refuses
    (DatabaseRefused) words that do not say one of the four."""
    kind = words[1].upper() if len(words) > 1 else ''
    rest = words[2:]
    name = rest.pop(0) if kind == TABLE and rest else None
    if kind not in (SCHEMA, TABLE, ALL, MINE) or len(rest) > 1 or (kind == TABLE and name is None):
        raise DatabaseRefused(f'say which database and what to save. Usage: {USAGE}')
    return words[0], kind, name, (Path(os.path.abspath(rest[0])) if rest else None)


def file_to_write(database, kind: str, table: str | None, folder: Path) -> Path:
    """The name of the file made where none was given, in the DB folder, with the PC's time now in it."""
    if kind == ALL:
        return db_find.new_database_path(folder, database.facts)
    facts = database.facts
    return folder / FILE_NAMES[kind].format(game=facts['bld_gam_id'], draw=facts['bld_last_drw_number'],
                                            name=re.sub(r'\W', '_', table or ''), stamp=db_build.stamp_now())


def main(words: list, tree_folder: Path = db_build.TREE_ROOT) -> int:
    """Run the command. words: what follows DB_SAVE.bat.  tree_folder: the tree (the tests give an invented one).
    Returns the exit code: 0 the file was written; 2 refused or failed, and no file was written."""
    database, path, clock, started = None, None, command_times.Clock(), False
    try:
        word, kind, name, path = asked_for(words)
        database = db_session.connect(word, readonly=True, isolation_level=None, tree_folder=tree_folder)
        if database.study:
            raise DatabaseRefused(f'{database.found.path.name} is a database of the study AV, and DB_SAVE saves '
                                  f'results databases. To keep it, copy the file; to keep an answer, use DB_QUERY.bat '
                                  f'with --csv. Nothing was written.')
        table = table_named(database, name) if kind == TABLE else None
        path = path or file_to_write(database, kind, table, Path(tree_folder) / db_build.DB_FOLDER)
        print(f'DB_SAVE - START - {kind}{f" {table}" if table else ""}, to {path}')
        print(f'Started {clock.started}.', flush=True)
        started = True
        if kind == ALL:
            said = save_everything(database, path)
        else:
            database.execute('BEGIN')                   # one reading throughout, whatever another program commits
            said = (save_schema(database, path) if kind == SCHEMA else save_mine(database, path) if kind == MINE
                    else save_table(database, table, path))
    except (DatabaseRefused, sqlite3.Error) as refusal:
        words = refusal if isinstance(refusal, DatabaseRefused) else f'SQLite says "{refusal}". Nothing was written.'
        for line in db_build.wrapped([f'REFUSED: {words}']):
            print(line)
        if started:                         # a save that was begun and failed shows its times too
            print(clock.words())
        return EXIT_REFUSED
    except KeyboardInterrupt:
        print('DB_SAVE - END - STOPPED by Ctrl+C. ' + (
            'No file was written.' if path is None or not os.path.lexists(path) else
            f'{path} is there: look at it before you use it or save again.'))
        print(clock.words())
        return EXIT_REFUSED
    finally:
        if database is not None:
            database.close()
    for line in db_build.wrapped(said):
        print(line)
    print(clock.words())
    print(f'DB_SAVE - END - saved: {path}')
    return EXIT_DONE


if __name__ == '__main__':
    from research.windows_text import set_up_standard_streams
    set_up_standard_streams()
    sys.exit(main(sys.argv[1:]))
