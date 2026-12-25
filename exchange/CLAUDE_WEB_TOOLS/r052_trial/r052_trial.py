"""The measuring program of R-052's trial (stage 5), run by the project owner in his DEV tree.

What this file is for
    The ratified design says what the trial must show (papers A and B, below). The owner builds the databases himself;
    this program then measures and checks, and writes one report. From DEV's DB folder:
      DB_PYTHON.bat <this file> POWERBALL    everything for one game (OZLOTTO likewise; run each once)
      DB_PYTHON.bat <this file> FINISH       after Backup.bat and the Ctrl+C check: the backup, the projection
    At stage 6, in the i5's PROD (or any tree), with a NEW folder for each game, which this program makes, for example
      DB_PYTHON.bat <this file> POWERBALL E:\\a_p_r_i_r\\a_p_r_i_r_transfer\\R052_STAGE_6_POWERBALL
    it measures and checks the same, but makes no second build: nothing at all is written in the tree. A folder that is
    there already, or one inside the tree, is refused before anything is written (the reviewer's S6-R1).
    Where the PC's RAM is too small for the database (the design's 75 per cent), the parts in memory do not apply and
    are said so: the measures on disk stand, and it is no failure.
    What it writes: files in D:\\DELETE_ME\\R052_TRIAL (its report, copies of a database, saves), and, for OZLOTTO only,
    one second build in DB, by DB_BUILD.bat, into which it loads the small table it made. It opens the owner's first
    build of each game read-only and shows by its SHA-256 that nothing changed it. It deletes nothing, ends no process,
    touches no network, starts no research job and never the results updater.
    The report holds counts, sizes, times and yes or no. It holds no draw's numbers and no method's results.
    Exit code: 0 every check as expected; 1 not; 2 it could not begin.

Which part of the design it carries out
    doc/Predictive_Randomness_R052_Delivery_And_Working_Design_v0_8.md (RAT-193) section 12, stage 5;
    doc/Predictive_Randomness_R052_Model_And_Loader_Design_v0_8.md (RAT-193) sections 4.5, 4.6, 8 and 10.

Which of the project's own modules it uses (DB_PYTHON.bat makes them importable)
    db_session    connect, save, save_as, size_check, installed_ram
    db_build      TREE_ROOT
    research.settings   read_settings (where the backups lie)
    The comparison of the tree's files with the database reads both by its own few lines, not by the loader's.
"""
from __future__ import annotations

import contextlib
import csv
import ctypes
import hashlib
import json
import sqlite3
import subprocess
import sys
import time
import zipfile
from pathlib import Path

import db_build
import db_session
from research.settings import read_settings

WORK = Path(r'D:\DELETE_ME\R052_TRIAL')
REPORT = WORK / 'R052_TRIAL_REPORT.txt'
TREE, DB = db_build.TREE_ROOT, db_build.TREE_ROOT / 'DB'
GAMES = ('POWERBALL', 'OZLOTTO')
# How long one timed question may take before it is stopped and said to be too slow, in seconds.
PATIENCE = 300
# Five more years: about this many more draws of each game (paper A, section 10).
FIVE_YEARS = 260
MB, GB = 1024 ** 2, 1024 ** 3
# A statement that runs for hours unless it is stopped: for the owner's own Ctrl+C.
LONG_QUERY = '''-- R-052's trial: this runs for hours. Let it run about ten seconds, then press Ctrl+C.
CREATE TABLE ctrl_c_test (n INTEGER) STRICT;
INSERT INTO ctrl_c_test VALUES (1);
WITH RECURSIVE counter (n) AS (SELECT 1 UNION ALL SELECT n + 1 FROM counter WHERE n < 100000000000)
SELECT count(*) AS counted FROM counter;
'''


