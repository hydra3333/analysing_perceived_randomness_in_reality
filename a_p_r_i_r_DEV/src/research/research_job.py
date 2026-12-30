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
    infrastructure.backup.backup      the backup at the end of the job
    infrastructure.shared.settings    the tree's role and paths
    infrastructure.shared.tree_lock   enter_tree: the tree's identity and working folders; the tree's lock, kept when a
                                      worker of the job could not be proved to have ended
    reporting.report_job              the reports: loaded at the end of each game's work, so that a fault in it leaves
                                      the forecasts and scores as they are
    research.code_identity            the infrastructure's fingerprint
    research.forecast_engine          forecast_task: one forecast, in a worker or here; view_digest_for: what it was
                                      computed from
    research.game_state               the game's records in memory
    research.method_flags             the small files beside a method: retired, in place since
    research.ov1_ledger               both OV-1 series, and the line on the second one in the job's ending
    research.science_identity         what each game's stored science was made from, written at the end of its work
    research.scoring                  score_content: one score
    research.variant_folders          find_variants, load_method: the methods in the tree
    research.variant_lists            the list files
    research.work_pool                the job's own worker processes (the multiprocessing design, RAT-140, Part A)
    updater.results_updater           the results updater: loaded only when a job fetches (never with --no-update)

What uses it
    src/research_command.py (the program behind Run_Research.bat), and the tests.
"""
from __future__ import annotations

import argparse
import math
import os
import platform
import re
import secrets
import shutil
import traceback
from collections import Counter
from dataclasses import dataclass, field
from datetime import datetime, timezone
from importlib import metadata
from pathlib import Path

from _common.game_profiles import get_profile
from infrastructure.backup import backup as backups
from infrastructure.shared.settings import SettingsRefused, TreeSettings, pc_name
from infrastructure.shared.tree_lock import EXIT_LOCK_KEPT, LaunchRefused, Unproved, enter_tree, tree_lock
from research import code_identity, method_flags, ov1_ledger, science_identity
from research import processor_layout
from research import variant_lists as lists
from research.forecast_engine import (ANSWER, FORECAST, FORECAST_REPLY_SCHEMA, INSUFFICIENT_HISTORY, METHOD_FAILED,
                                      NO_FORECAST, NOT_LOADED, RAISED, content_digest, snapshot_token,
                                      view_digest_for)
from research.game_state import (MAIN_BARREL, NEW_VERSION_REASONS, GameRecords, VariantState,
                                 lists_of_variants_not_installed, load_variant_state, summarise_target_line)
from research.look_first import StoredWorkUnreachable, Unreachable, bytes_if_there, look, unreachable_under
from research.reader import ResultsRefused, results_on_file
from research.scoring import score_content
from research.variant_folders import VariantRefused, find_variants, load_method
from research.windows_text import say_line
from research.work_pool import MOST_WORKERS, PoolFatal, Task, Workers, WorkersNotGone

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
# ended, and the tree's lock is kept (EXIT_LOCK_KEPT, infrastructure/shared/tree_lock.py, which an install or a copy
# also reads).
EXIT_FINISHED, EXIT_GAME_STOPPED, EXIT_REFUSED, EXIT_WORKERS_FAILED, EXIT_STOPPED_BY_OWNER = 0, 1, 2, 3, 4
# How many of a game's slowest methods are named at the end of its work.
SLOWEST_SHOWN = 5
# The stops of one game that are understood: said in one line, with no traceback.
GAME_REFUSALS = (ResultsRefused, LaunchRefused, StoredWorkUnreachable)


class StoppedLate(KeyboardInterrupt):
    """The owner's Ctrl+C after the games' work had finished: its one argument says what was then already done
    (the job log line, the backup), so that the job's last line is true."""


def no_checkpoint(label: str) -> None:
    """The checkpoint of an ordinary job: nothing. A test passes its own, to stop the job between two writes."""


@dataclass
class Job:
    """What one run of the job knows that is the same for every game.

    settings: the tree's settings.  variants: the methods in the tree.
    rebuild: the identities --rebuild names (empty if none).  no_update: True to leave the updater out.
    update: called with (tree root, game) to fetch new official results; see update_with_the_trees_updater.
    fetching_stopped: True once the website has stopped the updater in this job; nothing more is fetched then.
    backup: called with (settings, why, the time) to make the backup at the job's end; see
    infrastructure/backup/backup.py.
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
    placement: dict = field(default_factory=dict)
    unproved: object = None
    findings: dict = field(default_factory=dict)

    def warn(self, text: str, kind: str = '') -> None:
        """Say a warning now and keep it to be said again at the end of the job. kind: its numbered kind, for
        example 'W3' (S8 v0.5 section 1), or '' for one of no numbered kind."""
        self.warnings.append(f'{kind}: {text}' if kind else text)
        self.say(f'WARNING{" " + kind if kind else ""}: {text}')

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
        """Where a line is computed, for its envelope, for example {'role': 'PROD', 'tree_root': 'G:\\...', 'pc':
        'I5-4670'}. The PC was added by the integrated design (S3 v0.5 section 5, RAT-163); older lines without it
        are read as they are ("PC not recorded"), and a line copied with data keeps the PC it was computed on."""
        return {'role': self.settings.role, 'tree_root': str(self.settings.tree_root), 'pc': pc_name()}

    def method_of(self, variant):
        """A method's imported method.py, imported once in a job."""
        if variant.identity not in self.methods:
            self.methods[variant.identity] = load_method(variant)
        return self.methods[variant.identity]

    def in_scope(self, records: GameRecords) -> list:
        """The methods of a game this job still computes for: those whose calculation has not failed in it."""
        return [state for state in records.workable if state.failed is None]


