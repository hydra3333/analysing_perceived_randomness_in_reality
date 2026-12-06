"""The program of TASK_T038 (part A): the real launchers in scratch trees with their own environments, under a folder
whose name is not ASCII; CMD's redirected output as bytes; the start lines at 10 placed workers; an install whose
child job runs under the lock the install holds.

What this file is for
    TASK_T038 part A (the reviewer's turn 56 section 4; the owner's entries 777 and 778: no live Ctrl+C, no live
    Excel) runs the scratch trees' own launchers through one wrapper, launch.cmd, which this program writes: ASCII
    only, it finds the one folder `Pr*fung` beside it (the non-ASCII name is never typed in a command, so no shell
    can mangle it), runs the one command its first word names with CMD's own redirection (`>` and `2>`, separate
    files), and keeps the exit code. This program makes the folders and the settings, copies the software (by
    REHEARSAL_HELPER), and checks what the launchers wrote. It prints counts, names, process IDs and check lines
    only: never a draw's numbers (the results are invented in any case). It writes only under D:\\DELETE_ME\\.

How it is run (TASK_T038.md gives each command in full; always <DEV's python.exe> -I -B TASK_T038_gate.py ...)
    repository <task folder>                  repository.txt (written at step 4) against the blobs reviewed
    prepare <task folder>                     the folder `Pr\\u00fcfung` (made by its code points), its `out`, `tmp`
                                              and `pip_cache` folders, and launch.cmd; prints the wrapper's SHA-256
    copy <repository> <file list> <task folder>
                                              DEV's committed files (the method families E_001 and E_002 only, as
                                              TASK_T030) into the scratch tree s38_DEV, read back (REHEARSAL_HELPER)
    settings <task folder> --role DEV|QA --workers <n>
                                              the tree's ENVIRONMENT.ini, UTF-8 without a signature, CRLF, with
                                              `workers = <n>` and `spread = auto` (the owner's entry 768): for DEV
                                              only where none exists yet; for QA only where it is exactly what
                                              Create_Tree.bat writes; read back; read by the tree's own settings
    plant-edit <task folder>                  one comment line added to s38_DEV's E_002/RECUR_MEDIAN_ALL_V1 method
                                              (REHEARSAL_HELPER), so that there is a real change to install
    check-out <task folder> <case> --refused <launcher> | --ran [--applied <n>]
                                              a launcher's kept outputs: the exit code; both files as bytes (UTF-8
                                              without a signature, no NUL, every line ending CRLF, no CR CR LF);
                                              --refused: standard output empty, standard error exactly that
                                              launcher's refusal line; --ran: exit 0, standard error empty, standard
                                              output holding the tree's path in UTF-8 (the `Pr\\u00fcfung` bytes) and
                                              no escaped character; --applied: the start lines as TASK_T042's
                                              check-applied requires them, for n workers
    check-install <task folder>               the install's case `i3`: its lines in order, the QA job's start lines
                                              (check-applied), the QA job-log record of that job (10 VERIFIED), the
                                              changed method in QA as in DEV, the backup made, no lock in any tree
    Exit code: 0 PASS or done; 1 not as expected; 2 refused, or an unexpected fault (its account in
    gate_errors.txt in the working folder).

Which part of the design it carries out
    RAT-154 section 8.3 item 4 (T038), as narrowed by the owner's entries 777 and 778 and agreed in the reviewer's
    turn 56; TASK_T029 and TASK_T030's patterns; TASK_T042's check of the start lines; rulebook v0.10 section 2A.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import traceback
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))    # -I leaves the script's folder off the path
import REHEARSAL_HELPER as helper                           # noqa: E402  (after the path line above)
import TASK_T042_gate as gate42                             # noqa: E402  (check-applied, as reviewed)

FOLDER = 'Pr\u00fcfung'                     # the non-ASCII folder: P r u-umlaut f u n g
FOLDER_UTF8 = FOLDER.encode('utf-8')        # b'Pr\xc3\xbcfung'
STEM = 's38'
WORKERS = 10                                # the 3900X's count (the owner's entries 751 and 768)
FAMILIES = 'E_001,E_002'
EDITED = ('src', 'methods', 'E_002', 'RECUR_MEDIAN_ALL_V1', 'method.py')
LAUNCHERS = {'Run_Research.bat': 'src\\research_command.py', 'Run_Reports.bat': 'src\\research_command.py',
             'Install.bat': 'deploy\\dev_command.py'}
REFUSED_SETTINGS = ('REFUSED: ENVIRONMENT.ini is missing beside this launcher, so this folder is not a tree. In DEV, '
                    'copy ENVIRONMENT.example.ini to ENVIRONMENT.ini and check its paths. ')
REFUSED_VENV = ('REFUSED: this tree\'s Python, .venv\\Scripts\\python.exe beside this launcher, was not found. Build '
                'the tree\'s .venv first. ')
# What step 4 keeps in repository.txt (`git rev-parse` of these, in this order, then `git log --format=%H -1 --
# a_p_r_i_r_DEV`). This program's own blob is computed from the bytes of the file that runs (a file cannot hold it).
EXPECTED_BLOBS = (('a_p_r_i_r_DEV/Run_Research.bat', '8e3325bc081fdd0c601a62f4e25d907eb3b725c0'),
                  ('a_p_r_i_r_DEV/Run_Reports.bat', '3dd961bece61303f5b34ab430c4a10607ad0c682'),
                  ('a_p_r_i_r_DEV/Install.bat', 'a94169a50b55df71ee613960a7a5602f8d3d06fe'),
                  ('a_p_r_i_r_DEV/Make_Installable.bat', '22cb2aa8448acf0f78d614dc2d90b668ca5ed67d'),
                  ('a_p_r_i_r_DEV/Create_Tree.bat', 'dba9eddbe00b3de5a4101100662dcbc3288c9352'),
                  ('a_p_r_i_r_DEV/create_venv.bat', 'a62bbd1c3f8805362e90b9d79f98615d13a31326'),
                  ('a_p_r_i_r_DEV/install_upgrade_dependencies_into_venv.bat',
                   '73a484a927e2785a1c45bf614f054f61f722c99f'),
                  ('a_p_r_i_r_DEV/src/research_command.py', 'c36d32acd26680dbcf5b8a0f629287dd270c8ba9'),
                  ('a_p_r_i_r_DEV/deploy/dev_command.py', '21aeba0dc72bc43bf988e7d3118ca6cf1b67f5ef'),
                  ('a_p_r_i_r_DEV/src/research/work_pool.py', '9e03b0a20dcb852bb9c364b5173b3bc55fe86808'),
                  ('CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/REHEARSAL_HELPER.py',
                   'cff66cf905ced8e8ecc011a8b870c1d39ef00b58'),
                  ('CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T042_gate.py',
                   '40cad7c5a9c31e1f98e6a2a7f4fef330642a9a74'),
                  ('CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T038_gate.py', None))
DEV_COMMIT = 'b133e8d75bd1b6c491502dc6c61f03767793482c'     # the living system as the reviewer passed it
HELPER = r'E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE' \
         r'\inbox\REHEARSAL_HELPER.py'

# A tree's Python, asked where it lives (ASCII, escaped), its version and how many packages it holds (no pip).
INFO = ('-I -B -c "import sys, importlib.metadata as m; print(\'prefix\', ascii(sys.prefix)); '
        'print(\'version\', sys.version.split()[0]); print(\'packages\', len(list(m.distributions())))"')

# The wrapper. Each case is one command, named in TASK_T038.md with its arguments (rulebook 7(c)).
CASES = (
    ('r1', r'call "%HERE%s38_DEV\Run_Research.bat" --no-update'),
    ('p1', r'call "%HERE%s38_DEV\Run_Reports.bat" LAST'),
    ('i1', r'call "%HERE%s38_DEV\Install.bat" QA --show'),
    ('r2', r'call "%HERE%s38_DEV\Run_Research.bat" --no-update'),
    ('p2', r'call "%HERE%s38_DEV\Run_Reports.bat" LAST'),
    ('i2', r'call "%HERE%s38_DEV\Install.bat" QA --show'),
    ('venv_dev_1', r'call "%HERE%s38_DEV\create_venv.bat"'),
    ('venv_dev_2', r'call "%HERE%s38_DEV\install_upgrade_dependencies_into_venv.bat" INSTALL'),
    ('info_dev', r'"%HERE%s38_DEV\.venv\Scripts\python.exe" ' + INFO),
    ('invented', r'"%HERE%s38_DEV\.venv\Scripts\python.exe" -I -B "' + HELPER + r'" invented "%HERE%s38_DEV" 115'),
    ('r3', r'call "%HERE%s38_DEV\Run_Research.bat" --no-update'),
    ('p3', r'call "%HERE%s38_DEV\Run_Reports.bat" LAST'),
    ('m1', r'call "%HERE%s38_DEV\Make_Installable.bat" ALL INFRA'),
    ('c1', r'call "%HERE%s38_DEV\Create_Tree.bat" QA'),
    ('venv_qa_1', r'call "%HERE%s38_QA\create_venv.bat"'),
    ('venv_qa_2', r'call "%HERE%s38_QA\install_upgrade_dependencies_into_venv.bat" INSTALL'),
    ('info_qa', r'"%HERE%s38_QA\.venv\Scripts\python.exe" ' + INFO),
    ('q1', r'call "%HERE%s38_QA\Run_Research.bat" --no-update'),
    ('m2', r'call "%HERE%s38_DEV\Make_Installable.bat" E_002/RECUR_MEDIAN_ALL_V1'),
    ('i3s', r'call "%HERE%s38_DEV\Install.bat" QA --show'),
    ('i3', r'call "%HERE%s38_DEV\Install.bat" QA'),
)


def wrapper_text() -> str:
    """launch.cmd, ASCII, CRLF. `%~1` names the case; its two outputs and its exit code go to out\\<case>_*.txt."""
    lines = ['@echo off', 'setlocal DisableDelayedExpansion',
             'rem TASK_T038 part A: written by TASK_T038_gate.py prepare. ASCII only. Runs the one command its first',
             'rem word names, with CMD\'s own redirection, from the one folder Pr*fung beside this file.',
             'set "TASK=%~dp0"', 'set "HERE="', 'for /d %%D in ("%TASK%Pr*fung") do set "HERE=%%~fD\\"',
             'if not defined HERE goto no_folder', 'set "OUT=%TASK%out\\%~1"', 'set "VIRTUAL_ENV="',
             'set "TMP=%TASK%tmp"', 'set "TEMP=%TASK%tmp"', 'set "PIP_CACHE_DIR=%TASK%pip_cache"',
             'if exist "%OUT%_exit.txt" goto ran_before', 'goto case_%~1']
    for case, command in CASES:
        lines += [f':case_{case}', f'{command} > "%OUT%_stdout.txt" 2> "%OUT%_stderr.txt"', 'goto done']
    lines += [':done', 'set "CODE=%ERRORLEVEL%"', '> "%OUT%_exit.txt" echo %CODE%', 'echo EXIT %CODE%',
              'exit /b %CODE%', ':no_folder', 'echo STOP: no folder Pr*fung beside launch.cmd', 'exit /b 9',
              ':ran_before', 'echo STOP: the case %~1 has run before: nothing was run', 'exit /b 9']
    for line in lines:
        assert line.isascii(), line
    return '\r\n'.join(lines) + '\r\n'


class NotAsExpected(Exception):
    """A check found something other than what the task expects."""


def tree(task: Path, role: str) -> Path:
    return helper.inside_scratch(task / FOLDER / f'{STEM}_{role}')


def repository(task: Path) -> None:
    """repository.txt (step 4) against EXPECTED_BLOBS and DEV_COMMIT, line by line."""
    task = helper.inside_scratch(task)
    text = (task / 'repository.txt').read_text(encoding='ascii')
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    want = [blob or gate42.git_blob(Path(__file__).read_bytes()) for _, blob in EXPECTED_BLOBS] + [DEV_COMMIT]
    wrong = [EXPECTED_BLOBS[index][0] if index < len(EXPECTED_BLOBS) else 'the last commit of a_p_r_i_r_DEV'
             for index, line in enumerate(want) if index >= len(lines) or lines[index] != line]
    print(f'repository.txt: {len(lines)} lines (want {len(want)}); not as reviewed: {wrong}')
    if len(lines) != len(want) or wrong:
        raise NotAsExpected('the blobs or the commit are not as reviewed')
    print('REPOSITORY PASS')


def prepare(task: Path) -> None:
    task = helper.inside_scratch(task)
    if not task.is_dir():
        raise NotAsExpected(f'{task} is not there: step 3 makes it.')
    made = task / FOLDER
    if made.exists():
        raise NotAsExpected(f'{made} exists already: nothing was made.')
    for folder in (made, task / 'out', task / 'tmp', task / 'pip_cache'):
        folder.mkdir()
    found = [path.name for path in task.iterdir() if path.is_dir() and path.name.startswith('Pr')]
    print(f'folder made: {made}')
    print(f'its name, by code point: {" ".join(f"U+{ord(c):04X}" for c in found[0])}; as UTF-8 bytes: '
          f'{found[0].encode("utf-8").hex(" ")}; folders beginning Pr: {len(found)}')
    if found != [FOLDER]:
        raise NotAsExpected('the folder is not named exactly P r U+00FC f u n g, or there is more than one')
    data = wrapper_text().encode('ascii')
    (task / 'launch.cmd').write_bytes(data)
    if (task / 'launch.cmd').read_bytes() != data:
        raise NotAsExpected('launch.cmd does not read back as written')
    print(f'launch.cmd: {len(data)} bytes, ASCII, CRLF, {len(CASES)} cases; SHA-256 '
          f'{hashlib.sha256(data).hexdigest()}')
    print('PREPARED')


def copy(repository: Path, file_list: Path, task: Path) -> None:
    helper.copy_dev(repository, file_list, tree(helper.inside_scratch(task), 'DEV'), FAMILIES)


def settings_lines(task: Path, role: str, workers: int | None) -> list:
    folder = task / FOLDER
    lines = ['[environment]', f'role = {role}'] + ([f'workers = {workers}', 'spread = auto'] if workers else [])
    for name in helper.ROLES:
        lines += [f'[{name}]', f'tree_root = {helper.inside_scratch(folder / f"{STEM}_{name}")}',
                  f'backup_root = {helper.inside_scratch(folder / helper.BACKUPS_FOLDER / name)}']
    return lines


def settings(task: Path, role: str, workers: int) -> None:
    task = helper.inside_scratch(task)
    where = tree(task, role)
    file = where / 'ENVIRONMENT.ini'
    if role == 'DEV':
        if file.exists():
            raise NotAsExpected(f'{file} exists already: nothing written')
    else:
        created = ['; The settings of this tree (the simple scheme v0.2, section 3.1). Written by Create_Tree.bat in '
                   'DEV.', '; The same form in every tree; only the role differs. Never copy this file into another '
                   'tree.'] + settings_lines(task, role, None)
        if not file.is_file() or file.read_bytes() != ('\r\n'.join(created) + '\r\n').encode('utf-8'):
            raise NotAsExpected(f'{file} is not exactly what Create_Tree.bat writes for these places: nothing written')
    lines = settings_lines(task, role, workers)
    data = ('\r\n'.join(lines) + '\r\n').encode('utf-8')
    file.write_bytes(data)
    if file.read_bytes() != data:
        raise NotAsExpected(f'{file} does not read back as written')
    print('\n'.join(lines))
    print(f'{len(lines)} lines, UTF-8 without a signature, CRLF, read back the same; every path above lies under '
          f'{helper.SCRATCH_ROOT}')
    sys.path[:0] = [str(where / 'src'), str(where / 'src' / 'methods')]
    from research import settings as tree_settings
    read = tree_settings.read_settings(where, role)
    print(f'read by the tree\'s own settings module: role {read.role}; workers {read.workers}; spread {read.spread}; '
          f'origins {read.origins()}; tree {read.tree_root}')
    if (read.role, read.workers, read.spread, read.origins()) != (role, workers, 'auto', ('from ENVIRONMENT.ini',
                                                                                         'from ENVIRONMENT.ini')):
        raise NotAsExpected('the tree does not read the settings as written')
    print('SETTINGS PASS')


def plant_edit(task: Path) -> None:
    helper.plant_edit(tree(helper.inside_scratch(task), 'DEV').joinpath(*EDITED))


def text_faults(data: bytes) -> list:
    """Why bytes are not the project's text on a Windows stream: [] if none."""
    faults = []
    if data.startswith(b'\xef\xbb\xbf'):
        faults.append('a UTF-8 signature')
    if b'\x00' in data:
        faults.append('a NUL byte')
    try:
        data.decode('utf-8')
    except UnicodeDecodeError as fault:
        faults.append(f'not UTF-8 at byte {fault.start + 1}')
    if b'\r\r\n' in data:
        faults.append('CR CR LF')
    if data.replace(b'\r\n', b'').count(b'\n') or data.replace(b'\r\n', b'').count(b'\r'):
        faults.append('a line not ending CRLF')
    if data and not data.endswith(b'\r\n'):
        faults.append('the last line not ending CRLF')
    return faults


