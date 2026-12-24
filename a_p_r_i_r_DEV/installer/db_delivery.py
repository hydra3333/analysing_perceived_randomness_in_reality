r"""The delivery of the database facility's files (a tree's DB folder), by a release or by a copy from a backup.

What this file is for
    A tree's DB folder holds the project's database software beside the owner's own work and his databases (R-052).
    A release may bring two sets of files into it: the project's software, approved in DEV by itself
    (Make_Installable.bat DB), and the files the owner chose in his own list. This file holds everything the
    installer does with them:
      what a release's list of them looks like, and the check of the unpacked release against it;
      the tree's own record of them, records\INSTALLED_DB.json: a section for the project's set and one for his;
      what a release or a staged backup delivers;
      the plan for a tree (put in place, replaced, removed, passed from one owner to the other), carrying it out,
      and verifying it before the record is written.
    One rule for a file that arrives, from either list: it is put in place, and whatever lies at that path is
    replaced. Only files that are named are ever touched: a file is removed only if this tree's record names it as the
    project's and a new project set arrives without it, and never where that record is itself in doubt and the file is
    not the one it gives (removals_of). No folder is ever replaced, emptied or removed, and nothing
    walks the DB folder of a tree or of a backup, so his unlisted files and his databases are never touched. None of
    this is part of the engine: no forecast, score or report is made again on its account.

Which part of the specification it carries out
    doc/Predictive_Randomness_R052_Delivery_And_Working_Design_v0_8.md (RAT-193): sections 6.3 and 6.4 (the release,
    its check, the install), 7 (the installed record), 9 (a copy from a backup).

Which of the project's own modules it uses
    installer.layout          the DB folder, its flag, its record, and how a set's fingerprint is made
    research.code_identity    sha256_of_file
    research.method_flags     how the approval flag stands against the files
    research.windows_text     the project's text form, for the record

What uses it
    installer/release_check.py, installer/planner.py, installer/receiver.py and installer/copying.py; in DEV
    deploy/dev_tools.py and deploy/release_tools.py; and the tests.
"""
from __future__ import annotations

import json
import os
import re
import stat
import tempfile
import textwrap
from dataclasses import dataclass, field
from pathlib import Path

from installer import layout
from research import method_flags
from research.code_identity import sha256_of_file
from research.windows_text import TextRefused, text_bytes, text_of

# The form of DB's installed record, named in it, so that a later form is told apart.
RECORD_FORM = 'INSTALLED-DB-1'
# The two sections of the record, and whose the files of each are.
PROJECT, OWNER = 'project', 'owner'
WHOSE = {PROJECT: 'the project\'s', OWNER: 'the owner\'s'}
# What each section holds, by its keys.
PROJECT_KEYS = {'release', 'copied_from_backup', 'fingerprint', 'files'}
OWNER_KEYS = {'release', 'copied_from_backup', 'files'}
# A SHA-256 as the project writes it.
SHA256_FORM = re.compile(r'[0-9a-f]{64}')
# What no list may carry (deploy/db_lists.py, which DEV alone has; a test holds the two together): a database and its
# three companion files. A record or a release that names one is not of its form, so that none is ever written or
# removed by name.
DATABASE_ENDINGS = ('.sqlite', '.sqlite-journal', '.sqlite-wal', '.sqlite-shm')
# The names Windows keeps for devices, and the characters it does not allow in a name.
WINDOWS_DEVICE_NAMES = frozenset(['CON', 'PRN', 'AUX', 'NUL'] + [f'COM{n}' for n in range(1, 10)]
                                 + [f'LPT{n}' for n in range(1, 10)])
WINDOWS_FORBIDDEN_CHARACTERS = '<>:"|?*\\'
# The ending of the temporary file an arriving file is written to (one no list carries: db_lists.UNFINISHED_ENDINGS).
UNFINISHED_SUFFIX = '.writing'
# How wide the boxed message is.
BOX_WIDTH = 78
# How a tree gets database software, said wherever it is left without.
REMEDY = ('a release that carries the project\'s DB software (in DEV: Make_Installable.bat DB, then Make_Release.bat), '
          'installed')


