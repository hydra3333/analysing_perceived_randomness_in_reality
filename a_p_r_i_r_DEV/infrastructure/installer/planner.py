r"""The plan of an install: what differs between a release's approved software and a tree's, and carrying it out.

What this file is for
    The planner DEV's tools had before the installer, moved into it (the integrated design, S7 section 4). From the
    release's tree\ folder and the target tree it works out the plan: the infrastructure if it differs (a checked
    release's infrastructure is always DEV's approved one); every method of the release that differs or is missing;
    held back, and named, a method whose shared helper would change another method of the target behind its back;
    never added, a method the release names as retired (so a fresh tree gets no retired method); left alone, and
    named, a method the target holds that the release brings no software for. None of the three small files beside a
    method is copied or removed. apply_plan carries it out, the root files (the launchers) last.

Which part of the design it carries out
    exchange/Claude_Integrated_Design_S7_Release_Receiver_Checklists_v0_7_r2_20261212.md section 4 (the plan), section
    3 step 5 (launchers last); proposals 11 and 13, Z05, REQ-20 (DEV prevails within what the release offers and
    the tree can take; nothing unnamed is changed; no absent retired method is installed).

Which of the project's own modules it uses
    infrastructure.shared.parts   the files of the two folders of infrastructure
    installer.db_delivery         the plan of the DB folder's files, and carrying it out
    installer.layout              the root files
    research.code_identity        the parts' files
    research.method_flags         the names of the three small files beside a method, never copied
    research.variant_folders      the methods of the release and of the target, by their declarations
    research.windows_text         reading a declaration of a method folder that fails its checks

What uses it
    installer/receiver.py, and the tests.
"""
from __future__ import annotations

import json
import os
import shutil
from dataclasses import dataclass, field
from pathlib import Path

from infrastructure.shared import parts
from installer import db_delivery, layout
from research import code_identity, method_flags
from research.variant_folders import DECLARATION_NAME, find_variants
from research.windows_text import text_of

# Where a tree keeps its methods, from the tree root.
METHODS_FOLDER = 'src/methods'
# What a method step does in the target.
ADD, REPLACE = 'add', 'replace'
# What a file is called while it is being copied; it is renamed to its own name when whole.
UNFINISHED_SUFFIX = '.writing'


@dataclass(frozen=True)
class MethodStep:
    """One method the install adds or replaces.  identity: 'E_002/RECUR_MEAN_ALL_V1'.  kind: ADD or REPLACE.
    variant: the release's Variant of it (its files and fingerprint)."""
    identity: str
    kind: str
    variant: object


@dataclass
class Plan:
    """What an install would do, worked out from the release and the target as they are.

    infrastructure: infrastructure files to copy, the root files among them (paths from the tree root).
    infrastructure_gone: files of the target's engine, updater, reporting part or two folders of infrastructure the
        release no longer has, and any of the retired root programs (layout.RETIRED_ROOT_FILES) the target still holds.
    engine_differs: the engine's fingerprint changes, so the target's job makes everything again.
    steps: the methods added or replaced.  passed_over: (identity, why) for each method not installed.
    left_alone: methods the target holds and the release brings no software for.
    database: what the release does in the tree's DB folder (installer/db_delivery.py), which is no part of the
        software the research job runs.
    """
    infrastructure: list = field(default_factory=list)
    infrastructure_gone: list = field(default_factory=list)
    engine_differs: bool = False
    steps: list = field(default_factory=list)
    passed_over: list = field(default_factory=list)
    left_alone: list = field(default_factory=list)
    database: db_delivery.DatabasePlan = field(default_factory=db_delivery.DatabasePlan)

    @property
    def software(self) -> bool:
        """True if the install would change the software the research job runs, or a root file."""
        return bool(self.infrastructure or self.infrastructure_gone or self.steps)

    @property
    def anything(self) -> bool:
        """True if the install would change the target at all, its DB files and their record included."""
        return self.software or self.database.anything

    def replaced(self) -> list:
        """The identities of the methods the plan adds or replaces."""
        return [step.identity for step in self.steps]


def copy_file(source_root: Path, target_root: Path, relative: str) -> None:
    """Copy one file from a tree (or a release's tree/ folder) to the same place in another, making its folders.
    It is written under another name and renamed when whole, so that the place never holds half a file.
    For example copy_file(release_tree, qa, 'src/research/scoring.py')."""
    target = Path(target_root) / relative
    target.parent.mkdir(parents=True, exist_ok=True)
    unfinished = target.with_name(target.name + UNFINISHED_SUFFIX)
    shutil.copyfile(Path(source_root) / relative, unfinished)
    os.replace(unfinished, target)


