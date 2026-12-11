"""The print-outs: the next-draw reports and the two OV-1 print-outs, and what every report shares.

What this file is for
    Reports are print-outs for the owner. They are made from the lists, the results and the status files alone,
    and are made again whenever those change: a file is written only when its bytes would differ from what is
    on disk, so the reports folder always shows exactly what the installed code makes of the current records and
    an unchanged report is left untouched. Nothing here is evidence and nothing here is ever read back by the
    engine. The time each file was made is kept in a side file, so that the same records give the same report
    bytes.

    This file was the engine's research/reports.py. It moved into the reporting part unchanged in what it
    prints (RAT-74, slice S1 of the code plan); the line on the prevailing series moved to research/ov1_ledger.py,
    beside the series, because the research job's ending prints it too. Slice S3 replaced the league table by
    the ranking reports (reporting/ranking_reports.py), which use the lines every report begins with, the exact
    decimals and the table layout kept here; made_times.csv gained a column that says whether each file is
    current (RAT-74 A8.1). Slice S5 corrected the README's words on an edited file: a ranking report is made
    again only when its draw is, not at every run.

Which part of the specification it carries out
    doc/Predictive_Randomness_System_Specification_v0_6.md sections 9 (saved reports) and 10.5 and 10.6 (the
    two OV-1 print-outs), with the words of the simple scheme v0.2: "retired" and "method", and both OV-1 series
    exploratory (section 5 step 6), so that the second series' print-out claims no error bound; and
    doc/Predictive_Randomness_Reporting_Design_And_Specification_Amendment_A1_v0_5.md (RAT-74) A2 and A11.

Which of the project's own modules it uses
    research.game_state     GameRecords: the game's records in memory
    research.ov1_numeric    BAR, the kernel's bar, for the print-outs
    research.ov1_ledger     prevailing_status_line: the line on the prevailing series
    research.variant_lists  RESEARCH_FOLDER
    research.windows_text   text_bytes, text_of, LINE_ENDING, TEXT_ENCODING: every report file is UTF-8 with each
                            line ending CRLF, and read strictly (RAT-142)
    _common.game_profiles   get_profile: the barrels' sizes

What uses it
    reporting/report_job.py, and the tests.
"""
from __future__ import annotations

import csv
import io
import os
import stat
import textwrap
from collections import Counter
from fractions import Fraction
from pathlib import Path

from _common.game_profiles import get_profile
from research import ov1_numeric as kernel
from research.game_state import GameRecords
from research.ov1_ledger import prevailing_status_line
from research.variant_lists import RESEARCH_FOLDER
from research.windows_text import LINE_ENDING, TEXT_ENCODING, TextRefused, text_bytes, text_of

# The folders and files of specification section 9, under results/research/<GAME>/.
REPORTS_FOLDER = 'reports'
MADE_TIMES_NAME = 'made_times.csv'
README_NAME = 'README.txt'
EXPLORATORY_HEADLINE = ('OV-1 EXPLORATORY RETROSPECTIVE - over all draws; no error bound applies; 40 is a '
                        'reference line only')
# What the second OV-1 series is, as its print-out says it in every tree. Both series are exploratory indicators
# (the simple scheme v0.2 section 5 step 6, and the reviewer's clarification 3 of entry 341): no error bound is
# claimed for either.
PREVAILING_CLAIM = (
    'An exploratory indicator, like the series over all draws: the same OV-1 calculation, with each method counted '
    'only from the draw after its establishment draw (the last draw this tree held when that version of the '
    'method was first used here) up to, and not including, the draw it is retired from. No error bound is claimed '
    'for it: methods are added, corrected and retired as the research goes on, and those choices may be influenced '
    'by observed results. 40 is a reference line only. Forecasts are computed using the permitted earlier-draw '
    'view, and each draw contributes at most once. These safeguards do not establish that method choices were '
    'independent of observed results.')
# The claim is one long sentence group; the text report breaks it into lines of at most this many characters.
CLAIM_LINE_WIDTH = 110
# What made_times.csv says of a file that is current; a file that is not says NOT CURRENT and why (RAT-74 A8.1).
CURRENT = 'current'
# The making time made_times.csv gives a report file kept from an earlier run once the file's own record of it was
# lost (S4 v0.4 item 3, RAT-163); the first line of made_times.csv; and the files of a reports folder that are not
# reports (the side file itself, the reports' inventory), with what begins or ends a file that is not one either
# (a file being written; Excel's own lock file beside a workbook it holds open).
UNKNOWN_TIME = 'unknown'
TIMES_HEADER = 'file,made,status'
NOT_REPORTS = (MADE_TIMES_NAME, 'REPORT_INVENTORY.json')
NOT_A_REPORT_START, NOT_A_REPORT_END = '~$', '.writing'


