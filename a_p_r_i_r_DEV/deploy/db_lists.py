"""The one reader of the two lists that say which files of DEV's DB folder are installed in the other trees.

What this file is for
    The results database (R-052) lives in the DB folder of a tree, where the owner also keeps his own work. Two
    short lists directly in DEV's DB folder say which of its files travel to the other trees: the project's list
    (DB_INSTALL_PROJECT.ini) and the owner's own (DB_INSTALL_OWNER.ini). This file reads a list, refuses every
    entry the design refuses, works out the files a list resolves to on disk, and says where the owner's list
    overlaps the project's. It changes nothing on disk. A list at fault is never read as empty and never gives a
    part of a set: the reading carries its faults, each in plain words, and the caller refuses on any of them.

    In the last part of a [Files] entry * is any run of characters and ? exactly one, capitals and small letters the
    same: such a PATTERN names the files that fit it when the list is read. One that finds nothing is a warning and no
    fault; the owner's passes over every file the project's list covers, and says how many. The release holds the
    names found, never a pattern.

Which part of the specification it carries out
    doc/Predictive_Randomness_R052_Delivery_And_Working_Design_v0_8.md (RAT-193), section 3.2: the two lists; the
    patterns: exchange/Claude_R064_Short_Design_v0_2_20261230.md, part B (RAT-201).

Which of the project's own modules it uses
    file_form (deploy/)     is_link: whether a path is a link, a junction or another reparse point, never followed

What uses it
    deploy/dev_tools.py (DEV's approval of DB) and deploy/release_tools.py (a release's two sets);
    DB/system/db_software.py (the build of a database in DEV, where there is no installed record to say which files
    are the project's); and the tests. The list of what a backup leaves out (src/research/backup_exclude.py) matches
    * and ? by the same rules, in code of its own, since that must work in every tree and this is DEV's alone: one
    table of tests holds the two together.
"""
from __future__ import annotations

import hashlib
import os
import re
import stat
from dataclasses import dataclass
from pathlib import Path

import file_form

# The folder of a tree that holds the database facility and the owner's own work, from the tree root.
DB_FOLDER = 'DB'
# The two lists, directly in that folder. The project's is part of DB's approval and travels; the owner's stays.
PROJECT_LIST = 'DB_INSTALL_PROJECT.ini'
OWNER_LIST = 'DB_INSTALL_OWNER.ini'
# What the project's list must cover, or its approval would not travel with it: the list itself, and the place of the
# approval's flag (installer/layout.py's DB_FLAG, which a test holds equal; it need not be there before the first).
ALWAYS_THE_PROJECTS = (PROJECT_LIST, 'system/I_AM_INSTALLABLE')
# The two sections a list may have, as written between square brackets; compared without regard to case.
FOLDERS_SECTION = 'Folders'
FILES_SECTION = 'Files'
# The two kinds of entry: everything under a folder, to any depth; or one file.
FOLDER, FILE = 'folder', 'file'
# A line that begins with one of these is a comment and is passed over.
COMMENT_STARTS = (';', '#')
# The UTF-8 signature. The project's list is project text and may not begin with it (RAT-142); the owner's list
# is his own file, which no file-form rule applies to, so one that Notepad put there is passed over.
SIGNATURE = '\ufeff'
# A database and SQLite's three companion files: never an entry and never part of a set, whichever list a
# folder is on (a database holds draw values and his research, and is built in each tree, not delivered).
DATABASE_ENDINGS = ('.sqlite', '.sqlite-journal', '.sqlite-wal', '.sqlite-shm')
# Python's caches, likewise never part of a set.
CACHE_FOLDER = '__pycache__'
CACHE_ENDINGS = ('.pyc', '.pyo')
# A file still being written: the name the installer gives a file while it copies it (installer/planner.py).
UNFINISHED_ENDINGS = ('.writing',)
# The names Windows keeps for devices, with or without an extension; a path with one cannot be relied on.
WINDOWS_DEVICE_NAMES = frozenset(['CON', 'PRN', 'AUX', 'NUL'] + [f'COM{n}' for n in range(1, 10)]
                                 + [f'LPT{n}' for n in range(1, 10)])
# The two characters of a pattern, and the characters Windows does not allow in a file's name (those two among them;
# the colon is also how a drive is written).
WILDCARDS = '*?'
WINDOWS_FORBIDDEN_CHARACTERS = '<>:"|?*'
# What the owner does about any fault of a list, said at the end of each one (the design's words).
WHAT_TO_DO = 'Correct the list, or restore what it names, and run the command again.'


