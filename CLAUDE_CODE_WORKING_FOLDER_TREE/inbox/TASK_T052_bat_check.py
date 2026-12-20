"""The program of TASK_T052: the native Windows check of Run_Research.bat and Run_Studies.bat (RAT-188).

What this file is for
    RAT-188 (decision log entries 1304 to 1307) made the studies run after every clean research job, through a new
    root command Run_Studies.bat, and the reviewer asked for one deliberate check of the two BATs on Windows itself
    (its turn 4, entry 1303; its FINAL PASS, entry 1307), since the cloud cannot run a BAT. This program makes that
    check in a scratch tree under D:\\DELETE_ME, with stand-ins, so that no real research job and no real study runs:
    - build: a new scratch tree (its folder name ends _DEV) holding byte-for-byte copies of DEV's committed
      Run_Research.bat and create_venv.bat (taken from a scratch copy of DEV's software, each checked against its
      reviewed SHA-256), a stand-in src\\research_command.py (it prints the words it was given and ends with the code
      named by T052_JOB_EXIT; it reads and writes nothing), small stand-in study BATs (each prints one line and ends
      with a fixed code), and versions of DEV's committed Run_Studies.bat that differ from it only in the list of
      studies (each checked to be so). The task then writes the tree's settings file (REHEARSAL_HELPER settings)
      and builds its .venv with its own create_venv.bat, so that Run_Research.bat finds what it looks for.
    - cases: runs each case of CASES, one after another, by cmd.exe exactly as a command typed in a Command Prompt
      window (cmd.exe /d /s /c "<the line>"), with the version of Run_Studies.bat that the case names put in place
      (or none), and compares every line printed and the exit code with what the case expects. It prints every
      case's command, lines and exit code, then BAT CHECK PASS, or STOP and the number of cases not as expected.
    It never runs a real research job, a real study, the results updater or any command of the system against a
    real tree, never touches the network, never ends a process (no time limit: a case runs to its end), and writes
    only under D:\\DELETE_ME\\ (REHEARSAL_HELPER.inside_scratch refuses any other place).

    Commands (the first word after the program's name):
      build <scratch copy of DEV's software> <new scratch tree, its name ending _DEV>
      cases <the scratch tree built>
    Exit code: 0 BUILD PASS or BAT CHECK PASS; 1 not as expected; 2 refused, or an unexpected fault (its account in
    t052_errors.txt in the working folder).

Which part of the design it carries out
    exchange/E68_In_PROD_Joint_Recommendation_20261220.md (RAT-188) item 13 (the evidence: one Windows check of the
    BATs by a local-runner task), with the cases the reviewer named (entries 1303, 1306, 1307); under the runner's
    rulebook v0.10 section 2A.

Which of the project's own modules it uses
    REHEARSAL_HELPER (beside this file)    inside_scratch, Refused, SCRATCH_ROOT
    Nothing of the living system is imported: its two BATs are copied as files and run by cmd.exe.

What uses it
    CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T052.md.
"""
from __future__ import annotations

import argparse
import hashlib
import os
import shutil
import subprocess
import sys
import traceback
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))    # -I leaves the script's folder off the path
import REHEARSAL_HELPER as helper                           # noqa: E402  (after the path line above)

# DEV's committed files this check copies, each with its SHA-256 as reviewed (Run_Research.bat and Run_Studies.bat
# at a9fc4129, entry 1306, FINAL PASS 76ec2d91; create_venv.bat unchanged since RAT-171).
REVIEWED = {'Run_Research.bat': 'ebf252ec4b6d1aff7bfacaebd542ba9bfb357ca7b24d0bcf549ff4fcdee20e46',
            'Run_Studies.bat': '21cbb573cf4df5d62ad48c51a74ae8718741b585840dc40e2a5100376139b648',
            'create_venv.bat': '2eabc541774d42b04bf93c3da5e06a4aaccf788320113eff9041398ed914a428'}
