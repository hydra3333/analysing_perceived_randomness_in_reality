"""A connection to a results database, on the file or in memory, and the saving of a copy: the helper for scripts.

What this file is for
    This is what the owner's own Python scripts use, and what the supplied commands use themselves. Three lines
    give a script a ready connection (run it with DB_PYTHON.bat, which makes this file importable):

        import db_session
        database = db_session.connect('POWERBALL')                      # or a file's name; memory=True; readonly=True
        rows = database.execute('SELECT * FROM build').fetchall()

    The connection is an ordinary connection of Python's sqlite3, with the owner's two settings switched on (SQLite
    keeps them for a connection only): foreign keys and recursive triggers. Opening says which file this is and how
    it stands against the tree (db_status). A name that does not exist is an error; opening never makes a file.

    With memory=True the whole database is copied into memory by SQLite's own copy route and worked in there; the
    file is closed. First the size check: the database's size against 75 per cent of the PC's RAM. What is done in
    memory is kept only by a save, after the script's own commit:

        database.commit()
        db_session.save(database)                     # over the file it came from, if that shows no sign of change
        db_session.save_as(database, 'new.sqlite')    # always a new file

    save writes a new file beside the original, checks it, and puts it in the original's place in one step. That is
    done only for an ordinary closed file that shows no sign of change since it was loaded; otherwise the save goes
    to a new file with a new stamp, and the original and its companion files are left alone. Those signs are not
    proof: a program that changes the file in the instant between the check and the replacement is not seen, and no
    lock is put on the owner's work. save_as makes a new file whatever has happened.

    With readonly=True nothing in the database can be changed. It is for running SQL one did not write, after
    reading it, and it is not a sandbox: a Python script can do whatever Python can.

    A database of the study AV (DB/AV) can be opened too, by its file's name. It is worked in on the file itself: a
    copy in memory, and any save, are refused before anything is done, because a copy is named and checked as a
    results database here (decision log, entry 1519).

Which part of the specification it carries out
    doc/Predictive_Randomness_R052_Delivery_And_Working_Design_v0_8.md (RAT-193), section 4: the route in memory, the
    size check, saving back (P4), and DB_PYTHON.bat's helper; section 11 (the RAM a PC has).
    doc/Predictive_Randomness_R052_Model_And_Loader_Design_v0_8.md (RAT-193), section 4.5: the settings on each route.

Which of the project's own modules it uses
    db_build                         TREE_ROOT, DB_FOLDER, stamp_now, wrapped
    db_find                          find, build_facts, study_facts, new_database_path; DatabaseRefused, which every
                                     refusal here is
    db_status                        status_lines, study_lines: what is said at an opening; reports_notice: the box
                                     where reports are missing
    db_writer                        claim, is_free: a new file of this program's own; name_it: a rename that never
                                     replaces a file
    infrastructure.shared.settings   read_settings: the tree this file lies in

What uses it
    db_query.py, the other supplied commands, the examples, the owner's own scripts, and the tests.
"""
from __future__ import annotations

import ctypes
import os
import sqlite3
import time
from contextlib import contextmanager
from pathlib import Path

import db_build
import db_find
import db_status
import db_writer
from db_find import DatabaseRefused
from infrastructure.shared.settings import SettingsRefused, read_settings

# The most of the PC's RAM a database may take to be worked in in memory: three quarters, as a fraction.
RAM_SHARE = (3, 4)
# Where a database file's header keeps its two format-version bytes and its change counter, and what the two bytes
# are in the ordinary journal mode (they are 2 and 2 in WAL mode, in which a change can lie outside the file).
HEADER_LENGTH = 100
VERSION_BYTES, CHANGE_COUNTER, ORDINARY = slice(18, 20), slice(24, 28), (1, 1)
# The companion files SQLite keeps beside a database while a change is outstanding.
COMPANIONS = db_writer.COMPANIONS
# The working name of a copy being saved, beside where it will lie. It ends .sqlite, so that what keeps databases out
# of Git and of a release keeps this out too if a save is cut off; and it is never taken for the latest database.
SAVING_NAME = 'DB_{game}_SAVING_{stamp}.sqlite'
GIGABYTE = 1024 ** 3
# What is said when a database of the study AV is asked to be copied: into memory, or into another file.
STUDY_NOT_COPIED = ('{name} is a database of the study AV. It is worked in on the file itself, and what you make in '
                    'it is kept there: memory, and saving a copy, are for results databases. To keep a copy, copy the '
                    'file. Nothing was done.')


