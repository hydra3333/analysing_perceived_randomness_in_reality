"""The research job: what Run_Research.bat runs, for one game or both, in any tree.

What this file is for
    One job does everything routine, and the same in every tree. For each game it fetches new official results
    with the tree's updater (unless --no-update), reads what the tree holds, deletes what is out of date (and
    only that), forecasts every draw a method has no line for, the next draw
    included, scores every forecast whose result is on file, makes both OV-1 series again, notes what the game's
    stored science was made from (research/science_identity.py), and then starts the reporting part, which makes
    the reports (src/reporting; RAT-74).
    What to do is always read from the files, never remembered, so an interrupted job is continued
    by running the same command again. Nothing is refused because it differs: a difference means "make that part
    again". The games are worked one after the other and never mixed.

    What is out of date:
      the engine changed (the infrastructure's fingerprint is not the one kept beside the results), or
      --rebuild-all was given: every method's results, in both games;
      a method's files changed (its fingerprint is not the one in the first line of its stored lists), its lists
      cannot be read, or --rebuild names it: that method's results;
      a draw's result was corrected at the source: that draw's scores, and every forecast that was computed
      from it (found from the permitted-view digest each forecast holds), with their scores;
      a method was retired: what it held for its retirement draw or a later one.
    The reports are the reporting part's: the job never deletes them, even when it makes everything again.

Which part of the scheme it carries out
    exchange/Claude_The_Simple_Scheme_v0_2_20261126.md section 5 (all eight steps), as amended by
    doc/Predictive_Randomness_Reporting_Design_And_Specification_Amendment_A1_v0_5.md (RAT-74) Part B section 3:
    step 4 no longer deletes the reports, and step 6 ends by starting the reporting part.
    doc/Predictive_Randomness_Multiprocessing_Design_v0_3.md (RAT-140) Part A (sections 2.1 to 2.7) and sections
    6.2 to 6.5: the forecasts are calculated by the job's own workers (the tree's `workers` setting) a few draws
    ahead and written exactly as a one-process job writes them; a failure of the workers themselves (PoolFatal)
    stops the whole job, with a job-log line and no backup; the owner's Ctrl+C ends it with neither; a worker that
    could not be proved to have ended keeps the tree's lock. Each forecast's calculation is timed where it runs
    and the slowest methods are said at the end of each game (never part of a line or a digest).

Which of the project's own modules it uses
    research.settings          the tree's role and paths
    research.tree_lock         enter_tree: the tree's identity and working folders; the tree's lock, kept when a
                               worker of the job could not be proved to have ended
    research.backup            the backup at the end of the job
    research.code_identity     the infrastructure's fingerprint
    research.variant_folders   find_variants, load_method: the methods in the tree
    research.method_flags      the small files beside a method: retired, in place since
    research.game_state        the game's records in memory
    research.forecast_engine   forecast_task: one forecast, in a worker or here; view_digest_for: what it was
                               computed from
    research.work_pool         the job's own worker processes (the multiprocessing design, RAT-140, Part A)
    research.scoring           score_content: one score
    research.ov1_ledger        both OV-1 series, and the line on the second one in the job's ending
    research.science_identity  what each game's stored science was made from, written at the end of its work
    reporting.report_job       the reports: loaded at the end of each game's work, so that a fault in it leaves
                               the forecasts and scores as they are
    research.variant_lists     the list files
    updater.results_updater    the results updater: loaded only when a job fetches (never with --no-update)

What uses it
    src/research_command.py (the program behind Run_Research.bat), and the tests.
"""
from __future__ import annotations

import argparse
import platform
import shutil
import traceback
from collections import Counter
from dataclasses import dataclass, field
from datetime import datetime, timezone
from importlib import metadata
from pathlib import Path

from research import backup as backups
from research import code_identity, method_flags, ov1_ledger, science_identity
from research import variant_lists as lists
from research.forecast_engine import FORECAST, content_digest, view_digest_for
from research.game_state import (MAIN_BARREL, GameRecords, VariantState, lists_of_variants_not_installed,
                                 load_variant_state, summarise_target_line)
from research.tree_lock import EXIT_LOCK_KEPT, LaunchRefused, enter_tree, tree_lock
from research.reader import ResultsRefused, results_on_file
from research.scoring import score_content
from research.settings import SettingsRefused, TreeSettings
from research.variant_folders import VariantRefused, find_variants, load_method
from research.work_pool import PoolFatal, Task, Workers, WorkersNotGone

# The games, in the order a job for BOTH works them. They are never pooled.
GAMES = ('POWERBALL', 'OZLOTTO')
# Where a tree keeps its methods, from the tree root.
METHODS_FOLDER = 'src/methods'
# The job log: one line a job, under the tree's records folder.
JOB_LOG = 'records/JOB_LOG.jsonl'
# The updater's kinds of refusal that mean the website itself stopped it (a block or challenge page, results
# that did not appear, a page that could not be read), by the name of the exception's class.
WEBSITE_STOPS = ('Stop',)
# During a long fill the job says how far it has got after every so many draws in which it wrote something.
PROGRESS_EVERY_DRAWS = 25
# The job's exit codes: finished; a game stopped or a method failed; the job itself refused before any game; the
# job's worker processes failed (PoolFatal); the owner stopped the job (Ctrl+C); a worker could not be proved to have
# ended, and the tree's lock is kept (EXIT_LOCK_KEPT, research/tree_lock.py, which an install or a copy also reads).
EXIT_FINISHED, EXIT_GAME_STOPPED, EXIT_REFUSED, EXIT_WORKERS_FAILED, EXIT_STOPPED_BY_OWNER = 0, 1, 2, 3, 4
# Forecasts are calculated at most this many draws ahead of the draw being written (the design's 1.7).
FORECAST_WINDOW_DRAWS = 8
# How many of a game's slowest methods are named at the end of its work.
SLOWEST_SHOWN = 5
# The stops of one game that are understood: said in one line, with no traceback.
GAME_REFUSALS = (ResultsRefused, LaunchRefused)


