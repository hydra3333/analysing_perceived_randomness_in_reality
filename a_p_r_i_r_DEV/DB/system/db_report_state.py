"""Which ranking CSVs of a game a build may load: the inventory, the settings, the endpoints and what is current.

What this file is for
    A game's results database (R-052) holds the ranking reports' own figures, but only from a CSV that is there,
    current and valid. This file answers the first two for every draw of the database and each of the three kinds
    of CSV (tracks, methods, hit rates), before any CSV is opened, and keeps each fact apart:
      - eligible: a ranking report can run to the draw at all (the reviewed reporting/report_job.scored_draws: some
        track of the report's population has a score for it, below any results-not-current marker);
      - held, pending, workbook asked: what the tree's report inventory says, or "not known" where no inventory could
        be read;
      - present: the file is there;
      - current: the inventory holds the draw, the draw is not pending, the reviewed staleness rule
        (reporting/inventory.staleness) does not call its tables stale, and the CSV format is switched on in the
        report settings now. "Current" is a working classification by the inventory and the settings: it is not
        proof of where a file came from.
    Where a CSV is not to be examined it has its reason here, one of a short list, in plain words, with what puts it
    right. A file found for a draw that cannot have a report, or for no draw of the database, is named and never
    loaded. Nothing here fails a build: a report that is not loaded is left out with its reason, and the science
    never depends on it. It reads; it writes nothing.

Which part of the specification it carries out
    doc/Predictive_Randomness_R052_Model_And_Loader_Design_v0_8.md (RAT-193), section 7.2A (which draws can have a
    report; the facts kept apart; current; the reasons) and N2 and N3 of its section 2;
    exchange/Claude_R052_Field_Inventory_And_Coverage_v0_5_20261222.md, the reports' coverage.

Which of the project's own modules it uses
    reporting.inventory         read_inventory, new_inventory, staleness, TABLES: the inventory and the stale rule
    reporting.report_job        scored_draws, ranking_files_on_disk: the eligible draws; the files that are there
    reporting.report_settings   read_settings, CSV: the settings in force now
    reporting.track_table       TrackTable: the reviewed table the eligible draws come from
    reporting.ranking_reports, reporting.method_reports, reporting.hit_rates   each kind's file name
    reporting.printouts         reports_root, MADE_TIMES_NAME: where the reports lie; the status file
    reporting.fair_laws, reporting.measures   the game's sorts, for the settings shown
    research.code_identity      reporting_fingerprint: what the reports would be made by now
    db_report_fields            TRACKS, METHODS, HIT_RATES: the three kinds

What uses it
    db_build.py (the build), db_report_files.py (which files to examine), and the tests.
"""
from __future__ import annotations

import csv
import hashlib
import io
from dataclasses import dataclass, field
from pathlib import Path

from reporting import fair_laws, hit_rates, inventory, measures, method_reports, printouts, ranking_reports
from reporting import report_job, report_settings
from reporting.track_table import TrackTable
from research import code_identity

import db_report_fields as fields
from db_report_fields import HIT_RATES, KINDS, METHODS, TRACKS

# The three states of the tree's report inventory at a build (bld_report_inventory_state).
READ, ABSENT, UNREADABLE = 'READ', 'ABSENT', 'UNREADABLE'
# The function that names each kind's CSV of a draw, from the game's reports folder.
NAME_OF = {TRACKS: ranking_reports.csv_name, METHODS: method_reports.file_name, HIT_RATES: hit_rates.file_name}
# Why a CSV is not loaded, as far as the tree's records alone can say: the plain words kept in rcv_reason, and what
# puts it right (for the validation report). {game} is filled in.
NOT_ELIGIBLE = ('no report can run to this draw: no track has a score for it, or it lies at or after a '
                'results-not-current marker', 'nothing: there is no report to have')
NONE_KEPT = ('none was kept: the reports were not asked for this draw',
             'Run_Reports.bat ALL --game {game} makes every ranking report, then DB_BUILD.bat {game}')
HELD_MISSING = ('the inventory holds it and the file is missing',
                'run Run_Reports.bat --game {game}, which makes a missing file again, then DB_BUILD.bat {game}')
STRAY = ('a file the inventory does not hold: nothing says what it was made from',
         'Run_Reports.bat ALL --game {game} makes every ranking report again, then DB_BUILD.bat {game}')
PENDING = ('the draw is marked pending in the report inventory: its reports must still be made',
           'close any open workbook, run Run_Reports.bat --game {game}, then DB_BUILD.bat {game}')
