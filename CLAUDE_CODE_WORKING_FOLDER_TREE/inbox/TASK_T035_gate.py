"""The program of TASK_T035 and TASK_T036: the multiprocessing build proved on the accepted results (C05).

What this file is for
    The multiprocessing build (RAT-140, slices S1 to S6) must give the science the trees hold. The owner's
    decision for the proof (decision log entry 695, RAT-150): one whole rebuild on the accepted results, by the new
    engine at four workers, in a scratch tree under D:\\DELETE_ME\\ that starts from the real DEV tree's stored
    results (made by the engine the trees run now); the two are then compared record by record. This program does
    the steps around that which are not commands of the system: it builds the scratch tree and proves that what it
    copied is a whole, genuine reference; it makes the backup the comparison is made against; it runs the job and
    the reports under a watch that measures the elapsed time and the memory; it compares the science and the
    reports; it proves that a run of the reports alone changed nothing but added coverage; and it measures the
    reports' sizes. It prints counts, timings, names and check lines only: never a draw's numbers, a forecast or a
    score. It writes only under D:\\DELETE_ME\\.

How it is run (TASK_T035.md gives each command in full; always <DEV's python.exe> -I -B TASK_T035_gate.py ...)
    environment --need-workers <n> --need-gb <g>
                                          the Python, its packages' versions, this PC's processors, memory and free
                                          space; refuses fewer usable processors or less free space than asked
    space --need-gb <g>                   the free space of the scratch folder's drive; refuses less than asked
    seed <repository> <real DEV tree> <list> <tree> --old-engine <prefix> --old-reporting <prefix> --workers <n>
                                          a new scratch tree: DEV's software as committed (the list is `git
                                          ls-files a_p_r_i_r_DEV`), a settings file with `workers = n`, and the real
                                          DEV tree's accepted results, results\\research and job log copied by
                                          reading (rulebook v0.10 section 2A item 3); then the proof that the copy is
                                          a genuine, whole reference (see seed)
    backup <tree>                         a backup of the scratch tree as it stands (what the comparison is against)
    run <tree> <output file> [--ipc] research|reports <arguments ...>
                                          the research job (always with --no-update) or the reports' run of the
                                          scratch tree, in a process of its own, its output in the file; this
                                          process only watches: elapsed time, and each second the memory of the job
                                          and of its workers (with psutil). --ipc also counts the bytes the job
                                          sends its workers and receives from them (a measuring run, never the
                                          proof's)
    compare-science <tree> <backups>      the system's own proof tool, deploy/compare_science_with_backup.py,
                                          against the one backup made before the rebuild in that folder
    compare-reports <tree> <backups>      the tree's reports against that backup's: the same files by name, every
                                          ranking report and companion text the same bytes once the folder of the
                                          tree that made them is put for the other's (in a workbook, also the width
                                          of the columns that hold that folder); the OV-1 and next-draw print-outs
                                          present, not judged (they print when and where each forecast was made).
                                          Where the rebuild marked forecasts "made after their result" that the
                                          backup has as made before (MADE_LATER), the reports that count them are
                                          made again in memory with the backup's marks put back and must then be
                                          the backup's, byte for byte
    resume-check <repository> <list> <tree> <backups>
                                          before a later task carries on in the scratch tree (TASK_T036): no lock;
                                          the tree exactly as its research job left it (against that job's own
                                          backup "after job"); its software the repository's committed software
    manifest <tree> <file>                the size and SHA-256 of every file of the tree, kept in the scratch folder
    check-after-all <tree> <file>         after `Run_Reports ALL --workbooks`: against that manifest, nothing
                                          changed but report files added for the new coverage; the coverage whole;
                                          every file the system wrote (results, records) in the project's form
    sizes <tree>                          the reports' folders: files, bytes, and the largest draw's files (an
                                          estimate of the largest answer a worker sends back for one draw)
    Exit code: 0 done, PASS or SAME; 1 not as expected or DIFFERENT; 2 refused, not compared, or an unexpected
    fault (its account is written to gate_errors.txt in the working folder); `run` returns its job's.

Which part of the design it carries out
    doc/Predictive_Randomness_Multiprocessing_Design_v0_3.md (RAT-140) section 8 as the owner reduced it (entry
    695, RAT-150), with the reviewer's C05-T01 to T04 (exchange/ChatGPT_Multiprocessing_C05_T035_Review_v0_1_
    20261205.md), under the runner's rulebook v0.10 section 2A (item 3: real results and DEV's job log may be used
    there; item 7(b): DEV's Python as the interpreter only).

Which of the project's own modules it uses (all from the scratch tree, never from the real DEV tree)
    research.code_identity, research.science_identity, research.method_flags, research.research_job,
    research.windows_text, reporting.report_inputs, reporting.inventory, reporting.report_settings,
    reporting.report_job, reporting.track_table, reporting.printouts, reporting.fair_laws, reporting.ranking_reports,
    reporting.hit_rates, reporting.method_reports           the checks of `seed`, `compare-reports` and
                                                            `check-after-all` (the system's own rules: load_game,
                                                            staleness, expected_files, scored_draws)
    reporting.report_draws, reporting.measures, reporting.method_table
                                                            `compare-reports`: the reports made again in memory
    research.backup, research.settings                     `backup`
    research.work_pool                                     `run --ipc` (its pickler is counted)
    deploy/compare_science_with_backup.py                  `compare-science`, and the job log's environment
    deploy/file_form.py                                    `check-after-all` (the file-form checker)
    REHEARSAL_HELPER (beside this file)                    the scratch checks and the copying

What uses it
    CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T035.md (which stopped at its step 8: its comparison did not yet
    allow for MADE_LATER) and TASK_T036.md (which carries on from there in the same scratch folder).
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import time
import traceback
import zipfile
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))    # -I leaves the script's folder off the path
import REHEARSAL_HELPER as helper                           # noqa: E402  (after the path line above)

# The games, and where a game's reports and their inventory are inside a tree (forward slashes, as a ZIP has them).
GAMES = ('POWERBALL', 'OZLOTTO')
RESEARCH = 'results/research'
INVENTORY_NAME = 'REPORT_INVENTORY.json'
MADE_TIMES_NAME = 'made_times.csv'
RANKINGS = 'rankings/'
# Files of a reports folder that record the making itself (times, fingerprints): never compared as bytes.
SIDE_FILES = (MADE_TIMES_NAME, INVENTORY_NAME)
# The folders of the print-outs that say when and where each forecast was made (report_job.REPORT_FOLDERS).
PRINT_OUT_FOLDERS = ('next/', 'ov1/')
# The accepted results of a game: its master and the master's ledger (the only files of source_data a job with
# --no-update reads).
RESULTS_ENDINGS = ('_results_master.csv', '_results_master_ledger.csv')
# The one file of the real DEV tree's records folder a task may copy (rulebook v0.10): its job log.
JOB_LOG = 'records/JOB_LOG.jsonl'
# The method flags beside a method's files (research/method_flags.py FLAG_NAMES).
FLAG_NAMES = ('I_AM_INSTALLABLE', 'I_AM_RETIRED', 'IN_PLACE_SINCE')
METHODS = 'src/methods'
# A report settings file of a tree's own; the proof's reference must have been made without one.
REPORT_SETTINGS_NAME = 'REPORT_SETTINGS.ini'
# A column of a workbook's sheet (<col min="6" max="6" width="41.85" .../>), a cell holding a shared string
# (<c r="F12" s="3" t="s"><v>17</v></c>), and one shared string (<si>...</si>).
COLUMN = re.compile(rb'<col min="(\d+)" max="(\d+)"[^>]*?/>')
WIDTH = re.compile(rb' width="[^"]*"')
SHARED_CELL = re.compile(rb'<c r="([A-Z]+)\d+"[^>]*? t="s"[^>]*><v>(\d+)</v>')
SHARED_STRING = re.compile(rb'<si>(.*?)</si>', re.DOTALL)
# What the backup made before the rebuild is called, and how its file name therefore ends.
REFERENCE_WORDS, REFERENCE_ENDING = 'before the rebuild', '_before_the_rebuild.zip'
# How often the watch looks at the job's memory, in seconds.
WATCH_EVERY = 1.0
MEGABYTE = 1024 * 1024
GIGABYTE = 1024 * MEGABYTE
# Where an unexpected fault's whole account is written (in the working folder, which the task puts in the
# scratch folder); only its kind and place are printed.
ERRORS_NAME = 'gate_errors.txt'


def tree_imports(tree: Path, with_deploy: bool = False) -> None:
    """Put a scratch tree's own source folders first on the import path (as its launcher's program does)."""
    folders = [tree / 'src', tree / 'src' / 'methods'] + ([tree / 'deploy'] if with_deploy else [])
    sys.path[:0] = [str(folder) for folder in folders if str(folder) not in sys.path]


def usable_processors() -> int:
    """The processors this Python may use (as research.work_pool.usable_processors counts them)."""
    count = os.process_cpu_count() if hasattr(os, 'process_cpu_count') else os.cpu_count()
    return max(1, count or 1)


def free_space(need_gb: float) -> None:
    """Print the free space of the scratch folder's drive; refuse (helper.Refused) less than need_gb."""
    free = shutil.disk_usage(helper.SCRATCH_ROOT).free / GIGABYTE
    print(f'free space where the scratch folder is ({helper.SCRATCH_ROOT}): {free:.0f} GB (at least {need_gb:g} GB '
          f'needed)')
    if free < need_gb:
        raise helper.Refused(f'only {free:.0f} GB is free where the scratch folder is; {need_gb:g} GB is needed.')


