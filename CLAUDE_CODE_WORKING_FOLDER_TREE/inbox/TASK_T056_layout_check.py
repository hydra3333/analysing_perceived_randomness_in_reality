"""The program of TASK_T056: the native Windows check of the regrouping (RAT-202, infrastructure apart from research).

What this file is for
    RAT-202 is coded and tested in the cloud, on Linux. This program gives the evidence that Linux cannot: the real
    BATs, started by cmd.exe as commands typed in a Command Prompt window, in scratch trees whose path has a space in it,
    on invented results. The software of the release of 28 December ("old", commit db9820c4, read from Git) meets the
    present one ("new"): DEV's pull, its job and its proof; an install that is stopped and finished; the old copier and
    the old installer on what is new; the owner's helpers 2a, 3 and 4 as stand-ins; and real junctions.

    Commands (the first word after the program's name; each is given the task's folder):
      software <task folder> <repository>   the old and the new software as two folders, and the old one as w_DEV
      settings <task folder> <role>         write the settings file of the scratch tree w_<role>, in full
      environment <task folder> <role>      build that tree's .venv with its own two environment scripts
      before <task folder>                  the cases O1 to O3: DEV with the old software, and its release
      today <task folder>                   the cases O4: the QA and the PROD of today, with work
      pull <task folder>                    the cases A: the new software arrives in DEV as a pull brings it
      receive <task folder> <repository>    the cases R: installs, copies and the helpers' stand-ins
      links <task folder>                   the cases L: junctions, a file in the way, a folder that may not be listed
      tests <task folder>                   the test files of TEST_FILES, one after the other, on the whole copy s_DEV
    It prints every case's command, the lines it printed and its exit code, then CASE <name> PASS or NOT AS EXPECTED
    with each thing that was not so. It ends with DB CHECK PASS (the words of TASK_T053's program, which it builds on),
    or with STOP and the number of cases not as expected. A line that begins SEEN: gives a fact and is no verdict.

    It never runs the results updater (every research job is started with --no-update, the installer's own too) or any
    command against a real tree; of the repository it reads files that Git has committed, and nothing else; it uses the
    network only through the environment scripts' package downloads; it never ends a process; and it writes only under
    D:\\DELETE_ME\\ (REHEARSAL_HELPER.inside_scratch refuses any other place).
    Exit code: 0 every case as expected; 1 not; 2 refused, or an unexpected fault.

Which part of the design it carries out
    exchange/Claude_Infrastructure_And_Research_Plan_v0_2_20261230.md sections 6, 7 and 10 (step 4); the reviewer's two
    build reviews of 31 December 2026; the runner's rulebook v0.14 section 2A.

Which of the project's own modules it uses
    REHEARSAL_HELPER (beside this file)          inside_scratch, copy_dev, run_tests, Refused
    TASK_T053_db_check (beside this file)        Check, expect, expect_said, make_release, newest, sha256, write_settings,
                                                 environment_cases: the way of typing a command and of judging a case
    Nothing of the living system is imported: its commands are run as the owner runs them.

What uses it
    CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T056.md.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
import traceback
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))    # -I leaves the script's folder off the path
import REHEARSAL_HELPER as helper                           # noqa: E402  (after the path line above)
import TASK_T053_db_check as before                         # noqa: E402

expect, sha256, newest = before.expect, before.sha256, before.newest

# The software of the release that QA, PROD and the i5 have today, RELEASE_3900X_20261228_182022.
OLD_COMMIT = 'db9820c4'
# The owner's own install list. He may have changed it on his PC, and it is his: the task's list of files leaves it out, and the
# scratch copies get it as committed.
HIS_LIST = 'DB/DB_INSTALL_OWNER.ini'
DEV_PREFIX = 'a_p_r_i_r_DEV/'
# The method families kept in the scratch trees: enough for every kind of file, and quick.
FAMILIES = ('E_001', 'E_002')
OLD, NEW = 'old software', 'new software'
GAMES = ('POWERBALL', 'OZLOTTO')
# What RAT-202 moved, as the old release has it; what came after that release and moved too; the two folders a new tree has.
OLD_PLACES = tuple(f'src/research/{name}.py' for name in ('settings', 'tree_lock', 'package_list', 'installed_record',
                                                          'backup')) + ('DB/system/db_times.py',)
MOVED = (*OLD_PLACES, 'src/research/db_record.py', 'src/research/backup_exclude.py')
GIVEN = ('infrastructure/shared', 'infrastructure/backup')
# The folders that an install and a copy of software replace, and some inside them: each in turn lies elsewhere.
PLACES = ('src', 'infrastructure', *GIVEN, 'src/reporting', 'src/updater', 'src/methods', 'src/methods/E_001',
          'infrastructure/shared/of_his_own')
OWNER_SCRIPTS = 'exchange/OWNER_SCRIPTS'
LOCK = 'records/TREE.lock'
# The test files run natively: those of the parts RAT-202 moved or changed whose work is with files and folders. The others
# it touched (the job, the reports, the study, the build of a database) are run by the real BATs in the cases.
TEST_FILES = ('infrastructure_folders', 'installed_record', 'identity', 'release', 'db_delivery', 'tree_commands',
              'command_start', 'job_under_lock', 'look_first', 'backup_exclude', 'compare_science', 'file_form')
# The words of a refusal, and the exit codes of a refusal, a pause and a failure after a change.
REFUSED, PAUSED, FAILED = 2, 6, 7
# The study E_68: where its reports lie, where the owner moves those made by the program of before the move, the one line of a
# report that may differ, and the words of a run in which both games were done.
E68, E68_BEFORE = 'results/studies/E_068', 'results/studies/E_068_before_RAT_202'
E68_PROGRAM = re.compile(rb'Study file study_e68\.py SHA-256: [0-9a-f]{64}')
E68_DONE = 'E_68 study finished: every game done or left as it was.'
WROTE = re.compile(r'(\w+): finished\..*?written: (\d+) forecasts, (\d+) scores')
NOTHING = {game: (0, 0) for game in GAMES}


# ---- The two softwares. ----

def git_show(repository: Path, name: str) -> bytes:
    """What `git show <name>` prints in the repository, for example of 'db9820c4:a_p_r_i_r_DEV/Backup.bat'. It reads and
    changes nothing."""
    return subprocess.run(['git', '-C', str(repository), 'show', name], capture_output=True, check=True,
                          env={**os.environ, 'GIT_OPTIONAL_LOCKS': '0'}).stdout


def files_of_commit(repository: Path, commit: str, folder: str) -> list:
    """Every file under a folder ('a_p_r_i_r_DEV/') as a commit has it, as paths from the repository."""
    found = []
    for name in git_show(repository, f'{commit}:{folder}').decode('utf-8').split('\n')[2:]:
        if name.endswith('/'):
            found += files_of_commit(repository, commit, folder + name)
        elif name:
            found.append(folder + name)
    return found


def is_kept(relative: str) -> bool:
    """Whether a file of a DEV goes into the scratch trees: every one but those of the method families left out."""
    parts = relative.split('/')
    return not (parts[:2] == ['src', 'methods'] and parts[2].startswith('E_') and parts[2] not in FAMILIES)


def make_software(folder: Path, repository: Path) -> int:
    """The two softwares: the old one read from Git at its commit, the new one copied from the repository's own files (which
    TASK_T056 step 1 has found to be as committed). Then the scratch DEV, w_DEV, with the old one."""
    task = helper.inside_scratch(folder)
    names = [name for name in files_of_commit(repository, OLD_COMMIT, DEV_PREFIX) if is_kept(name[len(DEV_PREFIX):])]
    for name in names:
        path = task / OLD / name[len(DEV_PREFIX):]
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(git_show(repository, f'{OLD_COMMIT}:{name}'))
    print(f'old software: {len(names)} files of {OLD_COMMIT}')
    helper.copy_dev(repository, task / 'files.txt', task / NEW, ','.join(FAMILIES))
    for copy in ('s_DEV', NEW):
        (task / copy / HIS_LIST).write_bytes(git_show(repository, f'HEAD:{DEV_PREFIX}{HIS_LIST}'))
    print(f'{HIS_LIST}: as committed, in both copies')
    old, new = (all((task / name / place).is_file() for place in there) for name, there in
                ((OLD, OLD_PLACES), (NEW, ('infrastructure/shared/settings.py', 'infrastructure/backup/backup.py'))))
    print(f'the old one has the old layout: {old}; the new one the new: {new}')
    shutil.copytree(task / OLD, task / before.TREES / 'w_DEV')
    print('SOFTWARE PASS' if old and new else 'STOP: a software is not what it should be')
    return 0 if old and new else 1


# ---- What a tree is and holds. ----

def is_old(tree: Path) -> bool:
    """Whether a tree has the old layout, whole, and nothing of the new."""
    return all((tree / name).is_file() for name in OLD_PLACES) and not (tree / 'infrastructure').exists()


def is_new(tree: Path) -> bool:
    """Whether a tree has the new layout and nothing of the old, nor DEV's two folders."""
    return (all((tree / name).is_dir() for name in GIVEN) and not any((tree / name).exists() for name in MOVED)
            and [path.name for path in sorted((tree / 'infrastructure').iterdir())] == ['backup', 'shared'])