def update_with_the_trees_updater(tree_root: Path, game_id: str) -> list:
    """Fetch new official results for one game into the tree with the tree's own updater, with its default
    window, browser and pause. The updater is loaded here and nowhere else in the engine: a job with
    --no-update loads nothing of it. Returns what the updater did, one dict a game (a repair's carries its
    warning W1, which the job says again at its end); raises whatever the updater raises when it does not
    finish."""
    from updater import results_updater
    results = []
    results_updater.cmd_update(Path(tree_root), [game_id], results_updater.DEFAULT_MONTHS_BACK, 'chrome',
                               results_updater.MIN_PAUSE_SECONDS, results=results)
    return results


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
        done = job.update(job.settings.tree_root, game_id)
        for result in done or []:
            if isinstance(result, dict) and result.get('repair_warning'):
                job.warnings.append(result['repair_warning'])     # said once by the updater; again at the end
    except Exception as fault:                  # whatever stopped the updater must not stop the research
        text = f'{type(fault).__name__}: {fault}'
        job.failed.append(f'{game_id}: the results updater did not finish normally: {text}')
        job.fetching_stopped = type(fault).__name__ in WEBSITE_STOPS
        job.warn(f'{game_id}: THE RESULTS UPDATER DID NOT FINISH NORMALLY ({text}). The job goes on with the '
                 f'accepted results on file for {game_id}.'
                 + (' The website stopped it: nothing more is fetched in this job, for either game.'
                    if job.fetching_stopped else '')
                 + ' To try again: run the job again, or Run_Results_Updater.bat by itself.', 'W5')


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
    why, with_results = whole_tree_rebuild(tree_root, rebuild_all)      # first: it refuses what cannot be read
    current = code_identity.infrastructure_fingerprint(tree_root)
    stored = code_identity.stored_fingerprint(tree_root)
    research = tree_root / lists.RESEARCH_FOLDER
    if why is not None:
        for game_id in GAMES:
            science_identity.remove_identity(tree_root, game_id)   # a game's record goes with the work it describes
            for folder in (lists.VARIANTS_FOLDER, 'ov1'):          # never the reports: they are the reporting part's
                if (research / game_id / folder).is_dir():
                    shutil.rmtree(research / game_id / folder)
        job.note_rebuild(f'everything, in both games ({len(with_results)} stored method results deleted): {why}. '
                         f'A game this job does not work is filled again by the next job that works it.')
    if stored != current:
        code_identity.store_fingerprint(tree_root, current)


def whole_tree_rebuild(tree_root: Path, rebuild_all: bool) -> tuple:
    """Whether the whole tree's stored work is to be deleted (S3 step 3), and why: (why or None, the stored method
    results found). Writes nothing. Refuses the job (StoredWorkUnreachable) if a file of the engine, its marker, or a
    folder of stored method results, is there but cannot be reached: a file that cannot be read is never taken for one
    that is not there (the reviewer's B2-B04)."""
    research = tree_root / lists.RESEARCH_FOLDER

    def cannot_know(fault) -> StoredWorkUnreachable:
        return StoredWorkUnreachable(
            f'{fault}: whether the whole tree\'s stored work is to be deleted cannot be known. Nothing was deleted, '
            f'no game was worked and the engine\'s marker is left as it is. Put the drive or its permissions right, '
            f'then run again.')
    try:
        current = code_identity.infrastructure_fingerprint(tree_root)
        bytes_if_there(research / code_identity.STORED_NAME)  # read only to tell "cannot be reached" from "none"
    except (Unreachable, OSError) as fault:
        raise cannot_know(fault) from None
    stored = code_identity.stored_fingerprint(tree_root)
    if stored == current and not rebuild_all:   # nothing global: an ordinary job looks only at its own games
        return None, []
    try:
        with_results = [folder for game_id in GAMES for folder in method_folders(research / game_id)]
        series_held = any(is_there(research / game_id / 'ov1') for game_id in GAMES)   # OV-1 alone is stored work
    except OSError as fault:
        raise cannot_know(fault) from None
    why = ('--rebuild-all was given' if rebuild_all
           else 'the engine is not the one these results were made with' if stored is not None
           else 'nothing says which engine made these results' if with_results or series_held else None)
    return why, with_results


def is_there(path: Path) -> bool:
    """Whether anything is at a path. Raises OSError if it cannot be known (never taken for "not there")."""
    try:
        os.lstat(path)
    except FileNotFoundError:
        return False
    return True


def method_folders(game_folder: Path) -> list:
    """The folders of stored method results of one game (<game>/variants/<family>/<variant>), sorted; [] if there
    are none. Raises OSError if a folder that is there cannot be listed."""
    found = []
    try:
        families = sorted(os.scandir(game_folder / lists.VARIANTS_FOLDER), key=lambda entry: entry.name)
    except FileNotFoundError:
        return []
    for family in families:
        if family.is_dir(follow_symlinks=False):
            found += sorted(Path(entry.path) for entry in os.scandir(family.path)
                            if entry.is_dir(follow_symlinks=False))
    return found


def look_before_change(job: Job, games, rebuild_all: bool) -> None:
    """S3 step 2: before anything is changed, look at every game whose stored work this job may change or delete
    (the games it works; both when the whole tree's work is to be deleted), keep the findings, and say the notices
    (W3) and information. Refuses the whole job (StoredWorkUnreachable) if the whole tree's work is to be deleted and
    a file of either game cannot be reached: nothing is deleted, no game is worked, the engine's marker is left."""
    tree_root = job.settings.tree_root
    whole, _ = whole_tree_rebuild(tree_root, rebuild_all)
    for game_id in (GAMES if whole else games):
        findings = job.findings[game_id] = look(tree_root, game_id, job.variants)
        if whole:                           # every file to be deleted is read first, foreign methods' included
            for folder in (lists.VARIANTS_FOLDER, 'ov1'):
                findings.unreachable += unreachable_under(tree_root / lists.RESEARCH_FOLDER / game_id / folder)
            findings.unreachable[:] = list(dict.fromkeys(findings.unreachable))
    blocked = [findings for findings in job.findings.values() if findings.unreachable]
    if whole and blocked:
        raise StoredWorkUnreachable(
            f'the whole tree\'s stored work is to be deleted ({whole}), but {"; ".join(f.refusal() for f in blocked)} '
            f'So that old work is never left under a new engine\'s marker, nothing was deleted, no game was worked '
            f'and the engine\'s marker is left as it is.')
    for findings in job.findings.values():
        if whole:                                           # deleted on purpose: never reported as changed outside
            findings.changed.clear()
        for line in findings.information:
            job.say(line)
        for line in findings.notices:
            job.warn(line, 'W3')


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
                 f'once the file can be written.', 'W3')
        return
    if why == method_flags.WRITTEN_UNREADABLE:
        job.warn(f'{game_id}: {variant.identity}: its {method_flags.IN_PLACE_NAME} could not be read and was '
                 f'written afresh: it now counts in the second OV-1 series from draw {last_draw + 1}.', 'W3')


