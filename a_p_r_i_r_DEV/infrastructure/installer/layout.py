r"""What a release is, as files: its name, what lies at its top, its parts, and how each part's fingerprint is made.

What this file is for
    One place that knows the shape of a release (the integrated design, S7 section 1; RAT-164): one ZIP whose one
    top folder RELEASE_<PC>_<yyyymmdd>_<hhmmss> holds the two start programs, installer\, tree\ and RELEASE.json.
    DEV's release command builds that shape from DEV and the release's own check reads it back; both use the
    functions here, so the two never disagree about which file belongs to which part or how a part's fingerprint
    is made. The same fingerprints make DEV's approval of the infrastructure (Make_Installable.bat INFRA).

    The installer lies in DEV in the folder installer\, its start programs in installer\start\. In a release the
    start programs lie at the top and the rest in installer\. The installer's fingerprint is made over the names
    the files have in a release, so that DEV and a release work it out the same way.

Which part of the design it carries out
    exchange/Claude_Integrated_Design_S7_Release_Receiver_Checklists_v0_7_r2_20261212.md sections 1 and 2 (the
    release's contents, its identity, its parts and DEV's approval of them, the installer's own fingerprint).

Which of the project's own modules it uses
    research.code_identity   the engine's, the updater's and the reporting part's files and fingerprints; the root
                             files that run; the one way a file is hashed

    infrastructure.shared.db_record       where a tree keeps its record of the DB files it was given

What uses it
    infrastructure/deploy/tree_parts.py and infrastructure/deploy/dev_tools.py (DEV's approval),
    infrastructure/deploy/release_tools.py (Make_Release), installer/release_check.py (the release's own check),
    installer/db_delivery.py, installer/receiver.py, and the tests.
"""
from __future__ import annotations

import hashlib
import re
from pathlib import Path

from infrastructure.shared import db_record, parts
from research import code_identity

# The four things at a release's top (besides its two start programs): the file that lists the release, the
# installer's folder, and the folder that holds the software as it lies in a tree.
RELEASE_FILE = 'RELEASE.json'
INSTALLER_FOLDER = 'installer'
TREE_FOLDER = 'tree'
# The form of RELEASE.json, named in it, so that a later form is told apart. (The first form, RELEASE-1, had no
# "database", and the second no "infrastructure_folders": releases of them are installed by the installer they hold.)
RELEASE_FORM = 'RELEASE-3'
# Where the start programs lie in DEV, inside the installer's folder; in a release they lie at the top.
START_FOLDER = 'start'
# The two start programs, each a thin BAT with its Python program beside it (S7 section 1).
START_PROGRAMS = ('Install_Release.bat', 'Install_Release.py', 'Copy_From_Backup.bat', 'Copy_From_Backup.py')
# A release's name: RELEASE_<PC>_<yyyymmdd>_<hhmmss>, the PC as a backup's name gives it (S6).
NAME_PATTERN = re.compile(r'RELEASE_([A-Za-z0-9][A-Za-z0-9-]{0,30})_(\d{8})_(\d{6})\Z')
# The files every tree has at its root: the root files that run (LAUNCHER_FILES of infrastructure/shared/parts.py: the
# launcher BATs and the environment scripts) and the documents DEV's approval also covers (the manual and the example
# settings files; owner, decision log entry 402). They are shipped in every release. The settings files themselves, the
# owner's list of what a backup leaves out among them (BACKUP_EXCLUDE.ini, RAT-200), are never here: they are each
# tree's own.
ROOT_FILES = parts.LAUNCHER_FILES + ('OPERATIONS_MANUAL.md', 'REPORT_SETTINGS.example.ini', 'ENVIRONMENT.example.ini',
                                     'BACKUP_EXCLUDE.example.ini')
# The environment files among them (RAT-171: the four plain BATs and requirements.txt, the list the dependency BAT
# writes), which the receiver puts in alone at the environment's pause (S7 section 3 step 4). The example settings
# files a fresh folder is given with them are EXAMPLE_SETTINGS below; the first is ENVIRONMENT.ini's.
ENVIRONMENT_FILES = ('create_venv.bat', 'install_upgrade_dependencies_into_venv.bat', 'activate_venv.bat',
                     'deactivate_venv.bat', 'requirements.txt')
# The two root programs RAT-171 retired (the environment scripts became plain BATs). An install or a copy of software
# removes them from a tree that still holds them, by these names only; no other root file is ever removed this way.
RETIRED_ROOT_FILES = ('create_venv.py', 'install_upgrade_dependencies_into_venv.py')
EXAMPLE_SETTINGS = ('ENVIRONMENT.example.ini', 'REPORT_SETTINGS.example.ini', 'BACKUP_EXCLUDE.example.ini')
# The parts a release lists, each with its files and its fingerprint, and the name DEV's approval gives that
# fingerprint. "infrastructure_folders" are the two folders of infrastructure\ that every tree is given (RAT-202).
APPROVED_AS = {'engine': 'fingerprint', 'updater': 'updater_fingerprint', 'reporting': 'reporting_fingerprint',
               'root': 'launcher_fingerprint', 'infrastructure_folders': 'folders_fingerprint',
               'installer': 'installer_fingerprint'}
