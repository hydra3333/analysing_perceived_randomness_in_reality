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
    repository <task folder>                  repository.txt (step 4) against the blobs reviewed and DEV's last commit
    prepare <task folder>                     the folder `Pr\\u00fcfung` (made by its code points), its `out` and
                                              `pip_cache` folders (`tmp` is step 3's), and launch.cmd; prints the
                                              wrapper's SHA-256
    copy <repository> <file list> <task folder>
                                              DEV's committed files (the method families E_001 and E_002 only, as
                                              TASK_T030) into the scratch tree s38_DEV, read back (REHEARSAL_HELPER);
                                              the tree's files kept for the refusals' check
    settings <task folder> --role DEV|QA --workers <n>
                                              the tree's ENVIRONMENT.ini, UTF-8 without a signature, CRLF, with
                                              `workers = <n>` and `spread = auto` (the owner's entry 768): for DEV
                                              only where none exists yet; for QA only where it is exactly what
                                              Create_Tree.bat writes; read back; read by the tree's own settings
    plant-edit <task folder>                  one comment line added to s38_DEV's E_002/RECUR_MEDIAN_ALL_V1 method
                                              (REHEARSAL_HELPER), so that there is a real change to install
    qa-snapshot <task folder>                 the QA tree's environment before the install (pyvenv.cfg's SHA-256,
                                              python.exe's size and time), for check-install
    check-out <task folder> <case> --refused <launcher> | --ran [--applied <n>]
                                              a launcher's kept outputs: the exit code; both files as bytes (UTF-8
                                              without a signature, no NUL, every line ending CRLF, no CR CR LF);
                                              --refused: the case must be the one planted for that launcher; exit 2,
                                              standard output empty, standard error exactly its one refusal line,
                                              and no file of the tree added, removed or changed; --ran: exit 0,
                                              standard error empty, the folder's UTF-8 bytes, nothing escaped, no
                                              failure line, and the case's own lines whole and in order (its start
                                              and end lines with the tree's full path); --applied: the start lines as
                                              TASK_T042's check-applied requires them; always: no lock left
    check-install <task folder>               the install's case `i3`: its lines whole and in order; the child's
                                              start lines (check-applied); the QA job log exactly two lines, the
                                              first job's (q1) and the child's (i3), each against its own printed
                                              start lines and its facts (finished, --no-update, QA, both games, what
                                              was rebuilt, 10 entries VERIFIED with the printed PIDs, masks as
                                              planned); the QA settings and environment untouched; the changed
                                              method installed over the old one the named backup holds; no lock
    Exit code: 0 PASS or done; 1 not as expected; 2 refused, or an unexpected fault (its account in
    gate_errors.txt in the working folder).

Which part of the design it carries out
    RAT-154 section 8.3 item 4 (T038), as narrowed by the owner's entries 777 and 778 and agreed in the reviewer's
    turn 56, with the corrections of its turn 59 (r1); TASK_T029 and TASK_T030's patterns; TASK_T042's check of the
    start lines; rulebook v0.10 section 2A.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import traceback
import zipfile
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
REFUSED_SETTINGS = ('REFUSED: ENVIRONMENT.ini is missing beside this launcher, so this folder is not a tree. In DEV, '
                    'copy ENVIRONMENT.example.ini to ENVIRONMENT.ini and check its paths. ')
REFUSED_VENV = ('REFUSED: this tree\'s Python, .venv\\Scripts\\python.exe beside this launcher, was not found. Build '
                'the tree\'s .venv first. ')
# Each refusal case: its launcher and the missing prerequisite it is planted for (steps 7 and 9).
REFUSALS = {'r1': ('Run_Research.bat', REFUSED_SETTINGS), 'p1': ('Run_Reports.bat', REFUSED_SETTINGS),
            'i1': ('Install.bat', REFUSED_SETTINGS), 'r2': ('Run_Research.bat', REFUSED_VENV),
            'p2': ('Run_Reports.bat', REFUSED_VENV), 'i2': ('Install.bat', REFUSED_VENV)}
# Lines that are never part of a successful run's standard output (at their start).
FAILURE_STARTS = ('STOP', 'REFUSED', 'WARNING', 'A STOP is a STOP', 'THE ', 'Traceback', 'NOT SHOWN')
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
                  ('CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T035_gate.py',
                   '9b7dfc9dcb1631d23c0b416564a8b0e3fc985de0'),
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
    ('info_qa2', r'"%HERE%s38_QA\.venv\Scripts\python.exe" ' + INFO),
    ('m2', r'call "%HERE%s38_DEV\Make_Installable.bat" E_002/RECUR_MEDIAN_ALL_V1'),
    ('i3s', r'call "%HERE%s38_DEV\Install.bat" QA --show'),
    ('i3', r'call "%HERE%s38_DEV\Install.bat" QA'),
)
CASE_NAMES = tuple(case for case, _ in CASES)


