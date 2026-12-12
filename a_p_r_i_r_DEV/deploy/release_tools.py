r"""DEV's Make_Release.bat: one release ZIP of DEV's approved software.

What this file is for
    The integrated design, S7 section 1 (RAT-164). Under DEV's lock it refuses unless DEV's infrastructure is
    approved as it stands (Make_Installable.bat INFRA, checked against the bytes: the engine, the updater, the
    reporting part, every root file the release ships and the installer) and DEV's environment is at DEV's list (a
    package installed but not on the list is a warning only: the owner, decision log entry 1036, L2; RAT-167).
    It then writes one file, RELEASE_<PC>_<yyyymmdd>_<hhmmss>.zip, in the folder the owner names (or the settings'
    transfer_root), under a temporary name, renamed when whole, never over an existing name; nothing lies beside it.
    Inside, one top folder of the same name holds the two start programs, installer\, tree\ (the software as it lies
    in a tree, each approved part and each approved method with its approval mark) and RELEASE.json (its identity,
    each part's fingerprint and files, and every method by name with its status in DEV: active or retired, a retired
    method's reason in DEV's words, never a draw, and whether its software is included). A method not approved as
    it stands is left out, its status still listed. Nothing of DEV's data, settings, draw numbers, start or
    retirement files goes into a release.

Which part of the design it carries out
    exchange/Claude_Integrated_Design_S7_Release_Receiver_Checklists_v0_7_r2_20261212.md section 1; REQ-16, REQ-17,
    Z01, Z02, SF-C04.

Which of the project's own modules it uses
    installer.layout           the release's shape, its parts and their fingerprints; DEV's approval
    research.method_flags      the approval marks; a retirement file's reason
    research.package_list      DEV's list, and how DEV's environment differs from it
    research.settings          the PC's name; whether a folder lies inside DEV
    research.tree_lock         DEV's lock while the release is made
    research.variant_folders   DEV's methods, their files and fingerprints
    research.windows_text      the project's text form for RELEASE.json

What uses it
    deploy/dev_command.py (the program behind Make_Release.bat), and the tests.
"""
from __future__ import annotations

import json
import os
import zipfile
from pathlib import Path

from installer import layout
from research import method_flags, package_list
from research.settings import PC_PATTERN, inside, pc_name
from research.tree_lock import LaunchRefused, tree_lock
from research.variant_folders import find_variants
from research.windows_text import say_line, text_bytes

# Where DEV keeps its methods, from the tree root.
METHODS_FOLDER = 'src/methods'
# How a release ZIP is compressed (as a backup is).
ZIP_METHOD, ZIP_LEVEL = zipfile.ZIP_DEFLATED, 6
# What the ZIP is called while it is being written; it takes its name only when whole.
UNFINISHED_SUFFIX = '.writing'
# The exit codes: made; refused, nothing written.
EXIT_MADE, EXIT_REFUSED = 0, 2
# After a refusal, the steps of the whole operation (RAT-168, D2): said after the particular fault.
MAKE_RELEASE_STEPS = r"""HOW TO MAKE A RELEASE (the manual, section 11.1):
  1. In DEV, approve what is to ship: Make_Installable.bat for each changed method, and INFRA after a change to the
     engine, the updater, the reporting or the root files; commit each flag.
  2. DEV's .venv must match its list: install_upgrade_dependencies_into_venv.bat VERIFY says whether it does.
  3. Choose an existing folder outside DEV (the settings' transfer_root is used if you name none).
  4. Run, in DEV's folder:
       Make_Release.bat D:\transfer
  5. It writes RELEASE_<PC>_<date>_<time>.zip there and never writes over a ZIP; copy it to each PC's transfer
     folder and unpack it whole there into a new folder (the manual, section 11.2)."""


def release_status(variant_folder: Path, approved: bool, fingerprint: str | None) -> dict:
    """One method's entry in RELEASE.json: {'status', 'reason', 'included', 'fingerprint'}, for example
    {'status': 'retired', 'reason': 'superseded by V2', 'included': True, 'fingerprint': 'ab12...'}. The reason is
    the retirement file's own words when they are one printable line, else '' (a draw is never shipped)."""
    retired = (variant_folder / method_flags.RETIRED_NAME).exists()
    reason = ''
    if retired:
        try:
            reason = ' '.join(method_flags.read_flag(variant_folder / method_flags.RETIRED_NAME).get('reason', '')
                              .split())
        except method_flags.FlagFault:
            reason = ''
        reason = reason if reason.isprintable() else ''
    return {'status': 'retired' if retired else 'active', 'reason': reason, 'included': approved,
            'fingerprint': fingerprint if approved else None}