@dataclass(frozen=True)
class Delivery:
    """What a release or a staged backup brings into a tree's DB folder.

    source: the DB folder the files are read from.  words: what it is, for messages: 'this release', 'this backup'.
    project, owner: the two sections as the tree's record is to have them (see read_record); project is None if no
    project set comes; owner is None only where nothing of DB moves at all.
    skipped: his files that the backup's record names and the backup lacks.  edited: his files that differ in the
    backup from what was installed there.  notes: plain lines.  unlike: why the tree's DB software will not be a whole
    clone of the backup's, a sentence or two each.  withheld: the backup has a project set, and it is left out.
    """
    source: Path
    words: str
    project: dict | None
    owner: dict | None
    skipped: tuple = ()
    edited: tuple = ()
    notes: tuple = ()
    unlike: tuple = ()
    withheld: bool = False

    @property
    def is_copy(self) -> bool:
        """True for a delivery from a backup."""
        return self.words == 'this backup'


@dataclass(frozen=True)
class DatabasePlan:
    """What a delivery would do in one tree, worked out from both as they are; two equal plans do the same.

    source: the DB folder the files are read from.  digests: every arriving file with its SHA-256.
    writes: those of them to be put in place (not there, or other bytes there).  removals: the project's files that go.
    record: the record the tree is to have, None if it is to have none.  record_changes: whether that differs from
    the one it has.  lines: the plan, for the owner.  box: the message that cannot be missed, () if there is none.
    problems: why it cannot be carried out; nothing is changed if there is any.
    """
    source: Path | None = None
    digests: dict = field(default_factory=dict)
    writes: tuple = ()
    removals: tuple = ()
    record: dict | None = None
    record_changes: bool = False
    lines: tuple = ()
    box: tuple = ()
    problems: tuple = ()

    @property
    def anything(self) -> bool:
        """True if carrying it out would change the tree: a file, or the record alone."""
        return bool(self.writes or self.removals or self.record_changes)


def key_of(path: str) -> str:
    """The one way two paths of DB are compared: as Windows does, without regard to case. key_of('System/A.py') is
    'system/a.py'."""
    return path.lower()


def fingerprint_of(digests: dict) -> str:
    """The fingerprint of the project's set: layout.digests_fingerprint over its files, the approval flag left out.
    digests: {path from the DB folder: its SHA-256}. The build works out the same (DB/system/db_software.py)."""
    return layout.digests_fingerprint({path: digest for path, digest in digests.items() if path != layout.DB_FLAG})


def name_problem(path) -> str | None:
    """Why a text is not a plain path of a file from the DB folder that Windows takes as written, or None. For example
    name_problem('../x.sql') is 'it climbs out of the DB folder'."""
    if type(path) is not str or not path:
        return 'it is not a path'
    for part in path.split('/'):
        if part == '..':
            return 'it climbs out of the DB folder'
        if part in ('', '.') or any(letter in WINDOWS_FORBIDDEN_CHARACTERS or ord(letter) < 32 for letter in part):
            return 'it is not a plain path from the DB folder'
        if part.endswith((' ', '.')) or part.split('.')[0].upper() in WINDOWS_DEVICE_NAMES:
            return 'it has a name that Windows does not take as it is written'
    return 'it is a database or a companion file of one' if path.lower().endswith(DATABASE_ENDINGS) else None


def files_problem(files, *others) -> str | None:
    """Why a set of files is not of its form, or None: {path: SHA-256}, each path plain, no two of them (nor of the
    other sets given) the same apart from case, and none a folder of another."""
    if type(files) is not dict:
        return 'its files are not named with their SHA-256'
    for path, digest in files.items():
        if name_problem(path):
            return f'"{path}": {name_problem(path)}'
        if type(digest) is not str or not SHA256_FORM.fullmatch(digest):
            return f'"{path}" has no SHA-256'
    keys = [key_of(path) for named in (files, *others) for path in named]
    if len(set(keys)) != len(keys):
        return 'it names one path twice (names are compared without regard to case)'
    folders = {key.rsplit('/', count)[0] for key in keys for count in range(1, key.count('/') + 1)}
    return 'it names one path both as a file and as a folder' if folders & set(keys) else None


