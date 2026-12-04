"""The ranking reports of one draw, made as the bytes of each file, in a worker process or in the job.

What this file is for
    A run that makes the ranking reports of many draws (Run_Reports.bat ALL, say) spends most of its time making
    each draw's table and the content of each format. Every draw is independent, so each is one task for the
    job's workers (the multiprocessing design, RAT-140, Part D): the worker makes the draw's table and the bytes
    of each format asked for and returns them, or the failure, described; it writes nothing. The job checks every
    reply (report_job.check_draw_reply) and writes the files itself with its ReportWriter, in today's order.

    The worker's inputs (5.2): once a game, each worker reads the game's stored science itself, with the same
    reading and checks Run_Reports.bat uses (report_inputs.load_game), and builds the methods' history once. It
    then proves it holds what the job holds: the job shares the science identity it holds (which names the
    digest of every method's lists, the results and both series) with the tree's role, and the worker's own
    reading must give exactly that identity, or the task refuses and the job stops (PoolFatal). For each draw
    the job sends the draw, its track rows, the answers its requests need, the formats asked for and the sorts.
    At one worker nothing is read again: the job's own records and history are used, by the same function.

Which part of the design it carries out
    doc/Predictive_Randomness_Multiprocessing_Design_v0_3.md (RAT-140) sections 5.1 to 5.5 (slice S5).

Which of the project's own modules it uses
    reporting.fair_laws        the game's laws
    reporting.hit_rates        MR16's hit-rate CSV
    reporting.inventory        TEXT, TABLES, WORKBOOKS: the kinds of ranking file
    reporting.method_reports   the methods' CSV and text reports
    reporting.method_table     MethodHistory, the method table of a draw
    reporting.printouts        report_bytes: a report's text as the bytes of its file
    reporting.ranking_reports  the draw's table, its text and CSV reports, the file names
    reporting.report_inputs    load_game: a game's stored science, read and checked
    reporting.report_settings  SETTINGS_NAME, for a failure's words
    reporting.workbook         the workbook's bytes
    research.science_identity  the stored identity of a game's science
    research.work_pool         shared: what the job shared with this process

What uses it
    reporting/report_job.py (make_rankings) and the tests.
"""
from __future__ import annotations

import time
from functools import partial
from pathlib import Path

from reporting import fair_laws, hit_rates, method_reports, method_table, printouts, ranking_reports, workbook
from reporting.inventory import TABLES, TEXT, WORKBOOKS
from reporting.report_settings import SETTINGS_NAME

# The function a worker runs for one draw. Only the tests change it, to plant a fault.
DRAW_TASK = ('reporting.report_draws', 'draw_task')
# The inputs this process holds: {share token: (records, history)}; one game's at a time.
_INPUTS: dict = {}


class ReportInputsRefused(ValueError):
    """What a worker read is not what the job holds (the stored science identity differs, or the tree's science
    cannot be read). The task raises it, and the job stops: a failure of the workers (6.2)."""


def share_token(game_id: str, word: str) -> str:
    """The name under which a run shares a game's report inputs with its workers, for example
    'reports POWERBALL share 5e0a17c2'; word is made for this one share."""
    return f'reports {game_id} share {word}'


def hold(token: str, records, history) -> None:
    """At one worker: let the tasks of this share use the job's own records and history (nothing is read
    again)."""
    _INPUTS.clear()
    _INPUTS[token] = (records, history)


def forget(token: str) -> None:
    """Forget the inputs held under a token in this process (the job's own, at one worker)."""
    _INPUTS.pop(token, None)


def inputs_of(token: str) -> tuple:
    """(records, history) for a share: those held, or, the first time in a worker, read from the tree and proved.

    What was shared under the token: {'tree_root': ..., 'game_id': ..., 'role': ..., 'identity': the stored
    science identity the job holds}. Refuses (ReportInputsRefused) if the reading is refused or its identity is
    not the job's. Holds only this game's inputs afterwards."""
    if token in _INPUTS:
        return _INPUTS[token]
    from reporting.report_inputs import InputsRefused, load_game
    from research import science_identity
    from research.work_pool import shared
    given = shared(token)
    tree_root, game_id = Path(given['tree_root']), given['game_id']
    try:
        records, _ = load_game(tree_root, game_id)
    except InputsRefused as refusal:
        raise ReportInputsRefused(f'a worker could not read the reports\' inputs: {refusal}') from None
    if science_identity.read_identity(tree_root, game_id) != given['identity']:
        raise ReportInputsRefused(f'{game_id}: the stored science a worker read is not the science the job holds')
    records.role = given['role']
    history = method_table.MethodHistory(records)
    _INPUTS.clear()
    _INPUTS[token] = (records, history)
    return records, history