COPIED = ('Run_Research.bat', 'create_venv.bat')
# The one line of the committed list of studies; each version of Run_Studies.bat replaces this line and nothing else.
LIST_LINE = 'call :study "src\\reporting\\studies\\E_068\\Run_Study_E68.bat" E_68'
STUDIES_FOLDER = 'stand_in_studies'
VERSIONS_FOLDER = 'run_studies_versions'
# The stand-in research job, at the place Run_Research.bat starts the real one.
STAND_IN_JOB = 'src/research_command.py'
JOB_CODE_NAME = 'T052_JOB_EXIT'
STAND_IN_JOB_TEXT = '''"""TASK_T052's stand-in for src/research_command.py, in a scratch tree only: it prints
the words it was given and ends with the exit code named by the environment variable T052_JOB_EXIT (0 when it
is not set). It reads no file and writes none."""
import os
import sys

code = int(os.environ.get('T052_JOB_EXIT', '0'))
print(f'STAND-IN JOB: words {sys.argv[1:]}; exit code {code}')
sys.exit(code)
'''
# The stand-in studies: name -> exit code. Each BAT prints one line and ends with its code. S2 is only ever on a
# switched-off line, so its line printed would mean that REM did not switch it off. S6 is never made (a missing BAT).
STAND_IN_STUDIES = {'S1': 3, 'S2': 3, 'S3': 0, 'S4': -1, 'S5': 0, 'SR': 0, 'SF': 3}
MISSING_STUDY = 'S6'


def study_bat(name: str) -> str:
    """The file name of a stand-in study's BAT, for example study_bat('S4') returns 'S4.bat'."""
    return f'{name}.bat'


def study_line(name: str, switched_on: bool = True) -> str:
    """One line of a list of studies, for example study_line('S1') returns
    'call :study "stand_in_studies\\S1.bat" S1', and with switched_on False the same line with 'rem ' before it."""
    line = f'call :study "{STUDIES_FOLDER}\\{study_bat(name)}" {name}'
    return line if switched_on else 'rem ' + line


# The versions of Run_Studies.bat: name -> the lines that take the place of LIST_LINE.
VERSIONS = {
    # A study failing with 3, then a switched-off study (REM after a failure), a clean one, one ending -1, a clean one
    # and one whose BAT is missing.
    'MIXED': [study_line('S1'), study_line('S2', False), study_line('S3'), study_line('S4'), study_line('S5'),
              study_line(MISSING_STUDY)],
    # Every study switched on is clean; a failing one is switched off.
    'CLEAN': [study_line('S1', False), study_line('S3'), study_line('S5')],
    # No study switched on at all.
    'NONE': [study_line('S1', False)],
    # For Run_Research.bat's cases: one clean study, or one failing study.
    'ONE_CLEAN': [study_line('SR')],
    'ONE_FAILING': [study_line('SF')],
}

# The lines the two BATs print, as committed (copied from them; a case compares whole lines).
START = 'STUDIES - START - the studies of this tree, one after another.'
END_CLEAN = 'STUDIES - END - every study switched on ended cleanly.'
END_NOT_CLEAN = 'STUDIES - END - not every study ended cleanly (see the WARNING line above for each one).'
SKIPPED_HELP = 'The studies were skipped: help was asked for, so no research job ran.'
SKIPPED_JOB = ('The studies were skipped: the research job did not end cleanly (exit code {code}). They run after '
               'the next clean job, or with Run_Studies.bat.')
NO_STUDIES_COMMAND = ('WARNING: Run_Studies.bat is missing beside this launcher, so the studies did not run. Install '
                      'the release again.')
STUDY_FAILED = 'WARNING: study {name} did not end cleanly (exit code {code}); its lines above say why.'
# {ROOT} is the tree's folder as %~dp0 gives it; a line holding it is compared without regard to letter case.
STUDY_MISSING = ('WARNING: study {name} could not start: "{{ROOT}}{folder}\\{bat}" is missing. Install the release '
                 'again (in DEV: from Git).')


