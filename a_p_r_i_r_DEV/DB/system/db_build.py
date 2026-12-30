"""DB_BUILD: build a new results database of a game from the tree's stored science.

What this file is for
    DB_BUILD.bat POWERBALL | OZLOTTO | BOTH starts this file with the tree's own Python. For each game asked for it
    looks at the tree's stored science, and if that is accepted it makes a new database file in the tree's DB folder,
    DB_<GAME>_d<N>_<yyyymmdd>_<hhmmssmmm>.sqlite (N the last accepted draw; the PC's local time to the millisecond),
    with the build's validation report beside it under the same name ending .build_report.txt. A build that fails
    leaves no database and a report of its own, DB_<GAME>_FAILED_<stamp>.build_report.txt, saying what was found and
    what to do. No build ever overwrites, replaces or removes a database: every earlier one stays exactly as the
    owner left it, his research in it.

    The start is the start of every command of a tree, in this order: the settings and the working folders
    (enter_tree); the Python running is the tree's own; the tree's lock, held for the whole build; in a QA or a PROD
    the installed software against its record; the project's database software of this tree (in a QA or a PROD the
    installed set against DB's own record; in DEV the working files the project's list names, as they stand). The
    owner's own files and his list are never looked at.

    With --if-needed after the game, as Run_Research.bat gives it, a game whose newest database matches the tree in
    all five comparisons that every opening makes (db_status) is passed over: nothing it is made from has changed.
    Whatever cannot be compared counts as changed, so that a doubt means a new database and never a missing one.

    It writes only inside the DB folder (and the tree's lock while it runs). It runs no report, no research job and
    no updater, fills no gap, repairs nothing, and writes no line to the job log.

    What it loads: the science (the game and its fair reference, the accepted results, the included variants'
    forecasts, tickets and scores, the method figures and both OV-1 series); what the tree's records say of the
    ranking reports (the inventory, the settings now, every draw as an endpoint, and for each draw and kind of CSV
    whether it is there and current); and the rows of every ranking CSV that is there, current and passes its
    checks. A CSV that is not loaded is left out with its reason, said loudly at the head of the validation report:
    it never fails a build, and the science never depends on it.

Which part of the specification it carries out
    doc/Predictive_Randomness_R052_Model_And_Loader_Design_v0_8.md (RAT-193): section 7.1 (the steps), 7.2 (the
    checks), 7.3 (the validation report). doc/Predictive_Randomness_R052_Delivery_And_Working_Design_v0_8.md
    (RAT-193): section 4, command 1; section 7 (what a build checks of its own software).

Which of the project's own modules it uses
    infrastructure.shared.tree_lock         enter_tree, tree_lock
    infrastructure.shared.settings          the PC's name
    infrastructure.shared.installed_record  check: a QA's or a PROD's software against its record
    infrastructure.shared.command_times     the start, the end and the elapsed time of the build and its stages, and
                                            how far it has come
    research.code_identity                  the engine's and the reporting part's fingerprints
    research.science_identity, research.research_job, reporting.inventory, reporting.printouts
                                            where the identity, the job log and the report inventory lie
    db_software     the project's database software of the tree, and its fingerprint
    db_acceptance   whether a game's stored science may be loaded, and its roster
    db_fit          whether this software fits the tree's reporting part
    db_reference    the rows of the game itself; db_rows: the rows of its stored science
    db_report_state the state of the ranking reports by the tree's records, and the report's head
    db_report_files each ranking CSV read whole, its seven checks, and its rows
    db_dictionary, db_checks                the readers of the dictionary's source and of the check queries
    db_find, db_session, db_status      with --if-needed: a game's newest database, and how it stands against the tree
    db_writer       the new file, the rows, what the build made, the checks, the finish

What uses it
    DB/DB_BUILD.bat, and the tests.
"""
from __future__ import annotations

import hashlib
import os
import sqlite3
import sys
import textwrap
import time
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

# The folder this file lies in (DB/system), and the tree it lies in. A tree's two code folders, and no other
# project folder, go at the front of Python's import path, with this folder for the loader's own modules.
SYSTEM_FOLDER = Path(__file__).resolve().parent
TREE_ROOT = SYSTEM_FOLDER.parents[1]
IMPORT_FOLDERS = (TREE_ROOT / 'src', TREE_ROOT / 'src' / 'methods', TREE_ROOT, SYSTEM_FOLDER)
for _folder in reversed(IMPORT_FOLDERS):
    if str(_folder) not in sys.path:
        sys.path.insert(0, str(_folder))

