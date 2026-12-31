r"""The receiver: the common contract of installs and copies, and installing a release.

What this file is for
    Every install and every copy into a tree goes through the same steps (the integrated design, S7 section 3):
      1 check, changing nothing: the source, the target (an empty folder whose name ends in its role, a fresh
        folder left paused on purpose, or an established tree of that role; anything else, or a locked target,
        is refused) and the scope;
      2 show the plan (--show ends here and writes nothing);
      3 lock the target, check again, and back up an established tree before a meaningful change;
      4 the environment: if the target's Python or packages differ from the arriving software's list, or there is
        no .venv, or a fresh folder has no settings file, put in only the five environment files (and, in a fresh
        folder, the two example settings files), end "not finished" with exact instructions, and release the lock;
      5 act within the scope only, keeping the target's settings, report settings, logs and .venv; launchers last;
      6 verify the result and write the installed record;
      7 then an established tree's own research job without fetching, under the lock by its key; a fresh tree with
        no history gets none. Once the job has been started the receiving is complete, whatever its result.
    A failure after a change keeps the lock and names the backup. Nothing is retried; no process is ever ended.

    This file holds those steps and the install of a release (S7 section 4); installer/copying.py the copies.
    It runs from the unpacked release, with the release's own copy of the project's code, never inside the tree it
    changes, IN TWO STAGES (RAT-167; the owner's decision of entry 934): stage 1 on the PC's own Python, with the
    standard library alone (install_stage_one: the target, --older, the environment asked its versions, and, if it is
    not ready, the preliminary plan and the pause: steps 3 and 4 alone); otherwise the hand-over to stage 2 on the
    target's own .venv Python (install: every step again, from step 1; it refuses, and never pauses, if it finds the
    environment not ready). The modules that need numpy (research.reader, research.method_status) are imported only
    by what stage 2 runs.

Which part of the design it carries out
    exchange/Claude_Integrated_Design_S7_Release_Receiver_Checklists_v0_7_r4_20261212.md sections 3 and 4; S1 section
    4 (the installed record, written only here); S5 (statuses changed by its code, under this lock, after this
    backup); S6 (the backup code, the settings, the list read as data); S8 section 1 (the exit codes 2, 6 and 7).

Which of the project's own modules it uses
    infrastructure.backup.backup             make_backup: the backup before a change; files_to_back_up: what it will
                                             hold
    infrastructure.shared.installed_record   the record's form, its fingerprints, reading and writing it
    infrastructure.shared.package_list       the list, read as data, and how an environment differs from it
    infrastructure.shared.parts              the two folders of infrastructure a tree is given
    infrastructure.shared.settings           the target's settings
    infrastructure.shared.tree_lock          the target's lock, in the same form as every command's; the check that a
                                             folder is a real one of its tree
    research.code_identity                   walk_whole: a walk that stops at a link, and at a folder it cannot list
    installer.db_delivery                    what a release brings into the DB folder, its plan and the DB folder's own
                                             record
    installer.layout                         the environment files, the example settings files, the root files
    installer.planner                        the plan of the software, and carrying it out
    installer.release_check                  the checked release; its words about what was not checked
    research.method_status                   plan_retire, plan_reinstate, apply_changes, next_draw: statuses by S5's
                                             code
    research.reader                          each game's last draw on file

What uses it
    installer/start_programs.py (Install_Release), installer/copying.py, and the tests.
"""
from __future__ import annotations

import json
import os
import subprocess
from dataclasses import dataclass
from pathlib import Path

from infrastructure.backup import backup as backups
from infrastructure.backup.backup_exclude import LIST_NAME as EXCLUDE_LIST_NAME
from infrastructure.shared import installed_record, package_list, parts
from infrastructure.shared.settings import ROLES, SETTINGS_FILE_NAME, SettingsRefused, read_settings
from infrastructure.shared.tree_lock import (EXIT_LOCK_KEPT, LOCK_NAME, RECORDS_FOLDER, LaunchRefused,
                                             check_real_folder, tree_lock)
from installer import db_delivery, layout, planner
from installer.release_check import RETIRED, Release
from research.code_identity import walk_whole
from research.method_flags import RETIRED_NAME
from research.windows_text import say_line