def open_game(job: Job, game_id: str) -> GameRecords:
    """Read one game: the results, the methods' small files and lists; delete what is out of date.

    Returns the game's records in memory. Stops the game (ResultsRefused) only if the results on file cannot be
    read. A method whose I_AM_RETIRED cannot be read is reported and passed over (whether it is retired must be
    known); its IN_PLACE_SINCE is bookkeeping and never stops it.

    The game's science identity is removed here, as soon as the results have been read and before anything of
    the game's stored science is changed; it is written again only when all is done. If the results cannot be
    read the identity stays: it is then the evidence that this tree has worked the game, which the results
    updater looks for before it would fill a tree from nothing (RAT-157 section 2.8). Leaving it is safe: the
    reports read the results before they look at the identity, and refuse when the results cannot be read.
    """
    tree_root = job.settings.tree_root
    results = results_on_file(tree_root, game_id)
    science_identity.remove_identity(tree_root, game_id)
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
            job.warn(f'{game_id}: {variant.identity} is passed over, its work kept as it is: {fault}. Put the file '
                     f'right by hand, or settle it with Retire_Method.bat or Reinstate_Method.bat.', 'W3')
            job.failed.append(f'{game_id}: {variant.identity}: passed over: {fault}')
            continue
        state, stale = load_variant_state(tree_root, game_id, variant, status)
        changed = job.findings[game_id].changed.get(variant.identity) if game_id in job.findings else None
        if changed and not stale and variant.identity not in job.rebuild:
            stale = f'its {" and ".join(changed)} list{"s were" if len(changed) > 1 else " was"} changed outside a job'
            job.warn(f'{game_id}: {variant.identity}: {stale} (it differs from the last record): its work for this '
                     f'game is made again whole.', 'W2')
        elif variant.identity in job.rebuild and (state.targets or stale):
            stale = '--rebuild names it'
        elif stale and not stale.startswith(NEW_VERSION_REASONS):     # a list that could not be used: one W2
            job.warn(f'{game_id}: {variant.identity}: {stale}: its work for this game is made again whole.', 'W2')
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
        job.say(f'{game_id}: stored results of {identity} are left alone: this tree has no software for it. They '
                f'count in no report and in neither OV-1 series.')
    return records


# A SHA-256 as the lines hold it.
DIGEST_PATTERN = re.compile('[0-9a-f]{64}')
# The keys of a TARGET line's content, and of each barrel of a FORECAST (forecast_engine.compute_target).
TARGET_KEYS = ('game', 'family', 'variant', 'target', 'permitted_view_digest', 'configuration', 'seed', 'status')
BARREL_KEYS = ('label_low', 'label_high', 'selected_count', 'scores', 'ranking', 'top', 'worst')


def exact(value, kind: type, expected) -> bool:
    """True if value is exactly of the type kind (no subclass: True is not 1) and equal to expected."""
    return type(value) is kind and value == expected


def proper_seconds(seconds) -> bool:
    """True if a calculation's time is a finite float of zero or more (what forecast_task gives)."""
    return type(seconds) is float and math.isfinite(seconds) and seconds >= 0


def target_content_fault(content, detail, game_id: str, variant, draw: int) -> str:
    """'' if a worker's answer has the shape of this method's TARGET-line content for this draw, as
    forecast_engine.compute_target makes it, else what is wrong. The shape only: the readout in the worker
    remains the authority on the figures. It is checked before anything is written."""
    if type(content) is not dict or any(type(key) is not str for key in content):
        return 'it is not a record of named fields'
    status = content.get('status')
    expected = set(TARGET_KEYS) | ({'barrels'} if type(status) is str and status == FORECAST else {'reason'})
    if set(content) != expected:
        return 'its fields are not those of a TARGET line'
    if (type(content['game']) is not str or type(content['family']) is not str or type(content['variant']) is not str
            or type(content['target']) is not int
            or (content['game'], content['family'], content['variant'], content['target'])
            != (game_id, variant.family, variant.variant, draw)):
        return 'it is for another game, method or draw'
    digest = content['permitted_view_digest']
    if type(digest) is not str or not DIGEST_PATTERN.fullmatch(digest):
        return 'its permitted-view digest is not a digest'
    configuration = content['configuration']
    if (type(configuration) is not dict or set(configuration) != {'variant_fingerprint'}
            or not exact(configuration['variant_fingerprint'], str, variant.fingerprint)):
        return 'it names another configuration of the method'
    if content['seed'] is not None:
        return 'it has a seed'
    if type(status) is not str:
        return 'its status is not text'
    if status == NO_FORECAST:
        if type(content['reason']) is not str or content['reason'] not in (INSUFFICIENT_HISTORY, METHOD_FAILED):
            return 'a NO_FORECAST without one of its two reasons'
        if (detail is None) != (content['reason'] == INSUFFICIENT_HISTORY) or not (
                detail is None or type(detail) is str):
            return 'its detail does not go with its reason'
    elif status == FORECAST:
        if detail is not None:
            return 'a FORECAST with a detail'
        why = barrels_fault(content['barrels'], game_id)
        if why:
            return why
    else:
        return 'it is neither a FORECAST nor a NO_FORECAST'
    try:
        content_digest(content)
    except Exception as fault:
        return f'it cannot be written as a line ({type(fault).__name__})'
    return ''


def barrels_fault(barrels, game_id: str) -> str:
    """'' if a FORECAST's barrels are the game's barrels, each with its fields and lengths, else what is wrong."""
    profile = get_profile(game_id)
    if (type(barrels) is not dict or any(type(key) is not str for key in barrels)
            or set(barrels) != {barrel.barrel_id for barrel in profile.barrels}):
        return 'its barrels are not the game\'s'
    for barrel in profile.barrels:
        record = barrels[barrel.barrel_id]
        if type(record) is not dict or any(type(key) is not str for key in record) or set(record) != set(BARREL_KEYS):
            return f'barrel {barrel.barrel_id} has not its fields'
        numbers = list(range(barrel.low, barrel.high + 1))
        if any(type(record[key]) is not int for key in ('label_low', 'label_high', 'selected_count')) or (
                record['label_low'], record['label_high'], record['selected_count']) != (
                barrel.low, barrel.high, barrel.selected):
            return f'barrel {barrel.barrel_id} has another range or count'
        scores, ranking = record['scores'], record['ranking']
        if (type(scores) is not list or len(scores) != len(numbers)
                or any(type(score) not in (int, float) for score in scores)):
            return f'barrel {barrel.barrel_id} has not one score for each number'
        if (type(ranking) is not list or any(type(number) is not int for number in ranking)
                or sorted(ranking) != numbers):
            return f'barrel {barrel.barrel_id} has not a ranking of its numbers'
        top, worst = record['top'], record['worst']
        if (type(top) is not list or type(worst) is not list
                or any(type(number) is not int for number in top + worst)
                or top != ranking[:barrel.selected] or worst != list(reversed(ranking))[:barrel.selected]):
            return f'barrel {barrel.barrel_id} has a TOP or WORST that is not its ranking\'s'
    return ''