def reports_root(tree_root: Path, game_id: str) -> Path:
    """The active reports folder of a game, for example <tree>/results/research/POWERBALL/reports."""
    return Path(tree_root) / RESEARCH_FOLDER / game_id / REPORTS_FOLDER


def next_draw_names(game_id: str, draw: int) -> tuple:
    """The two next-draw files of a draw, for example ('next/next_draw_POWERBALL_d01602.txt', '... .csv')."""
    stem = f'next/next_draw_{game_id}_d{draw:05d}'
    return stem + '.txt', stem + '.csv'


def ov1_names(game_id: str, which: str) -> tuple:
    """The two files of an OV-1 print-out; which is 'prevailing' or 'exploratory'."""
    stem = f'ov1/ov1_{which}_{game_id}'
    return stem + '.txt', stem + '.csv'


def fixed(value: Fraction, places: int = 3) -> str:
    """An exact fraction as text with a fixed number of decimal places, rounded half away from zero, for example
    fixed(Fraction(49, 35)) is '1.400' and fixed(Fraction(-1, 3)) is '-0.333'. No floating point is used, so the
    same records give the same text on every machine."""
    scaled = abs(value) * 10 ** places
    whole = (2 * scaled.numerator + scaled.denominator) // (2 * scaled.denominator)
    text = f'{whole // 10 ** places}.{whole % 10 ** places:0{places}d}' if places else str(whole)
    return ('-' if value < 0 and whole else '') + text


def report_bytes(text: str) -> bytes:
    """A report's text as the code built it (ASCII; lines end in LF) as the bytes of its file: the standard's
    form, each line ending CRLF, in UTF-8 without a signature (the UTF-8 amendment, RAT-142, rule 6)."""
    return text_bytes(text)


