r"""What starts and runs a tree: its root files that run, its two folders of infrastructure, and their one fingerprint.

What this file is for
    A tree is started by the BATs at its root, and run by infrastructure\shared (its settings, lock, package list,
    records and clock) and infrastructure\backup. None of it computes a forecast, a score or a report, so none of it is
    in the engine's fingerprint, and a change to it makes nothing again (RAT-202).
    This file holds the one list of those root files, the one list of the two folders, and the fingerprint the installed
    record of a QA or a PROD keeps of both together, under its name "launchers". It is made over the root files exactly
    as before the two folders existed, and then over every file of theirs. So:
      a tree or a backup from before the folders has none of them, and its record stays right as it is;
      a file of theirs that is changed, missing or added is a difference like any other;
      a copier of a release from before the folders, which would leave them out, finds that the software of a newer
      backup does not agree with its record, and refuses it.
    The record keeps its form, so an older release's installer can still read which release a tree last applied.
    The approval in DEV, a release, its own check, an install and a copy all take the two folders from here.
    DEV's installer\ and deploy\ lie beside them under infrastructure\ and are never given to a tree.

Which part of the design it carries out
    exchange/Claude_Infrastructure_And_Research_Plan_v0_2_20261230.md sections 4 and 5 (RAT-202); for the root files,
    the integrated design's S1 sections 1 and 4 and S6 section 4, as RAT-171 has them.

Which of the project's own modules it uses
    research.code_identity   files_of_folder, sha256_of_file, fingerprint_of_files

What uses it
    infrastructure/shared/installed_record.py; installer/layout.py, installer/planner.py, installer/release_check.py and
    installer/copying.py; infrastructure/deploy/dev_tools.py; and the tests.
"""
from __future__ import annotations

import hashlib
from pathlib import Path

from research.code_identity import files_of_folder, fingerprint_of_files, sha256_of_file

# The folder of a tree that holds the two below, and in DEV the installer and the deploy tools too. Nothing lies
# directly in it: a file there would be in no fingerprint.
HOME = 'infrastructure'
# The two folders every release brings and every tree holds, in name order. An install or a copy replaces them.
GIVEN_FOLDERS = (f'{HOME}/backup', f'{HOME}/shared')
# The root files of every tree that run: each launcher BAT, which starts src\research_command.py with its word, the
# four environment BATs, plain and alone (S1 sections 1 and 4, S6 section 4, as RAT-171 has them), and
# requirements.txt, the list of required packages the dependency BAT writes and the other programs read. Their
# fingerprint is one of the parts the installed record of a QA or a PROD names, so a changed or missing list is seen
# there too; DEV's own launchers stay in DEV and are not among them. Run_Studies.bat (RAT-188, decision log entry
# 1304), the one list of the tree's studies, is among them: Run_Research.bat calls it after a clean job.
LAUNCHER_FILES = ('Run_Research.bat', 'Run_Reports.bat', 'Run_Results_Updater.bat', 'Backup.bat',
                  'Retire_Method.bat', 'Reinstate_Method.bat', 'Run_Studies.bat',
                  'create_venv.bat', 'install_upgrade_dependencies_into_venv.bat', 'activate_venv.bat',
                  'deactivate_venv.bat', 'requirements.txt')
# What the launchers' fingerprint says of a launcher that is not there.
MISSING = 'MISSING'


def folder_files(tree_root: Path) -> list:
    """Every file of the two folders that a tree holds now, as paths from the tree root, in order, for example
    ['infrastructure/backup/__init__.py', ...]; [] in a tree from before them. Raises OSError if one cannot be
    listed."""
    return [f'{folder}/{name}' for folder in GIVEN_FOLDERS for name in files_of_folder(Path(tree_root) / folder)]


def missing_folders(tree_root: Path) -> list:
    """Those of the two folders of which a tree holds no file, for example ['infrastructure/backup']; [] if none is
    missing. DEV cannot be approved while one is."""
    return [folder for folder in GIVEN_FOLDERS if not files_of_folder(Path(tree_root) / folder)]


def folders_fingerprint(tree_root: Path) -> str:
    """One SHA-256 over the files of the two folders, made as the engine's is: the part of DEV's approval and of a
    release that covers them."""
    return fingerprint_of_files(tree_root, folder_files(tree_root))


def launchers_fingerprint(tree_root: Path) -> str:
    """One SHA-256 over what starts and runs a tree, as the installed record keeps it: over the lines
    '<name><TAB><sha256><LF>' of the root files that run (LAUNCHER_FILES) in name order, one that is not there given as
    MISSING, so that one missing changes the fingerprint (S1 section 4); then over the same lines for each file of the
    two folders. Without the folders it is what it was before they existed."""
    root = Path(tree_root)
    text = ''.join(f'{name}\t{sha256_of_file(root / name) if (root / name).is_file() else MISSING}\n'
                   for name in sorted(LAUNCHER_FILES))
    text += ''.join(f'{name}\t{sha256_of_file(root / name)}\n' for name in folder_files(root))
    return hashlib.sha256(text.encode('utf-8')).hexdigest()