class ForecastFeed:
    """The forecasts of one game, calculated by the job's workers a little ahead and handed to append_forecasts one
    at a time, in the order a one-process job computes them (the design's 1.7 and 2.3).

    The tasks are made lazily, draw by draw and, within a draw, in the order of job.in_scope: a method is due at a
    draw when its next target is at or below it and it is not retired there, on the assumption that its earlier
    lines get written. What is really written is decided when the answer is used (append_forecasts), from the live
    state; an answer no longer wanted is dropped. The parent loads each method itself when it makes its first task
    (job.method_of); a method it cannot load gets no task, and its failure is reported at its first due draw.
    How far ahead it calculates is limited only by the workers' own bound (four tasks a worker, research/work_pool.py).
    The design's window of eight draws was dropped by the owner (entry 674): with that bound it added nothing.

    The design's 1.6 asks each task and reply to carry the phase, the game, the snapshot token, a task number and
    a schema number: the task number is work_pool's (checked there); the phase is the task's function
    (forecast_task); the reply carries the schema, the method, the target and the token, which names the game, the
    results' version, draws and digest and a word made for this share (forecast_engine.snapshot_token), and every
    one is checked here (check_reply).
    """
    # The function each task runs. Only the tests change it, to plant a malformed reply.
    TASK = ('research.forecast_engine', 'forecast_task')

    def __init__(self, job: Job, records: GameRecords, lowest: int):
        """job, records: the job and the game.  lowest: the first draw the game's loop works."""
        self.job, self.records = job, records
        results = records.results
        self.not_loaded = {}                    # identity: (the fault's text, its traceback text)
        self.answers = {}                       # (identity, draw): (task, reply), taken and not yet used
        self.token = snapshot_token(results, secrets.token_hex(6))      # a word of its own for each share
        self.timing = job.timings.setdefault(records.game_id, {'methods': {}, 'dropped': [0, 0.0]})
        job.workers.share(self.token, results)
        self.stream = job.workers.run(self._tasks(lowest, results.last_draw + 1), f'{records.game_id} forecasts')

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
                yield Task(*self.TASK, (variant, draw, self.token), f'{variant.identity} draw {draw}')

    def answer_for(self, state: VariantState, draw: int) -> tuple:
        """The calculation of one method's forecast for one draw, checked (the design's 2.4).

        Returns ('answer', content, detail) or ('failed', the fault's text, its traceback text). Raises PoolFatal
        if the workers failed (check_reply).
        """
        variant = state.variant
        key = (variant.identity, draw)
        while key not in self.answers:
            if variant.identity in self.not_loaded:     # found when its first task was to be made
                return ('failed',) + self.not_loaded[variant.identity]
            try:
                task, reply = next(self.stream)
            except StopIteration:
                if variant.identity in self.not_loaded:
                    return ('failed',) + self.not_loaded[variant.identity]
                raise RuntimeError(f'{self.records.game_id}: {variant.identity}: no task was made for draw '
                                   f'{draw}') from None
            self.answers[(task.args[0].identity, task.args[1])] = (task, reply)
        task, reply = self.answers.pop(key)
        self._drop_unused(draw)
        value = self.check_reply(reply, variant, draw)
        self._time(variant.identity, value['seconds'])
        if value['kind'] == RAISED:
            return 'failed', value['error'], value['trace']
        return 'answer', value['content'], value['detail']

    def check_reply(self, reply, variant, draw: int) -> dict:
        """Check a reply before anything of it is used or written: the task ran; the reply is a forecast reply of
        this schema, for this method, draw and snapshot, of a known kind; the method was loaded from the same files
        as the job's; the time is a finite number of seconds; and an answer's content is this game's, method's and
        draw's TARGET content, made from the draws before it on file here (at more than one worker: at one, the
        job computed it itself from the same results). Returns the reply's value. Anything else is a failure of
        the workers, not of the method: PoolFatal (the design's 1.6, 2.4 and 6.2)."""
        where = f'{self.records.game_id}: {variant.identity}, draw {draw}'

        def refuse(why: str):
            raise PoolFatal(f'{where}: {why}')
        if not reply.ok:
            refuse(f'the worker could not run its task ({reply.error_type}: {reply.error_text}).')
        value = reply.value
        if type(value) is not dict:
            refuse('the worker\'s reply is not a forecast reply.')
        if any(type(key) is not str for key in value):
            refuse('the worker\'s reply is not a forecast reply.')
        if not (exact(value.get('schema'), int, FORECAST_REPLY_SCHEMA)
                and type(value.get('kind')) is str and value['kind'] in (ANSWER, RAISED, NOT_LOADED)):
            refuse('the worker\'s reply is of an unknown schema or kind.')
        if not (exact(value.get('identity'), str, variant.identity) and exact(value.get('target'), int, draw)
                and exact(value.get('token'), str, self.token)):
            refuse('the worker\'s reply is for another method, draw or snapshot.')
        if value['kind'] == NOT_LOADED:
            refuse(f'a worker could not load the method that the job loaded ({str(value.get("error"))[:200]}).')
        if not exact(value.get('fingerprint'), str, variant.fingerprint):
            refuse(f'a worker loaded other files of the method than the job found (not {variant.fingerprint}).')
        if not proper_seconds(value.get('seconds')):
            refuse('the worker\'s reply gives no proper calculation time.')
        if value['kind'] == RAISED:
            if type(value.get('error')) is not str or type(value.get('trace')) is not str:
                refuse('the worker\'s report of a failed calculation is not well formed.')
            return value
        if 'detail' not in value or 'content' not in value:
            refuse('the worker\'s answer is not well formed.')
        content, detail = value['content'], value['detail']
        why = target_content_fault(content, detail, self.records.game_id, variant, draw)
        if why:
            refuse(f'the answer is not a TARGET line\'s content for it: {why}.')
        if (not self.job.workers.inline
                and content['permitted_view_digest'] != view_digest_for(variant, self.records.results, draw)):
            refuse(f'the answer was not computed from the draws before {draw} on file here.')
        return value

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
        """Count an answer received and not used (its scientific content is not looked at; a time that is not a
        proper one is left out)."""
        value = reply.value if reply.ok else None
        if type(value) is dict and proper_seconds(value.get('seconds')):
            self.timing['dropped'][0] += 1
            self.timing['dropped'][1] += value['seconds']

    def close(self) -> None:
        """End the game's forecasts: give up what was calculated ahead and not used, and forget the results."""
        self.stream.close()
        for _, reply in self.answers.values():
            self._dropped(reply)
        self.answers.clear()
        self.job.workers.drop(self.token)


def whole_job_stop(pending) -> bool:
    """True if an exception on its way stops the whole job (the owner's Ctrl+C, a failure of the workers,
    WorkersNotGone, or anything else that is not an ordinary Exception); False for an ordinary fault, which stops
    only the game, or for nothing."""
    return pending is not None and not isinstance(pending, Exception)