def science(tree: Path) -> dict:
    """Every file of a tree's results that the science makes, by its content; the time and the PC in each line set apart, and
    the files that say when, or name the engine."""
    found = {}
    for path in sorted((tree / 'results/research').rglob('*')):
        relative = path.relative_to(tree).as_posix()
        if path.is_file() and path.name not in ('made_times.csv', 'INFRASTRUCTURE', 'SCIENCE_IDENTITY.json') \
                and '/reports/' not in relative:
            found[relative] = hashlib.sha256(re.sub(rb'"computed_in": ?\{[^}]*\}|"time": ?"[^"]*"', b'',
                                                    path.read_bytes())).hexdigest()
    return found


def contents(tree: Path) -> dict:
    """Every file of a tree but its .venv, by its bytes."""
    found = {}
    for current, folders, names in os.walk(tree):
        folders[:] = [name for name in folders if name != '.venv']
        for name in names:
            path = Path(current) / name
            found[path.relative_to(tree).as_posix()] = sha256(path)
    return found


def backups_of(check, role: str) -> list:
    """The names of a tree's backups."""
    return sorted(path.name for path in (check.trees / 'backups' / role).glob('*.zip'))


def work_of(said: str) -> dict:
    """What a job says it wrote for each game, for example {'POWERBALL': (0, 0), 'OZLOTTO': (0, 0)}."""
    return {game: (int(forecasts), int(scores)) for game, forecasts, scores in WROTE.findall(said)}