def wrapper_text() -> str:
    """launch.cmd, ASCII, CRLF. Started as `cmd.exe /d /c <launch.cmd> <case>`. It refuses before any write unless
    the case is one of CASE_NAMES, exactly one folder Pr*fung lies beside it, the working folder can be made this
    task's folder, and none of the case's three output files exists yet. The command's exit code is taken on the
    line after it; an exit code that cannot be written is a refusal (9), never a success."""
    lines = ['@echo off', 'setlocal DisableDelayedExpansion',
             'rem TASK_T038 part A: written by TASK_T038_gate.py prepare. ASCII only. Runs the one command its first',
             'rem word names, with CMD\'s own redirection, from the one folder Pr*fung beside this file.',
             'set "TASK=%~dp0"', 'set "CASE=%~1"', 'set "KNOWN="',
             'for %%C in (' + ' '.join(CASE_NAMES) + ') do if "%%C"=="%CASE%" '
             'set "KNOWN=1"',
             'if not defined KNOWN goto unknown_case', 'set "HERE="', 'set "FOUND=0"',
             'for /d %%D in ("%TASK%Pr*fung") do (set "HERE=%%~fD\\" & set /a FOUND+=1 >nul)',
             'if not "%FOUND%"=="1" goto no_folder', 'cd /d "%TASK%" || goto no_cd', 'set "OUT=%TASK%out\\%CASE%"',
             'if exist "%OUT%_stdout.txt" goto ran_before', 'if exist "%OUT%_stderr.txt" goto ran_before',
             'if exist "%OUT%_exit.txt" goto ran_before', 'set "VIRTUAL_ENV="', 'set "TMP=%TASK%tmp"',
             'set "TEMP=%TASK%tmp"', 'set "PIP_CACHE_DIR=%TASK%pip_cache"', 'goto case_%CASE%']
    for case, command in CASES:
        lines += [f':case_{case}', f'{command} > "%OUT%_stdout.txt" 2> "%OUT%_stderr.txt"', 'set "CODE=%ERRORLEVEL%"',
                  'goto done']
    lines += [':done', '> "%OUT%_exit.txt" echo %CODE%', 'if not exist "%OUT%_exit.txt" goto no_exit_file',
              'echo EXIT %CODE%', 'exit /b %CODE%',
              ':no_exit_file', 'echo STOP: the exit code %CODE% could not be written', 'exit /b 9',
              ':unknown_case', 'echo STOP: no such case: nothing was run', 'exit /b 9',
              ':no_folder', 'echo STOP: not exactly one folder Pr*fung beside launch.cmd: nothing was run',
              'exit /b 9', ':no_cd', 'echo STOP: the working folder could not be set: nothing was run', 'exit /b 9',
              ':ran_before', 'echo STOP: the case %CASE% has run before: nothing was run', 'exit /b 9']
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
    if not (task / 'tmp').is_dir():
        raise NotAsExpected(f'{task / "tmp"} is not there: step 3 makes it.')
    for folder in (made, task / 'out', task / 'pip_cache'):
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


def tree_files(where: Path) -> dict:
    """{relative path: [size, modification time in nanoseconds]} of every file of a tree (names and details only)."""
    return {path.relative_to(where).as_posix(): [path.stat().st_size, path.stat().st_mtime_ns]
            for path in sorted(where.rglob('*')) if path.is_file()}


def keep_tree_files(task: Path) -> None:
    """The scratch DEV tree's files now, kept for the refusals' check (steps 6 and 8)."""
    found = tree_files(tree(task, 'DEV'))
    (task / 'tree_files.json').write_text(json.dumps(found, sort_keys=True) + '\n', encoding='utf-8')
    print(f'the scratch DEV tree\'s files kept for the refusals\' check: {len(found)}')


def copy(repository: Path, file_list: Path, task: Path) -> None:
    task = helper.inside_scratch(task)
    helper.copy_dev(repository, file_list, tree(task, 'DEV'), FAMILIES)
    keep_tree_files(task)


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
    if role == 'DEV':
        keep_tree_files(task)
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


TIME = r'\d{4}-\d\d-\d\d \d\d:\d\d'


