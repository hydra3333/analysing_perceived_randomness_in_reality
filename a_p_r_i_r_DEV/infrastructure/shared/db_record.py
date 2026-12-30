"""A tree's record of the files an install or a copy put into its DB folder: its form, and reading it whole.

What this file is for
    records\\INSTALLED_DB.json names, with the SHA-256 of each, the files of DB that a release or a copy from a backup
    brought: a section for the project's set and one for the owner's (R-052). The installer writes it and goes by it
    (installer/db_delivery.py). A backup goes by it too, since those files always go in. Both read it here, by the one
    set of rules, so that a damaged record is refused by both or by neither.

Which part of the specification it carries out
    doc/Predictive_Randomness_R052_Delivery_And_Working_Design_v0_8.md (RAT-193), section 7: the installed record; and
    exchange/Claude_R064_Short_Design_v0_2_20261230.md, A2 (RAT-200).

Which of the project's own modules it uses
    research.windows_text    the project's text form

What uses it
    infrastructure/backup/backup_exclude.py, installer/db_delivery.py, installer/layout.py (the record's place), and
    the tests.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from research.windows_text import TextRefused, text_of

# Where a tree keeps the record.
RECORD = 'records/INSTALLED_DB.json'
# The form of DB's installed record, named in it, so that a later form is told apart.
RECORD_FORM = 'INSTALLED-DB-1'
# The two sections of the record, and whose the files of each are.
PROJECT, OWNER = 'project', 'owner'
# What each section holds, by its keys.
PROJECT_KEYS = {'release', 'copied_from_backup', 'fingerprint', 'files'}
OWNER_KEYS = {'release', 'copied_from_backup', 'files'}
# A SHA-256 as the project writes it.
SHA256_FORM = re.compile(r'[0-9a-f]{64}')
# What no list may carry (infrastructure/deploy/db_lists.py, which DEV alone has; a test holds the two together): a
# database and its three companion files. A record or a release that names one is not of its form, so that none is ever
# written or removed by name.
DATABASE_ENDINGS = ('.sqlite', '.sqlite-journal', '.sqlite-wal', '.sqlite-shm')
# The names Windows keeps for devices, and the characters it does not allow in a name.
WINDOWS_DEVICE_NAMES = frozenset(['CON', 'PRN', 'AUX', 'NUL'] + [f'COM{n}' for n in range(1, 10)]
                                 + [f'LPT{n}' for n in range(1, 10)])
WINDOWS_FORBIDDEN_CHARACTERS = '<>:"|?*\\'


def key_of(path: str) -> str:
    """The one way two paths of DB are compared: as Windows does, without regard to case. key_of('System/A.py') is
    'system/a.py'."""
    return path.lower()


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
    path = Path(tree_root) / RECORD
    try:
        record = json.loads(text_of(path.read_bytes(), str(path)), object_pairs_hook=each_name_once)
    except FileNotFoundError:
        return None, None
    except (OSError, TextRefused, ValueError) as fault:
        return None, f'{type(fault).__name__}: {fault}'
    problem = record_problem(record)
    return (None, problem) if problem else (record, None)