class Session(sqlite3.Connection):
    """A connection to a results database, or to one of the study AV, with what this file knows of it.

    study: whether it is the study's.  found: db_find.Found.  facts: the build row, or the study's run row, {field:
    value}.  signs: for a database worked in in memory, the
    signs of the file as it was at loading (signs_of); None for work on the file itself.  readonly: True if it was
    opened so.  saved: the file that holds the last save, set the moment it is in its place; None if the last one asked
    for has not got that far.
    """
    found = None
    facts = None
    signs = None
    readonly = False
    saved = None
    study = False


def installed_ram() -> int | None:
    """The RAM installed in this PC, in bytes, from Windows; None if Windows does not give it (or this is not
    Windows)."""
    try:
        kilobytes = ctypes.c_ulonglong()
        if ctypes.WinDLL('kernel32').GetPhysicallyInstalledSystemMemory(ctypes.byref(kilobytes)):
            return kilobytes.value * 1024 or None
    except (AttributeError, OSError):
        pass
    return None


def usable_ram() -> int | None:
    """The RAM Windows reports as usable to it, in bytes (never the RAM that is free just now); None if it does not
    give it (or this is not Windows)."""
    class MemoryStatus(ctypes.Structure):
        """Windows' own MEMORYSTATUSEX, field by field."""
        _fields_ = [('length', ctypes.c_ulong), ('load', ctypes.c_ulong)] + [
            (name, ctypes.c_ulonglong) for name in ('total', 'available', 'total_page_file', 'available_page_file',
                                                    'total_virtual', 'available_virtual', 'available_extended')]
    try:
        status = MemoryStatus()
        status.length = ctypes.sizeof(MemoryStatus)
        if ctypes.WinDLL('kernel32').GlobalMemoryStatusEx(ctypes.byref(status)):
            return status.total or None
    except (AttributeError, OSError):
        pass
    return None


def size_check(size: int) -> str:
    """Whether a database of this size may be worked in in memory: at most three quarters of the PC's RAM.

    size: in bytes.  Returns the words saying which figure of RAM was used, for example 'in memory: 0.4 GB, within
    75 per cent of the installed RAM (32.0 GB)'. Refuses (DatabaseRefused) a larger one, and any at all where
    Windows gives neither figure. A guard, not a guarantee: a query's own working memory comes on top.
    """
    ram, words = installed_ram(), 'the installed RAM'
    if ram is None:
        ram, words = usable_ram(), 'the RAM Windows reports as usable (it does not give the installed RAM)'
    if ram is None:
        raise DatabaseRefused('this PC\'s RAM cannot be read from Windows, so the database is not loaded into memory. '
                              'The same work can be done on the file: leave the memory option out.')
    figures = f'{size / GIGABYTE:.1f} GB, {{}} 75 per cent of {words} ({ram / GIGABYTE:.1f} GB)'
    share, whole = RAM_SHARE
    if size * whole > ram * share:
        raise DatabaseRefused(f'the database is too large to work in in memory: {figures.format("more than")}. The '
                              f'same work can be done on the file: leave the memory option out.')
    return f'in memory: {figures.format("within")}'


def signs_of(path: Path) -> dict | None:
    """What can be seen of a database file without opening it as a database: its size, its modified time, the two
    version bytes and the change count of its header, and which companion files lie beside it. None if any of that
    cannot be read. For example {'size': 126976, 'modified': 17664..., 'versions': (1, 1), 'count': 41,
    'companions': []}."""
    try:
        with open(path, 'rb') as file:
            header = file.read(HEADER_LENGTH)
            about = os.fstat(file.fileno())
        return {'size': about.st_size, 'modified': about.st_mtime_ns, 'versions': tuple(header[VERSION_BYTES]),
                'count': int.from_bytes(header[CHANGE_COUNTER], 'big'),
                'companions': [ending for ending in COMPANIONS if os.path.lexists(f'{path}{ending}')]}
    except OSError:
        return None


def may_replace(before: dict | None, now: dict | None) -> bool:
    """True if a file is an ordinary closed database that shows no sign of change between two looks at it."""
    return (before is not None and before == now and now['versions'] == ORDINARY and not now['companions'])


def open_file(path: Path, readonly: bool, isolation_level) -> Session:
    """A connection to an existing file, with the owner's two settings on. The file is never created."""
    try:
        database = sqlite3.connect(f'{path.resolve().as_uri()}?mode={"ro" if readonly else "rw"}', uri=True,
                                   factory=Session, isolation_level=isolation_level)
    except sqlite3.Error as fault:
        raise DatabaseRefused(f'{path} cannot be opened: SQLite says "{fault}".') from None
    switch_on(database)
    return database


def switch_on(database) -> None:
    """The owner's two settings, which SQLite keeps for a connection only: foreign keys and recursive triggers."""
    database.execute('PRAGMA foreign_keys = ON')
    database.execute('PRAGMA recursive_triggers = ON')