def sync_touched(job: Job, touched: list, pending: BaseException | None) -> None:
    """Make durable every list a loop appended to, trying every one, whatever happens on the way.

    pending: the exception already on its way out of the loop, or None. Afterwards:
      - a whole-job stop on its way (whole_job_stop) goes on unchanged: a further Ctrl+C here is ignored (the
        design's 6.3), and a failing sync is only said;
      - otherwise, a Ctrl+C here is the owner's first stop: every list is still tried, then it is raised, and it
        stops the whole job, also when an ordinary fault was on its way;
      - otherwise the ordinary fault on its way goes on, and failing syncs are only said; with nothing on its way,
        the first failing sync is raised, an ordinary fault of the game, as before.
    A list whose sync was cut short by a Ctrl+C is tried once more; a list whose sync failed or was cut short twice
    is said ("may not be on the disk yet"), never claimed durable.
    """
    failures, pressed = [], None
    for listed in touched:
        for attempt in (1, 2):
            try:
                lists.sync_list(listed)
                break
            except KeyboardInterrupt as stop:
                pressed = pressed or stop
                if attempt == 2:
                    failures.append((listed, stop))
            except Exception as fault:
                failures.append((listed, fault))
                break
    if failures and pending is None and pressed is None:
        raise failures[0][1]
    for listed, fault in failures:
        try:
            job.warn(f'{listed.path}: its last lines may not be on the disk yet ({type(fault).__name__}: {fault}). '
                     f'The next job reads the file as it is and completes it.', 'W5')
        except KeyboardInterrupt as stop:
            pressed = pressed or stop
        except Exception:
            pass
    if pressed is not None and not whole_job_stop(pending):
        raise pressed from pending


