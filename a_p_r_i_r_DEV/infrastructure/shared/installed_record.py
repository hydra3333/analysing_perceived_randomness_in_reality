"""The installed record of a QA or a PROD (records/INSTALLED.json), and the check of the software against it.

What this file is for
    The integrated design, S1 section 4 (REQ-20, REQ-22; proposal 13; Z05). A QA or a PROD records the software it
    was authorised to hold: the last release applied, the fingerprint of each part that runs (the engine, the
    updater, the reporting part, and under "launchers" what starts and runs the tree: the root launchers with the
    environment scripts, infrastructure\\shared and infrastructure\\backup) and of every method it is authorised to
    hold. Only the receiver writes the record, after it has verified its work (S7); no ordinary command writes it, and
    it never records whatever bytes happen to be on the disk.

    At the start of every ordinary command in a QA or a PROD (S1 step 4), check() computes the same fingerprints from
    the tree, finding every method folder by reading its declaration without loading any method's code. Any
    difference is a STOP before the command does any work of its own: nothing is trusted or discarded on the say of
    software that cannot be vouched for. Nothing is approved, deleted or put back by the check. The remedy is the
    release's installer again, a restore of the tree's own backup, or a fresh tree; a backup still works.

    The check covers what runs, not the documents: a note written in a tree's copy of the manual never stops a
    command (the release itself is checked against DEV's approval of every root file, S7). It is not a promise that
    every change is detected: a file outside the fingerprints, such as a report, is not software (accepted, REQ-22).
    DEV has no installed record: its software is Git's.

Which of the project's own modules it uses
    research.code_identity     the fingerprints of the parts, and the launchers that run
    research.variant_folders   find_variants: every method folder and its fingerprint, no method's code loaded
    research.windows_text      the project's text form for the record

What uses it
    research_command.py (the start of every command, in a QA or a PROD); the receiver (S7) writes the record.
"""
import json
import os
from pathlib import Path

from infrastructure.shared import parts
from research import code_identity
from research.variant_folders import find_variants
from research.windows_text import TextRefused, text_bytes, text_of

# Where the record lies, from the tree root; and the form it is written in.
RECORD = Path('records') / 'INSTALLED.json'
RECORD_FORM = 'INSTALLED-1'
# The parts that run, by the names the record gives them.
PARTS = ('engine', 'updater', 'reporting', 'launchers')
# What a difference of the last of them is called: the one fingerprint covers all three
# (infrastructure/shared/parts.py).
WORDS_OF_LAUNCHERS = 'the launchers, infrastructure\\shared or infrastructure\\backup differ'
# The roles that have an installed record.
ROLES_WITH_A_RECORD = ('QA', 'PROD')


class SoftwareDiffers(Exception):
    """The installed software is not what the record says, or the record is missing or cannot be read. The message
    names what differs, says that nothing has been changed, and names the remedies."""


def parts_now(tree_root: Path) -> dict:
    """The fingerprint of each part that runs, computed from the tree now: {'engine': ..., 'updater': ...,
    'reporting': ..., 'launchers': ...}, each 64 hexadecimal characters."""
    return {'engine': code_identity.infrastructure_fingerprint(tree_root),
            'updater': code_identity.updater_fingerprint(tree_root),
            'reporting': code_identity.reporting_fingerprint(tree_root),
            'launchers': parts.launchers_fingerprint(tree_root)}


def methods_now(tree_root: Path) -> dict:
    """{identity: fingerprint} of every method folder of the tree, found by reading its declaration; a folder that
    fails its checks is there with None, for example {'E_002/RECUR_MEAN_ALL_V1': 'ab12...', 'E_901/BROKEN_V1': None}.
    """
    methods_root = Path(tree_root) / 'src' / 'methods'
    if not methods_root.is_dir():
        return {}
    variants, refused = find_variants(methods_root)
    found = {variant.identity: variant.fingerprint for variant in variants}
    found.update((identity, None) for identity, _ in refused)
    return found


