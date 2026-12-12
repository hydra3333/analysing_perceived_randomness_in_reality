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
    exchange/Claude_Integrated_Design_S7_Release_Receiver_Checklists_v0_7_r2_20261212.md section 2 (steps 1 to 3 and
    check-only), with sections 3 to 5 through the receiver.

Which of the project's own modules it uses
    installer.release_check   the release's own check; the containment check; its words about the ZIP
    installer.receiver        Install_Release's install, in its two stages; waiting for stage 2
    installer.copying         Copy_From_Backup's copies and its checks of a backup, in their two stages
    research.windows_text     the project's standard streams and the one way a line is said

What uses it
    Install_Release.py and Copy_From_Backup.py (the start programs), and the tests.
"""
from __future__ import annotations

import subprocess
from datetime import datetime
from pathlib import Path

from installer import release_check
from research.windows_text import say_line

# The words the two commands take besides their positions; and the word stage 1 adds when it starts stage 2 on the
# target's own .venv Python (RAT-167): it only selects the stage, and stage 2 bypasses none of its checks.
SHOW, OLDER, CHECK, STAGE_TWO = '--show', '--older', '--check', '--stage-2'
# The two start programs, at the release's top.
INSTALL_PROGRAM, COPY_PROGRAM = 'Install_Release.py', 'Copy_From_Backup.py'
# The exit code of a wrong command line or a refused release (nothing changed).
EXIT_REFUSED = 2
INSTALL_USAGE = ('Usage: Install_Release.bat <target folder> [--show] [--older]   or   Install_Release.bat --check\n'
                 '  for example: Install_Release.bat T:\\a_p_r_i_r_QA --show')
COPY_USAGE = ('Usage: Copy_From_Backup.bat <backup.zip> <target folder> data|software|both [--show] [--older]   or   '
              'Copy_From_Backup.bat --check <backup.zip> [<tree>]\n'
              '  for example: Copy_From_Backup.bat G:\\backups\\PROD_3900X_20261215_203000_after_job.zip '
              'E:\\work\\a_p_r_i_r_DEV data --show')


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
    Python with one more word, STAGE_TWO, and the owner's own words; wait for it however long it takes, never ending
    it (Ctrl+C is said, and the wait goes on), and return its exit code. What it prints appears as it runs."""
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


def install_main(release_root: Path, arguments: list, say=say_line, moment=None, hand=hand_over) -> int:
    """Install_Release.bat's work: --check, or an install into the target named: stage 1 on the PC's own Python, or,
    with the word STAGE_TWO (given only by stage 1), stage 2 on the target's own .venv Python. Returns the exit
    code. hand: starts stage 2 (a test passes its own)."""
    stage_two = STAGE_TWO in arguments
    owners = [word for word in arguments if word != STAGE_TWO]
    words = [word for word in owners if word not in (SHOW, OLDER)]
    if words == [CHECK] and len(owners) == 1 and not stage_two:
        release = checked_release(release_root, say)
        if release is None:
            return EXIT_REFUSED
        for line in release_check.describe(release) + [release_check.NOT_CHECKED_WORDS, 'Nothing was changed.']:
            say(line)
        return 0
    if len(words) != 1 or CHECK in words:
        say(INSTALL_USAGE)
        return EXIT_REFUSED
    release = checked_release(release_root, say)
    if release is None:
        return EXIT_REFUSED
    say(f'The release {release.name} passed its own check. {release_check.NOT_CHECKED_WORDS}')
    target = Path(words[0])
    problem = target_contains_problem(release, target)
    if problem:
        say(f'REFUSED: {problem}')
        return EXIT_REFUSED
    when = moment or datetime.now().astimezone()
    if stage_two:
        from installer import receiver
        return receiver.install(release, target, SHOW in owners, OLDER in owners, when, say)
    from installer import receiver
    return receiver.install_stage_one(release, target, SHOW in owners, OLDER in owners, when, say,
                                      hand_over=lambda found: hand(release, INSTALL_PROGRAM, owners, found.folder, say))


def copy_main(release_root: Path, arguments: list, say=say_line, moment=None, hand=hand_over) -> int:
    """Copy_From_Backup.bat's work: --check <backup> [<tree>], or a copy: stage 1 on the PC's own Python, or, with the
    word STAGE_TWO (given only by stage 1), stage 2 on the target's own .venv Python. Returns the exit code.
    hand: starts stage 2 (a test passes its own)."""
    from installer import copying
    stage_two = STAGE_TWO in arguments
    owners = [word for word in arguments if word != STAGE_TWO]
    words = [word for word in owners if word not in (SHOW, OLDER)]
    if words and words[0] == CHECK:
        if len(words) not in (2, 3) or len(owners) != len(words) or (stage_two and len(words) != 3):
            say(COPY_USAGE)
            return EXIT_REFUSED
        release = checked_release(release_root, say)
        if release is None:
            return EXIT_REFUSED
        if stage_two:
            return copying.check_pairs(release, Path(words[1]), say)
        tree = Path(words[2]) if len(words) == 3 else None
        return copying.check_only(release, Path(words[1]), say, tree,
                                  hand_over=lambda found: hand(release, COPY_PROGRAM, owners, found, say))
    if len(words) != 3 or words[2] not in copying.SCOPES:
        say(COPY_USAGE)
        return EXIT_REFUSED
    release = checked_release(release_root, say)
    if release is None:
        return EXIT_REFUSED
    say(f'The release {release.name} passed its own check. {release_check.NOT_CHECKED_WORDS}')
    target = Path(words[1])
    problem = target_contains_problem(release, target)
    if problem:
        say(f'REFUSED: {problem}')
        return EXIT_REFUSED
    when = moment or datetime.now().astimezone()
    if stage_two:
        return copying.copy_from_backup(release, Path(words[0]), target, words[2], SHOW in owners, OLDER in owners,
                                        when, say)
    return copying.copy_stage_one(release, Path(words[0]), target, words[2], SHOW in owners, OLDER in owners, when,
                                  say, hand_over=lambda found: hand(release, COPY_PROGRAM, owners, found.folder, say))