def environment(need_workers: int, need_gb: float) -> int:
    """Print the Python running, the versions of the packages the science uses, this PC's processors and memory,
    and the free space; refuse fewer usable processors than need_workers or less space than need_gb."""
    print(sys.version)
    print(sys.prefix)
    usable = usable_processors()
    print(f'processors: {os.cpu_count()} (usable by this Python: {usable}; at least {need_workers} needed)')
    print(f'the suite\'s worker equality tests will compare 1 worker with {sorted({2, min(4, usable)})} '
          f'(tests/test_research_job_workers.py and test_research_report_workers.py, MORE_WORKERS)')
    for name in ('numpy', 'scipy', 'xlsxwriter', 'psutil'):
        try:
            module = __import__(name)
            print(f'{name} {module.__version__}')
        except ImportError:
            print(f'{name}: not installed' + (' (the memory will not be measured)' if name == 'psutil' else ''))
    try:
        import psutil
        memory = psutil.virtual_memory()
        print(f'physical memory: {memory.total / GIGABYTE:.1f} GB; available now {memory.available / GIGABYTE:.1f} GB')
    except ImportError:
        pass
    free_space(need_gb)
    if usable < need_workers:
        raise helper.Refused(f'this Python may use {usable} processors; the proof runs {need_workers} workers.')
    print('ENVIRONMENT PASS')
    return 0


def space(need_gb: float) -> int:
    """Refuse (helper.Refused) less free space than need_gb where the scratch folder is."""
    free_space(need_gb)
    print('SPACE PASS')
    return 0


def copy_file(source: Path, target: Path) -> None:
    """Copy one file by reading into the scratch folder and read the copy back (helper.Refused if it differs)."""
    target = helper.inside_scratch(target)
    target.parent.mkdir(parents=True, exist_ok=True)
    data = source.read_bytes()
    target.write_bytes(data)
    if target.read_bytes() != data:
        raise helper.Refused(f'{target} does not read back as {source}.')


def flag_files(tree: Path) -> dict:
    """{path from the tree: bytes} of every method flag under a tree's methods folder."""
    root = tree / METHODS
    return {path.relative_to(tree).as_posix(): path.read_bytes() for path in sorted(root.rglob('*'))
            if path.is_file() and path.name in FLAG_NAMES}


def environment_words(old: dict | None, new: dict) -> list:
    """The old and the new environment compared, in a few lines of names and versions only."""
    if old is None:
        return ['the environment the stored results were made with: NOT RECORDED (no line of the job log copied '
                'records it); the comparison below cannot say whether it was this one']
    lines = [f'Python: stored results made with {old["python"]}; this Python {new["python"]} '
             f'({"the same" if old["python"] == new["python"] else "DIFFERENT"})']
    before, now = old['packages'], new['packages']
    same = sorted(name for name in before if now.get(name) == before[name])
    changed = sorted(f'{name} {before[name]} -> {now[name]}' for name in before
                     if name in now and now[name] != before[name])
    gone = sorted(set(before) - set(now))
    added = sorted(set(now) - set(before))
    lines.append(f'packages: {len(same)} the same; {len(changed)} at another version'
                 + (f' ({", ".join(changed)})' if changed else '') + f'; {len(gone)} not installed now'
                 + (f' ({", ".join(gone)})' if gone else '') + f'; {len(added)} installed since'
                 + (f' ({", ".join(added)})' if added else ''))
    return lines


def reference_records(tree: Path, game_id: str, stored_engine: str):
    """A game's stored science read by the system's own load_game, as the engine that made it would read it: the
    engine's fingerprint is taken as the stored one for this one call (in this process only; nothing is written),
    so that every other check of load_game is made (the accepted results; each method's lists against its files
    now; the science identity against the lists, both OV-1 series, the methods and the foreign lists).
    Returns (records, exploratory); raises the system's InputsRefused."""
    from reporting import report_inputs
    from research import code_identity
    real = code_identity.infrastructure_fingerprint
    code_identity.infrastructure_fingerprint = lambda tree_root: stored_engine
    try:
        return report_inputs.load_game(tree, game_id)
    finally:
        code_identity.infrastructure_fingerprint = real


def expected_other_files(records, settings) -> set:
    """The report files beside the ranking reports that a run makes for a game (report_job.make_reports): the
    next-draw print-outs of the draws forecast before their result, both OV-1 print-outs, the README, the CSVs'
    companion texts if CSVs are made, and the two side files."""
    from reporting import hit_rates, method_reports, printouts, ranking_reports, report_settings
    game_id = records.game_id
    names = set(SIDE_FILES) | {printouts.README_NAME}
    waiting = {target for state in records.workable for target, facts in state.targets.items()
               if not facts.result_on_file}
    for draw in waiting:
        names |= set(printouts.next_draw_names(game_id, draw))
    for which in ('exploratory', 'prevailing'):
        names |= set(printouts.ov1_names(game_id, which))
    if settings.wants(report_settings.CSV):
        names |= {ranking_reports.csv_columns_name(game_id), hit_rates.columns_name(game_id),
                  method_reports.columns_name(game_id)}
    return names


def inventory_unlike(records, settings, noted, reporting: str, made_in: list) -> list:
    """What differs between a game's noted inventory and the one the system would note now (reviewer's R01): its
    made_from (the tree, the reporting part, the engine, every method's identity, the foreign and held lists, the
    cutoff), its lists (each method's two lists by size and SHA-256), its accepted results (size and SHA-256) and
    its text sorts, each compared exactly. reporting: the reporting part's fingerprint the reports must have been
    made by; made_in: [role, folder] of the tree that must have made them.
    Returns the names of the parts that differ; [] if none."""
    from reporting import inventory
    from research import science_identity
    identity = science_identity.read_identity(records.tree_root, records.game_id)
    now = inventory.new_inventory(records, identity, reporting, settings.text_digest())
    now.made_from['tree'] = list(made_in)
    unlike = [f'made_from: {key}' for key in sorted(set(noted.made_from) | set(now.made_from))
              if noted.made_from.get(key) != now.made_from.get(key)]
    for part in ('lists', 'results', 'text_sorts'):
        if getattr(noted, part) != getattr(now, part):
            unlike.append(part)
    return unlike


