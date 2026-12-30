"""The one program behind DEV's own launchers: Make_Installable.bat, Who_Uses.bat and Make_Release.bat.

What this file is for
    A launcher starts this file with the tree's own Python and the name of a command. It puts this tree's code
    folders, and no other project folder, at the front of Python's import path, makes the tree's first step
    (the folder is the tree its settings say; its working folders are its own), requires that the tree is DEV,
    and hands over to the command. Which tree it works in is the tree this file lies in.

Which part of the scheme it carries out
    exchange/Claude_The_Simple_Scheme_v0_2_20261126.md section 3.1 rule 1 and section 6 (the commands that
    exist in DEV only). The five commands that touched another tree (Create_Tree, Install, Retire, Copy_From_PROD,
    Restore) were removed with the settings form of the integrated design (S6 v0.3 section 1): a tree's settings
    no longer name the other trees. Their work passed to the release and its receiver (S7, build stage B2):
    Make_Release.bat writes the release; the folder installer/ is its receiver.

Which of the project's own modules it uses
    dev_tools                         "make installable" and "who uses"
    infrastructure.shared.tree_lock   enter_tree: the first step
    release_tools                     "make release"

What uses it
    Make_Installable.bat, Who_Uses.bat and Make_Release.bat (by their Python programs beside them).
"""
import os
import sys
from datetime import datetime
from pathlib import Path

# The tree this program lies in: <tree>/infrastructure/deploy/dev_command.py.
TREE_ROOT = Path(__file__).resolve().parents[2]
# The folders Python imports the project's code from: the engine, the methods, the tree itself (for the package
# infrastructure), DEV's tools, and the folder infrastructure (for the installer, whose release layout DEV's approval
# and Make_Release use: it is called plainly "installer", as it lies at the top of a release).
IMPORT_FOLDERS = (TREE_ROOT / 'src', TREE_ROOT / 'src' / 'methods', TREE_ROOT, TREE_ROOT / 'infrastructure' / 'deploy',
                  TREE_ROOT / 'infrastructure')
# The commands, by the word the launcher gives.
COMMANDS = ('make_installable', 'who_uses', 'make_release')
# The exit code when the program refuses before a command runs, or a command refuses or fails.
EXIT_BAD_COMMAND = 2


def run_command(arguments) -> int:
    """Run the command a launcher named.

    arguments: the command word and what the owner typed after the launcher's name, for example
    ['make_installable', 'ALL', 'INFRA'].  Returns the command's exit code, or EXIT_BAD_COMMAND.
    """
    if not arguments or arguments[0] not in COMMANDS:
        print(f'dev_command.py: the first word must be one of: {", ".join(COMMANDS)}. Use the launchers in the '
              f'tree\'s folder, for example Make_Installable.bat.')
        return EXIT_BAD_COMMAND
    sys.path[:0] = [str(folder) for folder in IMPORT_FOLDERS]
    from infrastructure.shared.settings import SettingsRefused
    from infrastructure.shared.tree_lock import LaunchRefused, enter_tree
    try:
        settings = enter_tree(TREE_ROOT, must_be='DEV')
    except (SettingsRefused, LaunchRefused) as refusal:
        print(f'REFUSED: {refusal}')
        return EXIT_BAD_COMMAND
    if os.path.normcase(os.path.realpath(sys.prefix)) != os.path.normcase(os.path.realpath(settings.venv_dir)):
        print(f'REFUSED: the Python running is {sys.prefix}, but this tree\'s own environment is '
              f'{settings.venv_dir}. Start the command with the launcher in the tree\'s own folder.')
        return EXIT_BAD_COMMAND
    import dev_tools
    if arguments[0] == 'who_uses':
        if len(arguments) != 2:
            print('Give one helper file, for example: Who_Uses.bat _shared\\recurrence_gaps_v1.py')
            return EXIT_BAD_COMMAND
        return dev_tools.who_uses(settings, arguments[1])
    if arguments[0] == 'make_release':
        import release_tools
        return release_tools.make_release(settings, arguments[1:], datetime.now().astimezone())
    try:
        return dev_tools.make_installable(settings, arguments[1:], datetime.now().astimezone())
    except LaunchRefused as refusal:
        print(f'REFUSED: {refusal}')
        return EXIT_BAD_COMMAND


if __name__ == '__main__':
    sys.path[:0] = [str(folder) for folder in IMPORT_FOLDERS]
    from research.windows_text import set_up_standard_streams
    set_up_standard_streams()               # UTF-8, CRLF named outright (the UTF-8 amendment, RAT-142, rule 8)
    sys.exit(run_command(sys.argv[1:]))