def no_checkpoint(label: str) -> None:
    """The checkpoint of an ordinary job: nothing. A test passes its own, to stop the job between two writes."""


@dataclass
class Job:
    """What one run of the job knows that is the same for every game.

    settings: the tree's settings.  variants: the methods in the tree.
    rebuild: the identities --rebuild names (empty if none).  no_update: True to leave the updater out.
    update: called with (tree root, game) to fetch new official results; see update_with_the_trees_updater.
    fetching_stopped: True once the website has stopped the updater in this job; nothing more is fetched then.
    backup: called with (settings, why, the time) to make the backup at the job's end; see research/backup.py.
    now: gives the present time (UTC); a test passes a fixed one.  say: prints one line for the owner.
    checkpoint: called with a label after each kind of write; see no_checkpoint.
    warnings: every warning said so far, to be said again at the end.  counts: {game: Counter of what was written}.
    rebuilt: what was deleted to be made again, and why, one text each.  failed: each method whose calculation
    failed in this job, and why, one text each.  methods: the imported method programs.
    workers: the job's Workers (research/work_pool.py), while the games are worked.
    timings: {game: {'methods': {identity: [forecasts, seconds, longest]}, 'dropped': [count, seconds]}}: the
    time of each forecast's calculation where it ran, summed; 'dropped' are calculations made ahead and not used.
    """
    settings: TreeSettings
    variants: tuple
    rebuild: frozenset
    no_update: bool
    update: object
    backup: object
    now: object
    say: object
    checkpoint: object = no_checkpoint
    warnings: list = field(default_factory=list)
    counts: dict = field(default_factory=dict)
    rebuilt: list = field(default_factory=list)
    failed: list = field(default_factory=list)
    fetching_stopped: bool = False
    methods: dict = field(default_factory=dict)
    workers: object = None
    timings: dict = field(default_factory=dict)

    def warn(self, text: str) -> None:
        """Say a warning now and keep it to be said again at the end of the job."""
        self.warnings.append(text)
        self.say(f'WARNING: {text}')

    def note_rebuild(self, text: str) -> None:
        """Say what is being made again and why, and keep it for the job log."""
        self.rebuilt.append(text)
        self.say(f'REBUILD: {text}')

    def local_time(self) -> str:
        """The present time on the PC's clock, for the notes people read, for example '2026-12-01 20:10'."""
        return self.now().astimezone().strftime('%Y-%m-%d %H:%M')

    def utc_time(self) -> str:
        """The present time in UTC, for a line's envelope, for example '2026-12-01T09:40:12Z'."""
        return self.now().astimezone(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

    def computed_in(self) -> dict:
        """Where a line is computed, for its envelope, for example {'role': 'PROD', 'tree_root': 'G:\\...'}."""
        return {'role': self.settings.role, 'tree_root': str(self.settings.tree_root)}

    def method_of(self, variant):
        """A method's imported method.py, imported once in a job."""
        if variant.identity not in self.methods:
            self.methods[variant.identity] = load_method(variant)
        return self.methods[variant.identity]

    def in_scope(self, records: GameRecords) -> list:
        """The methods of a game this job still computes for: those whose calculation has not failed in it."""
        return [state for state in records.workable if state.failed is None]


def update_with_the_trees_updater(tree_root: Path, game_id: str) -> None:
    """Fetch new official results for one game into the tree with the tree's own updater, with its default
    window, browser and pause. The updater is loaded here and nowhere else in the engine: a job with
    --no-update loads nothing of it. Raises whatever the updater raises when it does not finish."""
    from updater import results_updater
    results_updater.cmd_update(Path(tree_root), [game_id], results_updater.DEFAULT_MONTHS_BACK, 'chrome',
                               results_updater.MIN_PAUSE_SECONDS)


def fetch_new_results(job: Job, game_id: str) -> None:
    """The job's first step for a game, unless --no-update: fetch new official results with the updater, under
    the job's lock. If the updater does not finish normally, for whatever reason, the job says so loudly, notes
    it as a failure of this job (so that the job does not end as a clean one) and goes on with the accepted
    results on file, whatever they now are; the reader's usual checks of them are made as always when the game
    is opened. If it was the website that stopped the updater (WEBSITE_STOPS), nothing more is fetched in this
    job, for either game: a site that blocks or does not answer is not asked again."""
    if job.no_update:
        return
    if job.fetching_stopped:
        job.say(f'{game_id}: nothing is fetched: the website stopped the results updater earlier in this job. '
                f'The job works on the accepted results on file.')
        return
    job.say(f'{game_id}: fetching new official results with the results updater')
    try:
        job.update(job.settings.tree_root, game_id)
    except Exception as fault:                  # whatever stopped the updater must not stop the research
        text = f'{type(fault).__name__}: {fault}'
        job.failed.append(f'{game_id}: the results updater did not finish normally: {text}')
        job.fetching_stopped = type(fault).__name__ in WEBSITE_STOPS
        job.warn(f'{game_id}: THE RESULTS UPDATER DID NOT FINISH NORMALLY ({text}). The job goes on with the '
                 f'accepted results on file for {game_id}.'
                 + (' The website stopped it: nothing more is fetched in this job, for either game.'
                    if job.fetching_stopped else '')
                 + ' To try again: run the job again, or Run_Results_Updater.bat by itself.')


def delete_method_results(job: Job, game_id: str, variant, why: str) -> None:
    """Delete one method's stored results for a game, to be filled again from its starting draw."""
    folder = lists.variant_folder(job.settings.tree_root, game_id, variant.family, variant.variant)
    if folder.is_dir():
        shutil.rmtree(folder)
    job.note_rebuild(f'{game_id}: {variant.identity}: {why}')


def settle_infrastructure(job: Job, rebuild_all: bool) -> None:
    """Compare the engine in the tree with the one the tree's results were made with, and delete every stored
    method result, in both games, if they differ or --rebuild-all was given. The fingerprint of the engine now in
    the tree is then kept beside the results.

    Every stored result goes, those of a method that has no software in this tree included: the fingerprint
    kept beside the results says which engine made all of them, so none made by another engine may stay (such a
    method, coming back unchanged, would otherwise be taken as up to date).
    """
    tree_root = job.settings.tree_root
    current = code_identity.infrastructure_fingerprint(tree_root)
    stored = code_identity.stored_fingerprint(tree_root)
    research = tree_root / lists.RESEARCH_FOLDER
    with_results = [folder for game_id in GAMES
                    for folder in sorted((research / game_id / lists.VARIANTS_FOLDER).glob('*/*')) if folder.is_dir()]
    why = ('--rebuild-all was given' if rebuild_all
           else None if stored == current
           else 'the engine is not the one these results were made with' if stored is not None
           else 'nothing says which engine made these results' if with_results else None)
    if why is not None:
        for game_id in GAMES:
            for folder in (lists.VARIANTS_FOLDER, 'ov1'):          # never the reports: they are the reporting part's
                if (research / game_id / folder).is_dir():
                    shutil.rmtree(research / game_id / folder)
        job.note_rebuild(f'everything, in both games ({len(with_results)} stored method results deleted): {why}. '
                         f'A game this job does not work is filled again by the next job that works it.')
    if stored != current:
        code_identity.store_fingerprint(tree_root, current)


def drop_what_results_no_longer_support(job: Job, records: GameRecords, state: VariantState) -> bool:
    """Drop the lines of one method that the results on file no longer support, so that they are made again.

    Every forecast holds the digest of the draws it was computed from. If the newest one no longer matches the
    results, the first one that does not is found, and it and every later forecast are dropped with their
    scores. Every stored score is worked out again from its forecast and the result on file now; the first one
    that comes out otherwise is dropped, with every later score. Lines beyond the results on file (results that
    became shorter) are dropped the same way.
    Returns True if anything was dropped from the files (the caller then reads the method's lists again).
    """
    if not state.targets:
        return False
    results, game_id = records.results, records.game_id
    newest = state.next_target - 1
    first_bad_forecast = None
    if newest > results.last_draw + 1:
        first_bad_forecast, newest = results.last_draw + 2, results.last_draw + 1
    if (newest >= state.first_target
            and view_digest_for(state.variant, results, newest) != state.targets[newest].view_digest):
        low, high = state.first_target, newest              # the lowest target whose view no longer matches
        while low < high:
            middle = (low + high) // 2
            if view_digest_for(state.variant, results, middle) == state.targets[middle].view_digest:
                low = middle + 1
            else:
                high = middle
        first_bad_forecast = low
    first_bad_score = first_bad_forecast
    for target in sorted(state.score_contents):
        if first_bad_score is not None and target >= first_bad_score:
            break
        if target > results.last_draw or state.score_contents[target] != score_content(
                state.forecast_content(game_id, target), state.targets[target].content_digest,
                records.outcome_of(target)):
            first_bad_score = target
            break
    if first_bad_forecast is None and first_bad_score is None:
        return False
    variant = state.variant
    forecasts_path, scores_path = lists.variant_list_paths(records.tree_root, game_id, variant.family,
                                                           variant.variant)
    dropped = Counter()
    if first_bad_forecast is not None:
        dropped['forecasts'] = lists.keep_below(forecasts_path, lists.FORECASTS_KIND, first_bad_forecast)
    if first_bad_score is not None:
        dropped['scores'] = lists.keep_below(scores_path, lists.SCORES_KIND, first_bad_score)
    job.note_rebuild(f'{game_id}: {variant.identity}: the results on file are no longer what its lines were made '
                     f'from: {dropped["forecasts"]} forecasts (from draw {first_bad_forecast}) and '
                     f'{dropped["scores"]} scores (from draw {first_bad_score}) dropped')
    return True


def drop_from_retirement(job: Job, records: GameRecords, state: VariantState) -> bool:
    """Drop what a retired method holds for its retirement draw or a later one: forecasts and scores alike. The
    lists then hold exactly what a rebuild of the retired method would make (the owner, decision log entry 353).
    Returns True if anything was dropped."""
    retired_from = state.status.withdrawn_from
    if retired_from is None or state.next_target <= retired_from:
        return False
    variant = state.variant
    forecasts_path, scores_path = lists.variant_list_paths(records.tree_root, records.game_id, variant.family,
                                                           variant.variant)
    forecasts = lists.keep_below(forecasts_path, lists.FORECASTS_KIND, retired_from)
    scores = lists.keep_below(scores_path, lists.SCORES_KIND, retired_from)
    job.note_rebuild(f'{records.game_id}: {variant.identity}: retired from draw {retired_from}: {forecasts} '
                     f'forecasts and {scores} scores for that draw or later dropped')
    return True


def settle_establishment(job: Job, game_id: str, variant, last_draw: int) -> None:
    """Bring a method's IN_PLACE_SINCE up to date before anything else reads it. It is bookkeeping only: a file
    that could not be read is written afresh and said; one that cannot be written is said; neither stops the
    method."""
    try:
        why = method_flags.settle_in_place(variant.folder, variant.fingerprint, game_id, last_draw)
    except OSError as fault:
        job.warn(f'{game_id}: {variant.identity}: its {method_flags.IN_PLACE_NAME} could not be written ({fault}). '
                 f'It is bookkeeping only: the method is worked as usual, and counts in the second OV-1 series '
                 f'once the file can be written.')
        return
    if why == method_flags.WRITTEN_UNREADABLE:
        job.warn(f'{game_id}: {variant.identity}: its {method_flags.IN_PLACE_NAME} could not be read and was '
                 f'written afresh: it now counts in the second OV-1 series from draw {last_draw + 1}.')


def open_game(job: Job, game_id: str) -> GameRecords:
    """Read one game: the results, the methods' small files and lists; delete what is out of date.

    Returns the game's records in memory. Stops the game (ResultsRefused) only if the results on file cannot be
    read. A method whose I_AM_RETIRED cannot be read is reported and passed over (whether it is retired must be
    known); its IN_PLACE_SINCE is bookkeeping and never stops it.
    """
    tree_root = job.settings.tree_root
    results = results_on_file(tree_root, game_id)
    records = GameRecords(game_id=game_id, tree_root=tree_root, role=job.settings.role, results=results,
                          states=[], foreign=[])
    in_tree = set()
    for variant in job.variants:
        if not variant.supports(game_id):
            continue
        in_tree.add(variant.identity)
        settle_establishment(job, game_id, variant, results.last_draw)
        try:
            method_flags.settle_retired(variant.folder, game_id, results.last_draw)
            status = method_flags.status_of(variant.folder, game_id)
        except method_flags.FlagFault as fault:
            job.warn(f'{game_id}: {variant.identity} is passed over: {fault}')
            job.failed.append(f'{game_id}: {variant.identity}: passed over: {fault}')
            continue
        state, stale = load_variant_state(tree_root, game_id, variant, status)
        if variant.identity in job.rebuild and (state.targets or stale):
            stale = '--rebuild names it'
        if stale:
            delete_method_results(job, game_id, variant, stale)
            state, _ = load_variant_state(tree_root, game_id, variant, status)
        dropped = drop_what_results_no_longer_support(job, records, state)
        dropped = drop_from_retirement(job, records, state) or dropped
        if dropped:
            state, _ = load_variant_state(tree_root, game_id, variant, status)
        records.states.append(state)
    records.foreign = lists_of_variants_not_installed(tree_root, game_id, in_tree)
    for identity in records.foreign:
        job.warn(f'{game_id}: stored results of {identity} are left alone: this tree has no software for it. They '
                 f'count in no report and in neither OV-1 series.')
    return records


class ForecastFeed:
    """The forecasts of one game, calculated by the job's workers a little ahead and handed to append_forecasts one
    at a time, in the order a one-process job computes them (the design's 1.7 and 2.3).

    The tasks are made lazily, draw by draw and, within a draw, in the order of job.in_scope: a method is due at a
    draw when its next target is at or below it and it is not retired there, on the assumption that its earlier
    lines get written. What is really written is decided when the answer is used (append_forecasts), from the live
    state; an answer no longer wanted is dropped. The parent loads each method itself when it makes its first task
    (job.method_of); a method it cannot load gets no task, and its failure is reported at its first due draw.
    """

    def __init__(self, job: Job, records: GameRecords, lowest: int):
        """job, records: the job and the game.  lowest: the first draw the game's loop works."""
        self.job, self.records = job, records
        results = records.results
        self.current = lowest
        self.not_loaded = {}                    # identity: (the fault's text, its traceback text)
        self.answers = {}                       # (identity, draw): (task, reply), taken and not yet used
        self.token = f'results {records.game_id} version {results.version} sha256 {results.sha256}'
        self.timing = job.timings.setdefault(records.game_id, {'methods': {}, 'dropped': [0, 0.0]})
        job.workers.share(self.token, results)
        self.stream = job.workers.run(self._tasks(lowest, results.last_draw + 1), f'{records.game_id} forecasts',
                                      ahead=self._near)

    def _tasks(self, lowest: int, last: int):
        """Every forecast task of the game, in the order they are used."""
        for draw in range(lowest, last + 1):
            for state in self.job.in_scope(self.records):
                variant = state.variant
                if (state.next_target > draw or state.status.is_withdrawn_at(draw)
                        or variant.identity in self.not_loaded):
                    continue
                try:
                    self.job.method_of(variant)
                except Exception as fault:      # reported at the method's first due draw, as today
                    self.not_loaded[variant.identity] = (f'{type(fault).__name__}: {fault}', traceback.format_exc())
                    continue
                yield Task('research.forecast_engine', 'forecast_task', (variant, draw, self.token),
                           f'{variant.identity} draw {draw}')

    def _near(self, task: Task) -> bool:
        """True if a task's draw lies within the window ahead of the draw being written."""
        return task.args[1] <= self.current + FORECAST_WINDOW_DRAWS

    def answer_for(self, state: VariantState, draw: int) -> tuple:
        """The calculation of one method's forecast for one draw, checked (the design's 2.4).

        Returns ('answer', content, detail) or ('failed', the fault's text, its traceback text). Raises PoolFatal
        if the workers failed: a task that could not run, a method the parent loaded that a worker could not, other
        files than the parent's, or an answer that is not for this game, method and draw or not from these draws.
        """
        variant, game_id = state.variant, self.records.game_id
        self.current = draw
        key = (variant.identity, draw)
        while key not in self.answers:
            if variant.identity in self.not_loaded:     # found when its first task was to be made
                return ('failed',) + self.not_loaded[variant.identity]
            try:
                task, reply = next(self.stream)
            except StopIteration:
                if variant.identity in self.not_loaded:
                    return ('failed',) + self.not_loaded[variant.identity]
                raise RuntimeError(f'{game_id}: {variant.identity}: no task was made for draw {draw}') from None
            self.answers[(task.args[0].identity, task.args[1])] = (task, reply)
        task, reply = self.answers.pop(key)
        self._drop_unused(draw)
        where = f'{game_id}: {variant.identity}, draw {draw}'
        if not reply.ok:
            raise PoolFatal(f'{where}: the worker could not run its task ({reply.error_type}: {reply.error_text}).')
        value = reply.value
        if value.get('kind') == 'not loaded':
            raise PoolFatal(f'{where}: a worker could not load the method that the job loaded ({value["error"]}).')
        if value.get('fingerprint') != variant.fingerprint:
            raise PoolFatal(f'{where}: a worker loaded other files of the method than the job found (fingerprint '
                            f'{value.get("fingerprint")}, not {variant.fingerprint}).')
        self._time(variant.identity, value['seconds'])
        if value['kind'] == 'raised':
            return 'failed', value['error'], value['trace']
        content = value['content']
        if (content.get('game'), content.get('family'), content.get('variant'), content.get('target')) != (
                game_id, variant.family, variant.variant, draw):
            raise PoolFatal(f'{where}: the answer is for another game, method or draw.')
        if (not self.job.workers.inline and content.get('permitted_view_digest')
                != view_digest_for(variant, self.records.results, draw)):
            raise PoolFatal(f'{where}: the answer was not computed from the draws before {draw} on file here.')
        return 'answer', content, value['detail']

    def _time(self, identity: str, seconds: float) -> None:
        """Add one calculation's time to its method's figures."""
        figures = self.timing['methods'].setdefault(identity, [0, 0.0, 0.0])
        figures[0] += 1
        figures[1] += seconds
        figures[2] = max(figures[2], seconds)

    def _drop_unused(self, draw: int) -> None:
        """Drop answers taken but no longer wanted: for a draw already written, or for a method no longer worked."""
        working = {state.variant.identity for state in self.job.in_scope(self.records)}
        for key in [key for key in self.answers if key[1] < draw or key[0] not in working]:
            self._dropped(self.answers.pop(key)[1])

    def _dropped(self, reply) -> None:
        if reply.ok and isinstance(reply.value, dict) and 'seconds' in reply.value:
            self.timing['dropped'][0] += 1
            self.timing['dropped'][1] += reply.value['seconds']

    def close(self) -> None:
        """End the game's forecasts: give up what was calculated ahead and not used, and forget the results."""
        self.stream.close()
        for _, reply in self.answers.values():
            self._dropped(reply)
        self.answers.clear()
        self.job.workers.drop(self.token)


def append_forecasts(job: Job, records: GameRecords, draw: int, feed: ForecastFeed) -> None:
    """Write the TARGET line for a draw for every method that is due one.

    A method is due one when the draw is its next target and it is not retired from a draw at or below it. Its
    calculation comes from the feed, in this order, one at a time. The lines are made durable before this returns,
    also when it is interrupted. A method whose calculation raised anything but its declared failure writes no
    line: it is reported, and passed over for the rest of this job in this game.
    """
    game_id, results, touched = records.game_id, records.results, []
    try:
        for state in job.in_scope(records):
            if state.next_target != draw or state.status.is_withdrawn_at(draw):
                continue
            variant = state.variant
            outcome = feed.answer_for(state, draw)
            if outcome[0] == 'failed':              # a failed calculation is never recorded as a result
                state.failed = outcome[1]
                job.failed.append(f'{game_id}: {variant.identity}: its forecast for draw {draw} failed: '
                                  f'{state.failed}')
                job.warn(f'{game_id}: {variant.identity}: its forecast for draw {draw} failed and no line was '
                         f'written ({state.failed}). It is passed over for the rest of this job; the next job tries '
                         f'again.')
                job.say(outcome[2])
                continue
            _, content, detail = outcome
            if state.forecasts is None:
                path = lists.variant_list_paths(records.tree_root, game_id, variant.family, variant.variant)[0]
                state.forecasts = lists.create_list(path, lists.make_header(
                    lists.FORECASTS_KIND, game_id, variant.family, variant.variant, variant.fingerprint,
                    state.first_target))
            lists.cut_torn_tail(state.forecasts)
            envelope = {'results_version': results.version, 'results_sha256': results.sha256,
                        'computed_in': job.computed_in(), 'target_result_on_file': draw <= results.last_draw,
                        'time': job.utc_time()}
            if detail is not None:
                envelope['detail'] = detail
            # The content's digest is kept because a score names the forecast it scored by it. Nothing checks it.
            line = lists.append_line(state.forecasts, {'line': lists.TARGET_LINE, 'content': content,
                                                       'content_digest': content_digest(content),
                                                       'envelope': envelope})
            state.targets[draw] = summarise_target_line(line)
            state.forecasts.lines = []
            touched.append(state.forecasts)
            job.counts[game_id]['forecasts'] += 1
            job.checkpoint('forecast line written')
    finally:
        for listed in touched:
            lists.sync_list(listed)


def append_scores(job: Job, records: GameRecords, draw: int) -> None:
    """Write the score line for a draw for every method whose FORECAST for it is not scored: never for a method
    retired from a draw at or below it. The lines are made durable before this returns."""
    game_id, results, touched = records.game_id, records.results, []
    try:
        _append_scores(job, records, draw, touched)
    finally:
        for listed in touched:
            lists.sync_list(listed)


def _append_scores(job: Job, records: GameRecords, draw: int, touched: list) -> None:
    """The loop of append_scores; the lists it appends to are added to `touched`."""
    game_id, results = records.game_id, records.results
    for state in job.in_scope(records):
        facts = state.targets.get(draw)
        if (facts is None or facts.status != FORECAST or draw in state.score_contents
                or state.status.is_withdrawn_at(draw)):
            continue
        variant = state.variant
        content = score_content(state.forecast_content(game_id, draw), facts.content_digest,
                                records.outcome_of(draw))
        if state.scores is None:
            path = lists.variant_list_paths(records.tree_root, game_id, variant.family, variant.variant)[1]
            state.scores = lists.create_list(path, lists.make_header(
                lists.SCORES_KIND, game_id, variant.family, variant.variant, variant.fingerprint))
        lists.cut_torn_tail(state.scores)
        envelope = {'results_version': results.version, 'results_sha256': results.sha256,
                    'computed_in': job.computed_in(), 'time': job.utc_time()}
        lists.append_line(state.scores, {'line': lists.SCORE_LINE, 'content': content, 'envelope': envelope})
        state.score_contents[draw] = content
        state.scores.lines = []
        touched.append(state.scores)
        job.counts[game_id]['scores'] += 1
        job.checkpoint('score line written')


def complete_draw(job: Job, records: GameRecords, draw: int, feed: ForecastFeed) -> None:
    """Do everything that is due for one draw: forecast lines, then score lines. Each part is skipped if already
    done. For a draw whose result is not on file only the forecasts are made."""
    append_forecasts(job, records, draw, feed)
    if draw <= records.results.last_draw:
        append_scores(job, records, draw)


def make_series(job: Job, records: GameRecords) -> list:
    """Make both OV-1 series again from the records as they now stand and write them. Returns the exploratory
    series' lines (the second series is kept in records.ledger_lines, with records.blocked)."""
    game_id, last_draw = records.game_id, records.results.last_draw
    main_drawn = {draw: records.outcome_of(draw)[MAIN_BARREL]
                  for state in records.states for draw in state.score_contents if draw <= last_draw}
    exploratory = ov1_ledger.exploratory_series(game_id, records.states, main_drawn, last_draw)
    records.ledger_lines, records.blocked = ov1_ledger.prevailing_series(
        game_id, records.states, lambda draw: records.outcome_of(draw)[MAIN_BARREL], last_draw)
    if records.blocked:
        job.warn(f'{game_id}: the second OV-1 series stops early: {records.blocked}')
    job.counts[game_id]['series files'] += ov1_ledger.write_series(records.tree_root, game_id, records.ledger_lines,
                                                                   exploratory)
    return exploratory


def start_the_reporting_part(job: Job, records: GameRecords, exploratory: list) -> None:
    """The last step of a game's work: the reporting part makes its reports from the records the job holds. A
    fault in it is said loudly and counted (the job then ends "not cleanly"); the forecasts and scores it was
    given stand, and Run_Reports.bat makes the reports when the cause is put right."""
    game_id, written = records.game_id, job.counts[records.game_id]
    try:
        from reporting import report_job
        counts = report_job.make_reports(records, exploratory, job.local_time())
    except Exception as fault:              # a report that fails must not undo or hide the science
        text = f'{type(fault).__name__}: {fault}'
        job.failed.append(f'{game_id}: the reports were not made: {text}')
        job.warn(f'{game_id}: THE REPORTS WERE NOT MADE ({text}). The forecasts, scores and both OV-1 series '
                 f'stand. When the cause is put right, run Run_Reports.bat.')
        return
    written['report files'] += counts['report files']
    if counts['reports removed']:
        job.say(f'{game_id}: {counts["reports removed"]} report files that the records no longer give were removed')


def run_game(job: Job, game_id: str) -> str:
    """The whole job for one game: read, delete what is out of date, fill and catch up, make both series, note
    what the stored science was made from, and start the reporting part.

    Returns the one line that says how the game finished. A fault passes through as an exception; whatever was
    written before it stays, and the same command continues from there.
    """
    job.counts[game_id] = Counter()
    fetch_new_results(job, game_id)
    science_identity.remove_identity(job.settings.tree_root, game_id)      # written again only when all is done
    records = open_game(job, game_id)
    last_draw = records.results.last_draw
    job.say(f'{game_id}: results on file through draw {last_draw}; {len(records.states)} methods in the tree')
    lowest = min((state.first_target for state in records.workable), default=last_draw + 1)
    written, said_at = job.counts[game_id], 0
    feed = ForecastFeed(job, records, lowest)
    try:
        for draw in range(lowest, last_draw + 2):           # every draw on file, and the next draw's forecast
            complete_draw(job, records, draw, feed)
            if (draw - lowest + 1) % PROGRESS_EVERY_DRAWS == 0 and written['forecasts'] + written['scores'] > said_at:
                said_at = written['forecasts'] + written['scores']
                job.say(f'{game_id}: processed target draw {draw} (results on file through {last_draw}); so far '
                        f'{written["forecasts"]} forecasts and {written["scores"]} scores written')
    except BaseException as ending:
        if not isinstance(ending, (PoolFatal, KeyboardInterrupt)):
            feed.close()                    # an ordinary fault: the workers are still the job's to use
        raise
    feed.close()
    say_method_time(job, game_id)
    exploratory = make_series(job, records)
    science_identity.write_identity(records, code_identity.infrastructure_fingerprint(job.settings.tree_root),
                                    records.blocked)
    start_the_reporting_part(job, records, exploratory)
    summary = ', '.join(f'{written[what]} {what}' for what in ('forecasts', 'scores', 'series files',
                                                               'report files'))
    failed = sum(1 for state in records.states if state.failed)
    return (f'{game_id}: finished{f" with {failed} methods failed" if failed else ""}. Results on file through '
            f'draw {last_draw}; written: {summary}. ' + ov1_ledger.prevailing_status_line(records))


def say_method_time(job: Job, game_id: str) -> None:
    """Say how long the methods' calculations took in a game, slowest first: measured where each ran (a worker, or
    the job itself at one worker), summed over the calls. It is not the job's elapsed time, nor the time of the
    processors: with several workers the sum is larger than the time that passed. Nothing is said if nothing was
    calculated."""
    timing = job.timings.get(game_id)
    if not timing or not timing['methods']:
        return
    figures = timing['methods']
    count = sum(figure[0] for figure in figures.values())
    total = sum(figure[1] for figure in figures.values())
    slowest = sorted(figures.items(), key=lambda item: (-item[1][1], item[0]))[:SLOWEST_SHOWN]
    named = '; '.join(f'{identity} {seconds:.1f} s for {made} (mean {seconds / made:.3f} s, longest {longest:.2f} s)'
                      for identity, (made, seconds, longest) in slowest)
    dropped = timing['dropped']
    job.say(f'{game_id}: the methods\' calculation time, summed over the calls where they ran (not the job\'s '
            f'elapsed time): {count} forecasts, {total:.1f} s. Slowest: {named}.'
            + (f' Calculated ahead and not used: {dropped[0]}, {dropped[1]:.1f} s.' if dropped[0] else ''))


def environment_versions() -> dict:
    """The Python version and the version of every package in the environment, for the job log; for example
    {'python': '3.14.0', 'packages': {'numpy': '2.3.1', ...}}."""
    packages = {}
    for distribution in metadata.distributions():
        name = distribution.metadata['Name'] if distribution.metadata else None
        if name:
            packages[name] = distribution.version
    return {'python': platform.python_version(), 'packages': dict(sorted(packages.items()))}


def write_job_log(job: Job, games, started: str, endings: list, how: str) -> None:
    """Add this job's one line to the job log: the time, the Python and package versions, what was rebuilt and
    why, any method that failed with the reason, and how each game ended."""
    line = {'started': started, 'ended': job.local_time(), 'time_utc': job.utc_time(), 'how': how,
            'computed_in': job.computed_in(), 'games': list(games), 'no_update': job.no_update,
            'infrastructure_fingerprint': code_identity.stored_fingerprint(job.settings.tree_root),
            'rebuilt': job.rebuilt, 'failed': job.failed, 'warnings': job.warnings, 'endings': endings,
            'written': {game_id: dict(counts) for game_id, counts in job.counts.items()},
            'workers': job.settings.worker_count,
            'method_seconds': {game_id: {identity: {'forecasts': made, 'seconds': round(seconds, 3),
                                                    'longest': round(longest, 3)}
                                         for identity, (made, seconds, longest) in sorted(timing['methods'].items())}
                               for game_id, timing in job.timings.items()},
            **environment_versions()}
    path = job.settings.tree_root / JOB_LOG
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, 'ab') as stream:
        stream.write(lists.record_bytes(line))


