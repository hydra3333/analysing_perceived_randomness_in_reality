r"""The release's own check: the unpacked release, whole, against its own list (RELEASE.json) and DEV's approval.

What this file is for
    Before anything of a tree is read or changed, each start program checks the release it runs from (the
    integrated design, S7 section 2, step 2; CP1-B01): RELEASE.json is read and checked as ordinary project data;
    every file of the release is there with exactly the fingerprint RELEASE.json gives and the approval mark DEV
    made, by the project's own fingerprint code; a file the release does not list, or an entry that is neither an
    ordinary file nor a folder, refuses the release whole. The remedy is to delete the unpacked folder and unpack the
    ZIP again, or to use another release.

    What it does not do, said plainly (CP1-B01): it does not check the original ZIP's own SHA-256, its paths or its
    CRCs; it is not independent of the release (code from the release necessarily runs to check it); and a whole
    release that is wrong but consistent with itself could pass. That is the risk choice of RAT-164.

    It also holds the two other checks a start program makes first: that the Python running is one this code
    supports (MINIMUM_PYTHON), and that the release folder and a target do not contain each other.

Which part of the design it carries out
    exchange/Claude_Integrated_Design_S7_Release_Receiver_Checklists_v0_7_r2_20261212.md section 2 (steps 1 to 3)
    and section 1 (what RELEASE.json holds).

Which of the project's own modules it uses
    installer.layout           the shape of a release, its parts and their fingerprints
    research.code_identity     the parts' files and fingerprints, worked out from the release's tree\ folder
    research.method_flags      DEV's approval marks (I_AM_INSTALLABLE) and how they stand against the files
    research.variant_folders   the release's methods, found by their declarations (no method's code is loaded)
    research.windows_text      the project's text form

What uses it
    installer/start_programs.py (both start programs), installer/receiver.py and installer/copying.py, and the tests.
"""
from __future__ import annotations

import json
import os
import re
import stat
import sys
from dataclasses import dataclass
from pathlib import Path

from installer import layout
from research import code_identity, method_flags
from research.settings import inside
from research.variant_folders import find_variants
from research.windows_text import TextRefused, text_of

# The oldest Python this code runs on (it uses the forms of Python 3.12). The exact listed version matters only for
# a target's .venv (S7 section 3 step 4).
MINIMUM_PYTHON = (3, 12)
# A method's name in RELEASE.json, as the project's methods are named (family/variant).
METHOD_PATTERN = re.compile(r'E_\d{3}/[A-Z0-9_]{3,96}\Z')
# A fingerprint: 64 hexadecimal characters, lower case.
FINGERPRINT_PATTERN = re.compile(r'[0-9a-f]{64}\Z')
# A method's status in RELEASE.json.
ACTIVE, RETIRED = 'active', 'retired'
# What the check says of the original ZIP, in these words wherever a release is checked (CP1-B01).
NOT_CHECKED_WORDS = ('This checks the unpacked release against its own list and DEV\'s approval only: the original '
                     'ZIP\'s SHA-256, its paths and its CRCs were not checked by this program.')


class ReleaseRefused(Exception):
    """The release is refused whole. The message says what was found, and that the remedy is to delete the unpacked
    folder and unpack the ZIP again, or to use another release."""


@dataclass(frozen=True)
class Release:
    """A release that passed its own check.

    root: the unpacked release's top folder.  document: RELEASE.json as read.  name, pc, time: its identity.
    tree: its tree/ folder (the software as it lies in a tree).  methods: RELEASE.json's methods, {identity:
    {'status', 'reason', 'included', 'fingerprint'}}.
    """
    root: Path
    document: dict
    name: str
    pc: str
    time: str
    tree: Path
    methods: dict

    def included(self) -> list:
        """The methods whose software the release holds, in order."""
        return sorted(identity for identity, entry in self.methods.items() if entry['included'])

    def parts(self) -> dict:
        """{part: fingerprint} as RELEASE.json gives them, for example {'engine': 'ab12...', ...}."""
        return {part: self.document['parts'][part]['fingerprint'] for part in layout.PARTS}


