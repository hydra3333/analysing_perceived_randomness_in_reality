r"""What a tree's backups leave out: the owner's own list, BACKUP_EXCLUDE.ini, read and applied.

What this file is for
    A tree may hold, at its top, a list of files its backups are to leave out: large databases above all, which can be
    made again. The list is the owner's own. Each tree has its own; no release holds one and no install writes one; a
    copy of software from a PROD's backup into a QA brings PROD's (installer/copying.py). For example:

        [Folders]
        DB\my_exports
        [Files]
        DB\AV_*.sqlite

    A path is from the tree's folder. In the last part of a [Files] line * is any run of characters and ? exactly one;
    capitals and small letters are the same; every other character means itself. A folder is left out with all under
    it. ; or # begins a remark.

    THE ONE RULE OF WHAT CAN BE LEFT OUT: what lies in DB, and the ranking reports (results\research\<GAME>\reports).
    All else in a tree always goes in, whatever the list says. Within DB these go in all the same: a file an install or
    a copy brought (records\INSTALLED_DB.json names it), so that a backup can still be the source of a copy; the two
    install lists; and, in the backup made before an install or a copy, every file but databases and reports, since a
    file about to be replaced may be named by no record. A database is a .sqlite file with SQLite's three companion
    files, which go or stay with it.

    When in doubt a file goes in: a line that is wrong leaves nothing out and is named, and a list that cannot be read
    leaves nothing out. The list never stops a backup.

Which part of the design it carries out
    exchange/Claude_R064_Short_Design_v0_2_20261230.md, A1 to A3 (RAT-200).

Which of the project's own modules it uses
    research.windows_text    the list's text form

What uses it
    research/backup.py, and the tests. It must work in every tree, so it uses nothing of deploy/ or installer/; the
    install lists of DB (deploy/db_lists.py) match * and ? by the same rules, held together by one table of tests.
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path

from research.windows_text import TextRefused, text_of

# The owner's list, at the top of a tree, and the example that travels with the software.
LIST_NAME = 'BACKUP_EXCLUDE.ini'
# The two kinds of entry, by the section they stand under.
FOLDER, FILE = 'folder', 'file'
SECTIONS = {'folders': FOLDER, 'files': FILE}
COMMENT_STARTS = (';', '#')
# The folder of a tree whose files can be left out, and the parts of a report's path: results/research/<GAME>/reports.
DB_FOLDER = 'db'
REPORTS_START, REPORTS_FOLDER = ('results', 'research'), 'reports'
GAMES = ('powerball', 'ozlotto')
# A database's ending, and those SQLite adds to its name for its companion files.
DATABASE_ENDING = '.sqlite'
COMPANION_ENDINGS = ('-journal', '-wal', '-shm')
# What an install or a copy brought into DB, as installer/db_delivery.py records it (a test holds the two together).
INSTALLED_RECORD = Path('records') / 'INSTALLED_DB.json'
RECORD_FORM, RECORD_KEYS = 'INSTALLED-DB-1', {'format', 'project', 'owner'}
SECTION_KEYS = {'release', 'copied_from_backup', 'files'}                   # and 'fingerprint' in the project's
SHA256_FORM = re.compile(r'[0-9a-f]{64}')
# What no path in the record holds: a character that Windows does not allow in a name, the backslash among them.
NOT_IN_A_PATH = re.compile(r'[<>:"|?*\\\x00-\x1f]')
# The two install lists, which lie at the top of DB (deploy/db_lists.py). What is not committed of them is nowhere else.
ALWAYS_IN = ('db/db_install_project.ini', 'db/db_install_owner.ini')
MEGABYTE = 1024 ** 2


@dataclass(frozen=True)
class Entry:
    """One line of the list. line_number: its line, from 1.  kind: 'folder' or 'file'.  written: as the owner wrote it.
    path: the same from the tree's folder, with forward slashes and small letters, for example 'db/av_*.sqlite'."""
    line_number: int
    kind: str
    written: str
    path: str


@dataclass(frozen=True)
class Selection:
    """What a backup holds and what it leaves out.

    going_in: the paths that go in, from the tree's folder, in order.
    left_out: the paths left out by the list, in order.
    words: what to say of it, one line each; for example ('  left out by BACKUP_EXCLUDE.ini: 2 files, 310 MB',
    '    line 4, DB\\AV_*.sqlite: 2 files').
    """
    going_in: tuple
    left_out: tuple
    words: tuple


