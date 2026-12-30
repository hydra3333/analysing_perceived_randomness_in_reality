"""The list of the packages a tree's environment must hold, read as data (RAT-170: names only, no versions; RAT-171:
the list's file is requirements.txt).

What this file is for
    The integrated design, S6 section 4 (REQ-21, as RAT-170 and RAT-171 made it): the packages the project requires
    directly are listed, without versions, in the tree's install_upgrade_dependencies_into_venv.bat, the one source of
    install truth; every run of it writes them, one name per line, to requirements.txt beside it. Others read only that
    text file (no program opens another program's code): the start of every command (S1 step 5: a required package
    missing is a warning), DEV's release command, and the receiver. This module reads it, checking its form, and says
    which required packages an environment lacks. No Python version and no package version is prescribed or compared:
    the versions actually used are recorded elsewhere, for provenance only.

What uses it
    research_command.py (the start of every command), infrastructure/deploy/release_tools.py (Make_Release),
    installer/receiver.py and installer/copying.py (an install or a copy).
"""
import re
from importlib import metadata
from pathlib import Path

# The file at a tree's root that lists the required packages, one name per line (written by the dependency BAT).
LIST_FILE_NAME = 'requirements.txt'
# A line of it: a plain package name, nothing else.
NAME_LINE = re.compile(r'[A-Za-z0-9][A-Za-z0-9._-]*\Z')


class ListUnreadable(Exception):
    """The list's file cannot be read, is empty, or holds a line that is not a plain package name. The message names
    the file and why."""


def read_list(path: Path) -> dict:
    """The list in requirements.txt: {'packages': ['numpy', 'scipy', ...]}, in the file's order. Blank lines are
    ignored. Raises ListUnreadable if the file cannot be read, holds no name, or holds a line that is not a plain
    package name."""
    path = Path(path)
    try:
        lines = path.read_bytes().decode('ascii').splitlines()
    except (OSError, UnicodeDecodeError) as fault:
        raise ListUnreadable(f'{path}: cannot be read as the list ({type(fault).__name__}: {fault})') from None
    names = [line.strip() for line in lines if line.strip()]
    wrong = [name for name in names if not NAME_LINE.match(name)]
    if wrong:
        raise ListUnreadable(f'{path}: a line is not a plain package name: {wrong[0]!r}')
    if not names:
        raise ListUnreadable(f'{path}: lists no package (run install_upgrade_dependencies_into_venv.bat to write it)')
    return {'packages': names}


def canonical(name: str) -> str:
    """A package's name as pip compares names: lower case, runs of '-', '_' and '.' as one '-'."""
    return re.sub(r'[-_.]+', '-', name).lower()


def installed() -> dict:
    """{canonical name: version} of every package installed in the Python running now."""
    return {canonical(found.metadata['Name']): found.version for found in metadata.distributions()
            if found.metadata['Name']}


def differences(the_list: dict, found: dict | None = None) -> list:
    """Each required package the environment lacks, in plain words, for example ['scipy: not installed']; [] if
    every one is installed. found: {canonical name: version} (default: the Python running now). Versions are never
    compared, and a package installed but not listed is never named."""
    found = installed() if found is None else found
    return [f'{name}: not installed' for name in the_list['packages'] if canonical(name) not in found]