def the_release(check, which: str) -> Path:
    """The folder of an unpacked release, as `keep_release` noted it: 'old', 'without DB' or 'new'."""
    return Path((check.trees / f'the {which} release.txt').read_bytes().decode('ascii'))


def keep_release(check, faults: list, which: str, *words) -> Path:
    """Make a release in DEV, unpack it, and note its folder for the cases after."""
    time.sleep(1.1)                                     # a release's name carries its second, and is never used twice
    release = before.make_release(check, faults, *words)
    (check.trees / f'the {which} release.txt').write_bytes(str(release).encode('ascii'))
    return release


def install(check, faults: list, release: Path, tree: Path, code: int, *words, more: str = '') -> str:
    """Type Install_Release.bat of a release for a tree, and check its exit code and its words."""
    return check.run(faults, f'"{release / "Install_Release.bat"}" "{tree}"{more}', code, *words)


def copy(check, faults: list, release: Path, backup: Path, tree: Path, scope: str, code: int, *words) -> str:
    """Type Copy_From_Backup.bat of a release, and check its exit code and its words. scope: 'software', 'data', 'both',
    with the words after it."""
    return check.run(faults, f'"{release / "Copy_From_Backup.bat"}" "{backup}" "{tree}" {scope}', code, *words)


def job(check, faults: list, role: str, *words) -> dict:
    """Type a tree's Run_Research.bat --no-update, which must end cleanly. Returns what it wrote for each game."""
    return work_of(check.run(faults, f'"{check.tree(role) / "Run_Research.bat"}" --no-update', 0, *words))


def e68_reports(folder: Path) -> dict:
    """The reports of the study E_68 in a folder, by name: their bytes, the line that names the study's program made alike."""
    return {path.name: E68_PROGRAM.sub(b'(the program)', path.read_bytes()) for path in sorted(folder.glob('E68_STUDY_*_to_*'))}


