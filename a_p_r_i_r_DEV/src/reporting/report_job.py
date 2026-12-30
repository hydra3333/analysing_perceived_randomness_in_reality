"""The reporting part's work for one game, and Run_Reports.bat.

What this file is for
    make_reports makes the reports of a game from its records: the ranking reports of the draws asked for (text,
    CSV and, for the latest draw and each draw asked for, the workbook), the next-draw report of every draw some
    forecast was made for before its result was on file, the
    two OV-1 print-outs, the README and, with the CSV, the one text that says what every column of the CSV
    holds. The research job calls it at the end of each game's work (LAST); the
    owner's Run_Reports.bat calls it without a research job, for LAST, DRAW n or ALL, after taking the tree's
    lock and reading and checking each game's stored science (report_inputs.py).

    Which ranking reports are made: LAST makes the reports of every draw scored since the reports were last
    brought up to date, and always the latest (the latest alone where none have been made yet, and where the
    accepted results have become shorter than the draw last reported); DRAW n makes those
    of draw n; ALL makes those of every scored draw again and establishes complete coverage, which every later
    run keeps. Every run also makes again every report held that is stale (inventory.py), every report pending
    after a failure, and every file of a draw held that is missing; and removes every ranking file the settings
    no longer ask for, and the reports of a draw the accepted results no longer support. Stale files are removed
    first, then made. An output whose making fails is left absent, named, and kept pending for the next run; the
    run then ends incomplete. The old league reports are removed: the ranking reports replace them.

    Workbooks: one is kept for the latest scored draw of each game and for every draw asked for by DRAW n or by
    ALL --workbooks; when a newer draw becomes the latest, the earlier latest draw's workbook is removed unless
    that draw was asked for. A workbook that Windows will not let be replaced or removed (Excel holds it open) is
    left as it is, listed NOT CURRENT in made_times.csv with the reason, and named; the other reports of that
    draw are still made, the run ends incomplete, and the next run puts it right.

    Nothing here computes a forecast, a score or an OV-1 line, or writes outside the game's reports folder.

Which part of the design it carries out
    doc/Predictive_Randomness_Reporting_Design_And_Specification_Amendment_A1_v0_5.md (RAT-74) A2 (the reporting
    part, its command, its lock, its exit codes), A8.1 (the files), A9 (the settings) and A10 (which draws;
    keeping reports current; failures; the inventory); the code plan v0.2 sections 5 and 6; Part B section 1;
    the reviewer's S3-C02 (the CSV's companion text) and S3-C04 (which complete format is still written when a
    format is off; a failure of the calculation that a run's draws share) of its reading of slice S3;
    doc/Predictive_Randomness_Reporting_Numbers_Worksheets_Addition_v0_4.md (RAT-80) section 7 and section 10
    reading 7 (a workbook through draw T is also stale when a forecast for T + 1 changes); A8.3 (which workbooks
    are kept; an explicit workbook request with the format switched off is said) and A10 (the workbook that Excel
    holds open); the code plan v0.2 section 7; and the summary lines put right after the owner's MEASURE in DEV
    (decision log entries 460 and 461).

Which of the project's own modules it uses
    infrastructure.shared.tree_lock   enter_tree, tree_lock: the tree's identity and its lock
    reporting.fair_laws               the game's laws and the answers to every request of a run
    reporting.hit_rates               MR16's hit-rate CSV and its companion text
    reporting.inventory               the inventory and the staleness check
    reporting.measures                the requests of each track
    reporting.method_reports          the method table's CSV, companion text and text reports
    reporting.method_table            the method table (MR5, MR5.FROZEN, MR10, MR10.BOTTOM, MR11), from the stored
                                      lists
    reporting.printouts               the next-draw and OV-1 print-outs, the README, the writer, made_times.csv
    reporting.ranking_reports         the text and CSV ranking reports
    reporting.report_draws            a draw's ranking files as bytes, made on the workers (slice S5)
    reporting.report_inputs           load_game: a game's stored science, read and checked
    reporting.report_settings         REPORT_SETTINGS.ini
    reporting.track_table             every track's counts through a draw
    reporting.workbook                the workbook of a draw
    research.code_identity            the reporting part's fingerprint
    research.science_identity         what the stored science was made from, as the job wrote it
    research.work_pool                Workers, Task, PoolFatal: Run_Reports.bat's own workers and the draws' tasks

What uses it
    research/research_job.py (at the end of each game), src/research_command.py (Run_Reports.bat), and the tests.
"""
from __future__ import annotations

import argparse
import math
import shutil
import time
import traceback
from collections import Counter
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

from infrastructure.shared.settings import SettingsRefused
from infrastructure.shared.tree_lock import EXIT_LOCK_KEPT, LaunchRefused, Unproved, enter_tree, tree_lock
from reporting import fair_laws, hit_rates, inventory, measures, method_reports, method_table, printouts
from reporting import ranking_reports, report_settings, workbook
from reporting.report_inputs import InputsRefused, load_game
from reporting.report_settings import ReportSettingsRefused
from reporting.track_table import TrackTable
from research import code_identity, processor_layout, science_identity
from research.windows_text import say_line
from research.work_pool import MOST_WORKERS, PoolFatal, Workers, WorkersNotGone

# The games, in the order a run for BOTH works them. They are never pooled.
GAMES = ('POWERBALL', 'OZLOTTO')
# The folders of a game's reports folder whose every file is made again at every run (the rankings are kept by
# the inventory; the README and the side file of making times lie beside them).
REPORT_FOLDERS = ('next', 'ov1')
# The folder of the league reports, which the ranking reports replace (removed at the first run).
LEAGUE_FOLDER = 'league'
# What can be asked of the ranking reports (A10).
LAST, DRAW, ALL = 'LAST', 'DRAW', 'ALL'
# The counters of ReportCounts that the run's summary lines print: the seconds spent making the table of each
# draw's rows (which every format of that draw is written from), and the report files other than the ranking
# reports that a run wrote. (The seconds of each format are 'seconds <kind>' with kind inventory.TEXT, TABLES or
# WORKBOOKS; TABLES is 'tables', so the rows' counter has a name of its own. Both faults were found in the owner's
# MEASURE run in DEV, decision log entry 460.)
TABLE_ROWS_SECONDS = 'seconds table rows'
OTHER_FILES_WRITTEN = 'other report files'
# How the warning begins that a game's reports' record or status was rebuilt, or that no record and no earlier
# reports were found (S8 v0.5 section 1, the kind W4).
W4 = 'WARNING W4: '
# Why a workbook on disk is not current, for made_times.csv; and what the run says to do about it.
HELD_OPEN = 'it could not be replaced or removed; is it open in Excel?'
HELD_OPEN_WORDS = ('Is it open in Excel? It is left as it is and listed NOT CURRENT in made_times.csv; close it and '
                   'run Run_Reports.bat again')
