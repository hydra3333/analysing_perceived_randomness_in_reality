r"""What the two start programs do once they have found their release: Install_Release and Copy_From_Backup.

What this file is for
    Each start program (Install_Release.py, Copy_From_Backup.py, at the release's top) checks the Python running,
    puts the release's own code on Python's import path, and hands over here (the integrated design, S7 section 2):
    the release is checked whole before anything of a tree is read or changed; then, for an install or a copy,
    the release folder and the target must not contain each other; then the receiver runs, in two stages (RAT-167):
    stage 1 on the PC's own Python with the standard library alone, and, when the target's environment is ready,
    stage 2 on the target's own .venv Python, started by this same program with the word --stage-2 (hand_over). The
    check-only forms (Install_Release --check; Copy_From_Backup --check <backup> [<tree>]) change nothing.

Which part of the design it carries out
    exchange/Claude_Integrated_Design_S7_Release_Receiver_Checklists_v0_7_r4_20261212.md section 2 (steps 1 to 3 and
    check-only), with sections 3 to 5 through the receiver.

Which of the project's own modules it uses
    installer.release_check   the release's own check; the containment check; its words about the ZIP
    installer.receiver        Install_Release's install, in its two stages; waiting for stage 2
    installer.copying         Copy_From_Backup's copies and its checks of a backup, in their two stages
    research.windows_text     the project's standard streams and the one way a line is said
    db_times                  the release's own copy (tree\DB\system): when a command started, ended, how long (R-056)

What uses it
    Install_Release.py and Copy_From_Backup.py (the start programs), and the tests.
"""
from __future__ import annotations

import os
import subprocess
import sys
from datetime import datetime
from pathlib import Path

from installer import release_check
from research.windows_text import say_line

# The words the two commands take besides their positions; and the words stage 1 adds when it starts stage 2 on the
# target's own .venv Python (RAT-167, RAT-168): --stage-2 selects the stage (stage 2 bypasses none of its checks
# and refuses on any other Python), and --staged=<folder> names stage 1's one extraction of a backup.
SHOW, OLDER, CHECK, STAGE_TWO, STAGED = '--show', '--older', '--check', '--stage-2', '--staged='
# The two start programs, at the release's top.
INSTALL_PROGRAM, COPY_PROGRAM = 'Install_Release.py', 'Copy_From_Backup.py'
# The exit code of a wrong command line or a refused release (nothing changed).
EXIT_REFUSED = 2
EXIT_PAUSED = 6
# After a refusal, the steps of the whole operation (RAT-168, D2): said after the particular fault.
INSTALL_STEPS = r"""HOW TO INSTALL A RELEASE (the manual, section 11.2):
  1. In DEV, Make_Release.bat writes the release ZIP, RELEASE_<PC>_<date>_<time>.zip. Normally use the latest
     approved one; keep it in a transfer folder on this PC. (A release ZIP, not a backup ZIP.)
  2. Unpack the WHOLE release ZIP into a new, empty folder outside every tree. If anything about the release is
     refused, delete that folder and unpack the ZIP again.
  3. The target: for a new tree, an empty folder whose name ends in QA or PROD; for an update, the tree itself, with
     nothing of it running (its Scheduled Tasks off). An established tree is backed up before it is changed.
  4. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
     see the plan first, giving the target's full path:
       Install_Release.bat T:\a_p_r_i_r_QA --show
  5. Then the same command without --show. Add --older only to install a release older than the tree last applied.
  6. If it ends NOT FINISHED (exit 6), do the environment steps it gives, then run step 5 again.
  7. Install_Release.bat --check only checks the unpacked release; it changes nothing."""
COPY_STEPS = r"""HOW TO COPY FROM A BACKUP (the manual, section 11.3):
  1. Use an unpacked release: normally the latest approved, made in DEV by Make_Release.bat and kept in this PC's
     transfer folder, unpacked whole into a new folder outside every tree.
  2. Choose the backup ZIP (ROLE_PC_date_time_why.zip, in a backup folder; not a release ZIP) and the scope:
     data (a PROD's or a QA's into DEV, a PROD's into a QA), software (a PROD's into a QA), or both (a PROD's into
     a QA, or into a PROD or an empty _PROD folder). Nothing of the target may be running.
  3. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
     look at the backup first (it changes nothing), giving full paths; with a tree named, its .venv checks the pairs:
       Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip T:\a_p_r_i_r_QA
     or, with no healthy tree (for a restore), the backup alone (its pairs are then not checked):
       Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip
     If the pair check is "not completed", the backup has not failed: name a tree whose .venv is ready, or rebuild
     that tree's .venv with its own environment scripts.
  4. See the plan:
       Copy_From_Backup.bat T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip T:\a_p_r_i_r_QA data --show
  5. Then the same command without --show (the target is backed up first). Add --older only to copy older data or
     software than the tree holds.
  6. If it ends NOT FINISHED (exit 6), or is refused because the target's .venv is not at its list, do the
     environment steps it gives, then run step 5 again."""


def checked_release(release_root: Path, say):
    """The release, checked whole; None (having said why) if it is refused."""
    try:
        return release_check.check_release(release_root)
    except release_check.ReleaseRefused as fault:
        say(str(fault))
        return None