def refusal(release_root: Path, what: str) -> ReleaseRefused:
    """A ReleaseRefused naming the release and what was found, with the remedy."""
    return ReleaseRefused(f'THE RELEASE IS REFUSED ({release_root}): {what}. Nothing of any tree has been read or '
                          f'changed. Delete the unpacked folder and unpack the ZIP again (tar -xf), or use another '
                          f'release.')


def python_problem() -> str | None:
    """The words to say if the Python running is older than this code supports, or None if it is fine."""
    if sys.version_info[:2] >= MINIMUM_PYTHON:
        return None
    return (f'this program needs Python {".".join(map(str, MINIMUM_PYTHON))} or later, but the Python running is '
            f'{".".join(map(str, sys.version_info[:3]))}. Install the Python the release\'s list names, then run it '
            f'again. Nothing was touched.')


def contain_each_other(first: Path, second: Path) -> bool:
    """True if two folders are the same, or one lies inside the other, by their resolved paths; for example a
    release unpacked inside the tree it is to install into."""
    first, second = Path(os.path.realpath(first)), Path(os.path.realpath(second))
    return inside(first, second) or inside(second, first)


def is_relative_name(name) -> bool:
    """True if a name in RELEASE.json is a plain relative path with forward slashes, for example 'src/a.py'."""
    if type(name) is not str or not name or name.startswith('/') or '\\' in name or ':' in name:
        return False
    return all(part not in ('', '.', '..') for part in name.split('/'))


def form_problems(document) -> list:
    """Each way in which RELEASE.json's content is not of the release's form, in plain words; [] if none.
    Only the form is checked here; check_release compares the values with the files."""
    if type(document) is not dict:
        return ['it is not a JSON object']
    problems = []
    if document.get('format') != layout.RELEASE_FORM:
        problems.append(f'"format" is not {layout.RELEASE_FORM}')
    for key in ('name', 'pc', 'time'):
        if type(document.get(key)) is not str or not document.get(key):
            problems.append(f'"{key}" is not a text')
    parts = document.get('parts')
    if type(parts) is not dict or set(parts) != set(layout.PARTS):
        problems.append(f'"parts" does not name exactly the parts {", ".join(layout.PARTS)}')
    else:
        for part, entry in parts.items():
            if (type(entry) is not dict or set(entry) != {'fingerprint', 'files'}
                    or type(entry['fingerprint']) is not str or not FINGERPRINT_PATTERN.match(entry['fingerprint'])
                    or type(entry['files']) is not list or not all(is_relative_name(n) for n in entry['files'])
                    or entry['files'] != sorted(set(entry['files']))):
                problems.append(f'the part "{part}" is not a fingerprint with its files in order')
    methods = document.get('methods')
    if type(methods) is not dict:
        problems.append('"methods" is not a map of each method to its status')
        return problems
    for identity, entry in methods.items():
        if not METHOD_PATTERN.match(identity) or type(entry) is not dict or set(entry) != {
                'status', 'reason', 'included', 'fingerprint'}:
            problems.append(f'the method "{identity}" is not a status of the release\'s form')
            continue
        if entry['status'] not in (ACTIVE, RETIRED) or type(entry['included']) is not bool:
            problems.append(f'{identity}: its status is not "{ACTIVE}" or "{RETIRED}", or "included" is not true '
                            f'or false')
        if type(entry['reason']) is not str or (entry['reason'] and not entry['reason'].isprintable()) or (
                entry['reason'] and entry['status'] != RETIRED):
            problems.append(f'{identity}: its reason is not one line of text, or it has one but is not retired')
        has_fingerprint = type(entry['fingerprint']) is str and FINGERPRINT_PATTERN.match(entry['fingerprint'])
        if (entry['included'] and not has_fingerprint) or (not entry['included'] and entry['fingerprint'] is not None):
            problems.append(f'{identity}: "included" and its fingerprint do not agree (a method with its software has '
                            f'a fingerprint; one without has null)')
    return problems


