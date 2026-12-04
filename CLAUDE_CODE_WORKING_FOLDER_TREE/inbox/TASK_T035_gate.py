"""TASK_T035's program: the proof of the multiprocessing build on the accepted results (C05), in the scratch folder.

What this file is for
    The multiprocessing build (RAT-140, slices S1 to S6) must give the science the trees hold. The owner's
    decision for the proof (decision log entry 695, RAT-150): one whole rebuild on the accepted results, by the new
    engine at four workers, in a scratch tree under D:\\DELETE_ME\\ that starts from the real DEV tree's stored
    results (made by the engine the trees run now); the two are then compared record by record. This program does
    the steps around that which are not commands of the system: it builds the scratch tree, makes the backup the
    comparison is made against, runs the job and the reports under a watch that measures the elapsed time and the
    memory, compares the science and the reports, and measures the reports' sizes. It prints counts, timings,
    names and check lines only: never a draw, a forecast or a score. It writes only under D:\\DELETE_ME\\.

How it is run (TASK_T035.md gives each command in full; always <DEV's python.exe> -I -B TASK_T035_gate.py ...)
    environment                           the Python, its packages' versions and this PC's processors
    seed <repository> <real DEV tree> <list> <tree> --old-engine <first characters> --workers <n>
                                          a new scratch tree: DEV's software as committed (the list is `git
                                          ls-files a_p_r_i_r_DEV`), a settings file with `workers = n`, and the real
                                          DEV tree's accepted results and results\\research copied by reading; then
                                          the checks that the stored science was made by the old engine from the
                                          accepted results as they are, and that its reports are a usable reference
    backup <tree>                         a backup of the scratch tree as it stands (what the comparison is against)
    run <tree> <output file> [--ipc] research|reports <arguments ...>
                                          the research job (always with --no-update) or the reports' run of the
                                          scratch tree, in a process of its own, its output in the file; this
                                          process only watches: elapsed time, and each second the memory of the job
                                          and of its workers (if psutil is there). --ipc also counts the bytes
                                          the job sends its workers (a measuring run, never the proof's)
    compare-science <tree> <backups>      the system's own proof tool, deploy/compare_science_with_backup.py,
                                          against the one backup made before the rebuild in that folder
    compare-reports <tree> <backups>      every ranking report file that backup holds against the tree's, byte for
                                          byte once the folder of the tree that made them is put for the other's
                                          (and, in a workbook, the widths of its columns apart)
    sizes <tree>                          the reports' folders: files, bytes, and the largest draw's files (what a
                                          worker sends back for one draw)
    Exit code: 0 done or SAME, 1 not as expected or DIFFERENT, 2 refused or not compared; `run` returns its job's.

Which part of the design it carries out
    doc/Predictive_Randomness_Multiprocessing_Design_v0_3.md (RAT-140) section 8 as the owner reduced it (entry
    695), under the runner's rulebook v0.9 section 2A (item 3: real results may be used there; item 7(b): DEV's
    Python as the interpreter only).

Which of the project's own modules it uses (all from the scratch tree, never from the real DEV tree)
    research.code_identity, research.reader, research.science_identity, reporting.inventory,
    reporting.report_settings                                                the checks of `seed`
    research.backup, research.settings                                       `backup`
    research.research_job, reporting.report_job, research.windows_text       `run` (the programs behind
                                                                             Run_Research.bat and Run_Reports.bat)
    research.work_pool                                                       `run --ipc` (its pickler is counted)
    deploy/compare_science_with_backup.py                                    `compare-science`
    REHEARSAL_HELPER (beside this file)                                      the scratch checks and the copying

What uses it
    CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T035.md.
"""
from __future__ import annotations

import argparse
import io
import json
import os
import re
import subprocess
import sys
import time
import zipfile
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))    # -I leaves the script's folder off the path
import REHEARSAL_HELPER as helper                           # noqa: E402  (after the path line above)

# The games, and where a game's reports and their inventory are inside a tree (forward slashes, as a ZIP has them).
GAMES = ('POWERBALL', 'OZLOTTO')
RESEARCH = 'results/research'
INVENTORY_NAME = 'REPORT_INVENTORY.json'
RANKINGS = 'rankings/'
# Files of a reports folder that record the making itself (times, fingerprints): never compared.
SIDE_FILES = ('made_times.csv', INVENTORY_NAME)
# The accepted results of a game: its master and the master's ledger (the only files of source_data a job with
# --no-update reads).
RESULTS_ENDINGS = ('_results_master.csv', '_results_master_ledger.csv')
# The width of a column in a workbook's sheet (<col min="6" max="6" width="41.85" .../>): fitted to the text, which
# includes the folder of the tree that made the workbook.
COLUMN_WIDTH = re.compile(rb'(<col [^>]*?)width="[^"]*"')
# What the backup made before the rebuild is called, and how its file name therefore ends.
REFERENCE_WORDS, REFERENCE_ENDING = 'before the rebuild', '_before_the_rebuild.zip'
# How often the watch looks at the job's memory, in seconds.
WATCH_EVERY = 1.0
MEGABYTE = 1024 * 1024