def report_state(records, settings, noted, after_all: bool, reporting: str, made_in: list,
                 reported_to_latest: bool) -> dict:
    """Check a game's reports folder against its inventory and the system's own rules, and print one line of counts. The
    inventory must be exactly what the system would note now (inventory_unlike), made by the reporting part and in
    the tree given; with reported_to_latest, brought up to the latest scored draw. The ranking files must be exactly
    those report_job.expected_files gives for the draws held (a workbook for the latest scored draw and for each
    draw asked for), the other files exactly those expected_other_files gives; nothing pending; the latest scored
    draw held; complete coverage, if noted, of every scored draw; made_times.csv listing every report file, each
    current; every workbook a whole ZIP. With after_all, also complete coverage with a workbook for every scored
    draw.
    Returns {'rankings': names, 'others': names, 'scored': draws, 'workbooks': names}; raises helper.Refused with every
    fault found."""
    from reporting import fair_laws, printouts, report_job
    from reporting.track_table import TrackTable
    from research.windows_text import text_of
    game_id = records.game_id
    folder = printouts.reports_root(records.tree_root, game_id)
    laws = fair_laws.laws_of_game(game_id)
    scored = report_job.scored_draws(TrackTable(records), records)
    held, asked = set(noted.held), set(noted.workbooks_asked)
    latest = scored[-1] if scored else None
    faults = []
    unlike = inventory_unlike(records, settings, noted, reporting, made_in)
    if unlike:
        faults.append('the inventory is not exactly what the system would note now: ' + ', '.join(unlike))
    if reported_to_latest and noted.reported_to != latest:
        faults.append('the inventory does not note the reports as brought up to the latest scored draw')
    if noted.pending:
        faults.append(f'{len(noted.pending)} draws pending')
    if not held <= set(scored):
        faults.append(f'{len(held - set(scored))} draws held that are not scored')
    if latest is None or latest not in held:
        faults.append('the latest scored draw has no ranking reports')
    if noted.complete and held != set(scored):
        faults.append(f'coverage is noted complete, but {len(set(scored) - held)} scored draws are not held')
    if after_all and not (noted.complete and held == set(scored) and asked == set(scored)):
        faults.append('ALL --workbooks did not leave complete coverage with a workbook asked for every scored draw')
    with_book = (asked | ({latest} if latest is not None else set())) & held
    rankings = set()
    for draw in held:
        for names in report_job.expected_files(game_id, draw, settings, laws, draw in with_book).values():
            rankings |= names
    others = expected_other_files(records, settings)
    on_disk = {path.relative_to(folder).as_posix() for path in folder.rglob('*') if path.is_file()}
    ranking_disk = report_job.ranking_files_on_disk(folder)
    missing = sorted((rankings - ranking_disk) | (others - (on_disk - ranking_disk)))
    unexpected = sorted((ranking_disk - rankings) | ((on_disk - ranking_disk) - others))
    if missing:
        faults.append(f'{len(missing)} report files missing (first: {", ".join(missing[:5])})')
    if unexpected:
        faults.append(f'{len(unexpected)} report files that the rules do not give (first: '
                      f'{", ".join(unexpected[:5])})')
    times = folder / MADE_TIMES_NAME
    rows = list(csv.reader(io.StringIO(text_of(times.read_bytes(), str(times))))) if times.is_file() else []
    listed = {row[0]: row[2] for row in rows[1:] if len(row) == 3}
    if set(listed) != on_disk - set(SIDE_FILES):
        faults.append(f'made_times.csv lists {len(listed)} files; {len(on_disk - set(SIDE_FILES))} are on disk; '
                      f'not listed {len(on_disk - set(SIDE_FILES) - set(listed))}, listed but absent '
                      f'{len(set(listed) - on_disk)}')
    not_current = sorted(name for name, status in listed.items() if status != printouts.CURRENT)
    if not_current:
        faults.append(f'{len(not_current)} files NOT CURRENT in made_times.csv (first: {not_current[0]})')
    books = sorted(name for name in ranking_disk if name.endswith('.xlsx'))
    broken = []
    for name in books:
        try:
            with zipfile.ZipFile(folder / name) as book:
                if book.testzip() is not None:
                    broken.append(name)
        except zipfile.BadZipFile:
            broken.append(name)
    if broken:
        faults.append(f'{len(broken)} workbooks are not whole ZIP files (first: {broken[0]})')
    print(f'{game_id}: reports: ranking reports held for {len(held)} of {len(scored)} scored draws (complete '
          f'coverage: {"yes" if noted.complete else "no"}; workbooks asked for {len(asked)} draws); ranking files '
          f'expected {len(rankings)}, on disk {len(ranking_disk)}; other report files expected {len(others)}, on '
          f'disk {len(on_disk - ranking_disk)}; missing {len(missing)}, unexpected {len(unexpected)}; workbooks '
          f'{len(books)}, whole ZIP files {len(books) - len(broken)}; made_times.csv: {len(listed)} files listed, '
          f'NOT CURRENT {len(not_current)}; pending {len(noted.pending)}; inventory exactly current: '
          f'{"no" if unlike else "yes"}')
    if faults:
        raise helper.Refused(f'{game_id}: the reports are not as the system\'s rules give them: ' + '; '.join(faults))
    return {'rankings': rankings, 'others': others, 'scored': scored, 'workbooks': books}


