r"""Copy_From_Backup: copying data, software or both from a backup into a tree, and checking a backup.

What this file is for
    The copies of the integrated design (S7 section 5), each through the receiver's common contract (receiver.py):

      | source                  | scope      | into                                               |
      | a PROD's or a QA's      | data       | DEV                                                |
      | a PROD's                | data       | a QA                                               |
      | a PROD's                | software   | a QA                                               |
      | a PROD's                | both       | a QA, or a PROD (the old tree, or an empty _PROD)  |

    The backup is checked (the one path-and-CRC check) and unpacked ONCE per command by stage 1, into one new folder
    beside the release (STAGED_...), shared with stage 2 and removed when the command ends (RAT-168); all that the
    copy checks and takes is read from there and no code from it is ever run. Data brings both games'
    accepted pairs and the calculations (the methods' lists, both OV-1 series, each game's record and the engine's
    marker), never software, start or retirement files, settings, logs, .venv, the updater's kept files or the
    reports. Software brings the software with its start and retirement files, its environment files and its
    installed record, to which one line naming the backup is added: a trusted snapshot, not an approval. The
    receiving tree keeps its settings, report settings, logs, reports and inventory; but a QA takes, with the software,
    the PROD's list of what its backups leave out (BACKUP_EXCLUDE.ini; RAT-200, design A4). With the software go the
    files of the DB folder that the backup's own record names (installer/db_delivery.py): the project's as one whole
    set or not at all, the owner's one by one; and where the tree's DB software will then not be a whole clone of the
    backup's, a boxed message says so, in the plan and at the end. A copy replaces its scope and never merges; every
    line keeps its origin. Older data or software needs --older.

    IN TWO STAGES (RAT-167), as the receiver: stage 1 on the PC's own Python, with the standard library alone
    (copy_stage_one: the backup's path-and-CRC check and its one extraction, its role, the scope, its software
    against the installed record it carries, the target, --older for software, the environment; if a copy of
    software or both finds it not ready, the preliminary plan and the pause; a copy of data alone never pauses and
    is refused with instructions); otherwise the hand-over to stage 2 on the target's own .venv Python, with the same
    extraction (copy_from_backup: every check again but the ZIP's own, the accepted pairs and records among them,
    and all of it once more under the lock; it never pauses).

    Copy_From_Backup --check <backup> says what a backup is, on the PC's own Python, with no tree, and says that its
    results pairs were NOT checked; with a tree named as well (--check <backup> <tree>), each game's pair is checked
    by that tree's own .venv Python (check_pairs, stage 2, on the same extraction), or the check is said to be not
    completed, and why. Neither form leaves the extraction behind. It
    refuses nothing on that account and changes nothing (the restore and seed checklists use it).

Which part of the design it carries out
    exchange/Claude_Integrated_Design_S7_Release_Receiver_Checklists_v0_7_r4_20261212.md sections 2 (check-only) and
    5; the common contract of section 3; REQ-25, Z07, SF-B03.

Which of the project's own modules it uses
    infrastructure.backup.backup_exclude     the name of the owner's list of what a backup leaves out
    infrastructure.shared.installed_record   the backup's installed record, its check, writing the target's
    infrastructure.shared.package_list       the source's list, read as data
    infrastructure.shared.parts              the two folders of infrastructure a copy of software replaces
    infrastructure.shared.settings           the role a backup's settings file names (in either form)
    installer.db_delivery                    what a backup brings into the DB folder, and its plan
    installer.layout                         the root files
    installer.planner                        copying a file whole; telling which files differ
    installer.receiver                       the common contract: the target, its folders' check, the environment, the
                                             lock, the backup, the job
    installer.zip_check                      the one path-and-CRC check, and staging the backup
    research.code_identity                   the engine's marker and fingerprint; the files of a folder
    research.reader                          each game's accepted pair
    research.science_identity                each game's record, and the files it names
    research.variant_lists                   where a game's calculations lie

What uses it
    installer/start_programs.py (Copy_From_Backup), and the tests.
"""
from __future__ import annotations

import configparser
import csv
import os
import re
import shutil
import tempfile
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path

from infrastructure.backup import backup as backups
from infrastructure.backup.backup_exclude import LIST_NAME as EXCLUDE_LIST_NAME
from infrastructure.shared import installed_record, package_list, parts
from infrastructure.shared.settings import SETTINGS_FILE_NAME, role_of_text
from infrastructure.shared.tree_lock import LOCK_NAME, RECORDS_FOLDER, LaunchRefused, tree_lock
from installer import db_delivery, layout, planner, receiver, zip_check
from installer.receiver import ESTABLISHED, EXIT_DONE, EXIT_REFUSED, GAMES, Refused
from research import code_identity
from research import variant_lists as lists
from research.code_identity import files_of_folder
from research.windows_text import TextRefused, say_line, text_of

# The three scopes of a copy.
DATA, SOFTWARE, BOTH = 'data', 'software', 'both'
SCOPES = (DATA, SOFTWARE, BOTH)
# Which source roles may go where, by (scope, the target's role) (S7 section 5; REQ-25).
ALLOWED = {(DATA, 'DEV'): ('PROD', 'QA'), (DATA, 'QA'): ('PROD',), (SOFTWARE, 'QA'): ('PROD',),
           (BOTH, 'QA'): ('PROD',), (BOTH, 'PROD'): ('PROD',)}