@dataclass(frozen=True)
class Entry:
    """One entry of a list.  line_number: its line in the list, from 1.  kind: FOLDER or FILE.  written: as the
    list has it, for example 'a\\b\\c.d.sql'.  path: from the DB folder with forward slashes, 'a/b/c.d.sql'."""
    line_number: int
    kind: str
    written: str
    path: str

    @property
    def is_pattern(self) -> bool:
        """True if the entry names files by a pattern, as 'mywork/*.sql' does."""
        return any(mark in self.path for mark in WILDCARDS)


@dataclass(frozen=True)
class Reading:
    """What reading one list found.  list_name: PROJECT_LIST or OWNER_LIST.  present: whether the list is there.
    entries: its sound entries, in the list's order.  files: the files they resolve to on disk, from the DB folder
    with forward slashes, in order, each once; () if the list has any fault.  faults: each fault in plain words,
    () if the list is sound. An absent owner's list is sound and resolves to no file: a selection of none.
    warnings: what is to be said of a pattern that found nothing, or that passed over files of the project's."""
    list_name: str
    present: bool
    entries: tuple
    files: tuple
    faults: tuple
    warnings: tuple = ()

    @property
    def sound(self) -> bool:
        """True if the list has no fault. Only a sound reading's files may be used."""
        return not self.faults


def _where(list_name: str, line_number: int | None, written: str | None) -> str:
    """Which line of which list is meant, for example 'DB_INSTALL_OWNER.ini, line 4, "..\\x.sql"'."""
    return (list_name + (f', line {line_number}' if line_number is not None else '')
            + (f', "{written}"' if written is not None else ''))


def _fault(list_name: str, line_number: int | None, written: str | None, why: str) -> str:
    """One fault in the project's form: what and where, why, and what to do. For example
    'DB_INSTALL_OWNER.ini, line 4, "..\\x.sql": it climbs out of the DB folder. Correct the list, ...'."""
    return f'{_where(list_name, line_number, written)}: {why}. {WHAT_TO_DO}'


def matches(pattern: str, name: str) -> bool:
    """Whether a file's name fits a pattern: * any run of characters, ? exactly one, every other character itself,
    capitals and small letters the same. For example matches('*.sql', 'Mine.SQL') is True and matches('*.*', 'README')
    is False."""
    form = ''.join({'*': '.*', '?': '.'}.get(character, re.escape(character)) for character in pattern)
    return re.fullmatch(form, name, re.IGNORECASE | re.DOTALL) is not None


def never_carried(name: str) -> bool:
    """Whether a file's name marks it as never part of a set: a database or one of SQLite's companions, one of
    Python's cache files, or a file still being written. For example never_carried('DB_X.sqlite-wal') is True.
    name: the file's own name, without its folders."""
    return name.lower().endswith(DATABASE_ENDINGS + CACHE_ENDINGS + UNFINISHED_ENDINGS)


def entry_path(written: str, kind: str = FILE) -> tuple:
    """Bring one entry to a path from the DB folder, or say why it is refused.

    written: the entry as the list has it, with either slash; one slash at its end is allowed.  kind: FOLDER or FILE.
    Returns (path, None), for example ('a/b/*.sql', None), or (None, why) for an entry the design refuses: * or ? in a
    folder's name; an absolute path; one that climbs out of DB or is DB itself; a name Windows keeps for a device,
    does not allow or treats ambiguously; a database; a file never carried; the owner's list itself; anything in one of
    Python's cache folders, which no backup holds.
    """
    path = written.replace('\\', '/')
    folders, _, name = path.rpartition('/')
    if any(mark in (path if kind == FOLDER or not name else folders) for mark in WILDCARDS):
        return None, 'it has * or ? in a folder\'s name, and only a file\'s own name can have one'
    if path.startswith('/') or (len(path) > 1 and path[1] == ':'):
        return None, 'it is an absolute path, and an entry is a path from the DB folder'
    path = path[:-1] if path.endswith('/') else path
    parts = path.split('/')
    if path in ('', '.'):
        return None, 'it is the DB folder itself, and a list names what is inside it'
    for part in parts:
        if part == '..':
            return None, 'it climbs out of the DB folder'
        if part in ('', '.'):
            return None, 'it has an empty or a dot part, so the path it means is not plain'
        if any((character in WINDOWS_FORBIDDEN_CHARACTERS and character not in WILDCARDS) or ord(character) < 32
               for character in part):                      # * and ? can stand in the last part alone, checked above
            return None, f'"{part}" has a character Windows does not allow in a name'
        if part != part.rstrip(' .') or part != part.lstrip(' '):
            return None, (f'"{part}" begins with a space, or ends with a space or a dot, which Windows treats '
                          f'ambiguously')
        if part.split('.')[0].upper() in WINDOWS_DEVICE_NAMES:
            return None, f'"{part}" is a name Windows keeps for a device'
        if part.lower() == CACHE_FOLDER:
            return None, f'it is, or lies in, a {CACHE_FOLDER} folder, which no backup holds and no list sends'
    if parts[-1].lower().endswith(DATABASE_ENDINGS):
        return None, 'it is a database or one of its companion files, and a database is never installed from a list'
    if never_carried(parts[-1]):
        return None, 'it is a cache file or a file still being written, which is never part of a set'
    if path.lower() == OWNER_LIST.lower():
        return None, 'it is the owner\'s list itself, which stays in DEV'
    return path, None


