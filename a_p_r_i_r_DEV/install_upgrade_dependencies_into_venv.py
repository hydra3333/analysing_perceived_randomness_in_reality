r"""install_upgrade_dependencies_into_venv.bat's program: gives this tree's .venv the packages the project requires.

What it is for
    The integrated design, S6 section 4 (REQ-21, as RAT-170 made it): one list names the packages the project
    requires directly, without versions (the owner's short list); pip brings what they need. This program installs
    them into the tree's own .venv, ready-made packages only, with pip's ordinary resolution; then checks that every
    required package is installed and that pip finds the environment consistent (pip check), and reports a failed
    install, a required package missing or an inconsistency as a failure, never as done. No Python version and no
    package version is prescribed, compared or warned of (the owner's direction, RAT-170): which Python and which
    versions a tree uses are the owner's choice. Each run writes its plain record of what is installed (the Python,
    the interpreter, pip's list) in transitory_data\dependency_snapshots, for provenance only.

    Only the owner runs it. A Python change is his own step: install the Python, delete the tree's .venv, run
    create_venv.bat and then this script. A package upgrade is this script run again.

    It needs nothing of the tree but its .venv and this file, so that a fresh tree can be given its environment
    before its software (S7). Other programs read THE_LIST as data from this file's text, never by running it
    (research.package_list).

Usage
    install_upgrade_dependencies_into_venv.bat [INSTALL_UPGRADE | INSTALL | UPGRADE | VERIFY]
    No word, INSTALL_UPGRADE or UPGRADE: install the required packages that are missing and upgrade those installed
    (pip install --upgrade). INSTALL: install those missing, upgrading none (pip may still change a package it
    brings in, if its resolution needs it). VERIFY: install nothing; check, and write the record.

Exit codes
    0 every required package installed and pip check passes; 1 not (each fault named); 2 refused before anything was
    done (a word it does not know; not run by this tree's own .venv Python).
"""
import hashlib
import os
import re
import subprocess
import sys
from datetime import datetime
from importlib import metadata
from pathlib import Path
# The tree: the folder this file lies in; its environment; where each run's record is written.
TREE = Path(__file__).resolve().parent
VENV = TREE / '.venv'
RECORDS = TREE / 'transitory_data' / 'dependency_snapshots'
# The exit codes.
EXIT_READY, EXIT_NOT_READY, EXIT_REFUSED = 0, 1, 2
# THE LIST: the packages the project and its tests require directly, without versions (the owner's short list:
# numpy, scipy, selenium, xlsxwriter; and threadpoolctl, which the kept processor probe uses). Pip brings what they
# need. One plain literal: other programs read it as data.
THE_LIST = {
    'packages': ['numpy', 'scipy', 'selenium', 'threadpoolctl', 'xlsxwriter'],
}
# The words: those that install and upgrade (no word means the first), the one that installs without upgrading, and
# the check alone.
WORDS_UPGRADE, WORD_INSTALL, WORD_VERIFY = ('INSTALL_UPGRADE', 'UPGRADE'), 'INSTALL', 'VERIFY'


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


def missing(the_list: dict, found: dict) -> list:
    """Each required package not installed, in plain words, for example ['scipy: not installed']; [] if none.
    found: {canonical name: version}, as installed() gives it. No version is compared."""
    return [f'{name}: not installed' for name in the_list['packages'] if canonical(name) not in found]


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
    """Give this tree's .venv the required packages, or (VERIFY) only check it. arguments: what the owner typed.
    Returns an exit code (see the module's text)."""
    words = [word.upper() for word in arguments]
    if len(words) > 1 or (words and words[0] not in WORDS_UPGRADE + (WORD_INSTALL, WORD_VERIFY)):
        say('Usage: install_upgrade_dependencies_into_venv.bat [INSTALL_UPGRADE | INSTALL | UPGRADE | VERIFY]')
        return EXIT_REFUSED
    if not same_folder(sys.prefix, VENV):
        say('ERROR: this program must be run by this tree\'s own .venv Python (start it with '
            'install_upgrade_dependencies_into_venv.bat). Nothing was installed.')
        return EXIT_REFUSED
    mode = words[0] if words and words[0] in (WORD_INSTALL, WORD_VERIFY) else 'INSTALL_UPGRADE'
    say(f'Mode: {mode}. The list: {", ".join(THE_LIST["packages"])}, ready-made packages only. This .venv runs '
        f'Python {sys.version.split()[0]}.')
    failed = []
    if mode != WORD_VERIFY:
        say('Installing the required packages' + (' and upgrading them ...' if mode != WORD_INSTALL else ' ...'))
        code = subprocess.call([sys.executable, '-m', 'pip', 'install', '--only-binary=:all:',
                                *(['--upgrade'] if mode != WORD_INSTALL else []), *THE_LIST['packages']])
        if code:
            failed.append(f'pip ended with exit code {code}: the required packages were not installed whole (see '
                          f'pip\'s words above)')
    failed += missing(THE_LIST, installed())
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
    for line in failed:
        say(f'DIFFERENT: {line}')
    if failed:
        say(f'NOT READY: {len(failed)} fault(s), named above. This is a failure, not done. Run this script again '
            f'(without VERIFY).')
        return EXIT_NOT_READY
    say('SUCCESS: this .venv is at the list.')
    return EXIT_READY


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