# The calculations of a game a copy of data brings, from the game's research folder; and the engine's marker.
GAME_FOLDERS = (lists.VARIANTS_FOLDER, 'ov1')
MARKER = f'{lists.RESEARCH_FOLDER}/{code_identity.STORED_NAME}'
# The prefix of the folder a backup is staged into, beside the release.
STAGED_PREFIX = 'STAGED_'
# The folder inside it that holds the unpacked backup.
UNPACKED = 'backup'
# A game's results file in a tree, as research.reader names it (SOURCE_FOLDER/MASTER_NAME; a test keeps them equal),
# read here as plain text for a backup's facts (S6 section 3), without the reader.
RESULTS_FILE = 'source_data/{game_id}_results_master.csv'
# A backup's name, as S6 gives it: <ROLE>_<PC>[_<instance>]_<yyyymmdd>_<hhmmss>_<why>.zip (the instance, if any,
# is read as part of the PC's group; nothing relies on a name for safety).
NAME_FACTS = re.compile(r'(DEV|QA|PROD)_([A-Za-z0-9][A-Za-z0-9_-]*?)_(\d{8})_(\d{6})_(.+)\.zip\Z')


def role_of_backup(staged: Path) -> str | None:
    """The role the staged backup's settings file names, in either form; None if it names none that can be read."""
    path = Path(staged) / SETTINGS_FILE_NAME
    try:
        return role_of_text(text_of(path.read_bytes(), str(path)), path)
    except (OSError, TextRefused):
        return None


def record_of_backup(staged: Path) -> dict | None:
    """The staged backup's installed record if it holds one that can be read, else None."""
    try:
        return installed_record.read_record(staged)
    except installed_record.SoftwareDiffers:
        return None


def pair_words(staged: Path) -> dict:
    """{game: 'accepted, through draw N' or why not}, by the reader the copy uses (S2's shared check). Stage 2."""
    from research.reader import ResultsRefused, results_on_file
    found = {}
    for game_id in GAMES:
        try:
            found[game_id] = f'an accepted pair, through draw {results_on_file(staged, game_id).last_draw}'
        except ResultsRefused as fault:
            found[game_id] = f'NOT an accepted pair ({fault})'
    return found


def record_problems(staged: Path, game_id: str) -> list:
    """Whether a game's record (SCIENCE_IDENTITY.json) agrees with the stored work it names: the accepted results,
    every method's two lists, both series; [] if it does. A missing or unreadable record is a record of failed or
    unfinished work (the job removes it when a game's work begins and writes it when it has finished). Stage 2."""
    from research import science_identity
    from research.reader import results_on_file
    stored = science_identity.read_identity(staged, game_id)
    if stored is None:
        return [f'{game_id}: no record of finished work (its {science_identity.IDENTITY_NAME} is missing or cannot '
                f'be read)']
    problems = []
    results = results_on_file(staged, game_id)
    if stored['results'] != {'last_draw': results.last_draw, 'version': results.version, 'sha256': results.sha256}:
        problems.append(f'{game_id}: the record names other accepted results')
    for method in stored['methods']:
        family, _, variant = method['identity'].partition('/')
        for path, key in zip(lists.variant_list_paths(staged, game_id, family, variant), ('forecasts', 'scores')):
            if science_identity.file_identity(path) != method.get(key):
                problems.append(f'{game_id}: {method["identity"]}\'s {key} are not those the record names')
    for which, name in (('prevailing', 'ov1/prevailing.jsonl'), ('exploratory', 'ov1/exploratory.jsonl')):
        path = Path(staged) / lists.RESEARCH_FOLDER / game_id / name
        if science_identity.file_identity(path) != stored['series'][which]:
            problems.append(f'{game_id}: the {which} OV-1 series is not the one the record names')
    named = {method['identity'] for method in stored['methods']} | set(stored['not_installed'])
    there = {'/'.join(Path(path).parts[:2]) for path in files_of_folder(
        Path(staged) / lists.RESEARCH_FOLDER / game_id / lists.VARIANTS_FOLDER)}
    problems += [f'{game_id}: {identity} has lists the record does not name' for identity in sorted(there - named)]
    return problems


def data_problems(staged: Path) -> list:
    """What a source must show for a copy of data (S7 section 5): for both games an accepted pair and a record that
    agrees with the stored work; the engine's marker present, naming the engine the records name. [] if it does.
    Stage 2."""
    from research import science_identity
    problems = [f'{game}: {words}' for game, words in pair_words(staged).items() if words.startswith('NOT')]
    if problems:
        return problems
    for game_id in GAMES:
        problems += record_problems(staged, game_id)
    marker = code_identity.stored_fingerprint(staged)
    engines = {(science_identity.read_identity(staged, game_id) or {}).get('engine_fingerprint') for game_id in GAMES}
    if marker is None:
        problems.append(f'the engine\'s marker ({MARKER}) is missing or cannot be read')
    elif engines != {marker}:
        problems.append('the engine\'s marker does not name the engine the records name')
    return problems


def software_record_problems(staged: Path) -> list:
    """The part of software_problems stage 1 can check, with the standard library: an installed record that the
    backup's software matches byte for byte, nothing unlisted. [] if it does."""
    problems = []
    record = record_of_backup(staged)
    if record is None:
        return problems + ['it holds no installed record that can be read']
    if not receiver.last_applied(record):
        return problems + ['its installed record names no release (an approved release\'s name is needed to order it)']
    try:
        problems += [f'its software: {line}' for line in installed_record.differences(staged, record)]
    except OSError as fault:
        problems.append(f'its software cannot be read ({fault})')
    return problems