def parse_list(text: str, list_name: str) -> tuple:
    """Read the lines of a list into entries.

    text: the list's text.  list_name: for the messages.
    Returns (entries, faults): for example ([Entry(2, 'folder', 'system', 'system'), ...], []). A fault is a line
    before any section, a section that is neither Folders nor Files, a refused entry, or an entry that is another
    again apart from case and slashes.
    """
    entries, faults, kind, seen = [], [], None, {}
    for line_number, line in enumerate(text.splitlines(), 1):
        written = line.strip()
        if not written or written.startswith(COMMENT_STARTS):
            continue
        if written.startswith('[') and written.endswith(']'):
            section = written[1:-1].strip().lower()
            kind = {FOLDERS_SECTION.lower(): FOLDER, FILES_SECTION.lower(): FILE}.get(section)
            if kind is None:
                faults.append(_fault(list_name, line_number, written, f'a list has two sections, [{FOLDERS_SECTION}] '
                                     f'and [{FILES_SECTION}], and this is neither'))
            continue
        if kind is None:
            faults.append(_fault(list_name, line_number, written, f'it stands under no section, so it cannot be told '
                                 f'whether it is a folder or a file; put it under [{FOLDERS_SECTION}] or '
                                 f'[{FILES_SECTION}]'))
            continue
        path, why = entry_path(written, kind)
        if why:
            faults.append(_fault(list_name, line_number, written, why))
            continue
        if path.lower() in seen:
            faults.append(_fault(list_name, line_number, written, f'it is the entry of line {seen[path.lower()]} '
                                 f'again (names are compared without regard to case)'))
            continue
        seen[path.lower()] = line_number
        entries.append(Entry(line_number, kind, written, path))
    return entries, faults


def _link_on_the_way(db_folder: Path, path: str) -> str | None:
    """The first part of a path from the DB folder that is a link or a junction, or None. For example 'a/b' if
    DB/a/b is a junction and the entry is 'a/b/c.sql'. The DB folder itself is looked at too ('' is returned)."""
    if file_form.is_link(db_folder):
        return ''
    parts = path.split('/')
    for count in range(1, len(parts) + 1):
        if file_form.is_link(db_folder.joinpath(*parts[:count])):
            return '/'.join(parts[:count])
    return None


def _fail(fault: OSError) -> None:
    """Pass on a folder that cannot be listed, which os.walk would otherwise leave out without a word."""
    raise fault


def files_of_pattern(db_folder: Path, entry: Entry) -> tuple:
    """The files that fit one pattern now, directly in its folder, as files_of_entry gives them: ([], None) if none
    does. Folders, databases, Python's caches, files still being written and the owner's list are passed over."""
    folder, _, pattern = entry.path.rpartition('/')
    linked = _link_on_the_way(db_folder, folder)
    if linked is not None:
        return None, f'"{linked or DB_FOLDER}" is a link or a junction, and a list is never followed through one'
    place, found = db_folder / folder, []
    if not place.is_dir():
        return None, f'no folder "{folder}" is in the DB folder'
    try:
        for name in sorted(os.listdir(place)):
            path = f'{folder}/{name}' if folder else name
            if not matches(pattern, name) or never_carried(name) or path.lower() == OWNER_LIST.lower():
                continue
            if file_form.is_link(place / name):
                return None, f'"{path}" is a link or a junction, and a list is never followed through one'
            if stat.S_ISDIR(os.lstat(place / name).st_mode):
                continue
            if not stat.S_ISREG(os.lstat(place / name).st_mode):
                return None, f'"{path}" is not an ordinary file'
            found.append(path)
    except OSError as fault:
        return None, (f'its folder cannot be listed whole ({type(fault).__name__}: {fault}), and a set is never given '
                      f'in part')
    return found, None