def target_contains_problem(release, target: Path) -> str | None:
    """Step 3: the words if the release folder and the target contain each other, else None."""
    if release_check.contain_each_other(release.root, target):
        return (f'the release folder {release.root} and the target {target} contain each other. Unpack the release '
                f'into a new short folder outside every tree. Nothing was changed.')
    return None


def hand_over(release, program: str, arguments: list, tree: Path, say) -> int:
    """Start stage 2 (RAT-167): the same start program, from the same unpacked release, run by the tree's own .venv
    Python with the word STAGE_TWO and the owner's own words (and, for a backup, STAGED=<stage 1's extraction>);
    wait for it however long it takes, never ending it (Ctrl+C is said, and the wait goes on), and return its exit
    code. What it prints appears as it runs."""
    from installer import receiver
    python = receiver.venv_python(tree)
    command = [str(python), '-I', '-B', '-u', str(release.root / program), STAGE_TWO] + list(arguments)
    try:
        child = subprocess.Popen(command)
    except OSError as fault:
        say(f'REFUSED: stage 2 could not be started with {python} ({type(fault).__name__}: {fault}). Rebuild that '
            f'.venv with the tree\'s own environment scripts, then run the same command again. Nothing was changed.')
        return EXIT_REFUSED
    return receiver.wait_without_ending(child, say)


def stage_two_python_problem(tree: Path) -> str | None:
    """Stage 2 runs only on the tree's own .venv Python (entry 934; B2-B02): the words if the Python running is
    another, else None. The same comparison as dev_command's."""
    wanted = Path(tree) / '.venv'
    if os.path.normcase(os.path.realpath(sys.prefix)) == os.path.normcase(os.path.realpath(wanted)):
        return None
    return (f'stage 2 runs only on the target\'s own .venv Python ({wanted}), but the Python running is {sys.prefix}. '
            f'Stage 2 is started only by the start program\'s stage 1. Nothing was changed.')


def run_stage_two(tree: Path, work, say) -> int:
    """Stage 2's entry (B2-B02): refuse on any other Python than the tree's own; refuse plainly if the reader the
    receiver needs cannot be loaded there; else return work()'s exit code."""
    problem = stage_two_python_problem(tree)
    if problem:
        say(f'REFUSED: {problem}')
        return EXIT_REFUSED
    try:
        return work()
    except ImportError as fault:
        say(f'REFUSED: the receiver\'s code could not be loaded on {sys.prefix} ({fault}). Rebuild that .venv with the '
            f'tree\'s own environment scripts, then run the same command again. Nothing was changed.')
        return EXIT_REFUSED


def with_times(release_root: Path, name: str, arguments: list, work) -> int:
    """work()'s exit code, with when the command started, ended and how long it took shown around it (the owner,
    decision log entry 1477). Stage 2 says nothing of its own: stage 1 waits for it, so its time is in stage 1's. A
    release that carries no database software has no db_times.py: the work is then done without the times."""
    folder = Path(release_root) / 'tree' / 'DB' / 'system'
    if STAGE_TWO in arguments or not (folder / 'db_times.py').is_file():
        return work()
    sys.path.append(str(folder))
    import db_times
    with db_times.shown(name):
        return work()


def with_steps(code: int, steps: str, say) -> int:
    """After a refusal (exit 2), the steps of the whole operation (RAT-168, D2). Returns the code unchanged."""
    if code == EXIT_REFUSED:
        say(steps)
    return code


def install_main(release_root: Path, arguments: list, say=say_line, moment=None, hand=hand_over) -> int:
    """Install_Release.bat's work: --check, or an install into the target named: stage 1 on the PC's own Python, or,
    with the word STAGE_TWO (given only by stage 1), stage 2 on the target's own .venv Python. Returns the exit
    code. hand: starts stage 2 (a test passes its own). Stage 1's refusals are followed by INSTALL_STEPS."""
    if STAGE_TWO in arguments:
        return install_stage_two(release_root, [word for word in arguments if word != STAGE_TWO], say, moment)
    return with_steps(install_stage_one_main(release_root, arguments, say, moment, hand), INSTALL_STEPS, say)


def install_stage_one_main(release_root: Path, owners: list, say, moment, hand) -> int:
    """Install_Release's stage 1 (see install_main)."""
    words = [word for word in owners if word not in (SHOW, OLDER)]
    if words == [CHECK] and len(owners) == 1:
        release = checked_release(release_root, say)
        if release is None:
            return EXIT_REFUSED
        for line in release_check.describe(release) + [release_check.NOT_CHECKED_WORDS, 'Nothing was changed.']:
            say(line)
        return 0
    if len(words) != 1 or CHECK in words or any(word.startswith('-') for word in words):
        say(f'REFUSED: the words given ({" ".join(owners) or "none"}) are not a command Install_Release takes: one '
            f'target folder, with --show or --older if wanted, or --check alone.')
        return EXIT_REFUSED
    release, target = release_and_target(release_root, Path(words[0]), say)
    if release is None:
        return EXIT_REFUSED
    from installer import receiver
    return receiver.install_stage_one(release, target, SHOW in owners, OLDER in owners,
                                      moment or datetime.now().astimezone(), say,
                                      hand_over=lambda found: hand(release, INSTALL_PROGRAM, owners, found.folder, say))