def read_release_file(release_root: Path) -> dict:
    """RELEASE.json, read and checked for its form, and its name checked against the release's folder.
    Refuses (ReleaseRefused) a file that is missing, not project text, not JSON or not of the form."""
    path = Path(release_root) / layout.RELEASE_FILE
    try:
        document = json.loads(text_of(path.read_bytes(), str(path)))
    except FileNotFoundError:
        raise refusal(release_root, f'{layout.RELEASE_FILE} is missing: this folder is not an unpacked release') \
            from None
    except (OSError, TextRefused, ValueError) as fault:
        raise refusal(release_root, f'{layout.RELEASE_FILE} cannot be read ({fault})') from None
    problems = form_problems(document)
    if problems:
        raise refusal(release_root, f'{layout.RELEASE_FILE} is not of the release\'s form: {"; ".join(problems)}')
    if not layout.NAME_PATTERN.fullmatch(document['name']) or document['name'] != Path(release_root).name:
        raise refusal(release_root, f'{layout.RELEASE_FILE} names the release "{document["name"]}", but its folder is '
                                    f'"{Path(release_root).name}" (unpack it whole, keeping its top folder)')
    return document


def files_found(release_root: Path) -> list:
    """Every file under the release's folder, as paths from it with forward slashes, in order. Refuses
    (ReleaseRefused) an entry that is neither an ordinary file nor a folder (a link, a junction or another reparse
    point is never entered), or a folder that cannot be listed."""
    release_root, found = Path(release_root), []

    def not_listed(fault: OSError):
        """os.walk passes over a folder it cannot list unless told otherwise: refuse instead."""
        raise refusal(release_root, f'a folder cannot be listed ({fault})')

    for current, folders, names in os.walk(release_root, onerror=not_listed):
        for name in list(folders) + names:
            path = Path(current) / name
            mode = os.lstat(path).st_mode
            attributes = getattr(os.lstat(path), 'st_file_attributes', 0)
            if stat.S_ISLNK(mode) or attributes & getattr(stat, 'FILE_ATTRIBUTE_REPARSE_POINT', 0) or not (
                    stat.S_ISDIR(mode) or stat.S_ISREG(mode)):
                raise refusal(release_root, f'"{path.relative_to(release_root).as_posix()}" is not an ordinary file '
                                            f'or folder')
            if stat.S_ISREG(mode):
                found.append(path.relative_to(release_root).as_posix())
        folders.sort()
    return sorted(found)


def expected_files(document: dict, variants) -> set:
    """Every file the release must hold, as paths from its folder: RELEASE.json; the installer part's files (the
    start programs at the top, the rest under installer/); each software part's files and DEV's approval of the
    infrastructure under tree/; and, for each method found, its files and its approval mark under tree/."""
    names = {layout.RELEASE_FILE} | set(document['parts']['installer']['files'])
    for part in ('engine', 'updater', 'reporting', 'root'):
        names |= {f'{layout.TREE_FOLDER}/{name}' for name in document['parts'][part]['files']}
    names.add(f'{layout.TREE_FOLDER}/{layout.INFRASTRUCTURE_FLAG}')
    for variant in variants:
        names |= {f'{layout.TREE_FOLDER}/src/methods/{path}' for path, _ in variant.fingerprint_lines}
        names.add(f'{layout.TREE_FOLDER}/src/methods/{variant.identity}/{method_flags.INSTALLABLE_NAME}')
    return names


def check_parts(release_root: Path, document: dict, tree: Path) -> None:
    """Each software part's files and fingerprint, worked out from the release's tree/ folder, against RELEASE.json;
    the installer's fingerprint against its files; and DEV's approval of the infrastructure against all of them.
    Refuses (ReleaseRefused) the first that differs."""
    parts, found = document['parts'], layout.part_files(tree)
    for part in ('engine', 'updater', 'reporting', 'root'):
        if found[part] != parts[part]['files']:
            raise refusal(release_root, f'the files of the {part} part are not those {layout.RELEASE_FILE} lists')
    now = {'engine': code_identity.infrastructure_fingerprint(tree), 'updater': code_identity.updater_fingerprint(tree),
           'reporting': code_identity.reporting_fingerprint(tree), 'root': layout.root_fingerprint(tree),
           'installer': layout.sha256_lines_fingerprint({name: Path(release_root) / name
                                                         for name in parts['installer']['files']})}
    for part in layout.PARTS:
        if now[part] != parts[part]['fingerprint']:
            raise refusal(release_root, f'the {part} part\'s fingerprint is not the one {layout.RELEASE_FILE} gives '
                                        f'(a file of it was changed)')
    state = method_flags.installable_state(tree / 'src', layout.approval_fingerprints(tree, now['installer']))
    if state != method_flags.FLAGGED:
        raise refusal(release_root, f'DEV\'s approval of the infrastructure ({layout.INFRASTRUCTURE_FLAG}) does not '
                                    f'vouch for these files: it is {state}')


