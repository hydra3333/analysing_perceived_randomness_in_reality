"""The writer of a results database: a new file, its rows, what the build made, the checks, the finish.

What this file is for
    A build of a game's results database (R-052) makes a new SQLite file and never touches an earlier one. This file
    holds the steps that write it, each a small function the build calls in order:
      - a new file under a working name, created so that an existing name is an error, made from the game's
        definition with the owner's settings for loading (no journal, no waiting for the disk: a failed build is
        thrown away whole, so nothing relies on rollback) and with SQLite's acceptance of double-quoted strings
        switched off for the project's own SQL;
      - rows, a table at a time, each row's every field known to the table, so that nothing is dropped silently;
      - what the build made: every table and view with its three letters and what one row is, and every field's
        entry of the dictionary, both from the dictionary's one source;
      - the checks on the complete database: the game's check queries, and SQLite's own two;
      - the finish: SQLite's own tidying, the file closed, then opened once more read-only and confirmed to be the
        database that was checked, and only then given its name by a rename that fails if the name exists.
    It reads no file of the tree and decides nothing about what is loaded; db_build.py does that.

Which part of the specification it carries out
    doc/Predictive_Randomness_R052_Model_And_Loader_Design_v0_8.md (RAT-193): section 4.5 (types and the owner's
    settings, and the settings in force on the loader's route); section 5.4 (the dictionary in the database);
    section 7.1 steps 5 to 8 and the rules beneath them; section 7.2 (SQLite's own checks).

Which of the project's own modules it uses
    db_checks        run_check: one check query run, with the first rows at fault
    db_dictionary    VIEW_ORIGIN: a view's field takes its type from the dictionary's source

What uses it
    db_build.py (the build), and the tests.
"""
from __future__ import annotations

import os
import sqlite3
from pathlib import Path

import db_checks
import db_dictionary

# The facility's mark on a database it built (PRAGMA application_id: the letters R052), which the definition sets.
APPLICATION_ID = 0x52303532
# The names of SQLite's own objects, which are neither the build's nor the owner's.
SQLITE_OWN = "name NOT LIKE 'sqlite\\_%' ESCAPE '\\'"
# What SQLite answers when it finds a file sound.
SOUND = 'ok'
# The companion files SQLite keeps beside a database while a change is outstanding.
COMPANIONS = ('-journal', '-wal', '-shm')
# The most rows at fault said of one check in a build's report.
ROWS_SAID = 10


class BuildFailed(Exception):
    """A database could not be written, or is not sound. findings: each thing found, in plain words."""

    def __init__(self, findings) -> None:
        self.findings = [findings] if isinstance(findings, str) else list(findings)
        super().__init__(' '.join(self.findings))


def settings_of(database) -> dict:
    """The settings in force on a connection, as SQLite reports them: {'foreign_keys': 1, 'recursive_triggers': 1,
    'journal_mode': 'off', 'synchronous': 0} while loading."""
    return {name: database.execute(f'PRAGMA {name}').fetchone()[0]
            for name in ('foreign_keys', 'recursive_triggers', 'journal_mode', 'synchronous')}


def is_free(path: Path) -> bool:
    """True if nothing lies at a database's name, nor at the names of its companion files. A companion left by
    another database of that name would be taken by SQLite for the new one's own."""
    return not any(os.path.lexists(f'{path}{ending}') for ending in ('',) + COMPANIONS)


def claim(path: Path) -> None:
    """Make a new empty file that is this program's own, for a database to be written in. Whoever claims a file, and
    only he, may clean it up. Refuses (FileExistsError), having touched nothing, a name that is in use or that a
    companion file of another database lies beside."""
    if not is_free(path):
        raise FileExistsError(f'{path}, or a companion file beside that name, is already there')
    with open(path, 'xb'):
        pass


def open_new(path: Path, definition: str):
    """Claim a name and make a new database file there: claim, then open_claimed. A file already there is an error
    (FileExistsError) and is left as it is."""
    claim(path)
    return open_claimed(path, definition)


def open_claimed(path: Path, definition: str):
    """Make a new database from a game's definition and return the connection, ready for loading.

    path: a new empty file that the caller has claimed (claim), and so his to clean up.
    definition: the whole text of definition_<GAME>.sql.
    Refuses (BuildFailed) a definition that SQLite does not accept, with SQLite's own words; the new file is then
    closed and left for the caller to remove.
    """
    database = sqlite3.connect(path)
    try:
        database.setconfig(sqlite3.SQLITE_DBCONFIG_DQS_DDL, False)
        database.setconfig(sqlite3.SQLITE_DBCONFIG_DQS_DML, False)
        database.execute('PRAGMA journal_mode = OFF')
        database.execute('PRAGMA synchronous = OFF')
        database.executescript(definition)
    except sqlite3.Error as fault:
        database.close()
        raise BuildFailed(f'the definition could not be made into a database: SQLite says "{fault}". The database '
                          f'software is at fault: install a release that carries DB again (in DEV: correct the '
                          f'definition).') from None
    return database


