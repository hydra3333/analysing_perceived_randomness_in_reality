"""The program of TASK_T053: the native Windows check of the results database's commands and of its delivery (R-052).

What this file is for
    R-052's stage 4 is coded and tested in the cloud, on Linux. This program gives the native evidence that the test
    suite cannot: the real BATs, started by cmd.exe as a command typed in a Command Prompt window, in scratch trees
    whose path has spaces in it, on invented results. It checks what is Windows' own: exit codes that reach CMD, a
    file held open by another program, the companion files of a database in use, a junction, a folder that may not be
    listed, names that differ only in case, the two shipped SQLite programs. It holds the three cases the reviewer
    added (section 3 of its recheck of 24 December 2026).

    Commands (the first word after the program's name; each is given the task's folder):
      settings <task folder> <role>  write the settings file of the scratch tree w_<role>, in full
      environment <task folder> <role>   build that tree's .venv with its own two environment scripts
      job <task folder>              invented results for the scratch DEV, then its Run_Research.bat --no-update
      release <task folder>          the cases R: DEV's two approvals, the two lists, the releases, the installs' pause
      deliver <task folder>          the cases D: installs, a withdrawal, a junction, a backup and a copy
      work <task folder>             the cases W: builds, questions, saves, memory, the shell, a script of one's own
    It prints every case's command, the lines it printed and its exit code, then CASE <name> PASS or NOT AS EXPECTED
    with each thing that was not so. It ends with DB CHECK PASS, or with STOP and the number of cases not as expected. A
    case that fails does not stop the ones after it, except where they need what it should have made.

    It never runs the results updater (every research job is started with --no-update, the installer's own too) or any
    command against a real tree; uses the network only through the environment scripts' package downloads; never ends a
    process; and writes only under D:\\DELETE_ME\\ (REHEARSAL_HELPER.inside_scratch refuses any other place).
    Exit code: 0 every case as expected; 1 not; 2 refused, or an unexpected fault.

Which part of the design it carries out
    exchange/Claude_R052_Stage_4_Build_Plan_20261224.md section 4; papers A section 12 and B section 13 (RAT-193);
    exchange/ChatGPT_R052_Stage_4_Slice_7_And_Delivery_Recheck_20261224.md section 3; the runner's rulebook v0.11
    section 2A.

Which of the project's own modules it uses
    REHEARSAL_HELPER (beside this file)    inside_scratch, Refused
    Nothing of the living system is imported: its commands are run as the owner runs them.

What uses it
    CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T053.md.
"""
from __future__ import annotations

import argparse
import contextlib
import csv
import hashlib
import json
import os
import re
import shutil
import sqlite3
import subprocess
import sys
import traceback
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))    # -I leaves the script's folder off the path
import REHEARSAL_HELPER as helper                           # noqa: E402  (after the path line above)

# Inside the task's folder: the folder of the scratch trees, whose name has a space, and what lies in it.
TREES = 'with spaces'
ROLES = ('DEV', 'QA', 'PROD')
# DB's files that this check reads or writes in a tree.
PROJECT_LIST, OWNER_LIST, GUIDE = 'DB_INSTALL_PROJECT.ini', 'DB_INSTALL_OWNER.ini', 'DB_README.md'
RECORD = 'records/INSTALLED_DB.json'
INFRA_FLAG, DB_FLAG = 'src/I_AM_INSTALLABLE', 'DB/system/I_AM_INSTALLABLE'
# A file of the owner's several folders deep, as the disk has it and in another case.
DEEP = 'my work/2026 notes/prize questions/first look.sql'
DEEP_OTHER_CASE = 'My Work/2026 NOTES/Prize Questions/First Look.SQL'
# A file the scratch DEV's project list names for a while, and then no longer.
OLD_TOOL = 'extra/old_tool.sql'
GAMES = ('POWERBALL', 'OZLOTTO')
# How many invented draws after each game's first: enough for every method and for the study that follows a job.
INVENTED_DRAWS = 110
# Variables of the Python this program runs on that a command typed in a window of its own would not have.
NOT_HANDED_ON = ('ERRORLEVEL', 'VIRTUAL_ENV', '__PYVENV_LAUNCHER__', 'PYTHONHOME', 'PYTHONPATH')


def without_the_user(text: str) -> str:
    """A text with the folder of the Windows user, whose name may be a person's, put as %USERPROFILE%: what this program
    prints goes into a report on GitHub."""
    profile = os.environ.get('USERPROFILE', '')
    return re.sub(re.escape(profile), '%USERPROFILE%', text, flags=re.IGNORECASE) if profile else text