# The receiver's exit codes (S8 section 1): done (a fresh tree, no job due); refused, nothing changed; not finished,
# paused for the environment; failed after a change, the lock kept. Once a job is started, its own code is given
# (0 clean, 1 not clean, 3 workers failed, 4 stopped by the owner, 5 the lock kept); a job refused at its start is 1.
EXIT_DONE, EXIT_REFUSED, EXIT_PAUSED, EXIT_FAILED = 0, 2, 6, 7
JOB_NOT_CLEAN, JOB_REFUSED = 1, 2
# The games, in the order they are shown.
GAMES = ('POWERBALL', 'OZLOTTO')
# The kinds of target (S7 section 3 step 1).
EMPTY, PAUSED, ESTABLISHED = 'an empty folder', 'a fresh folder paused for its environment', 'an established tree'
# The roles an install or a copy may be made into (DEV takes its software from Git).
RECEIVING_ROLES = ('QA', 'PROD')
# The folders of a tree whose files an install or a copy of software replaces, each after the folder it lies in: they,
# and every folder in them, must be real folders of that tree. Not DB, whose files are placed and removed one by one,
# by name, never through a link (installer/db_delivery.py, what_lies_at).
REPLACED_FOLDERS = ('src', parts.HOME, *parts.GIVEN_FOLDERS)
# The Python environment's folder and its program, on Windows and (for the tests) elsewhere.
ENVIRONMENT_FOLDER = '.venv'
VENV_PYTHON = ('Scripts', 'python.exe') if os.name == 'nt' else ('bin', 'python')
# The code asked of a target's Python for its version and its packages (S7 section 3 step 4: none of the tree's own
# code is run for it).
ASK_ENVIRONMENT = ('import json, platform\nfrom importlib import metadata\n'
                   'print(json.dumps({"python": platform.python_version(), "packages": {d.metadata["Name"]: d.version '
                   'for d in metadata.distributions() if d.metadata["Name"]}}))')
# How long one step of waiting for the tree's job lasts; between steps Python notices a Ctrl+C.
WAIT_STEP_SECONDS = 1.0


class Refused(Exception):
    """The receiver stops before it has changed anything. The message says why and what to do (exit 2)."""


class Failed(Exception):
    """The receiver failed after it began to change things. The message says what state the tree is in; the lock
    is kept (exit 7)."""


@dataclass
class Target:
    """The tree (or folder) an install or a copy is made into, as found before anything is changed.

    folder: its folder.  role: 'QA', 'PROD' or 'DEV', from its name.  kind: EMPTY, PAUSED or ESTABLISHED.
    settings: its TreeSettings if it has a settings file that can be read, else None.
    record: its installed record if it has one that can be read, else None.
    """
    folder: Path
    role: str
    kind: str
    settings: object = None
    record: dict | None = None

    @property
    def fresh(self) -> bool:
        """True for an empty folder or a fresh folder paused for its environment."""
        return self.kind in (EMPTY, PAUSED)


# The folder the tree's dependency script writes its record of what it installed into, as it fills the .venv
# (transitory_data\dependency_snapshots): part of a paused folder too (find_target).
DEPENDENCY_RECORD_FOLDER = 'transitory_data'


def venv_python(tree: Path) -> Path:
    """A tree's own Python program, for example <tree>/.venv/Scripts/python.exe."""
    return Path(tree, ENVIRONMENT_FOLDER, *VENV_PYTHON)


def ask_environment(python: Path) -> tuple:
    """Ask a tree's own Python its version and the versions of its installed packages, running none of the tree's
    code. Returns (version, {canonical name: version}), for example ('3.15.2', {'numpy': '2.5.5', ...}). Raises
    OSError or ValueError if it cannot be asked or does not answer as expected. (It waits for the answer without a
    time limit: Python's own subprocess.run would end the process it asked on a time-out or a Ctrl+C, and no
    program of this project ends another process.)"""
    child = subprocess.Popen([str(python), '-I', '-B', '-c', ASK_ENVIRONMENT], stdout=subprocess.PIPE,
                             stderr=subprocess.PIPE, text=True)
    answer, _ = child.communicate()
    if child.returncode != 0:
        raise ValueError(f'{python} ended with exit code {child.returncode}')
    found = json.loads(answer)
    return found['python'], {package_list.canonical(name): version for name, version in found['packages'].items()}


def role_of_folder(folder: Path) -> str | None:
    """The role a folder's name ends with, for example 'PROD' for G:\\a_p_r_i_r_PROD; None if it ends with none."""
    return next((role for role in ROLES if Path(folder).name.endswith(role)), None)