def seed(repository: Path, dev: Path, file_list: Path, tree: Path, old_engine: str, old_reporting: str,
         workers: int) -> int:
    """Build the scratch tree and prove that what was copied is a genuine, whole reference: the software's method
    flags are the real DEV tree's; the stored science was made by the old engine, from the accepted results as
    they are, by the methods' files as they are, and matches its identity in every list and series (the system's
    own load_game); the stored reports were made by the old reporting part from that science, with the default
    report settings, are current by the system's own staleness rule, and are whole by its own rules of which files
    a run makes. Nothing of the real DEV tree is written; its ENVIRONMENT.ini is not read. Returns 0; raises
    helper.Refused (a STOP) otherwise."""
    tree = helper.inside_scratch(tree)
    role = 'DEV'
    if not tree.name.endswith('_' + role):
        raise helper.Refused(f'{tree}: the scratch tree\'s folder name must end _{role}.')
    if (dev / REPORT_SETTINGS_NAME).exists():
        raise helper.Refused(f'the real DEV tree has a {REPORT_SETTINGS_NAME} of its own: its reports were not made '
                             f'with the default report settings that the scratch tree has.')
    helper.copy_dev(repository, file_list, tree, None)
    stem, folder = tree.name[:-len(role) - 1], tree.parent
    lines = ['[environment]', f'role = {role}', f'workers = {workers}']
    for name in helper.ROLES:
        lines += [f'[{name}]', f'tree_root = {helper.inside_scratch(folder / f"{stem}_{name}")}',
                  f'backup_root = {helper.inside_scratch(folder / helper.BACKUPS_FOLDER / name)}']
    (tree / 'ENVIRONMENT.ini').write_bytes(('\r\n'.join(lines) + '\r\n').encode('ascii'))
    print('\n'.join(lines))
    print('every path above lies under ' + str(helper.SCRATCH_ROOT))
    masters = sorted(path for path in (dev / 'source_data').iterdir()
                     if path.is_file() and path.name.endswith(RESULTS_ENDINGS))
    for path in masters:
        copy_file(path, tree / 'source_data' / path.name)
    print(f'source_data: {len(masters)} files copied by reading from the real DEV tree (each game\'s accepted '
          f'results and their ledger)')
    copied = helper.copy_folder(dev / 'results' / 'research', tree / 'results' / 'research')
    print(f'results/research: {copied} files copied by reading from the real DEV tree')
    log = dev / JOB_LOG
    if log.is_file():
        copy_file(log, tree / JOB_LOG)
        print(f'{JOB_LOG}: copied by reading from the real DEV tree (the one file of its records folder copied)')
    else:
        print(f'{JOB_LOG}: the real DEV tree has none')
    theirs, ours = flag_files(dev), flag_files(tree)
    unlike = sorted(name for name in set(theirs) | set(ours) if theirs.get(name) != ours.get(name))
    print(f'method flags: {len(theirs)} in the real DEV tree, {len(ours)} in the copy; different, missing or '
          f'unexpected: {len(unlike)}')
    if unlike:
        raise helper.Refused(f'the method flags of the copy are not the real DEV tree\'s: {unlike[:5]}')
    tree_imports(tree, with_deploy=True)
    import compare_science_with_backup as proof
    from reporting import inventory, report_settings
    from research import code_identity, research_job, science_identity
    old_environment = proof.environment_of((tree / JOB_LOG).read_bytes() if (tree / JOB_LOG).is_file() else b'',
                                           JOB_LOG)
    for line in environment_words(old_environment, research_job.environment_versions()):
        print(line)
    engine, stored = code_identity.infrastructure_fingerprint(tree), code_identity.stored_fingerprint(tree)
    print(f'engine of the software copied (the new engine): {engine[:12]}...; engine the copied results were made '
          f'with: {(stored or "none recorded")[:12]}...')
    if stored is None or not stored.startswith(old_engine):
        raise helper.Refused(f'the results copied from the real DEV tree were not made by the engine {old_engine}... '
                             f'that the trees run: they cannot be the reference.')
    if stored == engine:
        raise helper.Refused('the results copied were made by the software copied: there is nothing to compare.')
    settings = report_settings.read_settings(tree)
    for game_id in GAMES:
        try:
            records, _ = reference_records(tree, game_id, stored)
        except Exception as refusal:
            raise helper.Refused(f'{game_id}: the stored science is not a usable reference: {refusal}') from None
        records.role = role
        identity = science_identity.read_identity(tree, game_id)
        print(f'{game_id}: the stored science, read by the system\'s own rules: made by the old engine from the '
              f'accepted results as they are (version {records.results.version}, through draw '
              f'{records.results.last_draw}); {len(identity["methods"])} methods\' lists and both OV-1 series match '
              f'its identity (size and SHA-256) and each list was made by its method\'s files as they are')
        noted = inventory.read_inventory(printouts_folder(tree, game_id))
        if noted is None:
            raise helper.Refused(f'{game_id}: the stored reports have no inventory.')
        made_by = noted.made_from.get('tree') or ['', '']
        if not str(noted.made_from.get('reporting')).startswith(old_reporting) or made_by[0] != role:
            raise helper.Refused(f'{game_id}: the stored reports were not made by the reporting part '
                                 f'{old_reporting}... in a DEV tree.')
        now = inventory.new_inventory(records, identity, noted.made_from['reporting'], settings.text_digest())
        now.made_from['tree'] = made_by          # the one difference a copy must make: the tree's folder
        reasons = inventory.staleness(noted, now, records).reasons
        if reasons or noted.results != inventory.file_identity_of(records.results.raw):
            raise helper.Refused(f'{game_id}: the stored reports are not current with the stored science: '
                                 + ('; '.join(reasons) or 'the accepted results they note are not the file on disk'))
        print(f'{game_id}: the stored reports were made by the reporting part {old_reporting}... in the DEV tree at '
              f'{made_by[1]}, from this science, with the default report settings, and are current by the '
              f'system\'s staleness rule')
        report_state(records, settings, noted, after_all=False, reporting=noted.made_from['reporting'],
                     made_in=made_by, reported_to_latest=False)
    print('SEED PASS')
    return 0


def printouts_folder(tree: Path, game_id: str) -> Path:
    """A game's reports folder in a tree."""
    return tree / RESEARCH / game_id / 'reports'


def backup(tree: Path) -> int:
    """Make a backup of the scratch tree as it stands, as Backup.bat does, and print its name."""
    tree = helper.inside_scratch(tree)
    tree_imports(tree)
    from research import backup as backups
    from research.settings import read_settings
    started = time.perf_counter()
    path = helper.inside_scratch(backups.make_backup(read_settings(tree), REFERENCE_WORDS, datetime.now()))
    if not path.name.endswith(REFERENCE_ENDING):
        raise helper.Refused(f'the backup {path.name} was not named as expected ({REFERENCE_ENDING}).')
    with zipfile.ZipFile(path) as archive:
        count = len(archive.namelist())
    print(f'backup: {path}')
    print(f'{count} files; {path.stat().st_size / MEGABYTE:.0f} MB; made in {time.perf_counter() - started:.0f} s')
    print('BACKUP MADE')
    return 0


class CountingPickler:
    """Stands in for the pickler the job uses for what it sends its workers (research.work_pool's ForkingPickler)
    and for what it receives from them (multiprocessing.connection's), to count the bytes (run --ipc)."""
    real = None
    sent = {'messages': 0, 'bytes': 0, 'largest': 0}
    received = {'messages': 0, 'bytes': 0, 'largest': 0}

    @staticmethod
    def count(totals: dict, size: int) -> None:
        """Add one message of size bytes to the totals."""
        totals['messages'] += 1
        totals['bytes'] += size
        totals['largest'] = max(totals['largest'], size)

    @classmethod
    def dumps(cls, message, protocol=None):
        """Pickle a message as the real pickler does, and count its bytes as sent."""
        data = cls.real.dumps(message, protocol)
        cls.count(cls.sent, memoryview(data).nbytes)
        return data

    @classmethod
    def loads(cls, data, *arguments, **keywords):
        """Unpickle a message received as the real pickler does, and count its bytes as received."""
        cls.count(cls.received, memoryview(data).nbytes)
        return cls.real.loads(data, *arguments, **keywords)


class ReceivingPickler(CountingPickler):
    """multiprocessing.connection's pickler in the job: counts what it receives (Connection.recv); what it sends
    through Connection.send (none of the job's own messages: those are counted above) is passed on uncounted."""

    @classmethod
    def dumps(cls, message, protocol=None):
        """Pickle as the real pickler does, uncounted."""
        return cls.real.dumps(message, protocol)


def child(tree: Path, kind: str, ipc: bool, arguments: list) -> int:
    """The job itself, in its own process: the program behind Run_Research.bat or Run_Reports.bat, for a scratch
    tree, with its standard streams set as the launcher's program sets them."""
    tree = helper.inside_scratch(tree)
    if kind == 'research' and '--no-update' not in arguments:
        raise helper.Refused('a research job is started here only with --no-update.')
    tree_imports(tree)
    from research.windows_text import set_up_standard_streams
    set_up_standard_streams()
    if ipc:
        from multiprocessing import connection
        from research import work_pool
        CountingPickler.real = ReceivingPickler.real = work_pool.ForkingPickler
        work_pool.ForkingPickler = CountingPickler
        connection._ForkingPickler = ReceivingPickler
    if kind == 'research':
        from research.research_job import main as job_main
    else:
        from reporting.report_job import main as job_main
    code = job_main(list(arguments), tree)
    if ipc:
        for words, totals in (('sent by the job to its workers', CountingPickler.sent),
                              ('received by the job from its workers', ReceivingPickler.received)):
            print(f'IPC ({words}, as pickled; this measuring run only): {totals["messages"]} messages, '
                  f'{totals["bytes"] / MEGABYTE:.1f} MB in all, the largest {totals["largest"]} bytes')
    return code


