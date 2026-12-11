"""Look before anything is changed: the research job's step 2 (the integrated design, S3 sections 2 and 3).

What this file is for
    Before the job deletes or changes any stored work of a game, it reads, for that game: its last record (the
    science identity, SCIENCE_IDENTITY.json), if there is one; each method's start and retirement files as they now
    stand; and the identity (size and SHA-256) of each method's two lists. It compares them with the record and keeps
    the findings. Nothing is written here. A record is evidence of what the last finished job left: it is never
    trusted as this tree's own history and never used to put anything back. It is not a promise to detect
    everything (REQ-10).

    The comparison is made only where a readable record exists, and only for a method of the same version (the same
    fingerprint) as the record holds:
      - a list whose size or SHA-256 differs: changed outside a job; the method's work for the game is made again
        whole, with a warning (W2);
      - a list the record names that is missing: deleted (a supported fix); made again, said as information;
      - a start or a retirement that differs from the record: a plain notice (W3) naming what the record held and
        what the file holds, claiming no cause; nothing is put back, and the files as they now stand govern;
      - a method the record does not name, or a new version: information.
    A file that is there but cannot be reached (a fault of the disk or of permissions, as distinct from a file that
    is missing or whose contents are wrong) is a true stop for that game: nothing of it is deleted or changed in the
    job. When the whole tree's work is to be deleted, every file and folder to be deleted is read first, those of
    methods not in the tree and both OV-1 series included, and any that cannot be reached, in either game, refuses
    the whole job (WD-B07; the reviewer's B2-B04): a check beforehand, not a transaction.

    A record is used only if the values the look compares have their form: each method's start and retirement a
    whole number or null, each list's identity [size, SHA-256] or null (the reviewer's B2-B05). A list the record
    held as null (none, when the last job finished) that is there now appeared outside a job, and is a change.

Which of the project's own modules it uses
    research.science_identity  where a game's record lies, and its form
    research.method_flags      the start and retirement files, read from bytes already read
    research.variant_lists     where a method's lists lie

What uses it
    research/research_job.py.
"""
from __future__ import annotations

import hashlib
import json
import os
import stat
from dataclasses import dataclass, field
from pathlib import Path

from research import method_flags, science_identity
from research import variant_lists as lists


class StoredWorkUnreachable(Exception):
    """A file of a game's stored work, or the files beside a method, is there but cannot be reached. The message
    names each file and the remedy: put the drive or the permissions right, then run again."""


@dataclass
class Findings:
    """What the look found for one game.

    unreachable: each file that is there but cannot be reached, with why.  changed: {method identity: the lists
    changed outside a job, for example ['forecasts']}.  notices: the plain notices (W3).  information: lines said as
    information (a list deleted, a method new to the record, a new version).  earlier_work: whether the game had
    stored work before this job (its record, or a method's list): without it, a first run is not a loss.
    """
    game_id: str
    unreachable: list = field(default_factory=list)
    changed: dict = field(default_factory=dict)
    notices: list = field(default_factory=list)
    information: list = field(default_factory=list)
    earlier_work: bool = False

    def refusal(self) -> str:
        """The words of the true stop for this game."""
        return (f'{self.game_id}: stored work cannot be reached, so nothing of this game was deleted or changed: '
                f'{"; ".join(self.unreachable)}. Put the drive or its permissions right, then run again.')


class Unreachable(Exception):
    """One path is there but cannot be reached (used within this module)."""


def bytes_if_there(path: Path) -> bytes | None:
    """A file's bytes, or None if there is no file there. Raises Unreachable for a path that is there but is not an
    ordinary file, or cannot be read. (Python's own exists and is_file are not used: from Python 3.14 they answer
    False, as if there were no file, when a file cannot be reached.)"""
    try:
        mode = os.lstat(path).st_mode
    except FileNotFoundError:
        return None
    except OSError as fault:
        raise Unreachable(f'{path} ({type(fault).__name__}: {fault})') from None
    if not stat.S_ISREG(mode):
        raise Unreachable(f'{path} (there, but not an ordinary file)')
    try:
        return path.read_bytes()
    except OSError as fault:
        raise Unreachable(f'{path} ({type(fault).__name__}: {fault})') from None


def unreachable_under(folder: Path) -> list:
    """Every file or folder under a folder that is there but cannot be reached, each read as the job would read
    it, with why; [] if the folder is not there or all can be read. (Before the whole tree's work is deleted.)"""
    found = []

    def note(fault: OSError) -> None:
        found.append(f'{fault.filename} ({type(fault).__name__}: {fault.strerror or fault})')
    try:
        os.lstat(folder)
    except FileNotFoundError:
        return []
    except OSError as fault:
        note(fault)
        return found
    for root, _, names in os.walk(folder, onerror=note):
        for name in names:
            try:
                bytes_if_there(Path(root) / name)
            except Unreachable as fault:
                found.append(str(fault))
    return found