STALE = ('stale by the report inventory: what it was made from has changed',
         'run Run_Reports.bat --game {game}, which makes stale reports again, then DB_BUILD.bat {game}')
CSV_OFF = ('the CSV format is switched off in the report settings now, so the reporting part no longer answers for '
           'any CSV', 'switch csv on in REPORT_SETTINGS.ini, run Run_Reports.bat --game {game}, then DB_BUILD.bat '
                      '{game}')
SETTINGS_REFUSED = ('the report settings cannot be read, so whether the CSV format is on is not known',
                    'correct REPORT_SETTINGS.ini (Run_Reports.bat says what is wrong), then DB_BUILD.bat {game}')
NO_INVENTORY = {ABSENT: ('the report inventory is absent, so nothing says what this file was made from',
                         'Run_Reports.bat ALL --game {game} makes every ranking report and the inventory again, then '
                         'DB_BUILD.bat {game}'),
                UNREADABLE: ('the report inventory cannot be read, so nothing says what this file was made from',
                             'Run_Reports.bat ALL --game {game} makes every ranking report and the inventory again, '
                             'then DB_BUILD.bat {game}')}


@dataclass
class Coverage:
    """One draw and one kind of ranking CSV, as far as it is known before the file is opened.

    draw, kind: the draw and TRACKS, METHODS or HIT_RATES.  name: the file's name from the reports folder.
    eligible, present: as the module's header says.  current: True, False (stale), or None (the evidence cannot
    say).  reason: (why it is not loaded, what puts it right), or None for a file that is present and current and
    so is to be examined.  status: what made_times.csv says of it, or None.  detail: what more is known of the
    reason, which can name methods: for the validation report alone, never for the database.
    """
    draw: int
    kind: str
    name: str
    eligible: bool
    present: bool
    current: bool | None
    reason: tuple | None
    status: str | None
    detail: str = ''


@dataclass
class ReportState:
    """What a tree's records say of a game's ranking reports at a build.

    game_id: the game.  folder: its reports folder.  inventory_state: READ, ABSENT or UNREADABLE.
    inventory_sha256: of the inventory's bytes as read, or None.  noted: the inventory, or None.
    settings: the report settings in force, or None if they are refused (settings_fault then says why).
    scored: the eligible draws, rising.  stale: the reviewed staleness, or None where there is no inventory.
    coverage: {(draw, kind): Coverage} for every draw of the database.  elsewhere: the names of ranking CSVs that
    lie in the reports folder and belong to no draw of the database.
    """
    game_id: str
    folder: Path
    inventory_state: str
    inventory_sha256: str | None
    noted: object
    settings: object
    settings_fault: str | None
    scored: list
    stale: object
    coverage: dict = field(default_factory=dict)
    elsewhere: list = field(default_factory=list)


def read_statuses(folder: Path) -> dict:
    """{file name: its status} from the reports' status file (made_times.csv: file, made, status), for example
    {'rankings/d01593/rank_POWERBALL_d01593.csv': 'current'}. The time of making is never read out. A file that is
    missing or cannot be read gives {}: the status corroborates and decides nothing."""
    try:
        text = (folder / printouts.MADE_TIMES_NAME).read_bytes().decode('utf-8')
        return {row[0]: row[2] for row in csv.reader(io.StringIO(text)) if len(row) == 3 and row[0] != 'file'}
    except (OSError, UnicodeDecodeError, csv.Error):
        return {}


def read_the_inventory(folder: Path) -> tuple:
    """(state, the SHA-256 of its bytes or None, the inventory or None). Only a file that is not there at all is
    ABSENT; one that is there and cannot be used is UNREADABLE."""
    try:
        noted = inventory.read_inventory(folder)
        if noted is None:
            return ABSENT, None, None
        return READ, hashlib.sha256(inventory.inventory_path(folder).read_bytes()).hexdigest(), noted
    except (inventory.InventoryFault, OSError):
        return UNREADABLE, None, None


def reason_of(state: ReportState, draw: int, present: bool) -> tuple:
    """(current, reason) of one eligible draw's CSV of one kind, by the first of these that holds: no inventory;
    a draw the inventory does not hold; a pending draw; settings that cannot be read, or the CSV format off;
    stale; held and missing. (True, None) is a file to be examined."""
    noted = state.noted
    if noted is None:
        return None, (NO_INVENTORY[state.inventory_state] if present else NONE_KEPT)
    if draw not in noted.held:
        return None, (STRAY if present else NONE_KEPT)
    if draw in noted.pending:
        return None, PENDING
    if state.settings is None:
        return None, SETTINGS_REFUSED
    if not state.settings.wants(report_settings.CSV):
        return None, CSV_OFF
    if state.stale.is_stale(inventory.TABLES, draw):
        return False, STALE
    if not present:
        return True, HELD_MISSING
    return True, None