def run(tree_root: Path, games, *, no_update: bool = False, rebuild=(), rebuild_all: bool = False, now=None,
        say=print, checkpoint=no_checkpoint, update=update_with_the_trees_updater,
        backup=backups.make_backup, under_lock: str | None = None) -> int:
    """Run the research job in a tree.

    tree_root: the tree's folder.  games: the games to work, for example ('POWERBALL', 'OZLOTTO').
    no_update: leave the results updater out.  rebuild: method identities ('E_002/RECUR_MEAN_ALL_V1') whose
    results are deleted and made again.  rebuild_all: delete and make again everything.
    now, say, checkpoint, update, backup: see Job (a test passes its own; no test lets the real updater run).
    under_lock: None, or the key of this tree's lock when a command of DEV that installs holds it and started
    this job: the job then works under that lock and leaves it in place.
    Returns the exit code: 0 finished; 1 a game stopped, or a method's calculation, the updater or the backup did
    not finish (the rest is still worked, and what was computed stands); 2 the job itself refused before any
    game (the folder is not the tree its settings say, a working folder is not the tree's own, the tree's lock
    is held or is not the one named by under_lock, an unknown --rebuild name).
    """
    now = now or (lambda: datetime.now(timezone.utc))
    started = now().astimezone().strftime('%Y-%m-%d %H:%M')
    try:
        settings = enter_tree(Path(tree_root))
        say(f'RESEARCH JOB - START - {started} - the {settings.role} tree at {settings.tree_root}')
        say(f'About to work: {", ".join(games)}' + (' (results updater left out: --no-update)' if no_update else '')
            + (f'; rebuilding {", ".join(sorted(rebuild))} (--rebuild)' if rebuild else '')
            + ('; rebuilding everything (--rebuild-all)' if rebuild_all else ''))
        with tree_lock(settings.tree_root, 'research job', started, held_key=under_lock):
            return run_locked(settings, games, no_update, rebuild, rebuild_all, now, say, checkpoint, started,
                              update, backup)
    except (SettingsRefused, LaunchRefused, VariantRefused) as refusal:
        say(f'REFUSED: {refusal}')
        say('RESEARCH JOB - END - refused before any game was worked; nothing was written.')
        return EXIT_REFUSED
    except WorkersNotGone as unproved:
        say(f'RESEARCH JOB - END - {unproved} THE TREE\'S LOCK IS KEPT: no job log line, no backup. When Task '
            f'Manager shows that none of those processes is running, remove the lock file by hand '
            f'(records\\TREE.lock in the tree) and run the same command again.')
        return EXIT_LOCK_KEPT
    except KeyboardInterrupt:
        say('RESEARCH JOB - END - stopped by the owner (Ctrl+C). Every line already written stands; the job\'s '
            'worker processes have ended; no job log line and no backup were made. Run the same command again to '
            'continue from there.')
        return EXIT_STOPPED_BY_OWNER


