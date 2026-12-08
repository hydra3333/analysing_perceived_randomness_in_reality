"""The program of TASK_T047: the checks around phase A3 and A4 of the consolidated operational test plan (RAT-159).

What this file is for
    TASK_T047 runs the tree commands of the RAT-158 build (DEV's last commit 14bfffff) on the owner's PC, in scratch
    trees with invented results (A3), and prepares the two throwaway trees for the owner's real updater runs of
    phase C (A4). The commands themselves are run by their launchers, each tree with its own Python; this program
    only makes the checks around them that their own lines do not show, and prepares A4's "behind" set:
    - identity: the four full fingerprints of a scratch copy of DEV's software, against FINGERPRINTS;
    - settings: a scratch tree's settings file names its role and six places, all under D:\\DELETE_ME, in the form
      the scratch trees use (rulebook v0.10 section 2A item 5);
    - packages: the record of a scratch tree's own Python environment, run by that Python;
    - snapshot and compare: what a tree holds, part by part (PARTS: its software; the methods' flags IN_PLACE_SINCE
      and I_AM_RETIRED; the flags I_AM_INSTALLABLE that mean something in DEV only; its accepted results; its
      computed science; its reports; its settings; its records; anything else), as the SHA-256 of every file, so
      that a copy, a restore or a job can be shown to have changed exactly what it should. The reports are a part
      of their own because every job makes them again (their made-at marks), so a copy's job changes them even when
      it computes nothing. A snapshot takes every file of the tree but its .venv, Python's caches and the lock
      (records\\TREE.lock, looked at apart), transitory_data included, as a backup does; a folder it cannot list
      stops it (os.walk with onerror), as it stops a backup;
    - invented: invented results (the fixtures' seeded generator; never a real draw) written into a scratch tree
      that has no tests of its own (QA or PROD), by the code of the scratch DEV tree;
    - method-files and retired: a retired method's forecast and score lines in a tree, before and after a job, so
      that the retirement is shown to apply from that tree's own next draw and to leave every earlier line as it
      was;
    - pairs and cut-ledger: each game's results file and ledger put to the tree's own check of the ledger's last
      line, and a ledger line cut short on purpose, so that the manual's remedies (its section 9, "When the results
      updater says the results files do not agree") are shown to put a tree right;
    - newest: the newest backup in a backup folder whose name ends as given;
    - no-lock: no TREE.lock anywhere in the task's folder;
    - fresh: what A4's two trees hold (no results, research or records; the "behind" set its two pairs alone);
    - cut: A4's "behind" set: each game's accepted results copied by reading from the real DEV tree, cut before the
      first draw dated on or after a given day (one contiguous prefix: every draw kept dated before that day, every
      draw left out on or after it), shown to be the exact first lines of DEV's file, and given a ledger of one INIT
      line marked plainly as made for this test; then the tree's own reader is shown to accept each pair.
    It prints counts, draw numbers, dates and SHA-256s only: never a draw's drawn numbers, a forecast or a score. It
    writes only under D:\\DELETE_ME\\ (the files and trees named on its command line; any account of a fault in
    gate_errors.txt in the working folder). It never runs, imports or names the results updater's program.

How it is run (TASK_T047.md gives each command in full; always <DEV's python.exe> -I -B TASK_T047_gate.py ...)
    identity <software copy>                    the four full fingerprints, by the copy's own code
    settings <tree> <role>                      the tree's settings file: IDENTITY of its places; SETTINGS CHECK
    snapshot <tree> <file>                      what the tree holds, part by part, kept in <file>
    compare <file a> <file b> <parts> [--expect same|differs]
                                                each part named (comma-separated) compared between two snapshots
    invented <software> <tree> <draws>          invented results through each game's first draw + <draws>
    method-files <tree> <family/variant> <file> a method's forecast and score lines in each game, kept in <file>
    flagged <file before> <file after>          Retire.bat itself: the flag at the tree's own next draw, every
                                                forecast and score line as it was
    retired <file before> <file after> <dropped>
                                                the retirement applied: the forecasts kept are the first lines of
                                                those before, <dropped> fewer; the scores as they were
    packages <tree>                             (run by the tree's own Python) the environment it is: version,
                                                distributions and their list's SHA-256, key packages, the
                                                environment script's own package list
    pairs <tree> [--fault GAME]                 each game's pair accepted, but for the game named, whose last line is
                                                expected to be at fault
    cut-ledger <tree> <game>                    cut the ledger's last line short (a fault planted on purpose)
    newest <folder> <ending>                    the name of the newest file there whose name ends as given
    no-lock <task folder>                       no TREE.lock in any folder of the task folder (.venv left out)
    fresh <tree> [--results]                    the tree holds no source_data (or, with --results, exactly the
                                                two pairs), no results and no records
    cut <real DEV tree> <tree> <YYYY-MM-DD>     A4's cut of each game's accepted results, before that day
    Exit code: 0 PASS or done; 1 not as expected; 2 refused, or an unexpected fault (its account in
    gate_errors.txt in the working folder).

Which part of the design it carries out
    exchange/Claude_Consolidated_Operational_Test_Plan_v0_4_20261208.md (RAT-159) section 3, phase A, A3 and A4,
    with the reviewer's consensus of decision log entry 857; under the runner's rulebook v0.10 section 2A.

Which of the project's own modules it uses (each from the scratch copy named on the command line; never from the
real DEV tree)
    research.code_identity, deploy/tree_parts.py      `identity`
    research.reader                                    `pairs`, `cut`: accepted_last_line, results_on_file,
                                                       LEDGER_COLUMNS, LedgerFault, ResultsRefused
    tests/research_fixtures.py                         `invented`: write_results
    REHEARSAL_HELPER (beside this file)                inside_scratch, Refused, SCRATCH_ROOT, ROLES, BACKUPS_FOLDER

What uses it
    CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T047.md.
"""
from __future__ import annotations