class Check:
    """The cases of one command: what was run, and which cases were not as expected.

    folder: the task's folder.  trees: the folder of the scratch trees.  wrong: the names of the cases that failed."""

    def __init__(self, folder: Path):
        self.folder = helper.inside_scratch(folder)
        self.trees = self.folder / TREES
        self.wrong, self.count = [], 0

    def tree(self, role: str) -> Path:
        """A scratch tree's folder."""
        return self.trees / f'w_{role}'

    def typed(self, line: str, cwd: Path, given: str | None = None) -> tuple:
        """Run one line as it is typed in a Command Prompt window, and print it, its lines and its code. given: what is
        typed into it.  Returns (exit code, what it printed, its line ends as \\n)."""
        environment = {key: value for key, value in os.environ.items() if key.upper() not in NOT_HANDED_ON}
        done = subprocess.run(f'cmd.exe /d /s /c "{line}"', cwd=str(cwd), env=environment, stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT, input=(given or '').encode('ascii'))
        code = done.returncode if done.returncode < 2 ** 31 else done.returncode - 2 ** 32
        said = without_the_user(done.stdout.decode('utf-8', errors='replace').replace('\r\n', '\n'))
        print(f'  typed in {cwd}:')
        print(f'    {line}')
        for text in (given or '').splitlines():
            print(f'    then typed: {text}')
        for text in said.splitlines():
            print(f'  | {text}')
        print(f'  exit code: {code}')
        return code, said

    def run(self, faults: list, line: str, code: int, *said) -> str:
        """Type a line in the folder of the trees, and check its exit code and what it says. Returns the text."""
        return expect_said(faults, self.typed(line, self.trees), code, *said)

    @contextlib.contextmanager
    def case(self, name: str, shows: str):
        """One case: a list that is given what is not as expected, by `expect`; the verdict is printed at its end. A
        fault of the check itself is a case not as expected, with its words."""
        print(f'CASE {name}: {shows}')
        faults = []
        self.count += 1
        try:
            yield faults
        except (OSError, sqlite3.Error, ValueError, KeyError, IndexError, StopIteration) as fault:
            faults.append(without_the_user(f'the check itself met {type(fault).__name__}: {fault}'))
            print(without_the_user(traceback.format_exc()))
        for fault in faults:
            print(f'  > {fault}')
        print(f'  CASE {name} {"NOT AS EXPECTED" if faults else "PASS"}')
        self.wrong += [name] if faults else []

    def end(self) -> int:
        """Say how it came out. Returns the exit code."""
        if self.wrong:
            print(f'STOP: {len(self.wrong)} of {self.count} cases not as expected: {", ".join(self.wrong)}')
            return 1
        print(f'DB CHECK PASS: {self.count} cases, every one as expected')
        return 0


def expect(faults: list, words: str, true) -> None:
    """Add the words to a case's faults unless the thing is so."""
    if not true:
        faults.append(f'NOT SO: {words}')


def expect_said(faults: list, code_and_said: tuple, code: int, *words) -> str:
    """Check an exit code and that each of the words was printed, wherever its lines are broken. Returns the text."""
    got, said = code_and_said
    flowed = ' '.join(said.split())
    expect(faults, f'the exit code is {code} (it is {got})', got == code)
    for text in words:
        expect(faults, f'it says "{text}"', text in flowed)
    return flowed


def sha256(path: Path) -> str:
    """A file's SHA-256, or a word for a file that is not there."""
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else 'not there'


def write(path: Path, text: str) -> None:
    """Write a small text file of a scratch tree, CRLF, its folders made."""
    path = helper.inside_scratch(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.replace('\n', '\r\n').encode('ascii'))


def rows(path: Path, sql: str) -> list:
    """The rows of one question of a database file, opened read-only and closed again."""
    with contextlib.closing(sqlite3.connect(f'{path.resolve().as_uri()}?mode=ro', uri=True)) as database:
        return database.execute(sql).fetchall()


def newest(folder: Path, pattern: str) -> Path:
    """The file of a folder with the last name, of those that fit a pattern: every such name ends in its time."""
    return sorted(folder.glob(pattern))[-1]


# ---- The settings files. ----

