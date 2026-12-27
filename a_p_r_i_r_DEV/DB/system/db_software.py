"""The project's database software in a tree: which files of DB it is, its fingerprint, and whether it is as installed.

What this file is for
    A build of a results database (R-052) records the software that made it: one fingerprint over the project's own
    files of the tree's DB folder. In DEV those are the working files the project's list names, approved or not, as
    they stand at the build. In a QA or a PROD they are the set a release installed, which the tree's own record
    (records/INSTALLED_DB.json, written by the installer) names file by file: the build there refuses unless every
    file of that set is in place with the bytes that were installed, so that a database is "built by the software
    that was installed and verified" in those trees. The owner's own files, and his list, are never looked at.

    The fingerprint is made as the engine's is: one SHA-256 over the lines '<path><TAB><sha256><LF>' of the set's
    files in path order, each path from the DB folder with forward slashes. The approval flag is in the listed folder
    and is left out of its own fingerprint.

Which part of the specification it carries out
    doc/Predictive_Randomness_R052_Delivery_And_Working_Design_v0_8.md (RAT-193): section 4, command 1 (what a
    build checks of its own software in each kind of tree); section 6.2 (the fingerprint); section 7 (DB's own
    installed record, the project's section of it).

Which of the project's own modules it uses
    db_lists (deploy/, in DEV only)   read_list: the project's list, resolved against the disk
    research.windows_text             text_of: the record is project text

What uses it
    db_build.py (the build), db_status.py (the lines at every opening), and the tests. The fingerprint is written by
    DEV's approval (deploy/dev_tools.py), and the record by the installer (installer/db_delivery.py); a test holds
    the three to one form.
"""
from __future__ import annotations

import hashlib
import json
import sys
from dataclasses import dataclass
from pathlib import Path

from research.windows_text import TextRefused, text_of

# The folder of a tree that holds the database facility, and DEV's folder of tools, from the tree root.
DB_FOLDER = 'DB'
DEPLOY_FOLDER = 'deploy'
# DEV's approval flag of the project's DB files, from the DB folder: in the set's folder, never in its fingerprint.
FLAG = 'system/I_AM_INSTALLABLE'
# DB's own installed record in a QA or a PROD, from the tree root, and the form named inside it. Its "project"
# section is {"release": {"name": ..., "time": ...}, "fingerprint": <64 hex>, "files": {<path>: <sha256>}}, or
# null where no release has brought the project's set.
RECORD = Path('records') / 'INSTALLED_DB.json'
RECORD_FORM = 'INSTALLED-DB-1'
# The remedy in a QA or a PROD, in the design's words.
REMEDY = 'Nothing has been changed. Install a release that carries DB (the database software).'
DIGEST_LENGTH = 64


class SoftwareRefused(Exception):
    """The project's database software of a tree cannot be vouched for. The words say what was found and what to
    do; no build is made."""


@dataclass(frozen=True)
class Software:
    """The project's database software that runs a build.

    fingerprint: 64 hexadecimal characters over its files.  release: the name of the release it came from; None in
    DEV.  files: its files, from the DB folder with forward slashes, in order, the flag left out.
    """
    fingerprint: str
    release: str | None
    files: tuple


def sha256_of(path: Path) -> str:
    """The SHA-256 of a file's bytes, as 64 hexadecimal characters."""
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def fingerprint_of(digests: dict) -> str:
    """One SHA-256 over a set of files. digests: {path from the DB folder: its SHA-256}, for example
    {'DB_BUILD.bat': 'ab12...', 'system/db_build.py': 'cd34...'}. Returns 64 hexadecimal characters."""
    text = ''.join(f'{path}\t{digests[path]}\n' for path in sorted(digests))
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def in_dev(tree_root: Path, tools_root: Path) -> Software:
    """DEV's working files, as the project's list names them now.

    tree_root: the tree (DEV).  tools_root: the tree whose deploy folder holds the lists' reader; DEV itself.
    Returns the Software, its release None. Refuses (SoftwareRefused) if DEV's reader of the lists is missing, and
    if the project's list is at fault, with each fault in the reader's own words.
    """
    folder = Path(tools_root) / DEPLOY_FOLDER
    if not (folder / 'db_lists.py').is_file():
        raise SoftwareRefused(f'{folder}: db_lists.py, DEV\'s reader of the two lists, is missing. Take DEV\'s '
                              f'software from Git again.')
    if str(folder) not in sys.path:
        sys.path.append(str(folder))
    import db_lists
    db_folder = Path(tree_root) / DB_FOLDER
    reading = db_lists.read_list(db_folder, db_lists.PROJECT_LIST)
    if not reading.sound:
        raise SoftwareRefused(' '.join(reading.faults))
    files = tuple(path for path in reading.files if path != FLAG)
    return Software(fingerprint_of({path: sha256_of(db_folder / path) for path in files}), None, files)


