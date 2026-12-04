"""The forecast of one variant for one target draw: the content of its TARGET line.

What this file is for
    For one variant and one target T it builds the permitted view (the draws before T), gives the method that
    view and a frozen task, reads the forecast out of the method's scores, lets the method check the result by
    its own second calculation, and returns the content of the list line: a FORECAST (scores, ranking, TOP and
    WORST for every barrel) or a NO_FORECAST with one typed reason. It writes nothing and reads nothing but the
    results bytes it is handed. Nothing in the content depends on any draw at or after T, or on the results
    file as a whole.

Which part of the specification it carries out
    doc/Predictive_Randomness_System_Specification_v0_6.md sections 5.3 (FORECAST, NO_FORECAST and what is never
    recorded), 5.4 (the content and its digest) and 6 (earlier draws only).

Which of the project's own modules it uses
    research.reader             permitted_view: the draws before the target
    research.readout            read_out, method_facing_record: ranking, ties, TOP, WORST
    research.method_api         MethodFailed: the method's own declared failure
    research.variant_folders    Variant: the variant's identity, declaration and fingerprint; load_method and
                                read_variant, for forecast_task
    research.work_pool          shared: the game's results as the job shared them with its workers
    _common.contract_task       MethodTask: the frozen task a method is given; permitted_view_digest
    _common.contract_records    record_digest: SHA-256 of a record's canonical bytes
    _common.game_profiles       get_profile: the game's profile version and era

    forecast_task is the one function a worker runs for a forecast (the multiprocessing design, RAT-140, Part A):
    in a worker, or in the job itself at one worker, the same function.

What uses it
    research/research_job.py (the fill and the catch-up), and the engine's tests.
"""
from __future__ import annotations

import hashlib
import time
import traceback

from _common.contract_records import record_digest
from _common.contract_task import MethodTask, permitted_view_digest
from _common.game_profiles import get_profile
from research.method_api import MethodFailed
from research.reader import ResultsOnFile, ResultsRefused, check_results_bytes, permitted_view
from research.readout import ReadoutRefused, method_facing_record, read_out
from research.variant_folders import Variant, load_method, read_variant
from research.work_pool import shared

# The two things a TARGET line can be, and the two typed reasons for NO_FORECAST (specification 5.3).
FORECAST = 'FORECAST'
NO_FORECAST = 'NO_FORECAST'
INSUFFICIENT_HISTORY = 'INSUFFICIENT_HISTORY'
METHOD_FAILED = 'METHOD_FAILED'
# The frozen task a method receives was defined by the old system with eleven fields. Three of them are retired
# in this system: every task carries the same fixed value for each, and none of them enters a record.
#   RETIRED_RUN_MODE must be a real-data mode, because E_1's own code turns it into the view's data kind
#   ("REAL_HISTORICAL_DEVELOPMENT"), which is part of the view digest and so of every tie order.
RETIRED_RUN_MODE = 'REAL_DEVELOPMENT'
RETIRED_FIELD_VALUE = 'NOT_USED'
# Every existing variant is deterministic: no seed exists. A stochastic variant would have its seed fixed by its
# identity and the target (specification 6) and recorded here.
NO_SEED = None


def make_task(variant: Variant, game_id: str, target: int) -> MethodTask:
    """Build the frozen task a method is given for one target.

    variant: the Variant.  game_id: the game.  target: the draw to forecast.
    Returns the MethodTask, for example MethodTask(game_id='POWERBALL', method_id='E_2',
    variant_id='RECUR_MEAN_ALL_V1', target_draw_number=1592, observation_view='UNORDERED_SET', ...).
    """
    profile = get_profile(game_id)
    return MethodTask(game_id=game_id, profile_version=profile.version, era_id=profile.era_id,
                      method_id=variant.method_id, variant_id=variant.variant,
                      method_revision=RETIRED_FIELD_VALUE, target_draw_number=target,
                      observation_view=variant.declaration['observation_view'], include_dates=False,
                      run_mode=RETIRED_RUN_MODE, product_kind=RETIRED_FIELD_VALUE)


def content_digest(content: dict) -> str:
    """The digest of a TARGET line's content: the SHA-256 of its canonical bytes, 64 hexadecimal characters."""
    return record_digest(content)