def find_target(folder: Path, holding_lock: bool = False) -> Target:
    """Step 1 for the target: what the folder is. Refuses (Refused): a folder that does not exist; a name that ends
    with no role, or with DEV; a held lock (unless the receiver itself holds it: holding_lock, for the check made
    again under it); anything that is neither empty, nor paused, nor an established tree of its role (its settings
    must be readable and name that role). An empty records folder (left by an earlier pause's lock) is no content. A
    paused folder holds only what the pause put in, the settings, the backup list and .venv the owner then made, and
    the record the dependency script writes as it fills the .venv (DEPENDENCY_RECORD_FOLDER; entry 1074)."""
    folder = Path(os.path.realpath(folder))
    role = role_of_folder(folder)
    if not folder.is_dir():
        raise Refused(f'{folder} is not a folder. For a fresh tree make an empty folder whose name ends in QA or '
                      f'PROD, then run this again. Nothing was changed.')
    if role not in RECEIVING_ROLES:
        raise Refused(f'{folder}: its name ends with ' + (f'{role}: DEV takes its software from Git, never from a '
                                                          f'release or a backup' if role else 'no role (QA or PROD)')
                      + '. Nothing was changed.')
    if (folder / RECORDS_FOLDER / LOCK_NAME).exists() and not holding_lock:
        raise Refused(f'{folder}: a process of this tree is running: {folder / RECORDS_FOLDER / LOCK_NAME} exists. '
                      f'Wait for it to finish; if you are sure nothing of this tree is running, delete that one file '
                      f'by hand (the manual, section 8) and run this again. Nothing was changed.')
    names = {entry.name for entry in folder.iterdir()}
    records = folder / RECORDS_FOLDER
    if records.is_dir() and {entry.name for entry in records.iterdir()} <= ({LOCK_NAME} if holding_lock else set()):
        names.discard(RECORDS_FOLDER)
    pause = (set(layout.ENVIRONMENT_FILES) | set(layout.EXAMPLE_SETTINGS)
             | {SETTINGS_FILE_NAME, EXCLUDE_LIST_NAME, ENVIRONMENT_FOLDER, DEPENDENCY_RECORD_FOLDER})
    if not names:
        return Target(folder, role, EMPTY)
    if names <= pause and set(layout.ENVIRONMENT_FILES) <= names:
        return Target(folder, role, PAUSED, settings=settings_if_any(folder))     # a wrong file is refused there
    if (folder / SETTINGS_FILE_NAME).is_file() and (folder / 'src').is_dir():
        try:
            settings = read_settings(folder)
        except SettingsRefused as fault:
            raise Refused(f'{fault} Nothing was changed.') from None
        try:
            record = installed_record.read_record(folder)
        except installed_record.SoftwareDiffers:
            record = None
        return Target(folder, role, ESTABLISHED, settings=settings, record=record)
    raise Refused(f'{folder} is neither an empty folder, nor a fresh folder paused for its environment, nor an '
                  f'established {role} tree (it holds {", ".join(sorted(names)[:6])}...). Nothing was changed. Choose '
                  f'an empty folder whose name ends in its role, or the tree itself.')


def check_replaced_folders(folder: Path) -> None:
    """Refuse (Refused) unless each folder of a tree whose files an install or a copy of software replaces
    (REPLACED_FOLDERS), and every folder in them however deep, is a real folder inside that tree, or does not exist yet:
    through a link or a junction, files of another place would be written over or deleted. Made before anything is read
    through them, so that no later listing, of a part or of a method, has to ask it again. Changes nothing, and looks
    at nothing else in the tree."""
    try:
        for relative in REPLACED_FOLDERS:
            check_real_folder(folder, relative)
        for relative in ('src', *parts.GIVEN_FOLDERS):
            for _ in walk_whole(folder / relative):         # it raises at a link, and at a folder it cannot list
                pass
    except LaunchRefused as fault:
        raise Refused(str(fault)) from None
    except OSError as fault:
        raise Refused(f'{fault}. Nothing was changed.') from None


def settings_if_any(folder: Path):
    """A paused folder's settings if its file is there, else None (step 4 then pauses again). Refuses (Refused) a
    file that is there but wrong (its role not the folder's, a bad value), naming what to correct."""
    try:
        return read_settings(folder) if (folder / SETTINGS_FILE_NAME).is_file() else None
    except SettingsRefused as fault:
        raise Refused(f'{fault} Correct it, then run the same command again. Nothing was changed.') from None


def last_draws(tree: Path) -> dict:
    """Each game's last draw a tree (or a staged backup) holds, in words: {'POWERBALL': '1593', 'OZLOTTO': 'no
    results yet'}; a pair that is there but cannot be read as accepted is 'cannot be read as an accepted pair'."""
    from research.reader import ResultsRefused, results_on_file, results_paths
    found = {}
    for game_id in GAMES:
        try:
            found[game_id] = str(results_on_file(tree, game_id).last_draw)
        except ResultsRefused:
            there = any(path.exists() for path in results_paths(tree, game_id))
            found[game_id] = 'cannot be read as an accepted pair' if there else 'no results yet'
    return found


def has_history(tree: Path) -> bool:
    """True if a tree holds any game's results file or ledger (so its job is due after a receiving). Stage 2."""
    from research.reader import results_paths
    return any(path.exists() for game_id in GAMES for path in results_paths(tree, game_id))


def environment_reasons(target: Target, list_file: Path, ask=ask_environment) -> list:
    """Step 4's question: why the target's environment cannot take the arriving software, in words; [] if it can:
    no settings file, no .venv, a .venv that cannot be asked, or a package the list requires not installed. No
    Python or package version is compared (RAT-170).

    list_file: the arriving software's dependency script, whose list is read as data.  ask: asks a Python its
    versions (a test passes its own). Refuses (Refused) an arriving list that cannot be read."""
    try:
        wanted = package_list.read_list(list_file)
    except package_list.ListUnreadable as fault:
        raise Refused(f'the arriving software\'s list cannot be read ({fault}). Nothing was changed.') from None
    reasons = []
    if not (target.folder / SETTINGS_FILE_NAME).is_file():
        reasons.append(f'there is no settings file ({SETTINGS_FILE_NAME})')
    python = venv_python(target.folder)
    if not python.is_file():
        reasons.append(f'there is no .venv (or no {python.relative_to(target.folder)} in it)')
        return reasons
    try:
        _, packages = ask(python)
    except (OSError, ValueError, KeyError, subprocess.SubprocessError) as fault:
        return reasons + [f'its .venv\'s Python could not be asked its versions ({type(fault).__name__})']
    return reasons + [f'the .venv lacks a package the list requires: {line}'
                      for line in package_list.differences(wanted, packages)]