from infrastructure.shared import command_times  # noqa: E402
from infrastructure.shared.settings import SettingsRefused, pc_name  # noqa: E402
from infrastructure.shared.tree_lock import LaunchRefused, enter_tree, tree_lock  # noqa: E402

# The games, in the order BOTH builds them, and the word for both.
GAMES = ('POWERBALL', 'OZLOTTO')
BOTH = 'BOTH'
# After the game: build only what no longer matches the tree.
IF_NEEDED = '--if-needed'
# The folder of a tree the databases are built in, and the purpose the tree's lock is taken for.
DB_FOLDER = 'DB'
LOCK_PURPOSE = 'database build'
# The loader's own version, kept in every database it builds (bld_loader_version).
LOADER_VERSION = '1'
# The names of the files a build reads beside itself, and of those it makes; <GAME> and <stamp> filled in.
DEFINITION_NAME, DICTIONARY_NAME, CHECK_NAME = 'definition_{game}.sql', 'dictionary_{game}.txt', 'check_{game}.sql'
WORKING_NAME = 'DB_{game}_BUILDING_{stamp}.sqlite'
DATABASE_NAME = 'DB_{game}_d{draw}_{stamp}.sqlite'
REPORT_ENDING = '.build_report.txt'
FAILED_NAME = 'DB_{game}_FAILED_{stamp}' + REPORT_ENDING
# How many stamps a build tries before it gives up finding names that are free (each a millisecond later).
STAMPS_TRIED = 5
# The width a report's lines are wrapped to, at whole words; a continuation is set in under its line.
REPORT_WIDTH = 118
# Where the box at the end of a run says the reasons are to be read, draw by draw.
NOTICE_WHERE = 'under RANKING REPORTS NOT LOADED in this build\'s report, above and in its file'
# Exit codes: every game asked for was built; refused before any game's work; a game was not built.
EXIT_BUILT, EXIT_REFUSED, EXIT_NOT_BUILT = 0, 2, 3
# The kinds of the files the build itself reads beyond those of db_rows (sfl_kind).
IDENTITY_FILE, JOB_LOG_FILE = 'SCIENCE_IDENTITY', 'JOB_LOG'
# The loader's own words for a report-only failure set aside (bld_report_only_failure): never the job's free text.
REPORT_ONLY_NOTE = ('The latest research job that covered this game recorded that the reports were not made. Set '
                    'aside: it is not a fault of the science.')
# The kinds of finding a failed build's report names beyond the five of a source file (db_rows).
NOT_ACCEPTED, NO_FIT, CHECK_FAILED, BUILD_ITSELF = ('the stored science is not accepted',
                                                    'the software does not fit this tree',
                                                    'a check on the finished database', 'the build itself')
# The stages of one game's build, as the screen and the report name them.
LOOK, LISTS, FIGURES, STATE, REPORTS, RECORD, CHECKS, FINISH = STAGES = (
    'the stored science looked at', 'the results, the forecasts and the scores',
    'the method figures and both OV-1 series', 'the state of the ranking reports', 'the ranking reports',
    'the field dictionary and the build\'s record', 'the checks on the complete database',
    'the file closed, checked again and named')
# About how long a build takes, said at its start: from the trial of 25 December 2026 (decision log, entry 1453).
HOW_LONG = ('In December 2026, on the PC 3900X with 106 variants, POWERBALL took about 5 minutes and OZLOTTO about 2; '
            'both grow with the draws and the variants, and another PC may take longer.')
# The five conditions of acceptance, as the validation report names them (coverage v0.5, section 6).
CONDITIONS = ('the accepted results agree with the last line of their ledger, and every draw is valid',
              'the science identity agrees with the files and the software and records no block, and the roster is '
              'sound',
              'the latest research job that covered this game finished it clearly at the accepted last draw',
              'that job records no failure that bears on this game',
              'the checks during and after loading')


@dataclass
class Outcome:
    """What became of one game's build.

    game_id: the game.  built: True if a database was made.  stamp: the attempt's stamp.  database: the new
    file, or None.  report: the report written (the validation report, or the report of the failure), or None if
    it could not be written.  lines: the report's lines, as printed.  notice: what the box at the end of the run
    says of ranking reports that are not in the database (db_report_state.notice_lines); empty where none is
    missing, and for a build that failed.
    """
    game_id: str
    built: bool
    stamp: str
    database: Path | None = None
    report: Path | None = None
    lines: list = field(default_factory=list)
    notice: list = field(default_factory=list)


class Failed(Exception):
    """A game's build has failed. findings: [(kind, words), ...], each thing found."""

    def __init__(self, findings: list) -> None:
        self.findings = findings
        super().__init__('; '.join(words for _, words in findings))