def e68_moved_and_done(check, faults: list, tree: Path) -> None:
    """What the owner does once in every tree after the move: the study's earlier reports go into a folder of their own beside
    it, by the commands of his step sheet; the study then makes them again, and they are the same but for one line."""
    there, aside = (str(tree / place).replace('/', '\\') for place in (E68, E68_BEFORE))
    earlier = e68_reports(tree / E68)
    check.run(faults, f'md "{aside}"', 0)
    for game in GAMES:
        check.run(faults, f'move "{there}\\E68_STUDY_{game}_to_*.*" "{aside}\\"', 0)
    expect(faults, f'its {len(earlier)} earlier reports, and nothing else, were moved',
           len(earlier) == 4 and not e68_reports(tree / E68) and e68_reports(tree / E68_BEFORE) == earlier
           and (tree / E68 / 'E68_STUDY_LOG.txt').is_file())
    check.run(faults, f'"{tree / "Run_Studies.bat"}"', 0, E68_DONE)
    expect(faults, 'the new reports are the earlier ones, byte for byte but for the line that names the program',
           e68_reports(tree / E68) == earlier)


# ---- The cases O: as it is today. ----

def before_cases(check) -> None:
    """The old software alone: DEV's results and backup, its release, a QA and a PROD made from it, each with work."""
    dev = check.tree('DEV')
    with check.case('O1', 'DEV with the old software: invented results, its job, its backup') as faults:
        check.run(faults, f'"{dev / ".venv/Scripts/python.exe"}" -I -B "{helper.__file__}" invented "{dev}" '
                          f'{before.INVENTED_DRAWS}', 0, 'INVENTED RESULTS WRITTEN')
        wrote = job(check, faults, 'DEV')
        expect(faults, f'it wrote forecasts and scores in both games ({wrote})',
               set(wrote) == set(GAMES) and all(min(pair) > 0 for pair in wrote.values()))
        check.run(faults, f'"{dev / "Backup.bat"}"', 0)
        expect(faults, 'the backup for the proof is there', any(name.endswith('_on_demand.zip')
                                                                for name in backups_of(check, 'DEV')))
    with check.case('O2', 'the old software\'s three approvals and its release') as faults:
        check.run(faults, f'"{dev / "Make_Installable.bat"}" ALL INFRA DB', 0)
        keep_release(check, faults, 'old')
    with check.case('O3', 'the old release into two empty folders: each pauses for its settings and Python') as faults:
        for role in ('QA', 'PROD'):
            check.tree(role).mkdir()
            install(check, faults, the_release(check, 'old'), check.tree(role), PAUSED)


def today_cases(check) -> None:
    """The QA and the PROD of today, once their settings and Pythons are made: installed, with results, their jobs run."""
    dev = check.tree('DEV')
    for role in ('QA', 'PROD'):
        with check.case(f'O4_{role}', f'the {role} of today: installed, invented results, its job, its backup') as faults:
            tree = check.tree(role)
            install(check, faults, the_release(check, 'old'), tree, 0)
            shutil.copytree(dev / 'source_data', tree / 'source_data', dirs_exist_ok=True)        # invented
            job(check, faults, role)
            expect(faults, 'it has the old layout', is_old(tree))
            expect(faults, 'its results are DEV\'s', science(tree) == science(dev))
            expect(faults, 'its job made a backup', any(name.endswith('_after_job.zip') for name in backups_of(check, role)))
    (check.trees / 'the old backup.txt').write_bytes(
        str(newest(check.trees / 'backups/PROD', 'PROD_*_after_job.zip')).encode('ascii'))


# ---- The cases A: DEV's pull. ----