def environment_instructions(target: Target, command: str = 'Install_Release.bat') -> list:
    """The exact instructions given at the environment's pause (S7 section 3 step 4). command: the start program
    to run again."""
    folder = target.folder
    lines = ['NOT FINISHED: paused for the environment. Do this, then run the same command again:',
             '  1. Keep this tree\'s Scheduled Tasks off, and see that no job of it is running.',
             '  2. Install Python on this PC if it is not there.']
    if not (folder / SETTINGS_FILE_NAME).is_file():
        lines.append(f'  3. Write {folder / SETTINGS_FILE_NAME} from {layout.EXAMPLE_SETTINGS[0]} beside it: role = '
                     f'{target.role}, backup_root, pc (this PC), workers and spread for this PC (the manual, '
                     f'section 5).')
    lines += [f'  4. Delete any old {folder / ENVIRONMENT_FOLDER} (nothing in it is kept).',
              f'  5. In {folder}: create_venv.bat, then install_upgrade_dependencies_into_venv.bat (the scripts just '
              f'put in; no program makes, fills or deletes a .venv by itself).',
              f'  6. Run the same {command} command again.']
    return lines


def put_in_environment(target: Target, source_tree: Path) -> list:
    """Put in only the arriving software's five environment files (and, in a fresh folder, the example settings files
    it holds: an older backup has two, not three), then check that they are in place. Returns the names put in. Raises
    OSError if one cannot be written, or Failed if one is not in place afterwards."""
    names = list(layout.ENVIRONMENT_FILES) + [name for name in layout.EXAMPLE_SETTINGS
                                              if target.fresh and (Path(source_tree) / name).is_file()]
    for name in names:
        planner.copy_file(source_tree, target.folder, name)
    wrong = planner.differing(source_tree, target.folder, names)
    if wrong:
        raise Failed(f'the environment files {", ".join(wrong)} are not in place after they were written')
    return names


def wait_without_ending(child, say) -> int:
    """Wait until a started job has ended by itself, however long that takes, and return its exit code.

    No program of this project ends another process (Python's own subprocess.run would kill it on Ctrl+C). So this
    waits in short steps and, when Ctrl+C is pressed here, says that the job is still working and goes on waiting.
    child: the started process.  say: prints a line.
    """
    pressed = told = 0
    while True:
        try:
            if pressed > told:
                told = pressed
                say(f'Ctrl+C was pressed. The receiver ends no process: the tree\'s job (process {child.pid}) is still '
                    f'working and the lock is kept while it works. Waiting for it to end by itself...')
            return child.wait(timeout=WAIT_STEP_SECONDS)
        except subprocess.TimeoutExpired:
            continue
        except KeyboardInterrupt:
            pressed += 1


def backup_first(target: Target, why: str, moment, backup, say) -> Path:
    """The backup of an established tree before a change, never a silent wait (the owner, decision log entry 1466).

    target: the tree.  why, moment: as infrastructure.backup.backup.make_backup takes them, for example 'before
    install'.  backup: that function (the tests give others).  say: prints one line. It is the backup BEFORE A CHANGE:
    the owner's list leaves out of it only databases and reports (infrastructure/backup/backup_exclude.py).
    Returns the path. Raises BackupFailed, as the backup does."""
    return backups.backup_with_words(target.settings, why, moment, say, backup, before_change=True,
                                     note='Nothing is changed until it is whole.')


def run_tree_job(target: Target, key: str, say) -> int:
    """Run the tree's own research job, with its own Python and its own software, the results updater left out,
    under the lock the receiver holds (borrowed by its key). What the job prints appears as it runs. Returns the
    job's exit code."""
    command = [str(venv_python(target.folder)), '-I', '-B', '-u', str(target.folder / 'src' / 'research_command.py'),
               'research', '--no-update', '--under-lock', key]
    say('Now the tree\'s own research job (results updater left out: --no-update), under the lock held. At its end it '
        'makes a backup of its own, which takes about as long as the one above, and shows nothing until that is made:')
    return wait_without_ending(subprocess.Popen(command, cwd=target.folder), say)


def job_result(code: int, operation: str, say) -> int:
    """Say that the receiving is complete and what the job's result was; return the receiver's exit code (S7 section
    3 step 7): the job's own, a job refused at its start given as 1."""
    say(f'{operation.upper()} COMPLETED. The tree\'s job then ended with exit code {code}: '
        + {0: 'clean.', 1: 'not clean (see its warnings above).', 2: 'it refused at its start (see its words above).',
           3: 'its workers failed.', 4: 'stopped by the owner.',
           EXIT_LOCK_KEPT: 'the lock is kept (its workers were not proved to have ended).'}.get(code, 'unexpected.'))
    if code not in (0, 3, 4, EXIT_LOCK_KEPT, JOB_NOT_CLEAN):
        say('Nothing is retried. Run_Research.bat --no-update runs the job again when you choose.')
        return JOB_NOT_CLEAN
    if code:
        say('Nothing is retried: the work the job left owed is ordinary owed work, not a half-install. '
            'Run_Research.bat (with --no-update if no fetch is wanted) when you choose.')
    return code


