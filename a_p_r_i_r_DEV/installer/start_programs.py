r"""What the two start programs do once they have found their release: Install_Release and Copy_From_Backup.

What this file is for
    Each start program (Install_Release.py, Copy_From_Backup.py, at the release's top) checks the Python running,
    puts the release's own code on Python's import path, and hands over here (the integrated design, S7 section 2):
    the release is checked whole before anything of a tree is read or changed; then, for an install or a copy,
    the release folder and the target must not contain each other; then the receiver runs. The check-only forms
    (Install_Release --check; Copy_From_Backup --check <backup>) change nothing.

Which part of the design it carries out
    exchange/Claude_Integrated_Design_S7_Release_Receiver_Checklists_v0_6_20261211.md section 2 (steps 1 to 3 and
    check-only), with sections 3 to 5 through the receiver.

Which of the project's own modules it uses
    installer.release_check   the release's own check; the containment check; its words about the ZIP
    installer.receiver        Install_Release's install
    installer.copying         Copy_From_Backup's copies and its check of a backup
    research.windows_text     the project's standard streams and the one way a line is said

What uses it
    Install_Release.py and Copy_From_Backup.py (the start programs), and the tests.
"""
from __future__ import annotations

from datetime import datetime
from pathlib import Path

from installer import copying, receiver, release_check
from research.windows_text import say_line

# The words the two commands take besides their positions.
SHOW, OLDER, CHECK = '--show', '--older', '--check'
# The exit code of a wrong command line or a refused release (nothing changed).
EXIT_REFUSED = 2
INSTALL_USAGE = ('Usage: Install_Release.bat <target folder> [--show] [--older]   or   Install_Release.bat --check\n'
                 '  for example: Install_Release.bat T:\\a_p_r_i_r_QA --show')
COPY_USAGE = ('Usage: Copy_From_Backup.bat <backup.zip> <target folder> data|software|both [--show] [--older]   or   '
              'Copy_From_Backup.bat --check <backup.zip>\n'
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


def install_main(release_root: Path, arguments: list, say=say_line, moment=None) -> int:
    """Install_Release.bat's work: --check, or an install into the target named. Returns the exit code."""
    words = [word for word in arguments if word not in (SHOW, OLDER)]
    if words == [CHECK] and len(arguments) == 1:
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
    return receiver.install(release, target, SHOW in arguments, OLDER in arguments,
                            moment or datetime.now().astimezone(), say)


def copy_main(release_root: Path, arguments: list, say=say_line, moment=None) -> int:
    """Copy_From_Backup.bat's work: --check <backup>, or a copy. Returns the exit code."""
    words = [word for word in arguments if word not in (SHOW, OLDER)]
    if words and words[0] == CHECK:
        if len(words) != 2 or len(arguments) != 2:
            say(COPY_USAGE)
            return EXIT_REFUSED
        release = checked_release(release_root, say)
        return EXIT_REFUSED if release is None else copying.check_only(release, Path(words[1]), say)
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
    return copying.copy_from_backup(release, Path(words[0]), target, words[2], SHOW in arguments, OLDER in arguments,
                                    moment or datetime.now().astimezone(), say)