def pull_cases(check) -> None:
    """The new software in DEV as a pull brings it, then its job, its proof, the approvals and the releases."""
    dev, task = check.tree('DEV'), check.folder
    python = dev / '.venv/Scripts/python.exe'
    proof = newest(check.trees / 'backups/DEV', '*_on_demand.zip')
    with check.case('A1', 'the new software takes the old one\'s place; the job makes everything again, once') as faults:
        for path in sorted((task / OLD).rglob('*'), reverse=True):
            there = dev / path.relative_to(task / OLD)
            if path.is_file():
                there.unlink()
            elif not any(there.iterdir()):                  # Git, too, takes away a folder it has emptied
                there.rmdir()
        shutil.copytree(task / NEW, dev, dirs_exist_ok=True)
        left = [name for name in ('deploy', 'installer') if (dev / name).exists()]
        print(f'  SEEN: of the old folders these are left (with files that Git does not know): {left}')
        wrote = job(check, faults, 'DEV', 'WARNING: study E_68 did not end cleanly')     # until A5: its program has changed
        expect(faults, f'forecasts and scores were written in both games ({wrote})',
               set(wrote) == set(GAMES) and all(min(pair) > 0 for pair in wrote.values()))
    with check.case('A2', 'the project\'s own proof, against the backup made before: SAME') as faults:
        check.run(faults, f'"{python}" -I -B "{dev / "infrastructure/deploy/compare_science_with_backup.py"}" "{proof}"', 0,
                  'RESULT: SAME')
    with check.case('A3', 'the next job writes nothing; nor does the one after a change in infrastructure\\shared') as faults:
        wrote = job(check, faults, 'DEV')
        expect(faults, f'0 forecasts and 0 scores in both games ({wrote})', wrote == NOTHING)
        path = dev / 'infrastructure/shared/settings.py'
        good = path.read_bytes()
        path.write_bytes(good + b'# one line more, by TASK_T056\r\n')
        wrote = job(check, faults, 'DEV')
        path.write_bytes(good)
        expect(faults, f'0 and 0 again ({wrote})', wrote == NOTHING)
    with check.case('A4', 'the approvals and two releases: one before DB is approved, one that carries it') as faults:
        check.run(faults, f'"{dev / "Make_Installable.bat"}" ALL INFRA', 0)
        bare = keep_release(check, faults, 'without DB')
        expect(faults, 'the first holds no DB file', not list(bare.rglob('DB_BUILD.bat')))
        check.run(faults, f'"{dev / "Make_Installable.bat"}" DB', 0)
        whole = keep_release(check, faults, 'new')
        expect(faults, 'the second holds DB', bool(list(whole.rglob('DB_BUILD.bat'))))
        check.run(faults, f'"{whole / "Install_Release.bat"}" --check', 0)
        expect(faults, 'its tree holds the two folders of infrastructure and no other',
               sorted(path.name for path in (whole / 'tree/infrastructure').iterdir()) == ['backup', 'shared'])
    with check.case('A5', 'the study E_68 in DEV: its earlier reports moved aside, it goes on, with the same reports') as faults:
        e68_moved_and_done(check, faults, dev)
        check.run(faults, f'"{dev / "Run_Studies.bat"}"', 0, 'LEFT AS IS', E68_DONE)


# ---- The cases R: what arrives in the QA and the PROD. ----

def stand_in(check, repository: Path, name: str, role: str) -> Path:
    """A copy of one of the owner's helpers for the scratch trees: its folders are the scratch ones, and its questions are
    printed and answered Y. Every other line is the master's. Returns its path."""
    text = (repository / OWNER_SCRIPTS / name).read_bytes().decode('ascii')
    places = {'TRANSFER': check.trees / 'transfer', 'PARENT': check.trees / 'unpacked by the helpers',
              'TARGET': check.tree(role), 'BACKUPS': check.trees / 'backups/PROD'}
    for word, place in places.items():
        text = re.sub(rf'(?m)^set "{word}=[^"\r\n]*"', lambda found, word=word, place=place: f'set "{word}={place}"', text)
    text, asked = re.subn(r'(?m)^choice /c YN /m "%~1"\r\nset "ANS=%errorlevel%"',
                          lambda found: 'echo %~1 [the rehearsal answers Y]\r\nset "ANS=1"', text)
    if asked != 1:
        raise ValueError(f'{name} is not in the form this check knows')
    for place in re.findall(r'(?m)^set "(?:TRANSFER|PARENT|TARGET|BACKUPS)=([^"\r\n]*)"', text):
        helper.inside_scratch(Path(place))
    (check.trees / 'unpacked by the helpers').mkdir(exist_ok=True)
    path = check.trees / 'helpers' / name
    path.parent.mkdir(exist_ok=True)
    path.write_bytes(text.encode('ascii'))
    return path