class Trial:
    """What one run says and finds. wrong: the checks that were not as expected."""

    def __init__(self, title: str):
        self.wrong, self.checks = [], 0
        self.started = time.perf_counter()
        self.say(f'\n==== R-052 TRIAL - {title} - {time.strftime("%Y-%m-%d %H:%M")} ====')

    def say(self, text: str) -> None:
        """Print a line and add it to the report."""
        print(text, flush=True)
        with open(REPORT, 'a', encoding='ascii', errors='replace', newline='\r\n') as file:
            file.write(text + '\n')

    def part(self, title: str) -> None:
        """Begin a part."""
        self.say(f'\n-- {title}  [{time.perf_counter() - self.started:.0f} s so far]')

    def check(self, words: str, so) -> bool:
        """Say whether a thing is as expected."""
        self.checks += 1
        self.say(f'  {"yes" if so else "NO "}  {words}')
        if not so:
            self.wrong.append(words)
        return bool(so)

    @contextlib.contextmanager
    def guarded(self, title: str):
        """A part whose own fault is said and does not stop the parts after it."""
        self.part(title)
        try:
            yield
        except (OSError, sqlite3.Error, ValueError, KeyError, IndexError, StopIteration, MemoryError,
                zipfile.BadZipFile, db_session.DatabaseRefused) as fault:
            self.check(f'this part ran to its end ({type(fault).__name__}: {fault})', False)

    def end(self) -> int:
        """Say how the run came out. Returns the exit code."""
        self.say('')
        if self.wrong:
            self.say(f'NOT ALL AS EXPECTED: {len(self.wrong)} of {self.checks} checks:')
            for words in self.wrong:
                self.say(f'  {words}')
        else:
            self.say(f'ALL {self.checks} CHECKS AS EXPECTED')
        self.say(f'The report: {REPORT}')
        return 1 if self.wrong else 0


# ---- Small helpers. ----

def sha256(path: Path) -> str:
    """A file's SHA-256, read a part at a time."""
    with open(path, 'rb') as file:
        return hashlib.file_digest(file, 'sha256').hexdigest()


def peak_memory() -> int | None:
    """The most physical memory this process has held so far, in bytes, from Windows; None if it does not say."""
    class Counters(ctypes.Structure):
        """Windows' own PROCESS_MEMORY_COUNTERS."""
        _fields_ = [('size', ctypes.c_ulong), ('faults', ctypes.c_ulong)] + [
            (name, ctypes.c_size_t) for name in ('peak', 'now', 'a', 'b', 'c', 'd', 'pagefile', 'peak_pagefile')]
    try:
        kernel = ctypes.WinDLL('kernel32')
        kernel.GetCurrentProcess.restype = ctypes.c_void_p
        counters = Counters()
        counters.size = ctypes.sizeof(Counters)
        asked = kernel.K32GetProcessMemoryInfo(ctypes.c_void_p(kernel.GetCurrentProcess()), ctypes.byref(counters),
                                               counters.size)
        return counters.peak if asked else None
    except (AttributeError, OSError):
        return None


def gigabytes(size: int | None) -> str:
    """A size in words."""
    return 'not known' if size is None else f'{size / GB:.2f} GB' if size >= GB / 10 else f'{size / MB:.1f} MB'


def one(database, sql: str, *values):
    """The one value of a question."""
    return database.execute(sql, values).fetchone()[0]


def bat(trial: Trial, name: str, words: str) -> tuple:
    """Run one of DB's launchers as it is typed in DB, timed. Returns (exit code, seconds, what it printed)."""
    begun = time.perf_counter()
    done = subprocess.run(f'cmd.exe /d /s /c ""{DB / name}" {words}"', cwd=str(DB), stdout=subprocess.PIPE,
                          stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL)
    seconds = time.perf_counter() - begun
    trial.say(f'  {name} {words}: exit code {done.returncode}, {seconds:.1f} s')
    return done.returncode, seconds, done.stdout.decode('utf-8', errors='replace')


def counts_of(database) -> dict:
    """The rows of every ordinary table."""
    names = [row[0] for row in database.execute(
        "SELECT name FROM sqlite_schema WHERE type = 'table' AND name NOT LIKE 'sqlite_%' ORDER BY name")]
    return {name: one(database, f'SELECT count(*) FROM "{name}"') for name in names}


# ---- The database against the tree's own files. ----

def field_for(acronym: str, heading: str, fields: set) -> str | None:
    """The field a CSV heading is kept in, by the rule the guide gives (part 4), or None if the table has none."""
    for ending, word in (('.rank', 'RANKING_'), ('.tags', 'RANKTAGS_'), ('', '')):
        if heading.endswith(ending):
            stem = heading[:len(heading) - len(ending)] if ending else heading
            name = f'{acronym}_{word}{stem.replace(".", "_").replace("-", "_")}'
            if name in fields:
                return name
    return None


def same_value(text: str, value) -> bool:
    """Whether a CSV cell and a field hold the same: '-' is a missing value; yes and no are 1 and 0; a number is
    compared as a number, to its last bit."""
    if text == '-' or value is None:
        return text == '-' and value is None
    if isinstance(value, str):
        return text == value
    if text in ('yes', 'no'):
        return value == (text == 'yes')
    return float(text) == value


