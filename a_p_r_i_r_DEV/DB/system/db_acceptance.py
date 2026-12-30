"""Whether a game's stored science may be loaded into a results database, and whose records are included.

What this file is for
    A build of a game's results database (R-052) reads a tree's stored science and changes nothing. Before it
    reads a row it must know two things, and this file answers both from the tree as it stands:
      the roster   which variants are included: each whose software is in the tree, which supports the game and
                   which is not retired (the owner's rule). A retired variant, stored results with no software and
                   a variant that does not support the game are left out and named. A method folder that fails its
                   checks, or a retirement file that cannot be read, is a fault, never a quiet omission.
      acceptance   whether the game's science is whole and current: its accepted results agree with their ledger;
                   its science identity exists, agrees with the files and the software, and records no block of
                   the prevailing series; and the latest research job that covered the game finished it cleanly at
                   the accepted last draw, with no failure that bears on it (but for reports that were not made,
                   which is set aside and shown).
    It makes the roster itself, before any reviewed reader is used: the reporting part's reader passes over a
    method whose flag files are at fault and takes no notice of folders refused at discovery.
    It reads; it writes nothing, repairs nothing and runs no job.

Which part of the specification it carries out
    doc/Predictive_Randomness_R052_Model_And_Loader_Design_v0_8.md (RAT-193), section 7.1 steps 2 and 3; the
    authority for acceptance is exchange/Claude_R052_Field_Inventory_And_Coverage_v0_5_20261222.md, section 6, and
    for the owner's rule its section 2.0.

Which of the project's own modules it uses
    infrastructure.shared.installed_record   check: in a QA or a PROD, the software against its installed record
    reporting.report_inputs                  load_game: the stored science read through the engine's own readers, and
                                             checked
    research.game_state                      lists_of_variants_not_installed: stored results with no software here
    research.method_flags                    status_of: a method's retirement file, read (never written)
    research.research_job                    JOB_LOG: where the job log is kept
    research.science_identity                read_identity: what the last finished job said the science was made from
    research.variant_folders                 find_variants: the method folders, and those that fail their checks
    research.windows_text                    text_of: project text read strictly

What uses it
    db_build.py (the build) and tests/test_research_db_acceptance.py.
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path

from infrastructure.shared import installed_record
from reporting import report_inputs
from research import method_flags, research_job, science_identity, windows_text
from research.game_state import lists_of_variants_not_installed
from research.variant_folders import find_variants

GAMES = ('POWERBALL', 'OZLOTTO')
# The roles whose trees answer to an installed record (DEV has none and needs none).
RECORDED_ROLES = ('QA', 'PROD')
# Why a variant or a set of stored results is left out of a game's database (the owner's rule).
RETIRED = 'retired: it has a valid retirement file, so it is left out of both games'
OTHER_GAME = 'its declaration does not support this game'
NO_SOFTWARE = 'stored results with no method software in this tree'
# How a clean ending of a game begins in the job log, after the game's name; the one kind of failure that is set
# aside (the owner's choice 7); and what a refusal ends with.
FINISHED_WORDS = 'finished. Results on file through draw {draw};'
REPORTS_NOT_MADE = 'the reports were not made'
PUT_RIGHT = 'Run Run_Research.bat in this tree and let it finish, then build again.'


@dataclass(frozen=True)
class Roster:
    """Whose records a game's database holds, and whose it leaves out.

    included: the Variants (research.variant_folders.Variant) that are in, in identity order.
    omitted: ((identity, why), ...) for the validation report, in identity order; why is RETIRED, OTHER_GAME or
    NO_SOFTWARE.  faults: plain words, one for each fault; with any fault no database of the game is built.
    """
    included: tuple
    omitted: tuple
    faults: tuple


@dataclass
class Acceptance:
    """What was found when a game's science was looked at for loading.

    game_id: the game.  roster: its Roster.  refusals: why the game is not accepted, in plain words that say what
    to do; empty if it is accepted.  shown: what is set aside and only shown in the validation report (reports
    that were not made; a backup that failed after the job).
    records, exploratory: reporting.report_inputs.load_game's result, or None if the game was refused before it.
    identity: the science identity as stored, or None.  job_entry: the job log's entry that covers the game, or
    None.
    """
    game_id: str
    roster: Roster
    refusals: list = field(default_factory=list)
    shown: list = field(default_factory=list)
    records: object = None
    exploratory: list | None = None
    identity: dict | None = None
    job_entry: dict | None = None

    @property
    def accepted(self) -> bool:
        """True if nothing refuses the game."""
        return not self.refusals


def roster_of(tree_root: Path, game_id: str, role: str) -> Roster:
    """Make a game's roster from the tree as it stands: the declarations, the retirement files, the installed
    record (in a QA or a PROD) and the stored results found.

    tree_root: the tree.  game_id: the game.  role: the tree's role, 'DEV', 'QA' or 'PROD'.
    Returns the Roster. Nothing is refused by an exception: each fault is in its faults, in plain words.
    """
    tree_root = Path(tree_root)
    variants, refused = find_variants(tree_root / report_inputs.METHODS_FOLDER)
    faults = [f'the method folder {name} fails its checks: {why}' for name, why in refused]
    included, omitted = [], []
    for variant in variants:
        try:
            for game in GAMES:              # the file is read for both games: retired means retired in both
                method_flags.status_of(variant.folder, game)
        except method_flags.FlagFault as fault:
            faults.append(f'{variant.identity}: its retirement file cannot be read ({fault}). Whether a method is '
                          f'retired must be known: settle it with Retire_Method.bat or Reinstate_Method.bat.')
            continue
        if (variant.folder / method_flags.RETIRED_NAME).is_file():
            omitted.append((variant.identity, RETIRED))
        elif not variant.supports(game_id):
            omitted.append((variant.identity, OTHER_GAME))
        else:
            included.append(variant)
    in_tree = {variant.identity for variant in variants} | {name for name, _ in refused}
    omitted += [(identity, NO_SOFTWARE) for identity in lists_of_variants_not_installed(tree_root, game_id, in_tree)]
    if role in RECORDED_ROLES:
        try:
            installed_record.check(tree_root)
        except installed_record.SoftwareDiffers as differs:
            faults.append(f'the software in this tree is not what its installed record says: {differs}')
    return Roster(tuple(included), tuple(sorted(omitted)), tuple(faults))


def job_log_lines(tree_root: Path) -> list:
    """Every line of a tree's job log, as records, in the file's order; [] if there is no job log.
    Raises ValueError, naming the line, for a line that is not a JSON record: such a log is not clear evidence."""
    path = Path(tree_root) / research_job.JOB_LOG
    if not path.is_file():
        return []
    lines = []
    for number, text in enumerate(windows_text.text_of(path.read_bytes(), str(path)).split('\r\n'), 1):
        if not text:
            continue
        try:
            record = json.loads(text)
        except ValueError:
            record = None
        if not isinstance(record, dict):
            raise ValueError(f'{path}: line {number} is not a record of a job (it may have been cut short)')
        lines.append(record)
    return lines


def judge_job_log(lines: list, game_id: str, last_draw: int) -> tuple:
    """What the job log says of a game: conditions 3 and 4 of acceptance.

    lines: job_log_lines' result.  game_id: the game.  last_draw: N, the accepted last draw.
    Returns (entry, refusals, shown): the latest entry that covers the game (None if there is none), why the game
    is refused on this evidence (empty if it is not), and what is only shown. An earlier success never excuses a
    later attempt, so only the latest entry that names the game is read; anything in it that is unclear refuses.
    """
    covering = [line for line in lines if game_id in (line.get('games') or ())]
    if not covering:
        return None, [f'{game_id}: the job log holds no research job that covered this game, so nothing shows that '
                      f'its science was finished. {PUT_RIGHT}'], []
    entry = covering[-1]
    endings, failed = entry.get('endings'), entry.get('failed')
    if not isinstance(endings, list) or not isinstance(failed, list):
        return entry, [f'{game_id}: the latest job log entry that covers this game does not say how its games ended '
                       f'or what failed. {PUT_RIGHT}'], []
    refusals, shown = [], []
    mine = [text for text in endings if str(text).startswith(f'{game_id}: ')]
    nameless = [text for text in endings + failed if not str(text).startswith(tuple(f'{game}: ' for game in GAMES))]
    wanted = f'{game_id}: ' + FINISHED_WORDS.format(draw=last_draw)
    if len(mine) != 1 or not str(mine[0]).startswith(wanted):
        said = '; '.join(str(text) for text in mine) or 'it gives this game no ending'
        refusals.append(f'{game_id}: the latest research job that covered this game did not finish it cleanly at '
                        f'draw {last_draw}, the last draw of the accepted results. The job log says: {said} '
                        f'{PUT_RIGHT}')
    for text in nameless:
        refusals.append(f'{game_id}: the latest research job that covered this game recorded something that names '
                        f'no game, so it may bear on this one. The job log says: {text} {PUT_RIGHT}')
    for text in failed:
        words = str(text)
        if not words.startswith(f'{game_id}: '):
            continue
        if words.startswith(f'{game_id}: {REPORTS_NOT_MADE}'):
            shown.append(f'Set aside, and not a fault of the science: {words}')
        else:
            refusals.append(f'{game_id}: the latest research job that covered this game recorded a failure that '
                            f'bears on it. The job log says: {words} {PUT_RIGHT}')
    notes = [line['note'] for line in lines if 'note' in line and line.get('started') == entry.get('started')]
    shown += [f'Shown only, and not a fault of a game: {note}' for note in notes]
    return entry, refusals, shown


def accept(tree_root: Path, game_id: str, role: str) -> Acceptance:
    """Look at a game's stored science in a tree and say whether it may be loaded.

    tree_root: the tree.  game_id: 'POWERBALL' or 'OZLOTTO'.  role: the tree's role.
    Returns an Acceptance; nothing is refused by an exception, and nothing in the tree is changed. The roster is
    made first; with a fault in it nothing else is read. Then the stored science is read and checked by the
    reporting part's own reader (the results against their ledger; the engine; every method's lists; the science
    identity against the files), the identity's own word on the prevailing series is read directly, and last the
    job log is judged at the accepted last draw.
    """
    tree_root = Path(tree_root)
    found = Acceptance(game_id=game_id, roster=roster_of(tree_root, game_id, role))
    if found.roster.faults:
        found.refusals += [f'{game_id}: {fault}' for fault in found.roster.faults]
        return found
    try:
        found.records, found.exploratory = report_inputs.load_game(tree_root, game_id)
    except report_inputs.InputsRefused as refusal:
        found.refusals.append(str(refusal))
        return found
    found.records.role = role               # as a reports run gives its records the tree's role (report_job)
    found.identity = science_identity.read_identity(tree_root, game_id)
    if found.records.blocked is not None:
        found.refusals.append(f'{game_id}: its science identity records that the prevailing OV-1 series stopped '
                              f'early: {found.records.blocked} {PUT_RIGHT}')
    try:
        lines = job_log_lines(tree_root)
    except (ValueError, OSError) as fault:
        found.refusals.append(f'{game_id}: the job log cannot be read as clear evidence ({fault}). {PUT_RIGHT}')
        return found
    found.job_entry, refusals, found.shown = judge_job_log(lines, game_id, found.records.results.last_draw)
    found.refusals += refusals
    return found