def receive_cases(check, repository: Path) -> None:
    """Installs and copies between the two layouts, by both softwares, and the owner's helpers' stand-ins."""
    dev, qa, prod = (check.tree(role) for role in before.ROLES)
    old, bare, new = (the_release(check, which) for which in ('old', 'without DB', 'new'))
    old_backup = Path((check.trees / 'the old backup.txt').read_bytes().decode('ascii'))
    today = science(prod)
    with check.case('R1', 'PROD: an install meets a file held open by another program. It fails, the lock stays, no job '
                          'runs; the same command, the lock taken away by hand, finishes it') as faults:
        with open(prod / 'src/research/tree_lock.py', 'rb'):
            install(check, faults, new, prod, FAILED, 'THE TREE\'S LOCK IS KEPT')
        expect(faults, 'the lock is there', (prod / LOCK).is_file())
        code, _ = check.typed(f'"{prod / "Run_Research.bat"}" --no-update', check.trees)
        expect(faults, f'the job does not run ({code})', code != 0)
        (prod / LOCK).unlink()
        install(check, faults, new, prod, 0)
        expect(faults, 'the PROD has the new layout, and nothing of the old', is_new(prod))
        expect(faults, 'its results are the same', science(prod) == today)
    with check.case('R2', 'PROD\'s own job after it, the study\'s earlier reports moved aside first: nothing is made again; its '
                          'backup holds the two folders') as faults:
        e68_moved_and_done(check, faults, prod)
        wrote = job(check, faults, 'PROD', E68_DONE)
        expect(faults, f'0 forecasts and 0 scores in both games ({wrote})', wrote == NOTHING)
        new_backup = newest(check.trees / 'backups/PROD', 'PROD_*_after_job.zip')
        with zipfile.ZipFile(new_backup) as archive:
            held = archive.namelist()
        expect(faults, 'the backup is a later one, and holds them', new_backup != old_backup and all(
            any(f'{folder}/' in name for name in held) for folder in GIVEN))
    new_backup = newest(check.trees / 'backups/PROD', 'PROD_*_after_job.zip')
    with check.case('R3', 'QA, still old: today\'s copier refuses the new backup\'s software; the plan of a release '
                          'without DB says that DB may not start') as faults:
        whole = contents(qa)
        for scope in ('software', 'both', 'software --older'):
            copy(check, faults, old, new_backup, qa, scope, REFUSED, 'launchers differ')
        install(check, faults, bare, qa, 0, 'may not start', more=' --show')
        expect(faults, 'not a file of the QA is changed', contents(qa) == whole)
    with check.case('R4', 'helper 2a (a stand-in) brings the new release into the QA') as faults:
        check.run(faults, f'"{stand_in(check, repository, "2a_Update_QA_3900X.bat", "QA")}"', 0, 'DONE:', new.name)
        expect(faults, 'the QA has the new layout, and nothing of the old', is_new(qa))
        expect(faults, 'its results are the same', science(qa) == today)
        check.run(faults, f'"{qa / "DB/DB_BUILD.bat"}" BOTH', 0)
        check.run(faults, f'"{qa / "Backup.bat"}"', 0)
    with check.case('R5', 'the new QA: today\'s installer, today\'s copier and an old backup are refused') as faults:
        whole = contents(qa)
        install(check, faults, old, qa, REFUSED, '--older')
        copy(check, faults, old, new_backup, qa, 'data', REFUSED)
        copy(check, faults, new, old_backup, qa, 'both', REFUSED, '--older')
        expect(faults, 'not a file of the QA is changed', contents(qa) == whole)
    with check.case('R6', 'with --older the old backup takes the QA back whole; the new release brings it '
                          'forward') as faults:
        copy(check, faults, new, old_backup, qa, 'both --older', 0, 'are taken away from this tree')
        expect(faults, 'the QA has the old layout, whole', is_old(qa))
        install(check, faults, new, qa, 0)
        expect(faults, 'and the new one again', is_new(qa))
        expect(faults, 'its results are the same', science(qa) == today)
    with check.case('R7', 'helper 3 (a stand-in): PROD\'s software and data into the QA') as faults:
        name = '3_QA_Copy_From_PROD_SOFTWARE_AND_DATA_3900X.bat'
        check.run(faults, f'"{stand_in(check, repository, name, "QA")}"', 0, 'DONE:', new_backup.name)
        expect(faults, 'the QA has the new layout and PROD\'s results', is_new(qa) and science(qa) == today)
    with check.case('R8', 'helper 4 (a stand-in): PROD\'s data into DEV') as faults:
        check.run(faults, f'"{stand_in(check, repository, "4_DEV_Copy_From_PROD_DATA_3900X.bat", "DEV")}"', 0, 'DONE:',
                  new_backup.name)
        expect(faults, 'DEV has PROD\'s results', science(dev) == today)
    with check.case('R9', 'an empty folder: the new release pauses, with nothing of infrastructure in it yet') as faults:
        fresh = check.trees / 'fresh_QA'
        fresh.mkdir()
        install(check, faults, new, fresh, PAUSED)
        expect(faults, 'neither infrastructure nor src is there', not any((fresh / name).exists()
                                                                          for name in ('infrastructure', 'src')))
    with check.case('R10', 'the study AV in the PROD, on its own invented histories (about a minute)') as faults:
        check.run(faults, f'"{prod / "DB/AV/AV_RUN.bat"}" INVENTED', 0, 'made: AV_REPORT_INVENTED.html')