def kind_names(game_id: str, draw: int, kind: str, text_sorts, method_sorts) -> list:
    """The names of a draw's files of one kind, in the order they are made and written."""
    if kind == TEXT:
        return [ranking_reports.text_name(game_id, draw, sort) for sort in list(text_sorts) + list(method_sorts)]
    if kind == TABLES:
        return [ranking_reports.csv_name(game_id, draw), hit_rates.file_name(game_id, draw),
                method_reports.file_name(game_id, draw)]
    return [ranking_reports.workbook_name(game_id, draw)]


def workbook_data(game_id: str, draw: int, table, methods) -> tuple:
    """(the workbook's bytes, None), or (None, why it cannot be made, in plain words, as the run says it)."""
    try:
        return workbook.workbook_bytes(table, methods), None
    except ImportError as fault:
        return None, (f'{game_id} draw {draw}, workbook: the package XlsxWriter is not in this tree\'s Python '
                      f'({fault}). Run install_upgrade_dependencies_into_venv.bat in this tree, or switch workbook '
                      f'off in {SETTINGS_NAME}')
    except Exception as fault:
        return None, f'{game_id} draw {draw}, workbook: {type(fault).__name__}: {fault}'


def make_draw(records, history, draw: int, rows: list, answers: dict, kinds, text_sorts, method_sorts) -> dict:
    """Make one draw's ranking files as bytes; write nothing.

    rows: the draw's track rows.  answers: the laws' answers its requests need.  kinds: the kinds to make, for
    example ['tables', 'text'].  text_sorts, method_sorts: the sorts with a text report.
    Returns {'draw': 1160, 'seconds': 2.1, 'rows_seconds': 0.4, 'failure': None, 'kinds': {kind: {'files':
    [(name, bytes), ...], 'failed_name': None, 'failure': None, 'seconds': 0.8}}}. If the draw's table cannot be
    made, 'failure' says so as the run says it and 'kinds' is {}. A kind that fails holds the files made before
    the failure, the name being made when it failed (none for the workbook) and its failure, as the run says it.
    seconds: the times here (perf_counter); never part of a report.
    """
    started = time.perf_counter()
    game_id = records.game_id
    laws = fair_laws.laws_of_game(game_id)
    try:
        made = ranking_reports.make_table(laws, records, draw, rows, answers)
        methods = method_table.make_table(history, made, answers)
    except Exception as fault:              # one draw's fault must not keep the others from their reports
        return {'draw': draw, 'seconds': time.perf_counter() - started, 'rows_seconds': 0.0,
                'failure': f'{game_id} draw {draw}, every format: {type(fault).__name__}: {fault}', 'kinds': {}}
    rows_seconds = time.perf_counter() - started
    done = {}
    for kind in sorted(kinds):
        begun = time.perf_counter()
        files, failed_name, failure = [], None, None
        if kind == WORKBOOKS:
            data, failure = workbook_data(game_id, draw, made, methods)
            if data is not None:
                files.append((ranking_reports.workbook_name(game_id, draw), data))
        else:
            names = kind_names(game_id, draw, kind, text_sorts, method_sorts)
            if kind == TEXT:
                calls = ([partial(ranking_reports.text_report, made, sort, text_sorts) for sort in text_sorts]
                         + [partial(method_reports.text_report, methods, sort, method_sorts) for sort in method_sorts])
            else:
                calls = [partial(ranking_reports.csv_report, made), partial(hit_rates.csv_report, made),
                         partial(method_reports.csv_report, methods)]
            for name, content in zip(names, calls):
                try:
                    files.append((name, printouts.report_bytes(content())))
                except Exception as fault:  # the output is left absent and named; the draw stays pending
                    words = 'text' if kind == TEXT else 'CSV'
                    failed_name, failure = name, f'{game_id} draw {draw}, {words}: {type(fault).__name__}: {fault}'
                    break
        done[kind] = {'files': files, 'failed_name': failed_name, 'failure': failure,
                      'seconds': time.perf_counter() - begun}
    return {'draw': draw, 'seconds': time.perf_counter() - started, 'rows_seconds': rows_seconds, 'failure': None,
            'kinds': done}


def draw_task(token: str, draw: int, rows: list, answers: dict, kinds, text_sorts, method_sorts) -> dict:
    """The task of one draw, in a worker (or in the job at one worker): the inputs of the share, then make_draw.
    Raises ReportInputsRefused (the job stops) if the inputs cannot be read or are not the job's."""
    records, history = inputs_of(token)
    return make_draw(records, history, draw, rows, answers, kinds, text_sorts, method_sorts)
