"""A backup of a tree: one plain ZIP in the tree's backup folder.

What this file is for
    Everything a tree computes can be made again, so a backup is a convenience and a protection of what cannot:
    the accepted results (source_data), and the state of the software and of the small files beside the methods.
    A backup is one ordinary ZIP file of the whole tree, named with the role, the date
    and time and why it was made, for example PROD_20261201_201012_after_job.zip. Any ZIP program opens it.
    It leaves out the tree's Python environment (.venv, rebuilt by the owner's two scripts; the job log records
    the versions), the lock file, and what the owner's own list names (infrastructure/backup/backup_exclude.py).
    Nothing is read twice, no digest is kept, and no backup is ever written over or deleted by this project.
    backup_with_words makes one and is never a silent wait: how much there is, what is left out, how far it has come.

Which part of the scheme it carries out
    exchange/Claude_The_Simple_Scheme_v0_2_20261126.md section 7; exchange/Claude_R064_Short_Design_v0_2_20261230.md,
    A1 to A5 (RAT-200).

Which of the project's own modules it uses
    infrastructure.backup.backup_exclude   what the owner's list leaves out, and the words about it
    infrastructure.shared.settings         TreeSettings: the tree's folder and its backup folder; ENVIRONMENT_FOLDER
    infrastructure.shared.tree_lock        the lock file's place, to leave it out

What uses it
    research/research_job.py (after every job), src/research_command.py (Backup.bat), research/method_status.py (before
    a retirement or a reinstatement), installer/receiver.py (before every install and copy), and the tests.
"""
from __future__ import annotations

import os
import re
import threading
import time
import zipfile
from pathlib import Path

from infrastructure.backup.backup_exclude import DATABASE_ENDING, DB_FOLDER, MEGABYTE, Selection, select, size_of
from infrastructure.shared.settings import ENVIRONMENT_FOLDER, PC_PATTERN, TreeSettings, pc_name
from infrastructure.shared.tree_lock import LOCK_NAME, RECORDS_FOLDER

# The compression of a backup: the ordinary ZIP method every ZIP program reads, at its ordinary level. The highest, 9,
# took three times as long for the same size (150 MB of results database: 3.3 s and 1.0 s, 22.7 and 22.9 MB; R-054).
ZIP_METHOD, ZIP_LEVEL = zipfile.ZIP_DEFLATED, 6
# How often a backup says how far it has come, in seconds: seldom enough to read, often enough not to look stuck.
WORDS_SECONDS = 20
# A backup is written under its name plus this ending and renamed when it is whole, so that a file ending .zip
# in the backup folder is always a finished backup.
UNFINISHED_SUFFIX = '.writing'
# Python's own cache folders, which hold nothing the project wrote, are left out as well.
CACHE_FOLDER = '__pycache__'


class BackupFailed(RuntimeError):
    """A backup could not be made. The message says where and why. After a job the job's results stand; before a
    replacement the replacement does not start."""


def backup_name(role: str, pc: str, instance: str | None, moment, why: str) -> str:
    """A backup's file name (S6 v0.3 section 2): <ROLE>_<PC>[_<instance>]_<yyyymmdd>_<hhmmss>_<why>.zip, for
    example backup_name('PROD', 'I5-4670', None, <15 Dec 2026 20:30:00>, 'after job') is
    'PROD_I5-4670_20261215_203000_after_job.zip'. pc: the PC that makes it.  instance: the settings' instance word,
    or None.  why: a few words; anything but letters and digits becomes '_'. Nothing relies on a name for safety."""
    reason = re.sub(r'[^A-Za-z0-9]+', '_', why).strip('_') or 'backup'
    return f'{role}_{pc}{f"_{instance}" if instance else ""}_{moment.strftime("%Y%m%d_%H%M%S")}_{reason}.zip'


def put_in_place(unfinished: Path, path: Path) -> Path:
    """Give a finished backup its final name by a rename that never writes over a file: if the name is taken, a
    number is added and the rename tried again (S6 v0.3 section 3). Returns the final path. (Windows' own rename
    never replaces a file; elsewhere a link is made and the unfinished name removed, which never replaces one
    either.)"""
    candidate, number = path, 1
    while True:
        try:
            if os.name == 'nt':
                os.rename(unfinished, candidate)
            else:
                os.link(unfinished, candidate)
                os.unlink(unfinished)
            return candidate
        except FileExistsError:
            number += 1
            candidate = path.with_name(f'{path.stem}_{number}{path.suffix}')


def files_to_back_up(tree_root: Path, before_change: bool = False) -> Selection:
    """What a backup of a tree holds and what the owner's list leaves out of it
    (infrastructure/backup/backup_exclude.py). Never in question at all: the Python environment, the lock file and
    Python's caches.

    before_change: True for the backup before an install or a copy, which leaves out only databases and reports.
    Returns the Selection, its paths from the tree root with forward slashes, in order.

    Raises OSError if any folder of the tree cannot be listed (the tree itself included): a backup that silently
    lacked a folder would look whole, and a replacement would then go ahead on the strength of it."""
    tree_root = Path(tree_root)
    lock = f'{RECORDS_FOLDER}/{LOCK_NAME}'
    found = []

    def not_listed(fault: OSError):
        """os.walk passes over a folder it cannot list unless told otherwise: raise the fault instead."""
        raise fault

    for current, folders, names in os.walk(tree_root, onerror=not_listed):
        at_root = Path(current) == tree_root
        folders[:] = sorted(name for name in folders
                            if name != CACHE_FOLDER and not (at_root and name == ENVIRONMENT_FOLDER))
        for name in names:
            relative = (Path(current) / name).relative_to(tree_root).as_posix()
            if relative != lock:
                found.append(relative)
    return select(tree_root, sorted(found), before_change)