def check_methods(release_root: Path, document: dict, variants, refused) -> None:
    """The release's methods against RELEASE.json and DEV's approval of each. Refuses (ReleaseRefused) a method
    folder that fails its checks, a method included but not there or there but not included, a fingerprint other
    than RELEASE.json's, or an approval mark that does not vouch for the method's files."""
    if refused:
        raise refusal(release_root, 'a method folder fails its checks: '
                      + '; '.join(f'{identity} ({why})' for identity, why in refused))
    there = {variant.identity: variant for variant in variants}
    wanted = {identity for identity, entry in document['methods'].items() if entry['included']}
    if set(there) != wanted:
        odd = sorted(set(there) ^ wanted)
        raise refusal(release_root, f'the methods held are not those {layout.RELEASE_FILE} includes: {", ".join(odd)}')
    for identity, variant in sorted(there.items()):
        if variant.fingerprint != document['methods'][identity]['fingerprint']:
            raise refusal(release_root, f'{identity}: its fingerprint is not the one {layout.RELEASE_FILE} gives')
        state = method_flags.installable_state(variant.folder, {'fingerprint': variant.fingerprint})
        if state != method_flags.FLAGGED:
            raise refusal(release_root, f'{identity}: DEV\'s approval does not vouch for its files: it is {state}')


def check_release(release_root: Path) -> Release:
    """The release's own check, whole (see the head of this file).

    release_root: the unpacked release's top folder, the one the start programs lie in.
    Returns the Release. Refuses (ReleaseRefused) at the first thing found wrong; nothing is changed.
    """
    release_root = Path(os.path.realpath(release_root))
    document = read_release_file(release_root)
    tree = release_root / layout.TREE_FOLDER
    for name in document['parts']['installer']['files']:
        if '/' in name and not name.startswith(f'{layout.INSTALLER_FOLDER}/'):
            raise refusal(release_root, f'the installer part lists "{name}", which is neither a start program at the '
                                        f'top nor a file of {layout.INSTALLER_FOLDER}/')
    found = files_found(release_root)
    methods_root = tree / 'src' / 'methods'
    try:
        variants, refused = find_variants(methods_root) if methods_root.is_dir() else ([], [])
    except OSError as fault:
        raise refusal(release_root, f'its methods cannot be read ({fault})') from None
    expected = expected_files(document, variants)
    unlisted, missing = sorted(set(found) - expected), sorted(expected - set(found))
    if missing:
        raise refusal(release_root, f'{len(missing)} listed file(s) missing, for example "{missing[0]}"')
    if unlisted:
        raise refusal(release_root, f'{len(unlisted)} file(s) the release does not list, for example "{unlisted[0]}"')
    check_parts(release_root, document, tree)
    check_methods(release_root, document, variants, refused)
    return Release(root=release_root, document=document, name=document['name'], pc=document['pc'],
                   time=document['time'], tree=tree, methods=document['methods'])


def describe(release: Release) -> list:
    """What a checked release holds, as lines for the owner."""
    included = release.included()
    retired = sorted(identity for identity, entry in release.methods.items() if entry['status'] == RETIRED)
    left_out = sorted(identity for identity, entry in release.methods.items() if not entry['included'])
    lines = [f'Release {release.name}: made on {release.pc} at {release.time}.',
             '  parts: ' + ', '.join(f'{part} {fingerprint[:12]}...' for part, fingerprint in release.parts().items()),
             f'  methods: {len(release.methods)} named; {len(included)} with their software; {len(retired)} retired '
             f'in DEV; {len(left_out)} left out (not approved as they stand in DEV, or retired and not held)']
    lines += [f'  retired in DEV: {identity}' + (f' ({release.methods[identity]["reason"]})'
                                                if release.methods[identity]['reason'] else '')
              for identity in retired]
    return lines