import argparse
import configparser
import csv
import datetime
import hashlib
import io
import json
import os
import sys
import traceback
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))    # -I leaves the script's folder off the path
import REHEARSAL_HELPER as helper                           # noqa: E402  (after the path line above)

# The four full fingerprints of DEV's software at its last commit 14bfffff (RAT-158 with entries 858 and 865).
FINGERPRINTS = {'engine': '0938c84ea0eda1aa5fae2a1955928f4384ce65963826f0782b09f6f14de02160',
                'reporting': 'db980cca4bebc1cadc28de233f90bb82aaaf12498e940268f8b72b9d82ab1cce',
                'updater': 'cfed122a9c444cd415f5478f06a77b54f1d1d49b402d5987f6b702fbd85e1ad6',
                'launchers': '107a2541816a74ae19f22edc73db0b5643d4853eb83c0e9a28eacd06c405c626'}

# The games, and the names of their accepted results and ledgers in a tree's source_data.
GAMES = ('POWERBALL', 'OZLOTTO')
RESULTS_NAME = '{game}_results_master.csv'
LEDGER_NAME = '{game}_results_master_ledger.csv'

# The parts of a tree, as `snapshot` keeps them. The files at a tree's root that are its software are those of
# deploy/tree_parts.py ROOT_FILES (the launchers, the environment scripts and the manual), as Copy_From_PROD
# copies them; the flag I_AM_INSTALLABLE means something in DEV only and is never copied between trees.
ROOT_FILES = ('Run_Research.bat', 'Run_Reports.bat', 'Run_Results_Updater.bat', 'Backup.bat', 'create_venv.bat',
              'install_upgrade_dependencies_into_venv.bat', 'activate_venv.bat', 'deactivate_venv.bat',
              'OPERATIONS_MANUAL.md', 'REPORT_SETTINGS.example.ini')
INSTALLABLE_NAME = 'I_AM_INSTALLABLE'
RETIRED_NAME = 'I_AM_RETIRED'
SETTINGS_NAMES = ('ENVIRONMENT.ini', 'REPORT_SETTINGS.ini')
LOCK_PATH = 'records/TREE.lock'
FLAG_NAMES = ('IN_PLACE_SINCE', RETIRED_NAME)
PARTS = ('software', 'flags', 'installable', 'source_data', 'science', 'reports', 'settings', 'records', 'other')
LEFT_OUT = ('.venv', '__pycache__')

# What A4's test ledger says of itself in its note (the plan: marked plainly as made for this test).
TEST_NOTE = 'MADE BY TASK_T047 FOR THE CATCH-UP TEST OF PHASE C; NOT WRITTEN BY THE RESULTS UPDATER'
# How far back the updater's usual start lies: the first day of the month this many months before the present one
# (the updater's DEFAULT_MONTHS_BACK; restated here so that nothing of the updater is imported).
USUAL_MONTHS_BACK = 5


class NotAsExpected(Exception):
    """A check that did not hold: exit code 1."""


def not_listed(fault: OSError):
    """os.walk passes over a folder it cannot list unless told otherwise: raise the fault instead, so that a snapshot
    or a search for locks never silently lacks part of a tree (as research.backup.files_to_back_up does)."""
    raise fault


def sha256(data: bytes) -> str:
    """The SHA-256 of some bytes, in lower-case hexadecimal."""
    return hashlib.sha256(data).hexdigest()


def use_software(software: Path) -> None:
    """Put a scratch copy's own code first on Python's path (its src, its methods and, where it has them, its deploy
    and tests folders). Refuses (helper.Refused) a copy outside D:\\DELETE_ME\\ or without src."""
    software = helper.inside_scratch(software)
    if not (software / 'src' / 'research').is_dir():
        raise helper.Refused(f'{software} holds no src\\research: it is not a copy of the living system.')
    sys.path[:0] = [str(software / name) for name in ('src', 'src/methods', 'deploy', 'tests')
                    if (software / name).is_dir()]