PARTS = tuple(APPROVED_AS)
# The file in DEV's src folder (and in a release's tree\src) that holds DEV's approval of the infrastructure.
INFRASTRUCTURE_FLAG = 'src/I_AM_INSTALLABLE'
# The folder of a tree that holds the database facility and the owner's own work beside it (R-052), DEV's approval of
# the project's files in it (from that folder), and a tree's own record of the files delivered into it. It is no part:
# it has an approval of its own (Make_Installable.bat DB), and nothing of it is in the infrastructure's.
DB_FOLDER = 'DB'
DB_FLAG = 'system/I_AM_INSTALLABLE'
DB_RECORD = db_record.RECORD


def release_name(pc: str, moment) -> str:
    """A release's name, for example release_name('3900X', <12 Dec 2026 15:30:00>) is
    'RELEASE_3900X_20261212_153000'."""
    return f'RELEASE_{pc}_{moment.strftime("%Y%m%d_%H%M%S")}'


def time_in_name(name: str) -> str | None:
    """The time a release's name carries, as 'yyyymmdd_hhmmss' (which sorts as time does), for example
    '20261212_153000'; None if the name is not a release's name (the order of two releases is then not known)."""
    found = NAME_PATTERN.fullmatch(name or '')
    return f'{found.group(2)}_{found.group(3)}' if found else None


def sha256_lines_fingerprint(named: dict) -> str:
    """One SHA-256 over files given by name, made as the engine's is: over the lines '<name><TAB><sha256><LF>' in
    name order. named: {name: the file's path}, for example {'installer/receiver.py': Path(...)}. Returns 64
    hexadecimal characters."""
    return digests_fingerprint({name: code_identity.sha256_of_file(path) for name, path in named.items()})


def digests_fingerprint(digests: dict) -> str:
    """The same fingerprint from digests already worked out: {name: SHA-256}, as {'DB_BUILD.bat': 'ab12...'}."""
    text = ''.join(f'{name}\t{digests[name]}\n' for name in sorted(digests))
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def installer_files_in_dev(dev_root: Path) -> dict:
    """The installer's files in DEV, by the names they have in a release: {name: path in DEV}, for example
    {'Install_Release.bat': <DEV>/infrastructure/installer/start/Install_Release.bat, 'installer/receiver.py': ...};
    {} if DEV has no installer folder. Python's caches are left out."""
    folder, found = Path(dev_root) / parts.HOME / INSTALLER_FOLDER, {}
    for relative in code_identity.files_of_folder(folder):
        name = relative.rpartition('/')[2]
        found[name if relative == f'{START_FOLDER}/{name}' else f'{INSTALLER_FOLDER}/{relative}'] = folder / relative
    return found


def installer_fingerprint_of_dev(dev_root: Path) -> str:
    """The installer's fingerprint, worked out from DEV's installer folder (see installer_files_in_dev)."""
    return sha256_lines_fingerprint(installer_files_in_dev(dev_root))


def root_files_of(tree_root: Path) -> list:
    """Those of ROOT_FILES a tree holds, in name order, for example ['Backup.bat', 'ENVIRONMENT.example.ini', ...]."""
    return sorted(name for name in ROOT_FILES if (Path(tree_root) / name).is_file())


def root_fingerprint(tree_root: Path) -> str:
    """One SHA-256 over the root files a tree holds (root_files_of), made as the engine's fingerprint is. It is
    the part of DEV's approval that covers the root files, documents included; no research job reads it."""
    tree_root = Path(tree_root)
    return sha256_lines_fingerprint({name: tree_root / name for name in root_files_of(tree_root)})


def part_files(tree_root: Path) -> dict:
    """The files of each of a tree's five software parts, as paths from the tree root: {'engine': [...],
    'updater': [...], 'reporting': [...], 'infrastructure_folders': [...], 'root': [...]}, the root files last, as an
    install puts them."""
    return {'engine': code_identity.infrastructure_files(tree_root),
            'updater': code_identity.updater_files(tree_root),
            'reporting': code_identity.reporting_files(tree_root),
            'infrastructure_folders': parts.folder_files(tree_root),
            'root': root_files_of(tree_root)}


def approval_fingerprints(tree_root: Path, installer_fingerprint: str) -> dict:
    """What DEV's approval of the infrastructure vouches for, worked out from a tree's files now (DEV itself, or a
    release's tree/ folder) and the installer's fingerprint: {'fingerprint': the engine's, 'updater_fingerprint',
    'reporting_fingerprint', 'launcher_fingerprint': the root files', 'folders_fingerprint': that of the two folders of
    infrastructure a tree is given, 'installer_fingerprint'}. Only the first is the engine's: a change to any other
    makes no forecast or score again."""
    return {'fingerprint': code_identity.infrastructure_fingerprint(tree_root),
            'updater_fingerprint': code_identity.updater_fingerprint(tree_root),
            'reporting_fingerprint': code_identity.reporting_fingerprint(tree_root),
            'launcher_fingerprint': root_fingerprint(tree_root),
            'folders_fingerprint': parts.folders_fingerprint(tree_root),
            'installer_fingerprint': installer_fingerprint}