def install_stage_two(release_root: Path, owners: list, say, moment) -> int:
    """Install_Release's stage 2, on the target's own .venv Python (see install_main)."""
    words = [word for word in owners if word not in (SHOW, OLDER)]
    if len(words) != 1:
        say('REFUSED: stage 2 was started with words stage 1 never gives. Nothing was changed.')
        return EXIT_REFUSED
    target = Path(words[0])

    def work():
        release, _ = release_and_target(release_root, target, say)
        if release is None:
            return EXIT_REFUSED
        from installer import receiver
        return receiver.install(release, target, SHOW in owners, OLDER in owners,
                                moment or datetime.now().astimezone(), say)
    return run_stage_two(target, work, say)


def release_and_target(release_root: Path, target: Path, say) -> tuple:
    """Steps 1 to 3: the release checked whole, then the release folder and the target must not contain each other.
    Returns (release, target), or (None, target) having said why."""
    release = checked_release(release_root, say)
    if release is None:
        return None, target
    say(f'The release {release.name} passed its own check. {release_check.NOT_CHECKED_WORDS}')
    problem = target_contains_problem(release, target)
    if problem:
        say(f'REFUSED: {problem}')
        return None, target
    return release, target


def copy_main(release_root: Path, arguments: list, say=say_line, moment=None, hand=hand_over) -> int:
    """Copy_From_Backup.bat's work: --check <backup> [<tree>], or a copy: stage 1 on the PC's own Python, or, with the
    word STAGE_TWO (given only by stage 1, with STAGED=<its extraction>), stage 2 on the target's own .venv Python.
    Returns the exit code. hand: starts stage 2 (a test passes its own). Stage 1's refusals are followed by
    COPY_STEPS."""
    if STAGE_TWO in arguments:
        return copy_stage_two(release_root, [word for word in arguments if word != STAGE_TWO], say, moment)
    return with_steps(copy_stage_one_main(release_root, arguments, say, moment, hand), COPY_STEPS, say)


def copy_stage_one_main(release_root: Path, owners: list, say, moment, hand) -> int:
    """Copy_From_Backup's stage 1 (see copy_main)."""
    from installer import copying
    words = [word for word in owners if word not in (SHOW, OLDER)]
    if words and words[0] == CHECK and len(words) in (2, 3) and len(owners) == len(words):
        release = checked_release(release_root, say)
        if release is None:
            return EXIT_REFUSED
        tree = Path(words[2]) if len(words) == 3 else None
        return copying.check_only(release, Path(words[1]), say, tree, hand_over=lambda found, staged: hand(
            release, COPY_PROGRAM, owners + [STAGED + str(staged)], found, say))
    if len(words) != 3 or words[2] not in copying.SCOPES or any(word.startswith('-') for word in words):
        say(f'REFUSED: the words given ({" ".join(owners) or "none"}) are not a command Copy_From_Backup takes: the '
            f'backup ZIP, the target folder and the scope (data, software or both), with --show or --older if wanted; '
            f'or --check, the backup ZIP and, if wanted, a tree.')
        return EXIT_REFUSED
    release, target = release_and_target(release_root, Path(words[1]), say)
    if release is None:
        return EXIT_REFUSED
    return copying.copy_stage_one(release, Path(words[0]), target, words[2], SHOW in owners, OLDER in owners,
                                  moment or datetime.now().astimezone(), say,
                                  hand_over=lambda found, staged: hand(release, COPY_PROGRAM,
                                                                       owners + [STAGED + str(staged)],
                                                                       found.folder, say))


def copy_stage_two(release_root: Path, owners: list, say, moment) -> int:
    """Copy_From_Backup's stage 2, on the target's (or the named tree's) own .venv Python (see copy_main)."""
    from installer import copying
    staged = [word[len(STAGED):] for word in owners if word.startswith(STAGED)]
    owners = [word for word in owners if not word.startswith(STAGED)]
    words = [word for word in owners if word not in (SHOW, OLDER)]
    checking = len(words) == 3 and words[0] == CHECK
    if len(staged) != 1 or not (checking or (len(words) == 3 and words[2] in copying.SCOPES)):
        say('REFUSED: stage 2 was started with words stage 1 never gives. Nothing was changed.')
        return EXIT_REFUSED
    tree = Path(words[2] if checking else words[1])

    def work():
        release = checked_release(release_root, say)
        if release is None:
            return EXIT_REFUSED
        if checking:
            return copying.check_pairs(release, staged[0], say)
        problem = target_contains_problem(release, tree)
        if problem:
            say(f'REFUSED: {problem}')
            return EXIT_REFUSED
        return copying.copy_from_backup(release, staged[0], Path(words[0]), tree, words[2], SHOW in owners,
                                        OLDER in owners, moment or datetime.now().astimezone(), say)
    return run_stage_two(tree, work, say)