def identity(software: Path) -> None:
    """Print the four full fingerprints of a scratch copy of DEV's software, computed by its own code, each against
    FINGERPRINTS, then IDENTITY: PASS. Raises NotAsExpected (IDENTITY: DIFFERENT) if any differs."""
    use_software(software)
    software = helper.inside_scratch(software)
    from research import code_identity
    import tree_parts
    found = {'engine': code_identity.infrastructure_fingerprint(software),
             'reporting': code_identity.fingerprint_of_files(software, code_identity.reporting_files(software)),
             'updater': code_identity.fingerprint_of_files(software, code_identity.updater_files(software)),
             'launchers': tree_parts.launcher_fingerprint(software)}
    wrong = []
    for name in ('engine', 'reporting', 'updater', 'launchers'):
        same = found[name] == FINGERPRINTS[name]
        print(f'{name}: {found[name]} ({"as expected" if same else "NOT the expected " + FINGERPRINTS[name]})')
        if not same:
            wrong.append(name)
    if wrong:
        print('IDENTITY: DIFFERENT')
        raise NotAsExpected(f'fingerprints not as expected: {wrong}')
    print('IDENTITY: PASS')


def settings(tree: Path, role: str) -> None:
    """Check a scratch tree's settings file without changing it: its role is `role`, the folder's name ends with
    _<role>, and for each of the three roles its tree_root is <folder of the tree>\\<stem>_<ROLE> and its
    backup_root <folder of the tree>\\backups\\<ROLE>, every one under D:\\DELETE_ME\\. Prints the role and the six
    paths, then SETTINGS CHECK: PASS. Raises NotAsExpected otherwise."""
    tree = helper.inside_scratch(tree)
    if role not in helper.ROLES or not tree.name.endswith('_' + role):
        raise NotAsExpected(f'{tree} and the role {role}: a scratch tree\'s folder name ends with _ and its role.')
    stem, folder = tree.name[:-len(role) - 1], tree.parent
    parser = configparser.ConfigParser(interpolation=None)
    parser.read_string((tree / 'ENVIRONMENT.ini').read_bytes().decode('ascii'))
    problems = []
    found_role = parser.get('environment', 'role', fallback=None)
    print(f'role = {found_role}')
    if found_role != role:
        problems.append(f'the role is {found_role}, not {role}')
    for name in helper.ROLES:
        for key, want in (('tree_root', folder / f'{stem}_{name}'),
                          ('backup_root', folder / helper.BACKUPS_FOLDER / name)):
            value = parser.get(name, key, fallback='')
            print(f'[{name}] {key} = {value}')
            try:
                helper.inside_scratch(Path(value))
            except helper.Refused:
                problems.append(f'[{name}] {key} is not under {helper.SCRATCH_ROOT}')
            if os.path.normcase(os.path.abspath(value)) != os.path.normcase(str(want)):
                problems.append(f'[{name}] {key} is not {want}')
    if problems:
        print('SETTINGS CHECK: FAIL')
        raise NotAsExpected('; '.join(problems))
    print(f'every path above lies under {helper.SCRATCH_ROOT}')
    print('SETTINGS CHECK: PASS')


def part_of(relative: str) -> str | None:
    """The part of a tree a file belongs to, from its path below the tree with forward slashes; None for the lock
    (kept apart) and for anything under .venv or a Python cache (left out)."""
    pieces = relative.split('/')
    if any(piece in LEFT_OUT for piece in pieces) or relative == LOCK_PATH:
        return None
    if pieces[0] == 'src':
        return ('installable' if pieces[-1] == INSTALLABLE_NAME else 'flags' if pieces[-1] in FLAG_NAMES
                else 'software')
    if len(pieces) == 1 and relative in ROOT_FILES:
        return 'software'
    if len(pieces) == 1 and relative in SETTINGS_NAMES:
        return 'settings'
    if pieces[0] == 'source_data':
        return 'source_data'
    if pieces[:2] == ['results', 'research']:
        return 'reports' if len(pieces) > 3 and pieces[3] == 'reports' else 'science'
    if pieces[0] == 'records':
        return 'records'
    return 'other'


def snapshot(tree: Path, output: Path) -> None:
    """Keep in `output` the SHA-256 of every file of a scratch tree, part by part (PARTS), whether it holds a lock
    and whether it has its own .venv. Prints the count of each part and those two facts, then SNAPSHOT KEPT."""
    tree, output = helper.inside_scratch(tree), helper.inside_scratch(output)
    if not tree.is_dir():
        raise NotAsExpected(f'{tree} is not a folder.')
    parts = {name: {} for name in PARTS}
    for folder, folders, files in os.walk(tree, onerror=not_listed):
        folders[:] = sorted(name for name in folders if name not in LEFT_OUT)
        for name in sorted(files):
            relative = (Path(folder) / name).relative_to(tree).as_posix()
            part = part_of(relative)
            if part is not None:
                parts[part][relative] = sha256((Path(folder) / name).read_bytes())
    kept = {'tree': str(tree), 'parts': parts, 'lock': (tree / LOCK_PATH).exists(),
            'venv': (tree / '.venv' / 'Scripts' / 'python.exe').is_file()}
    output.write_text(json.dumps(kept, indent=1, sort_keys=True), encoding='utf-8', newline='\n')
    print(f'{tree}: ' + '; '.join(f'{name} {len(parts[name])}' for name in PARTS)
          + f'; lock {"PRESENT" if kept["lock"] else "absent"}; own Python {"yes" if kept["venv"] else "no"}')
    print(f'SNAPSHOT KEPT: {output.name}')