def games_asked(arguments: list) -> tuple:
    """The games the words name: ['POWERBALL'], ['OZLOTTO'] or ['BOTH'], in any case. Refuses (ValueError) no
    word, more than one, or another."""
    words = [word.upper() for word in arguments]
    if len(words) == 1 and words[0] in GAMES + (BOTH,):
        return GAMES if words[0] == BOTH else (words[0],)
    raise ValueError(f'say which game to build: DB_BUILD.bat POWERBALL, DB_BUILD.bat OZLOTTO or DB_BUILD.bat BOTH '
                     f'(it was given: {" ".join(arguments) or "nothing"}).')


def newest_that_matches(settings, game_id: str) -> str | None:
    """The name of a game's newest database if it matches the tree now in all five comparisons; None if any differs or
    cannot be made, or there is no database that can be read."""
    import db_find
    import db_session
    import db_status
    try:
        found = db_find.find(game_id, settings.tree_root / DB_FOLDER)
        database = db_session.open_file(found.path, readonly=True, isolation_level=None)
        try:
            facts = db_find.build_facts(database, found)
        finally:
            database.close()
        compared = db_status.compare(settings, facts)
    except (db_find.DatabaseRefused, sqlite3.Error, OSError, KeyError):
        return None
    return found.path.name if all(word == db_status.MATCHES for _, word, _ in compared) else None


def stamp_now() -> str:
    """The PC's local time to the millisecond as a build's stamp, for example '20261223_025612347'. An identifier
    only: nothing is ordered by it."""
    now = datetime.now()
    return f'{now:%Y%m%d_%H%M%S}{now.microsecond // 1000:03d}'


def free_names(db_folder: Path, game_id: str, draw: int) -> tuple:
    """A stamp whose three names are all free in the DB folder, with them: (stamp, working, database, report).

    Refuses (Failed) if no free stamp is found in STAMPS_TRIED tries, a millisecond apart: nothing is replaced.
    """
    import db_writer
    for _ in range(STAMPS_TRIED):
        stamp = stamp_now()
        working = db_folder / WORKING_NAME.format(game=game_id, stamp=stamp)
        database = db_folder / DATABASE_NAME.format(game=game_id, draw=draw, stamp=stamp)
        report = database.with_name(database.name[:-len('.sqlite')] + REPORT_ENDING)
        if db_writer.is_free(working) and db_writer.is_free(database) and not os.path.lexists(report):
            return stamp, working, database, report
        time.sleep(0.002)
    raise Failed([(BUILD_ITSELF, f'{db_folder}: no free name was found for a new database of {game_id}; files of '
                                 f'the build\'s own names are already there. Nothing was replaced. Run the build '
                                 f'again.')])


def text_beside(name: str, game_id: str) -> str:
    """The text of one of the files a build reads beside itself, for example definition_POWERBALL.sql. Refuses
    (Failed) a file that is missing or cannot be read as UTF-8."""
    path = SYSTEM_FOLDER / name.format(game=game_id)
    try:
        return path.read_bytes().decode('utf-8')
    except (OSError, UnicodeDecodeError) as fault:
        raise Failed([(BUILD_ITSELF, f'{path}: the file cannot be read ({type(fault).__name__}: {fault}). The '
                                     f'database software is not whole: install a release that carries DB again '
                                     f'(in DEV: take it from Git).')]) from None