# The exit codes of Run_Reports.bat: every report asked for is made and current; something was made but some
# output is missing or not current, or one game was refused while another was made; nothing was written (the
# tree, its lock, the command line, or every game asked for was refused before any report was made); the run's
# worker processes failed; the owner stopped it (Ctrl+C); a worker could not be proved to have ended, so the
# tree's lock is kept (infrastructure.shared.tree_lock.EXIT_LOCK_KEPT). The last three are the research job's own (S5).
EXIT_DONE, EXIT_INCOMPLETE, EXIT_REFUSED, EXIT_WORKERS_FAILED, EXIT_STOPPED_BY_OWNER = 0, 1, 2, 3, 4
# The words of the note (W4) for a game with no record of its reports and no earlier report found. The research job
# says it as information when the game had no stored work before the job either: a first run is not a loss.
NOTHING_EARLIER = 'no earlier reports were found'
# The words of that note when the record is missing (not unreadable): only then is a first run information.
RECORD_MISSING = ') is missing'


class ReportCounts(Counter):
    """What a game's reports wrote and removed, and the seconds each part took, as counts; with notes, the lines
    the run says about the reports (stale reports found and why, say); and not_current, {file: why} for a file
    that is on disk but could not be brought up to date (a workbook that Excel holds open)."""

    def __init__(self) -> None:
        super().__init__()
        self.notes = []
        self.not_current = {}


class RequestRefused(InputsRefused):
    """What was asked cannot be made for a game (a DRAW that is not a scored draw of it). Nothing is written."""


class ReportsIncomplete(Exception):
    """Some reports of a game were not made. Everything else was made; the message names each output not made
    and why; counts holds what was written. The research job ends "not clean" on it; Run_Reports.bat ends 1."""

    def __init__(self, message: str, counts: ReportCounts):
        super().__init__(message)
        self.counts = counts


@dataclass(frozen=True)
class Request:
    """What a run asks of the ranking reports: mode LAST, DRAW or ALL; draw, for DRAW; workbooks, for ALL
    --workbooks (every scored draw's workbook asked for)."""
    mode: str = LAST
    draw: int | None = None
    workbooks: bool = False


def remove_reports_no_longer_made(reports_folder: Path, made: set) -> int:
    """Delete every file of the next-draw and OV-1 report folders that this run did not make: a next-draw report
    of a forecast that has since been made again, a file left half written. What stays is exactly what the
    records now give.

    reports_folder: the game's reports folder.  made: the names this run made (written or found unchanged), from
    that folder with forward slashes, for example {'next/next_draw_POWERBALL_d01602.txt', ...}.
    Returns how many files were deleted.
    """
    removed = 0
    for folder in REPORT_FOLDERS:
        for path in sorted((reports_folder / folder).glob('*')) if (reports_folder / folder).is_dir() else []:
            if path.is_file() and f'{folder}/{path.name}' not in made:
                path.unlink()
                removed += 1
    return removed


def ranking_files_on_disk(reports_folder: Path) -> set:
    """Every file under the rankings folder, from the reports folder with forward slashes."""
    folder = reports_folder / ranking_reports.RANKINGS_FOLDER
    if not folder.is_dir():
        return set()
    return {path.relative_to(reports_folder).as_posix() for path in folder.rglob('*') if path.is_file()}


def expected_files(game_id: str, draw: int, settings, laws, with_workbook: bool) -> dict:
    """{kind: set of names} of a draw's ranking files as the settings ask for them: inventory.TEXT for the text
    reports of the sorts with a text file, inventory.TABLES for the two CSVs (the track table's and the hit
    rates'), inventory.WORKBOOKS for the workbook.

    with_workbook: whether this draw keeps a workbook (the latest scored draw; a draw that was asked for).
    """
    found = {inventory.TEXT: set(), inventory.TABLES: set(), inventory.WORKBOOKS: set()}
    if with_workbook and settings.wants(report_settings.WORKBOOK):
        found[inventory.WORKBOOKS] = {ranking_reports.workbook_name(game_id, draw)}
    if settings.wants(report_settings.TEXT):
        found[inventory.TEXT] = {ranking_reports.text_name(game_id, draw, sort)
                                 for sort in settings.sorts_with_text(laws) + settings.method_sorts_with_text(laws)}
    if settings.wants(report_settings.CSV):
        found[inventory.TABLES] = {ranking_reports.csv_name(game_id, draw), hit_rates.file_name(game_id, draw),
                                   method_reports.file_name(game_id, draw)}
    return found


def remove_file(reports_folder: Path, name: str) -> None:
    """Delete one report file, and its draw's folder once it is empty."""
    path = reports_folder / name
    if path.is_file():
        path.unlink()
    parent = path.parent
    if parent.is_dir() and parent != reports_folder and not any(parent.iterdir()):
        parent.rmdir()


def draws_in_words(draws) -> str:
    """Some draws in a few words, for a message: 'draw 1160'; 'draws 1147 to 1160 (14 draws)' for a run of them;
    'draws 1152, 1160' for a few apart; '31 draws from 1147 to 1190' for many apart."""
    draws = sorted(draws)
    if len(draws) == 1:
        return f'draw {draws[0]}'
    if draws[-1] - draws[0] + 1 == len(draws):
        return f'draws {draws[0]} to {draws[-1]} ({len(draws)} draws)'
    if len(draws) <= 6:
        return 'draws ' + ', '.join(str(draw) for draw in draws)
    return f'{len(draws)} draws from {draws[0]} to {draws[-1]}'


def format_notes(game_id: str, settings) -> list:
    """What a run says when a format is switched off (A9): which formats are off, and which complete format (one
    that holds every measure: the CSV, the workbook) is still written, or that neither was asked for. [] when
    every format is on."""
    off = [kind for kind in report_settings.FORMATS if not settings.wants(kind)]
    if not off:
        return []
    if settings.wants(report_settings.CSV):
        rest = 'The CSV, a complete format, is still written: it holds every measure and every sort.'
    elif settings.wants(report_settings.WORKBOOK):
        rest = ('The workbook is the complete format still written, for the latest scored draw and for each draw '
                'asked for by DRAW n or ALL --workbooks; the other draws held have no complete format.')
    elif settings.wants(report_settings.TEXT):
        rest = ('Neither complete format (csv, workbook) is asked for: only the text reading view is written, '
                'which shows the sorts switched on and not every measure.')
    else:
        rest = 'No format is asked for: no ranking report is written. The next-draw and OV-1 print-outs still are.'
    return [f'{game_id}: switched off in {settings.source}: {", ".join(off)}. {rest}']


def workbook_request_note(game_id: str, settings, request) -> list:
    """What a run says when a workbook was asked for outright (DRAW n; ALL --workbooks) while the workbook format
    is switched off (A8.3): no workbook is made, and the draws stay noted as asked for. [] otherwise."""
    if settings.wants(report_settings.WORKBOOK) or not (request.mode == DRAW or request.workbooks):
        return []
    return [f'{game_id}: a workbook was asked for, but the workbook format is switched off in {settings.source}: '
            f'none is made. The draws stay noted as asked for, and their workbooks are made once it is switched on.']