class ReportWriter:
    """Writes report files of one game, each only if its bytes would change, and remembers what it wrote.

    root: the game's active reports folder.  made: the time of making, as text, for the side file.
    written: the names (from the reports folder) of the files this job wrote.
    """

    def __init__(self, tree_root: Path, game_id: str, made: str):
        """tree_root, game_id: whose reports.  made: the time of making, for example '2026-12-01 20:10'."""
        self.root = reports_root(tree_root, game_id)
        self.game_id = game_id
        self.made = made
        self.written = []
        self.times = None                   # {name: time}, once the side file has been read (read_times)
        self.times_lost = ''                # why the side file's record was lost: '' (it was not), or the reason
        self.times_note = ''                # the warning W4 when the side file was written afresh; '' otherwise
        self.reported_before = False        # whether this game was reported before (the evidence at hand)

    def read_times(self) -> None:
        """Read the side file of making times once, before it is first added to or put in order (S4 v0.4 item 3).

        A side file that is missing, or whose text or rows cannot be read, is not refused: its readable rows are
        kept, and if any could not be read it is written afresh at once, so that nothing is ever added to text
        that was not read; tidy_times then lists the report files it no longer dates with the time 'unknown' and
        sets times_note, the warning W4. A path that is there but is not an ordinary file, or a side file that
        cannot be reached (the disk, permissions), is a fault to put right: the OSError passes to the caller
        before anything is written.
        """
        if self.times is not None:
            return
        path = self.root / MADE_TIMES_NAME
        try:
            mode = os.lstat(path).st_mode
        except FileNotFoundError:
            self.times, self.times_lost = {}, 'was missing'
            return
        if not stat.S_ISREG(mode):
            raise OSError(f'{path} is there but is not an ordinary file. Remove what is there; the next run writes it '
                          f'afresh.')
        raw = path.read_bytes()
        times, fault = {}, ''
        try:
            rows = list(csv.reader(io.StringIO(text_of(raw, str(path)))))
        except (TextRefused, csv.Error) as refusal:
            rows, fault = [], str(refusal)
        for row in rows:
            if row == TIMES_HEADER.split(','):
                continue
            if len(row) in (2, 3) and row[0] and row[1]:
                times[row[0]] = row[1]
            elif not fault:
                fault = f'a row is not "file,made,status": {",".join(row)[:60]}'
        self.times = times
        if fault:
            self.times_lost = f'could not be read ({fault})'
            self.put_times(''.join(f'{name},{when}\n' for name, when in sorted(times.items())))

    def put_times(self, rows: str) -> None:
        """Write the side file whole, from its rows ('name,time,status' lines), unless it already holds exactly
        these bytes: beside its place under another name, then put in place."""
        path = self.root / MADE_TIMES_NAME
        data = text_bytes(TIMES_HEADER + '\n' + rows)
        try:
            if path.read_bytes() == data:
                return
        except FileNotFoundError:
            pass
        path.parent.mkdir(parents=True, exist_ok=True)
        temporary = path.with_name(path.name + NOT_A_REPORT_END)
        temporary.write_bytes(data)
        os.replace(temporary, path)

    def write(self, name: str, text: str) -> bool:
        """Write one report file unless the file on disk already holds exactly these bytes.

        name: the file, from the reports folder, forward slashes.  text: its content as the code built it (ASCII;
        lines end in LF). It is written in the standard's form, each line ending CRLF.
        Returns True if the file was written. The bytes go to a temporary name first and are then renamed, so a
        crash leaves the old file or the new one.
        """
        return self.write_bytes(name, report_bytes(text))

    def write_bytes(self, name: str, data: bytes) -> bool:
        """Write one report file from its bytes (a workbook, say) unless the file on disk already holds exactly
        them. Returns True if it was written. If the bytes cannot be written or put in place (Windows refuses
        while Excel holds a workbook open; the disk is full) the OSError passes to the caller, the file on disk
        stays as it was, and the temporary file is removed. The first call reads the side file of making times
        (read_times), before anything is written: one that is not project text is written afresh, never added to
        (RAT-142 as S4 v0.4 item 3 applies it to this file, which the reports derive)."""
        self.read_times()
        path = self.root / name
        if path.is_file() and path.read_bytes() == data:
            return False
        path.parent.mkdir(parents=True, exist_ok=True)
        temporary = path.with_name(path.name + '.writing')
        try:
            with open(temporary, 'wb') as stream:
                stream.write(data)
            os.replace(temporary, path)
        except OSError:
            temporary.unlink(missing_ok=True)
            raise
        self.written.append(name)
        # The time is noted at once, at the end of the side file, so that a job that is interrupted has still
        # recorded when it made each file; tidy_times puts the side file in order at the end of the job.
        with open(self.root / MADE_TIMES_NAME, 'a', encoding=TEXT_ENCODING, newline=LINE_ENDING) as stream:
            stream.write(f'{name},{self.made}\n')
        self.times[name] = self.made
        return True

    def tidy_times(self, not_current: dict | None = None) -> None:
        """Put the side file of making times in order: one row for each report file in the active folder, with
        the latest time noted for it and whether it is current, sorted by name.

        not_current: {name: why} for files that are on disk but not current (a workbook Excel holds open, for
        example); every other file is current.
        If the side file's record was lost (missing while earlier reports are on disk, or not readable), each
        report file it no longer dates is listed with the time 'unknown', and times_note says so (W4), even when this
        run has dated every file again, if the game was reported before (reported_before: the evidence at hand); a
        reports folder with no side file, no earlier report file and no inventory (a game's first run) is not a
        loss.
        """
        self.read_times()
        not_current = not_current or {}
        times = {name: when for name, when in self.times.items() if (self.root / name).is_file()}
        if self.times_lost:
            undated = sorted(set(self.report_files()) - set(times))
            times.update((name, UNKNOWN_TIME) for name in undated)
            if undated or self.times_lost != 'was missing' or self.reported_before:
                self.times_note = (
                    f'WARNING W4: {self.game_id}: the reports\' status file {MADE_TIMES_NAME} {self.times_lost}; it '
                    f'is written afresh: {len(undated)} report file{"" if len(undated) == 1 else "s"} kept from '
                    f'earlier runs {"is" if len(undated) == 1 else "are"} listed with the making time '
                    f'"{UNKNOWN_TIME}", each current or not as this run found it.')
        if not times and not (self.root / MADE_TIMES_NAME).is_file():
            return                          # nothing written and nothing held: no side file is made
        # Written as bytes compared, so that a side file in another form is put right as well as one in another order.
        self.put_times(''.join(
            f'{name},{when},{("NOT CURRENT: " + not_current[name]) if name in not_current else CURRENT}\n'
            for name, when in sorted(times.items())))

    def report_files(self) -> list:
        """Every report file in the game's reports folder, from the folder with forward slashes: every ordinary
        file but the side file, the inventory, a file being written and Excel's own lock file."""
        if not self.root.is_dir():
            return []
        return [path.relative_to(self.root).as_posix() for path in self.root.rglob('*')
                if path.is_file() and path.relative_to(self.root).as_posix() not in NOT_REPORTS
                and not path.name.startswith(NOT_A_REPORT_START) and not path.name.endswith(NOT_A_REPORT_END)]