def build_row(settings, game_id: str, acceptance, software, stamp: str, version: int, reports) -> tuple:
    """The one row of the build table, and the rows of the two files the build itself read for it.

    settings: the tree's.  acceptance: the game's, accepted.  software: db_software.Software.  stamp: the build's.
    version: the definition's version, as the new database carries it.  reports: db_report_state.ReportState.
    Returns (row, source_file rows), each {field: value}.
    """
    from infrastructure.shared import installed_record
    from research import code_identity, research_job, science_identity
    tree_root, results = settings.tree_root, acceptance.records.results
    identity_path = science_identity.identity_path(tree_root, game_id)
    identity_bytes = identity_path.read_bytes()
    log_path = tree_root / research_job.JOB_LOG
    log_bytes = log_path.read_bytes()
    ending = next(str(text) for text in acceptance.job_entry['endings'] if str(text).startswith(f'{game_id}: '))
    release = (None if settings.role == 'DEV'
               else installed_record.read_record(tree_root).get('release', {}).get('name'))
    row = {'bld_id': 1, 'bld_gam_id': game_id, 'bld_tree_role': settings.role, 'bld_tree_root': str(tree_root),
           'bld_pc': pc_name(), 'bld_last_drw_number': results.last_draw, 'bld_rsv_version': results.version,
           'bld_results_sha256': results.sha256,
           'bld_science_identity_sha256': hashlib.sha256(identity_bytes).hexdigest(),
           'bld_report_inventory_state': reports.inventory_state,
           'bld_report_inventory_sha256': reports.inventory_sha256,
           'bld_engine_fingerprint': code_identity.infrastructure_fingerprint(tree_root),
           'bld_reporting_fingerprint': code_identity.reporting_fingerprint(tree_root),
           'bld_definition_version': version, 'bld_loader_version': LOADER_VERSION, 'bld_stamp': stamp,
           'bld_sqlite_version': sqlite3.sqlite_version, 'bld_database_fingerprint': software.fingerprint,
           'bld_database_release': software.release, 'bld_tree_release': release, 'bld_job_ending': ending,
           'bld_report_only_failure': (REPORT_ONLY_NOTE if any(text.startswith('Set aside') for text
                                                               in acceptance.shown) else None)}
    files = [{'sfl_path': path.relative_to(tree_root).as_posix(), 'sfl_kind': kind, 'sfl_size': len(data),
              'sfl_sha256': hashlib.sha256(data).hexdigest(), 'sfl_var_identity': None, 'sfl_drw_number': None}
             for path, kind, data in ((identity_path, IDENTITY_FILE, identity_bytes),
                                      (log_path, JOB_LOG_FILE, log_bytes))]
    return row, files


def settings_words(settings: dict) -> str:
    """A connection's settings in one line, for example 'foreign_keys 1, recursive_triggers 1, journal_mode off,
    synchronous 0'."""
    return ', '.join(f'{name} {value}' for name, value in settings.items())


def report_head(settings, game_id: str, built: bool, stamp: str) -> list:
    """The first lines of either report: what this is, the tree, the PC and the game."""
    return [f'DB_BUILD - {game_id} - {"A NEW DATABASE WAS BUILT" if built else "NO DATABASE WAS BUILT"}',
            f'The build\'s stamp: {stamp}. The tree: {settings.role}, {settings.tree_root}, on the PC {pc_name()}.']


def validation_lines(settings, game_id: str, acceptance, facts: dict) -> list:
    """The validation report of a build that made a database (the design's 7.3), as lines.

    facts: what the build found on its way: 'stamp', 'database' (the new file), 'row' (the build row), 'counts'
    ({table: rows}), 'checks' (how many check queries passed), 'loading' and 'reopened' (the settings in force),
    'software' (db_software.Software), 'unknown_e' (the included variants whose E is not known), 'not_due' ({variant:
    the first draw it is due a forecast for}, of those that have none due yet), 'times' (the lines of the times).
    """
    row, roster = facts['row'], acceptance.roster
    lines = report_head(settings, game_id, True, facts['stamp'])
    lines += [f'The game: {game_id}, through draw {row["bld_last_drw_number"]}, the last accepted draw (results '
              f'version {row["bld_rsv_version"]}).',
              f'The database: {facts["database"].name}, {facts["database"].stat().st_size:,} bytes, in '
              f'{facts["database"].parent}.',
              f'Definition version {row["bld_definition_version"]}; loader version {LOADER_VERSION}; SQLite '
              f'{sqlite3.sqlite_version}.', '']
    lines += facts['times'] + ['']
    lines += facts['reports_head'] + ['', 'THE FIVE CONDITIONS OF ACCEPTANCE']
    notes = {3: f' The job log says: {row["bld_job_ending"]}',
             5: f' ({facts["checks"]} check queries, and SQLite\'s own two, on the complete database. On the '
                f'closed file, opened again: SQLite\'s own two once more, and the file\'s mark, version and build '
                f'row.)'}
    lines += [f'  {number}. {words}: passed.{notes.get(number, "")}' for number, words in enumerate(CONDITIONS, 1)]
    lines += ['', f'INCLUDED: {len(roster.included)} variants (each has its software in this tree, supports this '
                  f'game and has no valid retirement file)']
    lines += [f'  {variant.identity}' + (
        f': no forecast yet; its first is due for draw {facts["not_due"][variant.identity]}, when it has enough '
        f'earlier draws' if variant.identity in facts['not_due'] else '') for variant in roster.included]
    lines += ['', f'LEFT OUT, AND WHY: {len(roster.omitted)} (named in this report only, never in the database)']
    lines += [f'  {identity}: {why}' for identity, why in roster.omitted] or ['  none']
    lines += ['', 'SET ASIDE OR ONLY SHOWN'] + ([f'  {text}' for text in acceptance.shown] or ['  nothing'])
    lines += ['', 'WHERE E (THE DRAW A VARIANT WAS ESTABLISHED IN THIS TREE) IS NOT KNOWN']
    lines += [f'  {identity}' for identity in facts['unknown_e']] or ['  nowhere: it is known for every variant']
    software = facts['software']
    lines += ['', 'THE DATABASE SOFTWARE THAT BUILT IT',
              f'  fingerprint {software.fingerprint} over {len(software.files)} files; '
              + (f'installed from the release {software.release}, and checked against its record.'
                 if software.release else 'DEV\'s working files as they stand, approved or not.'),
              '  It fits this tree\'s reporting part: the reports\' columns are the definition\'s, and each '
              'reviewed function tried gave its known answer.',
              '', 'THE SETTINGS IN FORCE',
              f'  while loading: {settings_words(facts["loading"])}; double-quoted strings refused.',
              f'  the closed file, opened again read-only: {settings_words(facts["reopened"])}. (Foreign keys '
              f'and recursive triggers are settings of a connection, never of a file: the supplied tools and the '
              f'shell\'s start-up file switch them on at every opening.)',
              '', 'THE ROWS OF EACH TABLE']
    width = max(len(name) for name in facts['counts'])
    lines += [f'  {name:<{width}}  {count:>12,}' for name, count in facts['counts'].items()]
    lines += ['', 'Your research in an earlier database is still there, in that file. To carry it over: '
                  'DB_SAVE.bat <the old database> MINE my_work.sql, then DB_QUERY.bat <this one> my_work.sql.']
    return wrapped(lines)