def usable(record: dict) -> bool:
    """Whether the values the look compares have their form in a well-formed record: each method's counted_from
    and retired_from a whole number or null, and its forecasts and scores [size, SHA-256] or null."""
    def draw(value) -> bool:
        return value is None or type(value) is int
    return all(draw(method.get('counted_from')) and draw(method.get('retired_from'))
               and all(method.get(which) is None or science_identity.is_file_identity(method.get(which))
                       for which in ('forecasts', 'scores'))
               for method in record['methods'])


def file_identity(raw: bytes | None):
    """[size, SHA-256] of a file's bytes, as the record holds it; None for no file."""
    return None if raw is None else [len(raw), hashlib.sha256(raw).hexdigest()]


def draw_in(raw: bytes | None, path: Path, key: str):
    """The draw a small file gives for a key: an int; None if there is no file or no such key; 'garbled' if the file
    cannot be read as the project's small files are (the job says so where it settles the file)."""
    if raw is None:
        return None
    try:
        return method_flags._draw(path, method_flags.flag_of_bytes(raw, str(path)), key)
    except method_flags.FlagFault:
        return 'garbled'


def remedy() -> str:
    """The remedies a notice names."""
    return ('It is not put back: the files as they now stand govern. If that is not what you meant: '
            'Retire_Method.bat or Reinstate_Method.bat in this tree (a retirement made now is a new boundary; the '
            'old one does not come back), or your next release from DEV (in DEV itself: the command, and a commit).')


def look(tree_root: Path, game_id: str, variants) -> Findings:
    """Step 2 for one game: read and compare, writing nothing. variants: the methods in the tree (those that do not
    support the game are passed over). Returns the Findings."""
    found = Findings(game_id)

    def read(path: Path) -> bytes | None:
        """A file's bytes or None; a file that cannot be reached is noted and read as None."""
        try:
            return bytes_if_there(path)
        except Unreachable as fault:
            found.unreachable.append(str(fault))
            return None

    raw = read(science_identity.identity_path(tree_root, game_id))
    found.earlier_work = raw is not None
    record = None
    if raw is not None:
        try:
            document = json.loads(raw.decode('ascii'))
            record = document if science_identity.well_formed(document, game_id) and usable(document) else None
        except ValueError:
            record = None
        if record is None:
            found.information.append(f'{game_id}: its last record cannot be used: the files as they stand are '
                                     f'read as usual.')
    held = {method['identity']: method for method in record['methods']} if record else {}
    for variant in variants:
        if not variant.supports(game_id):
            continue
        identity, folder = variant.identity, variant.folder
        start_path, retired_path = folder / method_flags.IN_PLACE_NAME, folder / method_flags.RETIRED_NAME
        since = draw_in(read(start_path), start_path, f'in_place_since_{game_id}')
        retired = draw_in(read(retired_path), retired_path, f'retired_from_{game_id}')
        now = {which: file_identity(read(path)) for which, path in
               zip(('forecasts', 'scores'), lists.variant_list_paths(tree_root, game_id, variant.family,
                                                                    variant.variant))}
        found.earlier_work = found.earlier_work or any(now.values())
        if record is None:
            continue
        last = held.get(identity)
        if last is None:
            found.information.append(f'{game_id}: {identity} is not in the last record: worked as usual.')
            continue
        if last.get('fingerprint') != variant.fingerprint:
            found.information.append(f'{game_id}: {identity} is a new version since the last record: it counts '
                                     f'afresh.')
            continue
        for which in ('forecasts', 'scores'):
            if last.get(which) is None:                     # none when the last job finished
                if now[which] is not None:                  # so one there now appeared outside a job
                    found.changed.setdefault(identity, []).append(which)
                continue
            if now[which] is None:
                found.information.append(f'{game_id}: {identity}: its {which} list is missing (deleted, a '
                                         f'supported fix): it is made again.')
            elif now[which] != last[which]:
                found.changed.setdefault(identity, []).append(which)
        counted = None if since in (None, 'garbled') else since + 1
        if since != 'garbled' and last.get('counted_from') != counted:
            held_words = ('no start' if last.get('counted_from') is None else
                          f'counted from draw {last["counted_from"]}, a start draw of {last["counted_from"] - 1}')
            now_words = 'no start' if since is None else f'a start draw of {since}'
            found.notices.append(f'{game_id}: {identity}: its start differs from the last record (the record: '
                                 f'{held_words}; the file now: {now_words}). {remedy()}')
        if retired != 'garbled' and retired is not None and last.get('retired_from') != retired:
            held_words = ('no retirement' if last.get('retired_from') is None
                          else f'retired from draw {last["retired_from"]}')
            found.notices.append(f'{game_id}: {identity}: its retirement differs from the last record (the record: '
                                 f'{held_words}; the file now: retired from draw {retired}). {remedy()}')
        elif retired is None and last.get('retired_from') is not None:
            found.notices.append(f'{game_id}: {identity}: its retirement differs from the last record (the record: '
                                 f'retired from draw {last["retired_from"]}; the file now: no retirement for this '
                                 f'game). {remedy()}')
    return found