def members_and_document(dev: Path, name: str, moment) -> tuple:
    """What the release holds: ({name in the release: path in DEV}, RELEASE.json's content, lines to say)."""
    files, said = layout.part_files(dev), []
    installer_files = layout.installer_files_in_dev(dev)
    members = {name_in_release: path for name_in_release, path in installer_files.items()}
    for part in ('engine', 'updater', 'reporting', 'root'):
        members.update({f'{layout.TREE_FOLDER}/{relative}': dev / relative for relative in files[part]})
    members[f'{layout.TREE_FOLDER}/{layout.INFRASTRUCTURE_FLAG}'] = dev / layout.INFRASTRUCTURE_FLAG
    variants, refused = find_variants(dev / METHODS_FOLDER)
    methods = {}
    for variant in variants:
        approved = method_flags.installable_state(variant.folder, {'fingerprint': variant.fingerprint}) == \
            method_flags.FLAGGED
        methods[variant.identity] = release_status(variant.folder, approved, variant.fingerprint)
        if approved:
            for path, _ in variant.fingerprint_lines:
                members[f'{layout.TREE_FOLDER}/{METHODS_FOLDER}/{path}'] = dev / METHODS_FOLDER / path
            members[f'{layout.TREE_FOLDER}/{METHODS_FOLDER}/{variant.identity}/{method_flags.INSTALLABLE_NAME}'] = \
                variant.folder / method_flags.INSTALLABLE_NAME
        else:
            said.append(f'  left out: {variant.identity} (not approved as it stands; Make_Installable.bat makes the '
                        f'flag); its status is still listed')
    for identity, why in refused:
        if '/' in identity:
            methods[identity] = release_status(dev / METHODS_FOLDER / identity, False, None)
        said.append(f'  left out: {identity} (its folder fails its checks: {why})')
    parts = {part: {'fingerprint': fingerprint, 'files': files[part]} for part, fingerprint in (
        ('engine', None), ('updater', None), ('reporting', None), ('root', None))}
    approval = layout.approval_fingerprints(dev, layout.sha256_lines_fingerprint(installer_files))
    parts['engine']['fingerprint'] = approval['fingerprint']
    parts['updater']['fingerprint'] = approval['updater_fingerprint']
    parts['reporting']['fingerprint'] = approval['reporting_fingerprint']
    parts['root']['fingerprint'] = approval['launcher_fingerprint']
    parts['installer'] = {'fingerprint': approval['installer_fingerprint'], 'files': sorted(installer_files)}
    document = {'format': layout.RELEASE_FORM, 'name': name, 'pc': pc_name(),
                'time': moment.strftime('%Y-%m-%d %H:%M:%S'), 'parts': parts, 'methods': dict(sorted(methods.items()))}
    return members, document, said


def environment_differences(dev: Path) -> list:
    """Each way in which the Python running (DEV's own, by its launcher) differs from DEV's list, in words; [] if
    none. A list that cannot be read is one difference, named."""
    try:
        return package_list.differences(package_list.read_list(dev / package_list.LIST_FILE_NAME))
    except package_list.ListUnreadable as fault:
        return [str(fault)]


def environment_warnings(dev: Path) -> list:
    """The packages installed in DEV's environment but not on its list, in words, for example ['pandas 3.1.1:
    installed, not on the list']; [] if none. Each is a warning, never a reason to refuse (RAT-167, L2)."""
    return [line for line in environment_differences(dev) if line.endswith(package_list.NOT_ON_LIST)]


def refusals(dev: Path) -> list:
    """Why DEV cannot make a release now, in words; [] if it can: its infrastructure not approved as it stands
    (the installer and its start programs included), or its environment not at its list (a package not on the list
    is not a reason: environment_warnings)."""
    found = []
    installer_files = layout.installer_files_in_dev(dev)
    missing = [name for name in layout.START_PROGRAMS if name not in installer_files]
    if missing:
        found.append(f'the installer\'s start programs are missing from installer\\{layout.START_FOLDER}: '
                     f'{", ".join(missing)}')
    approval = layout.approval_fingerprints(dev, layout.sha256_lines_fingerprint(installer_files))
    state = method_flags.installable_state(dev / 'src', approval)
    if state != method_flags.FLAGGED:
        found.append(f'DEV\'s infrastructure is {state} (Make_Installable.bat INFRA approves it as it stands)')
    found += [f'DEV\'s environment differs from its list: {line}' for line in environment_differences(dev)
              if not line.endswith(package_list.NOT_ON_LIST)]
    return found