def failure_lines(settings, game_id: str, stamp: str, findings: list, times: list) -> list:
    """The report of a build that failed, as lines: each finding with its kind, what is so in every case, and the
    times (times: their lines)."""
    lines = report_head(settings, game_id, False, stamp)
    lines += ['', f'WHAT WAS FOUND: {len(findings)}']
    for number, (kind, words) in enumerate(findings, 1):
        lines += [f'  {number}. {kind}:', f'     {words}']
    lines += ['', 'No database was made, and nothing was repaired or changed: every earlier database is exactly as '
                  'it was. Put right what is named above, then run DB_BUILD.bat again.', '', *times]
    return wrapped(lines)


def wrapped(lines: list) -> list:
    """A report's lines, each longer than REPORT_WIDTH broken at whole words, its continuations set in four
    spaces beyond the line's own indent. A word longer than the width (a path) is left whole."""
    found = []
    for line in lines:
        indent = ' ' * (len(line) - len(line.lstrip(' ')) + 4)
        found += textwrap.wrap(line, REPORT_WIDTH, subsequent_indent=indent, break_long_words=False,
                               break_on_hyphens=False) or ['']
    return found


def boxed(lines: list) -> list:
    """Lines set in a box of asterisks so that they stand out on the screen, for example
        ******************
        *                *
        *  what is said  *
        *                *
        ******************
    Each line is first broken at whole words so that the box is no wider than REPORT_WIDTH (a word longer than
    that, a path, is left whole and the box is as wide as it needs)."""
    inside = []
    for line in lines:
        indent = ' ' * (len(line) - len(line.lstrip(' ')) + 4)
        inside += textwrap.wrap(line, REPORT_WIDTH - 6, subsequent_indent=indent, break_long_words=False,
                                break_on_hyphens=False) or ['']
    width = max(len(line) for line in inside)
    edge = '*' * (width + 6)
    return [edge] + [f'*  {line:<{width}}  *' for line in ['', *inside, '']] + [edge]


def write_report(path: Path, lines: list) -> Path | None:
    """Write a report as a new text file (CRLF, UTF-8); an existing name is an error. Returns the path, or None
    if it could not be written, which is said and fails nothing further."""
    from research.windows_text import text_bytes
    try:
        with open(path, 'xb') as file:
            file.write(text_bytes('\n'.join(lines) + '\n'))
        return path
    except OSError as fault:
        print(f'WARNING: the report could not be written to {path} ({type(fault).__name__}: {fault}); it is above.')
        return None