def append_forecasts(job: Job, records: GameRecords, draw: int, feed: ForecastFeed) -> None:
    """Write the TARGET line for a draw for every method that is due one.

    A method is due one when the draw is its next target and it is not retired from a draw at or below it. Its
    calculation comes from the feed, in this order, one at a time. The lists appended to are made durable before
    this returns, also when it is interrupted (sync_touched). A method whose calculation raised anything but its
    declared failure writes no line: it is reported, and passed over for the rest of this job in this game.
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
                         f'again.', 'W5')
                job.say(outcome[2])
                continue
            _, content, detail = outcome
            if state.forecasts is None:
                path = lists.variant_list_paths(records.tree_root, game_id, variant.family, variant.variant)[0]
                state.forecasts = lists.create_list(path, lists.make_header(
                    lists.FORECASTS_KIND, game_id, variant.family, variant.variant, variant.fingerprint,
                    state.first_target))
            lists.cut_torn_tail(state.forecasts)
            if state.forecasts not in touched:
                touched.append(state.forecasts)     # before the line, so that a stop part way still syncs it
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
            job.counts[game_id]['forecasts'] += 1
            job.checkpoint('forecast line written')
    except BaseException as pending:
        sync_touched(job, touched, pending)
        raise
    sync_touched(job, touched, None)


def append_scores(job: Job, records: GameRecords, draw: int) -> None:
    """Write the score line for a draw for every method whose FORECAST for it is not scored: never for a method
    retired from a draw at or below it. The lists appended to are made durable before this returns, also when it
    is interrupted (sync_touched)."""
    game_id, results, touched = records.game_id, records.results, []
    try:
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
            if state.scores not in touched:
                touched.append(state.scores)        # before the line, so that a stop part way still syncs it
            envelope = {'results_version': results.version, 'results_sha256': results.sha256,
                        'computed_in': job.computed_in(), 'time': job.utc_time()}
            lists.append_line(state.scores, {'line': lists.SCORE_LINE, 'content': content, 'envelope': envelope})
            state.score_contents[draw] = content
            state.scores.lines = []
            job.counts[game_id]['scores'] += 1
            job.checkpoint('score line written')
    except BaseException as pending:
        sync_touched(job, touched, pending)
        raise
    sync_touched(job, touched, None)


def complete_draw(job: Job, records: GameRecords, draw: int, feed: ForecastFeed) -> None:
    """Do everything that is due for one draw: forecast lines, then score lines. Each part is skipped if already
    done. For a draw whose result is not on file only the forecasts are made."""
    append_forecasts(job, records, draw, feed)
    if draw <= records.results.last_draw:
        append_scores(job, records, draw)


def make_series(job: Job, records: GameRecords) -> list:
    """Make both OV-1 series again from the records as they now stand and write them. Returns the exploratory
    series' lines (the second series is kept in records.ledger_lines, with records.blocked). Each draw's exact
    factor table is made by the job's workers (ov1_ledger.series_lines; the design's Part B)."""
    game_id, last_draw = records.game_id, records.results.last_draw
    main_drawn = {draw: records.outcome_of(draw)[MAIN_BARREL]
                  for state in records.states for draw in state.score_contents if draw <= last_draw}
    timing = job.timings.setdefault(game_id, {'methods': {}, 'dropped': [0, 0.0]}).setdefault(
        'ov1', {'exploratory': ov1_ledger.new_timing(), 'prevailing': ov1_ledger.new_timing()})
    exploratory = ov1_ledger.exploratory_series(game_id, records.states, main_drawn, last_draw, job.workers,
                                                timing['exploratory'])
    records.ledger_lines, records.blocked = ov1_ledger.prevailing_series(
        game_id, records.states, lambda draw: records.outcome_of(draw)[MAIN_BARREL], last_draw, job.workers,
        timing['prevailing'])
    say_ov1_time(job, game_id, timing)
    if records.blocked:
        job.warn(f'{game_id}: the second OV-1 series stops early: {records.blocked}', 'W5')
        job.failed.append(f'{game_id}: the second OV-1 series stops early: {records.blocked}')
    job.counts[game_id]['series files'] += ov1_ledger.write_series(records.tree_root, game_id, records.ledger_lines,
                                                                   exploratory)
    return exploratory


def start_the_reporting_part(job: Job, records: GameRecords, exploratory: list) -> None:
    """The last step of a game's work: the reporting part makes its reports from the records the job holds. A
    fault in it is said loudly and counted (the job then ends "not cleanly"); the forecasts and scores it was
    given stand, and Run_Reports.bat makes the reports when the cause is put right.

    The fair-law walks and the ranking draws received are timed in dicts the job keeps (S4-C02, S5): said and
    logged when the reports are made or fail in the ordinary way; only kept for the job log when the workers fail
    (the job then stops; an owner's stop writes no log)."""
    game_id, written = records.game_id, job.counts[records.game_id]
    walk_timing = draw_timing = None
    try:
        from reporting import fair_laws, report_job
        walk_timing, draw_timing = fair_laws.new_walk_timing(), report_job.new_draw_timing()
        counts = report_job.make_reports(records, exploratory, job.local_time(), workers=job.workers,
                                         walk_timing=walk_timing, draw_timing=draw_timing)
    except Exception as fault:              # a report that fails must not undo or hide the science
        if type(fault).__name__ == 'ReportsIncomplete':          # what was made is counted and its notes said
            written['report files'] += fault.counts['report files']
            say_report_notes(job, game_id, fault.counts.notes)
        text = f'{type(fault).__name__}: {fault}'
        job.failed.append(f'{game_id}: the reports were not made: {text}')
        job.warn(f'{game_id}: THE REPORTS WERE NOT MADE ({text}). The forecasts, scores and both OV-1 series '
                 f'stand. When the cause is put right, run Run_Reports.bat.', 'W5')
        if walk_timing is not None:
            say_report_times(job, game_id, walk_timing, draw_timing)
        return
    except BaseException:                   # the workers failed or the owner stopped: keep what was received
        if walk_timing is not None:
            keep_report_times(job, game_id, walk_timing, draw_timing)
        raise
    written['report files'] += counts['report files']
    say_report_notes(job, game_id, counts.notes)
    say_report_times(job, game_id, walk_timing, draw_timing)
    if counts['reports removed']:
        job.say(f'{game_id}: {counts["reports removed"]} report files that the records no longer give were removed')


def say_report_notes(job: Job, game_id: str, notes) -> None:
    """Say the reports' notes in the job, as Run_Reports.bat says them: a numbered warning (W4) as the job's own
    warning, said at once and again at the end; any other note as information (the reviewer's B2-B06). A game with
    no stored work before this job is on its first run: "no earlier reports were found" is then information."""
    from reporting.report_job import NOTHING_EARLIER, RECORD_MISSING
    findings = job.findings.get(game_id)
    first_run = findings is not None and not findings.earlier_work
    for note in notes:
        kind, _, text = note.partition(': ')
        if kind.startswith('WARNING W') and text and not (first_run and NOTHING_EARLIER in text
                                                          and RECORD_MISSING in text):
            job.warn(text, kind[len('WARNING '):])
        else:
            job.say(text if kind.startswith('WARNING W') and text else note)


def run_game(job: Job, game_id: str) -> str:
    """The whole job for one game: read, delete what is out of date, fill and catch up, make both series, note
    what the stored science was made from, and start the reporting part.

    Returns the one line that says how the game finished. A fault passes through as an exception; whatever was
    written before it stays, and the same command continues from there.
    """
    job.counts[game_id] = Counter()
    findings = job.findings.get(game_id)
    if findings is not None and findings.unreachable:   # the true stop of S3 step 2: nothing of the game is changed
        raise StoredWorkUnreachable(findings.refusal())
    fetch_new_results(job, game_id)
    records = open_game(job, game_id)       # removes the game's science identity once the results are read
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


def keep_report_times(job: Job, game_id: str, walk_timing: dict, draw_timing: dict) -> None:
    """Keep a game's report times for the job log: the fair-law walks received (fair_laws.new_walk_timing's dict)
    and the ranking draws received (report_job.new_draw_timing's)."""
    timing = job.timings.setdefault(game_id, {'methods': {}, 'dropped': [0, 0.0]})
    timing['fair_laws'] = {'walks': walk_timing['walks'], 'seconds': walk_timing['seconds'],
                           'longest': walk_timing['longest']}
    timing['report_draws'] = {'draws': draw_timing['draws'], 'seconds': draw_timing['seconds'],
                              'longest': draw_timing['longest'], 'longest_draw': draw_timing['longest_draw']}


def say_report_times(job: Job, game_id: str, walk_timing: dict, draw_timing: dict) -> None:
    """Say how long the reports' fair-law walks (MR1's and MR12's tails, two roundings each) and ranking draws took
    in a game: those received, measured where each ran, summed; not the job's elapsed time. Kept for the job log.
    A line is said only for work received (no ranking report was made, or none needed a walk)."""
    keep_report_times(job, game_id, walk_timing, draw_timing)
    if walk_timing['walks']:
        job.say(f'{game_id}: the fair-law walks\' calculation time, for the walks received, summed where they ran '
                f'(not the job\'s elapsed time): {walk_timing["walks"]} walks, {walk_timing["seconds"]:.1f} s '
                f'(longest {walk_timing["longest"]:.1f} s).')
    if draw_timing['draws']:
        job.say(f'{game_id}: the ranking reports\' calculation time, for the draws received, summed where they were '
                f'made (not the job\'s elapsed time): {draw_timing["draws"]} draws, {draw_timing["seconds"]:.1f} s '
                f'(longest {draw_timing["longest"]:.1f} s, draw {draw_timing["longest_draw"]}).')


def say_ov1_time(job: Job, game_id: str, timing: dict) -> None:
    """Say how long the OV-1 factor tables took in a game, for each series: the tables accepted (each made into a
    line), measured where each ran (a worker, or the job itself at one worker), summed; not the job's elapsed time,
    and not work handed out and never used. Nothing is said if no table was accepted."""
    parts = [f'{which} {figures["draws"]} tables, {figures["seconds"]:.1f} s (longest {figures["longest"]:.2f} s, '
             f'draw {figures["longest_draw"]})' for which, figures in timing.items() if figures['draws']]
    if parts:
        job.say(f'{game_id}: the OV-1 factor tables\' calculation time, for the tables accepted, summed where they '
                f'ran (not the job\'s elapsed time): ' + '; '.join(parts) + '.')


def say_method_time(job: Job, game_id: str) -> None:
    """Say how long the methods' calculations took in a game, slowest first: measured where each ran (a worker, or
    the job itself at one worker), summed over the calls. It is not the job's elapsed time, nor the time of the
    processors: with several workers the sum is larger than the time that passed. Nothing is said if nothing was
    calculated."""
    timing = job.timings.get(game_id)
    if not timing or not timing.get('methods'):
        return
    figures = timing['methods']
    count = sum(figure[0] for figure in figures.values())
    total = sum(figure[1] for figure in figures.values())
    slowest = sorted(figures.items(), key=lambda item: (-item[1][1], item[0]))[:SLOWEST_SHOWN]
    named = '; '.join(f'{identity} {seconds:.1f} s for {made} calls (mean {seconds / made:.3f} s, longest '
                      f'{longest:.2f} s)' for identity, (made, seconds, longest) in slowest)
    dropped = timing['dropped']
    job.say(f'{game_id}: the methods\' calculation time, summed over the calls where they ran (not the job\'s '
            f'elapsed time): {count} calculations (forecasts, NO_FORECASTs and failures), {total:.1f} s. Slowest: '
            f'{named}.'
            + (f' Calculated ahead and seen not to be used: at least {dropped[0]}, {dropped[1]:.1f} s (a lower '
               f'bound: answers the workers made that never reached the job are not counted).' if dropped[0] else ''))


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
    why, any method that failed with the reason, how each game ended, and where the workers ran (workers_placement,
    RAT-154: an operational record only). Nothing is written once a contradicted worker handle has latched the
    job's ending (RAT-154 section 4.2): that ending has no job-log line."""
    if job.unproved is not None and job.unproved.words:
        return
    line = {'started': started, 'ended': job.local_time(), 'time_utc': job.utc_time(), 'how': how,
            'computed_in': job.computed_in(), 'games': list(games), 'no_update': job.no_update,
            'infrastructure_fingerprint': code_identity.stored_fingerprint(job.settings.tree_root),
            'rebuilt': job.rebuilt, 'failed': job.failed, 'warnings': job.warnings, 'endings': endings,
            'written': {game_id: dict(counts) for game_id, counts in job.counts.items()},
            'workers': job.placement['count'] if 'count' in job.placement else job.settings.worker_count,
            'workers_placement': job.placement.get('record', {}),
            'method_seconds': {game_id: {identity: {'calculations': made, 'seconds': round(seconds, 3),
                                                    'longest': round(longest, 3)}
                                         for identity, (made, seconds, longest) in sorted(timing['methods'].items())}
                               for game_id, timing in job.timings.items()},
            'dropped_seen': {game_id: {'calculations': timing['dropped'][0],
                                       'seconds': round(timing['dropped'][1], 3)}
                             for game_id, timing in job.timings.items()},
            'ov1_seconds': {game_id: {which: {'tables_accepted': figures['draws'],
                                              'seconds': round(figures['seconds'], 3),
                                              'longest': round(figures['longest'], 3),
                                              'longest_draw': figures['longest_draw'],
                                              'refused_seconds': round(figures['refused_seconds'], 3)}
                                      for which, figures in timing['ov1'].items()}
                            for game_id, timing in job.timings.items() if 'ov1' in timing},
            'fair_law_seconds': {game_id: {'walks': timing['fair_laws']['walks'],
                                           'seconds': round(timing['fair_laws']['seconds'], 3),
                                           'longest': round(timing['fair_laws']['longest'], 3)}
                                 for game_id, timing in job.timings.items() if 'fair_laws' in timing},
            'report_seconds': {game_id: {'draws': timing['report_draws']['draws'],
                                         'seconds': round(timing['report_draws']['seconds'], 3),
                                         'longest': round(timing['report_draws']['longest'], 3),
                                         'longest_draw': timing['report_draws']['longest_draw']}
                               for game_id, timing in job.timings.items() if 'report_draws' in timing},
            **environment_versions()}
    path = job.settings.tree_root / JOB_LOG
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, 'ab') as stream:
        stream.write(lists.record_bytes(line))