def software_problems(staged: Path) -> list:
    """What a source must show for a copy of software: an installed record that its software matches byte for
    byte, nothing unlisted; and, for both games, an accepted pair (REQ-25: the source is checked whole). Stage 2."""
    return ([f'{game}: {words}' for game, words in pair_words(staged).items() if words.startswith('NOT')]
            + software_record_problems(staged))


def same_draw_differences(source: Path, target: Path) -> list:
    """For each game both hold, the draws on file in both whose rows differ, in words; [] if none. Stage 2."""
    from research.reader import ResultsRefused, results_on_file
    lines = []
    for game_id in GAMES:
        try:
            ours, theirs = results_on_file(source, game_id).raw, results_on_file(target, game_id).raw
        except ResultsRefused:
            continue
        rows = [{line.split(b',')[0]: line for line in raw.splitlines()[1:] if line} for raw in (ours, theirs)]
        differ = sorted(int(draw) for draw in set(rows[0]) & set(rows[1]) if rows[0][draw] != rows[1][draw])
        if differ:
            lines.append(f'{game_id}: {len(differ)} draw(s) on file in both differ, for example draw {differ[0]}')
    return lines


def older_data(source: Path, target: Path) -> list:
    """The games whose results in the source end earlier than in the target, in words; [] if none. Stage 2."""
    from research.reader import ResultsRefused, results_on_file
    lines = []
    for game_id in GAMES:
        try:
            ours, theirs = results_on_file(source, game_id).last_draw, results_on_file(target, game_id).last_draw
        except ResultsRefused:
            continue
        if ours < theirs:
            lines.append(f'{game_id}: the backup\'s results end at draw {ours}, the tree\'s at {theirs}')
    return lines


def raw_last_draw(staged: Path, game_id: str) -> str:
    """A game's last draw number as its results file's last row gives it, read as plain text with the standard
    library (S6 section 3): a fact about the file, not a check that the pair is accepted. 'none' if there is no
    results file; 'unknown (why)' if it cannot be read so."""
    path = Path(staged) / RESULTS_FILE.format(game_id=game_id)
    try:
        rows = [row for row in csv.reader(path.read_bytes().decode('ascii').splitlines()) if row]
    except FileNotFoundError:
        return 'none'
    except (OSError, UnicodeDecodeError, csv.Error) as fault:
        return f'unknown ({type(fault).__name__})'
    if len(rows) < 2 or rows[0][:1] != ['Draw_Number'] or not rows[-1][0].isdigit():
        return 'unknown (not the results file\'s form)'
    return rows[-1][0]


def instance_of_backup(staged: Path) -> str | None:
    """The instance word the staged backup's settings file gives, '' if it gives none, None if it cannot be read."""
    path = Path(staged) / SETTINGS_FILE_NAME
    parser = configparser.ConfigParser(interpolation=None)
    try:
        parser.read_string(text_of(path.read_bytes(), str(path)))
    except (OSError, TextRefused, configparser.Error):
        return None
    return next((parser[section].get('instance', '').strip() for section in parser.sections()
                 if parser[section].get('instance', '').strip()), '')


def describe_backup(staged: Path, zip_path: Path, say) -> None:
    """What a staged backup is, as lines for the owner (check-only; S6 section 3): its kind, its role and instance
    word (from its settings file), its release, each game's last draw (from its results files, read as text), the
    PC and the time (from its name, less the instance word), the engine of its calculations, a lock inside. A fact
    that cannot be read is shown as unknown. Stage 1 (the standard library alone)."""
    role, record, instance = role_of_backup(staged), record_of_backup(staged), instance_of_backup(staged)
    say('  kind: ' + ('a backup of a tree' if (staged / SETTINGS_FILE_NAME).is_file() else
                      'NOT a backup of a tree (it holds no settings file at its top)'))
    say(f'  role (read from its settings file): {role or "unknown"}')
    say('  instance word (read from its settings file): ' + ('unknown' if instance is None else instance or 'none'))
    named = NAME_FACTS.match(Path(zip_path).name)
    if named:
        pc = named.group(2)
        if instance and pc.endswith('_' + instance):
            pc = pc[:-len(instance) - 1]
        say(f'  its name says: role {named.group(1)}, PC {pc}, made {named.group(3)} {named.group(4)}, '
            f'why "{named.group(5)}"')
    else:
        say('  its name says: nothing (it is not named as backups are): PC and time unknown')
    name = receiver.last_applied(record)
    say('  installed record: ' + ('none that can be read' if record is None else
                                 f'the release {name or "unknown (the record names none)"}' + (
                                     f', copied from {record["copied_from_backup"]}'
                                     if isinstance(record.get('copied_from_backup'), str)
                                     and record['copied_from_backup'] else '')))
    for game_id in GAMES:
        say(f'  {game_id}: last draw in its results file: {raw_last_draw(staged, game_id)} (read as text; not a check '
            f'that the pair is accepted)')
    marker = code_identity.stored_fingerprint(staged)
    say(f'  the engine its calculations were made with: {marker[:12] + "..." if marker else "no marker"}')
    say('  a lock inside: ' + ('YES (it was made while a command held the lock)'
                               if (staged / RECORDS_FOLDER / LOCK_NAME).exists() else 'no'))