def tree_imports(tree: Path, with_deploy: bool = False) -> None:
    """Put a scratch tree's own source folders first on the import path (as its launcher's program does)."""
    folders = [tree / 'src', tree / 'src' / 'methods'] + ([tree / 'deploy'] if with_deploy else [])
    sys.path[:0] = [str(folder) for folder in folders]


def environment() -> int:
    """Print the Python running, the versions of the packages the science uses, and this PC's processors."""
    print(sys.version)
    print(sys.prefix)
    usable = os.process_cpu_count() if hasattr(os, 'process_cpu_count') else os.cpu_count()
    print(f'processors: {os.cpu_count()} (usable by this Python: {usable})')
    for name in ('numpy', 'scipy', 'xlsxwriter', 'psutil'):
        try:
            module = __import__(name)
            print(f'{name} {module.__version__}')
        except ImportError:
            print(f'{name}: not installed' + (' (the memory will not be measured)' if name == 'psutil' else ''))
    return 0


def seed(repository: Path, dev: Path, file_list: Path, tree: Path, old_engine: str, workers: int) -> int:
    """Build the scratch tree and check that what was copied is a usable reference. Nothing of the real DEV tree
    is written; its ENVIRONMENT.ini is not read. Returns 0; raises helper.Refused (a STOP) otherwise."""
    tree = helper.inside_scratch(tree)
    role = 'DEV'
    if not tree.name.endswith('_' + role):
        raise helper.Refused(f'{tree}: the scratch tree\'s folder name must end _{role}.')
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
    (tree / 'source_data').mkdir()
    for path in masters:
        copy = tree / 'source_data' / path.name
        copy.write_bytes(path.read_bytes())
        if copy.read_bytes() != path.read_bytes():
            raise helper.Refused(f'{copy} does not read back as its source.')
    print(f'source_data: {len(masters)} files copied by reading from the real DEV tree (each game\'s accepted '
          f'results and their ledger)')
    copied = helper.copy_folder(dev / 'results' / 'research', tree / 'results' / 'research')
    print(f'results/research: {copied} files copied by reading from the real DEV tree')
    tree_imports(tree)
    from reporting import inventory, report_settings
    from research import code_identity, reader, science_identity
    engine, stored = code_identity.infrastructure_fingerprint(tree), code_identity.stored_fingerprint(tree)
    print(f'engine of the software copied (the new engine): {engine[:12]}...; engine the copied results were made '
          f'with: {(stored or "none recorded")[:12]}...')
    if stored is None or not stored.startswith(old_engine):
        raise helper.Refused(f'the results copied from the real DEV tree were not made by the engine {old_engine}... '
                             f'that the trees run: they cannot be the reference.')
    if stored == engine:
        raise helper.Refused('the results copied were made by the software copied: there is nothing to compare.')
    for game_id in GAMES:
        identity = science_identity.read_identity(tree, game_id)
        reports = tree / RESEARCH / game_id / 'reports'
        noted = inventory.read_inventory(reports)
        why = None
        on_file = reader.results_on_file(tree, game_id)
        if identity is None or identity.get('engine_fingerprint') != stored:
            why = 'its stored science identity is missing or names another engine'
        elif identity['results'].get('sha256') != on_file.sha256:
            why = ('its stored science was not made from its accepted results as they are now (no research job has '
                   'run there since its results last changed), so a job here would add to it, not only make it again')
        elif noted is None:
            why = 'it has no report inventory'
        elif noted.made_from.get('engine') != stored or noted.lists != inventory.lists_now(identity):
            why = 'its reports were not made from its stored science'
        elif noted.text_sorts != report_settings.read_settings(tree).text_digest():
            why = ('its reports were made with report settings of the tree\'s own (a REPORT_SETTINGS.ini), which '
                   'the scratch tree does not have')
        elif noted.pending or not noted.held:
            why = f'its reports are not whole ({len(noted.pending)} draws pending, {len(noted.held)} held)'
        if why is not None:
            raise helper.Refused(f'{game_id}: the real DEV tree\'s stored reports are not a usable reference: {why}.')
        print(f'{game_id}: the stored science was made from the accepted results as they are (version '
              f'{on_file.version}, through draw {on_file.last_draw})')
        print(f'{game_id}: the stored reports are a usable reference: made from the stored science; ranking reports '
              f'held for {len(noted.held)} draws (complete coverage: {"yes" if noted.complete else "no"}); '
              f'workbooks asked for {len(noted.workbooks_asked)} draws; none pending; made by the reporting part '
              f'{str(noted.made_from.get("reporting"))[:12]}... in the {noted.made_from["tree"][0]} tree at '
              f'{noted.made_from["tree"][1]}')
    print('SEED PASS')
    return 0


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
    """Stands in for the pickler the job uses for what it sends its workers, to count the bytes (run --ipc)."""
    real = None
    messages = total = largest = 0

    @classmethod
    def dumps(cls, message):
        """Pickle a message as the real pickler does, and count its bytes."""
        data = cls.real.dumps(message)
        size = memoryview(data).nbytes
        cls.messages, cls.total, cls.largest = cls.messages + 1, cls.total + size, max(cls.largest, size)
        return data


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
        from research import work_pool
        CountingPickler.real = work_pool.ForkingPickler
        work_pool.ForkingPickler = CountingPickler
    if kind == 'research':
        from research.research_job import main as job_main
    else:
        from reporting.report_job import main as job_main
    code = job_main(list(arguments), tree)
    if ipc:
        print(f'IPC (the job to its workers): {CountingPickler.messages} messages, '
              f'{CountingPickler.total / MEGABYTE:.1f} MB in all, the largest {CountingPickler.largest} bytes')
    return code


