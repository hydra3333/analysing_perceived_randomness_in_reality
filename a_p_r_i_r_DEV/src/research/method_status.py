"""Retire and reinstate a method in one tree: the planning, the change and the words, shared by the two commands
and by the installer.

What this file is for
    A method is retired in a tree by the small file I_AM_RETIRED beside its software, which names, for each game,
    the draw from which it makes no forecast (method_flags.py). This file decides what retiring or reinstating
    one method, or every method of a family, would change in this tree, makes that change, and says it in plain
    words. Planning comes first and writes nothing: a family is planned whole, and if any member would be refused
    the whole command is refused before anything is changed. The two commands (Retire_Method.bat and
    Reinstate_Method.bat, through research_command.py) take the tree's lock and make one backup before the first
    real change; the installer calls plan_retire, plan_reinstate and apply_changes itself, under the lock and
    after the backup it already has, so that it never takes a second lock or makes a second backup.

Which part of the design it carries out
    exchange/Claude_Integrated_Design_S5_Retire_And_Reinstate_v0_4_20261211.md (RAT-163), section 1 and section 2:
    a valid boundary is never moved; a game still without a draw is given the draw after the last one it holds,
    or none yet if it holds no results (the research job gives it one later), and the command refuses rather
    than guess a draw for a game whose results cannot be read; a retirement is written even when no game has
    results yet; a garbled file is settled from the draws known now; a file that cannot be reached stops the
    command; reinstating removes the file, asks nothing of the results, and leaves the method's start file as it
    is. Requirements REQ-13, REQ-14 and REQ-15 of the baseline v1.2; the owner's decision in entry 913 (a status
    that already agrees is left untouched, its own reason kept).

    Not yet here (later parts of the build): the check that a method is listed in a QA's or a PROD's installed
    record (S1); until then a method is "installed" when its folder is a valid variant folder of this tree.

Which of the project's own modules it uses
    infrastructure.backup.backup      backup_with_words, BackupFailed: the one backup before the first real change
    infrastructure.shared.tree_lock   tree_lock, LaunchRefused: the tree's lock, held by each command
    research.method_flags             the retirement file: its name, how it is read and written
    research.reader                   results_on_file and results_paths: the last draw this tree holds of each game
    research.variant_folders          find_variants: the methods this tree holds

What uses it
    research_command.py (the commands retire and reinstate), the installer (later), and the tests.
"""
from __future__ import annotations

import os
import re
import stat
from dataclasses import dataclass, field
from pathlib import Path

from infrastructure.backup import backup as backups
from infrastructure.shared.tree_lock import LaunchRefused, tree_lock
from research import method_flags
from research.reader import ResultsRefused, results_on_file, results_paths
from research.variant_folders import find_variants

# The two games, in the order their draws are written into a retirement file (as the research job writes them).
GAMES = ('POWERBALL', 'OZLOTTO')
# Where a tree keeps its methods, from the tree's folder.
METHODS_FOLDER = Path('src') / 'methods'
# A method as typed: family/variant, for example E_002/RECUR_MEAN_ALL_V1; or a whole family, for example E_002.
METHOD_PATTERN = re.compile(r'E_\d{3}/[A-Z0-9_]{3,96}\Z')
FAMILY_PATTERN = re.compile(r'E_\d{3}\Z')
# The key of a game's draw in a retirement file, and of the reason (method_flags.py writes the same keys).
DRAW_KEY = 'retired_from_{game_id}'
REASON_KEY = 'reason'
# What a change does to a method's retirement file.
WRITE, REMOVE = 'write', 'remove'
# The exit codes of the two commands: done, or nothing to do; a change could not be made part-way (what was and
# was not changed is named); refused, nothing changed.
EXIT_DONE, EXIT_PART_WAY, EXIT_REFUSED = 0, 1, 2
# The word that asks a command to say what it would do and write nothing.
SHOW = '--show'
# How each command is typed, for its refusal when no method is named.
EXAMPLE_RETIRE = 'Retire_Method.bat E_002/RECUR_MEAN_ALL_V1 superseded by V2'
EXAMPLE_REINSTATE = 'Reinstate_Method.bat E_002/RECUR_MEAN_ALL_V1'
# The words every command of this file ends with: the change is this tree's alone.
THIS_TREE_ONLY = 'This tree only: the next release from DEV may change it.'