def files_of_entry(db_folder: Path, entry: Entry) -> tuple:
    """The files one sound entry resolves to on disk now (a pattern: files_of_pattern).

    db_folder: the tree's DB folder.  entry: a file or a folder entry.
    Returns (files, why): for example (['my_research_tools/a.py', 'my_research_tools/deep/b.sql'], None); a folder
    with nothing to carry gives ([], None). Databases, Python's caches and files still being written under a
    listed folder are passed over. (None, why) if the entry names what is not there, a folder where a file is
    meant or the reverse, passes through or holds a link or a junction, or if anything under a folder cannot be
    listed or looked at: a set is never given in part.
    """
    if entry.is_pattern:
        return files_of_pattern(db_folder, entry)
    linked = _link_on_the_way(db_folder, entry.path)
    if linked is not None:
        return None, f'"{linked or DB_FOLDER}" is a link or a junction, and a list is never followed through one'
    place = db_folder.joinpath(*entry.path.split('/'))
    if entry.kind == FILE:
        if place.is_dir():
            return None, f'it is under [{FILES_SECTION}] and is a folder; put it under [{FOLDERS_SECTION}]'
        if not place.is_file():
            return None, 'no such file is in the DB folder'
        return [entry.path], None
    if place.is_file():
        return None, f'it is under [{FOLDERS_SECTION}] and is a file; put it under [{FILES_SECTION}]'
    if not place.is_dir():
        return None, 'no such folder is in the DB folder'
    found = []
    try:
        for current, folders, names in os.walk(place, onerror=_fail):
            folders[:] = sorted(name for name in folders if name.lower() != CACHE_FOLDER)    # in any case, as Windows
            relative = Path(current).relative_to(db_folder).as_posix()
            for name in folders + sorted(names):
                if file_form.is_link(Path(current) / name):
                    return None, (f'"{relative}/{name}" is a link or a junction, and a list is never followed '
                                  f'through one')
            for name in sorted(names):
                if never_carried(name):
                    continue
                if not stat.S_ISREG(os.lstat(Path(current) / name).st_mode):
                    return None, f'"{relative}/{name}" is not an ordinary file'
                found.append(f'{relative}/{name}')
    except OSError as fault:
        return None, (f'not everything under it can be listed ({type(fault).__name__}: {fault}), and a set is never '
                      f'given in part')
    return found, None


def read_list(db_folder: Path, list_name: str, project_entries=()) -> Reading:
    """Read one list and resolve it against the disk.

    db_folder: the tree's DB folder.  list_name: PROJECT_LIST or OWNER_LIST.  project_entries: for the owner's list, the
    entries of the project's: a pattern of his passes over every file one of them covers.
    Returns a Reading. The owner's list absent is a sound reading with no file (a selection of none); the
    project's list absent is a fault. Absent means that nothing of that name is there: a folder, a link or a name
    that cannot be looked at in the list's place is a fault of either list, never an absence. Any fault leaves
    files empty: a list is never resolved in part. For example
    Reading('DB_INSTALL_OWNER.ini', True, (Entry(5, 'file', 'prize_analysis.py', 'prize_analysis.py'),),
    ('prize_analysis.py',), ()).
    """
    db_folder, mine = Path(db_folder), list_name == OWNER_LIST
    place = db_folder / list_name
    try:
        kind = os.lstat(place).st_mode
    except FileNotFoundError:
        if mine:
            return Reading(list_name, False, (), (), ())
        return Reading(list_name, False, (), (), (_fault(list_name, None, None, f'the list is not in {db_folder}'),))
    except OSError as fault:
        return Reading(list_name, True, (), (), (_fault(list_name, None, None, f'it cannot be looked at ({fault})'),))
    if file_form.is_link(place) or not stat.S_ISREG(kind):
        return Reading(list_name, True, (), (), (_fault(list_name, None, None, 'what is there under that name is a '
                                                        'folder, a link or a junction, not an ordinary file'),))
    try:
        text = place.read_bytes().decode('utf-8')
    except (OSError, UnicodeDecodeError) as fault:
        return Reading(list_name, True, (), (), (_fault(list_name, None, None, f'it cannot be read as UTF-8 text '
                                                        f'({fault})'),))
    if '\x00' in text or (text.startswith(SIGNATURE) and not mine):
        return Reading(list_name, True, (), (), (_fault(list_name, None, None, 'it holds a NUL or begins with the '
                                                        'UTF-8 signature, which no project text file may'),))
    entries, faults = parse_list(text.removeprefix(SIGNATURE), list_name)
    if not mine:
        faults += [_fault(list_name, None, None, f'it does not name "{path}", by itself or by its folder, and the '
                                                 f'approval of the project\'s files goes with that file')
                   for path in ALWAYS_THE_PROJECTS if not any(_covers(entry, path) for entry in entries)]
    files, taken, warnings = [], {}, []
    for entry in entries:
        found, why = files_of_entry(db_folder, entry)
        if entry.is_pattern and not why:
            his = [path for path in found if not any(_covers(theirs, path) for theirs in project_entries)]
            if not found or len(his) < len(found):
                warnings.append(f'{_where(list_name, entry.line_number, entry.written)}: ' + (
                    'no file fits it now, so it sends nothing' if not found else
                    f'{len(found) - len(his)} file(s) that fit it are the project\'s own, and are passed over'))
            found = his
        for path in found or []:
            other = taken.setdefault(path.lower(), path)
            if other == path:
                files += [] if path in files else [path]
            elif not os.path.samefile(db_folder / other, db_folder / path):
                why = f'it brings "{path}" beside "{other}", and Windows cannot hold two names that differ only in case'
        if why:
            faults.append(_fault(list_name, entry.line_number, entry.written, why))
    if faults:
        return Reading(list_name, True, tuple(entries), (), tuple(faults), tuple(warnings))
    return Reading(list_name, True, tuple(entries), tuple(sorted(files, key=lambda path: (path.lower(), path))), (),
                   tuple(warnings))