def write_settings(folder: Path, role: str) -> None:
    """Write a scratch tree's ENVIRONMENT.ini in full: its role, its backup folder, this PC's name, two workers. The
    comment lines name the three scratch trees and their backup folders, as the rulebook's section 2A item 5 asks: since
    12 December 2026 the settings themselves name only the tree's own (a tree is the folder it lies in)."""
    trees = helper.inside_scratch(folder) / TREES
    lines = ['; Written by TASK_T053 for a scratch tree. The scratch trees and their backup folders:']
    for name in ROLES:
        lines += [f'; [{name}] tree_root = {trees / f"w_{name}"}',
                  f'; [{name}] backup_root = {trees / "backups" / name}']
    lines += ['[environment]', f'role = {role}', f'backup_root = {trees / "backups" / role}',
              f'pc = {os.environ.get("COMPUTERNAME", "")}', 'workers = 2']
    helper.inside_scratch(trees / 'backups' / role).mkdir(parents=True, exist_ok=True)
    (trees / f'w_{role}' / 'ENVIRONMENT.ini').write_bytes(('\r\n'.join(lines) + '\r\n').encode('ascii'))
    print('\n'.join(lines))
    print(f'every path above lies under {helper.SCRATCH_ROOT}')
    print('SETTINGS PASS')


# ---- What a scratch tree needs before the cases: its Python, and stored science. ----

def environment_cases(check: Check, role: str) -> None:
    """Build a scratch tree's .venv with its own two scripts, one after the other."""
    tree = check.tree(role)
    with check.case(f'E_{role}', f'the {role}\'s own two environment scripts make its Python') as faults:
        check.run(faults, f'"{tree / "create_venv.bat"}"', 0, '[VENV] SUCCESS')
        check.run(faults, f'"{tree / "install_upgrade_dependencies_into_venv.bat"}"', 0, '[DEPS] SUCCESS')


def job_cases(check: Check) -> None:
    """Invented results for both games, then the scratch DEV's research job, without the updater."""
    dev = check.tree('DEV')
    with check.case('J01', 'invented results, then the research job: the stored science a build reads') as faults:
        check.run(faults, f'"{dev / ".venv/Scripts/python.exe"}" -I -B "{helper.__file__}" invented "{dev}" '
                          f'{INVENTED_DRAWS}', 0, 'INVENTED RESULTS WRITTEN')
        check.run(faults, f'"{dev / "Run_Research.bat"}" --no-update', 0, 'The job finished.',
                  'every study switched on ended cleanly.')


# ---- The cases R: DEV's approvals, lists and releases. ----

def typed_path(path: str) -> str:
    """A path as Windows types it."""
    return path.replace('/', '\\')


def owner_list(dev: Path, *files, folders=()) -> None:
    """Write the owner's list of a scratch DEV."""
    write(dev / 'DB' / OWNER_LIST, '\n'.join(['[Folders]', *folders, '', '[Files]', *files, '']))


def change_project_list(dev: Path, add: bool) -> None:
    """Name the old tool on the scratch DEV's project list, or take it off."""
    path = dev / 'DB' / PROJECT_LIST
    text = path.read_bytes().decode('ascii')
    line = f'{OLD_TOOL}\r\n'
    changed = text.replace('[Files]\r\n', f'[Files]\r\n{line}') if add else text.replace(line, '')
    if changed == text or text.count('[Files]\r\n') != 1:
        raise ValueError(f'{path} is not in the form this check knows')
    path.write_bytes(changed.encode('ascii'))


def make_release(check: Check, faults: list, *words) -> Path:
    """Make_Release.bat in the scratch DEV, which must succeed; the release unpacked whole into a folder of its own.
    Returns the unpacked release's folder."""
    dev, transfer = check.tree('DEV'), check.trees / 'transfer'
    transfer.mkdir(exist_ok=True)
    check.run(faults, f'"{dev / "Make_Release.bat"}" "{transfer}"', 0, *words)
    zip_path = newest(transfer, 'RELEASE_*.zip')
    unpacked = transfer / f'unpacked_{zip_path.stem.split("_")[-1]}'
    with zipfile.ZipFile(zip_path) as archive:
        archive.extractall(unpacked)
    return next(path.parent for path in unpacked.rglob('Install_Release.bat'))


def db_names(release: Path) -> list:
    """The DB files that an unpacked release holds, as paths from DB."""
    folder = next(path for path in sorted(release.rglob('DB')) if path.is_dir())
    return sorted(path.relative_to(folder).as_posix() for path in folder.rglob('*') if path.is_file())


