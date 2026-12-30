"""The one program behind the launchers every tree has: Run_Research.bat, Run_Reports.bat, Run_Results_Updater.bat,
Backup.bat, Retire_Method.bat and Reinstate_Method.bat.

What this file is for
    A launcher starts this file with the tree's own Python and the name of a command. It puts this tree's two
    code folders, and no other project folder, at the front of Python's import path, and hands over to the
    command's own program. Which tree it works in is the tree this file lies in; no path is typed or stored.

Which part of the scheme it carries out
    exchange/Claude_The_Simple_Scheme_v0_2_20261126.md section 3.1 rule 1 (a command works on the folder its
    own launcher lies in) and section 6 (the commands; the others arrive with step 4 of the work order); and
    RAT-74 Part B section 3 (Run_Reports.bat).

    The start of every command (the integrated design, S1 section 2), in this order, before any work of the
    command's own: 1, the settings (the tree's first step: the folder is the tree its settings say; its working
    folders are its own); 2, the Python running is the tree's own environment; 3, the tree's lock, taken here and
    held to the command's end (the command works under it with its key, as a job started by an installing command
    does; a research job started with --under-lock borrows that command's lock instead); 4, in a QA or a PROD, the
    installed software against its record (a STOP if it differs; in DEV, today's checks); 5, the environment against the
    list of required packages in the tree's own dependency script, each one missing a warning (W6; no version compared,
    RAT-170); 6, the master file of game definitions, so that a missing or faulty file is refused in one plain line and
    not by a traceback (RAT-157 section 3.2). A refusal or a STOP ends the command with exit code 2
    before any work of its own; the warnings are said at once and again at the end of the run. A backup
    makes steps 1 to 3 only: a fault in the software, the environment or the definitions never prevents one, since
    a backup is how a tree in trouble is preserved. Steps 4 to 6 are made under the lock, so that nothing can
    change the software between its check and its use (the reviewer's B2-B01). If the command ends with
    EXIT_LOCK_KEPT (a worker not proved to have ended), the lock is kept, marked or not.

Which of the project's own modules it uses
    _common.game_profiles                    loaded before a command that needs the game definitions, for its refusal
    infrastructure.backup.backup             make_backup: a backup now
    infrastructure.shared.installed_record   check: step 4, in a QA or a PROD
    infrastructure.shared.package_list       read_list, differences: step 5
    infrastructure.shared.tree_lock          enter_tree: the first step; tree_lock: the tree's lock (step 3)
    reporting.report_job                     main: the reports, without a research job
    research.method_status                   main: retire or reinstate a method in this tree
    research.research_job                    main: the research job
    updater.results_updater                  main: the results updater

What uses it
    Run_Research.bat, Run_Reports.bat, Run_Results_Updater.bat, Backup.bat, Retire_Method.bat and
    Reinstate_Method.bat.
"""
import importlib
import os
import sys
from datetime import datetime
from pathlib import Path

# The tree this program lies in: <tree>/src/research_command.py.
TREE_ROOT = Path(__file__).resolve().parents[1]
# The two folders Python imports the project's code from: the engine (research, evaluation), the reporting part
# and the updater; and the methods.
IMPORT_FOLDERS = (TREE_ROOT / 'src', TREE_ROOT / 'src' / 'methods', TREE_ROOT)
# The commands, by the word the launcher gives.
COMMANDS = ('research', 'reports', 'update', 'backup', 'retire', 'reinstate')
# The exit code when the program refuses before a command runs: an unknown command, bad settings, a foreign Python.
EXIT_BAD_COMMAND = 2
# The one command that does not need the master file of game definitions (it must work when that file is faulty).
COMMAND_WITHOUT_DEFINITIONS = 'backup'
# The module that reads the master file, and the name of the refusal it raises. The refusal is known by these two
# names because its class cannot be imported when the module itself fails to load.
DEFINITIONS_MODULE = '_common.game_profiles'
DEFINITIONS_REFUSAL = 'DefinitionsRefused'
# How a warning of the start begins: the numbered kind of an environment or settings warning (S8 v0.5 section 1).
W6 = 'WARNING W6: '
# What the lock file says holds it, by command word (the owner reads it if a lock is left).
LOCK_PURPOSES = {'research': 'research job', 'reports': 'reports', 'update': 'results updater', 'backup': 'backup',
                 'retire': 'retire', 'reinstate': 'reinstate'}
# The option by which an installing command gives a research job the key of the lock it holds.
UNDER_LOCK = '--under-lock'


def is_definitions_refusal(fault: Exception) -> bool:
    """Whether a fault is the reader of game definitions refusing its master file (known by name: see above)."""
    return type(fault).__name__ == DEFINITIONS_REFUSAL and type(fault).__module__ == DEFINITIONS_MODULE