def view_digest_for(variant: Variant, results: ResultsOnFile, target: int) -> str:
    """The digest of the permitted view a variant is given for a target: the draws before it, and nothing else.

    The job compares it with the digest a stored TARGET line holds, to find results that changed other than by
    growing. Returns 64 hexadecimal characters.
    """
    task = make_task(variant, results.game_id, target)
    view = permitted_view(results, method_id=variant.method_id, variant_id=variant.variant, target=target,
                          observation_view=task.observation_view, include_dates=False)
    return permitted_view_digest(view, task.run_mode)


def compute_target(variant: Variant, method, results: ResultsOnFile, target: int) -> tuple:
    """Compute one variant's TARGET-line content for one target, from the draws before it only.

    variant: the Variant.  method: its imported method.py (variant_folders.load_method).
    results: the game's results on file; only the rows before `target` are read.  target: the draw to forecast.
    Returns (content, detail). content is the line's content, for example
        {'game': 'POWERBALL', 'family': 'E_002', 'variant': 'RECUR_MEAN_ALL_V1', 'target': 1592,
         'permitted_view_digest': '9c1f...', 'configuration': {'variant_fingerprint': 'ab12...'}, 'seed': None,
         'status': 'FORECAST',
         'barrels': {'MAIN': {'label_low': 1, 'label_high': 35, 'selected_count': 7, 'scores': [...],
                              'ranking': [...], 'top': [...], 'worst': [...]}, 'POWERBALL': {...}}}
    or the same identity with 'status': 'NO_FORECAST' and 'reason': 'INSUFFICIENT_HISTORY' or 'METHOD_FAILED'.
    detail is None, or for METHOD_FAILED the text of what failed (kept in the line's envelope, for the reader).
    What becomes METHOD_FAILED, and nothing else: compute() raising MethodFailed; the readout refusing the
    output; verify() raising ValueError. Every other exception is passed on unchanged: the caller writes no line
    and stops the game (an environmental fault is never recorded as a method failure).
    """
    game_id = results.game_id
    task = make_task(variant, game_id, target)
    view = permitted_view(results, method_id=variant.method_id, variant_id=variant.variant, target=target,
                          observation_view=task.observation_view, include_dates=False)
    view_digest = permitted_view_digest(view, task.run_mode)
    content = {'game': game_id, 'family': variant.family, 'variant': variant.variant, 'target': target,
               'permitted_view_digest': view_digest,
               'configuration': {'variant_fingerprint': variant.fingerprint}, 'seed': NO_SEED}

    def failed(detail: str) -> tuple:
        """The NO_FORECAST content for a method failure, with its detail."""
        return dict(content, status=NO_FORECAST, reason=METHOD_FAILED), detail

    try:
        output = method.compute(task, view)
    except MethodFailed as failure:
        return failed(f'compute() declared a failure: {failure}')
    try:
        records = read_out(game_id, output, view_digest=view_digest, target=target,
                           method_id=variant.method_id, variant_id=variant.variant)
    except ReadoutRefused as refusal:
        return failed(f'the readout refused the output: {refusal}')
    try:
        method.verify(task, view, method_facing_record(records), None)
    except ValueError as mismatch:
        return failed(f'verify() refused the result: {mismatch}')
    if records is None:
        return dict(content, status=NO_FORECAST, reason=INSUFFICIENT_HISTORY), None
    barrels = {barrel_id: {key: record[key] for key in ('label_low', 'label_high', 'selected_count', 'scores',
                                                        'ranking', 'top', 'worst')}
               for barrel_id, record in records.items()}
    return dict(content, status=FORECAST, barrels=barrels), None


# The schema of forecast_task's reply: the parent refuses any other (the multiprocessing design's 1.6).
FORECAST_REPLY_SCHEMA = 1
# The kinds of reply forecast_task gives.
ANSWER, RAISED, NOT_LOADED = 'answer', 'raised', 'not loaded'
# The methods this process has loaded for forecast_task, with the fingerprint of the files it found:
# {(folder, the fingerprint the job expects): (module, fingerprint found)}.
_LOADED: dict = {}
# The snapshots this process has checked, by token. Every share has a token of its own (it ends with a word made
# for that share), so a snapshot shared again, or another one, is checked again; one check per share, not per target.
_CHECKED: set = set()