def job(words: list[str], code: int) -> str:
    """The stand-in job's line, for example job(['--no-update'], 0) returns
    "STAND-IN JOB: words ['research', '--no-update']; exit code 0"."""
    return f'STAND-IN JOB: words {["research", *words]}; exit code {code}'


def ran(name: str) -> str:
    """A stand-in study's line, for example ran('S4') returns 'STAND-IN STUDY S4: ran; ending with exit code -1'."""
    return f'STAND-IN STUDY {name}: ran; ending with exit code {STAND_IN_STUDIES[name]}'


def failed(name: str) -> str:
    """Run_Studies.bat's warning for a stand-in study that did not end cleanly."""
    return STUDY_FAILED.format(name=name, code=STAND_IN_STUDIES[name])


STUDIES_CLEAN = [START, ran('SR'), END_CLEAN]
STUDIES_FAILING = [START, ran('SF'), failed('SF'), END_NOT_CLEAN]
MIXED_LINES = [START, ran('S1'), failed('S1'), ran('S3'), ran('S4'), failed('S4'), ran('S5'),
               STUDY_MISSING.format(name=MISSING_STUDY, folder=STUDIES_FOLDER, bat=study_bat(MISSING_STUDY)),
               END_NOT_CLEAN]
HELP_FORMS = ('-h', '-hh', '--h', '--he', '--hel', '--help')