class StatusRefused(ValueError):
    """Retiring or reinstating cannot be done as asked; nothing was changed. The message says what, where and why,
    and what to do."""


class StatusChangeFailed(OSError):
    """A planned change could not be made part-way; the message names what was and was not changed."""


@dataclass
class Change:
    """One method's change, as planned: what will be written into its retirement file, or that the file will be
    removed.

    identity: 'family/variant'.  folder: the method's folder.  action: WRITE or REMOVE.
    pairs: for WRITE, the file's whole content in order, for example {'retired_from_POWERBALL': '1601',
    'reason': 'superseded by V2'}; for REMOVE, {}.  said: what the change means, in plain words, for the plan.
    """
    identity: str
    folder: Path
    action: str
    pairs: dict = field(default_factory=dict)
    said: str = ''


@dataclass
class Plan:
    """What a retire or a reinstate would do in a tree, worked out before anything is changed.

    changes: the Changes to make, in the order the methods were found.  unchanged: for each method that needs
    nothing, why, for example ['E_002/RECUR_MEAN_ALL_V1: already retired; its file is kept as it is.'].
    """
    changes: list = field(default_factory=list)
    unchanged: list = field(default_factory=list)


def methods_named(tree_root: Path, named: str) -> list:
    """The methods a command names, as this tree holds them.

    tree_root: the tree's folder.  named: 'family/variant' or 'family'.
    Returns [(identity, folder), ...] in (family, variant) order, for example
    [('E_002/RECUR_MEAN_ALL_V1', Path('.../src/methods/E_002/RECUR_MEAN_ALL_V1'))].
    Refuses (StatusRefused): a name that is neither form; a method or family this tree does not hold; a named
    method, or any member of a named family, whose folder is there but fails its checks (the whole family is
    refused, as S5 section 1 says); a methods folder that cannot be read.
    """
    if not (METHOD_PATTERN.match(named) or FAMILY_PATTERN.match(named)):
        raise StatusRefused(f'"{named}" is not a method or a family. Give a method as family/variant, for example '
                            f'E_002/RECUR_MEAN_ALL_V1, or a whole family, for example E_002. Nothing was changed.')
    methods_root = Path(tree_root) / METHODS_FOLDER
    try:
        variants, refused = find_variants(methods_root)
    except OSError as fault:
        raise StatusRefused(f'{methods_root} cannot be read ({type(fault).__name__}: {fault}). Put the drive or its '
                            f'permissions right, then run the command again. Nothing was changed.') from None
    broken = [(identity, why) for identity, why in refused
              if identity == named or identity.split('/')[0] == named]
    if broken:
        raise StatusRefused(f'{named}: ' + '; '.join(f'{identity} fails its checks ({why})' for identity, why in broken)
                            + '. A family is changed whole or not at all. Put the method right or remove it, then '
                              'run the command again. Nothing was changed.')
    found = [(variant.identity, Path(tree_root) / METHODS_FOLDER / variant.family / variant.variant)
             for variant in variants if variant.identity == named or variant.family == named]
    if not found:
        raise StatusRefused(f'this tree holds no method {named} (a method is refused unless it is installed here). '
                            f'Nothing was changed.')
    return found


def bytes_if_there(path: Path) -> bytes | None:
    """A file's bytes, or None if there is no such file.

    Only a file that is not there at all counts as absent. Refuses (StatusRefused) a path that is there but is
    not an ordinary file (a folder, a link), or that cannot be reached (the disk, permissions): nothing may be
    decided about it, so nothing is changed. (Python's own exists and is_file are not used for this: from
    Python 3.14 they answer False, as if there were no file, when a file cannot be reached.)
    """
    try:
        mode = os.lstat(path).st_mode
    except FileNotFoundError:
        return None
    except OSError as fault:
        raise StatusRefused(f'{path} cannot be reached ({type(fault).__name__}: {fault}). Put the drive or its '
                            f'permissions right, then run the command again. Nothing was changed.') from None
    if not stat.S_ISREG(mode):
        raise StatusRefused(f'{path} is there but is not an ordinary file. Remove what is there, or put the file '
                            f'right, then run the command again. Nothing was changed.')
    try:
        return path.read_bytes()
    except OSError as fault:
        raise StatusRefused(f'{path} is there but cannot be read ({type(fault).__name__}: {fault}). Put the drive or '
                            f'its permissions right, then run the command again. Nothing was changed.') from None