# ---- The cases L: a folder that is not where it seems. ----

def links_cases(check) -> None:
    """Each folder that an install or a copy of software replaces, and some in them, put elsewhere with a junction in its
    place: refused before anything is changed or backed up. Both ends lie in this task's folder. The commands must have work to
    do, so the release is one made for these cases, with a method, the reporting part and the updater changed."""
    dev, qa, elsewhere = check.tree('DEV'), check.tree('QA'), check.trees / 'elsewhere'
    elsewhere.mkdir()
    new_backup = newest(check.trees / 'backups/PROD', 'PROD_*_after_job.zip')
    with check.case('L0', 'a later release, in which a method, the reporting part and the updater are changed') as faults:
        method = next(path for path in sorted((dev / 'src/methods/E_001').glob('*/method.py')))
        for path in (method, dev / 'src/reporting/__init__.py', dev / 'src/updater/__init__.py'):
            path.write_bytes(path.read_bytes() + b'# the next version, by TASK_T056\r\n')
        check.run(faults, f'"{dev / "Make_Installable.bat"}" ALL INFRA', 0)
        later = keep_release(check, faults, 'later')
        install(check, faults, later, qa, 0, 'replace: E_001/', more=' --show')
    acts = (('an install', lambda faults, show, words: install(check, faults, later, qa, REFUSED, *words, more=show)),
            ('a copy of software', lambda faults, show, words: copy(check, faults, later, new_backup, qa,
                                                                    f'software{show}', REFUSED, *words)))
    whole, zips = contents(qa), backups_of(check, 'QA')
    for number, place in enumerate(PLACES, start=1):
        here, outside = qa / place, elsewhere / place.replace('/', ' ')
        with check.case(f'L{number}', f'{place} lies elsewhere, a junction in its place, a file of another\'s in it') as faults:
            was_there = here.is_dir()
            if was_there:
                here.rename(outside)
            outside.mkdir(exist_ok=True)
            (outside / 'only_here.txt').write_bytes(b'a file of another\'s\r\n')
            held = contents(outside)
            check.run(faults, f'mklink /J "{here}" "{outside}"', 0)
            expect(faults, 'the junction leads there', (here / 'only_here.txt').is_file() and os.path.isjunction(here))
            for title, act in acts:
                for show in (' --show', ''):
                    act(faults, show, ('is a link or a junction',))
                    expect(faults, f'{title}{show}: the other place is as it was', contents(outside) == held)
                    expect(faults, f'{title}{show}: no backup was made', backups_of(check, 'QA') == zips)
            here.rmdir()                                    # the junction itself, never what it leads to
            (outside / 'only_here.txt').unlink()
            if was_there:
                outside.rename(here)
            expect(faults, 'with the folder put back, the QA is as it was', contents(qa) == whole)
    number = len(PLACES) + 1
    with check.case(f'L{number}', 'a file where infrastructure must be') as faults:
        aside = elsewhere / 'infrastructure aside'
        (qa / 'infrastructure').rename(aside)
        (qa / 'infrastructure').write_bytes(b'not a folder\r\n')
        for title, act in acts:
            for show in (' --show', ''):
                act(faults, show, ('is not a real folder of this tree',))
        (qa / 'infrastructure').unlink()
        aside.rename(qa / 'infrastructure')
        expect(faults, 'the QA is as it was, and no backup was made', contents(qa) == whole
               and backups_of(check, 'QA') == zips)
    with check.case(f'L{number + 1}', 'a folder that may not be listed: refused by name, never taken for empty') as faults:
        closed, who = qa / 'infrastructure/backup', '*S-1-1-0'      # everyone, by Windows' own number for it
        try:
            check.run(faults, f'icacls "{closed}" /deny "{who}:(RD)"', 0)
            for title, act in acts:
                for show in (' --show', ''):
                    act(faults, show, ('REFUSED', 'backup\''))         # Python's own words end so: ...backup'
        finally:
            check.run(faults, f'icacls "{closed}" /remove:d "{who}"', 0)
        expect(faults, 'the QA is as it was, and no backup was made', contents(qa) == whole
               and backups_of(check, 'QA') == zips)
    with check.case(f'L{number + 2}', 'a fact, and no verdict: what an ordinary backup does at a junction in DB, where the owner '
                                      'may well have one') as faults:
        outside = elsewhere / 'a folder of his'
        outside.mkdir()
        (outside / 'only_here.txt').write_bytes(b'a file of another\'s\r\n')
        check.run(faults, f'mklink /J "{qa / "DB/his"}" "{outside}"', 0)
        check.run(faults, f'"{qa / "Backup.bat"}"', 0)
        with zipfile.ZipFile(newest(check.trees / 'backups/QA', '*_on_demand.zip')) as archive:
            inside = any(name.endswith('DB/his/only_here.txt') for name in archive.namelist())
        print(f'  SEEN: the backup {"holds" if inside else "does not hold"} the file that lies behind the junction')
        (qa / 'DB/his').rmdir()
        expect(faults, 'the file itself is untouched', (outside / 'only_here.txt').is_file())
    with check.case(f'L{number + 3}', 'every folder in its place again: the same two commands do their work') as faults:
        install(check, faults, later, qa, 0)
        copy(check, faults, later, new_backup, qa, 'software --older', 0)
        install(check, faults, later, qa, 0)
        expect(faults, 'the QA has the new layout', is_new(qa))
        record = json.loads((qa / 'records/INSTALLED.json').read_bytes())
        expect(faults, f'its record names the later release ({record["release"]})', later.name in str(record['release']))


