r"""DEV's own commands that touch only DEV: "make installable" and "who uses".

What this file is for
    DEV is where methods and the engine are written and installed from. Two small commands help with that:
      Make_Installable.bat <family>/<variant> ... | ALL | INFRA | DB
          writes the flag I_AM_INSTALLABLE beside each named method (ALL: every method), holding the method's
          fingerprint; INFRA writes the same kind of flag once, in src, holding the engine's fingerprint, the
          updater's, the reporting part's, the root files', that of infrastructure\shared and infrastructure\backup
          together, and the installer's (S7 section 1; RAT-202). A flag says "this version may be installed". It is
          out of date as soon as a file it vouches for changes; Make_Release.bat then refuses (the infrastructure) or
          leaves the method out, until the flag is made again.
          DB writes the flag of the project's database software (R-052), in DB\system: one fingerprint over the
          files the project's list names. It is an approval of its own: it never touches INFRA's, nor INFRA's it.
          It also shows what the owner's own list would send now, which no approval touches.
      Who_Uses.bat <helper file>
          lists every method that uses a helper file, so that the owner sees what a change to it would touch.
          It changes nothing, and so it is the one command that takes no lock.

Which part of the scheme it carries out
    exchange/Claude_The_Simple_Scheme_v0_2_20261126.md sections 4 and 6; for DB,
    doc/Predictive_Randomness_R052_Delivery_And_Working_Design_v0_8.md (RAT-193) section 6.2.

Which of the project's own modules it uses
    db_lists (beside this file)       the two lists of the DB folder
    infrastructure.shared.parts       the two folders of infrastructure every tree is given
    infrastructure.shared.tree_lock   the tree's lock, held while methods are read and flags are written
    installer.db_delivery             the fingerprint of the project's DB files
    installer.layout                  what the infrastructure's flag vouches for (the release's parts and the
                                      installer)
    research.method_flags             the flag files
    research.variant_folders          find_variants: the methods, their declarations and fingerprints

What uses it
    infrastructure/deploy/dev_command.py (the program behind Make_Installable.bat and Who_Uses.bat), and the tests.
"""
from __future__ import annotations

from pathlib import Path

import db_lists
import tree_parts                                   # noqa: F401  (puts DEV's root on the import path, for installer)
from infrastructure.shared import parts
from infrastructure.shared.tree_lock import tree_lock
from installer import db_delivery, layout
from research import method_flags
from research.variant_folders import find_variants
from research.windows_text import say_line

# Where a tree keeps its methods, from the tree root; and the three words that stand for "every method", "the
# infrastructure" and "the project's database software" on Make_Installable's command line. ALL is every method and
# nothing else.
METHODS_FOLDER = 'src/methods'
ALL_METHODS, INFRASTRUCTURE, DATABASE = 'ALL', 'INFRA', 'DB'
# The exit codes: done; something named could not be flagged (or was not found).
EXIT_DONE, EXIT_NOT_ALL = 0, 1


def infrastructure_fingerprints(tree_root: Path) -> dict:
    """What the infrastructure's flag vouches for, computed from the files now: the engine's fingerprint, the
    updater's, the reporting part's, the root files', that of infrastructure\\shared and infrastructure\\backup
    together, and the installer's, for example {'fingerprint': 'ab12...', 'updater_fingerprint': 'cd34...',
    'reporting_fingerprint': '9a8b...', 'launcher_fingerprint': 'ef56...', 'folders_fingerprint': '4d2e...',
    'installer_fingerprint': '7c1d...'} (installer/layout.py, which the release's own check uses too). Only the first
    is the engine's: a change to any other makes no forecast or score again (a change to the reporting part makes the
    reports again)."""
    return layout.approval_fingerprints(tree_root, layout.installer_fingerprint_of_dev(tree_root))


def approve_infrastructure(tree_root: Path, made: str, say) -> bool:
    """Make_Installable.bat INFRA: approve the infrastructure as it stands, by the flag in src that holds a fingerprint
    of each of its parts.
    made: when, as text.  say: prints one line.
    Returns True if the flag is as it should be; False, no flag written, if one of the two folders every tree is given
    has no file (a release without it would bring a tree that cannot start), or if a file or a folder of it cannot be
    read (what cannot be read is not approved)."""
    try:
        missing = parts.missing_folders(tree_root)
        fingerprints = infrastructure_fingerprints(tree_root)
    except OSError as fault:
        say(f'NOT FLAGGED: the infrastructure: {type(fault).__name__}: {fault}. Put it right, then run this again.')
        return False
    if missing:
        say(f'NOT FLAGGED: the infrastructure: there is no file in {" or in ".join(missing)}, which every tree must be '
            f'given. Take DEV\'s software from Git again.')
        return False
    written = method_flags.write_installable(tree_root / 'src', fingerprints, made)
    say(f'{"flagged" if written else "already flagged, unchanged"}: the infrastructure (engine '
        f'{fingerprints["fingerprint"][:12]}..., updater {fingerprints["updater_fingerprint"][:12]}..., '
        f'reporting {fingerprints["reporting_fingerprint"][:12]}..., root files '
        f'{fingerprints["launcher_fingerprint"][:12]}..., shared and backup '
        f'{fingerprints["folders_fingerprint"][:12]}..., installer {fingerprints["installer_fingerprint"][:12]}...)')
    return True