@contextmanager
def staged_backup(release, zip_path: Path, say=say_line):
    """Stage 1's one extraction of a backup (RAT-168): the path-and-CRC check, then the whole backup unpacked into
    UNPACKED inside a folder this command creates for itself, beside the release folder (STAGED_<the backup's
    name>_<unique>, made in one step so that it is never another command's; not inside the release folder, whose own
    check refuses an unlisted file). Shared with stage 2. When the command ends, whatever its outcome, the folder it
    created, and nothing else, is removed once; if that fails, it is said, with the folder's path, for the owner to
    delete (the outcome is unchanged; nothing is retried). Yields the unpacked backup. Refuses (zip_check.ZipRefused)
    or raises OSError."""
    owned = Path(tempfile.mkdtemp(prefix=f'{STAGED_PREFIX}{Path(zip_path).stem}_', dir=release.root.parent))
    try:
        say(f'Checking and unpacking the whole backup {Path(zip_path).name}. Nothing is shown meanwhile: with large '
            f'databases in DB that takes minutes.')
        yield zip_check.stage_backup(zip_path, owned / UNPACKED)
    finally:
        try:
            shutil.rmtree(owned)
            say(f'The backup\'s extraction {owned} was removed.')
        except OSError as fault:
            say(f'WARNING: the backup\'s extraction {owned} could not be removed ({type(fault).__name__}: {fault}). '
                f'Delete it when nothing uses it; nothing else is affected.')


def staged_for_stage_two(release, given: str) -> Path:
    """Stage 2's staged backup: only stage 1's extraction, UNPACKED inside a STAGED_ folder beside its own release;
    stage 2 does not check or unpack the ZIP again (RAT-168). Refuses (Refused)."""
    folder = Path(given)
    if not (folder.is_dir() and folder.name == UNPACKED and folder.parent.name.startswith(STAGED_PREFIX)
            and os.path.realpath(folder.parent.parent) == os.path.realpath(release.root.parent)):
        raise Refused(f'{given} is not a staged backup made by stage 1 beside this release. Stage 2 is started only '
                      f'by the start program\'s stage 1: run Copy_From_Backup.bat as the steps below say.')
    return folder


def check_only(release, zip_path: Path, say=say_line, tree: Path | None = None, hand_over=None) -> int:
    """Copy_From_Backup --check <backup> [<tree>], stage 1, on the PC's own Python (S7 section 2; RAT-167): the
    path-and-CRC check and what the backup is, with no tree and no .venv; its results pairs NOT checked. With a tree
    named, hand_over(tree, staged) checks the pairs on that tree's own .venv Python (check_pairs, stage 2, on the
    same extraction) and returns its exit code; if it cannot, the pair check is said to be not completed, and why.
    Changes nothing (the extraction is removed at the end). Returns 0, or 2 if the ZIP fails its check."""
    say(f'CHECK OF A BACKUP - {zip_path} (with the release {release.name})')
    try:
        with staged_backup(release, zip_path, say) as staged:
            say('  the path-and-CRC check: passed.')
            describe_backup(staged, zip_path, say)
            if tree is None:
                say('  the results pairs inside were NOT checked: this form needs no tree and no .venv. To have them '
                    'checked, name a tree whose .venv can run the reader: Copy_From_Backup.bat --check <backup.zip> '
                    '<tree>.')
            else:
                python = receiver.venv_python(Path(tree))
                if not python.is_file():
                    say(f'  the pair check was NOT completed: {tree} has no .venv Python ({python}).')
                else:
                    say(f'  the results pairs, checked by {tree}\'s own .venv Python (stage 2):')
                    code = hand_over(Path(tree), staged)
                    if code != EXIT_DONE:
                        say(f'  the pair check was NOT completed: stage 2 on {python} ended with exit code {code} '
                            f'(see its words above).')
    except (zip_check.ZipRefused, OSError) as fault:
        say(f'REFUSED: {fault}')
        return EXIT_REFUSED
    say('Nothing was changed. Compare what it shows with what you expect, and with the tree you would replace. No '
        'check says whether the backup\'s stored calculations are current.')
    return EXIT_DONE


def check_pairs(release, staged: str, say=say_line) -> int:
    """Copy_From_Backup --check <backup> <tree>, stage 2, on the named tree's own .venv Python: each game's results
    pair inside stage 1's extraction, by the reader the copy uses. Changes nothing. Returns 0, or 2 if refused."""
    try:
        folder = staged_for_stage_two(release, staged)
    except Refused as fault:
        say(f'REFUSED: {fault}')
        return EXIT_REFUSED
    for game_id, words in pair_words(folder).items():
        say(f'  {game_id}: {words}')
    return EXIT_DONE