# The cases. Each: its name, what it shows, the command ('research' or 'studies'), the words typed after the command
# (exactly as typed in a Command Prompt window), the stand-in job's exit code, the version of Run_Studies.bat put in
# place (None: no Run_Studies.bat at all), any extra environment variable, and the lines and exit code expected.
# Every Run_Research.bat case carries --no-update (rulebook v0.10 rule 7(a) and section 2A item 5), so "no words"
# is run as --no-update alone: the same path through the BAT (the word scan reaches the end of the words).
CASES = [
    ('R01', 'no other words; the job ends 0: the studies run', 'research', ['--no-update'], 0, 'ONE_CLEAN', {},
     [job(['--no-update'], 0), *STUDIES_CLEAN], 0),
    *[(f'R{number:02d}', f'help as {form}: the studies are skipped', 'research', ['--no-update', form], 0,
       'ONE_CLEAN', {}, [job(['--no-update', form], 0), SKIPPED_HELP], 0)
      for number, form in enumerate(HELP_FORMS, start=2)],
    ('R08', 'help first, before --no-update', 'research', ['--help', '--no-update'], 0, 'ONE_CLEAN', {},
     [job(['--help', '--no-update'], 0), SKIPPED_HELP], 0),
    ('R09', 'an empty word, then help: the studies are skipped (R188-C02)', 'research', ['--no-update', '""', '--help'],
     0, 'ONE_CLEAN', {}, [job(['--no-update', '', '--help'], 0), SKIPPED_HELP], 0),
    ('R10', '--rebuild, an empty word, then help: the studies are skipped (R188-C02)', 'research',
     ['--no-update', '--rebuild', '""', '--help'], 0, 'ONE_CLEAN', {},
     [job(['--no-update', '--rebuild', '', '--help'], 0), SKIPPED_HELP], 0),
    ('R11', 'one game: the studies run', 'research', ['--no-update', '--game', 'POWERBALL'], 0, 'ONE_CLEAN', {},
     [job(['--no-update', '--game', 'POWERBALL'], 0), *STUDIES_CLEAN], 0),
    ('R12', 'a rebuild word: the studies run', 'research', ['--no-update', '--rebuild', 'E_001/E_001_V1'], 0,
     'ONE_CLEAN', {}, [job(['--no-update', '--rebuild', 'E_001/E_001_V1'], 0), *STUDIES_CLEAN], 0),
    ('R13', 'rebuild everything, one game: the studies run', 'research', ['--no-update', '--rebuild-all', '--game',
     'OZLOTTO'], 0, 'ONE_CLEAN', {}, [job(['--no-update', '--rebuild-all', '--game', 'OZLOTTO'], 0), *STUDIES_CLEAN],
     0),
    ('R14', 'an empty word last, no help: the studies run', 'research', ['--no-update', '--game', 'BOTH', '""'], 0,
     'ONE_CLEAN', {}, [job(['--no-update', '--game', 'BOTH', ''], 0), *STUDIES_CLEAN], 0),
    ('R15', 'the job ends 1: the studies are skipped, the exit code is 1', 'research', ['--no-update'], 1,
     'ONE_CLEAN', {}, [job(['--no-update'], 1), SKIPPED_JOB.format(code=1)], 1),
    ('R16', 'the job ends 1 with help typed: skipped as not clean, before any word is read', 'research',
     ['--no-update', '--help'], 1, 'ONE_CLEAN', {}, [job(['--no-update', '--help'], 1), SKIPPED_JOB.format(code=1)],
     1),
    ('R17', 'the job ends 2 (as argparse does for a wrong word): skipped, the exit code is 2', 'research',
     ['--no-update', '--not-a-word'], 2, 'ONE_CLEAN', {},
     [job(['--no-update', '--not-a-word'], 2), SKIPPED_JOB.format(code=2)], 2),
    ('R18', 'the job ends 1 while a variable ERRORLEVEL=0 is set: still skipped, the exit code 1 (R188-C03)',
     'research', ['--no-update'], 1, 'ONE_CLEAN', {'ERRORLEVEL': '0'},
     [job(['--no-update'], 1), SKIPPED_JOB.format(code=1)], 1),
    ('R19', 'a study fails: its warning, and the exit code is still the job\'s 0', 'research', ['--no-update'], 0,
     'ONE_FAILING', {}, [job(['--no-update'], 0), *STUDIES_FAILING], 0),
    ('R20', 'Run_Studies.bat missing: its warning, the exit code the job\'s 0', 'research', ['--no-update'], 0, None,
     {}, [job(['--no-update'], 0), NO_STUDIES_COMMAND], 0),
    ('S01', 'a study failing with 3, a switched-off study after it, a clean one, one ending -1, a clean one, a '
     'missing one: two warnings for the failures, one for the missing, no other line; exit code 1', 'studies', [],
     0, 'MIXED', {}, MIXED_LINES, 1),
    ('S02', 'as S01 while a variable ERRORLEVEL=0 is set: the same lines and code (R188-C03)', 'studies', [], 0,
     'MIXED', {'ERRORLEVEL': '0'}, MIXED_LINES, 1),
    ('S03', 'every study switched on clean, a failing one switched off: exit code 0', 'studies', [], 0, 'CLEAN', {},
     [START, ran('S3'), ran('S5'), END_CLEAN], 0),
    ('S04', 'no study switched on: exit code 0', 'studies', [], 0, 'NONE', {}, [START, END_CLEAN], 0),
    ('S05', 'the committed Run_Studies.bat itself, unchanged, in a tree without E_68\'s BAT: its warning, exit code 1',
     'studies', [], 0, 'COMMITTED', {},
     [START, 'WARNING: study E_68 could not start: "{ROOT}src\\reporting\\studies\\E_068\\Run_Study_E68.bat" is '
      'missing. Install the release again (in DEV: from Git).', END_NOT_CLEAN], 1),
]


class NotAsExpected(Exception):
    """A check that did not hold: exit code 1."""


def sha256(data: bytes) -> str:
    """The SHA-256 of some bytes, in lower-case hexadecimal."""
    return hashlib.sha256(data).hexdigest()