def connect(database: str, memory: bool = False, readonly: bool = False, say=print, isolation_level='DEFERRED',
            tree_folder: Path = db_build.TREE_ROOT) -> Session:
    """Open a results database and say which it is and how it stands against the tree.

    database: a game's name (the latest database of that game in DB), or a file's name or path.  memory: True to
    work on a copy of the whole database in memory; nothing is kept without save or save_as.  readonly: True so
    that nothing in it can be changed.  say: what each line is said with.  isolation_level: as Python's
    sqlite3.connect takes it.  tree_folder: the tree (the tests give an invented one).
    Returns the Session, an ordinary sqlite3 connection. Refuses (DatabaseRefused), having changed nothing: a tree
    whose settings cannot be read; whatever db_find refuses; a database too large for memory; and memory for a
    database of the study AV.
    """
    try:
        settings = read_settings(Path(tree_folder))
    except SettingsRefused as refusal:
        raise DatabaseRefused(str(refusal)) from None
    found = db_find.find(database, settings.tree_root / db_build.DB_FOLDER)
    signs = signs_of(found.path) if memory else None
    opened = open_file(found.path, readonly or memory, isolation_level)
    try:
        facts = db_find.study_facts(opened, found)
        if facts is not None:
            if memory:
                raise DatabaseRefused(STUDY_NOT_COPIED.format(name=found.path.name))
            for line in db_status.study_lines(found, facts):
                say(line)
            opened.found, opened.facts, opened.readonly, opened.study = found, facts, readonly, True
            return opened
        facts = db_find.build_facts(opened, found)
        lines = db_status.status_lines(settings, found, facts)
        if memory:
            pages, page_size = (opened.execute(f'PRAGMA {name}').fetchone()[0] for name in ('page_count', 'page_size'))
            lines.append('  ' + size_check(max(found.path.stat().st_size, pages * page_size)))
        lines += db_status.reports_notice(opened, settings, facts)
        for line in lines:
            say(line)
        if memory:
            opened = copied_into_memory(opened, readonly, isolation_level)
    except sqlite3.Error as fault:
        opened.close()
        raise DatabaseRefused(f'{found.path} cannot be read: SQLite says "{fault}".') from None
    except BaseException:
        opened.close()
        raise
    opened.found, opened.facts, opened.signs, opened.readonly = found, facts, signs, readonly
    return opened


def copied_into_memory(on_file: Session, readonly: bool, isolation_level) -> Session:
    """The whole of a database as a new one in memory, by SQLite's own copy route, so that it holds every committed
    change wherever that lay; the file's connection is closed. readonly: SQLite is then told to refuse changes."""
    in_memory = sqlite3.connect(':memory:', factory=Session, isolation_level=isolation_level)
    try:
        on_file.backup(in_memory)
        on_file.close()
        switch_on(in_memory)
        if readonly:
            in_memory.execute('PRAGMA query_only = ON')
    except BaseException:
        in_memory.close()
        raise
    return in_memory


def own_working_file(database: Session, beside: Path) -> Path:
    """Make the new empty file a copy is written in, beside the place it is for, and return it. Only a name that is
    free, its companions too, is taken; one that is taken in the same moment by another is left, and the next stamp
    tried. Refuses (DatabaseRefused) a folder in which no file can be made."""
    for _ in range(db_build.STAMPS_TRIED):
        working = beside.with_name(SAVING_NAME.format(game=database.facts['bld_gam_id'], stamp=db_build.stamp_now()))
        try:
            db_writer.claim(working)
            return working
        except FileExistsError:
            time.sleep(db_find.NEXT_STAMP)
        except OSError as fault:
            raise DatabaseRefused(f'the save failed, and NOTHING WAS SAVED: no file can be made in {beside.parent} '
                                  f'({type(fault).__name__}: {fault}). {database.found.path.name} is '
                                  f'untouched.') from None
    raise DatabaseRefused(f'the save failed, and NOTHING WAS SAVED: no free working name was found in {beside.parent}. '
                          f'{database.found.path.name} is untouched. Run the command again.')