def run(tree: Path, output: Path, kind: str, ipc: bool, arguments: list) -> int:
    """Start the job in a process of its own and watch it: the elapsed time, and each second the memory of the job
    and of the worker processes it started (read only; nothing is ever ended here). Returns the job's exit code."""
    tree, output = helper.inside_scratch(tree), helper.inside_scratch(output)
    if kind == 'research' and '--no-update' not in arguments:
        raise helper.Refused('a research job is started here only with --no-update.')
    try:
        import psutil
    except ImportError:
        psutil = None
    command = [sys.executable, '-I', '-B', str(Path(sys.argv[0]).resolve()), 'child', str(tree),
               *(['--ipc'] if ipc else []), kind, *arguments]
    peaks, most_at_once, most_together = {}, 0, 0
    started = time.perf_counter()
    with open(output, 'wb') as stream:
        job = subprocess.Popen(command, stdout=stream, stderr=subprocess.STDOUT, cwd=str(tree.parent))
        while job.poll() is None:
            time.sleep(WATCH_EVERY)
            if psutil is None:
                continue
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
        print(f'MEMORY (working set, sampled each second): {len(peaks)} processes seen in all, at most '
              f'{most_at_once} at once; all together at most {most_together / MEGABYTE:.0f} MB; each process at '
              f'most, largest first: {", ".join(f"{used / MEGABYTE:.0f}" for used in largest[:12])} MB')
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


def members_differ(old: bytes, new: bytes, old_path: bytes, new_path: bytes) -> bool:
    """Whether two workbooks differ in any member once the old tree's folder is put for the new one's. One thing
    more is left out of the comparison, and only that: the widths of a sheet's columns, which the workbook fits to
    its text, the folder's name included (a longer folder name gives a wider column and nothing else)."""
    def comparable(name: str, data: bytes) -> bytes:
        """A member's bytes with the widths of its columns blanked, if it is a sheet."""
        return COLUMN_WIDTH.sub(rb'\1width=""', data) if name.startswith('xl/worksheets/') else data

    with zipfile.ZipFile(io.BytesIO(old)) as before, zipfile.ZipFile(io.BytesIO(new)) as after:
        if before.namelist() != after.namelist():
            return True
        return any(comparable(name, before.read(name).replace(old_path, new_path))
                   != comparable(name, after.read(name)) for name in before.namelist())