def record_of(tree_root: Path, release: str, zip_sha256: str, methods: dict, copied_from: str = '') -> dict:
    """The record the receiver writes once it has verified its work (S7): the release applied (its name and the
    ZIP's SHA-256), the parts' fingerprints computed from what it installed, and every method the tree is authorised
    to hold, {identity: fingerprint} (those it installed, those held back at an earlier approved version, those left
    alone); copied_from: the backup a copy of software came from, or ''."""
    return {'format': RECORD_FORM, 'release': {'name': release, 'zip_sha256': zip_sha256},
            'copied_from_backup': copied_from, 'parts': parts_now(tree_root), 'methods': dict(sorted(methods.items()))}


def write_record(tree_root: Path, record: dict) -> Path:
    """Write the record whole, in the project's text form: beside its place under another name, then put in
    place. Returns its path. (The receiver's own copy of this code writes it; no ordinary command does.)"""
    path = Path(tree_root) / RECORD
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + '.writing')
    temporary.write_bytes(text_bytes(json.dumps(record, indent=1) + '\n'))
    os.replace(temporary, path)
    return path


def read_record(tree_root: Path) -> dict:
    """The record, read and checked for its form. Raises SoftwareDiffers if it is missing or cannot be read."""
    path = Path(tree_root) / RECORD
    try:
        record = json.loads(text_of(path.read_bytes(), str(path)))
        if type(record) is not dict or record.get('format') != RECORD_FORM:
            raise ValueError(f'not a record of the form {RECORD_FORM}')
        if type(record.get('parts')) is not dict or set(record['parts']) != set(PARTS):
            raise ValueError('"parts" does not name the four parts')
        if type(record.get('methods')) is not dict or not all(
                type(fingerprint) is str for fingerprint in record['methods'].values()):
            raise ValueError('"methods" is not a map of each method to its fingerprint')
    except FileNotFoundError:
        raise SoftwareDiffers(remedy(path, ['the installed record is missing'])) from None
    except (OSError, TextRefused, ValueError) as fault:
        raise SoftwareDiffers(remedy(path, [f'the installed record cannot be read ({fault})'])) from None
    return record


def differences(tree_root: Path, record: dict) -> list:
    """Each way in which the tree's software differs from the record, in plain words, for example
    ['the engine differs', 'E_002/RECUR_MEAN_ALL_V1 is listed but missing', 'E_901/NEW_V1 is there but not
    listed']; [] if none."""
    found = []
    now = parts_now(tree_root)
    found += [f'{WORDS_OF_LAUNCHERS if part == "launchers" else f"the {part} differs"} from the record'
              for part in PARTS if now[part] != record['parts'][part]]
    methods = methods_now(tree_root)
    for identity, fingerprint in sorted(record['methods'].items()):
        if identity not in methods:
            found.append(f'{identity} is listed but missing')
        elif methods[identity] != fingerprint:
            found.append(f'{identity} differs from the record' if methods[identity] else
                         f'{identity} fails its checks')
    found += [f'{identity} is there but not listed' for identity in sorted(set(methods) - set(record['methods']))]
    return found


def remedy(path: Path, found: list) -> str:
    """The words of the STOP: what differs, that nothing has been changed, and the remedies."""
    return (f'THE INSTALLED SOFTWARE DIFFERS FROM ITS RECORD ({path}): {"; ".join(found)}. Nothing has been '
            f'changed. Put it right with the release\'s installer again, or a restore of this tree\'s own backup, or '
            f'a fresh tree. A backup still works (Backup.bat).')


def check(tree_root: Path) -> None:
    """S1 step 4, in a QA or a PROD: the tree's software against its installed record. Raises SoftwareDiffers (the
    STOP) naming what differs; returns None if nothing does."""
    record = read_record(tree_root)
    try:
        found = differences(tree_root, record)
    except OSError as fault:                # a part or a method that cannot be read: the same STOP, named
        raise SoftwareDiffers(remedy(Path(tree_root) / RECORD, [
            f'the software could not be read ({getattr(fault, "filename", None) or "a file of the tree"}: '
            f'{type(fault).__name__}: {fault.strerror or fault})'])) from None
    if found:
        raise SoftwareDiffers(remedy(Path(tree_root) / RECORD, found))