def look(tree_root: Path, acceptance, draws) -> ReportState:
    """Look at a game's ranking reports as the tree's records describe them. Nothing is opened but the inventory,
    the settings and the status file.

    tree_root: the tree.  acceptance: db_acceptance.accept's result for the game, accepted.  draws: every draw of
    the database, the game's first through N + 1.
    Returns the ReportState, its coverage holding a Coverage for every draw and each kind.
    """
    tree_root, game_id, records = Path(tree_root), acceptance.game_id, acceptance.records
    folder = printouts.reports_root(tree_root, game_id)
    inventory_state, digest, noted = read_the_inventory(folder)
    try:
        settings, settings_fault = report_settings.read_settings(tree_root), None
    except report_settings.ReportSettingsRefused as refusal:
        settings, settings_fault = None, str(refusal)
    scored = report_job.scored_draws(TrackTable(records), records)
    stale = None
    if noted is not None:
        text_digest = settings.text_digest() if settings is not None else noted.text_sorts
        now = inventory.new_inventory(records, acceptance.identity, code_identity.reporting_fingerprint(tree_root),
                                      text_digest)
        stale = inventory.staleness(noted, now, records)
    state = ReportState(game_id, folder, inventory_state, digest, noted, settings, settings_fault, scored, stale)
    statuses, eligible = read_statuses(folder), set(scored)
    on_disk = report_job.ranking_files_on_disk(folder)
    expected = set()
    for draw in draws:
        for kind in KINDS:
            name = NAME_OF[kind](game_id, draw)
            expected.add(name)
            present = name in on_disk
            current, reason = reason_of(state, draw, present) if draw in eligible else (None, NOT_ELIGIBLE)
            state.coverage[draw, kind] = Coverage(draw, kind, name, draw in eligible, present, current, reason,
                                                  statuses.get(name),
                                                  '; '.join(stale.reasons) if reason is STALE else '')
    state.elsewhere = sorted(name for name in on_disk - expected if name.endswith('.csv'))
    return state


def state_rows(state: ReportState, draws) -> dict:
    """The rows the records alone give: {'report_inventory': [one, or none], 'report_setting': [...],
    'report_endpoint': [one for every draw of the database]}.

    The settings shown are those in force now: the three formats, and whether each sort of this game's two tables
    has a text file. With no inventory read, what is held, pending or asked is not known (empty), never "no".
    """
    noted, rows = state.noted, {'report_inventory': [], 'report_setting': [], 'report_endpoint': []}
    if noted is not None:
        made_in = noted.made_from.get('tree')
        role, root = made_in if isinstance(made_in, list) and len(made_in) == 2 else (None, None)
        rows['report_inventory'].append({
            'rin_id': 1, 'rin_format': inventory.INVENTORY_FORMAT, 'rin_made_in_role': role,
            'rin_made_in_tree_root': root, 'rin_reporting_fingerprint': noted.made_from.get('reporting'),
            'rin_engine_fingerprint': noted.made_from.get('engine'),
            'rin_reported_to_drw_number': noted.reported_to, 'rin_is_complete': int(noted.complete)})
    if state.settings is not None:
        laws = fair_laws.laws_of_game(state.game_id)
        on_off = {True: report_settings.ON, False: report_settings.OFF}
        rows['report_setting'] = [{'rst_name': f'format.{kind}', 'rst_value': on_off[state.settings.wants(kind)]}
                                  for kind in report_settings.FORMATS]
        rows['report_setting'] += [{'rst_name': f'text_sort.{sort.identity}',
                                    'rst_value': on_off[state.settings.text_sorts[sort.identity]]}
                                   for sort in tuple(measures.sorts_of(laws)) + tuple(measures.method_sorts_of(laws))]
    eligible = set(state.scored)
    for draw in draws:
        known = noted is not None
        rows['report_endpoint'].append({
            'rep_drw_number': draw, 'rep_is_eligible': int(draw in eligible),
            'rep_is_held': int(draw in noted.held) if known else None,
            'rep_is_pending': int(draw in noted.pending) if known else None,
            'rep_workbook_was_asked': int(draw in noted.workbooks_asked) if known else None})
    return rows