def foreign_lists(records: GameRecords) -> list:
    """The stored lists a report leaves out, each in plain words: those of installed methods that are held, and
    those of methods not installed in the tree; for example ['E_901/TOY_C_V1 (not installed here)']; [] if none."""
    held = [f'{state.variant.identity} (installed, held: {state.foreign_reason})' for state in records.states
            if state.held]
    return held + [f'{identity} (not installed here)' for identity in records.foreign]


def preamble(records: GameRecords, title: str, runs_to, variants: int) -> list:
    """The lines every report begins with: its title, the game, the draw it runs to, how many methods it holds,
    the tree that made it, the foreign lists that were ignored, and any marker that derived results are not
    current.

    runs_to: a draw number, or None for "no draw yet".  variants: how many methods the report holds.
    """
    foreign = foreign_lists(records)
    lines = [title,
             f'Game: {records.game_id}    Runs to draw: {runs_to if runs_to is not None else "none yet"}    '
             f'Methods: {variants}',
             f'Made by: the {records.role} tree at {records.tree_root}    (time of making: see {MADE_TIMES_NAME})',
             'Foreign lists ignored: ' + ('; '.join(foreign) if foreign else 'none')]
    if records.cutoff is not None:
        lines.append(f'RESULTS NOT CURRENT FROM DRAW {records.cutoff[0]} ({records.cutoff[1]}): no report is made '
                     f'for that draw or a later one until the owner settles it.')
    return lines


def as_csv(preamble_lines: list, header: list, rows: list) -> str:
    """A report's CSV text: the preamble as lines beginning '# ', then the column names, then the rows."""
    out = io.StringIO()
    out.write(''.join(f'# {line}\n' for line in preamble_lines))
    writer = csv.writer(out, lineterminator='\n')
    writer.writerow(header)
    writer.writerows(rows)
    return out.getvalue()


def as_table(header: list, rows: list) -> list:
    """A list of rows as text lines with columns padded to their widest cell (text left, the rest as given)."""
    cells = [[str(cell) for cell in row] for row in [header] + rows]
    widths = [max(len(row[column]) for row in cells) for column in range(len(header))]
    return ['  '.join(cell.ljust(width) for cell, width in zip(row, widths)).rstrip() for row in cells]


def next_draw_report(records: GameRecords, draw: int) -> tuple:
    """The next-draw report for a draw: what each method forecast for it.

    Returns (the .txt text, the .csv text). One row for each method that is not held and has a line for the
    draw, or is retired from a draw at or below it.
    """
    barrels = [b.barrel_id for b in get_profile(records.game_id).barrels]
    header = ['method', 'line']
    for barrel in barrels:
        header += [f'{barrel.lower()}_top', f'{barrel.lower()}_worst']
    header += ['made_before_the_result_was_on_file', 'note']
    rows = []
    for state in sorted(records.workable, key=lambda s: s.variant.identity):
        facts = state.targets.get(draw)
        withdrawn = state.status.is_withdrawn_at(draw)
        if facts is None and not withdrawn:
            continue
        note = ''
        if withdrawn:
            note = f'RETIRED from draw {state.status.withdrawn_from}: {state.status.withdrawn_reason}'
        if facts is None:
            rows.append([state.variant.identity, 'none'] + ['-'] * (2 * len(barrels)) + ['-', note])
            continue
        cells = [state.variant.identity, facts.status if facts.status == 'FORECAST' else f'NO_FORECAST: {facts.reason}']
        for barrel in barrels:
            for which in ('top', 'worst'):
                cells.append(' '.join(str(n) for n in sorted(facts.sets[barrel][which])) if facts.sets else '-')
        cells += ['no' if facts.result_on_file else 'yes', note]
        rows.append(cells)
    lines = preamble(records, f'NEXT-DRAW FORECASTS - {records.game_id} - draw {draw}', draw, len(rows))
    lines.append('What each method forecast for this draw: its TOP and WORST numbers in each barrel. A descriptive '
                 'list. It selects nothing.')
    lines.append(prevailing_status_line(records))
    return '\n'.join(lines + [''] + as_table(header, rows)) + '\n', as_csv(lines, header, rows)