def fields_of(database, name: str) -> list:
    """[(field, type), ...] of a table or a view, in its order; a view's fields have the type SQLite can tell."""
    return [(row[1], row[2]) for row in database.execute(f'PRAGMA table_info({name})')]


def insert_rows(database, table: str, rows: list) -> int:
    """Write rows into one table and keep them.

    table: a table of the definition.  rows: [{field: value}, ...]; a field a row does not give is left empty.
    Returns how many were written. Refuses (BuildFailed) a table the definition lacks, a row with a field the
    table lacks (nothing is dropped silently), and whatever SQLite refuses (a type, a rule, a reference with no
    parent), with its own words.
    """
    if not rows:
        return 0
    names = [name for name, _ in fields_of(database, table)]
    if not names:
        raise BuildFailed(f'{table}: the loader has rows for a table the definition lacks.')
    known = set(names)
    for row in rows:
        if not known.issuperset(row):
            raise BuildFailed(f'{table}: the loader has a value for a field the table lacks '
                              f'({", ".join(sorted(set(row) - known))}).')
    places = ', '.join('?' * len(names))
    try:
        database.executemany(f'INSERT INTO {table} ({", ".join(names)}) VALUES ({places})',
                             ([row.get(name) for name in names] for row in rows))
        database.commit()
    except (sqlite3.Error, OverflowError) as fault:
        raise BuildFailed(f'{table}: SQLite refused a row: "{fault}".') from None
    return len(rows)


def describe(database, dictionary, report_words: dict | None = None) -> None:
    """Write what the build made: supplied_object (every table and view of the definition, with its three letters
    and what one row is) and dictionary (every field of each: its place and type, and its entry of the source).

    dictionary: the game's dictionary source, read (db_dictionary.Dictionary).  report_words: {field: the
    reports' own words for its column}, for the fields that hold a report column; None for none.
    Refuses (BuildFailed) a table, a view or a field the source does not describe: the source and the definition
    are then out of step, which DEV's tests hold against.
    """
    things = database.execute(f'SELECT type, name FROM sqlite_master WHERE {SQLITE_OWN} ORDER BY rowid').fetchall()
    objects, entries, missing = [], [], []
    for kind, name in things:
        described = dictionary.objects.get(name) if kind in ('table', 'view') else (None, None)
        if described is None:
            missing.append(name)
            continue
        objects.append({'sob_name': name, 'sob_type': kind, 'sob_acronym': described[0],
                        'sob_description': described[1]})
        for place, (field, kind_of_value) in enumerate(fields_of(database, name) if described[0] else (), 1):
            entry = dictionary.entries.get(field)
            if entry is None:
                missing.append(f'{name}.{field}')
                continue
            entries.append({
                'dic_table': name, 'dic_field': field, 'dic_position': place,
                'dic_type': entry.view_type if entry.origin == db_dictionary.VIEW_ORIGIN else kind_of_value,
                'dic_meaning': entry.meaning, 'dic_unit': entry.unit or None,
                'dic_null_means': entry.null_means or None, 'dic_origin': entry.origin, 'dic_source': entry.source,
                'dic_report_words': (report_words or {}).get(field)})
    if missing:
        raise BuildFailed(f'the dictionary\'s source does not describe {len(missing)} of the definition\'s tables, '
                          f'views or fields ({", ".join(missing[:6])}). The database software is at fault: install a '
                          f'release that carries DB again.')
    insert_rows(database, 'supplied_object', objects)
    insert_rows(database, 'dictionary', entries)


def row_counts(database) -> dict:
    """{table: its number of rows} for every table of the build, in the definition's order."""
    tables = database.execute(f"SELECT name FROM sqlite_master WHERE type = 'table' AND {SQLITE_OWN} "
                              f"ORDER BY rowid").fetchall()
    return {name: database.execute(f'SELECT count(*) FROM {name}').fetchone()[0] for name, in tables}


def sqlite_findings(database) -> list:
    """What SQLite's own two checks find in a database, in plain words; [] if it is sound and no reference is
    without its parent."""
    found = []
    broken = database.execute('PRAGMA foreign_key_check').fetchmany(ROWS_SAID)
    if broken:
        found.append(f'SQLite\'s foreign_key_check: a row refers to a parent that is not there (the first: table '
                     f'{broken[0][0]}, row {broken[0][1]}, parent {broken[0][2]}).')
    sound = [row[0] for row in database.execute('PRAGMA integrity_check').fetchmany(ROWS_SAID)]
    if sound != [SOUND]:
        found.append(f'SQLite\'s integrity_check: the file is not sound ({"; ".join(map(str, sound))}).')
    return found


# How often a long statement lets the build say how far it has come, in steps of SQLite's own machine.
STEPS_BETWEEN_WORDS = 1_000_000