def matches(pattern: str, name: str) -> bool:
    """Whether a file's name fits a pattern: * any run of characters, ? exactly one, every other character itself,
    capitals and small letters the same. For example matches('AV_*.sqlite', 'av_x.SQLITE') is True and
    matches('*.*', 'README') is False."""
    form = ''.join({'*': '.*', '?': '.'}.get(character, re.escape(character)) for character in pattern)
    return re.fullmatch(form, name, re.IGNORECASE | re.DOTALL) is not None


def database_of(name: str) -> str | None:
    """The database a file's name belongs to, in small letters: its own if it is one, its database's if it is a
    companion file, or None. For example 'X.sqlite-wal' gives 'x.sqlite', and 'notes.db' gives None."""
    name = name.lower()
    for ending in COMPANION_ENDINGS:
        name = name.removesuffix(ending) if name.endswith(DATABASE_ENDING + ending) else name
    return name if name.endswith(DATABASE_ENDING) else None


def can_be_left_out(path: str) -> bool:
    """Whether a path (small letters, forward slashes) lies where the list has a say: in DB, or in a game's reports.
    A folder's own path counts: 'db' and 'results/research/powerball/reports' are such places."""
    parts = tuple(path.split('/'))
    return parts[0] == DB_FOLDER or (parts[:2] == REPORTS_START and len(parts) > 3 and parts[2] in GAMES
                                     and parts[3] == REPORTS_FOLDER)


def entry_path(written: str, kind: str) -> tuple:
    """Bring one line to a path from the tree's folder, or say why it cannot be used.

    Returns (path, None), for example ('db/av_*.sqlite', None), or (None, why)."""
    path = written.replace('\\', '/').removesuffix('/').lower()
    parts = path.split('/')
    if path.startswith('/') or ':' in path:
        return None, 'a path is from the tree\'s folder, not from a drive or its root'
    if any(part in ('', '.', '..') for part in parts):
        return None, 'the path has an empty part, "." or ".."'
    if any(mark in part for part in (parts if kind == FOLDER else parts[:-1]) for mark in '*?'):
        return None, 'only a file\'s own name can have * or ?, never a folder\'s'
    if not can_be_left_out(path) or (kind == FILE and len(parts) == 1):
        return None, 'a backup always holds this: only what lies in DB, and the reports, can be left out'
    return path, None


def read_list(text: str) -> tuple:
    """Read the list's lines.

    Returns (entries, faults): for example ([Entry(4, 'file', 'DB\\AV_*.sqlite', 'db/av_*.sqlite')], ['line 7,
    "C:\\x": a path is from the tree's folder, not from a drive or its root']). A line that begins with [
    can only be a heading; under one that is not whole, or neither of the two, every line is a fault, never taken for
    one of the section before."""
    entries, faults, kind = [], [], None
    for line_number, line in enumerate(text.splitlines(), 1):
        written = line.strip()
        if not written or written.startswith(COMMENT_STARTS):
            continue
        if written.startswith('['):
            kind = SECTIONS.get(written[1:-1].strip().lower()) if written.endswith(']') else None
            if kind is None:
                faults.append(f'line {line_number}, "{written}": the two headings are [Folders] and [Files], each '
                              f'alone on its line')
            continue
        path, why = entry_path(written, kind) if kind else (None, 'it stands under neither [Folders] nor [Files]')
        if why:
            faults.append(f'line {line_number}, "{written}": {why}')
        else:
            entries.append(Entry(line_number, kind, written, path))
    return entries, faults


def list_of(tree_root: Path) -> tuple:
    """The list of a tree: (entries, what is wrong with it, line by line), or (None, []) if the tree has none. A list
    that cannot be read has no entry and one fault."""
    try:
        text = text_of((Path(tree_root) / LIST_NAME).read_bytes(), 'it')
    except FileNotFoundError:
        return None, []
    except (OSError, TextRefused) as fault:
        return [], [f'the list cannot be read ({fault})']
    return read_list(text)


def each_name_once(pairs: list) -> dict:
    """A JSON object as a dict, for json.loads. Refuses (ValueError) one that gives a name twice, of which a dict would
    keep the last without a word."""
    if len(dict(pairs)) != len(pairs):
        raise ValueError('it gives one name twice')
    return dict(pairs)