class SnapshotRefused(ValueError):
    """The results shared under a token are not the ones the token names. A failure of the workers' input, never
    of a method: the task raises it, and the job stops (PoolFatal)."""


def snapshot_token(results: ResultsOnFile, share: str) -> str:
    """The name under which a job shares a game's results with its workers: it names the game, the version, the
    draws and the SHA-256 of the bytes, and ends with `share`, a word made for this one share, for example
    'results POWERBALL version 3 draws 1144-1593 sha256 9c1f... share 5e0a17c2'."""
    return (f'results {results.game_id} version {results.version} draws {results.first_draw}-{results.last_draw} '
            f'sha256 {results.sha256} share {share}')


def check_snapshot(token: str, results) -> None:
    """Check, once for each share, that what was shared under a token is the game's results it names: a
    ResultsOnFile whose game, version, draws and digest the token gives, whose bytes have that digest, and whose
    bytes are a whole results file of the game running from its first draw to that last draw (read from the bytes
    shared; no file is read). Refuses (SnapshotRefused)."""
    if token in _CHECKED:
        return
    if (type(results) is not ResultsOnFile or type(results.raw) is not bytes
            or snapshot_token(results, token.rsplit(' ', 1)[-1]) != token):
        raise SnapshotRefused(f'what was shared under "{token}" is not those results')
    if hashlib.sha256(results.raw).hexdigest() != results.sha256:
        raise SnapshotRefused(f'the results shared under "{token}" do not have the digest they name')
    try:
        last = check_results_bytes(results.raw, results.game_id, 'the results shared')
    except ResultsRefused as refusal:
        raise SnapshotRefused(str(refusal)) from None
    if last != results.last_draw or results.first_draw != get_profile(results.game_id).first_draw:
        raise SnapshotRefused(f'the results shared under "{token}" do not hold the draws they name')
    _CHECKED.add(token)


def forecast_task(variant: Variant, target: int, token: str) -> dict:
    """One forecast as a worker computes it (or the job itself, at one worker): check the game's results shared
    under `token` (once per process), load the method once in this process, work out its fingerprint from the
    files found, and compute the TARGET-line content.

    variant: the Variant, as the job found it.  target: the draw to forecast.  token: the name under which the job
    shared the game's ResultsOnFile (snapshot_token). A missing or wrong snapshot raises (KeyError,
    SnapshotRefused): the job treats that as a failure of the workers, never of the method.
    Returns a reply that names itself, with one of three kinds:
        {'schema': 1, 'identity': 'E_002/RECUR_MEAN_ALL_V1', 'target': 1592, 'token': '...', 'kind': 'answer',
         'content': {...}, 'detail': None or text, 'fingerprint': '...', 'seconds': 0.012}
        {... 'kind': 'raised', 'error': 'ValueError: ...', 'trace': 'Traceback ...', 'fingerprint': '...',
         'seconds': 0.004}                     (the calculation raised: the method's failure, as today)
        {... 'kind': 'not loaded', 'error': 'ImportError: ...'}    (this process could not load the method)
    seconds: the time of the compute_target call alone (compute, readout and verify), measured here with
    perf_counter; never part of any line, digest or comparison.
    """
    results = shared(token)
    check_snapshot(token, results)
    reply = {'schema': FORECAST_REPLY_SCHEMA, 'identity': variant.identity, 'target': target, 'token': token}
    key = (str(variant.folder), variant.fingerprint)
    if key not in _LOADED:
        try:
            found = read_variant(variant.folder.parent.parent, variant.family, variant.variant).fingerprint
            _LOADED[key] = (load_method(variant), found)
        except Exception as fault:
            return dict(reply, kind=NOT_LOADED, error=f'{type(fault).__name__}: {fault}')
    method, found = _LOADED[key]
    started = time.perf_counter()
    try:
        content, detail = compute_target(variant, method, results, target)
    except Exception as fault:
        seconds = time.perf_counter() - started
        return dict(reply, kind=RAISED, error=f'{type(fault).__name__}: {fault}', trace=traceback.format_exc(),
                    fingerprint=found, seconds=seconds)
    return dict(reply, kind=ANSWER, content=content, detail=detail, fingerprint=found,
                seconds=time.perf_counter() - started)