def gather_statistics(database) -> None:
    """Have SQLite gather its statistics of the newly filled tables (ANALYZE), before the checks are run.

    Without them SQLite plans a query over a newly filled table by guesswork: on the owner's real Powerball results
    of 25 December 2026 it built an index of its own for one check query, which then took two minutes in place of
    half a second (decision log, entry 1452). The statistics stay in the database, where his own queries have the
    use of them. Refuses (BuildFailed) with SQLite's own words.
    """
    try:
        database.execute('ANALYZE')
        database.commit()
    except sqlite3.Error as fault:
        raise BuildFailed(f'SQLite\'s statistics could not be gathered before the checks: SQLite says "{fault}".') \
            from None


def check_findings(database, checks: list, far=lambda words: None) -> list:
    """What the checks find in the complete database: SQLite's own two, then each check query of the game.

    checks: db_checks.read_checks's result.  far: told how far this has come, before each check query and from time
    to time within a long one.
    Returns each finding in plain words, with the check's own words and its first rows at fault; [] if every check
    passes. A check that SQLite cannot run is itself a finding.
    """
    doing = ['SQLite\'s own two checks']

    def within() -> int:
        far(f'at {doing[0]}')
        return 0                            # 0: go on (anything else would stop the statement)
    database.set_progress_handler(within, STEPS_BETWEEN_WORDS)
    try:
        found = sqlite_findings(database)
        for done, check in enumerate(checks):
            doing[0] = f'check query {done + 1} of {len(checks)}, {check.name}'
            far(f'{done} of {len(checks)} check queries')
            try:
                finding = db_checks.run_check(database, check, ROWS_SAID)
            except sqlite3.Error as fault:
                found.append(f'the check {check.name} could not be run: SQLite says "{fault}".')
                continue
            if finding.rows:
                rows = '; '.join(', '.join(f'{name} {value}' for name, value in zip(finding.columns, row))
                                 for row in finding.rows)
                more = ' (the first of more)' if finding.more else ''
                found.append(f'the check {check.name} found rows at fault{more}: {rows}. What it checks: '
                             f'{check.words}')
    finally:
        database.set_progress_handler(None, 0)
    return found


def confirm_closed_file(path: Path, version: int, stamp: str) -> dict:
    """Open a closed database once more, read-only, and confirm it is the one that was checked.

    path: the file.  version: the definition's version it must carry.  stamp: its build's stamp.
    Returns the settings in force on that connection (SQLite's ordinary ones: the loading settings belong to the
    loading connection alone). Refuses (BuildFailed) a file SQLite does not find sound, one with a broken
    reference, and one whose mark, version or build row is not there.
    """
    try:
        database = sqlite3.connect(f'{Path(path).resolve().as_uri()}?mode=ro', uri=True)
    except sqlite3.Error as fault:
        raise BuildFailed(f'the finished file could not be opened again: SQLite says "{fault}".') from None
    try:
        found = sqlite_findings(database)
        mark = database.execute('PRAGMA application_id').fetchone()[0]
        held = database.execute('PRAGMA user_version').fetchone()[0]
        builds = database.execute('SELECT bld_stamp, bld_definition_version FROM build').fetchall()
        if mark != APPLICATION_ID or held != version or builds != [(stamp, version)]:
            found.append('the finished file, opened again, does not carry the facility\'s mark, the definition\'s '
                         'version and this build\'s one row.')
        settings = settings_of(database)
    except sqlite3.Error as fault:
        found, settings = [f'the finished file could not be read again: SQLite says "{fault}".'], {}
    finally:
        database.close()
    if found:
        raise BuildFailed(found)
    return settings


def name_it(working: Path, final: Path) -> None:
    """Give a finished database its name by a rename that never replaces a file (FileExistsError if the name is
    taken). Windows' own rename never replaces one; elsewhere a link is made and the working name removed."""
    if os.name == 'nt':
        os.rename(working, final)
    else:
        os.link(working, final)
        os.unlink(working)


def finish(database, working: Path, final: Path, version: int, stamp: str) -> dict:
    """The end of a build: SQLite's own tidying, the file closed, opened again read-only and confirmed, then named.

    database: the loading connection (closed here, whatever happens).  working, final: the working name and the
    database's own name.  version, stamp: what the closed file must carry.
    Returns the settings in force when the closed file was opened again. Refuses (BuildFailed) as
    confirm_closed_file does, and if the name is taken; the working file is then left for the caller to remove.
    """
    try:
        database.execute('PRAGMA optimize')
        database.commit()
    except sqlite3.Error as fault:
        raise BuildFailed(f'the database could not be finished: SQLite says "{fault}".') from None
    finally:
        database.close()
    settings = confirm_closed_file(working, version, stamp)
    try:
        name_it(working, final)
    except FileExistsError:
        raise BuildFailed(f'{final.name} is already there, and no build ever replaces a database. Run the build '
                          f'again: it takes a new stamp.') from None
    return settings