def installed_refusal(role: str) -> str | None:
    """S1 step 4: in a QA or a PROD, the installed software against its record. Returns None if it is as recorded
    (or the tree is DEV), or the STOP's words. Reading the methods' declarations loads the game definitions: if
    those are refused, that refusal's words are returned instead, as step 6 would give them."""
    if role == 'DEV':
        return None
    try:
        from infrastructure.shared.installed_record import check
        check(TREE_ROOT)
    except Exception as fault:
        if is_definitions_refusal(fault):
            return f'REFUSED: {fault}'
        if type(fault).__name__ == 'SoftwareDiffers':
            return f'STOP: {fault}'
        raise
    return None


def environment_warnings() -> list:
    """S1 step 5: this environment against the list of required packages in the tree's own dependency script, read
    as data (RAT-170: no Python or package version is compared). Returns the warnings (W6), one for each required
    package not installed, or one naming a list that cannot be read; [] if every required package is installed."""
    from infrastructure.shared.package_list import LIST_FILE_NAME, ListUnreadable, differences, read_list
    try:
        the_list = read_list(TREE_ROOT / LIST_FILE_NAME)
    except ListUnreadable as fault:
        return [f'{W6}the environment was not checked: {fault}']
    return [f'{W6}a package the list in {LIST_FILE_NAME} requires is missing: {line}. Install it with '
            'install_upgrade_dependencies_into_venv.bat.' for line in differences(the_list)]


def definitions_refusal() -> str | None:
    """Load the master file of game definitions, as every command but a backup will.

    Returns None if it loads, or the refusal's own words if the file is missing or faulty, for example
    '<tree>\\src\\methods\\_common\\GAME_DEFINITIONS.json: games.OZLOTTO.barrels[0].high: must be a whole
    number of at least 1. ...'. Only the reader's own refusal is returned so; any other fault is a fault and
    passes through as it is.
    """
    try:
        importlib.import_module(DEFINITIONS_MODULE)
    except Exception as fault:
        if is_definitions_refusal(fault):
            return str(fault)
        raise
    return None


def borrowed_key(arguments) -> str | None:
    """The key a research job was given with --under-lock (by an installing command holding the tree's lock), or
    None. arguments: as run_command's. Only a research job may borrow a lock."""
    if arguments[0] != 'research':
        return None
    for place, word in enumerate(arguments):
        if word == UNDER_LOCK and place + 1 < len(arguments):
            return arguments[place + 1]
        if word.startswith(UNDER_LOCK + '='):
            return word.split('=', 1)[1]
    return None


def run_command(arguments) -> int:
    """Run the command a launcher named.

    arguments: the command word and what the owner typed after the launcher's name, for example
    ['research', '--no-update'].  Returns the command's exit code.
    """
    if not arguments or arguments[0] not in COMMANDS:
        print(f'research_command.py: the first word must be one of: {", ".join(COMMANDS)}. Use the launchers in the '
              f'tree\'s folder, for example Run_Research.bat.')
        return EXIT_BAD_COMMAND
    sys.path[:0] = [str(folder) for folder in IMPORT_FOLDERS]
    from infrastructure.shared.settings import SettingsRefused
    from infrastructure.shared.tree_lock import LaunchRefused, enter_tree
    try:
        settings = enter_tree(TREE_ROOT)
    except (SettingsRefused, LaunchRefused) as refusal:
        print(f'REFUSED: {refusal}')
        return EXIT_BAD_COMMAND
    if os.path.normcase(os.path.realpath(sys.prefix)) != os.path.normcase(os.path.realpath(settings.venv_dir)):
        print(f'REFUSED: the Python running is {sys.prefix}, but this tree\'s own environment is '
              f'{settings.venv_dir}. Start the command with the launcher in the tree\'s own folder.')
        return EXIT_BAD_COMMAND
    warnings = [f'{W6}{settings.other_pc()}'] if settings.other_pc() else []    # step 1: another PC (S6 section 1)
    for line in warnings:
        print(line)
    from infrastructure.shared.tree_lock import EXIT_LOCK_KEPT, tree_lock
    when = datetime.now().astimezone().strftime('%Y-%m-%d %H:%M')
    try:
        with tree_lock(settings.tree_root, LOCK_PURPOSES[arguments[0]], when,
                       held_key=borrowed_key(arguments)) as lock:                     # step 3
            code = checks_then_command(arguments, settings, lock.key, warnings)
            if code == EXIT_LOCK_KEPT:      # kept even if the mark could not be written (tree_lock's contract)
                lock.keep()
    except LaunchRefused as refusal:
        print(f'REFUSED: {refusal}')
        return EXIT_BAD_COMMAND
    for line in warnings:                                   # said at once, and again at the end of the run
        print(line)
    return code