def not_made(settings: TreeSettings, fault: BaseException) -> BackupFailed:
    """The refusal that says which backup was not made, and why."""
    return BackupFailed(f'the backup of the {settings.role} tree into {settings.backup_root} was not made: '
                        f'{type(fault).__name__}: {fault}')


def make_backup(settings: TreeSettings, why: str, moment, selection: Selection | None = None) -> Path:
    """Make a backup of a tree now.

    settings: the tree's settings (its folder, and its backup folder, which is made if it does not exist).
    why: a few words for the file's name, for example 'after job' or 'before install'.
    moment: the present time on the PC's clock, for the file's name.
    selection: what goes in, as files_to_back_up gave it; None: worked out here, as for a backup not before a change.
    Returns the backup's path, for example D:\\a_p_r_i_r_backups\\PROD\\PROD_I5-4670_20261215_203000_after_job.zip.
    Raises BackupFailed if the backup folder cannot be made, a folder or a file of the tree cannot be read or
    the ZIP cannot be written; what was begun is removed, so that no half backup is left looking like a whole
    one. A backup of the same name is never written over: the new one is given a number.
    """
    tree_root, folder = settings.tree_root, settings.backup_root
    pc = pc_name()
    if not PC_PATTERN.fullmatch(pc):                    # the name would not be a plain part of a file name (P9)
        raise BackupFailed(f'the backup of the {settings.role} tree was not made: this PC\'s name "{pc}" holds '
                           f'characters a backup\'s name cannot carry. Rename the PC with letters, digits and '
                           f'hyphens only.')
    try:
        folder.mkdir(parents=True, exist_ok=True)
        path = folder / backup_name(settings.role, pc, settings.instance, moment, why)
        unfinished = path.with_name(f'{path.name}.{os.getpid()}{UNFINISHED_SUFFIX}')
        try:
            with zipfile.ZipFile(unfinished, 'x', compression=ZIP_METHOD, compresslevel=ZIP_LEVEL) as archive:
                for relative in (selection or files_to_back_up(tree_root)).going_in:
                    archive.write(tree_root / relative, relative)
            path = put_in_place(unfinished, path)
        except BaseException:
            if unfinished.exists():
                unfinished.unlink()
            raise
    except (OSError, zipfile.BadZipFile, ValueError) as fault:
        raise not_made(settings, fault) from None
    return path


def backup_with_words(settings: TreeSettings, why: str, moment, say, backup=None, before_change: bool = False,
                      note: str = '', made: str = '') -> Path:
    """Make a backup and say so: never a silent wait (the owner, decision log entry 1466).

    settings, why, moment: as make_backup takes them.  say: prints one line.  backup: None for that function (the tests
    give others).  before_change: as files_to_back_up takes it.  note: a sentence to add to the first line.  made: the
    words before the backup's path when it is done; for example 'Backup made: '.
    Says how much there is and what the owner's list leaves out; then, every WORDS_SECONDS, how much of the ZIP is
    written; then the backup's path and how long it took. Returns the path. Raises BackupFailed, as the backup does.
    What goes in is worked out once, and the same selection is said and written: a list changed or read otherwise a
    moment later can never leave out more than was said.
    """
    role, folder, started, ended = settings.role, settings.backup_root, time.monotonic(), threading.Event()
    unfinished = f'*.{os.getpid()}{UNFINISHED_SUFFIX}'                  # the name the backup being made has meanwhile
    try:
        selection = files_to_back_up(settings.tree_root, before_change)
    except OSError as fault:
        raise not_made(settings, fault) from None
    databases = [path for path in selection.going_in
                 if path.lower().startswith(f'{DB_FOLDER}/') and path.lower().endswith(DATABASE_ENDING)]
    say(f'Making the backup of the {role} tree: {len(selection.going_in):,} files, '
        f'{size_of(settings.tree_root, selection.going_in) / MEGABYTE:,.0f} MB before compression'
        + (f', of which {len(databases)} database(s) in DB are '
           f'{size_of(settings.tree_root, databases) / MEGABYTE:,.0f} MB' if databases else '')
        + f'.{f" {note}" if note else ""}')
    for line in selection.words:
        say(line)

    def say_how_far() -> None:
        """Until the backup ends: now and then, what its unfinished file holds."""
        while not ended.wait(WORDS_SECONDS):
            try:
                written = sum(path.stat().st_size for path in folder.glob(unfinished))
            except OSError:                 # it was renamed at this very moment: the next words are the last ones
                continue
            say(f'    backup: {written / MEGABYTE:,.0f} MB of the ZIP written; '
                f'{time.monotonic() - started:.0f} s so far')

    words = threading.Thread(target=say_how_far, daemon=True)
    try:
        words.start()
        path = (backup or make_backup)(settings, why, moment, selection)
    finally:                                # whatever ended it, Ctrl+C too: no word of it comes after this
        ended.set()
        if words.ident is not None:         # None: a Ctrl+C came before it had started
            words.join()
    say(f'{made or f"Backup made of the {role} tree: "}{path}')
    say(f'    it took {time.monotonic() - started:.0f} s')
    return path