def draw_of_name(name: str) -> int:
    """The draw a ranking file belongs to, from its name: 1160 for 'rankings/d01160/rank_POWERBALL_d01160.xlsx'."""
    return int(name.split('/')[1][1:])


def scored_draws(table: TrackTable, records) -> list:
    """The draws a ranking report can run to: every draw some track has a score for, below the results-not-current
    marker if there is one."""
    draws = table.scored_draws()
    if records.cutoff is not None:
        draws = [draw for draw in draws if draw < records.cutoff[0]]
    return draws


def coverage_words(request: Request) -> str:
    """What a run makes, in a few words, for a message; for example 'the ordinary LAST reports', 'every ranking
    report (ALL) with a workbook for every scored draw', 'the reports of draw 1580'."""
    if request.mode == ALL:
        return 'every ranking report (ALL)' + (' with a workbook for every scored draw' if request.workbooks else '')
    if request.mode == DRAW:
        return f'the reports of draw {request.draw}'
    return 'the ordinary LAST reports'


def check_request(game_id: str, request: Request, scored: list) -> None:
    """Refuse (RequestRefused) a DRAW that is not a scored draw of the game, saying which draws are."""
    if request.mode == DRAW and request.draw not in set(scored):
        span = f'draws {scored[0]} to {scored[-1]}' if scored else 'no draw yet'
        raise RequestRefused(f'{game_id}: draw {request.draw} has no scored forecast, so it has no ranking report. '
                             f'The draws that can be reported are {span} (by the game\'s own draw numbers).')


class RankingPlan:
    """What a run does with a game's ranking reports: which draws it holds, which it makes and in which kinds,
    which files it removes, and the inventory it keeps.

    made from: the records, the settings and the request, and the inventory as it was. Nothing is written here.
    """

    def __init__(self, records, settings, request: Request, scored: list, reporting_fingerprint: str):
        game_id = records.game_id
        self.game_id, self.settings, self.request = game_id, settings, request
        self.laws = fair_laws.laws_of_game(game_id)
        self.reports_folder = printouts.reports_root(records.tree_root, game_id)
        identity = science_identity.read_identity(records.tree_root, game_id)
        if identity is None:
            raise InputsRefused(f'{game_id}: there is no record of what its stored science was made from. '
                                f'Run Run_Research.bat in this tree first.')
        self.identity = identity              # shared with the workers, which must read exactly this (S5)
        self.now = inventory.new_inventory(records, identity, reporting_fingerprint, settings.text_digest())
        self.notes = []
        lost_record = None
        try:
            noted = inventory.read_inventory(self.reports_folder)
        except inventory.InventoryFault as fault:
            noted, lost_record = None, str(fault)
        self.noted = noted
        self.stale = inventory.staleness(noted, self.now, records) if noted is not None else None
        if self.stale is not None and self.stale.reasons:
            self.notes.append(f'{game_id}: reports held are stale: ' + '; '.join(self.stale.reasons))
        scored_set = set(scored)
        held = noted.held & scored_set if noted else set()
        self.unsupported = (noted.held - scored_set) if noted else set()
        pending = noted.pending & scored_set if noted else set()
        reported_to = noted.reported_to if noted else None
        complete = noted.complete if noted else False
        asked = noted.workbooks_asked & scored_set if noted else set()
        if noted is None:
            complete, asked = self.without_a_record(request, scored_set, lost_record)
        latest = scored[-1] if scored else None
        if request.mode == ALL:
            new, complete = set(scored), True
        elif request.mode == DRAW:
            new = {request.draw}
            asked.add(request.draw)
        elif latest is None:
            new = set()
        else:                                      # the latest always; and every draw scored since the last run
            new = {latest} | {draw for draw in scored if reported_to is not None and draw > reported_to}
        if complete:
            new |= scored_set                      # complete coverage, once established, is kept
        if request.workbooks:
            asked |= scored_set
        self.wanted = held | new
        self.latest = latest
        with_workbook = (asked | ({latest} if latest is not None else set())) & self.wanted
        on_disk = ranking_files_on_disk(self.reports_folder)
        self.make = {}
        expected_of, expected_all = {}, set()
        for draw in sorted(self.wanted):
            expected = expected_of[draw] = expected_files(game_id, draw, settings, self.laws, draw in with_workbook)
            expected_all |= set().union(*expected.values())
            kinds = set()
            for kind in (inventory.TEXT, inventory.TABLES, inventory.WORKBOOKS):
                names = expected[kind]
                if not names:
                    continue
                if (request.mode == ALL or draw in pending or draw not in held or not names <= on_disk
                        or (self.stale is not None and self.stale.is_stale(kind, draw))):
                    kinds.add(kind)
            if kinds:
                self.make[draw] = kinds
        made_kinds = {name for draw, kinds in self.make.items() for kind in kinds for name in expected_of[draw][kind]}
        self.remove = sorted((on_disk - expected_all) | (on_disk & made_kinds))
        new_reported_to = latest if request.mode in (LAST, ALL) and latest is not None else reported_to
        self.before = inventory.Inventory(made_from=self.now.made_from, lists=self.now.lists,
                                          results=self.now.results, text_sorts=self.now.text_sorts,
                                          held=set(self.wanted), reported_to=reported_to, complete=complete,
                                          workbooks_asked=asked, pending=pending | set(self.make))
        self.after_reported_to = new_reported_to

    def without_a_record(self, request: Request, scored_set: set, lost_record: str | None) -> tuple:
        """What a run makes of a game whose record of what was asked for (its inventory) is missing or cannot be
        read (the integrated design, S4 v0.4 section 2; REQ-12).

        If anything on disk shows that the game was reported before in this tree (a ranking report, a workbook,
        or the status file), every ranking report is made (ALL), and a workbook again for every scored draw whose
        workbook, by its exact name, is on disk: the only evidence left of which were asked for (any other file
        is not taken as evidence of a draw). If nothing does, a game never reported and a reports folder deleted
        whole look the same, and nothing is built to tell them apart: what was asked for is made, and the run says
        how to bring back the rest. Either way it is said, as the warning W4.
        request: what the run asks.  scored_set: the scored draws.  lost_record: the fault, if the inventory was
        there but could not be read; None if it was missing.
        Returns (complete, asked): whether complete coverage is to be made and kept, and the workbook draws known
        to have been asked for, for example (True, {1580, 1593}).
        """
        game_id = self.game_id
        on_disk = ranking_files_on_disk(self.reports_folder)
        latest = max(scored_set) if scored_set else None        # its workbook is made anyway; never 'asked'
        asked = {draw for draw in scored_set - {latest} if ranking_reports.workbook_name(game_id, draw) in on_disk}
        status_file = (self.reports_folder / printouts.MADE_TIMES_NAME).is_file()
        what = f'{W4}{game_id}: ' + (f'{lost_record} ' if lost_record else '')
        record = (f'The record of which reports were asked for ({inventory.INVENTORY_NAME}) is '
                  f'{"unreadable" if lost_record else "missing"}')
        if on_disk or status_file:
            found = ('earlier ranking reports are on disk' if on_disk
                     else f'the reports\' status file ({printouts.MADE_TIMES_NAME}) shows the game was reported before')
            if not self.settings.wants(report_settings.WORKBOOK):
                workbooks = 'no workbook is made (the workbook format is switched off)'
            elif asked:
                workbooks = (f'with a workbook again for the {len(asked)} earlier draw'
                             f'{"" if len(asked) == 1 else "s"} whose workbook is on disk, and for the latest draw')
            else:
                workbooks = 'with a workbook for the latest draw'
            self.notes.append(f'{what}{record}, but {found}: every ranking report is made (ALL), {workbooks}. '
                              f'Run_Reports.bat ALL --workbooks --game {game_id} makes a workbook for every scored '
                              f'draw.')
            return True, asked
        self.notes.append(f'{what}{record}, and {NOTHING_EARLIER}: {coverage_words(request)} '
                          f'{"is" if request.mode == ALL else "are"} being made. If earlier reports were deleted: '
                          f'Run_Reports.bat ALL --game {game_id} makes every ranking report again; Run_Reports.bat '
                          f'ALL --workbooks --game {game_id} makes a workbook for every scored draw as well (with the '
                          f'workbook format switched on); Run_Reports.bat DRAW n --game {game_id} makes one draw\'s.')
        return False, set()

    def finished(self, failed: set) -> inventory.Inventory:
        """The inventory to keep once the making is over: failed, the draws whose making failed (still pending)."""
        before = self.before
        return inventory.Inventory(made_from=before.made_from, lists=before.lists, results=before.results,
                                   text_sorts=before.text_sorts, held=before.held,
                                   reported_to=self.after_reported_to, complete=before.complete,
                                   workbooks_asked=before.workbooks_asked, pending=set(failed))