def section_problem(section, whose: str) -> str | None:
    """Why a section of DB's record is not of its form, or None."""
    keys = PROJECT_KEYS if whose == PROJECT else OWNER_KEYS
    if type(section) is not dict or set(section) != keys:
        return f'it does not hold exactly {", ".join(sorted(keys))}'
    release = section['release']
    if type(release) is not dict or set(release) != {'name', 'time'} or not all(
            type(value) is str for value in release.values()):
        return 'its release is not a name and a time'
    if type(section['copied_from_backup']) is not str:
        return 'the backup it was copied from is not a text'
    if whose == PROJECT and (type(section['fingerprint']) is not str
                             or not SHA256_FORM.fullmatch(section['fingerprint'])):
        return 'it has no fingerprint'
    return files_problem(section['files'])


def record_problem(record) -> str | None:
    """Why DB's record, whole, is not of its form, or None."""
    if type(record) is not dict or record.get('format') != RECORD_FORM or set(record) != {'format', PROJECT, OWNER}:
        return f'it is not a record of the form {RECORD_FORM}'
    for whose in (PROJECT, OWNER):
        problem = None if whose == PROJECT and record[PROJECT] is None else section_problem(record[whose], whose)
        if problem:
            return f'its section "{whose}": {problem}'
    if record[PROJECT] is not None and files_problem(record[PROJECT]['files'], record[OWNER]['files']):
        return 'its two sections do not go together: one path is in both, or is a file in one and a folder in the other'
    return None


def each_name_once(pairs: list) -> dict:
    """A JSON object as a dict, for json.loads. Refuses (ValueError) one that gives a name twice, of which a dict would
    keep the last without a word."""
    if len(dict(pairs)) != len(pairs):
        raise ValueError('it gives one name twice')
    return dict(pairs)


def read_record(tree_root: Path) -> tuple:
    """A tree's record of its delivered DB files, read and checked whole: (record, None); (None, None) if it has none;
    (None, why) if there is one that cannot be read or is not of its form.

    The record is {'format': 'INSTALLED-DB-1', 'project': a section or None, 'owner': a section}, a section being
    {'release': {'name', 'time'}, 'copied_from_backup': '' or a backup's name, 'files': {path from DB: SHA-256}}, the
    project's with its set's 'fingerprint' too. Nothing is ever written or removed on the word of a record that
    fails any of this."""
    path = Path(tree_root) / layout.DB_RECORD
    try:
        record = json.loads(text_of(path.read_bytes(), str(path)), object_pairs_hook=each_name_once)
    except FileNotFoundError:
        return None, None
    except (OSError, TextRefused, ValueError) as fault:
        return None, f'{type(fault).__name__}: {fault}'
    problem = record_problem(record)
    return (None, problem) if problem else (record, None)


def write_record(tree_root: Path, record: dict) -> None:
    """Write DB's record whole, in the project's text form."""
    put_in_place(Path(tree_root) / layout.DB_RECORD, text_bytes(json.dumps(record, indent=1, sort_keys=True) + '\n'))


def put_in_place(target: Path, content: bytes) -> None:
    """Write a file whole through a temporary file of a fresh name of its own beside it, so that the place never holds
    half a file and no file of another's is written over on the way. Makes its folders. Raises OSError, with the
    temporary file removed."""
    target.parent.mkdir(parents=True, exist_ok=True)
    handle, unfinished = tempfile.mkstemp(prefix=target.name + '.', suffix=UNFINISHED_SUFFIX, dir=target.parent)
    try:
        with os.fdopen(handle, 'wb') as file:
            file.write(content)
        os.replace(unfinished, target)
    except BaseException:
        os.unlink(unfinished)
        raise


# ---- A release: its list of the DB files, and the check against it. ----

def release_problem(part) -> str | None:
    """Why RELEASE.json's "database" is not of its form, or None. It is {'project': {'fingerprint', 'files'} or None,
    'owner': {'files'}}, the files as {path from DB: SHA-256}."""
    if type(part) is not dict or set(part) != {PROJECT, OWNER}:
        return 'it does not hold the project\'s set and the owner\'s files'
    project, owner = part[PROJECT], part[OWNER]
    if type(owner) is not dict or set(owner) != {'files'}:
        return 'the owner\'s files are not named'
    if project is None:
        return files_problem(owner['files'])
    if type(project) is not dict or set(project) != {'fingerprint', 'files'} or not project['files']:
        return 'the project\'s set is not a fingerprint with its files'
    if layout.DB_FLAG not in project['files']:
        return f'the project\'s set is without its approval ({layout.DB_FLAG})'
    return files_problem(project['files']) or files_problem(owner['files'], project['files'])