def load_reports(database, game_id: str, acceptance, reports, tally, stages) -> dict:
    """Read every ranking CSV that is present and current, whole, and load the rows of each that passes its checks.

    reports: db_report_state.ReportState.  tally: db_report_files.Tally, fed with the science as it was loaded.
    stages: command_times.Stages, told how far this has come.
    Returns {(draw, kind): (valid, the role the file says, the FileFault or None)} for the files examined. A file
    that fails is left out with its reason, and only that file; the build goes on. (Rows that SQLite refuses from a
    file that passed mean that the rule and the definition disagree: that is no fault of the file, and fails the
    build.)
    """
    import db_report_files
    import db_writer
    included = {variant.identity for variant in acceptance.roster.included}
    omitted = {identity for identity, _ in acceptance.roster.omitted}
    due = [(state.variant.identity, state.first_target) for state in acceptance.records.workable]
    examined = {}
    draws = sorted({item.draw for item in reports.coverage.values() if item.reason is None})
    for done, draw in enumerate(draws):
        stages.far(f'{done} of {len(draws)} draws')
        counted = tally.through(draw)
        population = [identity for identity, first in due if first <= draw]
        for kind in db_report_files.fields.KINDS:
            item = reports.coverage[draw, kind]
            if item.reason is not None:
                continue
            try:
                rows, role = db_report_files.examine(reports.folder / item.name, kind, game_id, draw, population,
                                                     counted, included, omitted)
            except db_report_files.FileFault as fault:
                examined[draw, kind] = (False, None, fault)
                continue
            for table, found in rows.items():
                db_writer.insert_rows(database, table, found)
            examined[draw, kind] = (True, role, None)
    return examined


def load(database, settings, game_id: str, acceptance, software, stamp: str, texts: dict, stages) -> dict:
    """Steps 4, 6 and 7 of the loader on a new database: the fit, the rows, what the build made, the checks.

    database: the new database's connection.  texts: {'dictionary': ..., 'check': ...}, the two files' text.
    stages: command_times.Stages, moved on here.
    Returns the facts the report needs ('row', 'counts', 'checks', 'loading', 'unknown_e', 'not_due'). Refuses
    (Failed).
    """
    import db_checks
    import db_dictionary
    import db_fit
    import db_reference
    import db_report_files
    import db_report_state
    import db_rows
    import db_writer
    found = db_fit.faults(database, game_id)
    if found:
        raise Failed([(NO_FIT, words) for words in found])
    try:
        dictionary = db_dictionary.read_dictionary(texts['dictionary'])
        checks = db_checks.read_checks(texts['check'])
    except (db_dictionary.DictionaryRefused, db_checks.ChecksRefused) as fault:
        raise Failed([(BUILD_ITSELF, f'{fault} The database software is at fault: install a release that carries DB '
                                     f'again (in DEV: correct the file).')]) from None
    loading, unknown_e, not_due = db_writer.settings_of(database), [], {}
    done, included = 0, len(acceptance.roster.included)
    version = database.execute('PRAGMA user_version').fetchone()[0]
    try:
        reference = db_reference.reference_rows(game_id)
        tally = db_report_files.Tally(len(reference['division']))
        for table, rows in reference.items():
            db_writer.insert_rows(database, table, rows)
        for part in db_rows.science_parts(settings.tree_root, acceptance):
            tally.add_part(part)
            for row in part.get('variant', ()):
                done += 1
                if row.get('var_established_drw_number') is None:
                    unknown_e.append(row['var_identity'])
                if row['var_last_target_drw_number'] is None:
                    not_due[row['var_identity']] = row['var_first_target_drw_number']
            for table, rows in part.items():
                db_writer.insert_rows(database, table, rows)
            if done < included:
                stages.far(f'{done} of {included} variants')
            else:
                stages.begin(FIGURES)       # the variants' lists are in; what the loader hands over next is these
        results = acceptance.records.results
        stages.begin(STATE)
        draws = range(results.first_draw, results.last_draw + 2)
        reports = db_report_state.look(settings.tree_root, acceptance, draws)
        for table, rows in db_report_state.state_rows(reports, draws).items():
            db_writer.insert_rows(database, table, rows)
        stages.begin(REPORTS)
        examined = load_reports(database, game_id, acceptance, reports, tally, stages)
        stages.begin(RECORD)
        db_writer.insert_rows(database, 'report_coverage', db_report_state.coverage_rows(reports, examined))
        row, files = build_row(settings, game_id, acceptance, software, stamp, version, reports)
        db_writer.insert_rows(database, 'source_file', files)
        db_writer.describe(database, dictionary, db_report_state.guide_words(reports))
        db_writer.insert_rows(database, 'build', [row])
    except db_rows.LoadRefused as refusal:
        raise Failed([(refusal.kind, str(refusal))]) from None
    except db_writer.BuildFailed as failure:
        raise Failed([(db_rows.NOT_VALID, words) for words in failure.findings]) from None
    stages.begin(CHECKS)
    try:
        db_writer.gather_statistics(database)
    except db_writer.BuildFailed as failure:
        raise Failed([(BUILD_ITSELF, words) for words in failure.findings]) from None
    found = db_writer.check_findings(database, checks, stages.far)
    if found:
        raise Failed([(CHECK_FAILED, words) for words in found])
    return {'row': row, 'counts': db_writer.row_counts(database), 'checks': len(checks), 'loading': loading,
            'unknown_e': unknown_e, 'not_due': not_due, 'version': version,
            'reports_head': db_report_state.head_lines(reports),
            'notice': db_report_state.notice_lines(game_id, settings.tree_root, *db_report_state.lacking(reports),
                                                   where=NOTICE_WHERE)}