def digests_of(tree_root: Path, reading: Reading) -> dict:
    """The files of a sound reading with the SHA-256 of each as it lies there now, {path from the DB folder: 64
    hexadecimal characters}, for example {'DB_BUILD.bat': 'ab12...'}. Raises OSError if one cannot be read."""
    folder = Path(tree_root) / DB_FOLDER
    return {path: hashlib.sha256((folder / path).read_bytes()).hexdigest() for path in reading.files}


def _covers(outer: Entry, inner_path: str) -> bool:
    """Whether an entry is a path or, being a folder entry, holds it, or, being a pattern, is fitted by it; names
    compared without regard to case. For example a folder entry 'system' covers 'system/tools/sqlite3.exe' and
    'SYSTEM', and a pattern 'kit/*.sql' covers 'kit/One.SQL'."""
    outer_path, inner_path = outer.path.lower(), inner_path.lower()
    if outer.is_pattern:
        (folder, _, pattern), (here, _, name) = outer_path.rpartition('/'), inner_path.rpartition('/')
        return here == folder and matches(pattern, name)
    return inner_path == outer_path or (outer.kind == FOLDER and inner_path.startswith(outer_path + '/'))


def overlap_faults(owner_entries, project_entries) -> list:
    """Where the owner's list overlaps the project's: an entry of his that is, lies inside or holds one of the
    project's. Each is a fault of his list, in plain words; [] if the two are apart. For example his folder
    entry 'examples' against the project's folder 'examples', or his file 'system/x.py' against it. A pattern of his is
    no fault: it passes over the project's files (read_list). Nor is a folder of his that a pattern of the project's
    would fit by its name alone, since a pattern finds files."""
    faults = []
    for mine in owner_entries:
        for theirs in project_entries:
            if mine.is_pattern:
                break
            if (_covers(theirs, mine.path) and not (theirs.is_pattern and mine.kind == FOLDER)) or _covers(
                    mine, theirs.path):
                faults.append(_fault(OWNER_LIST, mine.line_number, mine.written, f'it is, lies inside or holds '
                                     f'"{theirs.written}" of the project\'s list ({PROJECT_LIST}, line '
                                     f'{theirs.line_number}), and one path cannot be on both lists'))
                break
    return faults


def read_both(tree_root: Path) -> tuple:
    """Read the project's list and the owner's of a tree, the owner's also against the project's for overlap.

    tree_root: the tree (DEV).
    Returns (project, owner), two Readings. An overlap is a fault of the owner's reading, and empties its files.
    The overlap is looked for among the entries that could be read of each list, so a fault of the project's list
    is reported by the project's reading and not hidden by this.
    """
    db_folder = Path(tree_root) / DB_FOLDER
    project = read_list(db_folder, PROJECT_LIST)
    owner = read_list(db_folder, OWNER_LIST, project.entries)
    overlaps = overlap_faults(owner.entries, project.entries)
    if overlaps:
        owner = Reading(owner.list_name, owner.present, owner.entries, (), owner.faults + tuple(overlaps),
                        owner.warnings)
    return project, owner