def _ov1_rows(lines: list) -> tuple:
    """The table rows of an OV-1 print-out, one a draw, from draw_line results or ledger lines."""
    header = ['draw', 'counted', 'no_pair', 'x', 'z', 'variance', 'score_lower_bound', 'reached_40',
              'counted_made_before_result', 'counted_made_after_result', 'rerun']
    rows = []
    for line in lines:
        content, audit = line['content'], line.get('audit', {})
        counted = sum(1 for member in content['cohort'] if member['state'] == 'counted')
        rows.append([content['draw'], counted, len(content['cohort']) - counted, content['x'],
                     content['z'] if content['z'] is not None else 'factor exactly 1',
                     f'{content["variance"][0]}/{content["variance"][1]}', content['score_lower_bound'],
                     'yes' if content['crossed'] else 'no', audit.get('counted_before_result', '-'),
                     audit.get('counted_after_result', '-'), (line.get('envelope') or {}).get('rerun') or '-'])
    return header, rows


def _ov1_counts(records: GameRecords, lines: list) -> list:
    """The plain counts printed beside an OV-1 score, taken from the lines' audit parts and envelopes."""
    before = sum(line.get('audit', {}).get('counted_before_result', 0) for line in lines)
    after = sum(line.get('audit', {}).get('counted_after_result', 0) for line in lines)
    where = Counter()
    for line in lines:
        where.update(line.get('audit', {}).get('computed_in', {}))
    reruns = Counter((line.get('envelope') or {}).get('rerun') for line in lines)
    reruns.pop(None, None)
    no_pair = [line['content']['draw'] for line in lines
               if any(member['state'] != 'counted' for member in line['content']['cohort'])]
    return [f'The tree that made this report: {records.role} at {records.tree_root}',
            f'Draws counted: {len(lines)}',
            f'Counted forecasts made before the result was on file: {before}; after: {after}',
            'Draws whose lines were written by a historical walk-forward rerun: '
            + ('; '.join(f'{name}: {times}' for name, times in sorted(reruns.items())) if reruns else '0'),
            'Where the counted forecasts were computed: '
            + ('; '.join(f'{role} {times}' for role, times in sorted(where.items())) if where else 'none yet'),
            'Lines with a "no pair" member: ' + (f'{len(no_pair)}, the first at draw {no_pair[0]}' if no_pair else '0')]


def prevailing_report(records: GameRecords) -> tuple:
    """The prevailing OV-1 print-out, from the stored ledger. Returns (the .txt text, the .csv text)."""
    lines_on_file = records.ledger_lines
    runs_to = lines_on_file[-1]['content']['draw'] if lines_on_file else None
    cohort_now = len(lines_on_file[-1]['content']['cohort']) if lines_on_file else 0
    lines = preamble(records, f'OV-1 PREVAILING SCORE - {records.game_id}', runs_to, cohort_now)
    lines += [''] + textwrap.wrap(PREVAILING_CLAIM, CLAIM_LINE_WIDTH) + ['', prevailing_status_line(records)]
    lines += _ov1_counts(records, lines_on_file)
    header, rows = _ov1_rows(lines_on_file)
    return '\n'.join(lines + [''] + as_table(header, rows)) + '\n', as_csv(lines, header, rows)