def compare(first: Path, second: Path, names: str, expect: str) -> None:
    """Compare the parts named (comma-separated, from PARTS) of two kept snapshots, path by path and byte by byte
    (by SHA-256). Prints, for each part, `same` or `differs` with the number of paths that differ and the first
    three of them; then COMPARE: AS EXPECTED if every part is as `expect` says (same, or differs), or COMPARE: NOT
    AS EXPECTED (NotAsExpected)."""
    one = json.loads(helper.inside_scratch(first).read_text(encoding='utf-8'))
    two = json.loads(helper.inside_scratch(second).read_text(encoding='utf-8'))
    chosen = names.split(',')
    if not chosen or any(name not in PARTS for name in chosen):
        raise helper.Refused(f'{names}: name parts from {PARTS}.')
    wrong = []
    for name in chosen:
        a, b = one['parts'][name], two['parts'][name]
        differing = sorted(path for path in set(a) | set(b) if a.get(path) != b.get(path))
        print(f'{name}: ' + ('same' if not differing else f'differs ({len(differing)} paths, the first: '
                                                          f'{differing[:3]})') + f' ({len(a)} and {len(b)} files)')
        if bool(differing) != (expect == 'differs'):
            wrong.append(name)
    print(f'{Path(first).name} and {Path(second).name}: every part named expected to be {expect}')
    if wrong:
        print('COMPARE: NOT AS EXPECTED')
        raise NotAsExpected(f'not {expect}: {wrong}')
    print('COMPARE: AS EXPECTED')


def invented(software: Path, tree: Path, draws: int) -> None:
    """Write invented results for both games (the fixtures' seeded generator: each draw's row depends on the game
    and the draw alone, so a longer file begins with the shorter one's rows; never a real draw) into a scratch tree,
    through each game's first draw + `draws`, with a ledger of the fixtures' real form, by the code of `software`
    (a scratch DEV tree, which has the tests' fixtures)."""
    use_software(software)
    tree = helper.inside_scratch(tree)
    if not (tree / 'ENVIRONMENT.ini').is_file():
        raise helper.Refused(f'{tree} has no settings file: it is not a scratch tree.')
    import research_fixtures
    from _common.game_profiles import get_profile
    for game_id in GAMES:
        last = get_profile(game_id).first_draw + draws
        research_fixtures.write_results(tree, game_id, last)
        print(f'{game_id}: invented results through draw {last}')
    print('INVENTED RESULTS WRITTEN')


def method_files(tree: Path, identity_name: str, output: Path) -> None:
    """Keep in `output` the SHA-256 of each line of a method's forecasts.jsonl and scores.jsonl in each game of a
    scratch tree, the tree's last draw on file (its results file's last row) and, if the method is retired there,
    the draws its I_AM_RETIRED file names. Prints the counts, the last draw and the retirement for each game."""
    tree, output = helper.inside_scratch(tree), helper.inside_scratch(output)
    family, variant = identity_name.split('/')
    flag = tree / 'src' / 'methods' / family / variant / RETIRED_NAME
    retired = {}
    if flag.is_file():
        for line in flag.read_text(encoding='ascii').splitlines():
            key, _, value = line.partition('=')
            if key.strip().startswith('retired_from_'):
                retired[key.strip()[len('retired_from_'):]] = int(value)
    kept = {'method': identity_name, 'games': {}}
    for game_id in GAMES:
        rows = (tree / 'source_data' / RESULTS_NAME.format(game=game_id)).read_bytes().splitlines()
        last_draw = int(rows[-1].split(b',')[0])
        folder = tree / 'results' / 'research' / game_id / 'variants' / family / variant
        lines = {name: [sha256(line) for line in (folder / f'{name}.jsonl').read_bytes().splitlines()]
                 if (folder / f'{name}.jsonl').is_file() else [] for name in ('forecasts', 'scores')}
        kept['games'][game_id] = {'last_draw': last_draw, 'retired_from': retired.get(game_id), **lines}
        print(f'{game_id}: {identity_name}: {len(lines["forecasts"])} forecast lines, {len(lines["scores"])} score '
              f'lines; last draw on file {last_draw}; '
              + (f'retired from draw {retired[game_id]}' if game_id in retired else 'not retired'))
    output.write_text(json.dumps(kept, indent=1), encoding='utf-8', newline='\n')
    print(f'METHOD FILES KEPT: {output.name}')