def copy_stage_one(release, zip_path: Path, folder: Path, scope: str, show: bool, older: bool, moment,
                   say=say_line, ask=receiver.ask_environment, backup=backups.make_backup, hand_over=None) -> int:
    """Copy_From_Backup.bat <backup> <target> <data|software|both>, stage 1, on the PC's own Python with the standard
    library alone (S7 sections 3 and 5; RAT-167, RAT-168): the backup's one extraction (staged_backup), its role and
    the scope, its software against the installed record it carries, the target, --older for its software, and the
    target's environment. A copy of data alone never pauses: a target whose .venv is not at its own list is refused
    with instructions. A copy of software or both whose environment is not ready: the preliminary plan (--show ends
    there) and the pause, the environment files taken from the checked backup. Otherwise hand_over(target, staged)
    starts stage 2 on the target's own .venv Python with the same extraction and returns its exit code. The
    extraction is removed when this ends."""
    say(f'COPY FROM BACKUP - START - {moment.strftime("%Y-%m-%d %H:%M")} - {scope} of {zip_path} into {folder} '
        f'(stage 1, this PC\'s own Python)')
    try:
        with staged_backup(release, zip_path, say) as staged:
            say(f'The backup passed the path-and-CRC check and was unpacked into {staged} (removed when this command '
                f'ends; no code from it is run).')
            code = copy_from_staged(release, staged, zip_path, folder, scope, show, older, moment, say, ask, backup,
                                    hand_over)
    except (zip_check.ZipRefused, OSError) as fault:
        say(f'REFUSED: {fault} Nothing of any tree was changed.')
        return EXIT_REFUSED
    return code


def copy_from_staged(release, staged: Path, zip_path: Path, folder: Path, scope: str, show: bool, older: bool,
                     moment, say, ask, backup, hand_over) -> int:
    """Stage 1's checks of a copy on its extraction, then the pause or the hand-over (see copy_stage_one)."""
    try:
        target, source_role = source_and_target(staged, folder, scope)
        problems = software_record_problems(staged) if scope in (SOFTWARE, BOTH) else []
        if problems:
            raise Refused('the backup cannot be the source of this copy: ' + '; '.join(problems) + '. Nothing '
                          'was changed. Use another backup.')
        lines, reasons = [], []
        if scope in (SOFTWARE, BOTH):
            if target.record:
                lines += receiver.check_older(target.record, receiver.last_applied(record_of_backup(staged)), older,
                                              'software')
            lines += check_older_database(db_delivery.delivery_of_backup(staged, Path(zip_path).name), target, older)
            reasons = receiver.environment_reasons(target, staged / package_list.LIST_FILE_NAME, ask)
        else:
            problem = data_target_problem(target, ask)
            if problem:
                raise Refused(f'{target.folder} cannot run its own job afterwards: {problem}. A copy of data alone '
                              f'never pauses. Nothing was changed.')
    except (Refused, OSError) as fault:
        say(f'REFUSED: {fault}' + ('' if isinstance(fault, Refused) else ' Nothing was changed.'))
        return EXIT_REFUSED
    for line in lines:
        say(line)
    if not reasons:
        say(f'The target\'s environment is ready: stage 2 runs on its own Python '
            f'({receiver.venv_python(target.folder)}).')
        return hand_over(target, staged)
    receiver.preliminary_plan(f'a {source_role} backup, {Path(zip_path).name}', target, reasons, say)
    if show:
        say('Shown only (--show): nothing was written.')
        return EXIT_DONE
    return receiver.pause_for_environment(staged, target, reasons, f'copy of {scope} from {Path(zip_path).name}',
                                          'Copy_From_Backup.bat', moment, say, backup)


def copy_from_backup(release, staged: str, zip_path: Path, folder: Path, scope: str, show: bool, older: bool,
                     moment, say=say_line, ask=receiver.ask_environment, run_job=receiver.run_tree_job,
                     backup=backups.make_backup) -> int:
    """Copy_From_Backup.bat <backup> <target> <data|software|both>, stage 2, on the target's own .venv Python: the
    copy, through the common contract, from stage 1's extraction (staged; RAT-168: the ZIP is not checked or
    unpacked again). Every other check is made again; an environment not ready is a refusal, never a pause (the
    pause is stage 1's: RAT-167).

    release: the checked release it runs from.  staged: stage 1's extraction.  zip_path: the backup (its name).
    folder: the target.  scope: DATA, SOFTWARE or BOTH.  show: --show.  older: --older.  moment: the present time.
    say: prints one line.  ask, run_job, backup: tests pass their own. Returns the receiver's exit code.
    """
    from research.reader import ResultsRefused
    say(f'COPY FROM BACKUP - stage 2 - {moment.strftime("%Y-%m-%d %H:%M")} - {scope} of {zip_path} into {folder}')
    try:
        staged = staged_for_stage_two(release, staged)
        planned = plan_copy(staged, Path(zip_path).name, folder, scope, older, ask)
    except (Refused, ResultsRefused, OSError) as fault:
        say(f'REFUSED: {fault}' + ('' if isinstance(fault, Refused) else ' Nothing was changed.'))
        return EXIT_REFUSED
    for line in planned.lines:
        say(line)
    if show:
        say('Shown only (--show): nothing was written.')
        return EXIT_DONE
    return carry_out_copy(staged, Path(zip_path).name, folder, scope, older, planned, moment, say, ask, run_job,
                          backup)


@dataclass(frozen=True)
class CopyPlan:
    """What stage 2 worked out for a copy, before anything is changed.  target: the receiver's Target.  lines: the plan,
    for the owner.  database: what the copy does in the tree's DB folder (nothing, for a copy of data)."""
    target: receiver.Target
    lines: list
    database: db_delivery.DatabasePlan