def write_zip(members: dict, document: dict, folder: Path, name: str) -> Path:
    """Write the release ZIP under a temporary name and give it its own name only when whole, never over an existing
    file. Returns its path. Raises FileExistsError if the name is taken (the unfinished file is removed), or OSError."""
    path = folder / f'{name}.zip'
    unfinished = folder / f'{name}.zip.{os.getpid()}{UNFINISHED_SUFFIX}'
    try:
        with zipfile.ZipFile(unfinished, 'x', compression=ZIP_METHOD, compresslevel=ZIP_LEVEL) as archive:
            for member in sorted(members):
                archive.write(members[member], f'{name}/{member}')
            archive.writestr(f'{name}/{layout.RELEASE_FILE}',
                             text_bytes(json.dumps(document, indent=1, sort_keys=True) + '\n'))
        if os.name == 'nt':
            os.rename(unfinished, path)         # Windows' rename never replaces a file
        else:
            os.link(unfinished, path)           # nor does a link; then the unfinished name goes
            os.unlink(unfinished)
    except BaseException:
        if unfinished.exists():
            unfinished.unlink()
        raise
    return path


def make_release(settings, arguments: list, moment, say=say_line) -> int:
    """Make_Release.bat [<folder>]: write_release_zip's work, its refusals followed by MAKE_RELEASE_STEPS."""
    code = write_release_zip(settings, arguments, moment, say)
    if code == EXIT_REFUSED:
        say(MAKE_RELEASE_STEPS)
    return code


def write_release_zip(settings, arguments: list, moment, say=say_line) -> int:
    """Make_Release.bat [<folder>]: write one release ZIP of DEV's approved software.

    settings: DEV's settings.  arguments: what the owner typed: nothing (the settings' transfer_root) or one folder.
    moment: the present time on the PC's clock.  say: prints one line.
    Returns EXIT_MADE, or EXIT_REFUSED having said why (nothing written).
    """
    dev, when = settings.tree_root, moment.strftime('%Y-%m-%d %H:%M')
    say(f'MAKE RELEASE - START - {when} - the DEV tree at {dev}')
    if len(arguments) > 1:
        say('REFUSED: Make_Release.bat takes one folder at most (without one, the settings\' transfer_root).')
        return EXIT_REFUSED
    folder = Path(arguments[0]) if arguments else settings.transfer_root
    if folder is None:
        say('REFUSED: no folder was named and DEV\'s settings name no transfer_root. Name a folder outside DEV, for '
            'example: Make_Release.bat D:\\a_p_r_i_r_transfer')
        return EXIT_REFUSED
    if not folder.is_absolute() or inside(folder, dev) or inside(dev, folder) or not folder.is_dir():
        say(f'REFUSED: {folder} must be an existing folder, given by its full path, outside DEV. Nothing was written.')
        return EXIT_REFUSED
    if not PC_PATTERN.fullmatch(pc_name()):
        say(f'REFUSED: this PC\'s name "{pc_name()}" holds characters a release\'s name cannot carry.')
        return EXIT_REFUSED
    name = layout.release_name(pc_name(), moment)
    try:
        with tree_lock(dev, 'make release', when):
            for line in environment_warnings(dev):
                say(f'WARNING: DEV\'s environment: {line} (a warning only; it does not stop a release).')
            found = refusals(dev)
            if found:
                for line in found:
                    say(f'REFUSED: {line}.')
                say('Nothing was written.')
                return EXIT_REFUSED
            members, document, said = members_and_document(dev, name, moment)
            path = write_zip(members, document, folder, name)
    except LaunchRefused as fault:
        say(f'REFUSED: {fault}')
        return EXIT_REFUSED
    except FileExistsError:
        say(f'REFUSED: {folder / (name + ".zip")} already exists; a release is never written over. Run it again in a '
            f'second.')
        return EXIT_REFUSED
    except OSError as fault:
        say(f'REFUSED: the release could not be written into {folder} ({type(fault).__name__}: {fault}). Nothing '
            f'was left behind.')
        return EXIT_REFUSED
    included = sum(1 for entry in document['methods'].values() if entry['included'])
    retired = sum(1 for entry in document['methods'].values() if entry['status'] == 'retired')
    say(f'Release made: {path}')
    say('  parts: ' + ', '.join(f'{part} {entry["fingerprint"][:12]}...' for part, entry in document['parts'].items()))
    say(f'  methods: {len(document["methods"])} named, {included} with their software, {retired} retired in DEV')
    for line in said:
        say(line)
    say(f'Next: unpack it whole into a new short folder outside every tree (in that folder: tar -xf "{path}"), then '
        f'run Install_Release.bat from the unpacked folder.')
    say(f'MAKE RELEASE - END - {when}')
    return EXIT_MADE