def expected_lines(task: Path, case: str) -> list:
    """For a successful case: the regular expressions that must each match one whole line of its standard output,
    in this order (the start line and the end line with the tree's full path; the fixed lines exactly)."""
    dev, qa = re.escape(str(tree(task, 'DEV'))), re.escape(str(tree(task, 'QA')))
    about = re.escape('About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)')
    research = lambda where, role: [rf'RESEARCH JOB - START - {TIME} - the {role} tree at {where}', about,  # noqa
                                    r'WORKERS: .*', r'AVAILABLE: .*', r'REQUESTED: .*', r'APPLIED: .*',
                                    rf'RESEARCH JOB - END - {TIME} - the {role} tree at {where}',
                                    re.escape('The job finished.')]
    return {'r3': research(dev, 'DEV'), 'q1': research(qa, 'QA'),
            'p3': [rf'REPORTS - START - {TIME} - the DEV tree at {dev} - LAST', r'WORKERS: .*', r'AVAILABLE: .*',
                   r'REQUESTED: .*', r'APPLIED: .*',
                   rf'REPORTS - END - {TIME} - every report asked for is made and current\.'],
            'c1': [rf'CREATE the QA tree at {qa}, from DEV \({dev}\):',
                   re.escape("  copied: the infrastructure and 4 methods (75 files), and DEV's accepted results (4 "
                             "files). The settings file was written last."), r'The QA tree is created\. .*'],
            'i3s': [rf'INSTALL from DEV \({dev}\) into the QA tree \({qa}\):',
                    re.escape('  replace: E_002/RECUR_MEDIAN_ALL_V1 (its results in the QA tree are made again)'),
                    re.escape('--show: nothing was changed.')],
            'i3': install_lines(task)}.get(case, [])


def install_lines(task: Path) -> list:
    """The install's lines that must appear, whole and in this order (check-install; case i3)."""
    dev, qa = re.escape(str(tree(task, 'DEV'))), re.escape(str(tree(task, 'QA')))
    backups = re.escape(str(task / FOLDER / helper.BACKUPS_FOLDER / 'QA' / 'QA_'))
    rebuilt = 'REBUILT (said again): {}: E_002/RECUR_MEDIAN_ALL_V1: its stored results were made by other files than ' \
              'the method has now'
    return [rf'INSTALL from DEV \({dev}\) into the QA tree \({qa}\):',
            re.escape('  replace: E_002/RECUR_MEDIAN_ALL_V1 (its results in the QA tree are made again)'),
            rf'Backup made of the QA tree: {backups}\d{{8}}_\d{{6}}_before_install\.zip',
            re.escape('Installed into the QA tree: 0 infrastructure files, 1 methods.'),
            re.escape("Now the QA tree's own research job (results updater left out), under the lock held:"),
            rf'RESEARCH JOB - START - {TIME} - the QA tree at {qa}',
            re.escape('About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)'),
            r'WORKERS: .*', r'AVAILABLE: .*', r'REQUESTED: .*', r'APPLIED: .*',
            rf'RESEARCH JOB - END - {TIME} - the QA tree at {qa}',
            re.escape(rebuilt.format('POWERBALL')), re.escape(rebuilt.format('OZLOTTO')),
            re.escape('The job finished.'),
            re.escape('Install finished: the QA tree has the software and its results are up to date with it.')]