def approve_database(tree_root: Path, made: str, say) -> bool:
    """Make_Installable.bat DB: approve the project's DB files as they stand, by a flag that holds one fingerprint over
    every file the project's list names (the list itself among them, the flag left out). Then say, for the owner's
    information, what his own list would send now: that approves nothing of his and fixes nothing.
    made: when, as text.  say: prints one line.
    Returns True if the flag is as it should be; False, no flag written, if the project's list is at fault."""
    project, owner = db_lists.read_both(tree_root)
    for fault in project.faults:
        say(f'NOT FLAGGED: the database software: {fault}')
    for warning in project.warnings:
        say(f'  WARNING: {warning}')
    if project.sound:
        fingerprint = db_delivery.fingerprint_of(db_lists.digests_of(tree_root, project))
        flag = tree_root / layout.DB_FOLDER / layout.DB_FLAG
        written = method_flags.write_installable(flag.parent, {'fingerprint': fingerprint}, made)
        files = [path for path in project.files if path != layout.DB_FLAG]
        say(f'{"flagged" if written else "already flagged, unchanged"}: the database software ({len(files)} files, '
            f'fingerprint {fingerprint[:12]}...)')
    his = (f'would send now: {", ".join(owner.files) or "none"}.' if owner.sound else
           f'is at fault, and Make_Release.bat refuses until it is put right: {" ".join(owner.faults)}')
    say(f'  For information, nothing of it approved: the owner\'s own list {his}')
    for warning in owner.warnings:
        say(f'  WARNING: {warning}')
    return project.sound


def make_installable(settings, names, moment, say=say_line) -> int:
    """Find the methods and write the I_AM_INSTALLABLE flags that were asked for, all under the tree's lock.

    settings: DEV's settings.  names: what the owner typed: method identities ('E_002/RECUR_MEAN_ALL_V1'), and/or
    ALL (every method), and/or INFRA (the infrastructure), and/or DB (the project's database software).
    moment: the present time on the PC's clock.
    say: prints one line.
    Says one line for each flag: written, or already as it should be. A named method that does not exist, and a
    method folder that fails its checks, is said and not flagged; the others are still flagged.
    Returns EXIT_DONE, or EXIT_NOT_ALL if anything named could not be flagged or nothing was named.
    """
    tree_root, made = settings.tree_root, moment.strftime('%Y-%m-%d %H:%M')
    if not names:
        say('Nothing was named. Give method identities (family/variant), or ALL for every method, or INFRA for the '
            'infrastructure, or DB for the database software; for example: Make_Installable.bat ALL INFRA')
        return EXIT_NOT_ALL
    not_all = False
    # The methods are found and fingerprinted under the lock too, so that what is flagged is what was read while
    # no other command of this tree could be at work.
    with tree_lock(tree_root, 'make installable', made):
        variants, refused = find_variants(tree_root / METHODS_FOLDER)
        by_identity = {variant.identity: variant for variant in variants}
        wanted_methods = sorted(by_identity) if ALL_METHODS in names else [
            name for name in names if name not in (ALL_METHODS, INFRASTRUCTURE, DATABASE)]
        for identity in wanted_methods:
            if identity not in by_identity:
                why = dict(refused).get(identity, 'there is no such method in this tree (give it as family/variant)')
                say(f'NOT FLAGGED: {identity}: {why}')
                not_all = True
                continue
            variant = by_identity[identity]
            written = method_flags.write_installable(variant.folder, {'fingerprint': variant.fingerprint}, made)
            say(f'{"flagged" if written else "already flagged, unchanged"}: {identity} (fingerprint '
                f'{variant.fingerprint[:12]}...)')
        if ALL_METHODS in names:
            for name, why in refused:
                say(f'NOT FLAGGED: {name}: the method folder fails its checks: {why}')
                not_all = True
        if INFRASTRUCTURE in names and not approve_infrastructure(tree_root, made, say):
            not_all = True
        if DATABASE in names and not approve_database(tree_root, made, say):
            not_all = True
    say('Done, but not everything named was flagged: see NOT FLAGGED above.' if not_all else 'Done.')
    return EXIT_NOT_ALL if not_all else EXIT_DONE


def who_uses(settings, helper: str, say=say_line) -> int:
    """List every method that uses a helper file. It only reads and prints, so it is the one command that takes
    no lock: it changes nothing, and it may be run while another command of the tree is at work.

    settings: DEV's settings.  helper: the file, as a declaration lists it ('_shared/recurrence_gaps_v1.py',
    'E_002/core_v1.py') or by its name alone ('core_v1.py'), in either spelling of the slashes.
    A method uses a file if its declaration lists it among its helpers or its own files. Method folders that
    fail their checks are named, because their declarations could not be read.
    Returns EXIT_DONE if at least one method uses it, EXIT_NOT_ALL if none does.
    """
    wanted = helper.replace('\\', '/').strip('/')
    variants, refused = find_variants(settings.tree_root / METHODS_FOLDER)
    users = {}
    for variant in variants:
        listed = list(variant.declaration['helpers']) + [f'{variant.identity}/{name}'
                                                         for name in variant.declaration['files']]
        matching = sorted(path for path in listed if path == wanted or path.endswith('/' + wanted))
        if matching:
            users[variant.identity] = matching
    for identity, matching in sorted(users.items()):
        say(f'{identity}    uses {", ".join(matching)}')
    for name, why in refused:
        say(f'NOT READ: {name}: the method folder fails its checks ({why})')
    different = sorted({path for matching in users.values() for path in matching})
    say(f'{len(users)} of {len(variants)} methods use "{wanted}"'
        + (f', which matches {len(different)} different files: {", ".join(different)}' if len(different) > 1 else '')
        + '. A change to a helper changes the fingerprint of every method that uses it: each is rebuilt.')
    return EXIT_DONE if users else EXIT_NOT_ALL