def compare_reports(trial: Trial, database, game: str, table: str, acronym: str, ending: str, draws: list) -> None:
    """Every cell of a kind of ranking CSV at some draws, against the wide table's row for it."""
    fields = {row[1] for row in database.execute(f'PRAGMA table_info({table})')}
    active = {row[0] for row in database.execute('SELECT var_identity FROM variant')}
    cells = rows = left_out = 0
    different, no_field = [], set()
    for draw in draws:
        path = TREE / f'results/research/{game}/reports/rankings/d{draw:05d}/rank_{game}_d{draw:05d}{ending}.csv'
        with open(path, encoding='utf-8-sig', newline='') as file:
            for line in csv.DictReader(file):
                if line['line'] not in active:
                    left_out += 1
                    continue
                key, values = f'{acronym}_drw_number = ? AND {acronym}_var_identity = ?', [draw, line['line']]
                if 'readout' in line:
                    key, values = f'{key} AND {acronym}_type = ?', [*values, line['readout']]
                database.row_factory = sqlite3.Row
                row = database.execute(f'SELECT * FROM {table} WHERE {key}', values).fetchone()
                database.row_factory = None
                rows += 1
                if row is None:
                    different.append(f'{draw} {line["line"]}: no row')
                    continue
                for heading, text in line.items():
                    field = field_for(acronym, heading, fields)
                    if field is None:
                        no_field.add(heading)
                        continue
                    cells += 1
                    if not same_value(text, row[field]):
                        different.append(f'{draw} {line["line"]} {heading}')
    trial.say(f'  {table}: {len(draws)} draws, {rows} rows of active methods ({left_out} of retired ones, left out by '
              f'the rule), {cells:,} cells compared')
    trial.say(f'  headings with no field of their own in {table}: {", ".join(sorted(no_field))}')
    trial.check(f'every one of those cells is the same in {table}'
                + (f' (NOT: {len(different)}, the first {different[:5]})' if different else ''),
                cells and not different)