def read_record(tree_root: Path) -> dict:
    """The project's section of DB's installed record: {'release': {...}, 'fingerprint': ..., 'files': {...}}.

    Refuses (SoftwareRefused) a record that is missing, cannot be read, is of another form, or holds no project
    set: each means that no installed database software can be vouched for in this tree.
    """
    path = Path(tree_root) / RECORD
    try:
        record = json.loads(text_of(path.read_bytes(), str(path)))
        if type(record) is not dict or record.get('format') != RECORD_FORM:
            raise ValueError(f'not a record of the form {RECORD_FORM}')
        project = record.get('project')
        if project is None:
            raise SoftwareRefused(f'{path}: no release has brought the database software to this tree. {REMEDY}')
        files = project.get('files') if type(project) is dict else None
        release = project.get('release') if type(project) is dict else None
        if (type(files) is not dict or not files or type(release) is not dict or type(release.get('name')) is not str
                or type(project.get('fingerprint')) is not str
                or not all(type(name) is str and type(digest) is str and len(digest) == DIGEST_LENGTH
                           for name, digest in files.items())):
            raise ValueError('its "project" section does not name a release, a fingerprint and each file with its '
                             'SHA-256')
    except FileNotFoundError:
        raise SoftwareRefused(f'{path}: this tree has no record of installed database software. {REMEDY}') from None
    except (OSError, TextRefused, ValueError) as fault:
        raise SoftwareRefused(f'{path}: the record of installed database software cannot be read ({fault}). '
                              f'{REMEDY}') from None
    return project


def installed(tree_root: Path) -> Software:
    """The installed set of a QA or a PROD, checked whole against its record: its membership and its bytes.

    tree_root: the tree.
    Returns the Software, with the release it came from. Refuses (SoftwareRefused), naming each file, if a file of
    the set is missing or is not the bytes that were installed (a path since taken over by a file of the owner's
    is one of those), or if the record's fingerprint is not that of its own files.
    """
    project = read_record(tree_root)
    db_folder, record = Path(tree_root) / DB_FOLDER, Path(tree_root) / RECORD
    found = []
    for path, digest in sorted(project['files'].items()):
        place = db_folder / path
        if not place.is_file():
            found.append(f'{path} is missing')
        elif sha256_of(place) != digest:
            found.append(f'{path} is not the file that was installed')
    counted = {path: digest for path, digest in project['files'].items() if path != FLAG}
    if fingerprint_of(counted) != project['fingerprint']:
        found.append('the record\'s fingerprint is not that of the files it names')
    if found:
        raise SoftwareRefused(f'THE DATABASE SOFTWARE DIFFERS FROM ITS RECORD ({record}): {"; ".join(found)}. '
                              f'{REMEDY}')
    in_the_lists_order = sorted(counted, key=lambda path: (path.lower(), path))
    return Software(project['fingerprint'], project['release']['name'], tuple(in_the_lists_order))


def fingerprint_as_it_stands(tree_root: Path, role: str, tools_root: Path) -> str:
    """The fingerprint of the project's DB files of a tree as they lie there now, vouched for or not: DEV's working
    files, or in a QA or a PROD the bytes now at the paths DB's record names. For the comparison at an opening,
    which only says whether they are the files a database was built by. Refuses (SoftwareRefused) as in_dev and
    read_record do, and where a file the record names is missing."""
    if role == 'DEV':
        return in_dev(tree_root, tools_root).fingerprint
    db_folder = Path(tree_root) / DB_FOLDER
    paths = [path for path in read_record(tree_root)['files'] if path != FLAG]
    missing = [path for path in paths if not (db_folder / path).is_file()]
    if missing:
        raise SoftwareRefused(f'{db_folder}: {", ".join(missing)} of the installed database software is missing.')
    return fingerprint_of({path: sha256_of(db_folder / path) for path in paths})


def of_tree(tree_root: Path, role: str, tools_root: Path) -> Software:
    """The project's database software that a build in this tree runs: DEV's working files, or the installed set
    of a QA or a PROD checked against its record. Refuses (SoftwareRefused) as in_dev and installed do."""
    return in_dev(tree_root, tools_root) if role == 'DEV' else installed(tree_root)
