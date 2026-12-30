"""What a tree's software is as files, for DEV's own tools: the root files, a tree's infrastructure, one method.

What this file is for
    The few facts DEV's tools and the method template's checks need: which files are a tree's infrastructure (the
    engine, the updater, the reporting part, infrastructure\\shared and infrastructure\\backup, and the root files) and
    which files are one method (its own files and the helper files it lists), and the fingerprint of the root files
    that DEV's approval covers. It takes them from the release's layout (installer/layout.py), the one place that knows
    them, so that DEV's approval, a release and its receiver never disagree. Copying, backing up and running a tree's
    job moved to the receiver (installer/, S7, build stage B2), with the plan of an install.

    It also puts DEV's root and its folder infrastructure on Python's import path (at its end, so that nothing there
    hides a module of src), so that DEV's tools find the package infrastructure and the installer, which is called
    plainly "installer" because it lies at the top of a release.

Which part of the design it carries out
    exchange/Claude_Integrated_Design_S7_Release_Receiver_Checklists_v0_7_r2_20261212.md section 1 (DEV's approval
    covers every root file a release ships).

Which of the project's own modules it uses
    installer.layout   the root files, a tree's parts, the root files' fingerprint

What uses it
    infrastructure/deploy/dev_tools.py, method_template/diagnostic_cases.py, and the tests.
"""
from __future__ import annotations

import sys
from pathlib import Path

# DEV's root. This file lies in its infrastructure/deploy/, beside the installer's folder.
DEV_ROOT = Path(__file__).resolve().parents[2]
for _folder in (DEV_ROOT, DEV_ROOT / 'infrastructure'):
    if str(_folder) not in sys.path:
        sys.path.append(str(_folder))

from installer import layout                        # noqa: E402  (after the path line above)

# The files every tree has at its root (installer/layout.py): the root files that run and the three documents.
ROOT_FILES = layout.ROOT_FILES
# Where a tree keeps its methods, from the tree root.
METHODS_FOLDER = 'src/methods'


def infrastructure_paths(tree_root: Path) -> list:
    """Every file of a tree's infrastructure, as paths from the tree root: the engine (what its fingerprint
    covers), the updater, the reporting part, the two folders of infrastructure it is given, and last those of the root
    files that are there."""
    return [name for names in layout.part_files(tree_root).values() for name in names]


def launcher_fingerprint(tree_root: Path) -> str:
    """One SHA-256 over the root files a tree holds (ROOT_FILES): the part of DEV's approval of the infrastructure
    that covers them, documents included (installer/layout.py, root_fingerprint). No research job reads it."""
    return layout.root_fingerprint(tree_root)


def method_paths(variant) -> list:
    """The files one method consists of, as paths from the tree root: its declaration, its own files and the
    helper files it lists (exactly what its fingerprint covers). For example
    ['src/methods/E_002/RECUR_MEAN_ALL_V1/VARIANT.json', ..., 'src/methods/_shared/recurrence_gaps_v1.py']."""
    return [f'{METHODS_FOLDER}/{path}' for path, _ in variant.fingerprint_lines]