def build_game(settings, game_id: str, software) -> Outcome:
    """Build one game's database in a tree, under the tree's lock already held.

    settings: the tree's settings.  game_id: the game.  software: the project's database software of the tree.
    Returns the Outcome; the report's lines are printed here. Nothing is raised for a build that fails: its
    working file is removed and its own report is written. Only this attempt's own working file is ever removed.
    """
    import db_acceptance
    import db_writer
    stages, db_folder = command_times.Stages(game_id, STAGES), settings.tree_root / DB_FOLDER
    stamp, working, database, outcome = stamp_now(), None, None, None
    stages.begin(LOOK)
    try:
        acceptance = db_acceptance.accept(settings.tree_root, game_id, settings.role)
        if not acceptance.accepted:
            raise Failed([(NOT_ACCEPTED, words) for words in acceptance.refusals])
        texts = {name: text_beside(pattern, game_id) for name, pattern in
                 (('definition', DEFINITION_NAME), ('dictionary', DICTIONARY_NAME), ('check', CHECK_NAME))}
        stamp, wanted, final, report_path = free_names(db_folder, game_id, acceptance.records.results.last_draw)
        print(f'{game_id}: accepted through draw {acceptance.records.results.last_draw}, with '
              f'{len(acceptance.roster.included)} variants. Building {final.name}.', flush=True)
        stages.begin(LISTS)
        try:
            try:
                db_writer.claim(wanted)
            except OSError as fault:            # the file could not be made: what lies at that name is not ours
                raise Failed([(BUILD_ITSELF, f'{wanted}: the new file could not be made ({type(fault).__name__}: '
                                             f'{fault}). Nothing there was touched. See that the folder can be '
                                             f'written to, and run the build again.')]) from None
            working = wanted                    # claimed: this attempt's own, and only now its own to clean up
            database = db_writer.open_claimed(working, texts['definition'])
            facts = load(database, settings, game_id, acceptance, software, stamp, texts, stages)
            stages.begin(FINISH)
            reopened = db_writer.finish(database, working, final, facts['version'], stamp)
        except db_writer.BuildFailed as failure:
            raise Failed([(BUILD_ITSELF, words) for words in failure.findings]) from None
        stages.end()
        facts.update(stamp=stamp, database=final, reopened=reopened, software=software, times=stages.table())
        try:
            lines = validation_lines(settings, game_id, acceptance, facts)
        except Exception as fault:          # the database is built, checked and named: only its report is not
            lines = report_head(settings, game_id, True, stamp) + [
                f'The database was built, checked and named: {final.name}. Its validation report could not be '
                f'made, which is a fault to report: {type(fault).__name__}: {fault}']
        outcome = Outcome(game_id, True, stamp, final, None, lines, facts['notice'])
        outcome.report = write_report(report_path, lines)
    except Failed as failure:
        outcome = failed_outcome(settings, game_id, stamp, failure.findings, stages)
    except Exception as fault:              # anything unforeseen is a failed build too, said as what it is
        outcome = failed_outcome(settings, game_id, stamp, [(BUILD_ITSELF, f'an unforeseen fault, to be reported: '
                                                                           f'{type(fault).__name__}: {fault}')], stages)
    finally:
        if database is not None:
            database.close()
        if working is not None and os.path.lexists(working):
            os.unlink(working)
    print()
    for line in outcome.lines:
        print(line)
    print()
    return outcome


def failed_outcome(settings, game_id: str, stamp: str, findings: list, stages) -> Outcome:
    """The Outcome of a build that failed, its report written beside the databases (a new file each time).
    stages: the build's command_times.Stages; the stage it failed in is ended here."""
    stages.end()
    lines = failure_lines(settings, game_id, stamp, findings, stages.table())
    path = settings.tree_root / DB_FOLDER / FAILED_NAME.format(game=game_id, stamp=stamp)
    return Outcome(game_id, False, stamp, None, write_report(path, lines), lines)


