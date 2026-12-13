"""The list of the packages a tree's environment must hold, read as data (RAT-170: names only, no versions).

What this file is for
    The integrated design, S6 section 4 (REQ-21): the list is one plain literal, THE_LIST, in the tree's
    install_upgrade_dependencies_into_venv.py, naming the packages the project requires directly, without versions
    (pip brings what they need). Others read it from that file's text, never by running the file: the start of every
    command (S1 step 5: a required package missing is a warning), DEV's release command, and the receiver. This
    module reads it, checking its form, and says which required packages an environment lacks. No Python version and
    no package version is prescribed or compared (the owner's direction, RAT-170): the versions actually used are
    recorded elsewhere, for provenance only.

What uses it
    research_command.py (the start of every command), deploy/release_tools.py (Make_Release), installer/receiver.py
    and installer/copying.py (an install or a copy).
"""
import ast
import re
from importlib import metadata
from pathlib import Path

# The file at a tree's root whose THE_LIST is the list, and the name of the literal in it.
LIST_FILE_NAME = 'install_upgrade_dependencies_into_venv.py'
LIST_NAME = 'THE_LIST'


class ListUnreadable(Exception):
    """The file, or its list, cannot be read as data in the list's form. The message names the file and why."""


def _names(value) -> list | None:
    """The required names a literal holds, or None if it is in neither form: {'packages': ['numpy', ...]} (RAT-170),
    or an older list, {'python': '<version>', 'packages': {'<name>': '<version>', ...}}, read as its names alone (its
    Python and versions are ignored, never compared)."""
    if type(value) is not dict:
        return None
    packages = value.get('packages')
    if set(value) == {'packages'} and type(packages) is list:
        names = packages
    elif (set(value) == {'python', 'packages'} and type(value['python']) is str and type(packages) is dict
          and all(type(version) is str for version in packages.values())):
        names = list(packages)
    else:
        return None
    if names and all(type(name) is str and name for name in names):
        return sorted(names, key=canonical)
    return None


def read_list(path: Path) -> dict:
    """The list in a dependency script, read from its text: {'packages': ['numpy', 'scipy', ...]}. An older list
    with a Python and versions is read as its names. Raises ListUnreadable if the file cannot be read, holds no such
    literal, or holds one of another form."""
    path = Path(path)
    try:
        tree = ast.parse(path.read_bytes().decode('ascii'), str(path))
    except (OSError, UnicodeDecodeError, SyntaxError, ValueError) as fault:
        raise ListUnreadable(f'{path}: cannot be read as the list\'s file ({type(fault).__name__}: {fault})') from None
    for statement in tree.body:
        if (isinstance(statement, ast.Assign) and len(statement.targets) == 1
                and isinstance(statement.targets[0], ast.Name) and statement.targets[0].id == LIST_NAME):
            try:
                names = _names(ast.literal_eval(statement.value))
            except ValueError:
                break
            if names is not None:
                return {'packages': names}
            break
    raise ListUnreadable(f'{path}: holds no list of the form {LIST_NAME} = {{"packages": ["<name>", ...]}}')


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