def exploratory_report(records: GameRecords, series: list) -> tuple:
    """The exploratory OV-1 print-out, from ov1_ledger.exploratory_series. Returns (the .txt, the .csv text)."""
    runs_to = series[-1]['content']['draw'] if series else None
    lines = preamble(records, EXPLORATORY_HEADLINE, runs_to, len(records.workable))
    lines += [f'OV-1 exploratory - {records.game_id}: the same calculation over every draw that has any scored '
              f'pair, counting every method wherever it has one.']
    if series:
        last = series[-1]['content']
        lines.append(f'Value now (not a bound on any error): {last["score_lower_bound"]}; reference line '
                     f'{kernel.BAR}: ' + ('reached' if any(l['content']['crossed'] for l in series) else 'not reached'))
    lines += _ov1_counts(records, series)[1:]
    header, rows = _ov1_rows(series)
    return '\n'.join(lines + [''] + as_table(header, rows)) + '\n', as_csv(lines, header, rows)


def readme_text(game_id: str) -> str:
    """The README of a game's reports folder: what each file is, in plain words."""
    return '\n'.join([
        f'Reports of the research system - {game_id}',
        '',
        'These files are print-outs. They are made from the forecast and score lists, the accepted results and the',
        'status files, and are made again whenever those change. They are not evidence and nothing reads them back.',
        'Do not edit them. An edited next-draw or OV-1 file is replaced at the next run; an edited ranking report',
        'stays until its draw\'s reports are next made, and until then it is not what the records give. A missing',
        'file that the reports still ask for is made again at the next run.',
        '',
        f'rankings/d<draw>/rank_{game_id}_d<draw>_<sort>_<title>.txt',
        '    The ranking reports: each method\'s TOP and WORST as they stood at that draw, ordered by one criterion,',
        '    one file for each sort with a text file (REPORT_SETTINGS.ini). A descriptive order. It selects nothing.',
        '    From MR5 on (MR5, MR5.FROZEN, MR10, MR10.BOTTOM, MR11) a report is one row a method, headed',
        '    METHOD RANKING.',
        f'rankings/d<draw>/rank_{game_id}_d<draw>.csv',
        '    Every track, every value, both tails, Z, and a rank for every sort, one row a track.',
        f'rankings/d<draw>/rank_{game_id}_d<draw>_hit_rates.csv',
        '    MR16, the hit rates: one row for each track and kind of success (any prize, each division, at least',
        '    2, 3 or 4 main hits, the Powerball): its rate, an exact interval, Z, and what 3 sigma would need.',
        f'rankings/d<draw>/rank_{game_id}_d<draw>_methods.csv',
        '    The method table, one row a method: where the numbers drawn stood in its whole ranking (MR5, MR5.FROZEN),',
        '    its gain at the very top and the very foot (MR10, MR10.BOTTOM), and TOP against WORST (MR11).',
        f'rankings/d<draw>/rank_{game_id}_d<draw>.xlsx',
        '    The Excel workbook of a draw: At a glance (the short view, first); the CSVs\' values as tables to',
        '    sort and filter (Rankings, Methods, Hit rates; on At a glance, Rankings and Methods each Z is shaded',
        '    by how far it stands from luck, the rule under each table); legends; the game\'s fair reference; the',
        '    numbers sheet (the numbers drawn beside each method\'s forecast); and the Draw detail sheets, one row',
        '    for each scored draw. Kept for the latest draw and for each draw asked for by DRAW n or ALL',
        '    --workbooks. A workbook that is open in Excel cannot be replaced: close it and run Run_Reports.bat.',
        f'rank_{game_id}_csv_columns.txt, rank_{game_id}_hit_rates_csv_columns.txt and '
        f'rank_{game_id}_methods_csv_columns.txt',
        '    What every column of those three CSVs holds, in plain words (one file each for the game, not one a draw).',
        'REPORT_INVENTORY.json',
        '    Which draws have ranking reports and what they were made from, so that a stale one is made again.',
        '    Bookkeeping only: a run reads it to keep the reports current; no figure in a report comes from it.',
        f'next/next_draw_{game_id}_d<draw>.txt and .csv',
        '    What each method forecast for a draw. One for every draw that some forecast was made for before its',
        '    result was on file.',
        f'ov1/ov1_prevailing_{game_id}.txt and .csv',
        '    The second OV-1 series: one line a draw, each method counted from its establishment draw until it',
        '    is retired. Exploratory, like the one below; with the counts that say what kind of evidence it is.',
        f'ov1/ov1_exploratory_{game_id}.txt and .csv',
        '    The same calculation over all scored history. A retrospective: no error bound applies.',
        f'{MADE_TIMES_NAME}',
        '    When each file was last made, and whether it is current (kept here so that the same records give the',
        '    same report bytes).',
        '']) + '\n'