def in_order(lines: list, patterns: list, problems: list, what: str) -> None:
    """Each pattern must match a whole line, after the line the one before it matched."""
    place = -1
    for pattern in patterns:
        found = next((index for index in range(place + 1, len(lines)) if re.fullmatch(pattern, lines[index])), None)
        if found is None:
            print(f'{what}: NOT FOUND in order: {pattern}')
            problems.append(f'{what}: a whole line matching {pattern!r}, after the one before it')
        else:
            place = found
    print(f'{what}: {len(patterns)} lines checked whole, in order: '
          f'{"yes" if not any(p.startswith(what + ":") for p in problems) else "NO"}')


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
        planted = REFUSALS.get(case)
        if planted is None or planted[0] != refused:
            raise helper.Refused(f'the case {case} is not the refusal planted for {refused}')
        why = planted[1]
        line = stderr[:-2].rstrip(b' ') if stderr.endswith(b'\r\n') else stderr
        print(f'{case}: the refusal line: {stderr.decode("utf-8", "replace").strip()}')
        if code != b'2' or stdout or line != why.rstrip(' ').encode('ascii') or stderr.count(b'\r\n') != 1:
            problems.append(f'the refusal (want exit 2, nothing on standard output, and exactly one line, '
                            f'"{why.strip()}" (CMD\'s echo may keep the space before its redirection))')
        before = json.loads((task / 'tree_files.json').read_text(encoding='utf-8'))
        now = tree_files(tree(task, 'DEV'))
        changed = sorted(set(before) ^ set(now)) + sorted(name for name in before if name in now and
                                                           before[name] != now[name])
        print(f'{case}: the scratch DEV tree\'s files against those kept: {len(before)} then, {len(now)} now; '
              f'added, removed or changed: {changed}')
        if changed:
            problems.append('the refusal wrote, removed or changed a file of the tree')
    else:
        if case in REFUSALS:
            raise helper.Refused(f'the case {case} is a refusal: check it with --refused')
        text = stdout.decode('utf-8', 'replace').replace('\r\n', '\n')
        lines = text.split('\n')
        holds = FOLDER_UTF8 in stdout
        escaped = b'\\xfc' in stdout or b'\\u00fc' in stdout
        failing = [line for line in lines if line.startswith(FAILURE_STARTS)]
        print(f'{case}: standard output names the tree\'s folder in UTF-8 ({FOLDER_UTF8.hex(" ")}): '
              f'{"yes" if holds else "NO"}; an escaped character: {"YES" if escaped else "no"}; lines beginning '
              f'as a failure does: {len(failing)}')
        if code != b'0' or stderr or not holds or escaped or failing:
            problems.append('the run (want exit 0, standard error empty, the folder in UTF-8, nothing escaped, no '
                            'failure line)')
        in_order(lines, expected_lines(task, case), problems, case)
        if applied:
            try:
                gate42.check_applied(out / f'{case}_stdout.txt', applied)
            except gate42.NotAsExpected as reason:
                problems.append(str(reason))
    left = locks(task)
    print(f'locks in the task folder: {left}')
    if left:
        problems.append('a lock was left')
    if problems:
        for problem in problems:
            print(f'NOT SHOWN: {problem}')
        print('OUTPUT CHECK: FAIL')
        raise NotAsExpected(f'the case {case} is not as required')
    print('OUTPUT CHECK: PASS')


def locks(task: Path) -> list:
    return sorted(str(path) for path in helper.inside_scratch(task).rglob('TREE.lock'))


def venv_state(where: Path) -> dict:
    """A tree's own Python environment, by its configuration file's bytes and its interpreter's size and time."""
    venv = where / '.venv'
    python = venv / 'Scripts' / 'python.exe'
    return {'pyvenv.cfg': hashlib.sha256((venv / 'pyvenv.cfg').read_bytes()).hexdigest(),
            'python.exe': [python.stat().st_size, python.stat().st_mtime_ns]}


def qa_snapshot(task: Path) -> None:
    """The QA tree's environment before the install (step 18), kept for check-install."""
    task = helper.inside_scratch(task)
    state = venv_state(tree(task, 'QA'))
    (task / 'qa_venv_before.json').write_text(json.dumps(state, sort_keys=True) + '\n', encoding='utf-8')
    print(f'the QA tree\'s environment kept: pyvenv.cfg SHA-256 {state["pyvenv.cfg"][:16]}...; python.exe '
          f'{state["python.exe"][0]} bytes')
    print('SNAPSHOT MADE')


def console_start(task: Path, case: str) -> dict:
    """The four start lines a case printed, by their first word."""
    lines = (task / 'out' / f'{case}_stdout.txt').read_bytes().decode('utf-8').replace('\r\n', '\n').split('\n')
    return {head: [line for line in lines if line.startswith(head + ': ')] for head in
            ('WORKERS', 'AVAILABLE', 'REQUESTED', 'APPLIED')}


def check_record(record: dict, console: dict, role: str, where: Path, rebuilt: list, problems: list,
                 what: str) -> None:
    """One job-log line against the job's own console lines (cases q1 and i3)."""
    place = record.get('workers_placement', {})
    entries = place.get('entries', [])
    applied = place.get('applied', [])
    pids = []
    if len(console['APPLIED']) == 1:
        found = re.search(r'\(processes ([0-9 ]+)\)$', console['APPLIED'][0])
        pids = [int(pid) for pid in found.group(1).split()] if found else []
    facts = {
        'how finished': record.get('how') == 'finished',
        'no_update': record.get('no_update') is True,
        'role and tree': record.get('computed_in') == {'role': role, 'tree_root': str(where)},
        'games': record.get('games') == ['POWERBALL', 'OZLOTTO'],
        'rebuilt': record.get('rebuilt') == rebuilt,
        'failed and warnings none': record.get('failed') == [] and record.get('warnings') == [],
        'workers': record.get('workers') == WORKERS,
        'workers_line as printed': [place.get('workers_line')] == console['WORKERS'],
        'available as printed': [place.get('available')] == console['AVAILABLE'],
        'requested as printed': [place.get('requested')] == console['REQUESTED'],
        'applied as printed': ['APPLIED: ' + line for line in applied] == console['APPLIED'],
        'placed and complete': place.get('placed') is True and place.get('complete') is True,
        f'{WORKERS} entries, in worker order': [entry.get('worker') for entry in entries] ==
                                               list(range(1, WORKERS + 1)),
        'each entry VERIFIED, its PID as printed and its handle\'s': len(pids) == WORKERS and all(
            entry.get('verdict') == 'VERIFIED' and entry.get('pid') == pid and entry.get('handle_pid') == pid
            for entry, pid in zip(entries, pids)) and len(entries) == WORKERS,
        'each entry set accepted, its mask after as planned': all(
            entry.get('set') == 'accepted' and entry.get('planned') is not None
            and entry.get('mask_after') == entry.get('planned') for entry in entries) and len(entries) == WORKERS}
    for name, held in facts.items():
        print(f'{what}: {name}: {"yes" if held else "NO"}')
        if not held:
            problems.append(f'{what}: {name}')