def failed_after_change(lock, target: Target, fault: BaseException, backup_path, say) -> int:
    """A failure, or Ctrl+C, after the receiver began to change a tree (REQ-20; S8): the lock is kept, the backup
    made before the change named, nothing retried. Returns EXIT_FAILED."""
    lock.keep()
    lock.__exit__()
    say(f'FAILED after a change: {type(fault).__name__}: {fault}. THE TREE\'S LOCK IS KEPT '
        f'({target.folder / RECORDS_FOLDER / LOCK_NAME}). '
        + (f'The backup made before the change: {backup_path}. ' if backup_path else '')
        + 'Nothing is retried. Choose: run the same command again (the lock first deleted by hand, nothing of the '
          'tree running: the manual, section 8), restore the backup, or start afresh.')
    return EXIT_FAILED


def job_after_change(target: Target, lock, operation: str, backup_path, run_job, say) -> int:
    """Step 7: the tree's own job, under the lock held, then the lock released (or kept if the job kept it). A job
    that cannot even be started is a failure after a change (B2-C02): the lock kept, nothing retried. Returns the
    receiver's exit code."""
    try:
        code = run_job(target, lock.key, say)
    except Exception as fault:              # the job was never started: nothing to wait for or to end
        return failed_after_change(lock, target, Failed(f'the {operation} itself is complete, but the tree\'s own job '
                                                        f'could not be started ({type(fault).__name__}: {fault})'),
                                   backup_path, say)
    if code == EXIT_LOCK_KEPT:
        lock.keep()
    lock.__exit__()
    return job_result(code, operation, say)


def statuses_planned(release: Release, target: Path, will_hold: set) -> tuple:
    """Which methods the install must retire or reinstate so that they agree with the release (S5; entry 913): the
    release's retired method not retired here is retired from this tree's next draw, with the release's reason;
    the release's active method retired here is reinstated; the same in both, untouched (a reason is never
    changed alone). Returns (to_retire: [(identity, reason)], to_reinstate: [identity]). Stage 2."""
    from research import method_status
    to_retire, to_reinstate = [], []
    for identity in sorted(will_hold & set(release.methods)):
        entry, retired_here = release.methods[identity], (target / planner.METHODS_FOLDER / identity / RETIRED_NAME)
        state, _ = method_status.read_retirement(retired_here.parent)
        if entry['status'] == RETIRED and state != 'valid':
            to_retire.append((identity, entry['reason']))
        elif entry['status'] != RETIRED and state != 'none':
            to_reinstate.append(identity)
    return to_retire, to_reinstate


def apply_statuses(target: Path, to_retire: list, to_reinstate: list) -> list:
    """Make the statuses agree, by S5's code, under the lock the receiver holds and after its backup. Returns what
    was said of each change. Raises method_status.StatusRefused or StatusChangeFailed. Stage 2."""
    from research import method_status
    said = []
    for identity, reason in to_retire:
        plan = method_status.plan_retire(target, identity, reason)
        method_status.apply_changes(plan.changes)
        said += [change.said for change in plan.changes] + plan.unchanged
    for identity in to_reinstate:
        plan = method_status.plan_reinstate(target, identity)
        method_status.apply_changes(plan.changes)
        said += [change.said for change in plan.changes] + plan.unchanged
    return said


def check_older(record: dict | None, arriving: str, older: bool, what: str) -> list:
    """An older release than the one the target last applied is refused unless the owner adds --older; where the
    order cannot be told, both are shown and --older is asked for (S7 section 4). Returns lines to show.
    Refuses (Refused)."""
    if not record or not isinstance(record.get('release'), dict):
        return []
    held = record['release'].get('name', '')
    if held == arriving:
        return [f'  the {what} the tree last applied is this one: only what is left is done.']
    held_time, arriving_time = layout.time_in_name(held), layout.time_in_name(arriving)
    if held_time and arriving_time and arriving_time > held_time:
        return [f'  the tree last applied {held}; this {what} is later.']
    if older:
        return [f'  the tree last applied {held}; {arriving} is older or of unknown order: accepted with --older.']
    raise Refused(f'the tree last applied {held}, and {arriving} is ' + (
        'older' if held_time and arriving_time else 'of an order that cannot be told from the names')
        + '. Nothing was changed. If you mean it, run the same command again with --older.')


def authorised_methods(target: Target, release: Release, plan: planner.Plan) -> dict:
    """Every method the tree will be authorised to hold after the install, {identity: fingerprint}: those the plan
    installs (the release's fingerprint), and those held back or left alone whose fingerprint now is the
    release's or the one the tree's record lists. Refuses (Refused), before anything is changed, a held or extra
    method whose approval cannot be established (S7 section 4): nothing is deleted; the remedies are named."""
    now = installed_record.methods_now(target.folder)
    replaced, listed = set(plan.replaced()), (target.record or {}).get('methods', {})
    authorised, unknown = {}, []
    for step in plan.steps:
        authorised[step.identity] = step.variant.fingerprint
    for identity, fingerprint in sorted(now.items()):
        if identity in replaced:
            continue
        if fingerprint and fingerprint in (release.methods.get(identity, {}).get('fingerprint'), listed.get(identity)):
            authorised[identity] = fingerprint
        else:
            unknown.append(identity + (' (it fails its checks)' if fingerprint is None else ''))
    if unknown:
        raise Refused(f'the tree holds methods whose approval cannot be established (neither this release nor the '
                      f'tree\'s installed record vouches for them): {", ".join(unknown)}. Nothing was changed and '
                      f'nothing is deleted. Remedies: a release that brings DEV\'s approved software for them, a '
                      f'restore of this tree\'s own backup, or a fresh tree.')
    return authorised