def retired(before: Path, after: Path, dropped: int) -> None:
    """The retirement applied, from two kept method-files: in each game the method is retired in both, the forecast
    lines after are the first lines of those before with `dropped` fewer, and the score lines are as they were.
    Prints each game's counts, then RETIREMENT CHECK: PASS, or RETIREMENT CHECK: FAIL (NotAsExpected)."""
    one = json.loads(helper.inside_scratch(before).read_text(encoding='utf-8'))
    two = json.loads(helper.inside_scratch(after).read_text(encoding='utf-8'))
    problems = []
    for game_id in GAMES:
        a, b = one['games'][game_id], two['games'][game_id]
        kept = len(a['forecasts']) - dropped
        print(f'{game_id}: forecast lines {len(a["forecasts"])} -> {len(b["forecasts"])} (want {kept}, the first '
              f'lines as they were); score lines {len(a["scores"])} -> {len(b["scores"])} (want them as they were); '
              f'retired from draw {b["retired_from"]}')
        if a['retired_from'] is None or b['retired_from'] != a['retired_from']:
            problems.append(f'{game_id}: the method is not retired in both, from the same draw')
        if kept < 0 or b['forecasts'] != a['forecasts'][:kept]:
            problems.append(f'{game_id}: the forecasts are not the first {kept} lines of those before')
        if b['scores'] != a['scores']:
            problems.append(f'{game_id}: the scores changed')
    if problems:
        print('RETIREMENT CHECK: FAIL')
        raise NotAsExpected('; '.join(problems))
    print('RETIREMENT CHECK: PASS')


def flagged(before: Path, after: Path) -> None:
    """Retire.bat itself, from two kept method-files: before it the method was not retired; after it, in each game,
    it is retired from that tree's own next draw (the last draw on file + 1) and its forecast and score lines are
    exactly as they were (Retire.bat writes the flag and changes nothing else of them). Prints each game's lines,
    then FLAG CHECK: PASS, or FLAG CHECK: FAIL (NotAsExpected)."""
    one = json.loads(helper.inside_scratch(before).read_text(encoding='utf-8'))
    two = json.loads(helper.inside_scratch(after).read_text(encoding='utf-8'))
    problems = []
    for game_id in GAMES:
        a, b = one['games'][game_id], two['games'][game_id]
        want = a['last_draw'] + 1
        same = a['forecasts'] == b['forecasts'] and a['scores'] == b['scores']
        print(f'{game_id}: last draw on file {a["last_draw"]}; retired from draw {b["retired_from"]} (want {want}); '
              f'forecast and score lines unchanged: {"yes" if same else "NO"}')
        if a['retired_from'] is not None or b['retired_from'] != want or b['last_draw'] != a['last_draw']:
            problems.append(f'{game_id}: not retired from the tree\'s own next draw by this command')
        if not same:
            problems.append(f'{game_id}: the forecast or score lines changed')
    if problems:
        print('FLAG CHECK: FAIL')
        raise NotAsExpected('; '.join(problems))
    print('FLAG CHECK: PASS')


def packages(tree: Path) -> None:
    """Record the Python environment that runs this command, which must be the scratch tree's own: its version and
    prefix, how many distributions it holds, the SHA-256 of their sorted name==version list, the versions of the
    packages the science and the reports use, and the newest package list the tree's own environment script wrote
    (transitory_data\\dependency_snapshots\\environment_*.txt: its name and SHA-256). Reads only; installs nothing.
    Prints ENVIRONMENT RECORDED, or STOP if this Python is not the tree's own."""
    import importlib.metadata as metadata
    tree = helper.inside_scratch(tree)
    if os.path.normcase(os.path.realpath(sys.prefix)) != os.path.normcase(os.path.realpath(tree / '.venv')):
        raise NotAsExpected(f'this Python ({sys.prefix}) is not the tree\'s own ({tree / ".venv"})')
    found = sorted(f'{(item.metadata["Name"] or "").lower()}=={item.version}' for item in metadata.distributions())
    print(f'Python {sys.version.split()[0]} at {sys.prefix}')
    print(f'distributions: {len(found)}; SHA-256 of their sorted name==version list '
          f'{sha256(chr(10).join(found).encode("utf-8"))}')
    versions = []
    for name in ('numpy', 'scipy', 'pandas', 'xlsxwriter', 'psutil', 'pywin32'):
        try:
            versions.append(f'{name} {metadata.version(name)}')
        except metadata.PackageNotFoundError:
            versions.append(f'{name} absent')
    print('; '.join(versions))
    folder = tree / 'transitory_data' / 'dependency_snapshots'
    lists = sorted(folder.glob('environment_*.txt')) if folder.is_dir() else []
    print(f'the environment script\'s package list: ' + (f'{lists[-1].name}, SHA-256 {sha256(lists[-1].read_bytes())}'
                                                       if lists else 'none found'))
    print('ENVIRONMENT RECORDED')