def back_up_after_the_job(job: Job, started: str) -> None:
    """The job's last step: a backup of the tree, made while the job still holds the lock. If it cannot be made
    the job says so loudly and notes it in the job log; what the job computed stands (scheme section 7)."""
    try:
        path = job.backup(job.settings, 'after job', job.now().astimezone())
    except Exception as fault:                  # a backup that fails must not undo or hide the job's work
        text = f'{type(fault).__name__}: {fault}'
        job.failed.append(f'the backup after the job was not made: {text}')
        job.warn(f'THE BACKUP AFTER THIS JOB WAS NOT MADE ({text}). What the job computed stands. When the cause is '
                 f'put right, make one with Backup.bat.')
        with open(job.settings.tree_root / JOB_LOG, 'ab') as stream:
            stream.write(lists.record_bytes({'started': started, 'note': job.failed[-1]}))
        return
    job.say(f'Backup made: {path}')


def run_locked(settings: TreeSettings, games, no_update: bool, rebuild, rebuild_all: bool, now, say, checkpoint,
               started: str, update, backup) -> int:
    """The job once it holds the job lock: read the methods, settle the engine's fingerprint, then work each
    game. Arguments and result as for run()."""
    tree_root = settings.tree_root
    variants, refused = find_variants(tree_root / METHODS_FOLDER)
    unknown = sorted(set(rebuild) - {variant.identity for variant in variants})
    if unknown:
        raise VariantRefused(f'--rebuild names no method of this tree: {", ".join(unknown)}. Give each as '
                             f'<family>/<variant>, for example E_002/RECUR_MEAN_ALL_V1.')
    job = Job(settings=settings, variants=variants, rebuild=frozenset(rebuild), no_update=no_update, update=update,
              backup=backup, now=now, say=say, checkpoint=checkpoint)
    for name, why in refused:
        job.warn(f'the method folder {name} fails its checks and is passed over: {why}')
        job.failed.append(f'{name}: passed over: {why}')
    settle_infrastructure(job, rebuild_all)
    endings, stopped = [], False
    try:
        with Workers(settings.worker_count, say=say) as job.workers:
            for game_id in games:
                try:
                    endings.append(run_game(job, game_id))
                except GAME_REFUSALS as refusal:
                    stopped = True
                    endings.append(f'{game_id}: STOPPED: {refusal}')
                except Exception as fault:      # anything else: a fault; no line was written for what failed
                    stopped = True
                    endings.append(f'{game_id}: STOPPED by a fault; no line was written for the step that failed. '
                                   f'{type(fault).__name__}: {fault}. Running the job again tries again.')
                    say(traceback.format_exc())
                say(endings[-1])
    except WorkersNotGone:
        raise                                   # the lock is kept (run, tree_lock): nothing more is done
    except PoolFatal as fatal:
        return end_after_worker_failure(job, games, started, endings, fatal)
    how = ('at least one game did not finish' if stopped
           else 'finished, but not cleanly: the updater or a method did not finish' if job.failed else 'finished')
    write_job_log(job, games, started, endings, how)            # before the backup, so that the backup holds it
    back_up_after_the_job(job, started)
    say(f'RESEARCH JOB - END - {job.local_time()} - the {settings.role} tree at {settings.tree_root}')
    for ending in endings:
        say(ending)
    for text in job.rebuilt:
        say(f'REBUILT (said again): {text}')
    for warning in job.warnings:
        say(f'WARNING (said again): {warning}')
    say('A STOP is a STOP: at least one game did not finish; nothing retries by itself.' if stopped
        else 'The job finished, but not cleanly: the results updater, a method or the backup did not finish. See '
             'the warnings above.'
        if job.failed else 'The job finished.')
    return EXIT_GAME_STOPPED if stopped or job.failed else EXIT_FINISHED