def differing(source_root: Path, target_root: Path, paths) -> list:
    """Those of the given paths (from the tree root) whose file in the target is missing or has other bytes than
    the source's; for example ['src/research/scoring.py']."""
    found = []
    for relative in paths:
        target = Path(target_root) / relative
        if not target.is_file() or target.read_bytes() != (Path(source_root) / relative).read_bytes():
            found.append(relative)
    return found


def infrastructure_paths(tree_root: Path) -> list:
    """Every file of a tree's infrastructure, as paths from the tree root: the engine, the updater, the reporting
    part, the two folders of infrastructure it is given, and last those of the root files that are there."""
    return [name for names in layout.part_files(tree_root).values() for name in names]


def method_paths(variant) -> list:
    """The files one method consists of, as paths from the tree root: its declaration, its own files and the
    helper files it lists (exactly what its fingerprint covers)."""
    return [f'{METHODS_FOLDER}/{path}' for path, _ in variant.fingerprint_lines]


def plan_infrastructure(plan: Plan, source: Path, target: Path) -> None:
    """Fill in the plan's infrastructure part: what differs between the release's infrastructure and the target's."""
    wanted = infrastructure_paths(source)
    plan.infrastructure = differing(source, target, wanted)
    there = (code_identity.infrastructure_files(target) + code_identity.updater_files(target)
             + code_identity.reporting_files(target) + parts.folder_files(target))
    plan.infrastructure_gone = sorted(set(there) - set(wanted)) + [
        name for name in layout.RETIRED_ROOT_FILES if (target / name).is_file()]
    plan.engine_differs = (code_identity.infrastructure_fingerprint(source)
                           != code_identity.infrastructure_fingerprint(target))


def files_of_target_methods(target: Path, theirs, theirs_refused) -> list:
    """For every method folder of the target, the files it uses with what the target holds of each:
    [(identity, ((path from src/methods, sha256 or None if the file is missing), ...)), ...].

    A valid method gives the files its fingerprint covers. A folder that fails its checks gives the helpers its
    declaration lists, if the declaration can be read: bringing a helper it lacks would let it run again as a mix
    nobody approved. One whose declaration cannot be read gives nothing; nothing brought can make it run.
    """
    found = [(variant.identity, variant.fingerprint_lines) for variant in theirs]
    methods_root = Path(target) / METHODS_FOLDER
    for identity, _ in theirs_refused:
        try:
            declared = json.loads(text_of((methods_root / identity / DECLARATION_NAME).read_bytes(),
                                          DECLARATION_NAME))
            helpers = [helper for helper in declared['helpers'] if isinstance(helper, str)]
        except (OSError, ValueError, KeyError, TypeError):
            continue
        held = {helper: (code_identity.sha256_of_file(methods_root / helper)
                         if (methods_root / helper).is_file() else None) for helper in helpers}
        found.append((identity, tuple(held.items())))
    return found


def hold_back_shared_helper_mixes(candidates: list, target_files: list, release_identities, passed_over: list) -> list:
    """Take out of the install every method that would change another method of the target behind its back.

    A method brings its helper files with it. If a helper it brings differs from the target's (or is missing
    there), every method of the target that lists that helper changes too. That is right only when those methods
    are installed in the same run (they are then DEV's approved versions). Otherwise the method bringing the file
    is held back and named, and the question is asked again without it, until nothing more changes.

    candidates: the MethodSteps that differ.  target_files: what files_of_target_methods gives.
    release_identities: the methods whose software the release holds.  passed_over: (identity, why) is added for
    each held back. Returns the steps that remain.
    """
    remaining = list(candidates)
    while True:
        brought = {path: sha for step in remaining for path, sha in step.variant.fingerprint_lines}
        installing = {step.identity for step in remaining}
        mixed = [(identity, sorted(path for path, sha in lines if brought.get(path, sha) != sha))
                 for identity, lines in target_files if identity not in installing]
        mixed = [(identity, changed) for identity, changed in mixed if changed]
        if not mixed:
            return remaining
        identity, changed = mixed[0]
        why_not = ('the release brings no software for it' if identity not in release_identities
                   else 'it is itself held back')
        for step in [step for step in remaining
                     if set(changed) & {path for path, _ in step.variant.fingerprint_lines}]:
            remaining.remove(step)
            passed_over.append((
                step.identity,
                f'it brings a changed helper file ({", ".join(changed)}) that {identity} in the target also uses, '
                f'and that method is not installed with it ({why_not}). A release in which DEV approved every method '
                f'that uses the file installs them together'))