def compare_reports(tree: Path, backups: Path) -> int:
    """Compare every ranking report file the backup holds with the tree's, byte for byte once the folder of the
    tree that made the backup's is replaced by this tree's (each report says which tree made it; in a workbook the
    widths of the columns, fitted to that text, are left out). The other print-outs are counted and named, not
    judged: they print when and where each forecast was made, which a rebuild moves and the science comparison
    allows. backups: the folder that holds the one backup made before the rebuild.
    Returns 0 SAME, 1 DIFFERENT, 2 not compared."""
    tree, backup_path = helper.inside_scratch(tree), reference_backup(backups)
    print(f'the backup compared with: {backup_path.name}')
    different = False
    with zipfile.ZipFile(backup_path) as archive:
        names = archive.namelist()
        for game_id in GAMES:
            top = f'{RESEARCH}/{game_id}/reports/'
            folder = tree / RESEARCH / game_id / 'reports'
            held = [name for name in names if name.startswith(top) and not name.endswith('/')]
            if not any(name.startswith(top + RANKINGS) for name in held) or not (folder / INVENTORY_NAME).is_file():
                print(f'{game_id}: NOT COMPARED: the backup or the tree holds no ranking reports.')
                return 2
            old_place = json.loads(archive.read(top + INVENTORY_NAME))['made_from']['tree'][1]
            new_place = json.loads((folder / INVENTORY_NAME).read_bytes())['made_from']['tree'][1]
            old_path, new_path = old_place.encode('utf-8'), new_place.encode('utf-8')
            total = {'rankings': 0, 'print-outs': 0}
            same = {'rankings': 0, 'print-outs': 0}
            wrong = {'rankings': [], 'print-outs': []}
            books = 0
            for name in held:
                relative = name[len(top):]
                if relative in SIDE_FILES:
                    continue
                kind = 'rankings' if relative.startswith(RANKINGS) else 'print-outs'
                total[kind] += 1
                path = folder / relative
                if not path.is_file():
                    wrong[kind].append(f'{relative} (missing in the tree)')
                    continue
                old, new = archive.read(name), path.read_bytes()
                if relative.endswith('.xlsx'):
                    books += 1
                    differs = members_differ(old, new, old_path, new_path)
                else:
                    differs = old.replace(old_path, new_path) != new
                if differs:
                    wrong[kind].append(f'{relative} (different)')
                else:
                    same[kind] += 1
            in_backup = {name[len(top):] for name in held}
            only_tree = [path for path in folder.rglob('*') if path.is_file()
                         and path.relative_to(folder).as_posix() not in in_backup]
            new_books = sum(path.suffix == '.xlsx' for path in only_tree)
            print(f'{game_id}: the folder of the tree that made the reports: in the backup {old_place}; in the '
                  f'tree {new_place}')
            print(f'{game_id}: RANKING REPORTS: {total["rankings"]} files in the backup ({books} of them workbooks, '
                  f'compared member by member, column widths apart); the same {same["rankings"]}; different or '
                  f'missing {len(wrong["rankings"])}')
            for line in wrong['rankings'][:10]:
                print(f'  {line}')
            print(f'{game_id}: other print-outs (not judged: they print when and where each forecast was made): '
                  f'{total["print-outs"]} files in the backup; the same {same["print-outs"]}; different or '
                  f'missing {len(wrong["print-outs"])}')
            for line in wrong['print-outs'][:20]:
                print(f'  {line}')
            print(f'{game_id}: files in the tree that the backup does not hold: {len(only_tree)} (workbooks: '
                  f'{new_books})')
            different |= bool(wrong['rankings'])
    print('REPORTS: RANKINGS DIFFERENT' if different else 'REPORTS: RANKINGS SAME')
    return 1 if different else 0


def sizes(tree: Path) -> int:
    """Print, for each game, how large its reports are and the largest draw's files (close to the largest answer a
    worker sends back for one draw: the answer is those files' bytes)."""
    tree = helper.inside_scratch(tree)
    for game_id in GAMES:
        folder = tree / RESEARCH / game_id / 'reports'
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
              f'{max(books, default=0)} bytes; the largest draw\'s files together: '
              f'{by_draw.get(largest, 0)} bytes ({largest})')
    print('SIZES DONE')
    return 0


def main(arguments) -> int:
    """The command line. Returns the exit code (see the header)."""
    parser = argparse.ArgumentParser(prog='TASK_T035_gate.py', description=__doc__.split('\n')[0])
    commands = parser.add_subparsers(dest='command', required=True)
    commands.add_parser('environment')
    seeding = commands.add_parser('seed')
    for name in ('repository', 'dev', 'file_list', 'tree'):
        seeding.add_argument(name, type=Path)
    seeding.add_argument('--old-engine', required=True)
    seeding.add_argument('--workers', type=int, required=True)
    for name in ('backup', 'sizes'):
        commands.add_parser(name).add_argument('tree', type=Path)
    for name in ('compare-science', 'compare-reports'):
        comparing = commands.add_parser(name)
        comparing.add_argument('tree', type=Path)
        comparing.add_argument('backups', type=Path)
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
            return environment()
        if chosen.command == 'seed':
            return seed(chosen.repository, chosen.dev, chosen.file_list, chosen.tree, chosen.old_engine,
                        chosen.workers)
        if chosen.command == 'backup':
            return backup(chosen.tree)
        if chosen.command == 'sizes':
            return sizes(chosen.tree)
        if chosen.command == 'compare-science':
            return compare_science(chosen.tree, chosen.backups)
        if chosen.command == 'compare-reports':
            return compare_reports(chosen.tree, chosen.backups)
        if chosen.command == 'child':
            return child(chosen.tree, chosen.kind, chosen.ipc, chosen.arguments)
        return run(chosen.tree, chosen.output, chosen.kind, chosen.ipc, chosen.arguments)
    except helper.Refused as refusal:
        print(f'STOP: {refusal}')
        return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