def check_older_database(delivery, target, older: bool) -> list:
    """The DB software's release against the one the target holds, by the rule of the main software (--older), whatever
    the main software's own order. Returns lines to show. Refuses (Refused)."""
    record, _ = db_delivery.read_record(target.folder)
    if delivery.project is None or not (record or {}).get(db_delivery.PROJECT):
        return []
    arriving, held = delivery.project['release']['name'], record[db_delivery.PROJECT]
    try:
        lines = receiver.check_older(held, arriving, older, 'DB software')
    except Refused as fault:
        raise Refused(f'the DB software: {fault}') from None
    if any('accepted with --older' in line for line in lines):
        lines.append(f'  the DB software of {arriving} may lack definitions archived since.')
    return lines


def plan_copy(staged: Path, zip_name: str, folder: Path, scope: str, older: bool, ask,
              holding_lock: bool = False) -> CopyPlan:
    """Steps 1 and 2 of a copy: the source, the target, the scope and the target's environment checked, changing
    nothing; and the plan. Made once before the plan is shown and again under the lock (holding_lock), where a
    different answer refuses (S7 section 3 step 3). Returns the CopyPlan. Refuses (Refused); an environment not
    ready is a refusal (stage 2 never pauses)."""
    target, source_role = source_and_target(staged, folder, scope, holding_lock)
    if scope in (SOFTWARE, BOTH):
        receiver.check_replaced_folders(target.folder)
    problems = (data_problems(staged) if scope in (DATA, BOTH) else []) + (
        software_problems(staged) if scope in (SOFTWARE, BOTH) else [])
    if problems:
        raise Refused('the backup cannot be the source of this copy: ' + '; '.join(problems) + '. Nothing was '
                      'changed. Use another backup.')
    lines = ['THE PLAN:', f'  source: a {source_role} backup, staged at {staged}',
             f'  target: {target.folder}: {target.kind}']
    old = []
    if target.fresh:
        lines.append('  last draws in the backup: ' + '; '.join(f'{game} {draw}' for game, draw in
                                                                receiver.last_draws(staged).items()))
    else:
        mine, theirs = receiver.last_draws(staged), receiver.last_draws(target.folder)
        lines.append('  last draws: ' + '; '.join(f'{game} backup {mine[game]}, tree {theirs[game]}' for game in GAMES))
        lines += [f'  DIFFERS: {line}' for line in same_draw_differences(staged, target.folder)]
        if scope in (DATA, BOTH):
            old += older_data(staged, target.folder)
    if scope in (SOFTWARE, BOTH) and target.record:
        lines += receiver.check_older(target.record, receiver.last_applied(record_of_backup(staged)), older,
                                      'software')
    if old and not older:
        raise Refused('the backup\'s data is older than the tree\'s: ' + '; '.join(old) + '. Nothing was changed. If '
                      'you mean it, run the same command again with --older.')
    if scope in (SOFTWARE, BOTH):
        reasons = receiver.environment_reasons(target, staged / package_list.LIST_FILE_NAME, ask)
        if reasons:
            raise Refused(('under the lock, ' if holding_lock else '') + 'stage 2 finds the environment not ready ('
                          + '; '.join(reasons) + '). It never pauses: run the same command again with the start '
                          'program, whose stage 1 makes the pause. Nothing was changed.')
    else:
        problem = data_target_problem(target, ask)
        if problem:
            raise Refused(f'{target.folder} cannot run its own job afterwards: {problem}. Nothing was changed.')
    database = db_delivery.DatabasePlan()
    if scope in (SOFTWARE, BOTH):
        delivery = db_delivery.delivery_of_backup(staged, zip_name)
        lines += check_older_database(delivery, target, older)
        database = receiver.database_plan(delivery, target)
    return CopyPlan(target, lines + plan_lines(staged, target, scope) + list(database.lines) + list(database.box),
                    database)


def source_and_target(staged: Path, folder: Path, scope: str, holding_lock: bool = False) -> tuple:
    """The source's role and the target, checked against the table of where a copy may go (S7 section 5).
    Returns (target, the source's role). Refuses (Refused). The standard library alone (stage 1 and stage 2)."""
    source_role = role_of_backup(staged)
    try:
        target = receiver.find_target(folder, holding_lock)
    except Refused as fault:
        if receiver.role_of_folder(Path(folder)) != 'DEV' or scope != DATA:
            raise
        target = dev_target(Path(folder), fault, holding_lock)
    allowed = ALLOWED.get((scope, target.role))
    if allowed is None or source_role not in allowed:
        raise Refused(f'a copy of {scope} from a {source_role or "unknown"} backup into a {target.role} tree is not '
                      f'allowed (data: a PROD\'s or a QA\'s into DEV, a PROD\'s into a QA; software: a PROD\'s into a '
                      f'QA; both: a PROD\'s into a QA or a PROD). Nothing was changed.')
    if target.fresh and not (scope == BOTH and target.role == 'PROD'):
        raise Refused(f'{target.folder} is {target.kind}: a copy of {scope} lands only in an established tree of its '
                      f'role (only a copy of both may replace a PROD in an empty _PROD folder; a fresh QA is made by '
                      f'an install). Nothing was changed.')
    return target, source_role