def compare_with_the_tree(trial: Trial, database, game: str) -> None:
    """Every draw's numbers, every forecast's and score's place, and the ranking CSVs of some draws."""
    with open(TREE / f'source_data/{game}_results_master.csv', encoding='utf-8-sig', newline='') as file:
        lines = list(csv.reader(file))
    first = lines[0].index('Drawn_1') if 'Drawn_1' in lines[0] else 2
    told = {int(line[0]): [int(cell) for cell in line[first:] if cell.strip().isdigit()] for line in lines[1:]}
    held = {}
    for draw, number in database.execute("SELECT dnm_drw_number, dnm_number FROM drawn_number ORDER BY 1, "
                                         "CASE dnm_role WHEN 'MAIN' THEN 1 WHEN 'SUPPLEMENTARY' THEN 2 ELSE 3 END, "
                                         "dnm_drawn_order"):
        held.setdefault(draw, []).append(number)
    differing = [draw for draw in told if held.get(draw) != told[draw]]
    trial.check(f'the numbers of all {len(told)} accepted draws are the results file\'s, in order'
                + (f' (NOT: {len(differing)} draws)' if differing else ''), told and held.keys() == told.keys()
                and not differing)
    for kind, table, column in (('forecasts', 'forecast', 'fct'), ('scores', 'scoring', 'scg')):
        in_files = {}
        for identity, in database.execute('SELECT var_identity FROM variant ORDER BY var_identity'):
            path = TREE / f'results/research/{game}/variants/{identity}/{kind}.jsonl'
            with open(path, encoding='utf-8') as file:
                in_files[identity] = sum(1 for line in file if json.loads(line).get('line') != 'HEADER')
        in_tables = dict(database.execute(f'SELECT {column}_var_identity, count(*) FROM {table} GROUP BY 1'))
        unlike = [name for name, number in in_files.items() if in_tables.get(name, 0) != number]
        trial.check(f'{kind}: {sum(in_files.values()):,} lines in the files of {len(in_files)} methods, and as many '
                    f'rows for each' + (f' (NOT: {unlike[:5]})' if unlike else ''), not unlike)
    for kind, table, acronym, ending in (('TRACKS', 'track_result', 'trk', ''),
                                         ('METHODS', 'method_result', 'mth', '_methods')):
        loaded = [row[0] for row in database.execute('SELECT rcv_drw_number FROM report_coverage WHERE rcv_kind = ? '
                                                     'AND rcv_is_loaded = 1 ORDER BY 1', (kind,))]
        asked = one(database, 'SELECT count(*) FROM report_endpoint WHERE rep_is_eligible = 1')
        trial.say(f'  {kind}: {len(loaded)} reports loaded of the {asked} draws a report can run to')
        if loaded:
            chosen = sorted({loaded[0], loaded[-1], *loaded[::max(1, len(loaded) // 8)]})
            compare_reports(trial, database, game, table, acronym, ending, chosen)


# ---- The timed questions. ----

def statements_of(path: Path) -> list:
    """The statements of a file of SQL, one by one."""
    found, so_far = [], ''
    for line in path.read_text(encoding='utf-8').splitlines(keepends=True):
        so_far += line
        if sqlite3.complete_statement(so_far):
            found.append(so_far)
            so_far = ''
    return found


def questions(database) -> list:
    """The questions to be timed: (words, the statements)."""
    identity = one(database, 'SELECT max(var_identity) FROM variant')
    last = one(database, 'SELECT max(trk_drw_number) FROM track_result')
    middle = one(database, 'SELECT trk_drw_number FROM track_result GROUP BY 1 ORDER BY 1 LIMIT 1 OFFSET (SELECT '
                           'count(DISTINCT trk_drw_number) / 2 FROM track_result)')
    own = [
        ('a lookup: one track at one draw, all its fields',
         f"SELECT * FROM track_result WHERE trk_drw_number = {last} AND trk_var_identity = '{identity}' AND "
         f"trk_type = 'TOP'"),
        ('one track through every draw, all its fields',
         f"SELECT * FROM track_result WHERE trk_var_identity = '{identity}' AND trk_type = 'TOP'"),
        ('a ranking at a past draw, in its order',
         f'SELECT trk_RANKING_MR0, trk_var_identity, trk_type FROM track_result WHERE trk_drw_number = {middle} ORDER '
         f'BY 1, 2, 3'),
        ('one measure of every track at every draw, averaged',
         'SELECT trk_var_identity, trk_type, avg(trk_main_excess_a_draw) FROM track_result GROUP BY 1, 2'),
        ('the tall view: every measure of every track at one draw',
         f'SELECT vtm_mea_id, count(*), sum(vtm_Z_low IS NULL) FROM v_track_measure WHERE vtm_drw_number = {middle} '
         f'GROUP BY 1'),
        ('the tall view: one measure at every draw',
         "SELECT count(*), sum(vtm_Z_low IS NULL) FROM v_track_measure WHERE vtm_mea_id = 'MR7.MAIN'"),
        ('every number\'s score, all forecasts', 'SELECT fnm_bar_id, count(*), min(fnm_drw_number), '
                                                 'max(fnm_drw_number) FROM forecast_number GROUP BY 1')]
    examples = [(f'example {path.name}', path) for path in sorted((DB / 'examples').glob('*.sql'))]
    return [(words, [sql]) for words, sql in own] + [(words, statements_of(path)) for words, path in examples]


def ask(database, statements: list) -> tuple:
    """Run a question's statements. Returns (seconds, rows, a digest of the answer), or (seconds, None, why)."""
    begun, rows, digest = time.perf_counter(), 0, hashlib.sha256()
    database.set_progress_handler(lambda: time.perf_counter() - begun > PATIENCE, 1_000_000)
    try:
        for statement in statements:
            for row in database.execute(statement):
                rows += 1
                digest.update(repr(row).encode('utf-8'))
        return time.perf_counter() - begun, rows, digest.hexdigest()
    except sqlite3.OperationalError as fault:
        return time.perf_counter() - begun, None, str(fault)
    finally:
        database.set_progress_handler(None, 0)
        database.rollback()


def ask_all(trial: Trial, database, words: str) -> dict:
    """Every question once, timed. Returns the answers by the question's words."""
    found = {}
    trial.say(f'  {"seconds":>9}  {"rows":>9}  {words}')
    for name, statements in questions(database):
        seconds, rows, answer = ask(database, statements)
        found[name] = (seconds, rows, answer)
        shown = 'STOPPED' if rows is None else f'{rows:,}'
        trial.say(f'  {seconds:>9.3f}  {shown:>9}  {name}' + (f' ({answer})' if rows is None else ''))
    trial.check(f'no question took more than {PATIENCE} s or failed', all(rows is not None for _, rows, _ in
                                                                         found.values()))
    for name in [row[0] for row in database.execute("SELECT name FROM temp.sqlite_schema WHERE type = 'table'")]:
        database.execute(f'DROP TABLE temp."{name}"')
    return found


# ---- One game. ----

def the_first_build(trial: Trial, game: str) -> Path:
    """The owner's own build: the latest of the game when the trial first looked, written down so that the second build
    does not take its place."""
    noted = WORK / f'first_build_{game}.txt'
    if noted.is_file():
        return Path(noted.read_text(encoding='utf-8').strip())
    session = db_session.connect(game, readonly=True, say=lambda line: None)
    path = session.found.path
    session.close()
    noted.write_text(str(path), encoding='utf-8')
    trial.say(f'The build this trial works from: {path.name} (written down in {noted.name})')
    return path


def tools_start(trial: Trial, path: Path) -> None:
    """The two shipped programs start, and what the shell says of each table's room."""
    tools = DB / 'system' / 'tools'
    done = subprocess.run([str(tools / 'sqlite3.exe'), '-version'], capture_output=True, stdin=subprocess.DEVNULL)
    trial.say(f'  SQLite in Python {sqlite3.sqlite_version}; in the shell '
              f'{done.stdout.decode("ascii", "replace")[:30]}')
    trial.check('sqlite3.exe starts', done.returncode == 0)
    done = subprocess.run([str(tools / 'sqldiff.exe'), '--summary', '--table', 'game', str(path), str(path)],
                          capture_output=True, stdin=subprocess.DEVNULL)
    trial.check('sqldiff.exe starts, and finds a file the same as itself', done.returncode == 0
                and b'0 changes' in done.stdout)
    room = "SELECT name || '|' || sum(pgsize) FROM dbstat GROUP BY name ORDER BY sum(pgsize) DESC"
    done = subprocess.run([str(tools / 'sqlite3.exe'), '-batch', '-init', 'NUL', '-list', '-noheader', '-readonly',
                           str(path), room], capture_output=True, stdin=subprocess.DEVNULL)
    sizes = dict(line.rsplit('|', 1) for line in done.stdout.decode('utf-8', 'replace').splitlines() if '|' in line)
    sizes = {name: int(size) for name, size in sizes.items()}
    if trial.check('the shell says how much room each table takes', sizes):
        (WORK / f'sizes_{path.stem}.json').write_text(json.dumps(sizes), encoding='utf-8')
        for name, size in list(sizes.items())[:14]:
            trial.say(f'    {gigabytes(size):>12}  {name}')
        trial.say(f'    the dictionary: {sizes.get("dictionary", 0) / MB:.2f} MB')


def check_the_size_check(trial: Trial) -> None:
    """Part 6: the design's guard on work in memory, one byte below, at and one byte above three quarters of the RAM.
    Where Windows gives neither figure of RAM there is no such limit to try, and the guard is to refuse any size (the
    reviewer's S6-R2)."""
    ram = db_session.installed_ram() or db_session.usable_ram()
    if ram:
        limit = ram * 3 // 4
        cases = (('one byte below the limit', limit - 1, True), ('at the limit', limit, True),
                 ('one byte above the limit', limit + 1, False))
    else:
        trial.say('  Windows gives neither figure of this PC\'s RAM: the three cases about the limit DO NOT APPLY.')
        cases = (('the RAM unknown, 1 byte asked', 1, False),)
    for words, asked, allowed in cases:
        try:
            said, passed = db_session.size_check(asked), True
        except db_session.DatabaseRefused as refusal:
            said, passed = str(refusal), False
        trial.say(f'  | {said}')
        trial.check(f'{words}: {"allowed" if allowed else "declined"}', passed == allowed)


def in_memory_and_back(trial: Trial, game: str, copy: Path, saved: Path, on_disk: dict, disk_counts: dict) -> int:
    """Parts 4 and 5: the copy worked in in memory, and saved. on_disk, disk_counts: the answers and the rows of part 3.
    Returns how many rows the research made there has (0 if it was not reached)."""
    made = 0
    with trial.guarded('4. The same in memory, with research tables made there'):
        trial.say(f'  peak memory of this program before loading: {gigabytes(peak_memory())}')
        begun = time.perf_counter()
        database = db_session.connect(str(copy), memory=True, say=lambda line: trial.say(f'  | {line}'))
        with contextlib.closing(database):
            trial.say(f'  loaded into memory in {time.perf_counter() - begun:.1f} s; peak {gigabytes(peak_memory())}')
            trial.check(f'every table has the file\'s rows ({len(disk_counts)} tables, '
                        f'{sum(disk_counts.values()):,} rows)', counts_of(database) == disk_counts)
            trial.check('SQLite finds the copy in memory sound', one(database, 'PRAGMA integrity_check') == 'ok')
            in_memory = ask_all(trial, database, 'in memory')
            trial.check('every answer is the same as on disk', all(in_memory[name][1:] == on_disk[name][1:]
                                                                   for name in on_disk))
            trial.say(f'  all questions: {sum(row[0] for row in on_disk.values()):.1f} s on disk, '
                      f'{sum(row[0] for row in in_memory.values()):.1f} s in memory')
            database.execute('CREATE TABLE trial_wins (method TEXT PRIMARY KEY REFERENCES variant (var_identity), '
                             'prizes INTEGER NOT NULL) STRICT')
            database.execute("INSERT INTO trial_wins SELECT tkr_var_identity, sum(tkr_division > 0) FROM ticket_result "
                             "WHERE tkr_type = 'TOP' GROUP BY 1")
            database.execute('CREATE VIEW trial_wins_named AS SELECT method, prizes, var_title FROM trial_wins JOIN '
                             'variant ON method = var_identity')
            database.commit()
            made = one(database, 'SELECT count(*) FROM trial_wins_named')
            trial.check(f'a research table with a foreign key, and a stored view on it, hold {made} rows', made > 0)
            try:
                database.execute("INSERT INTO trial_wins VALUES ('E_999/NOT_A_METHOD', 1)")
                database.commit()
                refused = False
            except sqlite3.IntegrityError:
                database.rollback()
                refused = True
            trial.check('a row for a method that is not there is refused', refused)
            begun = time.perf_counter()
            db_session.save_as(database, saved, say=lambda line: None)
            trial.say(f'  saved to a new file in {time.perf_counter() - begun:.1f} s; peak {gigabytes(peak_memory())}')
        with contextlib.closing(db_session.connect(str(saved), say=lambda line: None)) as database:
            trial.check('the saved file is sound', one(database, 'PRAGMA integrity_check') == 'ok')
            trial.check('the saved file holds the research', one(database, 'SELECT count(*) FROM trial_wins_named')
                        == made)
            after = counts_of(database)
            trial.check('and every supplied table as it was', {name: number for name, number in after.items()
                                                               if name != 'trial_wins'} == disk_counts)

    with trial.guarded('5. --memory --save: the work put in the file\'s own place'):
        (WORK / 'one_more.sql').write_bytes(b'CREATE TABLE trial_saved_back (n INTEGER NOT NULL) STRICT;\r\n'
                                            b'INSERT INTO trial_saved_back VALUES (1);\r\n')
        trial.check('it ends with 0', bat(trial, 'DB_QUERY.bat',
                                          f'"{copy}" "{WORK / "one_more.sql"}" --memory --save')[0] == 0)
        with contextlib.closing(db_session.connect(str(copy), readonly=True, say=lambda line: None)) as database:
            trial.check('the file now holds it', one(database, 'SELECT count(*) FROM trial_saved_back') == 1)
    return made


def one_game(game: str, elsewhere: bool) -> int:
    """Everything the trial measures of one game. elsewhere: with a work folder named, so no second build is made."""
    trial = Trial(game)
    path = the_first_build(trial, game)
    before = sha256(path)
    copy, saved = WORK / f'work_{game}.sqlite', WORK / f'from_memory_{game}.sqlite'
    ready, fits, made = False, True, 0

    with trial.guarded('1. The build, its size, and what an opening says'):
        size = path.stat().st_size
        trial.say(f'  {path.name}: {size:,} bytes ({gigabytes(size)})')
        told = path.with_name(f'{path.stem}.build_report.txt').read_text(encoding='utf-8').splitlines()
        times = False                       # a build report of 25 December 2026 or later has a table of its times
        for line in told:
            times = line.startswith('THE TIMES') or (times and bool(line.strip()))
            if times:
                trial.say(f'  {line}')
            elif any(words in line for words in ('Time taken', 'REPORTS LOADED', 'REPORTS NOT LOADED', 'INCLUDED:',
                                                 'LEFT OUT', 'no forecast yet')):
                trial.say(f'  {line.strip()}')
        with contextlib.closing(db_session.connect(str(path), readonly=True, say=lambda line: trial.say(f'  | {line}'))
                                ) as database:
            settings = {name: one(database, f'PRAGMA {name}') for name in (
                'foreign_keys', 'recursive_triggers', 'journal_mode', 'synchronous')}
            trial.say(f'  the settings of this connection: {settings}')
            trial.check('foreign keys and recursive triggers are on', settings['foreign_keys'] == 1
                        and settings['recursive_triggers'] == 1)
            trial.check('SQLite finds the file sound', one(database, 'PRAGMA integrity_check') == 'ok')
        tools_start(trial, path)

    with trial.guarded('2. The database against the tree\'s own files'):
        with contextlib.closing(db_session.connect(str(path), readonly=True, say=lambda line: None)) as database:
            compare_with_the_tree(trial, database, game)

    with trial.guarded('3. A whole copy to work on (DB_SAVE ALL), and the questions on disk'):
        if not copy.exists() and not trial.check('the copy is made', bat(
                trial, 'DB_SAVE.bat', f'"{path}" ALL "{copy}"')[0] == 0):
            raise ValueError('there is no copy to work on')
        with contextlib.closing(db_session.connect(str(copy), say=lambda line: None)) as database:
            on_disk = ask_all(trial, database, 'on disk')
            disk_counts = counts_of(database)
        ready = True

    if not ready:                           # nothing further can be measured, and no other file is taken in its place
        trial.say('\nParts 4 to 7 were not run: part 3 did not end as it should.')
        return at_the_end(trial, path, before)
    try:
        trial.say(f'\n  {db_session.size_check(copy.stat().st_size)}')
        made = in_memory_and_back(trial, game, copy, saved, on_disk, disk_counts)
    except db_session.DatabaseRefused as refusal:       # the design's own guard: a finding about this PC, not a fault
        fits = False
        trial.say(f'\nParts 4 and 5 DO NOT APPLY on this PC: {refusal}')

    with trial.guarded('6. The size check, below, at and above three quarters of the RAM'):
        check_the_size_check(trial)

    with trial.guarded('7. Each kind of DB_SAVE'):
        kinds = [('SCHEMA', f'schema_{game}.sql'), ('TABLE draw', f'draw_{game}.csv')]
        if fits:                            # MINE needs the research that part 4 makes
            kinds.append(('MINE', f'my_work_{game}.sql'))
        for words, name in kinds:
            target = WORK / name
            code, _, _ = bat(trial, 'DB_SAVE.bat', f'"{saved if fits else copy}" {words} "{target}"')
            trial.check(f'{words}: made, {target.stat().st_size if target.is_file() else 0:,} bytes',
                        code == 0 and target.is_file())

    if game == 'OZLOTTO' and not elsewhere:
        with trial.guarded('8. A second build, and the research carried into it'):
            known = set(DB.glob(f'DB_{game}_d*.sqlite'))
            trial.check('the second build is made', bat(trial, 'DB_BUILD.bat', game)[0] == 0)
            second, = set(DB.glob(f'DB_{game}_d*.sqlite')) - known
            (WORK / 'second_build.txt').write_text(str(second), encoding='utf-8')
            mine = WORK / f'my_work_{game}.sql'
            trial.check('the research is loaded into it', bat(trial, 'DB_QUERY.bat', f'"{second}" "{mine}"')[0] == 0)
            with contextlib.closing(db_session.connect(str(second), readonly=True, say=lambda line: None)) as database:
                trial.check('it is there', one(database, 'SELECT count(*) FROM trial_wins_named') == made)
        (WORK / 'long_query.sql').write_bytes(LONG_QUERY.replace('\n', '\r\n').encode('ascii'))

    return at_the_end(trial, path, before)


def at_the_end(trial: Trial, path: Path, before: str) -> int:
    """The last check, whatever came before it: the owner's build is as it was (before: its SHA-256 at the start).
    Returns the exit code."""
    trial.part('The first build, at the end')
    trial.check('the first build is byte for byte as it was', sha256(path) == before)
    trial.say(f'  the most memory this program held: {gigabytes(peak_memory())}, of '
              f'{gigabytes(db_session.installed_ram())}')
    return trial.end()


# ---- The end: Ctrl+C, the backup, the projection. ----

def finish() -> int:
    """What can only be looked at last."""
    trial = Trial('FINISH')
    with trial.guarded('9. After Ctrl+C in a long query'):
        with contextlib.closing(db_session.connect(str(WORK / 'work_OZLOTTO.sqlite'), readonly=True,
                                                   say=lambda line: None)) as database:
            trial.check('nothing of the stopped file was kept', one(
                database, "SELECT count(*) FROM sqlite_schema WHERE name = 'ctrl_c_test'") == 0)
            trial.check('the database is sound', one(database, 'PRAGMA integrity_check') == 'ok')
    shares = {}
    with trial.guarded('10. The databases in a real backup'):
        root = read_settings(TREE).backup_root
        newest = max(root.glob('*_on_demand.zip'), key=lambda path: path.stat().st_mtime)
        size = newest.stat().st_size
        with zipfile.ZipFile(newest) as archive:
            inside = [info for info in archive.infolist() if info.filename.endswith('.sqlite')]
            held = sum(info.compress_size for info in inside)
            trial.say(f'  {newest.name}: {gigabytes(size)}; without the databases about {gigabytes(size - held)}')
            for info in inside:
                name = info.filename.rsplit('/', 1)[-1]
                shares[name] = info.compress_size
                trial.say(f'    {name}: {gigabytes(info.file_size)} on disk, {gigabytes(info.compress_size)} in the '
                          f'ZIP')
            trial.check(f'the backup holds the {len(inside)} databases that lie in DB',
                        {info.filename.rsplit('/', 1)[-1] for info in inside} == {path.name for path in
                                                                                  DB.rglob('*.sqlite')})
            first = Path((WORK / 'first_build_OZLOTTO.txt').read_text(encoding='utf-8').strip())
            chosen = next(info for info in inside if info.filename.endswith(first.name))
            restored = WORK / f'restored_{first.name}'
            begun = time.perf_counter()
            with archive.open(chosen) as source, open(restored, 'wb') as target:
                while part := source.read(MB):
                    target.write(part)
            trial.say(f'  taken out of the ZIP in {time.perf_counter() - begun:.1f} s')
        trial.check('it is byte for byte the one in DB', sha256(restored) == sha256(first))
        with contextlib.closing(db_session.connect(str(restored), readonly=True, say=lambda line: None)) as database:
            trial.check('it opens, and is sound', one(database, 'PRAGMA integrity_check') == 'ok')
    with trial.guarded('11. Five more years, from these figures'):
        trial.say(f'  about {FIVE_YEARS} more draws of each game, the methods as today; everything but the fixed '
                  f'tables grows with the draws')
        for game in GAMES:
            first = Path((WORK / f'first_build_{game}.txt').read_text(encoding='utf-8').strip())
            sizes = json.loads((WORK / f'sizes_{first.stem}.json').read_text(encoding='utf-8'))
            fixed = sum(size for name, size in sizes.items() if name in (
                'dictionary', 'supplied_object', 'measure', 'sort', 'event', 'game', 'build', 'sqlite_schema'))
            with contextlib.closing(db_session.connect(str(first), readonly=True, say=lambda line: None)) as database:
                draws = one(database, 'SELECT count(DISTINCT scg_drw_number) FROM scoring')
                methods = one(database, 'SELECT count(*) FROM variant')
            now = first.stat().st_size
            growth = (draws + FIVE_YEARS) / draws
            later = fixed + (now - fixed) * growth
            trial.say(f'  {game}: {gigabytes(now)} now ({draws} scored draws, {methods} methods); about '
                      f'{gigabytes(int(later))} then; with half as many methods again, about '
                      f'{gigabytes(int(fixed + (later - fixed) * 1.5))}; each kept database adds about '
                      f'{gigabytes(int(shares.get(first.name, 0) * growth))} to every backup then')
            trial.check('that is still within three quarters of this PC\'s RAM',
                        later < db_session.installed_ram() * 0.75)
    trial.part('What is yours to delete, whenever you like')
    trial.say(f'  {WORK} (after Claude has the report)')
    noted = WORK / 'second_build.txt'
    if noted.is_file():
        second = Path(noted.read_text(encoding='utf-8').strip())
        trial.say(f'  {second.name} and its .build_report.txt in DB: the second build, which holds this trial\'s table')
    return trial.end()


def main(words: list) -> int:
    """Run one part. Returns the exit code."""
    global WORK, REPORT
    asked, elsewhere = words[0].upper() if len(words) in (1, 2) else '', len(words) == 2
    if asked not in (GAMES if elsewhere else (*GAMES, 'FINISH')):
        print('Say POWERBALL, OZLOTTO or FINISH after the program\'s name; or a game and a folder to work in.')
        return 2
    if elsewhere:
        WORK = Path(words[1]).resolve()
        REPORT = WORK / f'R052_REPORT_{read_settings(TREE).role}.txt'
        if WORK.is_relative_to(TREE.resolve()):
            print(f'STOP: {WORK} lies in the tree. Name a folder outside it.')
            return 2
    if not Path(WORK.anchor).is_dir() or (read_settings(TREE).role != 'DEV' and not elsewhere):
        print(f'STOP: this trial is for the DEV tree, on a PC with a drive {WORK.anchor}, unless a folder is named')
        return 2
    if not elsewhere and asked != 'FINISH' and (WORK / f'from_memory_{asked}.sqlite').exists():
        print(f'STOP: the trial of {asked} has been run already. To run it again, first delete the folder {WORK}, and '
              f'the second build in DB if there is one; then run both games again.')
        return 2
    if elsewhere:                           # a new folder of this run's own, so that nothing left in it can be taken
        try:                                # for this run's, and nothing in it can lead back into the tree (S6-R1)
            WORK.mkdir()
        except FileExistsError:
            print(f'STOP: {WORK} is there already. Name a new folder: this run makes it, and uses no other. Nothing '
                  f'was written.')
            return 2
        except OSError as fault:
            print(f'STOP: {WORK} could not be made ({type(fault).__name__}: {fault}). The folder above it must be '
                  f'there. Nothing was written.')
            return 2
    else:
        WORK.mkdir(parents=True, exist_ok=True)
    try:
        return finish() if asked == 'FINISH' else one_game(asked, elsewhere)
    except db_session.DatabaseRefused as refusal:
        print(f'STOP: {refusal}')
        return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