def run_test_files(folder: Path) -> int:
    """Run each file of TEST_FILES on the whole copy s_DEV, with the helper's own way of running tests, and print a last line
    with the number of files in which every test passed. Returns 0 if that is all of them."""
    task, failed = helper.inside_scratch(folder), []
    for name in TEST_FILES:
        print(f'\n#### test_research_{name}.py')
        helper.TEST_PATTERN = f'test_research_{name}.py'
        if helper.run_tests(task / 's_DEV', task / 'tmp_tests'):
            failed.append(name)
    print(f'\n{"STOP" if failed else "TESTS PASS"}: {len(TEST_FILES) - len(failed)} of {len(TEST_FILES)} test files passed'
          + (f'; not: {", ".join(failed)}' if failed else ''))
    return 1 if failed else 0


def windows_programs_first() -> None:
    """Put Windows' own programs first for the commands this program starts, as they are in the owner's Command Prompt. The
    runner starts it from Git Bash, which puts Git's own before them: a tar that cannot unpack a ZIP on D: (TASK_T056 stopped
    at that), a find, a sort."""
    if os.name == 'nt':
        windows = os.environ['SystemRoot']
        os.environ['PATH'] = os.pathsep.join([rf'{windows}\System32', windows, os.environ['PATH']])


def main(arguments) -> int:
    """Run one command. Returns the exit code."""
    parser = argparse.ArgumentParser(description='TASK_T056: the regrouping on Windows, in scratch trees.')
    commands = parser.add_subparsers(dest='command', required=True)
    for name in ('software', 'settings', 'environment', 'before', 'today', 'pull', 'receive', 'links', 'tests'):
        commands.add_parser(name).add_argument('folder', type=Path)
    for name in ('settings', 'environment'):
        commands.choices[name].add_argument('role', choices=before.ROLES)
    for name in ('software', 'receive'):
        commands.choices[name].add_argument('repository', type=Path)
    asked = parser.parse_args(arguments)
    windows_programs_first()
    try:
        if asked.command == 'software':
            return make_software(asked.folder, asked.repository)
        if asked.command == 'settings':
            before.write_settings(asked.folder, asked.role)
            return 0
        if asked.command == 'tests':
            return run_test_files(asked.folder)
        check = before.Check(asked.folder)
        if asked.command == 'environment':
            before.environment_cases(check, asked.role)
        elif asked.command == 'receive':
            receive_cases(check, asked.repository)
        else:
            {'before': before_cases, 'today': today_cases, 'pull': pull_cases, 'links': links_cases}[asked.command](check)
        return check.end()
    except (helper.Refused, OSError, ValueError, KeyError, IndexError, subprocess.CalledProcessError) as fault:
        print(before.without_the_user(f'STOP: {type(fault).__name__}: {fault}\n{traceback.format_exc()}'))
        return 2


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='ascii', errors='replace', line_buffering=True)     # the report is plain ASCII
    sys.exit(main(sys.argv[1:]))