def release_files(part: dict) -> list:
    """Every DB file a release holds, as paths from its tree folder: ['DB/DB_BUILD.bat', ...]."""
    return [f'{layout.DB_FOLDER}/{path}' for section in (part[PROJECT], part[OWNER]) if section
            for path in section['files']]


def release_difference(tree: Path, part: dict) -> str | None:
    """How the DB files of an unpacked release differ from its own list, or None: each file's bytes, the project's
    fingerprint, and DEV's approval of the project's set. tree: the release's tree folder."""
    folder = Path(tree) / layout.DB_FOLDER
    for section in (part[PROJECT], part[OWNER]):
        for path, digest in (section or {'files': {}})['files'].items():
            if sha256_of_file(folder / path) != digest:
                return f'the DB file "{path}" is not the one {layout.RELEASE_FILE} gives'
    if part[PROJECT] is None:
        return None
    fingerprint = fingerprint_of(part[PROJECT]['files'])
    if fingerprint != part[PROJECT]['fingerprint']:
        return f'the DB software\'s fingerprint is not the one {layout.RELEASE_FILE} gives'
    state = method_flags.installable_state((folder / layout.DB_FLAG).parent, {'fingerprint': fingerprint})
    return None if state == method_flags.FLAGGED else (f'DEV\'s approval of the DB software ({layout.DB_FLAG}) does '
                                                       f'not vouch for these files: it is {state}')


def describe_release(part: dict) -> list:
    """What a release holds of DB, as lines for the owner."""
    project, his = part[PROJECT], sorted(part[OWNER]['files'])
    return ['  DB, the project\'s software: ' + (
                'none in this release (a tree keeps what it has)' if project is None else
                f'{count(len(project["files"]), "file")}, fingerprint {project["fingerprint"][:12]}...'),
            '  DB, the owner\'s files: ' + (', '.join(his) if his else 'none selected')]


# ---- What is delivered: by a release, or by a staged backup. ----

def delivery_of_release(release) -> Delivery:
    """What a checked release (release_check.Release) delivers: its project set if it carries one, and the owner's
    selection, which may name no file."""
    part = release.document['database']
    origin = {'release': {'name': release.name, 'time': release.time}, 'copied_from_backup': ''}
    return Delivery(release.tree / layout.DB_FOLDER, 'this release',
                    None if part[PROJECT] is None else {**origin, **part[PROJECT]}, {**origin, **part[OWNER]})


def delivery_of_backup(staged: Path, zip_name: str) -> Delivery:
    """What a staged backup delivers: only files its own record names, never what else lies in its DB folder.

    The project's set comes whole, as its fingerprint approved it, or not at all. The owner's files come one by one,
    as they stand in the backup; one the backup lacks is skipped. A backup without a record brings nothing, and nor
    does one whose record cannot be read. staged: the unpacked backup.  zip_name: the backup's name, for the record.
    """
    source, words = Path(staged) / layout.DB_FOLDER, 'this backup'
    record, why = read_record(staged)
    if why:
        return Delivery(source, words, None, None, unlike=(
            f'The backup\'s record of its DB software cannot be read ({why}). No DB software is copied: this tree\'s '
            f'DB files, and its record of them, stay as they are.',))
    if record is None:
        return Delivery(source, words, None, None, notes=(
            f'  DB: no record of DB software was found in this backup, so no file in it is known to be DB software. '
            f'This tree\'s DB is left as it is. A tree gets the DB software by {REMEDY}.',))
    project, unlike = record[PROJECT], []
    if project is not None:
        found = {path: digest_of(source, path) for path in project['files']}
        named = [f'{path} ({"missing" if digest is None else "changed"})' for path, digest in sorted(found.items())
                 if digest != project['files'][path]]
        if fingerprint_of(project['files']) != project['fingerprint']:
            named.append('the set its record names is not the approved one: a path of it has passed to a file of the '
                         'owner\'s, or the record is damaged')
        if named:
            unlike.append(f'The project\'s DB software is left out, because in this backup it is not the whole '
                          f'approved set: {"; ".join(named)}. This tree keeps the DB software it has.')
            project = None
        else:
            project = {**project, 'copied_from_backup': zip_name}
    withheld = record[PROJECT] is not None and project is None
    his = {path: digest_of(source, path) for path in record[OWNER]['files']}
    skipped = tuple(sorted(path for path, digest in his.items() if digest is None))
    if skipped:
        unlike.append(f'{count(len(skipped), "file")} of the owner\'s named by the backup\'s record and not in it: '
                      f'{", ".join(skipped)}. A copy of it already in this tree is left as it is.')
    there = {path: digest for path, digest in his.items() if digest is not None}
    return Delivery(source, words, project,
                    {**record[OWNER], 'copied_from_backup': zip_name, 'files': there}, skipped,
                    tuple(sorted(path for path in there if there[path] != record[OWNER]['files'][path])),
                    unlike=tuple(unlike), withheld=withheld)