def run(tree_root: Path, games, *, no_update: bool = False, rebuild=(), rebuild_all: bool = False, now=None,
        say=say_line, checkpoint=no_checkpoint, update=update_with_the_trees_updater,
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
    is held or is not the one named by under_lock, an unknown --rebuild name); 3 the job's worker processes
    failed (a job-log line, no backup); 4 the owner stopped it (Ctrl+C); 5 (EXIT_LOCK_KEPT) a worker process of
    the job could not be proved to have ended: the tree's lock is kept, marked in the lock file itself so that an
    installing command that holds it keeps it too (infrastructure/shared/tree_lock.py).
    """
    now = now or (lambda: datetime.now(timezone.utc))
    started = now().astimezone().strftime('%Y-%m-%d %H:%M')
    unproved = Unproved()                       # the latch of a contradicted worker handle (RAT-154 section 4.2)
    try:
        settings = enter_tree(Path(tree_root))
        say(f'RESEARCH JOB - START - {started} - the {settings.role} tree at {settings.tree_root}')
        say(f'About to work: {", ".join(games)}' + (' (results updater left out: --no-update)' if no_update else '')
            + (f'; rebuilding {", ".join(sorted(rebuild))} (--rebuild)' if rebuild else '')
            + ('; rebuilding everything (--rebuild-all)' if rebuild_all else ''))
        with tree_lock(settings.tree_root, 'research job', started, held_key=under_lock) as lock:
            unproved.lock = lock
            code = run_locked(settings, games, no_update, rebuild, rebuild_all, now, say, checkpoint, started,
                              update, backup, unproved)
        if unproved.words:                      # cannot be reached without an exception; kept as a backstop
            return end_unproved(say, unproved)
        return code
    except (SettingsRefused, LaunchRefused, VariantRefused, StoredWorkUnreachable) as refusal:
        if unproved.words:                      # no refusal can follow a contradiction; checked all the same
            return end_unproved(say, unproved)
        say(f'REFUSED: {refusal}')
        say('RESEARCH JOB - END - refused before any game was worked; nothing was written.')
        return EXIT_REFUSED
    except WorkersNotGone as not_gone:
        if unproved.words:
            return end_unproved(say, unproved)
        try:                                    # the lock is already kept and marked: nothing may change the code
            say(f'RESEARCH JOB - END - {not_gone} THE TREE\'S LOCK IS KEPT: no job log line, no backup. When Task '
                f'Manager shows that none of those processes is running, remove the lock file by hand '
                f'(records\\TREE.lock in the tree) and run the same command again.')
        except BaseException:
            pass
        return EXIT_LOCK_KEPT
    except KeyboardInterrupt as stop:
        if unproved.words:                      # a Ctrl+C after a contradiction never makes an ordinary stop
            return end_unproved(say, unproved)
        late = stop.args[0] if isinstance(stop, StoppedLate) else ('no job log line and no backup were made.')
        say(f'RESEARCH JOB - END - stopped by the owner (Ctrl+C). Every line already written stands; the job\'s '
            f'worker processes have ended; {late} Run the same command again to continue from there.')
        return EXIT_STOPPED_BY_OWNER
    except BaseException:
        if unproved.words:                      # whatever else travels after a contradiction (RAT-154 4.2)
            return end_unproved(say, unproved)
        raise


def end_unproved(say, unproved: Unproved) -> int:
    """The ending of a job whose worker's process handle named another process (RAT-154 section 4.2): the lock is
    kept (latched when it was found), no job log line, no backup; EXIT_LOCK_KEPT whatever exception arrived. The
    words are said and let go if they cannot be."""
    try:
        say(f'RESEARCH JOB - END - {unproved.ending()}')
        processor_layout.flush_output()
    except BaseException:
        pass
    return EXIT_LOCK_KEPT


def say_applied(job: Job, complete: bool) -> None:
    """Keep the APPLIED line(s) for the job log, then say them, flushed: before the first task or shared value
    (complete), or after a start that failed part way (not complete). The record is kept before anything is said,
    so that an output that fails cannot lose it; after a failed start a failure to say them is let go (the job's
    ending, exit 3 with its log line, stands), while a Ctrl+C keeps its own meaning."""
    placement = job.placement
    applied = processor_layout.applied_words(placement['plan'], placement['list'], placement['count'] > 1, complete)
    placement['record'] = processor_layout.placement_record(placement['lines'], placement['plan'],
                                                            placement['list'], applied, complete)
    placement['said'] = True
    try:
        for line in applied:
            job.say(f'APPLIED: {line}')
        processor_layout.flush_output()
    except Exception:
        if complete:
            raise


def say_startup_applied(job: Job) -> None:
    """When the workers' start did not complete (the pool's block was never entered) and its APPLIED lines were not
    said: say them now, from the record kept in memory, as an incomplete start (RAT-154 section 4.3; the reviewer's
    R46-B01). On exit 5 these flushed lines are the only record. No process is asked anything; a failure to say them
    is let go, so that the ending in progress (exit 3, 4 or 5) stands."""
    if not job.placement or job.workers is not None or job.placement.get('said'):
        return
    try:
        say_applied(job, False)
    except BaseException:
        pass


def back_up_after_the_job(job: Job, started: str) -> bool:
    """The job's last step: a backup of the tree, made while the job still holds the lock. If it cannot be made
    the job says so loudly and notes it in the job log; what the job computed stands (scheme section 7).
    Returns True if the backup was made. No backup is made once a contradicted worker handle has latched the job's
    ending (RAT-154 section 4.2)."""
    if job.unproved is not None and job.unproved.words:
        return False
    try:
        backups.backup_with_words(job.settings, 'after job', job.now().astimezone(), job.say, job.backup,
                                  made='Backup made: ')
    except Exception as fault:                  # a backup that fails must not undo or hide the job's work
        text = f'{type(fault).__name__}: {fault}'
        job.failed.append(f'the backup after the job was not made: {text}')
        job.warn(f'THE BACKUP AFTER THIS JOB WAS NOT MADE ({text}). What the job computed stands. When the cause is '
                 f'put right, make one with Backup.bat.', 'W5')
        with open(job.settings.tree_root / JOB_LOG, 'ab') as stream:
            stream.write(lists.record_bytes({'started': started, 'note': job.failed[-1]}))
        return False
    return True


def run_locked(settings: TreeSettings, games, no_update: bool, rebuild, rebuild_all: bool, now, say, checkpoint,
               started: str, update, backup, unproved: Unproved | None = None) -> int:
    """The job once it holds the job lock: read the methods, settle the engine's fingerprint, then start the
    workers (placed by the tree's spread setting, RAT-154) and work each game. Arguments and result as for run();
    unproved: the job's latch (a new one if None)."""
    tree_root = settings.tree_root
    variants, refused = find_variants(tree_root / METHODS_FOLDER)
    unknown = sorted(set(rebuild) - {variant.identity for variant in variants})
    if unknown:
        raise VariantRefused(f'--rebuild names no method of this tree: {", ".join(unknown)}. Give each as '
                             f'<family>/<variant>, for example E_002/RECUR_MEAN_ALL_V1.')
    job = Job(settings=settings, variants=variants, rebuild=frozenset(rebuild), no_update=no_update, update=update,
              backup=backup, now=now, say=say, checkpoint=checkpoint, unproved=unproved or Unproved())
    for name, why in refused:
        job.warn(f'the method folder {name} fails its checks and is passed over: {why}', 'W5')
        job.failed.append(f'{name}: passed over: {why}')
    look_before_change(job, games, rebuild_all)
    settle_infrastructure(job, rebuild_all)
    endings, stopped = [], False
    count, record = settings.worker_count, []           # the count is read once (RAT-154 section 3)
    made_plan, lines = processor_layout.announce(settings, count, say, MOST_WORKERS)
    job.placement = {'count': count, 'plan': made_plan, 'lines': lines, 'list': record,
                     'record': processor_layout.placement_record(lines, made_plan, record, [], False)}
    try:
        with Workers(count, say=say, placement=made_plan, record=record,
                     on_unproved=job.unproved.latch) as job.workers:
            say_applied(job, True)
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
        say_startup_applied(job)                # a start that did not complete: what was recorded (RAT-154 4.3)
        raise                                   # the lock is kept (run, tree_lock): nothing more is done
    except PoolFatal as fatal:
        say_startup_applied(job)
        if job.unproved.words:                  # a contradicted handle: never the ordinary failure's ending
            raise WorkersNotGone(job.unproved.words) from fatal
        return end_after_worker_failure(job, games, started, endings, fatal)
    except KeyboardInterrupt:
        say_startup_applied(job)
        raise
    how = ('at least one game did not finish' if stopped
           else 'finished, but not cleanly: the updater or a method did not finish' if job.failed else 'finished')
    done = 'the job log line may or may not have been written; no backup was made.'
    try:
        write_job_log(job, games, started, endings, how)        # before the backup, so that the backup holds it
        done = ('the job log line was written; the backup after the job was begun and may not be whole: look in the '
                'backup folder, and make one with Backup.bat if it is not there.')
        made = back_up_after_the_job(job, started)
        done = (('the job log line and the backup after the job were made' if made else
                 'the job log line was written, and the backup after the job was NOT made (see the warning above)')
                + '; only the closing lines were cut short.')
        say(f'RESEARCH JOB - END - {job.local_time()} - the {settings.role} tree at {settings.tree_root}')
        for ending in endings:
            say(ending)
        for text in job.rebuilt:
            say(f'REBUILT (said again): {text}')
        for warning in job.warnings:
            say(f'WARNING (said again): {warning}')
        say('A STOP is a STOP: at least one game did not finish; nothing retries by itself.' if stopped
            else 'The job finished, but not cleanly: work is owed (W5: the results updater, a method, the second '
                 'OV-1 series or the backup did not finish). See the warnings above.'
            if job.failed else 'The job finished.')
    except KeyboardInterrupt:
        raise StoppedLate(done) from None
    return EXIT_GAME_STOPPED if stopped or job.failed else EXIT_FINISHED


def end_after_worker_failure(job: Job, games, started: str, endings: list, fatal: PoolFatal) -> int:
    """The end of a job whose worker processes failed (the design's 6.2 and 6.5): the workers have ended and been
    seen gone; what was written stands; the job log gets its line; no backup is made (the owner's word, entry 660:
    there is no use backing up a broken run)."""
    ending = (f'THE JOB STOPPED: its worker processes failed: {fatal} No more work was handed out; every line '
              f'already written stands; the workers have ended. No backup was made. Running the same command again '
              f'continues from there.')
    endings.append(ending)
    done = 'the job log line may or may not have been written; no backup was made.'
    try:
        write_job_log(job, games, started, endings, 'stopped: the worker processes failed (pool-fatal)')
        done = ('the worker processes had failed (see above); the job log line was written; no backup was made; only '
                'the closing lines were cut short.')
        job.say(f'RESEARCH JOB - END - {job.local_time()} - the {job.settings.role} tree at {job.settings.tree_root}')
        for line in endings:
            job.say(line)
        for warning in job.warnings:
            job.say(f'WARNING (said again): {warning}')
    except KeyboardInterrupt:
        raise StoppedLate(done) from None
    return EXIT_WORKERS_FAILED


def main(arguments, tree_root: Path, under_lock: str | None = None) -> int:
    """The command line of Run_Research.bat.

    arguments: what the owner typed after the command, for example ['--no-update'].
    tree_root: the tree the launcher lies in.  under_lock: the key of the lock its launcher holds for it, or None
    (--under-lock, if typed, is the key; research_command.py borrows the same).  Returns the exit code of run().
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
               rebuild=tuple(chosen.rebuild), rebuild_all=chosen.rebuild_all,
               under_lock=chosen.under_lock or under_lock)