def read_retirement(folder: Path) -> tuple:
    """A method's retirement file, as it stands.

    folder: the method's folder.
    Returns (state, pairs): ('none', {}) if there is no file; ('valid', {key: value}) for a file whose every
    game draw is a whole number, for example ('valid', {'retired_from_POWERBALL': '1601', 'reason': 'old'});
    ('garbled', {}) for a file that is read but is not a valid retirement file (its boundaries cannot be known).
    Refuses (StatusRefused) a file that is there but cannot be reached (the disk, permissions), or a path that
    is not an ordinary file: that is neither a missing file nor a garbled one, and nothing may be decided about it.
    """
    path = folder / method_flags.RETIRED_NAME
    raw = bytes_if_there(path)
    if raw is None:
        return 'none', {}
    try:
        pairs = method_flags.flag_of_bytes(raw, str(path))
    except method_flags.FlagFault:
        return 'garbled', {}
    draws_valid = all(value.isdigit() for key, value in pairs.items() if key.startswith('retired_from_'))
    return ('valid', pairs) if draws_valid else ('garbled', {})


def next_draw(tree_root: Path, game_id: str) -> int | None:
    """The draw a retirement starts from in one game: the one after the last this tree holds.

    Returns that draw, for example 1602; or None if the tree holds no results of the game at all (neither the
    results file nor its ledger): the research job gives the game its draw when it first has accepted results.
    Refuses (StatusRefused) a game whose results are there but cannot be read as an accepted pair, or cannot be
    reached: a draw is never guessed.
    """
    try:
        return results_on_file(tree_root, game_id).last_draw + 1
    except ResultsRefused as refusal:
        if not any(is_there(path) for path in results_paths(tree_root, game_id)):
            return None
        raise StatusRefused(f'{game_id}: the results this tree holds cannot be read as an accepted pair, so the draw '
                            f'a retirement would start from cannot be known, and is never guessed ({refusal}). '
                            f'Nothing was changed. Put the results right first (Run_Research.bat repairs a lost '
                            f'results file or ledger).') from None


def is_there(path: Path) -> bool:
    """Whether anything is at a path. Only a path that is not there at all is False; one that cannot be reached
    is refused (StatusRefused), never taken as absent."""
    try:
        os.lstat(path)
    except FileNotFoundError:
        return False
    except OSError as fault:
        raise StatusRefused(f'{path} cannot be reached ({type(fault).__name__}: {fault}). Put the drive or its '
                            f'permissions right, then run the command again. Nothing was changed.') from None
    return True


