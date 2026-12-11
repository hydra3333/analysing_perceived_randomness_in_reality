"""The one exact list of the Python version and packages a tree's environment holds, read as data.

What this file is for
    The integrated design, S6 section 4 (REQ-21): the list is one plain literal, THE_LIST, in the tree's
    install_upgrade_dependencies_into_venv.py. Others read it from that file's text, never by running the file:
    the start of every command (S1 step 5: each difference a warning), DEV's release command, and the receiver.
    This module reads it, checking its form, and says how an environment differs from it.

What uses it
    research_command.py (the start of every command); later, DEV's release command and the receiver (S7).
"""
import ast
import platform
import re
from importlib import metadata
from pathlib import Path

# The one package a new .venv brings with it that is neither on the list nor a difference: pip itself (Python's
# venv installs only pip; the reviewer's B2-B02). Kept the same in the installer's own copy of this check.
TOOLING = ('pip',)
# The words that end the line of an installed package the list does not name.
NOT_ON_LIST = 'installed, not on the list'
# The file at a tree's root whose THE_LIST is the list, and the name of the literal in it.
LIST_FILE_NAME = 'install_upgrade_dependencies_into_venv.py'
LIST_NAME = 'THE_LIST'


class ListUnreadable(Exception):
    """The file, or its list, cannot be read as data in the list's form. The message names the file and why."""


def read_list(path: Path) -> dict:
    """The list in a dependency script, read from its text: {'python': '3.15.2', 'packages': {'numpy': '2.5.5',
    ...}}. Raises ListUnreadable if the file cannot be read, holds no such literal, or holds one of another form
    (each version a non-empty piece of text)."""
    path = Path(path)
    try:
        tree = ast.parse(path.read_bytes().decode('ascii'), str(path))
    except (OSError, UnicodeDecodeError, SyntaxError, ValueError) as fault:
        raise ListUnreadable(f'{path}: cannot be read as the list\'s file ({type(fault).__name__}: {fault})') from None
    for statement in tree.body:
        if (isinstance(statement, ast.Assign) and len(statement.targets) == 1
                and isinstance(statement.targets[0], ast.Name) and statement.targets[0].id == LIST_NAME):
            try:
                value = ast.literal_eval(statement.value)
            except ValueError:
                break
            packages = value.get('packages') if type(value) is dict else None
            if (type(value) is dict and set(value) == {'python', 'packages'} and type(value['python']) is str
                    and value['python'] and type(packages) is dict and packages
                    and all(type(name) is str and name and type(version) is str and version
                            for name, version in packages.items())):
                return value
            break
    raise ListUnreadable(f'{path}: holds no list of the form {LIST_NAME} = {{"python": "<version>", "packages": '
                         f'{{"<name>": "<version>", ...}}}}')


def canonical(name: str) -> str:
    """A package's name as pip compares names: lower case, runs of '-', '_' and '.' as one '-'."""
    return re.sub(r'[-_.]+', '-', name).lower()


def installed() -> dict:
    """{canonical name: version} of every package installed in the Python running now."""
    return {canonical(found.metadata['Name']): found.version for found in metadata.distributions()
            if found.metadata['Name']}


def differences(the_list: dict, found: dict | None = None, python: str | None = None) -> list:
    """Each way in which an environment differs from the list, in plain words, for example
    ['numpy 2.5.5: 2.5.3 is installed', 'scipy 1.18.1: not installed', 'pandas 3.1.1: installed, not on the
    list']; [] if none. Only pip may be installed without being on the list (TOOLING). found: {canonical name: version} (default: the Python running now).
    python: its version (default: the Python running now)."""
    found = installed() if found is None else found
    python = platform.python_version() if python is None else python
    lines = [] if python == the_list['python'] else [f'Python {the_list["python"]}: this environment runs {python}']
    for name, version in sorted(the_list['packages'].items(), key=lambda item: canonical(item[0])):
        have = found.get(canonical(name))
        if have is None:
            lines.append(f'{name} {version}: not installed')
        elif have != version:
            lines.append(f'{name} {version}: {have} is installed')
    listed = {canonical(name) for name in the_list['packages']} | set(TOOLING)
    lines += [f'{name} {found[name]}: {NOT_ON_LIST}' for name in sorted(found) if name not in listed]
    return lines
