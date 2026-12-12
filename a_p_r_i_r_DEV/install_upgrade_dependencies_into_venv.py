r"""install_upgrade_dependencies_into_venv.bat's program: brings this tree's .venv to the one exact list.

What it is for
    The integrated design, S6 section 4 (REQ-21; the owner's short list, decision log entry 836): one list names the
    exact Python version and the exact version of every package the project and its tests use, with those they
    bring in. This program installs exactly that list into the tree's own .venv, ready-made packages only, on every
    PC; then checks that the .venv is at the list (its Python the listed version, every listed package at its
    listed version, nothing inconsistent) and reports a failed install, a missing or wrong listed package, another
    Python or an inconsistency as a failure, never as done. A package installed but not on the list is named as a
    warning only and is not a failure; nothing removes it (the owner, decision log entry 1036, L2; RAT-167).
    Running it again brings a tree back to the list. With VERIFY it installs nothing and reports whether the tree's
    .venv is at the list. Each run writes
    its plain record of what is installed, as before, in transitory_data\dependency_snapshots.

    Only the owner runs it. Upgrading is deliberate: DEV changes THE_LIST below, tests, and releases it.

    It needs nothing of the tree but its .venv and this file, so that a fresh tree can be given its environment
    before its software (S7). Other programs read THE_LIST as data from this file's text, never by running it
    (research.package_list).

Usage
    install_upgrade_dependencies_into_venv.bat [INSTALL_UPGRADE | INSTALL | UPGRADE | VERIFY]
    No word, or any of the first three (today's three names for one operation): bring the tree to the list.

Exit codes
    0 the .venv is at the list (an extra package only warned of); 1 it is not (each difference named); 2 refused
    before anything was done
    (a word it does not know; not run by this tree's own .venv Python).
"""
import ast
import hashlib
import os
import platform
import re
import subprocess
import sys
from datetime import datetime
from importlib import metadata
from pathlib import Path

# THE LIST: the exact Python version, and the exact version of every package the project and its tests use, with
# those they bring in. The first list is the owner's short list (numpy, scipy, selenium, xlsxwriter; and
# threadpoolctl, which the kept processor probe uses), each at the version DEV's environment held when this was
# built (DEV's job log of 9 December 2026). One plain literal: other programs read it as data.
THE_LIST = {
    'python': '3.15.2',
    'packages': {
        'attrs': '26.1.0',
        'certifi': '2026.11.20',
        'cffi': '2.1.1',
        'h11': '0.16.0',
        'idna': '3.20',
        'numpy': '2.5.5',
        'outcome': '1.3.0.post0',
        'pycparser': '3.12',
        'PySocks': '1.7.1',
        'scipy': '1.18.1',
        'selenium': '4.54.0',
        'sniffio': '1.3.1',
        'sortedcontainers': '2.4.0',
        'threadpoolctl': '3.8.0',
        'trio': '0.35.0',
        'trio-websocket': '0.12.2',
        'typing_extensions': '4.16.0',
        'urllib3': '2.8.0',
        'websocket-client': '1.9.2',
        'wsproto': '1.3.2',
        'xlsxwriter': '3.3.4',
    },
}
# The words: those that bring the tree to the list (today's three names for one operation), and the check alone.
WORDS_INSTALL, WORD_VERIFY = ('INSTALL_UPGRADE', 'INSTALL', 'UPGRADE'), 'VERIFY'
# The one package a new .venv brings with it that is neither on the list nor a difference: pip itself (Python's
# venv installs only pip). Anything else installed and not on the list is named as a warning (RAT-167, L2).
TOOLING = ('pip',)
# How a package installed but not on the list is named: a warning, never a failure.
NOT_ON_LIST = 'installed, not on the list'
# The tree: the folder this file lies in; its environment; where each run's record is written.
TREE = Path(__file__).resolve().parent
VENV = TREE / '.venv'
RECORDS = TREE / 'transitory_data' / 'dependency_snapshots'
# The exit codes.
EXIT_AT_LIST, EXIT_NOT_AT_LIST, EXIT_REFUSED = 0, 1, 2


def say(text: str) -> None:
    """One line for the owner, marked as this script's."""
    print(f'[DEPS] {text}', flush=True)


def canonical(name: str) -> str:
    """A package's name as pip compares names: lower case, runs of '-', '_' and '.' as one '-'."""
    return re.sub(r'[-_.]+', '-', name).lower()


def installed() -> dict:
    """{canonical name: version} of every package installed in the Python running this program."""
    return {canonical(found.metadata['Name']): found.version for found in metadata.distributions()
            if found.metadata['Name']}


def differences(the_list: dict, found: dict, python: str) -> list:
    """Each way in which an environment differs from the list, in plain words, for example
    ['numpy 2.5.5: 2.5.3 is installed', 'selenium 4.54.0: not installed', 'pandas 3.1.1: installed, not on the
    list']; [] if none.
    found: {canonical name: version}, as installed() gives it.  python: the version running, for example '3.15.2'."""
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