def plan_retire(tree_root: Path, named: str, reason: str = '') -> Plan:
    """Work out what retiring a method or a family would change in this tree. Writes nothing.

    tree_root: the tree's folder.  named: 'family/variant' or 'family'.  reason: the owner's words for a new
    retirement ('' for none; a valid file's own reason, or its having none, is kept exactly, never replaced).
    Returns the Plan, for example Plan(changes=[Change('E_002/X_V1', ..., WRITE, {'retired_from_POWERBALL':
    '1602', 'retired_from_OZLOTTO': '1715', 'reason': 'superseded'}, ...)], unchanged=[]).
    Refuses (StatusRefused) before anything is changed: a bad name or reason; a method not held; a retirement
    file that cannot be reached; a game whose results cannot be read when that game needs a draw.
    """
    reason = ' '.join(reason.split())
    if reason and not reason.isprintable():
        raise StatusRefused('the reason must be one line of plain printable text. Nothing was changed.')
    plan, draws_now = Plan(), {}
    for identity, folder in methods_named(tree_root, named):
        state, pairs = read_retirement(folder)
        kept = {game_id: pairs[DRAW_KEY.format(game_id=game_id)] for game_id in GAMES
                if state == 'valid' and DRAW_KEY.format(game_id=game_id) in pairs}
        added = {}
        for game_id in GAMES:
            if game_id in kept:
                continue                                    # a valid boundary is never moved
            if game_id not in draws_now:
                draws_now[game_id] = next_draw(tree_root, game_id)
            if draws_now[game_id] is not None:
                added[game_id] = str(draws_now[game_id])
        if state == 'valid' and not added:
            plan.unchanged.append(f'{identity}: already retired; its file is kept as it is.')
            continue
        content = {DRAW_KEY.format(game_id=game_id): (kept.get(game_id) or added[game_id])
                   for game_id in GAMES if game_id in kept or game_id in added}
        if state == 'valid':
            if REASON_KEY in pairs:                         # a valid file's own reason is kept exactly, even empty;
                content[REASON_KEY] = pairs[REASON_KEY]     # a valid file without one stays without one
        elif reason:
            content[REASON_KEY] = reason
        plan.changes.append(Change(identity, folder, WRITE, content, retirement_words(identity, state, kept, added)))
    return plan


def retirement_words(identity: str, state: str, kept: dict, added: dict) -> str:
    """What a planned retirement means, in one line.

    For example 'E_002/X_V1: retired from POWERBALL draw 1602; OZLOTTO has no results yet: its draw is given
    by the research job when it first has them.'"""
    games = [f'{game_id} draw {kept[game_id]} (kept)' for game_id in GAMES if game_id in kept]
    games += [f'{game_id} draw {added[game_id]}' for game_id in GAMES if game_id in added]
    waiting = [game_id for game_id in GAMES if game_id not in kept and game_id not in added]
    lead = {'none': 'retired', 'garbled': 'its unreadable retirement file is settled: retired',
            'valid': 'its retirement is completed: retired'}[state]
    text = f'{identity}: {lead} from ' + (', '.join(games) if games else 'the next draw of each game')
    if waiting:
        text += (f'; {" and ".join(waiting)} {"has" if len(waiting) == 1 else "have"} no results yet: '
                 f'the draw is given by the research job when it first has them')
    return text + '.'


def plan_reinstate(tree_root: Path, named: str) -> Plan:
    """Work out what reinstating a method or a family would change in this tree. Writes nothing.

    tree_root: the tree's folder.  named: 'family/variant' or 'family'.
    Returns the Plan, for example Plan(changes=[Change('E_002/X_V1', ..., REMOVE, {}, ...)], unchanged=[]).
    Asks nothing of the results: removing a retirement needs no draw.
    Refuses (StatusRefused) before anything is changed: a bad name; a method not held; a retirement file that
    cannot be reached.
    """
    plan = Plan()
    for identity, folder in methods_named(tree_root, named):
        state, _ = read_retirement(folder)
        if state == 'none':
            plan.unchanged.append(f'{identity}: not retired; nothing to do.')
            continue
        plan.changes.append(Change(identity, folder, REMOVE, {},
                                   f'{identity}: reinstated'
                                   + (' (its unreadable retirement file is removed)' if state == 'garbled' else '')
                                   + '; its start draw is kept, so it counts as if it had never been retired.'))
    return plan


def apply_changes(changes) -> list:
    """Make the planned changes, in order. The caller holds the tree's lock and has made its backup.

    changes: Changes from plan_retire or plan_reinstate.
    Returns the identities changed, for example ['E_002/X_V1', 'E_002/Y_V1'].
    Raises StatusChangeFailed if a file cannot be written or removed part-way: it names the methods already
    changed and those not; nothing is undone (the command is run again).
    """
    done = []
    for change in changes:
        path = change.folder / method_flags.RETIRED_NAME
        try:
            if change.action == WRITE:
                method_flags.write_flag(path, change.pairs, method_flags.RETIRED_FIRST_LINE)
            else:
                path.unlink(missing_ok=True)
        except OSError as fault:
            left = [later.identity for later in changes[len(done):]]
            raise StatusChangeFailed(
                f'{path} could not be {"written" if change.action == WRITE else "removed"} ({type(fault).__name__}: '
                f'{fault}). Changed: {", ".join(done) or "none"}. Not changed: {", ".join(left)}. Put the cause '
                f'right and run the same command again: what is already done is found done.') from None
        done.append(change.identity)
    return done


