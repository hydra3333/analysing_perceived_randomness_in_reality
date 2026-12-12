r"""The one path-and-CRC check of a backup ZIP, and unpacking a checked backup into a folder of its own.

What this file is for
    A backup is read by Copy_From_Backup only after this check (the integrated design, S7 section 2): every member a
    plain relative path, nothing absolute or escaping, no duplicate, no two names Windows would treat as one, no
    name both a file and a folder, no link; and Python's own CRC test of every member. A ZIP that fails is refused
    whole, and names are never "cleaned up". A checked backup is then unpacked (staged) into a new empty folder
    outside every tree, from which everything a copy checks and takes is read; no code from it is ever run.

    A release is not checked here: the owner unpacks a release whole, and its own start program checks the
    unpacked contents against its list and DEV's approval (installer/release_check.py; RAT-164).

Which part of the design it carries out
    exchange/Claude_Integrated_Design_S7_Release_Receiver_Checklists_v0_7_r2_20261212.md section 2 (the one
    path-and-CRC check, for backups only) and section 5 (the backup is staged first).

Which of the project's own modules it uses
    None: the standard library only.

What uses it
    installer/copying.py (Copy_From_Backup, its check and its copies), and the tests.
"""
from __future__ import annotations

import stat
import zipfile
from pathlib import Path, PurePosixPath

# What a ZIP member's name may not hold: a backslash (a ZIP names folders with '/'; a backslash would be a second
# separator on Windows) and a drive's colon (an absolute path on Windows).
FORBIDDEN_CHARACTERS = ('\\', ':')
# How much of a member is read at a time when it is unpacked.
CHUNK_BYTES = 1024 * 1024


class ZipRefused(Exception):
    """A ZIP is refused whole: it cannot be read as a ZIP, or a member's name or bytes fail the check. The message
    names the ZIP, the member and what is wrong, and says what to do."""


def member_fault(name: str, is_link: bool) -> str | None:
    """What is wrong with one member's name, or None if it is a plain relative path.

    name: the member's name as the ZIP holds it, for example 'src/research/reader.py' or 'records/' (a folder).
    is_link: the member is marked as a symbolic link. Returns, for example, 'an absolute path'.
    """
    if is_link:
        return 'a link'
    if not name or name.startswith('/') or any(character in name for character in FORBIDDEN_CHARACTERS):
        return 'not a plain relative path'
    parts = name.rstrip('/').split('/')
    if any(part in ('', '.', '..') for part in parts):
        return 'an empty, "." or ".." part, which could escape the folder it is unpacked into'
    if any(part != part.rstrip('. ') for part in parts):
        return 'a part ending in a dot or a space, which Windows would change'
    return None


def check_backup_zip(path: Path) -> list:
    """The one path-and-CRC check of a backup ZIP.

    path: the ZIP. Returns its members' names in the ZIP's order (folders end with '/').
    Refuses (ZipRefused): a file that is not a readable ZIP; a member whose name as the ZIP holds it is not the name
    Python reads (on Windows Python turns a backslash into '/'; everywhere it cuts a name at a NUL byte; RAT-167,
    found by TASK_T050); a member whose name is not a plain relative path, or
    escapes, or is a link; two members Windows would treat as one name (letter case ignored), the same name twice
    included; a name that is both a file and a folder; a member whose bytes fail Python's CRC test.
    """
    path = Path(path)
    try:
        with zipfile.ZipFile(path) as archive:
            members = archive.infolist()
            names, seen, files = [], {}, set()
            for member in members:
                kind = member.external_attr >> 16
                if member.orig_filename != member.filename:
                    raise ZipRefused(f'{path}: the member "{member.orig_filename}" is a name Python would change '
                                     f'(to "{member.filename}": a backslash or a NUL byte). The ZIP is refused whole; '
                                     f'its names are never changed. Use another backup.')
                fault = member_fault(member.filename, stat.S_ISLNK(kind))
                if fault:
                    raise ZipRefused(f'{path}: the member "{member.filename}" is {fault}. The ZIP is refused whole; '
                                     f'its names are never changed. Use another backup.')
                key = member.filename.rstrip('/').casefold()
                if key in seen:
                    raise ZipRefused(f'{path}: "{member.filename}" and "{seen[key]}" are one name to Windows. The ZIP '
                                     f'is refused whole. Use another backup.')
                seen[key] = member.filename
                names.append(member.filename)
                if not member.is_dir():
                    files.add(key)
            for key in seen:
                parent = PurePosixPath(key).parent
                while str(parent) != '.':
                    if str(parent) in files:
                        raise ZipRefused(f'{path}: "{seen[str(parent)]}" is both a file and a folder. The ZIP is '
                                         f'refused whole. Use another backup.')
                    parent = parent.parent
            damaged = archive.testzip()
    except zipfile.BadZipFile as fault:
        raise ZipRefused(f'{path}: not a readable ZIP ({fault}). Use another backup.') from None
    except OSError as fault:
        raise ZipRefused(f'{path}: cannot be read ({type(fault).__name__}: {fault}). See that the file is there and '
                         f'may be read, or use another backup.') from None
    if damaged is not None:
        raise ZipRefused(f'{path}: the member "{damaged}" fails Python\'s CRC test: the ZIP is damaged. Use another '
                         f'backup.')
    return names


def stage_backup(path: Path, folder: Path) -> Path:
    """Check a backup ZIP, then unpack it into a new folder that must not exist yet.

    path: the ZIP.  folder: the new folder, for example <beside the release>/STAGED_PROD_3900X_20261215_203000.
    Returns the folder. Refuses (ZipRefused) as check_backup_zip does, or if the folder already exists; raises
    OSError if the unpacking cannot be written (the partial folder is the owner's to delete).
    """
    names = check_backup_zip(path)
    folder = Path(folder)
    if folder.exists():
        raise ZipRefused(f'{folder} already exists: a backup is unpacked only into a new folder. Delete it, or let '
                         f'the next run choose another name.')
    folder.mkdir(parents=True)
    with zipfile.ZipFile(path) as archive:
        for name in names:
            target = folder.joinpath(*name.rstrip('/').split('/'))
            if name.endswith('/'):
                target.mkdir(parents=True, exist_ok=True)
                continue
            target.parent.mkdir(parents=True, exist_ok=True)
            with archive.open(name) as source, open(target, 'xb') as written:
                while chunk := source.read(CHUNK_BYTES):
                    written.write(chunk)
    return folder


def new_folder_beside(place: Path, stem: str) -> Path:
    """A folder name not yet used in a place: <place>/<stem>, or <stem>_2, <stem>_3, ... if that is taken; for
    example new_folder_beside(Path('D:/releases'), 'STAGED_PROD_3900X_20261215_203000_after_job')."""
    candidate, number = Path(place) / stem, 1
    while candidate.exists():
        number += 1
        candidate = Path(place) / f'{stem}_{number}'
    return candidate