def put_workbook(game_id: str, draw: int, data: bytes, writer, counts: ReportCounts) -> str | None:
    """Put one draw's workbook, made as bytes (report_draws.workbook_data), in place. Returns None, or why it was
    not put in place, in plain words.

    writer: the game's ReportWriter.  counts: the run's counts.
    If Windows will not let the old workbook be replaced, it stays as it is and is noted NOT CURRENT; if the file
    cannot be written (a full disk, say), the old one (if any) was already removed as stale and nothing is left
    half written. In every case the caller keeps the draw pending and goes on to the other outputs (the
    reviewer's S4-C03). A workbook already found held open when the stale files were removed is not asked for.
    """
    name = ranking_reports.workbook_name(game_id, draw)
    try:
        counts['report files'] += writer.write_bytes(name, data)
    except PermissionError as fault:
        counts.not_current[name] = HELD_OPEN
        return f'{game_id} draw {draw}, workbook: {name} could not be replaced ({fault}). {HELD_OPEN_WORDS}'
    except OSError as fault:
        return (f'{game_id} draw {draw}, workbook: {name} could not be written ({type(fault).__name__}: {fault}); '
                f'no part of it is left on disk')
    counts['ranking files'] += 1
    return None


def make_workbook(game_id: str, draw: int, table, writer, counts: ReportCounts, methods) -> str | None:
    """Make one draw's workbook and put it in place, in this process: report_draws.workbook_data, then
    put_workbook (the two halves a run uses on its workers). Returns None, or why it was not made, in plain words.
    A workbook already found held open in this run is not tried again."""
    from reporting import report_draws
    if ranking_reports.workbook_name(game_id, draw) in counts.not_current:
        return None
    data, failure = report_draws.workbook_data(game_id, draw, table, methods)
    return failure if failure is not None else put_workbook(game_id, draw, data, writer, counts)


def new_draw_timing() -> dict:
    """The time of a run's ranking-report draws, filled as each draw's reply is received and checked: the draws
    received, their seconds summed where they were made, and the longest with its draw, for example {'draws':
    120, 'seconds': 310.0, 'longest': 3.9, 'longest_draw': 1593}. A draw handed out and never received is not
    counted; the time the job spends writing is not in it."""
    return {'draws': 0, 'seconds': 0.0, 'longest': 0.0, 'longest_draw': None}


def proper_seconds(value) -> bool:
    """True if value is a time as a task measures it: a finite float, not below nought."""
    return type(value) is float and math.isfinite(value) and value >= 0


def described(failure) -> bool:
    """True if a failure in a reply is described: a text that is not empty."""
    return type(failure) is str and failure != ''


def check_draw_reply(reply, draw: int, names_of: dict) -> dict:
    """Check a draw's reply against what was asked: the task ran; string keys; the same draw; proper times;
    either the draw's failure (a text that is not empty) and no kinds, or exactly the kinds asked for, each with
    the files of exactly the names asked for in order (for a kind that failed, those before the name it failed
    at, which is the next), each name with bytes that are not empty (every report has content), and its failure
    as a text that is not empty. Returns the reply's value; anything else is a failure of the workers
    (PoolFatal).

    names_of: {kind: the names of that kind asked for, in order}."""
    from research.work_pool import PoolFatal
    if not reply.ok:
        raise PoolFatal(f'the ranking reports of draw {draw} could not be made in a worker ({reply.error_type}: '
                        f'{reply.error_text}).')
    value, bad = reply.value, PoolFatal(f'the reply for the ranking reports of draw {draw} is not well formed.')
    if (type(value) is not dict or any(type(key) is not str for key in value)
            or set(value) != {'draw', 'seconds', 'rows_seconds', 'failure', 'kinds'}
            or type(value['draw']) is not int or value['draw'] != draw or not proper_seconds(value['seconds'])
            or not proper_seconds(value['rows_seconds']) or type(value['kinds']) is not dict):
        raise bad
    if value['failure'] is not None:
        if not described(value['failure']) or value['kinds']:
            raise bad
        return value
    if any(type(kind) is not str for kind in value['kinds']) or set(value['kinds']) != set(names_of):
        raise bad
    for kind, part in value['kinds'].items():
        names = names_of[kind]
        if (type(part) is not dict or any(type(key) is not str for key in part)
                or set(part) != {'files', 'failed_name', 'failure', 'seconds'}
                or type(part['files']) is not list or not proper_seconds(part['seconds'])
                or any(type(item) is not tuple or len(item) != 2 or type(item[0]) is not str
                       or type(item[1]) is not bytes or not item[1] for item in part['files'])
                or [item[0] for item in part['files']] != names[:len(part['files'])]):
            raise bad
        made, failed_name, failure = len(part['files']), part['failed_name'], part['failure']
        if kind == inventory.WORKBOOKS:
            fine = failed_name is None and ((made == 1 and failure is None) or (made == 0 and described(failure)))
        elif failure is None:
            fine = failed_name is None and made == len(names)
        else:
            fine = (described(failure) and type(failed_name) is str and made < len(names)
                    and failed_name == names[made])
        if not fine:
            raise bad
    return value