def closing_words(retiring: bool, role: str) -> list:
    """What each command says at its end, after the changes, in plain words.

    retiring: True for retire, False for reinstate.  role: the tree's role.
    Returns the lines, for example ['This tree only: the next release from DEV may change it.', ...]."""
    lines = [THIS_TREE_ONLY]
    if retiring:
        lines.append('The next research job drops what each retired method held from its retirement draw on; the '
                     'reports follow. Run_Research.bat does it now, or the next scheduled run.')
    else:
        lines.append('The next research job forecasts and scores the draws each reinstated method missed (labelled '
                     'as made after their results) and counts it again in both OV-1 series; the reports follow. '
                     'Run_Research.bat does it now, or the next scheduled run.')
    if role == 'DEV':
        lines.append('In DEV, commit the change, so that the next release carries it.')
    return lines


def main(arguments, settings, retiring: bool, moment, say=print, backup=backups.make_backup,
         under_lock: str | None = None) -> int:
    """Retire_Method.bat or Reinstate_Method.bat, in the tree whose settings are given.

    arguments: what the owner typed after the launcher, for example ['E_002/RECUR_MEAN_ALL_V1', 'superseded',
    'by', 'V2'] or ['E_002', '--show']; for retire, the words after the name are the reason.
    settings: the tree's settings (enter_tree has checked the tree).  retiring: True for retire.
    moment: the present time on the PC's clock.  say: prints one line.  backup: a test passes its own.
    under_lock: None to take the tree's lock, or the key of the lock its launcher holds.
    Returns EXIT_DONE, EXIT_PART_WAY or EXIT_REFUSED (see above), having said why.
    """
    word = 'RETIRE' if retiring else 'REINSTATE'
    show = SHOW in arguments
    words = [argument for argument in arguments if argument != SHOW]
    say(f'{word} - START - {moment.strftime("%Y-%m-%d %H:%M")} - the {settings.role} tree at {settings.tree_root}')
    if not words:
        example = (EXAMPLE_RETIRE if retiring else EXAMPLE_REINSTATE)
        say(f'REFUSED: name a method (family/variant) or a family, for example {example}; add {SHOW} to see what '
            f'would be done. Nothing was changed.')
        return EXIT_REFUSED
    if not retiring and len(words) > 1:
        say(f'REFUSED: Reinstate_Method.bat takes one method or family (and {SHOW}); found {" ".join(words)}. '
            f'Nothing was changed.')
        return EXIT_REFUSED
    try:
        with tree_lock(settings.tree_root, word.lower(), moment.strftime('%Y-%m-%d %H:%M'), held_key=under_lock):
            plan = (plan_retire(settings.tree_root, words[0], ' '.join(words[1:])) if retiring
                    else plan_reinstate(settings.tree_root, words[0]))
            for change in plan.changes:
                say(f'  {change.said}')
            for line in plan.unchanged:
                say(f'  {line}')
            if show:
                say(f'{word} - END - {SHOW}: nothing was written.')
                return EXIT_DONE
            if not plan.changes:
                say(f'{word} - END - nothing to do; nothing was changed.')
                return EXIT_DONE
            backups.backup_with_words(settings, f'before {word.lower()}', moment, say, backup,
                                      made='  Backup made first: ')
            apply_changes(plan.changes)
    except (StatusRefused, LaunchRefused, backups.BackupFailed) as refusal:
        say(f'REFUSED: {refusal}')
        return EXIT_REFUSED
    except StatusChangeFailed as failure:
        say(f'{word} - END - NOT FINISHED: {failure}')
        return EXIT_PART_WAY
    for line in closing_words(retiring, settings.role):
        say(line)
    say(f'{word} - END - done: {len(plan.changes)} method{"" if len(plan.changes) == 1 else "s"} changed.')
    return EXIT_DONE