def digest_of(db_folder: Path, path: str) -> str | None:
    """The SHA-256 of a file of a staged backup's DB folder, None if no such file is there."""
    place = db_folder / path
    return sha256_of_file(place) if place.is_file() else None


# ---- The plan for a tree, carrying it out, and verifying it. ----

def what_lies_at(db_folder: Path, path: str) -> tuple:
    """What a tree holds at a path, looked at one folder after another and never through a link.

    Returns (there, digest, problem): whether anything lies there; the SHA-256 of an ordinary file, else None; and why
    a file cannot be put there, or None: a folder in its place, or a file, a link or a junction where one of its
    folders must be."""
    parts = path.split('/')
    for deep in range(len(parts) + 1):
        place = db_folder.joinpath(*parts[:deep])
        try:
            status = os.lstat(place)
        except FileNotFoundError:
            return False, None, None
        here, attributes = '/'.join([layout.DB_FOLDER] + parts[:deep]), getattr(status, 'st_file_attributes', 0)
        link = stat.S_ISLNK(status.st_mode) or bool(attributes & getattr(stat, 'FILE_ATTRIBUTE_REPARSE_POINT', 0))
        folder = stat.S_ISDIR(status.st_mode) or bool(attributes & getattr(stat, 'FILE_ATTRIBUTE_DIRECTORY', 0))
        if deep < len(parts) and (link or not folder):
            return True, None, f'"{here}" is {"a link or a junction" if link else "a file"} where a folder must be'
        if deep == len(parts) and folder:
            return True, None, f'"{here}" is a folder, and a file of that name arrives'
    return True, sha256_of_file(place) if stat.S_ISREG(status.st_mode) and not link else None, None


def count(number: int, thing: str) -> str:
    """A number of things in words: count(1, 'file') is '1 file', count(3, 'file') is '3 files'."""
    return f'{number:,} {thing}{"" if number == 1 else "s"}'


def meet(one: str, other: str) -> bool:
    """Whether two paths, as key_of gives them, cannot both be files: they are one, or one is a folder of the other."""
    return one == other or one.startswith(other + '/') or other.startswith(one + '/')