def dev_target(folder: Path, fault: Refused, holding_lock: bool = False):
    """DEV as the target of a copy of data: an established DEV tree (its settings readable). Refuses (Refused)
    with the first refusal's words if it is not one."""
    from infrastructure.shared.settings import SettingsRefused, read_settings
    folder = Path(folder).resolve()
    if (folder / RECORDS_FOLDER / LOCK_NAME).exists() and not holding_lock:
        raise Refused(f'{folder}: a process of this tree is running ({folder / RECORDS_FOLDER / LOCK_NAME} exists). '
                      f'Nothing was changed.')
    try:
        settings = read_settings(folder)
    except SettingsRefused as refusal:
        raise Refused(f'{refusal} Nothing was changed.') from None
    return receiver.Target(folder, 'DEV', ESTABLISHED, settings=settings)


def data_target_problem(target, ask) -> str | None:
    """Why the target of a copy of data could not run its own job afterwards (S7 section 5), or None: in a QA or a
    PROD its software must match its installed record; in DEV its software must be there; its .venv must hold every
    package its own list requires (no version is compared, RAT-170); the remedy is the tree's own environment
    scripts."""
    if target.role == 'DEV':
        if not (target.folder / 'src' / 'research_command.py').is_file():
            return 'its software is not there'
    else:
        try:
            installed_record.check(target.folder)
        except installed_record.SoftwareDiffers as fault:
            return str(fault)
    try:
        reasons = receiver.environment_reasons(target, target.folder / package_list.LIST_FILE_NAME, ask)
    except Refused:
        return f'its own list ({package_list.LIST_FILE_NAME}) cannot be read'
    if reasons:
        return ('its .venv is not ready for its own list (' + '; '.join(reasons) + '). Run the tree\'s own '
                'install_upgrade_dependencies_into_venv.bat, or make .venv again: delete .venv, then '
                'create_venv.bat and install_upgrade_dependencies_into_venv.bat')
    return None


def takes_the_backup_list(staged: Path, target, scope: str) -> bool:
    """Whether a copy brings the owner's list of what a tree's backups leave out (BACKUP_EXCLUDE.ini): with software
    into a QA, which is to be like PROD, if the PROD's backup holds one (an empty one too). Every other tree keeps its
    own (the owner, 29 December 2026)."""
    return scope in (SOFTWARE, BOTH) and target.role == 'QA' and (Path(staged) / EXCLUDE_LIST_NAME).is_file()


def backup_list_line(staged: Path, target, scope: str) -> str:
    """What becomes of that list in a copy of software, as a line of the plan."""
    here = target.folder / EXCLUDE_LIST_NAME
    if not takes_the_backup_list(staged, target, scope):
        return (f'  {EXCLUDE_LIST_NAME} (what a backup leaves out): ' + (
            'the backup holds none, so this tree keeps its own, if it has one.' if target.role == 'QA' else
            'this tree keeps its own, if it has one; the backup\'s is not copied.'))
    now = ('this tree has none now' if not here.is_file() else 'the two are the same'
           if not planner.differing(staged, target.folder, [EXCLUDE_LIST_NAME]) else
           'this tree\'s own is replaced; the backup made before the copy obeys it and holds it')
    return f'  {EXCLUDE_LIST_NAME} (what a backup leaves out): the PROD\'s comes with its software; {now}.'


def plan_lines(staged: Path, target, scope: str) -> list:
    """What the copy will change and what will be calculated again, as lines for the owner."""
    lines = []
    if scope in (DATA, BOTH):
        lines.append('  data: both games\' accepted pairs, the methods\' lists, both OV-1 series, each game\'s record '
                     'and the engine\'s marker are replaced by the backup\'s; the tree keeps its settings, report '
                     'settings, logs, reports and inventory (their own test decides what is made again).')
    if scope in (SOFTWARE, BOTH):
        lines.append('  software: src (the methods with their start and retirement files), infrastructure\\shared, '
                     'infrastructure\\backup, the root files and the installed record are replaced by the backup\'s; '
                     'one line naming the backup is added to the record (a trusted snapshot, not an approval: DEV\'s '
                     'next release has the last word).')
        if parts.missing_folders(staged) and parts.folder_files(target.folder):
            lines.append('  NOTE: this backup is from before the folder infrastructure (RAT-202) and brings none: '
                         'infrastructure\\shared and infrastructure\\backup are taken away from this tree, with every '
                         'file in them. The software of the backup does without them.')
        lines.append(backup_list_line(staged, target, scope))
    if scope == SOFTWARE:
        same = code_identity.infrastructure_fingerprint(staged) == code_identity.stored_fingerprint(target.folder)
        lines.append('  calculated again: ' + ('the stored work is judged by the ordinary checks (the arriving engine '
                                               'is the one the tree\'s stored work was made with).' if same else
                                               'everything, in both games (the arriving engine differs from the one '
                                               'the tree\'s stored work was made with).'))
    if scope in (DATA, BOTH):
        engine_after = (code_identity.infrastructure_fingerprint(staged) if scope == BOTH
                        else code_identity.infrastructure_fingerprint(target.folder))
        same = code_identity.stored_fingerprint(staged) == engine_after
        lines.append('  calculated again: ' + ('the copied work is judged by the ordinary checks (the engine is the '
                                               'same).' if same else 'everything, in both games (the copied work was '
                                                                     'made with another engine).'))
        lines.append('  notices about starts and retirements from the next job are expected.')
    lines.append('  then: the tree\'s own research job, without fetching.')
    return lines