def run(tree: Path, output: Path, kind: str, ipc: bool, arguments: list) -> int:
    """Start the job in a process of its own and watch it: the elapsed time, and each second the memory of the job
    and of the worker processes it started, and the PC's available memory (read only; nothing is ever ended
    here). Returns the job's exit code."""
    tree, output = helper.inside_scratch(tree), helper.inside_scratch(output)
    if kind == 'research' and '--no-update' not in arguments:
        raise helper.Refused('a research job is started here only with --no-update.')
    try:
        import psutil
    except ImportError:
        psutil = None
    command = [sys.executable, '-I', '-B', '-u', str(Path(sys.argv[0]).resolve()), 'child', str(tree),
               *(['--ipc'] if ipc else []), kind, *arguments]
    peaks, most_at_once, most_together = {}, 0, 0
    lowest_available, swap_before, swap_most = None, None, 0
    if psutil is not None:
        swap_before = psutil.swap_memory().used
    started = time.perf_counter()
    with open(output, 'wb') as stream:
        job = subprocess.Popen(command, stdout=stream, stderr=subprocess.STDOUT, cwd=str(tree.parent))
        while job.poll() is None:
            time.sleep(WATCH_EVERY)
            if psutil is None:
                continue
            available = psutil.virtual_memory().available
            lowest_available = available if lowest_available is None else min(lowest_available, available)
            swap_most = max(swap_most, psutil.swap_memory().used)
            try:
                own = psutil.Process(job.pid)
                family = [own] + own.children(recursive=True)
            except psutil.Error:
                continue
            together = 0
            for process in family:
                try:
                    used = process.memory_info().rss
                except psutil.Error:
                    continue
                together += used
                peaks[process.pid] = max(peaks.get(process.pid, 0), used)
            most_at_once, most_together = max(most_at_once, len(family)), max(most_together, together)
    elapsed = time.perf_counter() - started
    print(f'RUN {kind} {" ".join(arguments)}: exit code {job.returncode}; elapsed {elapsed:.0f} s '
          f'({elapsed / 60:.1f} minutes)')
    if psutil is None:
        print('MEMORY: not measured (psutil is not installed in this Python)')
    else:
        # The processes are the job's own, its workers, and (in a Windows environment) the small python.exe that
        # starts the real one; they are not told apart here: each one's largest figure is given, largest first.
        largest = sorted((used for used in peaks.values()), reverse=True)
        print(f'MEMORY (working sets, sampled each second; a working set counts pages shared with other processes, '
              f'so the sum overstates what they used together): {len(peaks)} processes seen in all, at most '
              f'{most_at_once} at once; the sum at one moment at most {most_together / MEGABYTE:.0f} MB; each '
              f'process at most, largest first: {", ".join(f"{used / MEGABYTE:.0f}" for used in largest[:12])} MB; '
              f'the PC\'s available memory at least {(lowest_available or 0) / GIGABYTE:.1f} GB during the run; '
              f'swap in use {swap_before / GIGABYTE:.1f} GB before, at most {swap_most / GIGABYTE:.1f} GB during')
    return job.returncode


def reference_backup(folder: Path) -> Path:
    """The one backup made before the rebuild in a scratch tree's backup folder. Refuses (helper.Refused) unless
    there is exactly one."""
    folder = helper.inside_scratch(folder)
    found = sorted(folder.glob(f'*{REFERENCE_ENDING}')) if folder.is_dir() else []
    if len(found) != 1:
        raise helper.Refused(f'{folder} does not hold exactly one backup ending {REFERENCE_ENDING}: '
                             f'{[path.name for path in found]}')
    return found[0]


def compare_science(tree: Path, backups: Path) -> int:
    """The system's own proof: the tree's methods, forecasts, scores and both OV-1 series against those of the
    backup made before the rebuild (the one in the folder given)."""
    tree, backup_path = helper.inside_scratch(tree), reference_backup(backups)
    tree_imports(tree, with_deploy=True)
    import compare_science_with_backup as proof
    return proof.compare(tree, str(backup_path), say=print)


def path_columns(sheet: bytes, strings: list, path: bytes) -> set:
    """The columns (1 for A) of a sheet that hold a shared string with the tree's folder in it."""
    holding = {str(index).encode() for index, text in enumerate(strings) if path in text}
    columns = set()
    for letters, index in SHARED_CELL.findall(sheet):
        if index in holding:
            number = 0
            for letter in letters:
                number = number * 26 + letter - ord('A') + 1
            columns.add(number)
    return columns


def workbook_differs(old: bytes, new: bytes, old_path: bytes, new_path: bytes) -> tuple:
    """Whether two workbooks differ once the old tree's folder is put for the new one's, in any member; in a sheet,
    the width of a column is set aside only where that column holds the folder (the width is fitted to its text).
    Returns (differs, the number of column widths set aside)."""
    set_aside = 0
    with zipfile.ZipFile(io.BytesIO(old)) as before, zipfile.ZipFile(io.BytesIO(new)) as after:
        if before.namelist() != after.namelist():
            return True, 0
        strings = SHARED_STRING.findall(after.read('xl/sharedStrings.xml')) \
            if 'xl/sharedStrings.xml' in after.namelist() else []
        for name in before.namelist():
            was, now = before.read(name).replace(old_path, new_path), after.read(name)
            if was == now:
                continue
            if not name.startswith('xl/worksheets/'):
                return True, set_aside
            columns = path_columns(now, strings, new_path)

            def blanked(data: bytes) -> bytes:
                """The sheet with the widths of the folder's columns blanked."""
                def one(match):
                    if set(range(int(match.group(1)), int(match.group(2)) + 1)) <= columns:
                        return WIDTH.sub(b' width=""', match.group(0))
                    return match.group(0)
                return COLUMN.sub(one, data)
            if blanked(was) != blanked(now):
                return True, set_aside
            set_aside += sum(1 for one, two in zip(COLUMN.findall(was), COLUMN.findall(now)) if one != two) or 1
    return False, set_aside


def load_tree_game(tree: Path, game_id: str):
    """(records, noted inventory, report settings) of a game of a scratch tree whose engine made its science."""
    from reporting import inventory, report_settings
    from reporting.report_inputs import load_game
    from research.settings import read_settings
    try:
        records, _ = load_game(tree, game_id)
    except Exception as refusal:                     # the system's InputsRefused, in its own words
        raise helper.Refused(f'{game_id}: the tree\'s stored science cannot be read for its reports: {refusal}') \
            from None
    records.role = read_settings(tree).role
    return records, inventory.read_inventory(printouts_folder(tree, game_id)), report_settings.read_settings(tree)


def draws_in_words(draws) -> str:
    """A few draw numbers in words: '1711', '1709, 1710, 1711', or '1650 to 1711' for more than five."""
    draws = sorted(draws)
    if len(draws) > 5:
        return f'{draws[0]} to {draws[-1]}'
    return ', '.join(str(draw) for draw in draws) or 'none'


def draw_of_name(name: str) -> int:
    """The draw a ranking file belongs to, from its name: 1160 for 'rankings/d01160/rank_POWERBALL_d01160.xlsx'."""
    return int(name.split('/')[1][1:])


def marks_of(lines) -> dict:
    """{target: made before its result was on file (True) or after (False)} of a forecast list's lines (bytes or
    text lines of forecasts.jsonl; the header line is passed over)."""
    marks = {}
    for line in lines:
        record = json.loads(line)
        if record.get('line') == 'TARGET':
            marks[record['content']['target']] = not record['envelope'].get('target_result_on_file')
    return marks


def marks_moved(tree: Path, archive, names, game_id: str) -> dict:
    """The forecasts the rebuild marked "made after the result" that the backup has as "made before" (the science
    comparison's allowed difference MADE_LATER): {method identity: set of targets}. Refuses (helper.Refused) a
    mark that moved the other way, or a list or line that is in one and not the other (the science comparison
    judges those; this is only a guard)."""
    top = f'{RESEARCH}/{game_id}/variants/'
    moved = {}
    for name in sorted(n for n in names if n.startswith(top) and n.endswith('/forecasts.jsonl')):
        identity = '/'.join(name[len(top):].split('/')[:2])
        path = tree / name
        if not path.is_file():
            raise helper.Refused(f'{game_id}: {identity}: its forecast list is in the backup and not in the tree.')
        old = marks_of(archive.read(name).splitlines())
        new = marks_of(path.read_bytes().splitlines())
        if set(old) != set(new):
            raise helper.Refused(f'{game_id}: {identity}: its forecast list has other targets than the backup\'s.')
        back = sorted(target for target in old if new[target] and not old[target])
        if back:
            raise helper.Refused(f'{game_id}: {identity}: {len(back)} forecasts are marked made before their result '
                                 f'in the tree and after it in the backup (first: draw {back[0]}).')
        targets = {target for target in old if old[target] and not new[target]}
        if targets:
            moved[identity] = targets
    return moved