def draw_replies(plan, records, history, snapshots: list, answers: dict, asked_by_draw: dict, kinds_of: dict,
                 text_sorts, method_sorts, workers, draw_timing: dict):
    """Yield each draw's checked reply (check_draw_reply), in draw order, the draws made on the workers.

    snapshots: [(draw, rows)].  answers: the laws' answers to every request of the run.  asked_by_draw: {draw:
    its requests}; a worker is sent only the answers its draw needs.  kinds_of: {draw: the kinds asked of it}.
    workers: the run's Workers, or None. A run of one draw (a draw night), or no workers, makes it in this
    process from the job's own records and history (5.5); otherwise each worker reads and proves the inputs
    once (report_draws.inputs_of).  draw_timing: a dict from new_draw_timing, filled as each reply is received.
    """
    import secrets
    from reporting import report_draws
    from research.work_pool import Task, Workers
    use = workers if workers is not None and len(snapshots) > 1 else Workers(1)
    token = report_draws.share_token(plan.game_id, secrets.token_hex(6))
    if use.inline:
        report_draws.hold(token, records, history)
    else:
        use.share(token, {'tree_root': str(records.tree_root), 'game_id': plan.game_id, 'role': records.role,
                          'identity': plan.identity})
    names_of = {draw: {kind: report_draws.kind_names(plan.game_id, draw, kind, text_sorts, method_sorts)
                       for kind in kinds} for draw, kinds in kinds_of.items()}
    tasks = (Task(*report_draws.DRAW_TASK,
                  (token, draw, rows, answers if use.inline else {request: answers[request]
                                                                  for request in asked_by_draw[draw]},
                   sorted(kinds_of[draw]), list(text_sorts), list(method_sorts)), f'draw {draw}')
             for draw, rows in snapshots)
    running = use.run(tasks, f'{plan.game_id} ranking reports', exact_total=len(snapshots))
    try:
        for task, reply in running:
            draw = task.args[1]
            value = check_draw_reply(reply, draw, names_of[draw])
            draw_timing['draws'] += 1
            draw_timing['seconds'] += value['seconds']
            if value['seconds'] > draw_timing['longest'] or draw_timing['longest_draw'] is None:
                draw_timing['longest'], draw_timing['longest_draw'] = value['seconds'], draw
            yield value
    finally:
        running.close()
        if use.inline:
            report_draws.forget(token)
    # Every draw received: the share is dropped. After anything else it is left as it is: it is small, the inputs a
    # worker read are replaced by the next share's, and nothing is sent to workers that failed or are being stopped.
    if not use.inline:
        use.drop(token)


def make_rankings(records, settings, request: Request, scored: list, writer, counts: ReportCounts,
                  workers=None, walk_timing: dict | None = None, draw_timing: dict | None = None) -> list:
    """Make, and remove, a game's ranking reports as the RankingPlan says; keep the inventory.

    writer: the game's ReportWriter.  counts: the run's counts, added to ('ranking files', 'ranking files
    removed', and the seconds of each part) and to whose notes the plan's notes go.  workers: the research job's
    Workers, or None (everything in this process): the fair-law walks run on them; their time, summed where they
    ran, is put in counts ('fair-law walks', 'seconds fair-law walks', 'seconds longest fair-law walk').
    walk_timing: None, or the caller's dict from fair_laws.new_walk_timing for this game's reports, filled as each
    walk is received, so that the caller keeps it however the reports end.  draw_timing: the same for the draws
    made (new_draw_timing). The draws are made on the workers (report_draws, slice S5) and written here, in
    today's order.
    Returns the outputs that failed, each in plain words; [] if none.
    """
    plan = RankingPlan(records, settings, request, scored, code_identity.reporting_fingerprint(records.tree_root))
    counts.notes += plan.notes
    folder = plan.reports_folder
    inventory.write_inventory(folder, plan.before)          # a stopped run leaves the draws it was making pending
    failures, failed_draws = [], set()
    for name in plan.remove:
        try:
            remove_file(folder, name)
        except PermissionError as fault:        # Windows refuses while Excel holds the workbook open
            if not name.endswith('.xlsx'):
                raise
            counts.not_current[name] = HELD_OPEN
            failed_draws.add(draw_of_name(name))
            failures.append(f'{plan.game_id} draw {draw_of_name(name)}, workbook: {name} could not be removed '
                            f'({fault}). {HELD_OPEN_WORDS}')
            continue
        counts['ranking files removed'] += 1
    if plan.make:
        started = time.perf_counter()
        history, answers, asked_by_draw = None, {}, {}
        try:
            table = TrackTable(records)
            snapshots = list(table.snapshots(plan.make))
            history = method_table.MethodHistory(records)      # each method's forecast list read again, read only
            for draw, rows in snapshots:        # the same order as one set of all the rows, then of all the tables
                asked_by_draw[draw] = measures.requests_of(plan.laws, rows)
            for draw, rows in snapshots:
                asked_by_draw[draw] |= method_table.requests_of(history, plan.laws, [rows])
            asked = set().union(*asked_by_draw.values())
            walk_timing = walk_timing if walk_timing is not None else fair_laws.new_walk_timing()
            try:
                answers = fair_laws.answer(plan.laws, asked, workers=workers, timing=walk_timing)
            finally:
                counts['fair-law walks'] = walk_timing['walks']
                counts['seconds fair-law walks'] = walk_timing['seconds']
                counts['seconds longest fair-law walk'] = walk_timing['longest']
        except Exception as fault:          # the one calculation every draw of this run shares: none can be made
            snapshots, failed_draws = [], set(plan.make)
            kinds = set().union(*plan.make.values())
            formats = ' and '.join(words for kind, words in ((inventory.TEXT, 'text'), (inventory.TABLES, 'CSV'),
                                                             (inventory.WORKBOOKS, 'workbook')) if kind in kinds)
            failures.append(f'{plan.game_id} {draws_in_words(plan.make)}, {formats}: the track table, the methods\' '
                            f'stored lists and the fair-draw laws that all these reports share could not be worked out '
                            f'({type(fault).__name__}: {fault}), so none of them was made and each stays pending')
        counts['seconds laws'] += time.perf_counter() - started
        text_sorts = settings.sorts_with_text(plan.laws)
        method_sorts = settings.method_sorts_with_text(plan.laws)
        # A workbook found held open when the stale files were removed is not asked for (it stays NOT CURRENT).
        kinds_of = {draw: {kind for kind in plan.make[draw] if not (kind == inventory.WORKBOOKS and
                                                                   ranking_reports.workbook_name(plan.game_id, draw)
                                                                   in counts.not_current)}
                    for draw, _ in snapshots}
        draw_timing = draw_timing if draw_timing is not None else new_draw_timing()
        replies = (draw_replies(plan, records, history, snapshots, answers, asked_by_draw, kinds_of, text_sorts,
                                method_sorts, workers, draw_timing) if snapshots else None)
        try:                                    # closed however the loop ends (the run contract of S1)
            for made in replies or ():
                draw = made['draw']
                if made['failure'] is not None:
                    failures.append(made['failure'])
                    failed_draws.add(draw)
                    continue
                counts[TABLE_ROWS_SECONDS] += made['rows_seconds']
                for kind in sorted(plan.make[draw]):
                    started = time.perf_counter()
                    part = made['kinds'].get(kind)
                    if part is None:                # the workbook held open: not asked for
                        continue
                    if kind == inventory.WORKBOOKS:
                        failure = (part['failure'] if part['failure'] is not None
                                   else put_workbook(plan.game_id, draw, part['files'][0][1], writer, counts))
                    else:
                        names, failure = [], part['failure']
                        try:
                            for name, data in part['files']:
                                names.append(name)
                                counts['report files'] += writer.write_bytes(name, data)
                        except Exception as fault:  # the output is left absent and named; the draw stays pending
                            words = 'text' if kind == inventory.TEXT else 'CSV'
                            failure = f'{plan.game_id} draw {draw}, {words}: {type(fault).__name__}: {fault}'
                        else:
                            if failure is not None:
                                names.append(part['failed_name'])
                        if failure is None:
                            counts['ranking files'] += len(names)
                        else:
                            for name in names:
                                remove_file(folder, name)
                    if failure is not None:
                        failures.append(failure)
                        failed_draws.add(draw)
                    counts[f'seconds {kind}'] += part['seconds'] + (time.perf_counter() - started)
        finally:
            if replies is not None:
                replies.close()
    inventory.write_inventory(folder, plan.finished(failed_draws))
    counts['ranking draws'] += len(plan.make)
    return failures