def plan_delivery(delivery: Delivery, target_root: Path) -> DatabasePlan:
    """Work out what a delivery would do in a tree. Reads both; changes nothing.

    target_root: the tree. Returns the DatabasePlan; its problems, if any, name what lies in a file's way."""
    db_folder = Path(target_root) / layout.DB_FOLDER
    record, damaged = read_record(target_root)
    if delivery.owner is None:                  # nothing of DB moves
        held = record is not None and (record[PROJECT] or record[OWNER]['files'])
        unlike = delivery.unlike or (('The backup holds no DB software, and this tree does. It keeps what it has.',)
                                     if held else ())
        return DatabasePlan(lines=delivery.notes, box=boxed(delivery, unlike))
    old = {whose: (record or {}).get(whose) or {'files': {}} for whose in (PROJECT, OWNER)}
    named = {key_of(path): (whose, digest) for whose in old for path, digest in old[whose]['files'].items()}
    arriving = {path: (whose, digest) for whose, section in ((PROJECT, delivery.project), (OWNER, delivery.owner))
                if section for path, digest in section['files'].items()}
    keys = {key_of(path) for path in arriving}
    tally = {whose: {'new': [], 'replaced': [], 'in place': []} for whose in WHOSE}
    writes, details, problems = [], [], []
    for path, (whose, digest) in sorted(arriving.items(), key=lambda item: key_of(item[0])):
        there, now, problem = what_lies_at(db_folder, path)
        before, installed = named.get(key_of(path), (None, None))
        if problem:
            problems.append(problem)
        if before not in (None, whose):
            details.append(f'    {path}: now {WHOSE[whose]}; was {WHOSE[before]}')
        if now == digest:
            tally[whose]['in place'].append(path)
            continue
        writes.append(path)
        tally[whose]['replaced' if there else 'new'].append(path)
        if there:
            details.append(f'    replace: {path}' + (
                ' (this tree\'s record does not name the file there)' if before is None else
                ' (the file there was changed since it was installed)' if now != installed else ''))
    removals, removed_words = removals_of(delivery, old[PROJECT], keys, db_folder)
    taken = ([path for path in old[PROJECT]['files'] if any(meet(key_of(path), key) for key in keys)]
             if delivery.project is None else [])
    details += [f'    {path}: no longer named as the project\'s (it is not there, and a file of the owner\'s needs its '
                f'place)' for path in sorted(taken) if key_of(path) not in keys]
    others = ()
    if delivery.is_copy and delivery.project is None and not delivery.withheld and old[PROJECT]['files']:
        others = ('The tree in the backup held none of the project\'s DB software. This tree keeps the set it has.',)
    unlike = delivery.unlike + others + ((
        f'{count(len(taken), "file")} of the project\'s approved DB set in this tree passed, or gave way, to the '
        f'owner\'s: {", ".join(sorted(taken))}. The set is no longer whole: DB_BUILD.bat refuses in this tree, '
        f'and a copy from its backup leaves the rest of the set out, until it is put right by {REMEDY}.',) if taken else ())
    wanted = {'format': RECORD_FORM, OWNER: delivery.owner, PROJECT: delivery.project}
    if delivery.project is None and record and record[PROJECT]:
        wanted[PROJECT] = {**record[PROJECT], 'files': {path: digest for path, digest in old[PROJECT]['files'].items()
                                                        if path not in taken}}
    if record is None and damaged is None and not arriving:
        wanted = None                           # an ordinary release into a tree without the facility: no record
    elif record_problem(wanted):                # never write what this file would not read back
        problems.append(f'the record this tree would then have is not sound: {record_problem(wanted)}')
    if delivery.project and not delivery.is_copy:           # a copy is asked for --older (copying.check_older_database)
        held, arrives = ((section.get('release') or {}).get('name', '') for section in (old[PROJECT], delivery.project))
        if (layout.time_in_name(held) or '') > (layout.time_in_name(arrives) or held):
            details.append(f'    this tree\'s DB software is of a later release ({held}): it goes back to that of '
                           f'{arrives}')
    lines = [f'  DB, {WHOSE[whose]} files: ' + words_of(section, tally[whose], delivery)
             for whose, section in ((PROJECT, delivery.project), (OWNER, delivery.owner))]
    dropped = [path for path in old[OWNER]['files'] if key_of(path) not in keys]
    details += removed_words + [f'    no longer named: {path} (the file itself stays)' for path in sorted(dropped)]
    details += [f'    edited in the backup\'s tree since it was installed there: {path}' for path in delivery.edited]
    if record is None and arriving:
        details.append('    this tree\'s record of DB files ' + (f'cannot be read ({damaged})' if damaged else
                       'does not exist yet') + ': it is written afresh, and nothing could be told to be removed')
    return DatabasePlan(delivery.source, {path: digest for path, (_, digest) in arriving.items()}, tuple(writes),
                        tuple(removals), wanted, wanted != record or (damaged is not None and wanted is not None),
                        delivery.notes + tuple(lines + details), boxed(delivery, unlike), tuple(problems))