def crlf(lines: list[str]) -> bytes:
    """Lines as the bytes of a BAT file: ASCII, each line ended by CRLF."""
    return ''.join(line + '\r\n' for line in lines).encode('ascii')


def version_text(committed: str, name: str) -> bytes:
    """The bytes of one version of Run_Studies.bat: the committed text with LIST_LINE replaced by VERSIONS[name]
    (COMMITTED: the committed bytes unchanged). Raises NotAsExpected if LIST_LINE is not one whole line of it once."""
    lines = committed.split('\r\n')
    if lines.count(LIST_LINE) != 1:
        raise NotAsExpected(f'the committed Run_Studies.bat does not hold the line {LIST_LINE!r} exactly once')
    if name == 'COMMITTED':
        return committed.encode('ascii')
    place = lines.index(LIST_LINE)
    return '\r\n'.join(lines[:place] + VERSIONS[name] + lines[place + 1:]).encode('ascii')


def build(software: Path, tree: Path) -> None:
    """Make the new scratch tree of TASK_T052 from a scratch copy of DEV's software, as the module's text says.
    Prints what it made, then BUILD PASS. Raises NotAsExpected if a committed file is not as reviewed."""
    software, tree = helper.inside_scratch(software), helper.inside_scratch(tree)
    if not tree.name.endswith('_DEV'):
        raise helper.Refused(f'{tree}: the stand-in tree\'s folder name must end with _DEV (a scratch tree).')
    if tree.exists():
        raise helper.Refused(f'{tree} exists already. This task makes it new: nothing was written.')
    committed = {}
    for name, expected in REVIEWED.items():
        data = (software / name).read_bytes()
        print(f'{name} in the copy of DEV\'s software: SHA-256 {sha256(data)}')
        if sha256(data) != expected:
            raise NotAsExpected(f'{name} is not as reviewed (expected {expected})')
        committed[name] = data
    for folder in (tree / 'src', tree / STUDIES_FOLDER, tree / VERSIONS_FOLDER):
        folder.mkdir(parents=True)
    for name in COPIED:
        (tree / name).write_bytes(committed[name])
        if (tree / name).read_bytes() != committed[name]:
            raise NotAsExpected(f'{tree / name} does not read back as the committed file')
        print(f'copied byte for byte: {tree / name}')
    (tree / STAND_IN_JOB).write_bytes(STAND_IN_JOB_TEXT.replace('\n', '\r\n').encode('ascii'))
    print(f'the stand-in job: {tree / STAND_IN_JOB}')
    for name, code in STAND_IN_STUDIES.items():
        (tree / STUDIES_FOLDER / study_bat(name)).write_bytes(crlf(
            ['@echo off', f'rem TASK_T052: a stand-in study. It prints one line and ends with exit code {code}.',
             f'echo STAND-IN STUDY {name}: ran; ending with exit code {code}', f'exit /b {code}']))
    print(f'the stand-in studies: {", ".join(f"{name} ({code})" for name, code in STAND_IN_STUDIES.items())} in '
          f'{tree / STUDIES_FOLDER}; {MISSING_STUDY} not made')
    text = committed['Run_Studies.bat'].decode('ascii')
    for name in [*VERSIONS, 'COMMITTED']:
        data = version_text(text, name)
        (tree / VERSIONS_FOLDER / f'Run_Studies_{name}.bat').write_bytes(data)
        print(f'Run_Studies.bat version {name}: SHA-256 {sha256(data)}; its list: '
              f'{VERSIONS.get(name, [LIST_LINE + " (as committed)"])}')
    print('every version differs from the committed Run_Studies.bat only in its list of studies')
    print('BUILD PASS')