def section_is_sound(section: dict, is_project: bool) -> bool:
    """Whether a section of the record is as installer/db_delivery.py writes it. What is no section at all may raise
    TypeError, KeyError or AttributeError instead."""
    release = section['release']
    texts = [section['copied_from_backup'], release['name'], release['time']]
    return (set(section) == SECTION_KEYS | ({'fingerprint'} if is_project else set())
            and set(release) == {'name', 'time'} and all(type(text) is str for text in texts)
            and (not is_project or SHA256_FORM.fullmatch(section['fingerprint']) is not None)
            and all(SHA256_FORM.fullmatch(digest) and not NOT_IN_A_PATH.search(path)
                    and not any(part in ('', '.', '..') for part in path.split('/'))
                    for path, digest in section['files'].items()))


def installed_files(tree_root: Path) -> set | None:
    """What the tree's record says an install or a copy brought into DB, as paths from the tree's folder in small
    letters, for example {'db/db_build.bat'}; an empty set if there is no record (a copy then brings nothing of DB);
    None if the record is there and cannot be made out: it must be as installer/db_delivery.py writes it, or a damaged
    one could pass for one that names less."""
    try:
        record = json.loads((Path(tree_root) / INSTALLED_RECORD).read_bytes(), object_pairs_hook=each_name_once)
        if set(record) != RECORD_KEYS or record['format'] != RECORD_FORM:
            return None
        found = set()
        for whose in ('project', 'owner'):
            if whose == 'project' and record[whose] is None:
                continue                                    # a tree that was never given the project's set
            if not section_is_sound(record[whose], whose == 'project'):
                return None
            found |= {f'{DB_FOLDER}/{path.lower()}' for path in record[whose]['files']}
        return found
    except FileNotFoundError:
        return set()
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return None


def covers(entry: Entry, path: str) -> bool:
    """Whether an entry names a file. path: from the tree's folder, in small letters. A companion file is judged by
    its database's name, so that the two always go together."""
    if entry.kind == FOLDER:
        return path.startswith(entry.path + '/')
    folder, _, pattern = entry.path.rpartition('/')
    here, _, name = path.rpartition('/')
    return here == folder and matches(pattern, database_of(name) or name)


def size_of(tree_root: Path, paths) -> int:
    """The bytes of some files of a tree together, for the words alone: one that cannot be looked at counts nothing,
    since a file that is left out must never stop a backup."""
    total = 0
    for path in paths:
        try:
            total += (Path(tree_root) / path).stat().st_size
        except OSError:
            continue
    return total


def select(tree_root: Path, paths: list, before_change: bool = False) -> Selection:
    """Divide a tree's files into what a backup holds and what it leaves out.

    tree_root: the tree's folder.  paths: every file a backup could hold, from that folder, with forward slashes.
    before_change: True for the backup made before an install or a copy, which leaves out only databases and reports.
    Returns the Selection."""
    entries, faults = list_of(tree_root)
    if entries is None:
        return Selection(tuple(paths), (), (f'  no {LIST_NAME} in this tree: nothing is left out',))
    installed = installed_files(tree_root) if entries else set()
    going_in, left_out, found, kept = [], [], dict.fromkeys(entries, 0), 0
    for path in paths:
        small = path.lower()
        entry = next((one for one in entries if covers(one, small)), None)
        if entry is not None and small.startswith(f'{DB_FOLDER}/') and database_of(small) is None and (
                before_change or installed is None or small in installed or small in ALWAYS_IN):
            entry, kept = None, kept + 1
        if entry is None:
            going_in.append(path)
        else:
            left_out.append(path)
            found[entry] += 1
    words = [f'  left out by {LIST_NAME}: {len(left_out):,} file(s), {size_of(tree_root, left_out) / MEGABYTE:,.0f} MB']
    words += [f'    line {entry.line_number}, {entry.written}: {count:,} file(s)' for entry, count in found.items()]
    if kept:
        words.append(f'    {kept:,} more file(s) it names go in all the same: ' + (
            'before a change only databases and reports are left out' if before_change else
            'installed software, or the install lists'))
    if installed is None:
        words.append(f'    WARNING: {INSTALLED_RECORD} cannot be made out, so only databases and reports are left out')
    words += [f'    NOT USED: {fault}' for fault in faults]
    return Selection(tuple(going_in), tuple(left_out), tuple(words))
