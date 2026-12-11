"""The plan of an install: what differs between DEV's approved software and a destination's.

What this file is for
    plan_install works out what differs between DEV's flagged software and a destination's (the plan): the
    infrastructure if it is flagged and differs; every flagged method that differs or is missing. A flag
    (I_AM_INSTALLABLE) that is missing or older than its files installs nothing: the part is named and left alone.
    A helper file several methods share is brought only if every method of the destination that uses it is
    installed with it; otherwise the methods that need the changed file are named and not installed, so that no
    method ever ends up as a mix of files that was never flagged. A method the destination has and DEV does not is
    left alone. None of the three small files beside a method is copied. describe says the plan; apply_plan carries
    it out.

    The commands that used it (Create_Tree.bat and Install.bat) were removed with the settings form of the
    integrated design (S6 v0.3 section 1: a tree's settings no longer name the other trees). The planner is kept
    for the release and its receiver (S7, build stage B2), which move it into the installer folder.

Which of the project's own modules it uses
    tree_parts                 files, copying, the paths of the infrastructure and of a method
    dev_tools                  infrastructure_fingerprints: what the infrastructure's flag vouches for
    research.variant_folders   find_variants: methods, their declarations and fingerprints
    research.method_flags      the flags' state; the names of the three small files
    research.code_identity     the engine's and the updater's files and fingerprints

What uses it
    The tests; the receiver (S7).
"""
from __future__ import annotations

import json
import shutil
from dataclasses import dataclass, field
from pathlib import Path

from dev_tools import infrastructure_fingerprints
from research import code_identity, method_flags
from research.variant_folders import DECLARATION_NAME, find_variants
from research.windows_text import text_of
from tree_parts import METHODS_FOLDER, copy_file, differing, infrastructure_paths, method_paths

# The roles a tree made by Create_Tree, or installed into, can have. (DEV is where they are made from.)
OTHER_ROLES = ('QA', 'PROD')
# What a method step does in the destination.
ADD, REPLACE = 'add', 'replace'


@dataclass(frozen=True)
class MethodStep:
    """One method the install adds or replaces.  identity: 'E_002/RECUR_MEAN_ALL_V1'.  kind: ADD or REPLACE.
    variant: DEV's Variant of it (its files and fingerprint)."""
    identity: str
    kind: str
    variant: object


@dataclass
class Plan:
    """What an install would do, worked out from the two trees as they are.

    infrastructure: infrastructure files to copy (paths from the tree root).  infrastructure_gone: files of the
    destination's infrastructure that DEV no longer has, to remove.  engine_differs: the engine's fingerprint
    changes, so the destination's job makes everything again.  infrastructure_note: None, or why an
    infrastructure that differs is left alone.  steps: the methods added or replaced.
    passed_over: (identity, why) for each method that differs or is missing but is not installed.
    left_alone: methods the destination has and DEV does not.
    """
    infrastructure: list = field(default_factory=list)
    infrastructure_gone: list = field(default_factory=list)
    engine_differs: bool = False
    infrastructure_note: str | None = None
    steps: list = field(default_factory=list)
    passed_over: list = field(default_factory=list)
    left_alone: list = field(default_factory=list)

    @property
    def anything(self) -> bool:
        """True if the install would change the destination at all."""
        return bool(self.infrastructure or self.infrastructure_gone or self.steps)


def flag_state(variant) -> str:
    """How a method's I_AM_INSTALLABLE flag in DEV stands against its files now (research/method_flags.py)."""
    return method_flags.installable_state(variant.folder, {'fingerprint': variant.fingerprint})


def plan_infrastructure(plan: Plan, dev: Path, target: Path) -> None:
    """Fill in the plan's infrastructure part: what differs, and whether DEV's flag lets it be installed."""
    wanted = infrastructure_paths(dev)
    to_copy = differing(dev, target, wanted)
    gone = sorted(set(code_identity.infrastructure_files(target) + code_identity.updater_files(target)
                      + code_identity.reporting_files(target)) - set(wanted))
    if not to_copy and not gone:
        return
    state = method_flags.installable_state(dev / 'src', infrastructure_fingerprints(dev))
    if state != method_flags.FLAGGED:
        plan.infrastructure_note = (f'the infrastructure differs ({len(to_copy) + len(gone)} files), and in DEV it is '
                                    f'{state}; Make_Installable.bat INFRA makes the flag')
        return
    plan.infrastructure, plan.infrastructure_gone = to_copy, gone
    plan.engine_differs = (code_identity.infrastructure_fingerprint(dev)
                           != code_identity.infrastructure_fingerprint(target))