def pairs(tree: Path, fault: str | None) -> None:
    """Put each game's results file and ledger in a scratch tree to the tree's own check of the ledger's last line
    (research.reader.accepted_last_line, of the tree's own src). Prints each game's result; then PAIRS: AS EXPECTED
    if every game is accepted but `fault`, whose ledger's last line is at fault; or PAIRS: NOT AS EXPECTED."""
    tree = helper.inside_scratch(tree)
    use_software(tree)
    from research.reader import LedgerFault, accepted_last_line
    wrong = []
    for game_id in GAMES:
        master = (tree / 'source_data' / RESULTS_NAME.format(game=game_id)).read_bytes()
        ledger = (tree / 'source_data' / LEDGER_NAME.format(game=game_id)).read_bytes()
        try:
            line = accepted_last_line(ledger, master)
            print(f'{game_id}: accepted (version {line["version"]}, draws {line["first_draw"]} to '
                  f'{line["last_draw"]}, {line["draw_count"]} draws, SHA-256 {line["master_sha256"][:12]}...)')
            at_fault = False
        except LedgerFault as found:
            print(f'{game_id}: its ledger\'s last line is at fault: {found}')
            at_fault = True
        if at_fault != (game_id == fault):
            wrong.append(game_id)
    print('expected: ' + (f'{fault} at fault, the other accepted' if fault else 'both accepted'))
    if wrong:
        print('PAIRS: NOT AS EXPECTED')
        raise NotAsExpected(f'not as expected: {wrong}')
    print('PAIRS: AS EXPECTED')