def release_cases(check: Check) -> None:
    """DEV's two approvals apart from each other, the lists as Windows sees names, and the first installs' pause."""
    dev = check.tree('DEV')
    flags = {}
    write(dev / 'DB' / OLD_TOOL, '-- a file the project list names for a while (TASK_T053)\nSELECT 1;\n')
    change_project_list(dev, add=True)
    with check.case('R01', 'the methods and the infrastructure are approved; the database software not yet') as faults:
        expect(faults, 'the copy came without an approval of DB', not (dev / DB_FLAG).exists())
        check.run(faults, f'"{dev / "Make_Installable.bat"}" ALL INFRA', 0)
        expect(faults, 'DB is still without an approval', not (dev / DB_FLAG).exists())
        flags['INFRA'] = sha256(dev / INFRA_FLAG)
    with check.case('R02', 'a release is made without the database software, and says so') as faults:
        release = make_release(check, faults)
        expect(faults, 'the release holds no DB file', not list(release.rglob('DB_BUILD.bat')))
    with check.case('R03', 'the first approval of the database software, from a tree that never had one') as faults:
        check.run(faults, f'"{dev / "Make_Installable.bat"}" DB', 0)
        flags['DB'] = sha256(dev / DB_FLAG)
        expect(faults, 'DB now has an approval', flags['DB'] != 'not there')
        expect(faults, 'the infrastructure\'s approval is the same file', sha256(dev / INFRA_FLAG) == flags['INFRA'])
    with check.case('R04', 'an edit of the guide alone undoes DB\'s approval and not the infrastructure\'s') as faults:
        guide = dev / 'DB' / GUIDE
        guide.write_bytes(guide.read_bytes() + b'\r\nA line added by TASK_T053.\r\n')
        release = make_release(check, faults)
        expect(faults, 'the release holds no DB file', not list(release.rglob('DB_BUILD.bat')))
        check.run(faults, f'"{dev / "Make_Installable.bat"}" INFRA', 0, 'already flagged')
        expect(faults, 'the infrastructure\'s approval is the same file', sha256(dev / INFRA_FLAG) == flags['INFRA'])
        check.run(faults, f'"{dev / "Make_Installable.bat"}" DB', 0)
        expect(faults, 'DB\'s approval is a new one', sha256(dev / DB_FLAG) not in (flags['DB'], 'not there'))
        expect(faults, 'the infrastructure\'s approval is still the same file',
               sha256(dev / INFRA_FLAG) == flags['INFRA'])
    with check.case('R05', 'the reviewer\'s first case: a file of the owner\'s several folders deep. Listed twice, in '
                           'two cases, it is refused by its lines; by its folder and by itself, it travels '
                           'once') as faults:
        write(dev / 'DB' / DEEP, '-- the owner\'s, first version\nSELECT 1;\n')
        owner_list(dev, typed_path(DEEP), typed_path(DEEP_OTHER_CASE))
        check.run(faults, f'"{dev / "Make_Release.bat"}" "{check.trees / "transfer"}"', 2,
                    OWNER_LIST, 'names are compared without regard to case')
        owner_list(dev, typed_path(DEEP), folders=(typed_path(DEEP_OTHER_CASE.split('/')[0]),))
        release = make_release(check, faults)
        his = [name for name in db_names(release) if name.lower() == DEEP.lower()]
        expect(faults, f'the release holds it once (it holds {his})', len(his) == 1)
        expect(faults, 'the release holds the project\'s software and the old tool',
               {'DB_BUILD.bat', 'system/tools/sqlite3.exe', OLD_TOOL} <= set(db_names(release)))
        expect(faults, 'no database is in it', not [name for name in db_names(release) if '.sqlite' in name])
        check.run(faults, f'"{release / "Install_Release.bat"}" --check', 0)
    with check.case('R06', 'a listed folder that may not be listed stops the release, and names it') as faults:
        closed = dev / 'DB' / 'closed folder'
        write(closed / 'inside.sql', 'SELECT 1;\n')
        owner_list(dev, typed_path(DEEP), folders=('closed folder',))
        who = '*S-1-1-0'            # everyone, by Windows' own number for it: no person's name is printed
        before = sorted((check.trees / 'transfer').glob('*.zip'))
        try:
            check.run(faults, f'icacls "{closed}" /deny "{who}:(RD)"', 0)
            got, said = check.typed(f'"{dev / "Make_Release.bat"}" "{check.trees / "transfer"}"', check.trees)
        finally:
            check.run(faults, f'icacls "{closed}" /remove:d "{who}"', 0)
        expect(faults, f'the release is refused (exit code {got})', got == 2)
        expect(faults, 'it names the list and the folder', OWNER_LIST in said and 'closed folder' in said)
        expect(faults, 'no release was made', sorted((check.trees / 'transfer').glob('*.zip')) == before)
        expect(faults, 'the folder can be listed again', [path.name for path in closed.iterdir()] == ['inside.sql'])
        owner_list(dev, typed_path(DEEP))
    with check.case('R07', 'the last release into two new trees: each pauses for its settings and Python') as faults:
        release = make_release(check, faults)
        (check.trees / 'the_release.txt').write_bytes(str(release).encode('ascii'))
        for role in ('QA', 'PROD'):
            check.tree(role).mkdir()
            check.run(faults, f'"{release / "Install_Release.bat"}" "{check.tree(role)}"', 6)
            expect(faults, f'nothing of DB is in the {role} yet', not (check.tree(role) / 'DB').exists())