def with_old_marks(records, moved: dict) -> int:
    """Put back, in this process's copy of a game's records only (nothing is written), the "made before its
    result was on file" mark of each forecast in moved. Returns how many were put back."""
    count = 0
    for state in records.states:
        for target in moved.get(state.variant.identity, ()):
            state.targets[target].result_on_file = False
            count += 1
    return count


def remade(records, settings, draws, with_book) -> dict:
    """The ranking files of the draws given, made in this process by the system's own report maker from the
    records as they are in memory (report_draws.make_draw: bytes only, nothing written), prepared as
    report_job.make_rankings prepares them. with_book: the draws that keep a workbook.
    Returns {name from the reports folder: bytes}; raises helper.Refused if any could not be made."""
    from reporting import fair_laws, measures, method_table, report_draws, report_job
    from reporting.track_table import TrackTable
    game_id = records.game_id
    laws = fair_laws.laws_of_game(game_id)
    snapshots = list(TrackTable(records).snapshots(draws))
    history = method_table.MethodHistory(records)
    asked = set()
    for draw, rows in snapshots:
        asked |= measures.requests_of(laws, rows)
    for draw, rows in snapshots:
        asked |= method_table.requests_of(history, laws, [rows])
    answers = fair_laws.answer(laws, asked)
    text_sorts, method_sorts = settings.sorts_with_text(laws), settings.method_sorts_with_text(laws)
    files = {}
    for draw, rows in snapshots:
        expected = report_job.expected_files(game_id, draw, settings, laws, draw in with_book)
        kinds = sorted(kind for kind, names in expected.items() if names)
        made = report_draws.make_draw(records, history, draw, rows, answers, kinds, text_sorts, method_sorts)
        failures = [made['failure']] + [part['failure'] for part in made['kinds'].values()]
        if any(failure is not None for failure in failures):
            raise helper.Refused(f'{game_id} draw {draw}: its reports could not be made again in memory.')
        for part in made['kinds'].values():
            files.update(part['files'])
        if set(files) & set().union(*expected.values()) != set().union(*expected.values()):
            raise helper.Refused(f'{game_id} draw {draw}: making its reports again gave other files than expected.')
    return files


def compare_reports(tree: Path, backups: Path) -> int:
    """Compare the tree's reports with those of the backup made before the rebuild: first the tree's own reports
    by the system's rules (current by its staleness rule, whole by report_state), then the same coverage as the
    backup's (draws held, complete, workbooks asked), the same files by name (none missing, none unexpected), and
    every ranking report and companion text (README, the CSVs' column texts) the same bytes once the folder of the
    tree that made the backup's is put for this tree's (in a workbook, also the width of each column holding that
    folder). The OV-1 and next-draw print-outs are present in both but not judged: they print when and where each
    forecast was made, which a rebuild moves and the science comparison allows field by field.
    One thing a rebuild changes that the reports show (decision log entry 412; the science comparison's allowed
    difference MADE_LATER): a forecast made before its result was on file is, made again, marked made after it.
    The ranking reports of a draw at or after such a forecast's target count it, and a next-draw print-out exists
    only for a draw forecast before its result. Those reports are judged exactly all the same: the marks the
    backup has are put back in this process's copy of the records (marks_moved, with_old_marks; nothing is
    written), the system's own report maker makes those draws' files again in memory (remade), and they must be
    the backup's files byte for byte; and the names the system's rules give for those records must be the
    backup's names.
    backups: the folder that holds the one backup made before the rebuild. Returns 0 SAME, 1 DIFFERENT, 2 not
    compared."""
    tree, backup_path = helper.inside_scratch(tree), reference_backup(backups)
    tree_imports(tree)
    from reporting import inventory
    from research import code_identity, science_identity
    print(f'the backup compared with: {backup_path.name}')
    different = False
    with zipfile.ZipFile(backup_path) as archive:
        names = archive.namelist()
        for game_id in GAMES:
            top = f'{RESEARCH}/{game_id}/reports/'
            folder = printouts_folder(tree, game_id)
            old_names = {name[len(top):] for name in names if name.startswith(top) and not name.endswith('/')}
            if top + INVENTORY_NAME not in names or not (folder / INVENTORY_NAME).is_file():
                print(f'{game_id}: NOT COMPARED: the backup or the tree holds no report inventory.')
                return 2
            records, noted, settings = load_tree_game(tree, game_id)
            identity = science_identity.read_identity(tree, game_id)
            now = inventory.new_inventory(records, identity, code_identity.reporting_fingerprint(tree),
                                          settings.text_digest())
            reasons = inventory.staleness(noted, now, records).reasons
            print(f'{game_id}: the tree\'s reports are current by the system\'s staleness rule: '
                  f'{"no" if reasons else "yes"}' + (f' ({"; ".join(reasons)})' if reasons else ''))
            different |= bool(reasons)
            report_state(records, settings, noted, after_all=False, reporting=code_identity.reporting_fingerprint(tree),
                         made_in=[records.role, str(tree)], reported_to_latest=True)
            old = json.loads(archive.read(top + INVENTORY_NAME))
            same_coverage = (set(old['held']) == noted.held and old['complete'] == noted.complete
                             and set(old['workbooks_asked']) == noted.workbooks_asked)
            print(f'{game_id}: coverage the same as the backup\'s (draws held, complete, workbooks asked for): '
                  f'{"yes" if same_coverage else "NO"}')
            different |= not same_coverage
            new_names = {path.relative_to(folder).as_posix() for path in folder.rglob('*') if path.is_file()}
            old_place = old['made_from']['tree'][1]
            new_place = noted.made_from['tree'][1]
            old_path, new_path = old_place.encode('utf-8'), new_place.encode('utf-8')
            # The forecasts the rebuild marked made after their result; the draws whose ranking reports count them.
            moved = marks_moved(tree, archive, names, game_id)
            moved_count = sum(len(targets) for targets in moved.values())
            moved_targets = sorted(set().union(*moved.values())) if moved else []
            touched = sorted(draw for draw in noted.held if moved_targets and draw >= moved_targets[0])
            again = {}
            print(f'{game_id}: forecasts made before their result in the backup and marked made after it by the '
                  f'rebuild (the science comparison\'s MADE_LATER): {moved_count}'
                  + (f', of {len(moved)} methods, for draws {draws_in_words(moved_targets)}; ranking reports '
                     f'that count them: those of {len(touched)} draws ({draws_in_words(touched)})'
                     if moved else ''))
            if moved:
                latest = max(noted.held)
                with_book = (set(noted.workbooks_asked) | {latest}) & set(touched)
                as_now = remade(records, settings, touched, with_book)
                on_disk_same = sum((folder / name).read_bytes() == data for name, data in as_now.items())
                print(f'{game_id}: the report maker run in this process on the records as they are gives the files '
                      f'on disk for those draws, byte for byte: {on_disk_same} of {len(as_now)}')
                different |= on_disk_same != len(as_now)
                put_back = with_old_marks(records, moved)
                again = remade(records, settings, touched, with_book)
                expected_names = (set(again) | {name for name in new_names if name.startswith(RANKINGS)
                                                and draw_of_name(name) not in touched}
                                  | expected_other_files(records, settings))
                print(f'{game_id}: with those {put_back} marks put back (in memory only), the system\'s own report '
                      f'maker made the reports of {len(touched)} draws again: {len(again)} files')
            else:
                expected_names = new_names
            missing, unexpected = sorted(old_names - expected_names), sorted(expected_names - old_names)
            counts = {'rankings': [0, 0], 'texts': [0, 0], 'print-outs': [0, 0]}
            wrong, books, widths = [], 0, 0
            for name in sorted(old_names & expected_names):
                if name in SIDE_FILES:
                    continue
                kind = ('rankings' if name.startswith(RANKINGS)
                        else 'print-outs' if name.startswith(PRINT_OUT_FOLDERS) else 'texts')
                if kind == 'print-outs':
                    counts[kind][0] += name in new_names
                    continue
                counts[kind][0] += 1
                was = archive.read(top + name)
                now_bytes = again[name] if name in again else (folder / name).read_bytes()
                if name.endswith('.xlsx'):
                    books += 1
                    differs, aside = workbook_differs(was, now_bytes, old_path, new_path)
                    widths += aside
                else:
                    differs = was.replace(old_path, new_path) != now_bytes
                if differs:
                    wrong.append(name)
                else:
                    counts[kind][1] += 1
            by_marks = sum(data != (folder / name).read_bytes() for name, data in again.items())
            print(f'{game_id}: the folder of the tree that made the reports: in the backup {old_place}; in the '
                  f'tree {new_place}')
            only_old, only_new = sorted(old_names - new_names), sorted(new_names - old_names)
            from reporting import printouts
            explained = {name for target in moved_targets for name in printouts.next_draw_names(game_id, target)}
            unexplained = sorted(set(only_old) - explained) + only_new
            print(f'{game_id}: files by name: {len(old_names)} in the backup, {len(new_names)} in the tree; in the '
                  f'backup only {len(only_old)}'
                  + (' (each the next-draw print-out of a draw whose forecasts the rebuild marked made after its '
                     'result)' if only_old and not set(only_old) - explained else '')
                  + f'; in the tree only {len(only_new)}; not explained {len(unexplained)}; against the names the '
                  f'system\'s rules give' + (' with the marks put back' if moved else '')
                  + f': missing {len(missing)}; not in the backup {len(unexpected)}')
            for name in unexplained[:10]:
                print(f'  {name} (not explained)')
            for name in (missing + unexpected)[:10]:
                print(f'  {name} ({"missing" if name in missing else "not in the backup"})')
            print(f'{game_id}: RANKING REPORTS: {counts["rankings"][0]} compared ({books} of them workbooks, member '
                  f'by member, {widths} column widths set aside, each of a column holding the tree\'s folder); the '
                  f'same {counts["rankings"][1]}'
                  + (f' ({len(again)} of them compared as made again with the marks put back; {by_marks} of those '
                     f'are other bytes on disk, by the marks alone)' if moved else ''))
            print(f'{game_id}: companion texts (README, the CSVs\' column texts): {counts["texts"][0]} compared; the '
                  f'same {counts["texts"][1]}')
            print(f'{game_id}: OV-1 and next-draw print-outs: {counts["print-outs"][0]} present in both, not judged')
            for name in wrong[:10]:
                print(f'  {name} (different)')
            different |= bool(missing or unexpected or wrong or unexplained)
    print('REPORTS: DIFFERENT' if different else 'REPORTS: SAME')
    return 1 if different else 0