def checks_then_command(arguments, settings, key: str, warnings: list) -> int:
    """Steps 4 to 6 of the start, under the lock, then the command itself under the same lock.

    arguments: as run_command's.  settings: the tree's settings.  key: the key of the lock held.  warnings: the
    start's warnings so far; the environment's are added to it. Returns the command's exit code, or
    EXIT_BAD_COMMAND for a refusal or a STOP of the start (said here).
    """
    if arguments[0] != COMMAND_WITHOUT_DEFINITIONS:         # a backup makes steps 1 to 3 only
        refusal = installed_refusal(settings.role)
        if refusal is not None:
            print(refusal)
            return EXIT_BAD_COMMAND
        found = environment_warnings()
        for line in found:
            print(line)
        warnings += found
        refusal = definitions_refusal()
        if refusal is not None:
            print(f'REFUSED: {refusal}')
            return EXIT_BAD_COMMAND
    return the_command(arguments, settings, key)


def the_command(arguments, settings, key: str | None = None) -> int:
    """Hand over to the command's own program, once the start has passed. key: the key of the tree's lock held
    for it (run_command), or None for the program to take the lock itself. Returns its exit code."""
    if arguments[0] == 'update':
        return update_alone(settings, arguments[1:], under_lock=key)
    if arguments[0] == 'backup':
        return backup_alone(settings, under_lock=key)
    if arguments[0] in ('retire', 'reinstate'):
        from research.method_status import main as status_main
        return status_main(arguments[1:], settings, arguments[0] == 'retire', datetime.now().astimezone(),
                           under_lock=key)
    if arguments[0] == 'reports':
        from reporting.report_job import main as reports_main
        return reports_main(arguments[1:], TREE_ROOT, under_lock=key)
    from research.research_job import main
    return main(arguments[1:], TREE_ROOT, under_lock=key)


def backup_alone(settings, under_lock: str | None = None) -> int:
    """Make a backup of this tree now, holding the tree's lock, so that it is never taken while something is
    being written. settings: the tree's settings. under_lock: None to take the lock, or the key of the lock held
    for it. Returns 0, or EXIT_BAD_COMMAND if the lock is held or the backup could not be made (the reason is
    printed)."""
    from infrastructure.backup.backup import BackupFailed, backup_with_words
    from infrastructure.shared.tree_lock import LaunchRefused, tree_lock
    from research.windows_text import say_line
    moment = datetime.now().astimezone()
    try:
        with tree_lock(settings.tree_root, 'backup', moment.strftime('%Y-%m-%d %H:%M'), held_key=under_lock):
            backup_with_words(settings, 'on demand', moment, say_line,
                              made=f'Backup made of the {settings.role} tree at {settings.tree_root}: ')
    except (LaunchRefused, BackupFailed) as refusal:
        print(f'REFUSED: {refusal}')
        return EXIT_BAD_COMMAND
    return 0


def update_alone(settings, arguments, under_lock: str | None = None) -> int:
    """Run the results updater by itself in this tree, holding the tree's lock, so that it never changes the
    results while a research job reads them.

    settings: the tree's settings.
    arguments: what the owner typed after Run_Results_Updater.bat, for example ['--months-back', '11'].
    under_lock: None to take the lock, or the key of the lock held for it.
    Returns the updater's exit code (0 done or nothing new, 1 a check failed, 2 STOP, 3 refused), or
    EXIT_BAD_COMMAND if the tree's lock is held.
    """
    from infrastructure.shared.tree_lock import LaunchRefused, tree_lock
    from updater.results_updater import main as update
    started = datetime.now().astimezone().strftime('%Y-%m-%d %H:%M')
    print(f'RESULTS UPDATER - START - {started} - the {settings.role} tree at {settings.tree_root}')
    try:
        with tree_lock(settings.tree_root, 'results updater', started, held_key=under_lock):
            code = update(arguments, settings.tree_root)
    except LaunchRefused as refusal:
        print(f'REFUSED: {refusal}')
        return EXIT_BAD_COMMAND
    ended = datetime.now().astimezone().strftime('%Y-%m-%d %H:%M')
    print(f'RESULTS UPDATER - END - {ended} - ' + ('done.' if code == 0 else
                                                   f'it did not finish (exit code {code}); see above. Do not assume '
                                                   f'the results files are unchanged: the next run checks each '
                                                   f'against its ledger before anything else and says what it finds.'))
    return code


if __name__ == '__main__':
    sys.path[:0] = [str(folder) for folder in IMPORT_FOLDERS]
    from research.windows_text import set_up_standard_streams
    set_up_standard_streams()               # UTF-8, CRLF named outright (the UTF-8 amendment, RAT-142, rule 8)
    sys.exit(run_command(sys.argv[1:]))