def last_applied(record: dict | None) -> str:
    """The name of the release an installed record says was last applied, or '' if it names none."""
    release = (record or {}).get('release')
    return release.get('name', '') if isinstance(release, dict) and isinstance(release.get('name'), str) else ''


def plan_text(release: Release, target: Target, plan: planner.Plan, statuses: tuple, older_lines: list) -> list:
    """Step 2: the plan of an install, as lines for the owner (worked out again under the lock and compared)."""
    to_retire, to_reinstate = statuses
    lines = list(older_lines) + ['THE PLAN:', f'  source: the release {release.name} (made on {release.pc} at '
                                              f'{release.time})']
    lines.append(f'  target: {target.folder}: {target.kind}' + (
        f'; it last applied {last_applied(target.record) or "?"}' if target.record else ''))
    if not target.fresh:
        lines.append('  last draws in the target: ' + ', '.join(f'{game} {draw}' for game, draw in last_draws(
            target.folder).items()))
    lines += planner.describe(plan, release.methods)
    lines += [f'  status: {identity} is retired from this tree\'s next draw (the release\'s reason: {reason or "none"})'
              for identity, reason in to_retire]
    lines += [f'  status: {identity} is reinstated (it is not retired in the release)' for identity in to_reinstate]
    if target.fresh:
        lines.append('  then: no job (a fresh tree): your first ordinary Run_Research.bat fetches each game\'s whole '
                     'history.')
    else:
        lines.append('  then: the tree\'s own research job, without fetching. Calculated again: ' + (
            'everything, in both games (the engine differs).' if plan.engine_differs else
            f'the results of the {len(plan.steps)} method(s) added or replaced.' if plan.steps else
            'nothing, unless the job finds owed work.'))
    return lines


def preliminary_plan(source: str, target: Target, reasons: list, say) -> None:
    """Stage 1's plan where the environment is not ready (S7 section 3): what the pause will put in, and why."""
    say('THE PRELIMINARY PLAN (the environment is not ready):')
    say(f'  source: {source}')
    say(f'  target: {target.folder}: {target.kind}')
    say('  environment: the operation pauses after putting in only the five environment files'
        + (' and the two example settings files' if target.fresh else '') + ', because ' + '; '.join(reasons))
    say('  The full plan cannot be shown until the environment is ready: rebuild it as the instructions will say, '
        'then run the same command again.')


def pause_for_environment(source_tree: Path, target: Target, reasons: list, operation: str, command: str, moment,
                          say, backup=backups.make_backup) -> int:
    """Stage 1's pause (S7 section 3 steps 3 and 4): lock the target, check it again, back up an established tree,
    put in only the five environment files (and, in a fresh folder, the two example settings files), give the exact
    instructions, release the lock and stop. Never waits at a question. Returns EXIT_PAUSED, EXIT_REFUSED (nothing
    changed) or EXIT_FAILED (the lock kept)."""
    when = moment.strftime('%Y-%m-%d %H:%M')
    try:
        lock = tree_lock(target.folder, operation, when)
        lock.__enter__()
    except LaunchRefused as fault:
        say(f'REFUSED: {fault}')
        return EXIT_REFUSED
    backup_path, changed = None, False
    try:
        if find_target(target.folder, holding_lock=True) != target:
            raise Refused('the target changed while the plan was shown (checked again under the lock). Nothing was '
                          'changed; run the same command again.')
        if target.kind == ESTABLISHED:
            try:
                backup_path = backup_first(target, f'before {operation.split(" of ")[0]}', moment, backup, say)
            except backups.BackupFailed as fault:
                raise Refused(f'{fault}. Nothing was changed: a tree is changed only after its backup.') from None
        changed = True
        say(f'Put in: {", ".join(put_in_environment(target, source_tree))}.')
        for line in environment_instructions(target, command):
            say(line)
    except Refused as fault:
        lock.__exit__()
        say(f'REFUSED: {fault}')
        return EXIT_REFUSED
    except BaseException as fault:          # a failure, or Ctrl+C, after a change: the lock stays (REQ-20)
        if not changed:
            lock.__exit__()
            say(f'REFUSED: {type(fault).__name__}: {fault}. Nothing was changed.')
            return EXIT_REFUSED
        return failed_after_change(lock, target, fault, backup_path, say)
    lock.__exit__()
    return EXIT_PAUSED