# ---- The cases D: installs and a copy. ----

def record_of(tree: Path) -> dict:
    """A tree's record of its DB files."""
    return json.loads((tree / RECORD).read_bytes().decode('utf-8'))


def his_names(tree: Path) -> list:
    """The owner's files that a tree's record names."""
    return sorted(record_of(tree)['owner']['files'])


def install(check: Check, faults: list, release: Path, role: str, *words) -> str:
    """Install an unpacked release into a scratch tree, which must succeed. Returns what it said."""
    return check.run(faults, f'"{release / "Install_Release.bat"}" "{check.tree(role)}"', 0,
                       *words)


def deliver_cases(check: Check) -> None:
    """Installs into the QA and the PROD, the owner's list withdrawn and given again, a junction, and a copy."""
    dev, qa, prod = (check.tree(role) for role in ROLES)
    deep = qa / 'DB' / DEEP
    with check.case('D01', 'the same release again, the trees\' settings and Python made: both sets arrive') as faults:
        release = Path((check.trees / 'the_release.txt').read_bytes().decode('ascii'))
        for role in ('QA', 'PROD'):
            install(check, faults, release, role)
            expect(faults, f'the {role}\'s record names the owner\'s file once', his_names(check.tree(role)) == [DEEP])
            wrong = [name for name in db_names(release) if sha256(check.tree(role) / 'DB' / name)
                     != sha256(next(release.rglob('DB_BUILD.bat')).parent / name)]
            expect(faults, f'every DB file of the {role} is the release\'s (not: {wrong})', not wrong)
            shutil.copytree(dev / 'source_data', check.tree(role) / 'source_data', dirs_exist_ok=True)  # invented
    with check.case('D02', 'taken off the list: the QA\'s own copy, edited there, stays, and the record no longer '
                           'names it') as faults:
        write(deep, '-- edited in the QA\nSELECT 2;\n')
        mine = sha256(deep)
        owner_list(dev)
        install(check, faults, make_release(check, faults), 'QA', 'the file itself stays')
        expect(faults, 'the QA\'s copy is as it was edited', sha256(deep) == mine)
        expect(faults, 'the record names none of the owner\'s', his_names(qa) == [])
    with check.case('D03', 'listed again, in the other spelling: it replaces the QA\'s copy, recorded once') as faults:
        write(dev / 'DB' / DEEP, '-- the owner\'s, second version\nSELECT 3;\n')
        owner_list(dev, typed_path(DEEP_OTHER_CASE))
        install(check, faults, make_release(check, faults), 'QA')
        expect(faults, 'the QA\'s copy is DEV\'s', sha256(deep) == sha256(dev / 'DB' / DEEP))
        expect(faults, f'the record names it once ({his_names(qa)})', [name.lower() for name in his_names(qa)]
               == [DEEP.lower()])
        names = [path.name for path in deep.parent.iterdir()]
        expect(faults, f'one file lies there ({names})', len(names) == 1)
    with check.case('D04', 'a file the project no longer supplies, reached through a junction: nothing outside DB is '
                           'touched') as faults:
        outside = check.trees / 'outside DB'
        sentinel = outside / 'old_tool.sql'
        outside.mkdir()
        shutil.copyfile(qa / 'DB' / OLD_TOOL, sentinel)     # byte for byte the file the record gives
        before = sha256(sentinel)
        shutil.rmtree(qa / 'DB/extra')
        check.run(faults, f'mklink /J "{qa / "DB" / "extra"}" "{outside}"', 0)
        expect(faults, 'the junction leads there', (qa / 'DB' / OLD_TOOL).is_file())
        change_project_list(dev, add=False)
        check.run(faults, f'"{dev / "Make_Installable.bat"}" DB', 0)
        install(check, faults, make_release(check, faults), 'QA', f'left alone: {OLD_TOOL}')
        expect(faults, 'the file outside is there, unchanged', sha256(sentinel) == before)
        expect(faults, 'the record no longer names it', OLD_TOOL not in record_of(qa)['project']['files'])
        (qa / 'DB/extra').rmdir()                           # the junction itself, never what it leads to
        expect(faults, 'the junction is taken away, and the file outside is still there', sha256(sentinel) == before)
    with check.case('D05', 'the PROD is backed up, and its software copied into the QA') as faults:
        check.run(faults, f'"{prod / "Backup.bat"}"', 0)
        backup = newest(check.trees / 'backups/PROD', '*_on_demand.zip')
        copy_bat = next(newest(check.trees / 'transfer', 'unpacked_*').rglob('Copy_From_Backup.bat'))
        check.run(faults, f'"{copy_bat}" "{backup}" "{qa}" software --older', 0)
        theirs, ours = ([record_of(tree)[part]['files'] for part in ('project', 'owner')] for tree in (prod, qa))
        expect(faults, 'the QA\'s two sets are the PROD\'s', ours == theirs)
        expect(faults, 'its record names the backup', record_of(qa)['project']['copied_from_backup'] == backup.name)
        expect(faults, 'the owner\'s first version is in the QA', sha256(deep) == sha256(prod / 'DB' / DEEP))