@contextmanager
def sound_copy(database: Session, beside: Path):
    """A whole copy of a database, written to a new file beside the place it is for and checked sound:
    `with sound_copy(database, path) as working:` gives the working file, which the block puts in its place.

    Made by SQLite's own copy route, so it is consistent even while the database is in use. Whatever happens, no
    working file of this save is left, and a file of any other maker is not touched. Refuses (DatabaseRefused) a
    copy that cannot be written (a full disk) or is not sound.
    """
    working, copy = own_working_file(database, beside), None
    try:
        copy = sqlite3.connect(working)
        database.backup(copy)
        copy.execute('PRAGMA journal_mode = DELETE')        # a copy of a WAL file would be one: no tool makes one
        said = [row[0] for row in copy.execute('PRAGMA integrity_check').fetchmany(db_writer.ROWS_SAID)]
        stamp = copy.execute('SELECT bld_stamp FROM build').fetchone()
        copy.close()
        if said != [db_writer.SOUND] or stamp != (database.facts['bld_stamp'],):
            raise DatabaseRefused(f'the copy written was not sound ({"; ".join(map(str, said))}), so it was removed '
                                  f'and NOTHING WAS SAVED. {database.found.path.name} is untouched.')
        yield working
    except (OSError, sqlite3.Error) as fault:
        raise DatabaseRefused(f'the save failed, and NOTHING WAS SAVED: {type(fault).__name__}: {fault}. '
                              f'{database.found.path.name} is untouched. See that the disk has room and that the '
                              f'folder can be written to.') from None
    finally:
        if copy is not None:
            copy.close()
        for ending in ('',) + COMPANIONS:
            Path(f'{working}{ending}').unlink(missing_ok=True)


def check_can_be_saved(database: Session) -> None:
    """Refuse (DatabaseRefused) a save that must not be made: of a database of the study AV, of one opened read-only,
    or with work in it that has not been committed."""
    if database.study:
        raise DatabaseRefused(STUDY_NOT_COPIED.format(name=database.found.path.name))
    if database.readonly:
        raise DatabaseRefused('this database was opened read-only, so there is nothing to save.')
    if database.in_transaction:
        raise DatabaseRefused('the work in this database has not been committed. Commit it (database.commit()), or '
                              'roll it back, and save again. Nothing was saved; the work is still in memory.')


def save(database: Session, say=print) -> Path:
    """Keep the work done in memory: over the file it was loaded from, or in a new file with a new stamp.

    database: a Session opened with memory=True, its work committed.
    The original is replaced, in one step, only if it is an ordinary closed file that shows no sign of change since
    it was loaded; otherwise it is left as it is, with its companion files, and the save goes to
    DB_<GAME>_d<N>_<stamp now>.sqlite beside it.
    Returns the file that holds the work. Refuses (DatabaseRefused) as check_can_be_saved does, a database that is
    not in memory, and a save that fails; the original is then untouched and the work is still in memory, so that a
    script can catch the refusal and save elsewhere.
    """
    if database.signs is None:
        raise DatabaseRefused('this database is worked in on the file itself: what is committed is already kept there.')
    check_can_be_saved(database)
    database.saved = None
    original = database.found.path
    with sound_copy(database, original) as working:
        why = 'it, or a companion file of it, has changed since it was loaded, or it is not an ordinary closed file'
        path = original
        if may_replace(database.signs, signs_of(original)):
            try:
                os.replace(working, original)
                database.saved = original       # said of the file before anything that can still fail
            except OSError as fault:            # held open by another program: the work goes to a new name
                why = f'it could not be replaced ({fault})'
        if database.saved != original:
            path = db_find.new_database_path(original.parent, database.facts)
            db_writer.name_it(working, path)
            database.saved = path
    if path == original:
        database.signs = signs_of(original)
        say(f'SAVED: {original}, with the work done in memory.')
        return original
    for line in db_build.wrapped([f'SAVED: {path}, a NEW file with the work done in memory.',
                                  f'  {original.name} was NOT replaced and is as it was: {why}.']):
        say(line)
    return path


def save_as(database: Session, new_path, say=print) -> Path:
    """Write the whole database, with the owner's work in it, to a new file; an existing file is never written over.

    database: any Session (in memory or on the file), its work committed.  new_path: the new file.
    Returns its path. Refuses (DatabaseRefused) as check_can_be_saved does, a name in use, a folder that is not
    there, and a save that fails.
    """
    check_can_be_saved(database)
    database.saved = None
    path = Path(os.path.abspath(new_path))
    refuse_name(path, database=True)
    with sound_copy(database, path) as working:
        db_writer.name_it(working, path)
        database.saved = path
    say(f'SAVED: {path}, a new file with the whole database in it.')
    return path


def refuse_name(path: Path, database: bool = False) -> None:
    """Refuse (DatabaseRefused) the name of a new file that is in use, or whose folder is not there; and, for a new
    database, one beside which another database's companion file lies: SQLite would take it for the new one's."""
    if os.path.lexists(path):
        raise DatabaseRefused(f'{path} is already there, and it is never written over. Give another name.')
    if database and not db_writer.is_free(path):
        raise DatabaseRefused(f'beside the name {path} lies a companion file (-journal, -wal or -shm) of another '
                              f'database, which SQLite would take for the new one\'s. Give another name.')
    if not path.parent.is_dir():
        raise DatabaseRefused(f'there is no folder {path.parent} to write {path.name} in.')