def check_out(task: Path, case: str, refused: str | None, applied: int | None) -> None:
    task = helper.inside_scratch(task)
    out = task / 'out'
    stdout, stderr = (out / f'{case}_stdout.txt').read_bytes(), (out / f'{case}_stderr.txt').read_bytes()
    code = (out / f'{case}_exit.txt').read_bytes().strip()
    problems = []
    print(f'{case}: exit code {code.decode("ascii", "replace")}; standard output {len(stdout)} bytes, '
          f'{stdout.count(b"\r\n")} lines; standard error {len(stderr)} bytes, {stderr.count(b"\r\n")} lines')
    for name, data in (('standard output', stdout), ('standard error', stderr)):
        faults = text_faults(data)
        print(f'{case} {name} as bytes: {"; ".join(faults) or "UTF-8, no signature, no NUL, every line CRLF"}')
        if faults:
            problems.append(f'{name}: {"; ".join(faults)}')
    if refused:
        why = REFUSED_SETTINGS if case[0] in 'rpi' and case[1] == '1' else REFUSED_VENV
        want = why.rstrip(' ').encode('ascii')
        line = stderr[:-2].rstrip(b' ') if stderr.endswith(b'\r\n') else stderr
        print(f'{case}: the refusal line: {stderr.decode("utf-8", "replace").strip()}')
        if code != b'2' or stdout or line != want or stderr.count(b'\r\n') != 1:
            problems.append(f'the refusal (want exit 2, nothing on standard output, and exactly one line, '
                            f'"{why.strip()}" (CMD\'s echo may keep the space before its redirection))')
    else:
        holds = FOLDER_UTF8 in stdout
        escaped = b'\\xfc' in stdout or b'\\u00fc' in stdout
        print(f'{case}: standard output names the tree\'s folder in UTF-8 ({FOLDER_UTF8.hex(" ")}): '
              f'{"yes" if holds else "NO"}; an escaped character: {"YES" if escaped else "no"}')
        if code != b'0' or stderr or not holds or escaped:
            problems.append('the run (want exit 0, standard error empty, the folder in UTF-8, nothing escaped)')
        if applied:
            try:
                gate42.check_applied(out / f'{case}_stdout.txt', applied)
            except gate42.NotAsExpected as reason:
                problems.append(str(reason))
    if problems:
        for problem in problems:
            print(f'NOT SHOWN: {problem}')
        print('OUTPUT CHECK: FAIL')
        raise NotAsExpected(f'the case {case} is not as required')
    print('OUTPUT CHECK: PASS')