def cut_ledger(tree: Path, game_id: str) -> None:
    """Plant a fault on purpose: cut the last line of a game's ledger in a scratch tree short, as an update stopped
    while it wrote that line would leave it (the line keeps its first half and loses its line end). Prints the
    sizes and SHA-256s before and after, then LEDGER CUT SHORT."""
    tree = helper.inside_scratch(tree)
    if game_id not in GAMES or not (tree / 'ENVIRONMENT.ini').is_file():
        raise helper.Refused(f'{tree} and {game_id}: a scratch tree and a game are needed.')
    path = tree / 'source_data' / LEDGER_NAME.format(game=game_id)
    raw = path.read_bytes()
    if not raw.endswith(b'\r\n'):
        raise NotAsExpected(f'{path} does not end with a whole line, so it is not cut again.')
    start = raw[:-2].rfind(b'\r\n') + 2
    cut = raw[:start + (len(raw) - 2 - start) // 2]
    path.write_bytes(cut)
    print(f'{path}: {len(raw)} bytes, SHA-256 {sha256(raw)[:12]}... -> {len(cut)} bytes, SHA-256 '
          f'{sha256(cut)[:12]}... (the last line cut to its first half, its line end gone)')
    print('LEDGER CUT SHORT')


def newest(folder: Path, ending: str) -> None:
    """Print the name of the newest file in a backup folder whose name ends as given (the names carry their time,
    <ROLE>_<YYYYMMDD>_<HHMMSS>_..., so the newest is the last in name order)."""
    folder = helper.inside_scratch(folder)
    found = sorted(path.name for path in folder.iterdir() if path.is_file() and path.name.endswith(ending))
    if not found:
        raise NotAsExpected(f'no file in {folder} ends with {ending}')
    print(found[-1])


def no_lock(task_folder: Path) -> None:
    """Every TREE.lock in any folder of the task folder (.venv and caches left out): none, then NO LOCK: PASS."""
    task_folder = helper.inside_scratch(task_folder)
    found = []
    for folder, folders, files in os.walk(task_folder, onerror=not_listed):
        folders[:] = sorted(name for name in folders if name not in LEFT_OUT)
        found += [str(Path(folder) / name) for name in files if name == 'TREE.lock']
    print(f'locks in {task_folder}: {found}')
    if found:
        print('NO LOCK: FAIL')
        raise NotAsExpected('a lock is there')
    print('NO LOCK: PASS')


def fresh(tree: Path, with_results: bool) -> None:
    """What one of A4's trees holds: its settings file and own Python; no results folder and no records folder;
    and no source_data folder, or, with_results, a source_data folder that holds the two pairs and nothing else
    (no backups, grabs or leftovers: no sign of an earlier history). Prints what it finds; FRESH CHECK: PASS."""
    tree = helper.inside_scratch(tree)
    problems = []
    pairs_names = sorted(name.format(game=game_id) for game_id in GAMES for name in (RESULTS_NAME, LEDGER_NAME))
    data = sorted(path.name for path in (tree / 'source_data').iterdir()) if (tree / 'source_data').exists() else None
    print(f'{tree}: settings file {"present" if (tree / "ENVIRONMENT.ini").is_file() else "ABSENT"}; own Python '
          f'{"yes" if (tree / ".venv" / "Scripts" / "python.exe").is_file() else "NO"}; source_data '
          f'{data if data is not None else "absent"}; results {"PRESENT" if (tree / "results").exists() else "absent"}'
          f'; records {"PRESENT" if (tree / "records").exists() else "absent"}')
    if not (tree / 'ENVIRONMENT.ini').is_file() or not (tree / '.venv' / 'Scripts' / 'python.exe').is_file():
        problems.append('the settings file or the own Python is missing')
    if (tree / 'results').exists() or (tree / 'records').exists():
        problems.append('a results or records folder is there')
    if data != (pairs_names if with_results else None):
        problems.append(f'source_data is not as expected ({pairs_names if with_results else "absent"})')
    if problems:
        print('FRESH CHECK: FAIL')
        raise NotAsExpected('; '.join(problems))
    print('FRESH CHECK: PASS')


def usual_start(today: datetime.date) -> datetime.date:
    """The first day of the month USUAL_MONTHS_BACK months before today's, for example 2026-07-01 for 2026-12-09."""
    months = today.year * 12 + today.month - 1 - USUAL_MONTHS_BACK
    return datetime.date(months // 12, months % 12 + 1, 1)


def cut(real_dev: Path, tree: Path, before: str) -> None:
    """A4's "behind" set. For each game: read the real DEV tree's accepted results and ledger (by reading only),
    show that the scratch tree's own check accepts DEV's pair; cut DEV's results file after its last draw dated
    before `before`; write the cut bytes into the scratch tree's source_data, read them back, and show that they are
    exactly DEV's first lines, not empty, upward by one from the game's first draw, and that their last draw is
    dated before `before` and before the updater's usual start on this PC's date; write a ledger of one INIT line
    (LEDGER_COLUMNS; CRLF; its note TEST_NOTE; its time the moment it is written; no updater, grab or backup
    fields); then show that the tree's own reader (results_on_file) accepts the pair. Prints counts, draw
    numbers, dates and SHA-256s only; CUT: PASS."""
    tree = helper.inside_scratch(tree)
    use_software(tree)
    from research.reader import LEDGER_COLUMNS, accepted_last_line, results_on_file
    from _common.game_profiles import get_profile
    cutoff, today = datetime.date.fromisoformat(before), datetime.date.today()
    start = usual_start(today)
    print(f'this PC\'s date {today}; the usual start {start} (the first day of the month {USUAL_MONTHS_BACK} months '
          f'back); the cut: the last draw dated before {cutoff}')
    if not cutoff <= start:
        raise NotAsExpected(f'{cutoff} is after the usual start {start}: the cut would not be behind it.')
    if (tree / 'source_data').exists():
        raise helper.Refused(f'{tree / "source_data"} is already there: the cut is made into a fresh tree only.')
    (tree / 'source_data').mkdir()
    for game_id in GAMES:
        raw = (Path(real_dev) / 'source_data' / RESULTS_NAME.format(game=game_id)).read_bytes()
        ledger = (Path(real_dev) / 'source_data' / LEDGER_NAME.format(game=game_id)).read_bytes()
        dev_line = accepted_last_line(ledger, raw)
        print(f'{game_id}: DEV\'s accepted results: draws {dev_line["first_draw"]} to {dev_line["last_draw"]}, '
              f'{dev_line["draw_count"]} draws, version {dev_line["version"]}, SHA-256 {sha256(raw)}; its ledger\'s '
              f'SHA-256 {sha256(ledger)}')
        lines = raw.split(b'\r\n')
        if lines[-1] != b'' or not lines[0].startswith(b'Draw_Number,Date,'):
            raise NotAsExpected(f'{game_id}: DEV\'s results file is not CRLF lines under its header')
        rows = [line.split(b',') for line in lines[1:-1]]
        dates = [datetime.date.fromisoformat(row[1].decode('ascii')) for row in rows]
        # The cut is one contiguous prefix: the rows before the first row dated on or after the cut day.
        count = next((index for index, day in enumerate(dates) if day >= cutoff), len(rows))
        cut_raw = b'\r\n'.join(lines[:1 + count]) + b'\r\n'
        target = tree / 'source_data' / RESULTS_NAME.format(game=game_id)
        target.write_bytes(cut_raw)
        back = target.read_bytes()
        numbers = [int(row[0]) for row in rows[:count]]
        last_date = dates[count - 1] if count else None
        first = get_profile(game_id).first_draw
        checks = {'read back as written': back == cut_raw,
                  'exactly the first lines of DEV\'s file': raw.startswith(back),
                  'some draws kept and some left out (0 < kept < all)': 0 < count < len(rows),
                  f'every draw kept dated before {cutoff}': all(day < cutoff for day in dates[:count]),
                  f'every draw left out dated on or after {cutoff}': all(day >= cutoff for day in dates[count:]),
                  'the draws kept run upward by one from the game\'s first draw':
                      numbers == list(range(first, first + count)),
                  f'its last draw dated before the usual start {start}': last_date is not None and last_date < start}
        print(f'{game_id}: the cut file: draws {numbers[0] if numbers else None} to {numbers[-1] if numbers else None}'
              f', {count} draws, the last dated {last_date}; {len(rows) - count} of DEV\'s draws left out, the first '
              f'of them dated {dates[count] if count < len(rows) else None}; SHA-256 {sha256(back)}')
        for name, held in checks.items():
            print(f'{game_id}:   {name}: {"yes" if held else "NO"}')
        if not all(checks.values()):
            raise NotAsExpected(f'{game_id}: the cut is not as it must be')
        moment = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat()
        row = dict.fromkeys(LEDGER_COLUMNS, '')
        row.update({'version': '1', 'utc': moment, 'action': 'INIT', 'master_sha256': sha256(back),
                    'first_draw': str(numbers[0]), 'last_draw': str(numbers[-1]), 'draw_count': str(count),
                    'note': TEST_NOTE})
        text = io.StringIO()
        writer = csv.writer(text, lineterminator='\r\n')
        writer.writerow(LEDGER_COLUMNS)
        writer.writerow([row[column] for column in LEDGER_COLUMNS])
        ledger_path = tree / 'source_data' / LEDGER_NAME.format(game=game_id)
        ledger_path.write_bytes(text.getvalue().encode('ascii'))
        line = accepted_last_line(ledger_path.read_bytes(), back)
        print(f'{game_id}: the test ledger: one INIT line, written {line["utc"]}, version {line["version"]}, draws '
              f'{line["first_draw"]} to {line["last_draw"]}, {line["draw_count"]} draws; its note: {line["note"]}; '
              f'SHA-256 of the ledger {sha256(ledger_path.read_bytes())}')
        accepted = results_on_file(tree, game_id)
        print(f'{game_id}: the tree\'s own reader accepts the pair: draws {accepted.first_draw} to '
              f'{accepted.last_draw}, version {accepted.version}, SHA-256 {accepted.sha256[:12]}...')
    print('CUT: PASS')


def main(arguments) -> int:
    """Run one command; return its exit code (0 done or PASS; 1 not as expected; 2 refused or a fault)."""
    parser = argparse.ArgumentParser(prog='TASK_T047_gate.py')
    commands = parser.add_subparsers(dest='command', required=True)
    commands.add_parser('identity').add_argument('software', type=Path)
    command = commands.add_parser('settings')
    command.add_argument('tree', type=Path)
    command.add_argument('role')
    command = commands.add_parser('snapshot')
    command.add_argument('tree', type=Path)
    command.add_argument('file', type=Path)
    command = commands.add_parser('compare')
    command.add_argument('first', type=Path)
    command.add_argument('second', type=Path)
    command.add_argument('parts')
    command.add_argument('--expect', choices=('same', 'differs'), default='same')
    command = commands.add_parser('invented')
    command.add_argument('software', type=Path)
    command.add_argument('tree', type=Path)
    command.add_argument('draws', type=int)
    command = commands.add_parser('method-files')
    command.add_argument('tree', type=Path)
    command.add_argument('method')
    command.add_argument('file', type=Path)
    command = commands.add_parser('retired')
    command.add_argument('before', type=Path)
    command.add_argument('after', type=Path)
    command.add_argument('dropped', type=int)
    command = commands.add_parser('flagged')
    command.add_argument('before', type=Path)
    command.add_argument('after', type=Path)
    commands.add_parser('packages').add_argument('tree', type=Path)
    command = commands.add_parser('pairs')
    command.add_argument('tree', type=Path)
    command.add_argument('--fault', choices=GAMES, default=None)
    command = commands.add_parser('cut-ledger')
    command.add_argument('tree', type=Path)
    command.add_argument('game', choices=GAMES)
    command = commands.add_parser('newest')
    command.add_argument('folder', type=Path)
    command.add_argument('ending')
    commands.add_parser('no-lock').add_argument('task_folder', type=Path)
    command = commands.add_parser('fresh')
    command.add_argument('tree', type=Path)
    command.add_argument('--results', action='store_true')
    command = commands.add_parser('cut')
    command.add_argument('real_dev', type=Path)
    command.add_argument('tree', type=Path)
    command.add_argument('before')
    given = parser.parse_args(arguments)
    try:
        if given.command == 'identity':
            identity(given.software)
        elif given.command == 'settings':
            settings(given.tree, given.role)
        elif given.command == 'snapshot':
            snapshot(given.tree, given.file)
        elif given.command == 'compare':
            compare(given.first, given.second, given.parts, given.expect)
        elif given.command == 'invented':
            invented(given.software, given.tree, given.draws)
        elif given.command == 'method-files':
            method_files(given.tree, given.method, given.file)
        elif given.command == 'retired':
            retired(given.before, given.after, given.dropped)
        elif given.command == 'flagged':
            flagged(given.before, given.after)
        elif given.command == 'packages':
            packages(given.tree)
        elif given.command == 'pairs':
            pairs(given.tree, given.fault)
        elif given.command == 'cut-ledger':
            cut_ledger(given.tree, given.game)
        elif given.command == 'newest':
            newest(given.folder, given.ending)
        elif given.command == 'no-lock':
            no_lock(given.task_folder)
        elif given.command == 'fresh':
            fresh(given.tree, given.results)
        else:
            cut(given.real_dev, given.tree, given.before)
    except NotAsExpected as reason:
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