def same_folder(one, other) -> bool:
    """Whether two paths name the same folder."""
    return os.path.normcase(os.path.realpath(one)) == os.path.normcase(os.path.realpath(other))


def write_record(mode: str, found_freeze: str) -> Path:
    """Write this run's plain record of what is installed: the Python, the interpreter, this program's SHA-256 and
    pip's own list. Returns the record's path. Raises OSError if it cannot be written."""
    RECORDS.mkdir(parents=True, exist_ok=True)
    path = RECORDS / f'environment_{datetime.now().strftime("%Y%m%d_%H%M%S")}_{os.getpid()}.txt'
    text = (f'Python: {sys.version.replace(chr(10), " ")}\nInterpreter: {sys.executable}\nMode: {mode}\n'
            f'Installer_SHA256: {hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}\n'
            f'Installed packages:\n{found_freeze}')
    with open(path, 'w', encoding='utf-8', newline='\r\n') as stream:
        stream.write(text if text.endswith('\n') else text + '\n')
    return path


def main(arguments: list) -> int:
    """Bring this tree's .venv to the list, or (VERIFY) only check it. arguments: what the owner typed.
    Returns an exit code (see the module's text)."""
    words = [word.upper() for word in arguments]
    if len(words) > 1 or (words and words[0] not in WORDS_INSTALL + (WORD_VERIFY,)):
        say('Usage: install_upgrade_dependencies_into_venv.bat [INSTALL_UPGRADE | INSTALL | UPGRADE | VERIFY]')
        return EXIT_REFUSED
    if not same_folder(sys.prefix, VENV):
        say('ERROR: this program must be run by this tree\'s own .venv Python (start it with '
            'install_upgrade_dependencies_into_venv.bat). Nothing was installed.')
        return EXIT_REFUSED
    mode = WORD_VERIFY if words == [WORD_VERIFY] else 'INSTALL_UPGRADE'
    say(f'Mode: {mode}. The list: Python {THE_LIST["python"]} and {len(THE_LIST["packages"])} packages, '
        f'ready-made packages only.')
    failed = []
    if mode != WORD_VERIFY:
        if platform.python_version() != THE_LIST['python']:
            say(f'ERROR: this .venv runs Python {platform.python_version()}, but the list needs '
                f'{THE_LIST["python"]}. Nothing was installed: make the .venv again with create_venv.bat, using '
                f'Python {THE_LIST["python"]}.')
            return EXIT_NOT_AT_LIST
        pins = [f'{name}=={version}' for name, version in sorted(THE_LIST['packages'].items())]
        say('Installing exactly the list ...')
        code = subprocess.call([sys.executable, '-m', 'pip', 'install', '--only-binary=:all:', '--upgrade', *pins])
        if code:
            failed.append(f'pip ended with exit code {code}: the list was not installed whole (see pip\'s words '
                          f'above)')
    found = installed()
    found_differences = differences(THE_LIST, found, platform.python_version())
    extra = [line for line in found_differences if line.endswith(NOT_ON_LIST)]
    failed += [line for line in found_differences if not line.endswith(NOT_ON_LIST)]
    check = subprocess.run([sys.executable, '-m', 'pip', 'check'], capture_output=True, text=True)
    if check.returncode:
        failed += [f'inconsistent: {line}' for line in check.stdout.splitlines() if line.strip()] or [
            f'pip check ended with exit code {check.returncode}']
    freeze = subprocess.run([sys.executable, '-m', 'pip', 'freeze', '--all'], capture_output=True, text=True)
    if freeze.returncode or not freeze.stdout.strip():
        failed.append(f'pip freeze ended with exit code {freeze.returncode} and listed nothing: what is installed '
                      f'could not be recorded')
    try:
        record = write_record(mode, freeze.stdout)
        say(f'Record of what is installed: {record.relative_to(TREE)}')
    except OSError as fault:
        failed.append(f'the record of what is installed could not be written ({type(fault).__name__}: {fault})')
    for line in extra:
        say(f'WARNING: {line} (a warning only: it is not removed; to remove it, delete the .venv folder, '
            f'then run create_venv.bat and this script)')
    for line in failed:
        say(f'DIFFERENT: {line}')
    if failed:
        say(f'NOT AT THE LIST: {len(failed)} difference(s), named above. This is a failure, not done. Run this '
            f'script again (without VERIFY) to bring the tree to the list.')
        return EXIT_NOT_AT_LIST
    say('SUCCESS: this .venv is at the list.' + (f' {len(extra)} package(s) not on the list, warned of above.'
                                                  if extra else ''))
    return EXIT_AT_LIST


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