# What is said of a file that is present and current and that no examination was handed in for: the build examines
# every such file, so this is a fault of the build itself to report, and is never taken for a file that passed.
NOT_EXAMINED = ('it is present and current, and was not examined', 'report it: a build examines every such file')
# The companion text of each kind's CSVs (its column guide), from the game's reports folder.
GUIDE_OF = {TRACKS: ranking_reports.csv_columns_name, METHODS: method_reports.columns_name,
            HIT_RATES: hit_rates.columns_name}
# How the reason of a file that failed one of the loader's checks begins, and what puts such a file right.
FAILED = 'the file failed a check'
REMAKE = ('Run_Reports.bat ALL --game {game} makes every ranking report again, then DB_BUILD.bat {game}; if the '
          'same file fails again, report it')
# The words of each kind in the validation report.
KIND_WORDS = {TRACKS: 'tracks', METHODS: 'methods', HIT_RATES: 'hit rates'}
# What the validation report says of every loaded CSV: what "current" rests on, and where that ends (N3).
CURRENT_WORDS = ('Each is current by this tree\'s report inventory and settings (held, not pending, not stale, CSV '
                 'switched on now) and agrees with the science on the counts checked. That is not proof of where a '
                 'file came from: the inventory cannot show a report left behind by a reporting run that ended while '
                 'a format was switched off. If that may have happened: close any open report file, complete '
                 'Run_Reports.bat ALL with CSV on, then DB_BUILD.bat again.')


def coverage_rows(state: ReportState, examined: dict | None = None) -> list:
    """The report_coverage rows: one for every draw of the database and each kind, whatever was kept.

    examined: {(draw, kind): (valid, the role the file says it was made in, db_report_files.FileFault or None)} for
    the files that were present and current and so were opened.
    A file is loaded only if it is present, current and valid; otherwise its reason is given in plain words that
    name no method. What was found, with its names, is kept beside it for the validation report (Coverage.detail).
    """
    rows = []
    for (draw, kind), item in state.coverage.items():
        reason, valid, role = item.reason, None, None
        if reason is None:
            valid, role, fault = (examined or {}).get((draw, kind), (None, None, None))
            if valid is None:
                reason = NOT_EXAMINED
            elif not valid:
                reason, item.detail = (f'{FAILED}: {fault.check}', REMAKE), str(fault)
        item.reason = reason
        rows.append({'rcv_drw_number': draw, 'rcv_kind': kind, 'rcv_file_is_present': int(item.present),
                     'rcv_is_current': None if item.current is None else int(item.current),
                     'rcv_is_valid': None if valid is None else int(valid), 'rcv_is_loaded': int(reason is None),
                     'rcv_made_times_status': item.status, 'rcv_file_tree_role': role if reason is None else None,
                     'rcv_reason': None if reason is None else reason[0]})
    return rows


def head_lines(state: ReportState) -> list:
    """What the head of a validation report says of the ranking reports, once coverage_rows has been made: how
    many CSVs are loaded and what that rests on; then, loudly, every CSV that could have been loaded and was not:
    what, why, where and what puts it right; then the files that belong to no draw that can have a report.
    """
    game_id = state.game_id
    items = [item for item in state.coverage.values() if item.eligible]
    loaded = [item for item in items if item.reason is None]
    lines = [f'RANKING REPORTS LOADED: {len(loaded):,} files of {len({item.draw for item in loaded}):,} draws.'
             + (f' {CURRENT_WORDS}' if loaded else '')]
    left, by_draw, groups = [item for item in items if item.reason is not None], {}, {}
    for item in left:
        by_draw.setdefault((item.reason, item.detail, item.draw), []).append(KIND_WORDS[item.kind])
    for (reason, detail, draw), kinds in by_draw.items():       # together only the draws that lack the very same kinds
        groups.setdefault((reason, detail, ', '.join(kinds)), []).append(draw)
    lines.append(f'RANKING REPORTS NOT LOADED: {len(left):,} files of {len({item.draw for item in left}):,} draws, '
                 f'of the {len(state.scored):,} draws a report can run to. Everything else is loaded; the science '
                 f'is whole.')
    for ((why, fix), detail, kinds), draws in groups.items():
        lines += [f'  {game_id} {report_job.draws_in_words(draws)}: {kinds}',
                  f'    where:  results\\research\\{game_id}\\reports\\rankings\\d<draw>\\',
                  f'    why:    {why}{f" ({detail})" if detail else ""}',
                  '    so:     this database has no reported measures or rankings of that kind through those draws',
                  f'    to fix: {fix.format(game=game_id)}']
    strays = sorted(item.name for item in state.coverage.values() if item.present and not item.eligible)
    if strays or state.elsewhere:
        lines.append(f'RANKING CSV FILES FOUND FOR A DRAW THAT CANNOT HAVE A REPORT, OR FOR NO DRAW OF THIS DATABASE '
                     f'(never loaded): {len(strays) + len(state.elsewhere)}')
        lines += [f'  {name}' for name in strays + state.elsewhere]
    return lines