def end_after_worker_failure(job: Job, games, started: str, endings: list, fatal: PoolFatal) -> int:
    """The end of a job whose worker processes failed (the design's 6.2 and 6.5): the workers have ended and been
    seen gone; what was written stands; the job log gets its line; no backup is made (the owner's word, entry 660:
    there is no use backing up a broken run)."""
    ending = (f'THE JOB STOPPED: its worker processes failed: {fatal} No more work was handed out; every line '
              f'already written stands; the workers have ended. No backup was made. Running the same command again '
              f'continues from there.')
    endings.append(ending)
    write_job_log(job, games, started, endings, 'stopped: the worker processes failed (pool-fatal)')
    job.say(f'RESEARCH JOB - END - {job.local_time()} - the {job.settings.role} tree at {job.settings.tree_root}')
    for line in endings:
        job.say(line)
    for warning in job.warnings:
        job.say(f'WARNING (said again): {warning}')
    return EXIT_WORKERS_FAILED


def main(arguments, tree_root: Path) -> int:
    """The command line of Run_Research.bat.

    arguments: what the owner typed after the command, for example ['--no-update'].
    tree_root: the tree the launcher lies in.  Returns the exit code of run().
    """
    parser = argparse.ArgumentParser(prog='Run_Research.bat', description='The research job.')
    parser.add_argument('--game', default='BOTH', choices=GAMES + ('BOTH',),
                        help='the game to work (default: BOTH)')
    parser.add_argument('--no-update', action='store_true', help='leave the results updater out')
    parser.add_argument('--rebuild', nargs='+', default=(), metavar='<family>/<variant>',
                        help='delete these methods\' results and make them again')
    parser.add_argument('--rebuild-all', action='store_true', help='delete every result and make it again')
    parser.add_argument('--under-lock', default=None, metavar='<key>',
                        help='given only by the commands of DEV that install: work under the lock they hold')
    chosen = parser.parse_args(arguments)
    return run(tree_root, GAMES if chosen.game == 'BOTH' else (chosen.game,), no_update=chosen.no_update,
               rebuild=tuple(chosen.rebuild), rebuild_all=chosen.rebuild_all, under_lock=chosen.under_lock)