def make_reports(records, exploratory: list, made_at: str, request: Request = Request(), workers=None,
                 walk_timing: dict | None = None, draw_timing: dict | None = None) -> ReportCounts:
    """Make the reports of one game from its records: the ranking reports as asked (LAST by default, as the
    research job asks), and every next-draw and OV-1 print-out and the README again; write each file whose bytes
    differ; delete each report no longer made.

    records: the game's GameRecords, with its second OV-1 series (ledger_lines, blocked).
    exploratory: the lines of the exploratory series.  made_at: the local time of making, for the side file,
    for example '2026-12-01 20:10'.  request: what is asked of the ranking reports.  workers: the research job's
    Workers or Run_Reports.bat's own, or None (everything in this process).  walk_timing, draw_timing: None, or
    dicts from fair_laws.new_walk_timing and new_draw_timing that the caller keeps: the fair-law walks and the
    ranking draws received are counted in them however the reports end (made, incomplete, or stopped by a
    failure of the workers or by the owner).
    Returns the counts, for example {'report files': 3, 'reports removed': 0, 'ranking files': 17, ...}.
    Refuses, having written nothing: ReportSettingsRefused (the settings file); RequestRefused (a DRAW that is
    not a scored draw); InputsRefused (no record of what the stored science was made from). Raises
    ReportsIncomplete, having made everything else, when some output could not be made.
    """
    game_id = records.game_id
    settings = report_settings.read_settings(records.tree_root)
    scored = scored_draws(TrackTable(records), records)
    check_request(game_id, request, scored)
    counts = ReportCounts()
    writer = printouts.ReportWriter(records.tree_root, game_id, made_at)
    writer.read_times()                 # before anything is written: a side file that cannot be reached stops here
    # The evidence at hand of earlier reporting (the reviewer's batch 2 reading of S4 item 3; B2-B06): the inventory
    # or a ranking report, there before this run writes anything.
    writer.reported_before = (inventory.inventory_path(writer.root).is_file()
                              or bool(ranking_files_on_disk(writer.root)))
    made = set()

    def write(name: str, content: str) -> None:
        """Write one report if its bytes differ, and note that this run made it."""
        made.add(name)
        written = writer.write(name, content)
        counts['report files'] += written
        counts[OTHER_FILES_WRITTEN] += written

    league = writer.root / LEAGUE_FOLDER
    if league.is_dir():
        counts['league files removed'] = sum(1 for path in league.rglob('*') if path.is_file())
        shutil.rmtree(league)
    counts.notes += format_notes(game_id, settings) + workbook_request_note(game_id, settings, request)
    failures = make_rankings(records, settings, request, scored, writer, counts, workers, walk_timing, draw_timing)
    started = time.perf_counter()
    made_before_result = sorted({target for state in records.workable for target, facts in state.targets.items()
                                 if not facts.result_on_file})
    for draw in made_before_result:
        for name, content in zip(printouts.next_draw_names(game_id, draw),
                                 printouts.next_draw_report(records, draw)):
            write(name, content)
    for name, content in zip(printouts.ov1_names(game_id, 'exploratory'),
                             printouts.exploratory_report(records, exploratory)):
        write(name, content)
    for name, content in zip(printouts.ov1_names(game_id, 'prevailing'), printouts.prevailing_report(records)):
        write(name, content)
    writer.write(printouts.README_NAME, printouts.readme_text(game_id))
    counts['reports removed'] = remove_reports_no_longer_made(writer.root, made)
    laws = fair_laws.laws_of_game(game_id)
    # What every column of each CSV holds: one companion text for the game for each of the two.
    for explainer, words in ((ranking_reports.csv_columns_name(game_id), ranking_reports.csv_columns_text),
                             (hit_rates.columns_name(game_id), hit_rates.columns_text),
                             (method_reports.columns_name(game_id), method_reports.columns_text)):
        if settings.wants(report_settings.CSV):
            written = writer.write(explainer, words(laws))
            counts['report files'] += written
            counts[OTHER_FILES_WRITTEN] += written
        elif (writer.root / explainer).is_file():
            (writer.root / explainer).unlink()
            counts['reports removed'] += 1
    writer.tidy_times(counts.not_current)
    if writer.times_note:
        counts.notes.append(writer.times_note)
    counts['seconds print-outs'] += time.perf_counter() - started
    if failures:
        raise ReportsIncomplete(f'{game_id}: the reports are incomplete; not made: ' + '; '.join(failures)
                                + '. Each is made at the next run; if it fails again, report it.', counts)
    return counts