def locks(task: Path) -> list:
    return sorted(str(path) for path in helper.inside_scratch(task).rglob('TREE.lock'))


def check_install(task: Path) -> None:
    task = helper.inside_scratch(task)
    dev, qa = tree(task, 'DEV'), tree(task, 'QA')
    text = (task / 'out' / 'i3_stdout.txt').read_bytes().decode('utf-8', 'replace').replace('\r\n', '\n')
    lines = text.split('\n')
    problems = []
    want = [f'INSTALL from DEV ({dev}) into the QA tree ({qa}):',
            '  replace: E_002/RECUR_MEDIAN_ALL_V1 (its results in the QA tree are made again)',
            f'Backup made of the QA tree: {task / FOLDER / helper.BACKUPS_FOLDER / "QA" / "QA_"}',
            'Installed into the QA tree: 0 infrastructure files, 1 methods.',
            'Now the QA tree\'s own research job (results updater left out), under the lock held:',
            ('RESEARCH JOB - START - ', f' - the QA tree at {qa}'),
            'REBUILT (said again): POWERBALL: E_002/RECUR_MEDIAN_ALL_V1: ',
            'REBUILT (said again): OZLOTTO: E_002/RECUR_MEDIAN_ALL_V1: ',
            'The job finished.',
            'Install finished: the QA tree has the software and its results are up to date with it.']
    place = -1
    for words in want:
        parts = words if isinstance(words, tuple) else (words,)
        found = next((index for index in range(place + 1, len(lines)) if all(part in lines[index] for part in parts)),
                     None)
        print(f'in order: {words!r}: {"line " + str(found + 1) if found is not None else "NOT FOUND"}')
        if found is None:
            problems.append(f'the line holding {words!r}, after the one before it')
        else:
            place = found
    code = (task / 'out' / 'i3_exit.txt').read_bytes().strip()
    print(f'i3: exit code {code.decode("ascii", "replace")}')
    if code != b'0':
        problems.append('the install\'s exit code (want 0)')
    try:
        gate42.check_applied(task / 'out' / 'i3_stdout.txt', WORKERS)
    except gate42.NotAsExpected as reason:
        problems.append(str(reason))
    log = (qa / 'records' / 'JOB_LOG.jsonl').read_bytes().decode('utf-8').strip().split('\n')
    last = json.loads(log[-1])
    record = last.get('workers_placement', {})
    applied = record.get('applied', [])
    print(f'the QA job log: {len(log)} lines; the last: workers_line {record.get("workers_line", "")[:72]!r}...; '
          f'complete {record.get("complete")}; applied {len(applied)} line(s); entries '
          f'{len(record.get("entries", []))}')
    if (not record.get('workers_line', '').startswith(f'WORKERS: {WORKERS} (from ENVIRONMENT.ini); spread = auto '
                                                      f'(from ENVIRONMENT.ini); job process ')
            or record.get('complete') is not True or len(applied) != 1
            or not applied[0].startswith(f'APPLIED: {WORKERS} of {WORKERS} workers VERIFIED on their planned cores '
                                         f'(processes ')
            or len(record.get('entries', [])) != WORKERS):
        problems.append(f'the QA job log\'s last record (want {WORKERS} workers, spread auto, both from '
                        f'ENVIRONMENT.ini, complete, one APPLIED line of {WORKERS} VERIFIED, {WORKERS} entries)')
    kept = (qa / 'ENVIRONMENT.ini').read_bytes() == ('\r\n'.join(settings_lines(task, 'QA', WORKERS)) + '\r\n').encode()
    print(f'the QA tree\'s settings file as its settings step wrote it: {"yes" if kept else "NO"}; its Python still '
          f'there: '
          f'{"yes" if (qa / ".venv" / "Scripts" / "python.exe").is_file() else "NO"}')
    if not kept or not (qa / '.venv' / 'Scripts' / 'python.exe').is_file():
        problems.append('the QA tree\'s own settings and Python left as they were')
    same = qa.joinpath(*EDITED).read_bytes() == dev.joinpath(*EDITED).read_bytes()
    print(f'the changed method in QA is DEV\'s, byte for byte: {"yes" if same else "NO"}')
    if not same:
        problems.append('the changed method was not installed')
    backups = sorted(path.name for path in (task / FOLDER / helper.BACKUPS_FOLDER / 'QA').glob('*_before_install.zip'))
    print(f'backups before the install: {backups}')
    if len(backups) != 1:
        problems.append('one backup before the install')
    left = locks(task)
    print(f'locks in the task folder: {left}')
    if left:
        problems.append('a lock was left')
    if problems:
        for problem in problems:
            print(f'NOT SHOWN: {problem}')
        print('INSTALL CHECK: FAIL')
        raise NotAsExpected('the install is not as required')
    print('INSTALL CHECK: PASS')