def check_install(task: Path) -> None:
    task = helper.inside_scratch(task)
    dev, qa = tree(task, 'DEV'), tree(task, 'QA')
    problems = []
    text = (task / 'out' / 'i3_stdout.txt').read_bytes().decode('utf-8', 'replace').replace('\r\n', '\n')
    lines = text.split('\n')
    in_order(lines, install_lines(task), problems, 'i3')
    code = (task / 'out' / 'i3_exit.txt').read_bytes().strip()
    print(f'i3: exit code {code.decode("ascii", "replace")}')
    if code != b'0':
        problems.append('the install\'s exit code (want 0)')
    try:
        gate42.check_applied(task / 'out' / 'i3_stdout.txt', WORKERS)
    except gate42.NotAsExpected as reason:
        problems.append(str(reason))
    log = [json.loads(line) for line in
           (qa / 'records' / 'JOB_LOG.jsonl').read_bytes().decode('utf-8').strip().split('\n')]
    print(f'the QA job log: {len(log)} lines (want 2: the QA tree\'s first job, then the install\'s child job)')
    if len(log) != 2:
        problems.append('the QA job log holds exactly two lines')
    else:
        rebuilt = [f'{game}: E_002/RECUR_MEDIAN_ALL_V1: its stored results were made by other files than the method '
                   f'has now' for game in ('POWERBALL', 'OZLOTTO')]
        check_record(log[0], console_start(task, 'q1'), 'QA', qa, [], problems, 'QA log line 1 (q1)')
        check_record(log[1], console_start(task, 'i3'), 'QA', qa, rebuilt, problems, 'QA log line 2 (i3)')
    kept = (qa / 'ENVIRONMENT.ini').read_bytes() == ('\r\n'.join(settings_lines(task, 'QA', WORKERS)) + '\r\n').encode()
    before = json.loads((task / 'qa_venv_before.json').read_text(encoding='utf-8'))
    same_venv = venv_state(qa) == before
    print(f'the QA tree\'s settings file as its settings step wrote it: {"yes" if kept else "NO"}; its environment '
          f'as kept before the install: {"yes" if same_venv else "NO"}')
    if not kept or not same_venv:
        problems.append('the QA tree\'s own settings and environment left as they were')
    installed = qa.joinpath(*EDITED).read_bytes()
    same = installed == dev.joinpath(*EDITED).read_bytes()
    named = re.search(r'Backup made of the QA tree: (.*_before_install\.zip)$', text, re.M)
    backups = sorted((task / FOLDER / helper.BACKUPS_FOLDER / 'QA').glob('*_before_install.zip'))
    old = b''
    if named and len(backups) == 1 and str(backups[0]) == named.group(1):
        with zipfile.ZipFile(backups[0]) as archive:
            old = archive.read('/'.join(EDITED))
    print(f'the changed method in QA is DEV\'s, byte for byte: {"yes" if same else "NO"}; the backup the install '
          f'named is the one there: {"yes" if old else "NO"}; its method differs from the installed one: '
          f'{"yes" if old and old != installed else "NO"}')
    if not same or not old or old == installed:
        problems.append('the changed method installed over the old one, which the named backup holds')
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
    for name in ('repository', 'prepare', 'plant-edit', 'qa-snapshot', 'check-install'):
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
    command.add_argument('case', choices=CASE_NAMES)
    group = command.add_mutually_exclusive_group(required=True)
    group.add_argument('--refused', choices=sorted({launcher for launcher, _ in REFUSALS.values()}))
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
        elif given.command == 'qa-snapshot':
            qa_snapshot(given.task)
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