def timing_line(game_id: str, counts: ReportCounts, reading: float) -> str:
    """The timings of one game's reports, the MEASURE item's instrument (code plan section 5), for example
    'POWERBALL: seconds: reading 2.1, laws 24.0, tables 0.1, text 0.4, CSV 0.2, workbooks 0.3, print-outs 0.3'.
    Each figure is its own counter ("tables" is the making of the draws' rows, which every format is written
    from; "CSV" the making and writing of the CSVs). In one process the parts add up to the game's time; with
    workers they do not: the rows' and each format's making are summed where each draw was made, and the writing
    is the job's, so they are not elapsed times and need not add up (S5). Where the laws made fair-law walks
    (MR1's and MR12's tails), their time follows the laws', summed where each walk ran: with workers it can be
    more than the laws' own, for example 'laws 24.0 (fair-law walks 41.5, summed where they ran)'."""
    walks = (f' (fair-law walks {counts["seconds fair-law walks"]:.1f}, summed where they ran)'
             if counts['fair-law walks'] else '')
    return (f'{game_id}: seconds: reading {reading:.1f}, laws {counts["seconds laws"]:.1f}{walks}, tables '
            f'{counts[TABLE_ROWS_SECONDS]:.1f}, text {counts["seconds " + inventory.TEXT]:.1f}, CSV '
            f'{counts["seconds " + inventory.TABLES]:.1f}, workbooks {counts["seconds " + inventory.WORKBOOKS]:.1f}, '
            f'print-outs {counts["seconds print-outs"]:.1f}')


def draw_time_line(game_id: str, draw_timing: dict) -> str | None:
    """What a run says of its ranking draws' time: the draws received, measured where each was made, summed (not
    the run's elapsed time); None if no draw was received."""
    if not draw_timing['draws']:
        return None
    return (f'{game_id}: the ranking reports\' calculation time, for the draws received, summed where they were '
            f'made (not the elapsed time): {draw_timing["draws"]} draws, {draw_timing["seconds"]:.1f} s (longest '
            f'{draw_timing["longest"]:.1f} s, draw {draw_timing["longest_draw"]}).')


def walk_time_line(game_id: str, walk_timing: dict) -> str | None:
    """What a run says of its fair-law walks' time when its reports did not finish (the timing line gives it
    otherwise); None if no walk was received."""
    if not walk_timing['walks']:
        return None
    return (f'{game_id}: the fair-law walks\' calculation time, for the walks received, summed where they ran (not '
            f'the elapsed time): {walk_timing["walks"]} walks, {walk_timing["seconds"]:.1f} s (longest '
            f'{walk_timing["longest"]:.1f} s).')


def run_reports(tree_root: Path, games, request: Request = Request(), *, now=None, say=say_line,
                under_lock: str | None = None) -> int:
    """Run_Reports.bat: make the reports of each game asked for from its stored science, without a research job.

    tree_root: the tree's folder.  games: for example ('POWERBALL', 'OZLOTTO').  request: LAST, DRAW n or ALL.
    now: the clock (a test passes its own).  say: prints one line.  under_lock: None to take the tree's lock, or
    the key of the lock its launcher holds (research_command.py).
    Returns EXIT_DONE, EXIT_INCOMPLETE or EXIT_REFUSED (see above). A refused game is named with the reason and
    what to do; a game whose making fails is named with the fault. Either way the other games are still made,
    and the run does not end as done. Its own worker processes (the tree's `workers` setting; slice S5) are
    started once the lock is held: EXIT_WORKERS_FAILED if they fail (nothing more is made; what was written
    stands; the draws being made stay pending), EXIT_STOPPED_BY_OWNER on Ctrl+C, EXIT_LOCK_KEPT if one could
    not be proved to have ended. The time of the walks and draws received is said however a game ends. No job
    log and no backup, as before. Its workers are placed by the tree's spread setting (RAT-154): the start lines
    WORKERS, AVAILABLE, REQUESTED and APPLIED go to the console only. A worker whose process handle names another
    process latches the run's ending: EXIT_LOCK_KEPT whatever exception follows (RAT-154 section 4.2).
    """
    now = now or (lambda: datetime.now(timezone.utc))
    started = now().astimezone().strftime('%Y-%m-%d %H:%M')
    timings = {}                                # {game: (walk timing, draw timing)}, for the times received
    unproved = Unproved()                       # the latch of a contradicted worker handle (RAT-154 section 4.2)
    try:
        settings = enter_tree(Path(tree_root))
        say(f'REPORTS - START - {started} - the {settings.role} tree at {settings.tree_root} - {request.mode}'
            + (f' {request.draw}' if request.mode == DRAW else '') + (' --workbooks' if request.workbooks else ''))
        with tree_lock(settings.tree_root, 'reports', started, held_key=under_lock) as lock:
            unproved.lock = lock
            done, refused, incomplete, warnings = 0, 0, 0, []
            count, record, started_workers = settings.worker_count, [], False     # the count read once
            made_plan, _ = processor_layout.announce(settings, count, say, MOST_WORKERS)

            def say_startup_applied() -> None:
                """A start that did not complete: its APPLIED lines from the record in memory, once, let go if they
                cannot be said (RAT-154 4.3; the reviewer's R46-B01). No process is asked anything."""
                if started_workers or said_applied:
                    return
                said_applied.append(True)
                try:
                    processor_layout.say_applied(say, made_plan, record, count, False)
                except BaseException:
                    pass
            said_applied = []
            try:
                with Workers(count, say=say, placement=made_plan, record=record,
                             on_unproved=unproved.latch) as workers:
                    started_workers = True
                    processor_layout.say_applied(say, made_plan, record, count, True)
                    for game_id in games:
                        walk_timing, draw_timing = fair_laws.new_walk_timing(), new_draw_timing()
                        timings[game_id] = (walk_timing, draw_timing)
                        reading = time.perf_counter()
                        try:
                            records, exploratory = load_game(settings.tree_root, game_id)
                            records.role = settings.role
                            reading = time.perf_counter() - reading
                            counts = make_reports(records, exploratory, started, request, workers, walk_timing,
                                                  draw_timing)
                        except (InputsRefused, ReportSettingsRefused) as refusal:
                            refused += 1
                            say(f'{game_id}: REFUSED: {refusal} Its existing reports cannot be certified current; '
                                f'nothing was written for {game_id}.')
                            continue
                        except ReportsIncomplete as shortfall:
                            incomplete += 1
                            for note in shortfall.counts.notes:
                                say(note)
                            warnings += [note for note in shortfall.counts.notes if note.startswith('WARNING W')]
                            say(f'WARNING W5: {game_id}: INCOMPLETE: {shortfall}')
                            warnings.append(f'WARNING W5: {game_id}: INCOMPLETE: {shortfall}')
                            say(timing_line(game_id, shortfall.counts, reading))
                            say_times(say, game_id, None, draw_timing)
                            continue
                        except Exception as fault:  # one game's fault must not keep the other game from its reports
                            incomplete += 1
                            say(f'{game_id}: THE REPORTS WERE NOT MADE ({type(fault).__name__}: {fault}). Its reports '
                                f'on disk may not be current. When the cause is put right, run Run_Reports.bat again.')
                            say(traceback.format_exc())
                            say_times(say, game_id, walk_timing, draw_timing)
                            continue
                        done += 1
                        for note in counts.notes:
                            say(note)
                        warnings += [note for note in counts.notes if note.startswith('WARNING W')]
                        say(f'{game_id}: reports made: {counts["ranking files"]} ranking files written for '
                            f'{counts["ranking draws"]} draws, {counts["ranking files removed"]} removed; '
                            f'{counts[OTHER_FILES_WRITTEN]} other report files written, {counts["reports removed"]} '
                            f'removed')
                        say(timing_line(game_id, counts, reading))
                        say_times(say, game_id, None, draw_timing)
            except WorkersNotGone:
                say_startup_applied()           # a start that did not complete: what was recorded
                raise                           # the lock is kept (tree_lock): nothing more is done
            except KeyboardInterrupt:
                say_startup_applied()
                raise
            except PoolFatal as fatal:
                say_startup_applied()           # the start failed part way: say what happened, truthfully
                if unproved.words:              # a contradicted handle: never the ordinary failure's ending
                    raise WorkersNotGone(unproved.words) from fatal
                # The workers have ended and been seen gone; the ending is EXIT_WORKERS_FAILED whatever happens
                # while it is said: what is said is let go if it cannot be (a fault, or a Ctrl+C now).
                try:
                    if timings:                 # the game being made when they failed (the others were said)
                        game_id = list(timings)[-1]
                        say_times(say, game_id, *timings[game_id])
                    say(f'REPORTS - END - {now().astimezone().strftime("%Y-%m-%d %H:%M")} - THE RUN STOPPED: its '
                        f'worker processes failed: {fatal} No more reports were made; every report already '
                        f'written stands, and the draws being made stay pending; the workers have ended. Run the '
                        f'same command again.')
                except BaseException:
                    pass
                return EXIT_WORKERS_FAILED
    except (SettingsRefused, LaunchRefused) as refusal:
        if unproved.words:                      # no refusal can follow a contradiction; checked all the same
            return end_unproved(say, unproved)
        say(f'REFUSED: {refusal}')
        say('REPORTS - END - refused; nothing was written.')
        return EXIT_REFUSED
    except WorkersNotGone as not_gone:
        if unproved.words:
            return end_unproved(say, unproved)
        try:                                    # the lock is already kept and marked
            say(f'REPORTS - END - {not_gone} THE TREE\'S LOCK IS KEPT. When Task Manager shows that none of those '
                f'processes is running, remove the lock file by hand (records\\TREE.lock in the tree) and run the '
                f'same command again.')
        except BaseException:
            pass
        return EXIT_LOCK_KEPT
    except KeyboardInterrupt:
        if unproved.words:                      # a Ctrl+C after a contradiction never makes an ordinary stop
            return end_unproved(say, unproved)
        try:
            say('REPORTS - END - stopped by the owner (Ctrl+C). Every report already written stands, and the draws '
                'being made stay pending; the run\'s worker processes have ended. Run the same command again.')
        except BaseException:
            pass
        return EXIT_STOPPED_BY_OWNER
    except BaseException:
        if unproved.words:                      # whatever else travels after a contradiction (RAT-154 4.2)
            return end_unproved(say, unproved)
        raise
    if unproved.words:                          # cannot be reached without an exception; kept as a backstop
        return end_unproved(say, unproved)
    for warning in warnings:                    # said at once, and again at the end (S8 section 1)
        say(f'WARNING (said again): {warning[len("WARNING "):]}')
    say(f'REPORTS - END - {now().astimezone().strftime("%Y-%m-%d %H:%M")} - '
        + ('every report asked for is made and current.' if not refused + incomplete
           else f'{refused} of {len(games)} games refused and {incomplete} incomplete; see above.'))
    if not refused + incomplete:
        return EXIT_DONE
    return EXIT_REFUSED if refused == len(games) else EXIT_INCOMPLETE