def removals_of(delivery: Delivery, section: dict, keys: set, db_folder: Path) -> tuple:
    """The project's files that a new project set no longer brings, and the lines that say so: (paths, lines).

    section: the project's section of the tree's record.  keys: the arriving paths, as key_of gives them.
    Only an ordinary file, reached through no link, is ever removed; none if no project set arrives; never one that a
    copy skipped. A section whose files are not the whole approved set (a path of it passed to the owner, or the record
    is damaged) is still good evidence of a file that is, byte for byte, the one it gives; of any other it is none, and
    that file is left and named: it may be the owner's."""
    removals, lines, before = [], [], section['files']
    if delivery.project is None or not before:
        return removals, lines
    whole = fingerprint_of(before) == section['fingerprint']
    kept = keys | {key_of(path) for path in delivery.skipped}
    for path in sorted(path for path in before if key_of(path) not in kept):
        there, now, _ = what_lies_at(db_folder, path)
        if now is not None and not whole and now != before[path]:
            lines.append(f'    left alone: {path} (no longer supplied, and the file there is not the one this tree\'s '
                         f'record gives; the record does not hold the whole approved set, so the file may be yours. '
                         f'Delete it yourself if it is not wanted)')
        elif now is not None:
            removals.append(path)
            lines.append(f'    remove: {path} (the project no longer supplies it'
                         + ('' if now == before[path] else '; the file there was changed since it was installed') + ')')
        elif there:
            lines.append(f'    left alone: {path} (no longer supplied; what lies there is not an ordinary file)')
    return removals, lines


def words_of(section: dict | None, tally: dict, delivery: Delivery) -> str:
    """One set of a delivery in words, for example '24 files: 3 new, 1 replaced, 20 already in place'."""
    if section is None:
        return (f'{"left out (see the box)" if delivery.withheld else f"none in {delivery.words}"}; this tree keeps '
                f'what it has')
    if not section['files']:
        return f'none in {delivery.words} (a selection of none)'
    new = tally['new']
    return (f'{count(len(section["files"]), "file")} from {section["release"]["name"]}: {len(new)} new, '
            f'{len(tally["replaced"])} replaced, {len(tally["in place"])} already in place'
            + (f'; new: {", ".join(new)}' if new and 'fingerprint' not in section else ''))


def boxed(delivery: Delivery, unlike: tuple) -> tuple:
    """The message that cannot be missed, as lines: every reason in one box, or () if there is none. The same words
    serve the plan and the end, and it says that all else is copied only where that is so."""
    if not unlike:
        return ()
    heading = ('NOT A COMPLETE CLONE of the DB software in this backup' if delivery.is_copy else
               'THE DB SOFTWARE OF THIS TREE IS NO LONGER THE APPROVED SET')
    said = list(unlike)
    if delivery.is_copy and delivery.owner is not None and not delivery.withheld:
        said.append('Everything else its record names is copied.')
    lines = [f'    {line}' for words in said for line in textwrap.wrap(words, BOX_WIDTH - 4, break_on_hyphens=False)]
    return ('*' * BOX_WIDTH, f'  {heading}', *lines, '*' * BOX_WIDTH)


def apply_plan(plan: DatabasePlan, target_root: Path) -> None:
    """Carry a plan out in a tree: the files that go, then those that arrive, each by its name. Raises
    OSError. What was written is then read again (differences), before the record is."""
    db_folder = Path(target_root) / layout.DB_FOLDER
    for path in plan.removals:
        (db_folder / path).unlink()
    for path in plan.writes:
        put_in_place(db_folder / path, (plan.source / path).read_bytes())


def differences(plan: DatabasePlan, target_root: Path) -> list:
    """What of a carried-out plan is not in place, in words, by reading the tree again; [] if all of it is. Asked
    before the record is written."""
    db_folder = Path(target_root) / layout.DB_FOLDER
    wrong = [f'the DB file {path} is not the one delivered' for path, digest in sorted(plan.digests.items())
             if what_lies_at(db_folder, path)[1] != digest]
    return wrong + [f'the DB file {path} is still there' for path in plan.removals if (db_folder / path).exists()]