def start_refusal(settings) -> str | None:
    """What refuses a build under the lock, before any game's work: in a QA or a PROD, software that differs from
    its installed record; a master file of game definitions that is missing or faulty. None if nothing does."""
    try:
        if settings.role != 'DEV':
            from infrastructure.shared.installed_record import check
            check(settings.tree_root)
        import importlib
        importlib.import_module('_common.game_profiles')    # loaded here, so that its refusal is said plainly
    except Exception as fault:
        if type(fault).__name__ == 'SoftwareDiffers':
            return f'STOP: {fault}'
        if type(fault).__name__ == 'DefinitionsRefused':
            return f'REFUSED: {fault}'
        return f'REFUSED: the software of this tree could not be checked: {type(fault).__name__}: {fault}'
    return None


def main(arguments: list, tree_folder: Path = TREE_ROOT) -> int:
    """Build the databases asked for. arguments: the words after the launcher, for example ['POWERBALL'], ['BOTH'] or
    ['BOTH', '--if-needed'].  tree_folder: the tree (the tests give an invented one).
    Returns the exit code: 0 every game asked for was built, or needed no new one; 2 refused before any game's work
    (the word, the settings, the Python running, the lock, the installed software or the database software: said on
    the screen only, and nothing written but the lock while it was held); 3 a game was not built (its own report says
    why; with BOTH, a game that was built keeps its new database).
    """
    clock = command_times.Clock()
    try:
        games = games_asked([word for word in arguments if word.lower() != IF_NEEDED])
        settings = enter_tree(Path(tree_folder))
    except (ValueError, SettingsRefused, LaunchRefused) as refusal:
        print(f'REFUSED: {refusal}')
        return EXIT_REFUSED
    if os.path.normcase(os.path.realpath(sys.prefix)) != os.path.normcase(os.path.realpath(settings.venv_dir)):
        print(f'REFUSED: the Python running is {sys.prefix}, but this tree\'s own environment is '
              f'{settings.venv_dir}. Start the build with DB_BUILD.bat in the tree\'s own DB folder.')
        return EXIT_REFUSED
    if settings.other_pc():
        print(f'WARNING: {settings.other_pc()}')
    db_folder = settings.tree_root / DB_FOLDER
    if IF_NEEDED in map(str.lower, arguments):
        matching = {game: newest_that_matches(settings, game) for game in games}
        for game, name in matching.items():
            if name:
                print(f'{game}: no new database is needed: {name} matches this tree in all five comparisons.')
        games = tuple(game for game in games if not matching[game])
        if not games:
            print('DB_BUILD - END - nothing has changed since the last build, so nothing was built.')
            return EXIT_BUILT
    print(f'DB_BUILD - START - in the {settings.role} tree {settings.tree_root}: a new database of '
          f'{" and of ".join(games)}, each a new file in {db_folder}. No earlier database is touched. '
          f'{HOW_LONG}')
    print(f'Started {clock.started}.', flush=True)
    when = datetime.now().astimezone().strftime('%Y-%m-%d %H:%M')
    try:
        with tree_lock(settings.tree_root, LOCK_PURPOSE, when):
            refusal = start_refusal(settings)
            if refusal is None:
                import db_software
                try:
                    software = db_software.of_tree(settings.tree_root, settings.role, TREE_ROOT)
                except db_software.SoftwareRefused as refused:
                    refusal = f'REFUSED: {refused}'
            if refusal is not None:
                print(refusal)
                return EXIT_REFUSED
            outcomes = [build_game(settings, game_id, software) for game_id in games]
    except LaunchRefused as refusal:
        print(f'REFUSED: {refusal}')
        return EXIT_REFUSED
    except KeyboardInterrupt:
        print('DB_BUILD - STOPPED by Ctrl+C. The database being built was not made, and its working file was '
              'removed; a database already named in this run is whole and stays. The tree\'s lock is released.')
        print(clock.words())
        return EXIT_NOT_BUILT
    for outcome in outcomes:
        print(f'{outcome.game_id}: ' + (f'built: {outcome.database.name}' if outcome.built else 'NOT BUILT')
              + (f'; its report: {outcome.report.name}' if outcome.report else '; its report is above'))
    for outcome in outcomes:
        if outcome.notice:                      # loudly, at the end, where it is seen: reports that are not in it
            print()
            for line in boxed(outcome.notice):
                print(line)
            print()
    print(clock.words())
    done = all(outcome.built for outcome in outcomes)
    print('DB_BUILD - END - ' + ('every database asked for was built.' if done else
                                 'a database was NOT built; its report says what was found and what to do.'))
    return EXIT_BUILT if done else EXIT_NOT_BUILT


if __name__ == '__main__':
    from research.windows_text import set_up_standard_streams
    set_up_standard_streams()               # UTF-8 and CRLF, as every entry point of a tree
    sys.exit(main(sys.argv[1:]))