def copy_data(staged: Path, target: Path) -> list:
    """Replace the target's data by the source's (see the head of this file). Returns the paths copied. Stage 2."""
    from research import science_identity
    from research.reader import results_paths
    copied = []
    for game_id in GAMES:
        for path in results_paths(staged, game_id):
            relative = path.relative_to(staged).as_posix()
            planner.copy_file(staged, target, relative)
            copied.append(relative)
        game_folder = f'{lists.RESEARCH_FOLDER}/{game_id}'
        for name in GAME_FOLDERS:
            if (target / game_folder / name).exists():
                shutil.rmtree(target / game_folder / name)
            for relative in files_of_folder(staged / game_folder / name):
                planner.copy_file(staged, target, f'{game_folder}/{name}/{relative}')
                copied.append(f'{game_folder}/{name}/{relative}')
        identity = f'{game_folder}/{science_identity.IDENTITY_NAME}'
        planner.copy_file(staged, target, identity)
        copied.append(identity)
    planner.copy_file(staged, target, MARKER)
    return copied + [MARKER]


def copy_software(staged: Path, target: Path, zip_name: str) -> dict:
    """Replace the target's software by the source's: src and the two folders of infrastructure a tree is given, each
    whole, then the root files last (check_replaced_folders has found them to be real folders of the target). A
    backup from before those folders brings none, and the target's are taken away;
    nothing else of the target's infrastructure\\ is looked at. Returns the installed record the tree is to have, the
    source's with one line naming the backup; the caller verifies the tree against it, then writes it (S7 step 6:
    verify, then write)."""
    for folder in ('src', *parts.GIVEN_FOLDERS):
        if (target / folder).exists():
            shutil.rmtree(target / folder)
        for relative in files_of_folder(staged / folder):
            planner.copy_file(staged, target, f'{folder}/{relative}')
    home = target / parts.HOME
    if home.is_dir() and not any(home.iterdir()):       # left empty by such a backup
        home.rmdir()
    for name in layout.ROOT_FILES:
        if (staged / name).is_file():
            planner.copy_file(staged, target, name)
        elif (target / name).exists():
            (target / name).unlink()
    for name in layout.RETIRED_ROOT_FILES:          # RAT-171: the two retired root programs, by name only
        if (target / name).is_file():
            (target / name).unlink()
    record = dict(record_of_backup(staged))
    record['copied_from_backup'] = zip_name
    return record


def carry_out_copy(staged: Path, zip_name: str, folder: Path, scope: str, older: bool, shown: CopyPlan, moment, say,
                   ask, run_job, backup) -> int:
    """Steps 3 to 7 of a copy, stage 2, under the target's lock. Everything is worked out again under the lock; if it
    differs from the plan shown, or the environment is not ready, it refuses, changing nothing, and never pauses."""
    from research.reader import ResultsRefused
    target = shown.target
    try:
        lock = tree_lock(target.folder, f'copy of {scope} from {zip_name}', moment.strftime('%Y-%m-%d %H:%M'))
        lock.__enter__()
    except LaunchRefused as fault:
        say(f'REFUSED: {fault}')
        return EXIT_REFUSED
    backup_path, changed = None, False
    try:
        try:
            now = plan_copy(staged, zip_name, folder, scope, older, ask, holding_lock=True)
        except (ResultsRefused, OSError) as fault:
            raise Refused(f'{fault} (checked again under the lock). Nothing was changed.') from None
        if now != shown:
            raise Refused('the tree changed while the plan was shown (worked out again under the lock, the plan '
                          'differs). Nothing was changed; run the same command again to see the plan as it is now.')
        if target.kind == ESTABLISHED:
            try:
                backup_path = receiver.backup_first(target, f'before copy of {scope}', moment, backup, say)
            except backups.BackupFailed as fault:
                raise Refused(f'{fault}. Nothing was changed: a copy changes a tree only after its backup.') from None
        changed = True
        if scope in (SOFTWARE, BOTH):
            record = copy_software(staged, target.folder, zip_name)
            found = installed_record.differences(target.folder, record)
            if found:
                raise receiver.Failed(f'after the copy the software differs from its record: {"; ".join(found)}')
            installed_record.write_record(target.folder, record)
            if takes_the_backup_list(staged, target, scope):
                planner.copy_file(staged, target.folder, EXCLUDE_LIST_NAME)
                if planner.differing(staged, target.folder, [EXCLUDE_LIST_NAME]):
                    raise receiver.Failed(f'after the copy {EXCLUDE_LIST_NAME} differs from the backup\'s')
            db_delivery.apply_plan(now.database, target.folder)
            receiver.finish_database(now.database, target.folder)
        if scope in (DATA, BOTH):
            copied = copy_data(staged, target.folder)
            wrong = planner.differing(staged, target.folder, copied)
            if wrong:
                raise receiver.Failed(f'after the copy these files differ from the backup\'s: {", ".join(wrong[:5])}')
    except Refused as fault:
        lock.__exit__()
        say(f'REFUSED: {fault}')
        return EXIT_REFUSED
    except BaseException as fault:          # a failure, or Ctrl+C, after a change: the lock stays (REQ-20)
        if not changed:
            lock.__exit__()
            say(f'REFUSED: {type(fault).__name__}: {fault}. Nothing was changed.')
            return EXIT_REFUSED
        return receiver.failed_after_change(lock, target, fault, backup_path, say)
    say(f'Copied: {scope}.')
    for line in now.database.lines + now.database.box:
        say(line)
    return receiver.job_after_change(target, lock, 'copy', backup_path, run_job, say)