def files_of_destination_methods(target: Path, theirs, theirs_refused) -> list:
    """For every method folder of the destination, the files it uses with what the destination holds of each:
    [(identity, ((path from src/methods, sha256 or None if the file is missing), ...)), ...].

    A valid method gives the files its fingerprint covers. A folder that fails its checks there gives the
    helpers its declaration lists, if the declaration can be read: such a method must be looked at too, because
    bringing a helper it lacks would let it run again as a mix nobody flagged. One whose declaration cannot be
    read gives nothing; nothing brought can make it run.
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


def hold_back_shared_helper_mixes(candidates: list, destination_files: list, dev_identities,
                                  passed_over: list) -> list:
    """Take out of the install every method that would change another method of the destination behind its back.

    A method brings its helper files with it. If a helper it brings differs from the destination's (or is
    missing there), every method of the destination that lists that helper changes too. That is right only when
    those methods are installed in the same run (they are then DEV's flagged versions). Otherwise the method
    bringing the file is held back and named, and the question is asked again without it, until nothing more
    changes.

    candidates: the MethodSteps that are flagged and differ.
    destination_files: what files_of_destination_methods gives for the destination.
    dev_identities: the identities of DEV's methods.  passed_over: (identity, why) is added for each held back.
    Returns the steps that remain.
    """
    remaining = list(candidates)
    while True:
        brought = {path: sha for step in remaining for path, sha in step.variant.fingerprint_lines}
        installing = {step.identity for step in remaining}
        mixed = [(identity, sorted(path for path, sha in lines if brought.get(path, sha) != sha))
                 for identity, lines in destination_files if identity not in installing]
        mixed = [(identity, changed) for identity, changed in mixed if changed]
        if not mixed:
            return remaining
        identity, changed = mixed[0]
        why_not = ('DEV has no such method' if identity not in dev_identities
                   else 'it is not flagged as it now stands in DEV, or is itself held back')
        bringing = [step for step in remaining
                    if set(changed) & {path for path, _ in step.variant.fingerprint_lines}]
        for step in bringing:
            remaining.remove(step)
            passed_over.append((
                step.identity,
                f'it brings a changed helper file ({", ".join(changed)}) that {identity} in the destination also '
                f'uses, and that method is not installed with it ({why_not}). Flag every method that uses the '
                f'file (Make_Installable.bat ALL), then install again'))


def plan_install(dev: Path, target: Path) -> Plan:
    """Work out what an install from DEV into another tree would do. Reads both trees; changes nothing.

    dev, target: the two trees' folders.  Returns the Plan.
    """
    dev, target, plan = Path(dev), Path(target), Plan()
    plan_infrastructure(plan, dev, target)
    ours, ours_refused = find_variants(dev / METHODS_FOLDER)
    theirs, theirs_refused = (find_variants(target / METHODS_FOLDER) if (target / METHODS_FOLDER).is_dir()
                              else ((), []))
    there = {variant.identity: variant for variant in theirs}
    there_but_refused = dict(theirs_refused)
    plan.passed_over += [(name, f'its folder in DEV fails its checks: {why}') for name, why in ours_refused]
    candidates = []
    for variant in ours:
        if variant.identity in there and there[variant.identity].fingerprint == variant.fingerprint:
            continue
        missing = variant.identity not in there and variant.identity not in there_but_refused
        state = flag_state(variant)
        if state != method_flags.FLAGGED:
            plan.passed_over.append((variant.identity, f'in DEV it is {state}; Make_Installable.bat makes the flag'))
        elif missing and (variant.folder / method_flags.RETIRED_NAME).exists():
            plan.passed_over.append((variant.identity, 'it is retired in DEV, and a retired method is not added to '
                                                       'a tree that lacks it'))
        else:
            candidates.append(MethodStep(variant.identity, ADD if missing else REPLACE, variant))
    known = {variant.identity for variant in ours} | {name for name, _ in ours_refused}
    plan.steps = hold_back_shared_helper_mixes(
        candidates, files_of_destination_methods(target, theirs, theirs_refused), known, plan.passed_over)
    plan.passed_over.sort()
    plan.left_alone = sorted((set(there) | set(there_but_refused)) - known)
    return plan


def describe(plan: Plan, role: str) -> list:
    """The plan as lines for the owner, for example '  replace: E_002/RECUR_MEAN_ALL_V1 (...)'."""
    lines = []
    if plan.infrastructure or plan.infrastructure_gone:
        lines.append(f'  infrastructure: {len(plan.infrastructure)} files added or replaced, '
                     f'{len(plan.infrastructure_gone)} removed. '
                     + (f'The engine differs, so the {role} tree\'s job makes everything again, in both games.'
                        if plan.engine_differs else 'The engine\'s fingerprint is the same (only the updater, the '
                                                    'reporting part or the root files differ): no forecast or score '
                                                    'is made again on its account.'))
    if plan.infrastructure_note:
        lines.append(f'  NOT INSTALLED: {plan.infrastructure_note}.')
    for step in plan.steps:
        lines.append(f'  {step.kind}: {step.identity}'
                     + (f' (its results in the {role} tree are made again)' if step.kind == REPLACE else ''))
    lines += [f'  NOT INSTALLED: {identity}: {why}.' for identity, why in plan.passed_over]
    lines += [f'  left alone: {identity} (the {role} tree has it; DEV does not)' for identity in plan.left_alone]
    if not plan.anything:
        lines.append(f'  Nothing to install: the {role} tree already has every part that is flagged in DEV.')
    return lines


def apply_plan(dev: Path, target: Path, plan: Plan) -> None:
    """Carry the plan out in the destination: remove, copy, and for each method clear what its declaration no
    longer lists (the three small files stay). Raises OSError if a file cannot be removed or copied."""
    for relative in plan.infrastructure_gone:
        (target / relative).unlink()
    for relative in plan.infrastructure:
        copy_file(dev, target, relative)
    for step in plan.steps:
        folder = target / METHODS_FOLDER / step.identity
        listed = {DECLARATION_NAME, *step.variant.declaration['files']}
        for item in (sorted(folder.iterdir()) if folder.is_dir() else ()):
            if item.is_dir() and item.name != '__pycache__':
                shutil.rmtree(item)
            elif item.is_file() and item.name not in listed and item.name not in method_flags.PASSED_OVER_NAMES:
                item.unlink()
        for relative in differing(dev, target, method_paths(step.variant)):
            copy_file(dev, target, relative)
