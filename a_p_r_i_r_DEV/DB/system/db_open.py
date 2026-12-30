"""DB_OPEN: say how a results database stands, then start the SQLite shell on it.

What this file is for
    DB_OPEN.bat <database> starts this file with the tree's own Python. It prints which file this is, which build made
    it and how it stands against the tree; shows the shell's own SQLite version beside Python's; and starts the shell
    that is shipped with the database software, system\\tools\\sqlite3.exe, on that database with the supplied start-up
    file (the owner's foreign-key and trigger settings, a boxed table with headings, NULL shown as a word). When he
    leaves the shell (.quit), the command ends.
    Only that one program is started, by its full path: a sqlite3.exe elsewhere on the PC is never picked up. In the
    shell he has full control, transactions, VACUUM and ATTACH included; nothing here watches what he does.

Which part of the specification it carries out
    doc/Predictive_Randomness_R052_Delivery_And_Working_Design_v0_8.md (RAT-193), section 4, command 4, and section 11
    (the two shipped tools), as amended by RAT-194.

Which of the project's own modules it uses
    db_build                              SYSTEM_FOLDER, TREE_ROOT, wrapped
    db_session                            connect; DatabaseRefused
    infrastructure.shared.command_times   the start, the end and the elapsed time of the session
    research.windows_text                 set_up_standard_streams

What uses it
    DB/DB_OPEN.bat and the tests.
"""
from __future__ import annotations

import sqlite3
import subprocess
import sys
from pathlib import Path

SYSTEM_FOLDER = Path(__file__).resolve().parent
if str(SYSTEM_FOLDER) not in sys.path:
    sys.path.insert(0, str(SYSTEM_FOLDER))

import db_build                                             # noqa: E402
import db_session                                           # noqa: E402
from infrastructure.shared import command_times  # noqa: E402
from db_session import DatabaseRefused                      # noqa: E402

USAGE = 'DB_OPEN.bat <database>'
# The shell and its start-up file, from the folder this file lies in.
SHELL = SYSTEM_FOLDER / 'tools' / 'sqlite3.exe'
START_UP = SYSTEM_FOLDER / 'shell_start.sql'
# How long the shell may take to say its version.
SECONDS_TO_ANSWER = 30
EXIT_REFUSED = 2


def shell_version(shell: Path) -> str:
    """The shell's own SQLite version, for example '3.55.0'. Refuses (DatabaseRefused) a shell that is not there or
    does not start."""
    if not shell.is_file():
        raise DatabaseRefused(f'the SQLite shell, {shell}, is not there. In DEV: take the Windows x64 tools ZIP from '
                              f'sqlite.org\'s download page and put sqlite3.exe and sqldiff.exe in that folder. In a '
                              f'QA or a PROD: install a release that carries DB. The database itself is not affected: '
                              f'DB_QUERY.bat and DB_PYTHON.bat work without the shell.')
    try:
        answer = subprocess.run([str(shell), '-version'], capture_output=True, encoding='utf-8', errors='replace',
                                timeout=SECONDS_TO_ANSWER, stdin=subprocess.DEVNULL)
    except (OSError, subprocess.TimeoutExpired) as fault:
        raise DatabaseRefused(f'the SQLite shell, {shell}, does not start here ({type(fault).__name__}: {fault}). Put '
                              f'the file in place again.') from None
    words = answer.stdout.split()
    if answer.returncode != 0 or not words:
        raise DatabaseRefused(f'{shell} does not say its version (exit code {answer.returncode}), so it is not taken '
                              f'for the SQLite shell. Put the file in place again.')
    return words[0]


def run_shell(shell: Path, database_path: Path) -> int:
    """Start the shell on a database with the supplied start-up file and wait until the owner leaves it. A Ctrl+C is
    the shell's own to answer. Returns the shell's exit code."""
    running = subprocess.Popen([str(shell), '-init', str(START_UP), str(database_path)])
    while True:
        try:
            return running.wait()
        except KeyboardInterrupt:
            continue


def main(words: list, tree_folder: Path = db_build.TREE_ROOT, shell: Path = SHELL) -> int:
    """Run the command. words: what follows DB_OPEN.bat.  tree_folder, shell: the tree and the shell (the tests give
    invented ones). Returns the shell's own exit code, or 2 if it was not started."""
    try:
        if len(words) != 1:
            raise DatabaseRefused(f'give one database: a game\'s name, or a file\'s name. Usage: {USAGE}')
        database = db_session.connect(words[0], readonly=True, tree_folder=tree_folder)
        path = database.found.path
        database.close()
        print(f'  SQLite: {shell_version(shell)} in the shell; {sqlite3.sqlite_version} in this tree\'s Python')
    except DatabaseRefused as refusal:
        for line in db_build.wrapped([f'REFUSED: {refusal}']):
            print(line)
        return EXIT_REFUSED
    print('The SQLite shell starts now on that database. What you change there is changed in the file. Leave it with '
          '.quit\nIt shows how long each statement took, and writes that where the answers go: type .timer off before '
          'you send answers to a file.', flush=True)
    clock = command_times.Clock()
    print(f'Started {clock.started}.', flush=True)
    code = run_shell(shell, path)
    print(f'{clock.words()}\nDB_OPEN - END - the shell has ended (exit code {code}).')
    return code


if __name__ == '__main__':
    from research.windows_text import set_up_standard_streams
    set_up_standard_streams()
    sys.exit(main(sys.argv[1:]))
