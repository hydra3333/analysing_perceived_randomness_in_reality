r"""create_venv.bat's program: makes this tree's .venv with this PC's Python (the integrated design, S6 section 4;
REQ-21, as RAT-170 made it).

create_venv.bat starts this file with this PC's own Python (the one Windows finds as "python"), and the .venv is made
with that Python, whichever version it is: the owner chooses it (RAT-170: no version is prescribed); this script says
which it used. It never overwrites, deletes or repairs a .venv that is there (a complete one is left as it is; one
that is not complete is named for the owner to inspect). It installs no package: that is
install_upgrade_dependencies_into_venv.bat, next.

Exit codes (today's): 0 made, or already there and complete; 2 a .venv is there but not complete; 3 another
environment is active; 5 making it failed; 6 the new environment's Python is not its own; 7 pip is missing from it;
8 usage.
"""
import os
import subprocess
import sys
import venv
from pathlib import Path

# The tree: the folder this file lies in; its environment.
TREE = Path(__file__).resolve().parent
VENV = TREE / '.venv'
# Where an environment keeps its Python and its activation script (Windows; elsewhere for the tests).
SCRIPTS = VENV / ('Scripts' if os.name == 'nt' else 'bin')
PYTHON = SCRIPTS / ('python.exe' if os.name == 'nt' else 'python')
ACTIVATE = SCRIPTS / ('activate.bat' if os.name == 'nt' else 'activate')
# The exit codes (today's numbers).
EXIT_MADE, EXIT_INCOMPLETE, EXIT_ACTIVE, EXIT_FAILED, EXIT_NOT_OWN, EXIT_NO_PIP, EXIT_USAGE = 0, 2, 3, 5, 6, 7, 8


def say(text: str) -> None:
    """One line for the owner, marked as this script's."""
    print(f'[VENV] {text}', flush=True)


def main(arguments: list) -> int:
    """Make the tree's .venv. arguments: what the owner typed (nothing). Returns an exit code."""
    if arguments:
        say('Usage: create_venv.bat   (no words)')
        return EXIT_USAGE
    if os.environ.get('VIRTUAL_ENV'):
        say('ERROR: an environment is already active (VIRTUAL_ENV is set). Deactivate it first. Nothing was made.')
        return EXIT_ACTIVE
    if VENV.exists():
        if PYTHON.is_file() and ACTIVATE.is_file():
            say('An environment is already there; it is left as it is.')
            return EXIT_MADE
        say('ERROR: .venv is there but is not a complete environment. Nothing was changed: this script never '
            'overwrites or deletes it. Inspect it, or delete it yourself and run this script again.')
        return EXIT_INCOMPLETE
    say(f'Making .venv beside this script with Python {sys.version.split()[0]} ({sys.executable}) ...')
    try:
        venv.create(VENV, with_pip=True)
    except Exception as fault:                          # whatever venv or ensurepip raises: said, never hidden
        say(f'ERROR: making it failed ({type(fault).__name__}: {fault}); a partial .venv may now be there. Nothing '
            f'is deleted automatically: delete it yourself before running this script again.')
        return EXIT_FAILED
    if not (PYTHON.is_file() and ACTIVATE.is_file()):
        say('ERROR: making it failed: its Python or its activation script is missing. Nothing is deleted '
            'automatically: delete .venv yourself before running this script again.')
        return EXIT_FAILED
    own = subprocess.run([str(PYTHON), '-I', '-c', 'import sys; print(sys.prefix)'], capture_output=True, text=True)
    if own.returncode or os.path.normcase(os.path.realpath(own.stdout.strip())) != os.path.normcase(
            os.path.realpath(VENV)):
        say('ERROR: the new environment\'s Python does not report itself as this .venv.')
        return EXIT_NOT_OWN
    if subprocess.run([str(PYTHON), '-I', '-m', 'pip', '--version'], capture_output=True).returncode:
        say('ERROR: pip is missing from the new environment. No package was installed.')
        return EXIT_NO_PIP
    say('SUCCESS: .venv is made beside this script. Next: install_upgrade_dependencies_into_venv.bat. This script '
        'installed no package.')
    return EXIT_MADE


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