def resume_check(repository: Path, file_list: Path, tree: Path, backups: Path) -> int:
    """Before a task carries on in a scratch tree an earlier task left: the scratch folder and every folder on the
    way to the tree are ordinary folders; the tree holds no lock; the tree is exactly as its research job left it
    (every file the job's own backup "after job" holds is the same bytes in the tree, and the tree holds no other
    file, the settings of what a backup holds applied); and its software is the repository's committed software
    (the list is `git ls-files a_p_r_i_r_DEV`), byte for byte. Read-only. Returns 0; raises helper.Refused."""
    tree, backups = helper.inside_scratch(tree), helper.inside_scratch(backups)
    real = Path(os.path.realpath(helper.SCRATCH_ROOT))
    odd = [str(folder) for folder in [tree, *tree.parents]
           if str(folder).startswith(str(helper.SCRATCH_ROOT)) and (folder.is_symlink()
                                                                    or os.path.realpath(folder) != str(folder))]
    print(f'real path of the scratch folder: {real}; folders on the way that are links or junctions: {odd}')
    if os.path.normcase(str(real)) != os.path.normcase(str(helper.SCRATCH_ROOT)) or odd or not tree.is_dir():
        raise helper.Refused(f'{tree} is not an ordinary folder under an ordinary {helper.SCRATCH_ROOT}.')
    tree_imports(tree)
    from research import backup as backup_rules
    from research.tree_lock import LOCK_NAME, RECORDS_FOLDER
    lock = tree / RECORDS_FOLDER / LOCK_NAME
    print(f'the tree\'s lock file: {"PRESENT" if lock.exists() else "none"}')
    if lock.exists():
        raise helper.Refused(f'{lock} exists: a command is running in the tree, or one ended without releasing it.')
    found = sorted(backups.glob('*_after_job.zip'))
    if len(found) != 1:
        raise helper.Refused(f'{backups} does not hold exactly one backup ending _after_job.zip.')
    in_tree = set(backup_rules.files_to_back_up(tree))
    with zipfile.ZipFile(found[0]) as archive:
        held = {name for name in archive.namelist() if not name.endswith('/')}
        unlike = sorted(name for name in held & in_tree if archive.read(name) != (tree / name).read_bytes())
    gone, new = sorted(held - in_tree), sorted(in_tree - held)
    print(f'the tree against its job\'s own backup {found[0].name}: {len(held)} files in the backup, {len(in_tree)} '
          f'in the tree; changed {len(unlike)}, gone {len(gone)}, new {len(new)}')
    for name in (unlike + gone + new)[:10]:
        print(f'  {name}')
    if unlike or gone or new:
        raise helper.Refused('the scratch tree is not as its research job left it.')
    names = [line.strip() for line in file_list.read_text(encoding='utf-8').splitlines() if line.strip()]
    if not names or not all(name.startswith(helper.DEV_PREFIX) for name in names):
        raise helper.Refused(f'{file_list} does not list files of {helper.DEV_PREFIX} only.')
    other = [name for name in names
             if not (tree / name[len(helper.DEV_PREFIX):]).is_file()
             or (repository / name).read_bytes() != (tree / name[len(helper.DEV_PREFIX):]).read_bytes()]
    print(f'the tree\'s software against the repository\'s committed software: {len(names)} files listed; different '
          f'or missing {len(other)}')
    if other:
        raise helper.Refused(f'the scratch tree\'s software is not the repository\'s (first: {other[0]}).')
    print('RESUME CHECK PASS')
    return 0


def manifest_of(tree: Path) -> dict:
    """{path from the tree: [size, SHA-256]} of every file of a tree."""
    found = {}
    for path in sorted(tree.rglob('*')):
        if path.is_file():
            data = path.read_bytes()
            found[path.relative_to(tree).as_posix()] = [len(data), hashlib.sha256(data).hexdigest()]
    return found


def manifest(tree: Path, output: Path) -> int:
    """Keep the size and SHA-256 of every file of the tree in a file of the scratch folder."""
    tree, output = helper.inside_scratch(tree), helper.inside_scratch(output)
    found = manifest_of(tree)
    output.write_bytes(json.dumps(found, sort_keys=True).encode('ascii'))
    print(f'manifest: {len(found)} files, {sum(size for size, _ in found.values()) / MEGABYTE:.0f} MB, kept in '
          f'{output}')
    print('MANIFEST MADE')
    return 0