def run_case(tree: Path, case: tuple) -> bool:
    """Run one case of CASES in the stand-in tree and print it. Returns True if every line printed and the exit
    code are as the case expects."""
    name, shows, command, words, job_code, version, extra, expected, expected_code = case
    in_place = tree / 'Run_Studies.bat'
    if in_place.exists():
        in_place.unlink()
    if version is not None:
        shutil.copyfile(tree / VERSIONS_FOLDER / f'Run_Studies_{version}.bat', in_place)
    bat = tree / ('Run_Research.bat' if command == 'research' else 'Run_Studies.bat')
    line = ' '.join([f'"{bat}"', *words])
    environment = {key: value for key, value in os.environ.items() if key.upper() not in ('ERRORLEVEL',
                                                                                          JOB_CODE_NAME)}
    environment.update({JOB_CODE_NAME: str(job_code), **extra})
    temporary = tree.parent / 'tmp'
    temporary.mkdir(exist_ok=True)
    environment['TMP'] = environment['TEMP'] = str(temporary)
    # The whole command line is given to cmd.exe as written (/s: the outer quotes taken away, the rest run as typed).
    done = subprocess.run(f'cmd.exe /d /s /c "{line}"', cwd=str(tree.parent), env=environment,
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    printed = done.stdout.decode('ascii', errors='replace').splitlines()
    code = done.returncode if done.returncode < 2 ** 31 else done.returncode - 2 ** 32
    root = f'{tree}\\'
    wanted = [text.replace('{ROOT}', root) for text in expected]
    same = len(printed) == len(wanted) and all(
        (got.lower() == want.lower()) if '{ROOT}' in text else (got == want)
        for got, want, text in zip(printed, wanted, expected))
    print(f'CASE {name}: {shows}')
    print(f'  command: cmd.exe /d /s /c "{line}"')
    print(f'  Run_Studies.bat in place: {version if version else "none"}; {JOB_CODE_NAME}={job_code}'
          + ''.join(f'; {key}={value}' for key, value in extra.items()))
    for text in printed:
        print(f'  | {text}')
    print(f'  exit code: {code}')
    if same and code == expected_code:
        print(f'  CASE {name} PASS')
        return True
    print(f'  CASE {name} NOT AS EXPECTED: expected exit code {expected_code} and these lines:')
    for text in wanted:
        print(f'  > {text}')
    return False


def cases(tree: Path) -> None:
    """Run every case of CASES in the stand-in tree, then BAT CHECK PASS. Raises NotAsExpected (after every case
    has run) if any case was not as expected."""
    tree = helper.inside_scratch(tree)
    for needed in ('ENVIRONMENT.ini', '.venv/Scripts/python.exe', STAND_IN_JOB, *COPIED):
        if not (tree / needed).is_file():
            raise NotAsExpected(f'{tree / needed} is missing: the tree was not built whole')
    wrong = [case[0] for case in CASES if not run_case(tree, case)]
    if wrong:
        raise NotAsExpected(f'BAT CHECK: {len(wrong)} of {len(CASES)} cases not as expected: {", ".join(wrong)}')
    print(f'BAT CHECK PASS: {len(CASES)} cases, every one as expected')


def main(arguments) -> int:
    """The command line (the module's text gives the commands). Returns the exit code."""
    parser = argparse.ArgumentParser(description='TASK_T052: the native Windows check of the two BATs.')
    commands = parser.add_subparsers(dest='command', required=True)
    made = commands.add_parser('build')
    made.add_argument('software', type=Path)
    made.add_argument('tree', type=Path)
    commands.add_parser('cases').add_argument('tree', type=Path)
    given = parser.parse_args(arguments)
    try:
        if given.command == 'build':
            build(given.software, given.tree)
        else:
            cases(given.tree)
    except NotAsExpected as reason:
        print(f'STOP: {reason}')
        return 1
    except helper.Refused as refusal:
        print(f'STOP: refused: {refusal}')
        return 2
    except Exception:
        with open('t052_errors.txt', 'a', encoding='utf-8') as stream:
            stream.write(traceback.format_exc())
        print('STOP: an unexpected fault: its account is in t052_errors.txt in the working folder')
        return 2
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