def install_stage_one(release: Release, folder: Path, show: bool, older: bool, moment, say=say_line,
                      ask=ask_environment, backup=backups.make_backup, hand_over=None) -> int:
    """Install_Release.bat <target>, stage 1, on the PC's own Python with the standard library alone (S7 section 3;
    RAT-167): the target, --older, and the target's environment asked its versions. If it is not ready: the
    preliminary plan (--show ends there, writing nothing) and the pause. If it is ready: hand_over(target), which
    starts stage 2 on the target's own .venv Python and returns its exit code (a test passes its own)."""
    say(f'INSTALL - START - {moment.strftime("%Y-%m-%d %H:%M")} - the release {release.name} into {folder} '
        f'(stage 1, this PC\'s own Python)')
    try:
        target = find_target(folder)
        older_lines = check_older(target.record, release.name, older, 'release')
        reasons = environment_reasons(target, release.tree / package_list.LIST_FILE_NAME, ask)
    except (Refused, OSError) as fault:
        say(f'REFUSED: {fault}' + ('' if isinstance(fault, Refused) else ' Nothing was changed.'))
        return EXIT_REFUSED
    for line in older_lines:
        say(line)
    if not reasons:
        say(f'The target\'s environment is ready: stage 2 runs on its own Python ({venv_python(target.folder)}).')
        return hand_over(target)
    preliminary_plan(f'the release {release.name} (made on {release.pc} at {release.time})', target, reasons, say)
    if show:
        say('Shown only (--show): nothing was written.')
        return EXIT_DONE
    return pause_for_environment(release.tree, target, reasons, f'install of {release.name}',
                                 'Install_Release.bat', moment, say, backup)


def database_plan(delivery: db_delivery.Delivery, target: Target) -> db_delivery.DatabasePlan:
    """The plan of a delivery into the target's DB folder. Refuses (Refused), before anything is changed, where a folder
    lies in a file's way or a file in a folder's: neither is ever removed for the other."""
    plan = db_delivery.plan_delivery(delivery, target.folder)
    if plan.problems:
        raise Refused(f'the DB files cannot be put in place: {"; ".join(plan.problems)}. Nothing was changed. Move or '
                      f'rename what is there, then run the same command again.')
    return plan


@dataclass
class InstallPlan:
    """What stage 2 worked out for an install (steps 1 and 2), before anything is changed."""
    target: Target
    plan: planner.Plan
    statuses: tuple
    authorised: dict
    record: dict
    lines: list


def work_out_install(release: Release, folder: Path, older: bool, ask, holding_lock: bool = False) -> InstallPlan:
    """Steps 1 and 2 of an install, changing nothing: the target, --older, the plan, the statuses, the methods the
    tree will be authorised to hold, the installed record it will have, its environment, and the plan's lines. Made
    once before the plan is shown and again under the lock (holding_lock), where a different answer refuses (S7
    section 3 step 3). Refuses (Refused, method_status.StatusRefused) or raises OSError. Stage 2."""
    from research import method_status
    target = find_target(folder, holding_lock=holding_lock)
    check_replaced_folders(target.folder)
    older_lines = check_older(target.record, release.name, older, 'release')
    plan = planner.plan_install(release.tree, target.folder, release.methods)
    plan.database = database_plan(db_delivery.delivery_of_release(release), target)
    will_hold = (set(installed_record.methods_now(target.folder)) | set(plan.replaced()))
    statuses = statuses_planned(release, target.folder, will_hold)
    authorised = authorised_methods(target, release, plan)
    if statuses[0]:
        for game_id in GAMES:                   # S5's one refusal, met before any change (S7 section 4)
            method_status.next_draw(target.folder, game_id)
    reasons = environment_reasons(target, release.tree / package_list.LIST_FILE_NAME, ask)
    if reasons:
        raise Refused(('under the lock, ' if holding_lock else '') + 'stage 2 finds the environment not ready ('
                      + '; '.join(reasons) + '). It never pauses: run the same command again with the start program, '
                      'whose stage 1 makes the pause. Nothing was changed.')
    return InstallPlan(target, plan, statuses, authorised, record_of_release(release, authorised),
                       plan_text(release, target, plan, statuses, older_lines))


def install(release: Release, folder: Path, show: bool, older: bool, moment, say=say_line, ask=ask_environment,
            run_job=run_tree_job, backup=backups.make_backup) -> int:
    """Install_Release.bat <target>, stage 2, on the target's own .venv Python: install a checked release into a
    tree (S7 sections 3 and 4). Every check is made again; an environment not ready is a refusal, never a pause
    (the pause is stage 1's: RAT-167).

    release: the release, already checked whole.  folder: the target.  show: --show (plan only).  older: --older.
    moment: the present time on the PC's clock.  say: prints one line.  ask, run_job, backup: tests pass their own.
    Returns the receiver's exit code (see the head of this file).
    """
    from research import method_status
    say(f'INSTALL - stage 2 - {moment.strftime("%Y-%m-%d %H:%M")} - the release {release.name} into {folder}')
    try:
        shown = work_out_install(release, folder, older, ask)
    except (Refused, method_status.StatusRefused, OSError) as fault:
        say(f'REFUSED: {fault}' + ('' if isinstance(fault, Refused) else ' Nothing was changed.'))
        return EXIT_REFUSED
    for line in shown.lines:
        say(line)
    if show:
        say('Shown only (--show): nothing was written.')
        return EXIT_DONE
    return carry_out(release, folder, older, shown, moment, say, ask, run_job, backup)