# ---- The cases W: working in a database. ----

NOTES = 'SELECT note FROM my_notes ORDER BY rowid'
ADD_ONE = '"add one.sql"'


def work_cases(check: Check) -> None:
    """Builds, questions, saves, memory, the shell and a script, each through its own BAT, from a folder of its own."""
    db, mine = check.tree('DEV') / 'DB', check.trees / 'my own folder'
    mine.mkdir()

    def bat(faults: list, name: str, words: str, code: int, *said, given: str | None = None, role: str = 'DEV') -> str:
        """Run one of DB's launchers from that folder, and check its exit code and what it says."""
        return expect_said(faults, check.typed(f'"{check.tree(role) / "DB" / name}.bat" {words}', mine, given), code,
                           *said)

    def databases(game: str = 'POWERBALL') -> list:
        """The databases of a game in DEV's DB, the latest last."""
        return sorted(db.glob(f'DB_{game}_d*.sqlite'))

    with check.case('W01', 'both games are built') as faults:
        bat(faults, 'DB_BUILD', 'BOTH', 0)
        for game in GAMES:
            found = databases(game)
            expect(faults, f'there is one database of {game}, sound', len(found) == 1
                   and rows(found[0], 'PRAGMA integrity_check') == [('ok',)])
        loaded, = rows(databases()[-1], 'SELECT count(*) FROM report_coverage WHERE rcv_is_loaded')[0]
        expect(faults, f'ranking reports are loaded ({loaded})', loaded > 0)
    if not databases():
        raise ValueError('no database was built, and every case after this one works in one')
    first = databases()[0]
    with check.case('W02', 'a second build is a second file; the first is byte for byte as it was') as faults:
        before = sha256(first)
        bat(faults, 'DB_BUILD', 'POWERBALL', 0)
        expect(faults, 'there are two', len(databases()) == 2)
        expect(faults, 'the first is unchanged', sha256(first) == before)
    second = databases()[-1]
    with check.case('W03', 'asked by a game\'s name from another folder, and by a file\'s name in '
                           'either case') as faults:
        write(mine / 'one question.sql', 'SELECT count(*) AS draws FROM draw;\n')
        for name in ('POWERBALL', second.name, second.name.lower()):
            bat(faults, 'DB_QUERY', f'{name} "one question.sql"', 0, 'draws', 'accepted results matches',
                'science identity matches', 'report inventory matches', 'reporting part matches',
                'database software matches')
    with check.case('W04', 'exit codes 2 and 3 reach CMD, and nothing is kept') as faults:
        write(mine / 'faulty.sql', 'CREATE TABLE my_notes (note TEXT) STRICT;\nSELECT nothing_there FROM nowhere;\n')
        before = sha256(first)
        bat(faults, 'DB_QUERY', '"no such file.sqlite" "one question.sql"', 2)
        bat(faults, 'DB_QUERY', f'{first.name} faulty.sql', 3)
        expect(faults, 'the database is as it was', sha256(first) == before)
    with check.case('W05', 'the owner\'s own table is made in the file') as faults:
        write(mine / 'my notes.sql', 'CREATE TABLE my_notes (note TEXT NOT NULL) STRICT;\n'
                                     'INSERT INTO my_notes VALUES (\'the first\');\n')
        bat(faults, 'DB_QUERY', f'{first.name} "my notes.sql"', 0)
        expect(faults, 'it is there', rows(first, NOTES) == [('the first',)])
    with check.case('W06', 'the reviewer\'s second case: a CSV held open by another program, work in memory, --save-as '
                           'and one statement that returns rows: code 4, saved once') as faults:
        write(mine / 'add one.sql', 'INSERT INTO my_notes VALUES (\'the second\') RETURNING note;\n')
        held, new = mine / 'answer.csv', mine / 'saved from memory.sqlite'
        write(held, 'the earlier answer\n')
        earlier, before = sha256(held), sha256(first)
        with open(held, 'rb'):
            flowed = bat(faults, 'DB_QUERY', f'"{first}" {ADD_ONE} --csv answer.csv --memory --save-as "{new.name}"', 4,
                         'THE ANSWER IS NOT IN')
        waiting = [path for path in mine.iterdir() if path.name.startswith('answer.csv.')]
        expect(faults, f'one finished answer waits, and the screen names it ({[path.name for path in waiting]})',
               len(waiting) == 1 and waiting[0].name in flowed)
        for path in waiting:
            with open(path, encoding='utf-8', newline='') as file:
                expect(faults, 'it is whole', list(csv.reader(file)) == [['note'], ['the second']])
        expect(faults, 'the earlier CSV is as it was', sha256(held) == earlier)
        expect(faults, 'the new database holds the insertion once',
               rows(new, NOTES) == [('the first',), ('the second',)])
        expect(faults, 'the source holds none of it', sha256(first) == before)
    with check.case('W07', '--memory --save puts the work in the file\'s place; without it nothing is kept') as faults:
        before = sha256(first)
        bat(faults, 'DB_QUERY', f'"{first}" {ADD_ONE} --memory', 0, 'NOT KEPT')
        expect(faults, 'the file is as it was', sha256(first) == before)
        bat(faults, 'DB_QUERY', f'"{first}" {ADD_ONE} --memory --save', 0)
        expect(faults, 'now it holds the work', len(rows(first, NOTES)) == 2)
    with check.case('W08', '--memory --save while another program holds the file: a new file, the original '
                           'left') as faults:
        before, known = sha256(first), databases()
        with contextlib.closing(sqlite3.connect(first, isolation_level=None)) as other:
            other.execute('BEGIN')
            other.execute(NOTES).fetchall()
            bat(faults, 'DB_QUERY', f'"{first}" {ADD_ONE} --memory --save', 0, 'was NOT replaced')
            other.execute('ROLLBACK')
        made = [path for path in databases() if path not in known]
        expect(faults, 'the original is as it was', sha256(first) == before)
        expect(faults, 'one new file holds the work', len(made) == 1 and len(rows(made[0], NOTES)) == 3)
    with check.case('W09', 'the reviewer\'s third case: ALL from a database in WAL mode holds a committed row that '
                           'still lies in the companion file') as faults:
        copy, words = mine / 'a whole copy.sqlite', 'committed, and only in the companion file'
        alone, lone = check.trees / 'the main file alone', check.trees / 'the copy alone'
        alone.mkdir()
        lone.mkdir()
        with contextlib.closing(sqlite3.connect(second, isolation_level=None)) as other:
            expect(faults, 'the file is in WAL mode', other.execute('PRAGMA journal_mode = WAL').fetchone() == ('wal',))
            other.execute('PRAGMA wal_autocheckpoint = 0')
            other.execute('CREATE TABLE my_wal (note TEXT)')
            other.execute('INSERT INTO my_wal VALUES (?)', (words,))
            other.execute('BEGIN')
            other.execute("INSERT INTO my_wal VALUES ('not committed')")
            wal = second.with_name(second.name + '-wal')
            expect(faults, 'the companion file is there and holds something', wal.is_file() and wal.stat().st_size > 0)
            shutil.copyfile(second, alone / 'main.sqlite')
            bat(faults, 'DB_SAVE', f'"{second}" ALL "{copy.name}"', 0)
            other.execute('ROLLBACK')
        with contextlib.closing(sqlite3.connect(alone / 'main.sqlite')) as database:
            found, = database.execute("SELECT count(*) FROM sqlite_master WHERE name = 'my_wal'").fetchone()
        expect(faults, 'the main file by itself does not hold it', found == 0)
        shutil.copyfile(copy, lone / copy.name)
        expect(faults, 'the copy, opened by itself, holds it, and not what was never committed',
               rows(lone / copy.name, 'SELECT note FROM my_wal') == [(words,)])
        expect(faults, 'the copy is sound', rows(lone / copy.name, 'PRAGMA integrity_check') == [('ok',)])
    with check.case('W10', 'the owner\'s work is carried to a newer build, and the other two saves are made') as faults:
        bat(faults, 'DB_BUILD', 'POWERBALL', 0)
        third = databases()[-1]
        bat(faults, 'DB_SAVE', f'"{first}" MINE "my work.sql"', 0)
        bat(faults, 'DB_QUERY', f'{third.name} "my work.sql"', 0)
        expect(faults, 'the newer build holds it',
               len(rows(third, NOTES)) == 2 and rows(third, NOTES) == rows(first, NOTES))
        bat(faults, 'DB_SAVE', f'"{third}" SCHEMA "the schema.sql"', 0)
        bat(faults, 'DB_SAVE', f'"{third}" TABLE Draw draws.csv', 0)
        bat(faults, 'DB_SAVE', f'"{third}" TABLE draw draws.csv', 2, 'never written over')
    third = databases()[-1]
    with check.case('W11', 'the SQLite shell starts with foreign keys and recursive triggers on, and ends '
                           'by .quit') as faults:
        flowed = bat(faults, 'DB_OPEN', f'"{first}"', 0, 'foreign_keys', 'recursive_triggers', 'NULL',
                     'the shell has ended (exit code 0)',
                     given='SELECT count(*) AS notes, NULL AS no_value FROM my_notes;\nPRAGMA foreign_keys;\n'
                           'PRAGMA recursive_triggers;\n.quit\n')
        values = [word for word in flowed.split('foreign_keys')[-1].split() if word.isdigit()]
        expect(faults, f'both settings are 1 ({values[:2]})', values[:2] == ['1', '1'])
    with check.case('W12', 'example 12: the two SQLite programs called directly, by a BAT') as faults:
        example = db / 'examples' / '12_shell_and_sqldiff.bat'
        expect_said(faults, check.typed(f'"{example}" "{first}" "{third}"', mine), 0, 'ticket_result', 'bld_stamp')
        expect_said(faults, check.typed(f'"{example}" "{first}" "not there.sqlite"', mine), 2)
    with check.case('W13', 'a Python script of the owner\'s, its name with a space, with words and an exit code of its '
                           'own') as faults:
        write(mine / 'my script.py', 'import sys\nimport db_session\n'
              'database = db_session.connect(sys.argv[1], memory=True)\n'
              'print("notes:", database.execute("SELECT count(*) FROM my_notes").fetchone()[0], sys.argv[2])\n'
              'database.close()\nsys.exit(7)\n')
        bat(faults, 'DB_PYTHON', f'"my script.py" "{first}" "two words"', 7, 'notes: 2 two words')
    with check.case('W14', 'a launcher in a folder that is not a tree refuses with code 2') as faults:
        away = check.trees / 'not a tree'
        shutil.copytree(db, away / 'DB', ignore=shutil.ignore_patterns('*.sqlite*', '*.build_report.txt'))
        for name in ('DB_BUILD.bat', 'DB_QUERY.bat', 'DB_SAVE.bat', 'DB_OPEN.bat', 'DB_PYTHON.bat'):
            expect_said(faults, check.typed(f'"{away / "DB" / name}" POWERBALL', mine), 2, 'REFUSED: ENVIRONMENT.ini')
    with check.case('W15', 'the QA builds with the software it was sent') as faults:
        bat(faults, 'DB_BUILD', 'POWERBALL', 0, role='QA')
        found = newest(check.tree('QA') / 'DB', 'DB_POWERBALL_d*.sqlite')
        expect(faults, 'its database names the QA', rows(found, 'SELECT bld_tree_role FROM build') == [('QA',)])


def main(arguments) -> int:
    """Run one command. Returns the exit code."""
    parser = argparse.ArgumentParser(description='TASK_T053: the database commands on Windows, in scratch trees.')
    commands = parser.add_subparsers(dest='command', required=True)
    for name in ('settings', 'environment', 'job', 'release', 'deliver', 'work'):
        commands.add_parser(name).add_argument('folder', type=Path)
    for name in ('settings', 'environment'):
        commands.choices[name].add_argument('role', choices=ROLES)
    asked = parser.parse_args(arguments)
    try:
        if asked.command == 'settings':
            write_settings(asked.folder, asked.role)
            return 0
        check = Check(asked.folder)
        if asked.command == 'environment':
            environment_cases(check, asked.role)
            return check.end()
        {'job': job_cases, 'release': release_cases, 'deliver': deliver_cases,
         'work': work_cases}[asked.command](check)
        return check.end()
    except (helper.Refused, OSError, sqlite3.Error, ValueError) as fault:
        print(without_the_user(f'STOP: {type(fault).__name__}: {fault}\n{traceback.format_exc()}'))
        return 2


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='ascii', errors='replace', line_buffering=True)     # the report is plain ASCII
    sys.exit(main(sys.argv[1:]))