def end_unproved(say, unproved: Unproved) -> int:
    """The ending of a run whose worker's process handle named another process (RAT-154 section 4.2): the lock is
    kept (latched when it was found); EXIT_LOCK_KEPT whatever exception arrived. The words are let go if they cannot
    be said."""
    try:
        say(f'REPORTS - END - {unproved.ending()}')
        processor_layout.flush_output()
    except BaseException:
        pass
    return EXIT_LOCK_KEPT


def say_times(say, game_id: str, walk_timing: dict | None, draw_timing: dict) -> None:
    """Say the times received in a game: the walks' (when the timing line does not give them) and the draws'."""
    for line in ((walk_time_line(game_id, walk_timing) if walk_timing is not None else None),
                 draw_time_line(game_id, draw_timing)):
        if line:
            say(line)


def request_of(chosen, say) -> tuple | None:
    """(the Request, the games) the command line asks for, or None (said why) if it cannot be done."""
    games = GAMES if chosen.game == 'BOTH' else (chosen.game,)
    words = chosen.what
    if not words or words == [LAST]:
        mode, draw = LAST, None
    elif words[0] == ALL and len(words) == 1:
        mode, draw = ALL, None
    elif words[0] == DRAW and len(words) == 2 and words[1].isdigit():
        mode, draw = DRAW, int(words[1])
    else:
        say(f'REFUSED: "{" ".join(words)}" is not something the reports can be asked for. Use LAST, DRAW <draw '
            f'number> or ALL [--workbooks], with --game POWERBALL, OZLOTTO or BOTH.')
        return None
    if mode == DRAW and chosen.game == 'BOTH':
        say('REFUSED: DRAW needs one game (--game POWERBALL or --game OZLOTTO): the two games\' draw numbers are '
            'unrelated, so one number cannot name a draw of both.')
        return None
    if chosen.workbooks and mode != ALL:
        say('REFUSED: --workbooks goes with ALL only. A DRAW n run keeps the workbook of draw n; LAST keeps the '
            'latest draw\'s.')
        return None
    return Request(mode=mode, draw=draw, workbooks=chosen.workbooks), games


def main(arguments, tree_root: Path, say=say_line, under_lock: str | None = None) -> int:
    """The command line of Run_Reports.bat.

    arguments: what the owner typed after the command, for example ['DRAW', '1593', '--game', 'POWERBALL'].
    tree_root: the tree the launcher lies in.  under_lock: the key of the lock its launcher holds, or None.
    Returns the exit code of run_reports(), or EXIT_REFUSED for a
    command line that cannot be done.
    """
    parser = argparse.ArgumentParser(prog='Run_Reports.bat', description='Make the reports from the stored science.')
    parser.add_argument('what', nargs='*', help='LAST (the default), DRAW <draw number>, or ALL')
    parser.add_argument('--game', default='BOTH', choices=GAMES + ('BOTH',),
                        help='the game to report (default: BOTH)')
    parser.add_argument('--workbooks', action='store_true', help='with ALL: a workbook for every scored draw')
    asked = request_of(parser.parse_args(arguments), say)
    if asked is None:
        return EXIT_REFUSED
    request, games = asked
    return run_reports(tree_root, games, request, say=say, under_lock=under_lock)