def plan_install(source: Path, target: Path, statuses: dict) -> Plan:
    """Work out what an install of a release into a tree would do. Reads both; changes nothing.

    source: the release's tree/ folder.  target: the tree's folder (empty for a fresh tree).
    statuses: RELEASE.json's methods, {identity: {'status': 'active' or 'retired', ...}}.  Returns the Plan.
    """
    source, target, plan = Path(source), Path(target), Plan()
    plan_infrastructure(plan, source, target)
    ours, _ = find_variants(source / METHODS_FOLDER) if (source / METHODS_FOLDER).is_dir() else ([], [])
    theirs, theirs_refused = (find_variants(target / METHODS_FOLDER) if (target / METHODS_FOLDER).is_dir()
                              else ([], []))
    there = {variant.identity: variant for variant in theirs}
    there_but_refused = dict(theirs_refused)
    candidates = []
    for variant in ours:
        if variant.identity in there and there[variant.identity].fingerprint == variant.fingerprint:
            continue
        missing = variant.identity not in there and variant.identity not in there_but_refused
        if missing and statuses.get(variant.identity, {}).get('status') == 'retired':
            plan.passed_over.append((variant.identity, 'it is retired in the release, and a retired method is not '
                                                       'added to a tree that lacks it'))
        else:
            candidates.append(MethodStep(variant.identity, ADD if missing else REPLACE, variant))
    held = {variant.identity for variant in ours}
    plan.steps = hold_back_shared_helper_mixes(candidates, files_of_target_methods(target, theirs, theirs_refused),
                                               held, plan.passed_over)
    plan.passed_over.sort()
    plan.left_alone = sorted((set(there) | set(there_but_refused)) - held)
    return plan


def describe(plan: Plan, statuses: dict) -> list:
    """The plan as lines for the owner, for example '  replace: E_002/RECUR_MEAN_ALL_V1 (its results ...)'."""
    lines = []
    if plan.infrastructure or plan.infrastructure_gone:
        lines.append(f'  infrastructure: {len(plan.infrastructure)} files added or replaced, '
                     f'{len(plan.infrastructure_gone)} removed. '
                     + ('The engine differs: the tree\'s job makes everything again, in both games.'
                        if plan.engine_differs else 'The engine is the same (only the updater, the reporting part, '
                                                    'infrastructure\\shared, infrastructure\\backup or the root files '
                                                    'differ): no forecast or score is made again on its account.'))
    for step in plan.steps:
        lines.append(f'  {step.kind}: {step.identity}'
                     + (' (its results in this tree are made again)' if step.kind == REPLACE else ''))
    lines += [f'  NOT INSTALLED: {identity}: {why}.' for identity, why in plan.passed_over]
    lines += [f'  left alone: {identity} (' + ('the release names it but brings no software for it'
                                               if identity in statuses else 'the release does not name it') + ')'
              for identity in plan.left_alone]
    if not plan.software:
        lines.append('  software: nothing to install; the tree already holds every approved part the release brings.')
    return lines + list(plan.database.lines) + list(plan.database.box)


def apply_plan(source: Path, target: Path, plan: Plan) -> None:
    """Carry the plan out in the target: remove what the release no longer has, copy the engine, the updater, the
    reporting part and the two folders of infrastructure, then each method (clearing what its declaration no longer
    lists; the three small files stay), the DB folder's named files, and the root files last. Raises OSError if a file
    cannot be removed or copied."""
    root = set(layout.ROOT_FILES)
    for relative in plan.infrastructure_gone:
        (target / relative).unlink()
    for relative in [path for path in plan.infrastructure if path not in root]:
        copy_file(source, target, relative)
    for step in plan.steps:
        folder = target / METHODS_FOLDER / step.identity
        listed = {DECLARATION_NAME, *step.variant.declaration['files']}
        for item in (sorted(folder.iterdir()) if folder.is_dir() else ()):
            if item.is_dir() and item.name != '__pycache__':
                shutil.rmtree(item)
            elif item.is_file() and item.name not in listed and item.name not in method_flags.PASSED_OVER_NAMES:
                item.unlink()
        for relative in differing(source, target, method_paths(step.variant)):
            copy_file(source, target, relative)
    db_delivery.apply_plan(plan.database, target)
    for relative in [path for path in plan.infrastructure if path in root]:
        copy_file(source, target, relative)