def main(arguments) -> int:
    parser = argparse.ArgumentParser(prog='TASK_T038_gate.py')
    commands = parser.add_subparsers(dest='command', required=True)
    for name in ('repository', 'prepare', 'plant-edit', 'check-install'):
        commands.add_parser(name).add_argument('task', type=Path)
    command = commands.add_parser('copy')
    command.add_argument('repository', type=Path)
    command.add_argument('file_list', type=Path)
    command.add_argument('task', type=Path)
    command = commands.add_parser('settings')
    command.add_argument('task', type=Path)
    command.add_argument('--role', choices=('DEV', 'QA'), required=True)
    command.add_argument('--workers', type=int, required=True)
    command = commands.add_parser('check-out')
    command.add_argument('task', type=Path)
    command.add_argument('case', choices=[case for case, _ in CASES])
    group = command.add_mutually_exclusive_group(required=True)
    group.add_argument('--refused', choices=sorted(LAUNCHERS))
    group.add_argument('--ran', action='store_true')
    command.add_argument('--applied', type=int)
    given = parser.parse_args(arguments)
    try:
        if given.command == 'repository':
            repository(given.task)
        elif given.command == 'prepare':
            prepare(given.task)
        elif given.command == 'copy':
            copy(given.repository, given.file_list, given.task)
        elif given.command == 'settings':
            settings(given.task, given.role, given.workers)
        elif given.command == 'plant-edit':
            plant_edit(given.task)
        elif given.command == 'check-out':
            check_out(given.task, given.case, given.refused, given.applied)
        else:
            check_install(given.task)
    except (NotAsExpected, gate42.NotAsExpected) as reason:
        print(f'STOP: {reason}')
        return 1
    except helper.Refused as refusal:
        print(f'STOP: refused: {refusal}')
        return 2
    except Exception:
        with open('gate_errors.txt', 'a', encoding='utf-8') as stream:
            stream.write(traceback.format_exc())
        print('STOP: an unexpected fault: its account is in gate_errors.txt in the working folder')
        return 2
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