def check_after_all(tree: Path, kept: Path) -> int:
    """After `Run_Reports ALL --workbooks`, against the manifest kept after the rebuild: every file outside the reports
    folders (the software, the method flags, the accepted results and their ledger, the science, its identity, the
    job log) the same bytes; in the reports folders, every file kept the same bytes but the two side files, none
    removed, and the files added all ranking reports; then each game's reports whole by the system's rules with a
    workbook for every scored draw and its inventory exactly current (R01); then every file the system wrote in the
    tree (its results and records folders) in the project's form (deploy/file_form.py, RAT-142; nothing is
    rewritten; the accepted results are the real DEV tree's, copied, not written here: RAT-148).
    Returns 0 PASS, 1 FAULTS."""
    tree, kept = helper.inside_scratch(tree), helper.inside_scratch(kept)
    tree_imports(tree, with_deploy=True)
    import file_form
    before, after = json.loads(kept.read_bytes()), manifest_of(tree)
    reports = tuple(f'{RESEARCH}/{game_id}/reports/' for game_id in GAMES)
    outside = [name for name in set(before) | set(after) if not name.startswith(reports)]
    changed = sorted(name for name in outside if before.get(name) != after.get(name))
    inside_before = {name for name in before if name.startswith(reports)}
    inside_after = {name for name in after if name.startswith(reports)}
    removed = sorted(inside_before - inside_after)
    altered = sorted(name for name in inside_before & inside_after
                     if before[name] != after[name] and name.rsplit('/', 1)[-1] not in SIDE_FILES)
    added = sorted(inside_after - inside_before)
    not_rankings = [name for name in added if not any(name.startswith(top + RANKINGS) for top in reports)]
    print(f'outside the reports folders: {len(outside)} files; changed, removed or added: {len(changed)}')
    print(f'reports folders: {len(inside_before)} files before, {len(inside_after)} after; removed {len(removed)}; '
          f'changed (the two side files apart) {len(altered)}; added {len(added)}, of which not ranking reports '
          f'{len(not_rankings)}')
    for name in (changed + removed + altered + not_rankings)[:10]:
        print(f'  {name}')
    faults = bool(changed or removed or altered or not_rankings)
    from research import code_identity
    for game_id in GAMES:
        records, noted, settings = load_tree_game(tree, game_id)
        try:
            report_state(records, settings, noted, after_all=True, reporting=code_identity.reporting_fingerprint(tree),
                         made_in=[records.role, str(tree)], reported_to_latest=True)
        except helper.Refused as refusal:
            print(f'  {refusal}')
            faults = True
    files = file_form.files_under(tree, ('results', 'records'), False)
    form_faults = file_form.faults_of_files(tree, files)
    print(f'file form (RAT-142): {len(files)} files checked; faults {len(form_faults)}')
    for fault in form_faults[:10]:
        print(f'  {fault.path}: {fault.what}')
    faults |= bool(form_faults)
    print('AFTER ALL: FAULTS' if faults else 'AFTER ALL: PASS')
    return 1 if faults else 0


def sizes(tree: Path) -> int:
    """Print, for each game, how large its reports are and the largest draw's files (an estimate of the largest
    answer a worker sends back for one draw: the answer is those files' bytes, with a little more)."""
    tree = helper.inside_scratch(tree)
    for game_id in GAMES:
        folder = printouts_folder(tree, game_id)
        files = [path for path in folder.rglob('*') if path.is_file()]
        by_draw, books = {}, []
        for path in files:
            relative = path.relative_to(folder).as_posix()
            if relative.startswith(RANKINGS):
                draw = relative.split('/')[1]
                by_draw[draw] = by_draw.get(draw, 0) + path.stat().st_size
                if path.suffix == '.xlsx':
                    books.append(path.stat().st_size)
        largest = max(by_draw, key=by_draw.get) if by_draw else None
        print(f'{game_id}: reports: {len(files)} files, {sum(path.stat().st_size for path in files) / MEGABYTE:.0f} '
              f'MB; draws with ranking reports: {len(by_draw)}; workbooks: {len(books)}, the largest '
              f'{max(books, default=0)} bytes; the largest draw\'s files together (an estimate of the largest '
              f'reply for one draw): {by_draw.get(largest, 0)} bytes ({largest})')
    print('SIZES DONE')
    return 0


def unexpected_fault(fault: BaseException) -> int:
    """Say an unexpected fault by its kind and place only (its message could quote a file's contents), and write
    its whole account to gate_errors.txt in the working folder if that lies in the scratch folder. Returns 2."""
    frames = traceback.extract_tb(fault.__traceback__)
    where = frames[-1] if frames else None
    print(f'STOP: an unexpected fault: {type(fault).__name__}' + (
        f' at {Path(where.filename).name} line {where.lineno} ({where.name})' if where else ''))
    try:
        target = helper.inside_scratch(Path.cwd() / ERRORS_NAME)
        with open(target, 'a', encoding='utf-8', newline='\r\n') as stream:
            stream.write(''.join(traceback.format_exception(fault)) + '\n')
        print(f'its whole account is in {target} (kept in the scratch folder; not for the report)')
    except (helper.Refused, OSError):
        print('its whole account could not be kept (the working folder is not in the scratch folder)')
    return 2


def main(arguments) -> int:
    """The command line. Returns the exit code (see the header)."""
    parser = argparse.ArgumentParser(prog='TASK_T035_gate.py', description=__doc__.split('\n')[0])
    commands = parser.add_subparsers(dest='command', required=True)
    checking = commands.add_parser('environment')
    checking.add_argument('--need-workers', type=int, required=True)
    checking.add_argument('--need-gb', type=float, required=True)
    commands.add_parser('space').add_argument('--need-gb', type=float, required=True)
    seeding = commands.add_parser('seed')
    for name in ('repository', 'dev', 'file_list', 'tree'):
        seeding.add_argument(name, type=Path)
    seeding.add_argument('--old-engine', required=True)
    seeding.add_argument('--old-reporting', required=True)
    seeding.add_argument('--workers', type=int, required=True)
    for name in ('backup', 'sizes'):
        commands.add_parser(name).add_argument('tree', type=Path)
    for name in ('compare-science', 'compare-reports'):
        comparing = commands.add_parser(name)
        comparing.add_argument('tree', type=Path)
        comparing.add_argument('backups', type=Path)
    for name in ('manifest', 'check-after-all'):
        keeping = commands.add_parser(name)
        keeping.add_argument('tree', type=Path)
        keeping.add_argument('file', type=Path)
    resuming = commands.add_parser('resume-check')
    for name in ('repository', 'file_list', 'tree', 'backups'):
        resuming.add_argument(name, type=Path)
    for name in ('run', 'child'):
        running = commands.add_parser(name)
        running.add_argument('tree', type=Path)
        if name == 'run':
            running.add_argument('output', type=Path)
        running.add_argument('--ipc', action='store_true')
        running.add_argument('kind', choices=('research', 'reports'))
        running.add_argument('arguments', nargs=argparse.REMAINDER)
    chosen = parser.parse_args(arguments)
    for stream in (sys.stdout, sys.stderr):         # names and paths are printed whatever the console's code page
        stream.reconfigure(encoding='utf-8', errors='backslashreplace')
    try:
        if chosen.command == 'environment':
            return environment(chosen.need_workers, chosen.need_gb)
        if chosen.command == 'space':
            return space(chosen.need_gb)
        if chosen.command == 'seed':
            return seed(chosen.repository, chosen.dev, chosen.file_list, chosen.tree, chosen.old_engine,
                        chosen.old_reporting, chosen.workers)
        if chosen.command == 'backup':
            return backup(chosen.tree)
        if chosen.command == 'sizes':
            return sizes(chosen.tree)
        if chosen.command == 'compare-science':
            return compare_science(chosen.tree, chosen.backups)
        if chosen.command == 'compare-reports':
            return compare_reports(chosen.tree, chosen.backups)
        if chosen.command == 'manifest':
            return manifest(chosen.tree, chosen.file)
        if chosen.command == 'resume-check':
            return resume_check(chosen.repository, chosen.file_list, chosen.tree, chosen.backups)
        if chosen.command == 'check-after-all':
            return check_after_all(chosen.tree, chosen.file)
        if chosen.command == 'child':
            return child(chosen.tree, chosen.kind, chosen.ipc, chosen.arguments)
        return run(chosen.tree, chosen.output, chosen.kind, chosen.ipc, chosen.arguments)
    except helper.Refused as refusal:
        print(f'STOP: {refusal}')
        return 2
    except Exception as fault:                       # noqa: BLE001  (said by kind and place; kept in full apart)
        return unexpected_fault(fault)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