def carry_out(release: Release, folder: Path, older: bool, shown: InstallPlan, moment, say, ask, run_job,
              backup) -> int:
    """Steps 3 to 7 of an install, stage 2, under the target's lock (see install). Everything is worked out again
    under the lock; if it differs from the plan shown, or the environment is not ready, it refuses, changing
    nothing, and never pauses. A changed installed record is a meaningful change: an established tree is backed up
    before any (B2-B04); an identical record is not written again."""
    from research import method_status
    target = shown.target
    try:
        lock = tree_lock(target.folder, f'install of {release.name}', moment.strftime('%Y-%m-%d %H:%M'))
        lock.__enter__()
    except LaunchRefused as fault:
        say(f'REFUSED: {fault}')
        return EXIT_REFUSED
    backup_path, changed = None, False
    try:
        try:
            now = work_out_install(release, folder, older, ask, holding_lock=True)
        except (method_status.StatusRefused, OSError) as fault:
            raise Refused(f'{fault} (checked again under the lock). Nothing was changed.') from None
        if (now.lines != shown.lines or now.target != target or now.record != shown.record
                or now.plan.database != shown.plan.database):
            raise Refused('the tree changed while the plan was shown (worked out again under the lock, the plan '
                          'differs). Nothing was changed; run the same command again to see the plan as it is now.')
        plan, statuses, record = now.plan, now.statuses, now.record
        record_changes = target.record != record
        meaningful = plan.anything or statuses[0] or statuses[1] or record_changes
        if target.kind == ESTABLISHED and meaningful:
            try:
                backup_path = backup_first(target, 'before install', moment, backup, say)
            except backups.BackupFailed as fault:
                raise Refused(f'{fault}. Nothing was changed: an install changes a tree only after its backup.') \
                    from None
        changed = True
        planner.apply_plan(release.tree, target.folder, plan)
        said = apply_statuses(target.folder, *statuses)
        verify_install(release, target.folder, plan)
        found = installed_record.differences(target.folder, record)
        if found:
            raise Failed(f'after the install the tree differs from the installed record it is to have: '
                         f'{"; ".join(found)}')
        if record_changes:
            installed_record.write_record(target.folder, record)
        finish_database(plan.database, target.folder)
    except Refused as fault:
        lock.__exit__()
        say(f'REFUSED: {fault}')
        return EXIT_REFUSED
    except BaseException as fault:          # a failure, or Ctrl+C, after a change: the lock stays (REQ-20)
        if not changed:
            lock.__exit__()
            say(f'REFUSED: {type(fault).__name__}: {fault}. Nothing was changed.')
            return EXIT_REFUSED
        return failed_after_change(lock, target, fault, backup_path, say)
    for line in planner.describe(plan, release.methods) + [f'  {line}' for line in said]:
        say(line)
    say(f'The installed record names {release.name} and {len(record["methods"])} method(s) the tree is authorised to '
        f'hold' + ('.' if record_changes else ' (it already said so: not written again).'))
    if target.fresh or not has_history(target.folder):
        lock.__exit__()
        say('INSTALL COMPLETED. No job: a fresh tree. Next: switch its Scheduled Tasks on when you wish, and run your '
            'first ordinary Run_Research.bat (it fetches each game\'s whole history; its first reports are LAST).')
        return EXIT_DONE
    return job_after_change(target, lock, 'install', backup_path, run_job, say)


def verify_install(release: Release, target: Path, plan: planner.Plan) -> None:
    """Step 6's check: the target's parts are the release's, and every method the plan installed has the release's
    fingerprint. Raises Failed naming what differs."""
    wrong = [part for part, value in installed_record.parts_now(release.tree).items()
             if installed_record.parts_now(target)[part] != value]
    now = installed_record.methods_now(target)
    wrong += [step.identity for step in plan.steps if now.get(step.identity) != step.variant.fingerprint]
    if wrong:
        raise Failed(f'after the install, these differ from the release: {", ".join(wrong)}')


def finish_database(plan: db_delivery.DatabasePlan, target: Path) -> None:
    """Step 6 for the DB files: verify, then write their record (only if it changes). Raises Failed naming what is
    not as it was delivered."""
    wrong = db_delivery.differences(plan, target)
    if wrong:
        raise Failed(f'after the change, {"; ".join(wrong)}')
    if plan.record_changes:
        db_delivery.write_record(target, plan.record)


def record_of_release(release: Release, authorised: dict) -> dict:
    """The installed record of an install (S1 section 4): the release (its name and time, from RELEASE.json), each
    part's fingerprint as the release's own bytes give it (verified equal to the tree's), and every method the
    tree is authorised to hold."""
    return {'format': installed_record.RECORD_FORM, 'release': {'name': release.name, 'time': release.time},
            'copied_from_backup': '', 'parts': installed_record.parts_now(release.tree),
            'methods': dict(sorted(authorised.items()))}