# What puts right each reason kept in rcv_reason, for a notice made from the database alone (where only the reason
# is kept). A reason that begins with FAILED has REMAKE; one that is not here has UNKNOWN_FIX.
FIX_OF = dict((NONE_KEPT, HELD_MISSING, STRAY, PENDING, STALE, CSV_OFF, SETTINGS_REFUSED, NOT_EXAMINED,
               *NO_INVENTORY.values()))
UNKNOWN_FIX = 'the report of the build that made this database says what puts it right'


def fix_of(why: str) -> str:
    """What puts right a ranking CSV that was not loaded for the reason why (an rcv_reason), with {game} still to be
    filled in; for example fix_of('none was kept: the reports were not asked for this draw') is 'Run_Reports.bat
    ALL --game {game} makes every ranking report, then DB_BUILD.bat {game}'."""
    return REMAKE if why.startswith(FAILED) else FIX_OF.get(why, UNKNOWN_FIX)


def lacking(state: ReportState) -> tuple:
    """Which draws that can have a ranking report lack one in the database, once coverage_rows has been made:
    ({why: the draws with a CSV not loaded for that reason}, how many draws can have a report), for example
    ({'none was kept: the reports were not asked for this draw': {1145, ..., 1594}}, 453)."""
    found = {}
    for item in state.coverage.values():
        if item.eligible and item.reason is not None:
            found.setdefault(item.reason[0], set()).add(item.draw)
    return found, len(state.scored)


def notice_lines(game_id: str, tree_root, missing: dict, eligible: int, where: str, opening: bool = False) -> list:
    """The loud notice that a database lacks ranking reports, as lines for a box; [] where it lacks none.

    game_id: the game.  tree_root: the tree whose commands put it right.  missing, eligible: as lacking() gives
    them, or as the database's own report_coverage and report_endpoint do.  where: where the reasons are to be
    read, for the last line.  opening: True at the opening of a database, which may have been built some time ago: it
    is then said first that reports made since then need only a new build (the tree is not looked at to tell).
    A draw counts if any of its kinds of report is not loaded. What to do is said once for each different remedy,
    with the draws it is for.
    """
    if not missing:
        return []
    draws, by_fix = set().union(*missing.values()), {}
    for why, its_draws in missing.items():
        by_fix.setdefault(fix_of(why).format(game=game_id), set()).update(its_draws)
    lines = [f'{game_id}: RANKING REPORTS ARE MISSING OR INCOMPLETE IN THIS DATABASE FOR {len(draws):,} OF THE '
             f'{eligible:,} DRAWS THAT CAN HAVE THEM.',
             'The science is whole. Missing are only the reported measures and rankings through those draws.', '',
             'WHAT TO DO:']
    if opening:
        lines += ['  If you have already made the missing reports since this database was built, simply run '
                  f'DB_BUILD.bat {game_id} again.', '  Otherwise:']
    lines += [f'  {report_job.draws_in_words(its_draws)}: {fix}' for fix, its_draws in by_fix.items()]
    return lines + [f'(Run_Reports.bat is in the tree\'s own folder, {tree_root}; DB_BUILD.bat is in its DB folder.)',
                    '', f'Why, draw by draw: {where}.']


def guide_words(state: ReportState) -> dict:
    """{field: the reporting part's own words for the report column it holds}, for the dictionary's
    dic_report_words: for each kind of CSV whose column guide the tree has, every field a heading is kept in, with
    the words of that column as the guide gives them. The words are taken from the reporting part's own list of
    columns, from which it writes the guide; where the tree has no guide of a kind, that kind's fields have none.
    """
    laws, found = fair_laws.laws_of_game(state.game_id), {}
    for kind in KINDS:
        if not (state.folder / GUIDE_OF[kind](state.game_id)).is_file():
            continue
        columns = fields.report_columns(laws, kind)
        words = {column.name: column.words for column in columns}
        for item in fields.headings_of(kind, columns):
            if item.field is not None and item.disposition in (fields.KEY, fields.ONCE, fields.ROW):
                found.setdefault(item.field, words[item.heading])
    return found
