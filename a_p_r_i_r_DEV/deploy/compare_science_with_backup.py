"""Compare the science a DEV tree holds now with the science in one of its own backups, record by record.

What this file is for
    The proof that a change of the engine moved no science. Before a pull that changes the engine, the owner
    makes a backup of DEV; after it, DEV's own job (with --no-update) makes every result again with the new
    engine. This tool then compares, for each game, every record of the tree with the same record in the
    backup: each method's forecast list and score list, and both OV-1 series, header and line by line. A record
    is missing (in the backup, not in the tree), unexpected (in the tree, not in the backup) or changed (in
    both, and different). It says each, and ends SAME only if there is none.

    Making a record again necessarily changes a few fields that say when and where it was made, not what it
    says. Those fields, and the one direction each may change in, are listed in ALLOWED_DIFFERENCES below, each
    with its reason; nothing else is forgiven, and the tool prints the list and how often each was used. Every
    other field is compared exactly: every forecast's content (what the method was given, as a digest, and all
    it computed) and its digest, every score's content, every list's header, and every OV-1 line's content (its
    cohort, weights, X, Z, logarithms and score). The accepted results themselves must be the same file in the
    backup and the tree, or nothing is compared.

    It is read-only: it writes nothing anywhere, takes no lock, and refuses while the tree's lock exists (a
    command is running). It reads no draw value for itself and prints none: it compares records as they are.
    The reports are not compared: they are print-outs made from these records, and the reporting work changed
    them on purpose. SCIENCE_IDENTITY.json and INFRASTRUCTURE are not compared either: they say what the records
    were made from, which is what a rebuild changes; the tool prints both trees' engine fingerprints instead.

    Usage, in DEV's folder, with DEV's own Python:
        .venv\\Scripts\\python.exe -I -B deploy\\compare_science_with_backup.py <backup>
    <backup>: a file name in DEV's backup folder, or a full path. Exit codes: 0 SAME; 1 DIFFERENT; 2 refused
    (nothing was compared, or the comparison could not be completed; the message says why).

Which part of the design it carries out
    The read-only proof tool owed before the owner's proof in DEV (decision log entries 428, 432, 451 and 452;
    doc/ROADMAP.md stage 1): complete records, not totals; only justified envelope differences normalised, each
    named and justified; missing, unexpected and changed reported apart; exit 0, 1 or 2.

Which of the project's own modules it uses
    research.ov1_ledger     the two series' file names
    research.reader         results_on_file, results_paths: the accepted results' version now, and the ledger
    research.research_job   GAMES
    research.settings       SettingsRefused
    research.tree_lock      enter_tree (the folder is the DEV tree its settings say), LOCK_NAME, RECORDS_FOLDER
    research.variant_lists  the folders and names of the lists
    tree_tools              find_backup and check_backup, the same checks Restore.bat makes of a backup

What uses it
    the owner, by hand, in DEV; and the tests.
"""
from __future__ import annotations

import csv
import io
import json
import re
import sys
import zipfile
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

# The tree this program lies in: <tree>/deploy/compare_science_with_backup.py.
TREE_ROOT = Path(__file__).resolve().parents[1]
# The folders Python imports the project's code from: the engine, the methods, and DEV's tools.
IMPORT_FOLDERS = (TREE_ROOT / 'src', TREE_ROOT / 'src' / 'methods', TREE_ROOT / 'deploy')

# The exit codes: no record missing, unexpected or changed; some are; nothing could be compared, or not all.
EXIT_SAME, EXIT_DIFFERENT, EXIT_REFUSED = 0, 1, 2
# The kinds of list compared. A method has a forecast list and a score list for each game; a game has two series.
FORECASTS, SCORES, PREVAILING, EXPLORATORY = 'forecasts', 'scores', 'prevailing OV-1 series', 'OV-1 series over all'
# The fields that may differ between a record in the backup and the same record made again, and how. Each entry:
# (its name, the kinds of list it applies to, the field, the rule, why the rule is justified). Nothing else may
# differ. The rules are applied by allowed() below, one branch for each name.
ALLOWED_DIFFERENCES = (
    ('TIME', (FORECASTS, SCORES), 'envelope.time', 'any value',
     'the clock time at which the line was computed: a line made again is made later. Nothing reads it.'),
    ('COMPUTED_IN', (FORECASTS, SCORES), 'envelope.computed_in', "may become this tree's own role and folder",
     'which tree computed the line: a line made again is computed in this tree. A line the backup has from '
     'another tree (after Copy_From_PROD data DEV) may become this tree\'s, never another\'s.'),
    ('RESULTS_FILE', (FORECASTS, SCORES), 'envelope.results_version and envelope.results_sha256',
     'may change from a version the game\'s version ledger records to the version on file now, never to another',
     'which version of the accepted results file the line was computed with: a line made again is computed with '
     'the file as it is now, which is the same file in the backup and the tree (checked first). What a method was '
     'given is in its forecast\'s content (permitted_view_digest, a digest of exactly the earlier draws it saw), '
     'and what was scored is in its score\'s content (the numbers drawn): both are compared exactly, so a change '
     'to any draw a line depends on still shows.'),
    ('MADE_LATER', (FORECASTS,), 'envelope.target_result_on_file', 'may change from false to true, never back',
     'whether the draw\'s result was on file when the forecast was made: a forecast made again for a draw '
     'whose result has since arrived is made with the result on file. It is bookkeeping about the tree\'s '
     'files, not part of the forecast; the forecast\'s content, which is all the method computed, is compared.'),
    ('AUDIT_SPLIT', (PREVAILING, EXPLORATORY), 'audit',
     'the same total; counts may move from before to after the result, and to this tree\'s role, never back',
     'an OV-1 line\'s audit counts its counted forecasts by MADE_LATER and COMPUTED_IN: it moves only as they '
     'do. The number counted, and the line\'s whole content, are compared exactly.'),
)
# How many records of each kind of finding are named, for each game and kind of list; the counts are always given.
NAMED_AT_MOST = 20
# Where a tree keeps what is compared, from its folder.
RESEARCH = 'results/research'
SOURCE_DATA = 'source_data'


@dataclass(frozen=True)
class ThisTree:
    """What the allowed differences of one game are judged against.

    computed_in: this tree's own, as a line computed here records it, for example {'role': 'DEV', 'tree_root':
    'E:\\...\\a_p_r_i_r_DEV'}.  results_now: (version, SHA-256) of the game's accepted results on file now.
    results_known: every (version, SHA-256) the game's version ledger records, the one now included.
    """
    computed_in: dict
    results_now: tuple = (None, None)
    results_known: frozenset = frozenset()


class Refused(Exception):
    """The comparison cannot be made, or cannot be completed (a backup that is not DEV's, a list that cannot be
    read, accepted results that differ). The message says what and what to do. Nothing was written."""


# ---------------------------------------------------------------- reading the records

def science_name(name: str) -> tuple | None:
    """What a file of a tree is, from its name inside the tree: (game, kind, method) for a list compared, for
    example ('POWERBALL', 'forecasts', 'E_002/RECUR_MEAN_ALL_V1') or ('OZLOTTO', PREVAILING, None); None for any
    other file (a report, INFRASTRUCTURE, SCIENCE_IDENTITY.json, the accepted results)."""
    from research import ov1_ledger
    from research import variant_lists as lists
    from research.research_job import GAMES
    games = '|'.join(GAMES)
    found = re.fullmatch(rf'{RESEARCH}/({games})/{lists.VARIANTS_FOLDER}/([^/]+)/([^/]+)/'
                         rf'({re.escape(lists.FORECASTS_NAME)}|{re.escape(lists.SCORES_NAME)})', name)
    if found:
        return found[1], FORECASTS if found[4] == lists.FORECASTS_NAME else SCORES, f'{found[2]}/{found[3]}'
    series = {ov1_ledger.PREVAILING_LEDGER: PREVAILING, ov1_ledger.EXPLORATORY_LEDGER: EXPLORATORY}
    found = re.fullmatch(rf'{RESEARCH}/({games})/(.+)', name)
    if found and found[2] in series:
        return found[1], series[found[2]], None
    return None


def tree_science_names(tree_root: Path) -> list:
    """Every file of the tree that science_name() names, from the tree's folder, with forward slashes."""
    top = Path(tree_root) / RESEARCH
    names = [path.relative_to(tree_root).as_posix() for path in top.rglob('*') if path.is_file()] \
        if top.is_dir() else []
    return sorted(name for name in names if science_name(name))


def parse_list(data: bytes, where: str) -> tuple:
    """A list file's (header, lines): its first record and the records after it, in order.

    data: the file's bytes.  where: the file, for a message, for example 'the backup: results/research/...'.
    Refuses (Refused) a file that is not ASCII, whose last line does not end CRLF (a torn line), or one of whose
    lines is not a JSON record, naming the line. For example parse_list(b'{"line":"HEADER"}\\r\\n', ...) is
    ({'line': 'HEADER'}, []).
    """
    try:
        text = data.decode('ascii')
    except UnicodeDecodeError:
        raise Refused(f'{where} is not plain ASCII text, so its records cannot be compared.') from None
    if not text.endswith('\r\n'):
        raise Refused(f'{where} does not end with a whole line (a torn last line?), so its records cannot be '
                      f'compared. If it is the tree\'s, run Run_Research.bat --no-update first.')
    records = []
    for number, line in enumerate(text[:-2].split('\r\n'), start=1):
        try:
            record = json.loads(line)
        except json.JSONDecodeError as fault:
            raise Refused(f'{where}, line {number}, is not a record ({fault}), so it cannot be compared.') from None
        if not isinstance(record, dict):
            raise Refused(f'{where}, line {number}, is not a record, so it cannot be compared.')
        records.append(record)
    return records[0], records[1:]


def key_of(kind: str, record: dict, where: str) -> int:
    """The draw a line is for: its target (a forecast or a score) or its draw (an OV-1 line). Refuses (Refused)
    a line that has none."""
    content = record.get('content')
    name = 'draw' if kind in (PREVAILING, EXPLORATORY) else 'target'
    key = content.get(name) if isinstance(content, dict) else None
    if not isinstance(key, int):
        raise Refused(f'{where}: a line names no draw, so it cannot be compared.')
    return key


def results_versions(tree_root: Path, game_id: str) -> tuple:
    """(results_now, results_known) of a game in the tree, for ThisTree: the version and SHA-256 its version
    ledger gives the accepted results on file now (through the engine's own reader, which checks that they
    agree), and every (version, SHA-256) the ledger records. Refuses (Refused) if they cannot be read."""
    from research.reader import ResultsRefused, results_on_file, results_paths
    try:
        now = results_on_file(tree_root, game_id)
        rows = list(csv.DictReader(io.StringIO(results_paths(tree_root, game_id)[1].read_text(encoding='ascii'))))
        known = frozenset((int(row['version']), row['master_sha256']) for row in rows)
    except (ResultsRefused, OSError, ValueError, KeyError, UnicodeDecodeError) as fault:
        raise Refused(f'{game_id}: the accepted results or their version ledger cannot be read ({fault}).') from None
    return (now.version, now.sha256), known


def by_draw(kind: str, lines: list, where: str) -> dict:
    """{draw: line} of a list's lines. Refuses (Refused) a list with two lines for one draw."""
    found = {}
    for line in lines:
        key = key_of(kind, line, where)
        if key in found:
            raise Refused(f'{where} holds two lines for draw {key}, so it cannot be compared.')
        found[key] = line
    return found


# ---------------------------------------------------------------- comparing two records

# A value no field holds, for a field that one record has and the other has not.
MISSING = object()


def without(record: dict, name: str) -> dict:
    """A record without one of its top-level fields, for example without({'a': 1, 'b': 2}, 'b') is {'a': 1}."""
    return {key: value for key, value in record.items() if key != name}


def leaves(record, path: str = '') -> dict:
    """{field: value} of a record, its nested dictionaries opened out: for example leaves({'a': {'b': 1}, 'c': [2]})
    is {'a.b': 1, 'c': [2]}. A list is one value, compared whole."""
    if not isinstance(record, dict) or not record:
        return {path: record}
    found = {}
    for name, value in record.items():
        found.update(leaves(value, f'{path}.{name}' if path else name))
    return found


def audit_moved_only_as_allowed(old: dict, new: dict, here: ThisTree) -> bool:
    """AUDIT_SPLIT: whether an OV-1 line's audit in the tree differs from the backup's only as MADE_LATER and
    COMPUTED_IN allow: the same number counted; no fewer counted as made after the result; and no more counted
    as computed in any tree but this one."""
    try:
        before = (old['counted_before_result'], old['counted_after_result'], dict(old['computed_in']))
        after = (new['counted_before_result'], new['counted_after_result'], dict(new['computed_in']))
        if set(old) != set(new) or set(old) != {'counted_before_result', 'counted_after_result', 'computed_in'}:
            return False
        total = before[0] + before[1]
        if after[0] + after[1] != total or after[1] < before[1]:
            return False
        if sum(before[2].values()) != total or sum(after[2].values()) != total:
            return False
        return all(count <= before[2].get(role, 0) for role, count in after[2].items()
                   if role != here.computed_in['role'])
    except (KeyError, TypeError, AttributeError):
        return False


def differences(kind: str, old: dict, new: dict, here: ThisTree) -> tuple:
    """How a record in the tree differs from the same record in the backup.

    kind: the kind of list.  old: the backup's record.  new: the tree's.  here: what the allowed differences of
    this game are judged against.
    Returns (the fields that differ and are not allowed, sorted; the names of the allowed differences used). For
    example (['content.barrels.MAIN.top'], ['TIME']) for a forecast whose TOP numbers differ; ([], []) for one
    that is the same.
    """
    if kind in (PREVAILING, EXPLORATORY):
        not_allowed = differences_of_fields(without(old, 'audit'), without(new, 'audit'))
        used = []
        if old.get('audit') != new.get('audit'):
            if audit_moved_only_as_allowed(old.get('audit'), new.get('audit'), here):
                used.append('AUDIT_SPLIT')
            else:
                not_allowed = sorted(not_allowed + ['audit'])
        return not_allowed, used if not not_allowed else []
    old_envelope, new_envelope = old.get('envelope'), new.get('envelope')
    if not isinstance(old_envelope, dict) or not isinstance(new_envelope, dict):
        return differences_of_fields(old, new), []
    used, not_allowed = [], []
    results_fields = ('results_version', 'results_sha256')
    old_file = tuple(old_envelope.get(name, MISSING) for name in results_fields)
    new_file = tuple(new_envelope.get(name, MISSING) for name in results_fields)
    if old_file != new_file and new_file == here.results_now and old_file in here.results_known:
        used.append('RESULTS_FILE')
        old_envelope = without(without(old_envelope, results_fields[0]), results_fields[1])
        new_envelope = without(without(new_envelope, results_fields[0]), results_fields[1])
    for name in sorted(set(old_envelope) | set(new_envelope)):
        a, b = old_envelope.get(name, MISSING), new_envelope.get(name, MISSING)
        if a == b:
            continue
        if MISSING not in (a, b) and name == 'time':
            used.append('TIME')
        elif MISSING not in (a, b) and name == 'computed_in' and b == here.computed_in:
            used.append('COMPUTED_IN')
        elif kind == FORECASTS and name == 'target_result_on_file' and a is False and b is True:
            used.append('MADE_LATER')
        else:
            not_allowed.append(f'envelope.{name}')
    not_allowed = sorted(not_allowed + differences_of_fields(without(old, 'envelope'), without(new, 'envelope')))
    return not_allowed, used if not not_allowed else []


def differences_of_fields(old: dict, new: dict) -> list:
    """Every field in which two records differ, exactly, sorted: for example ['content.x']."""
    a, b = leaves(old), leaves(new)
    return sorted(name for name in set(a) | set(b) if a.get(name, MISSING) != b.get(name, MISSING))


# ---------------------------------------------------------------- comparing two lists

class Findings:
    """What the comparison of one game's lists of one kind found.

    lists: how many lists were compared.  lines: how many lines the backup and the tree hold (a pair).
    missing, unexpected: (method or None, draw or 'the list', 'header') of each.  changed: (method, draw or
    'header', fields).  allowed: Counter of the allowed differences used, by name.
    """

    def __init__(self) -> None:
        self.lists = 0
        self.lines = [0, 0]
        self.missing, self.unexpected, self.changed = [], [], []
        self.allowed = Counter()

    def found_any(self) -> bool:
        """Whether any record is missing, unexpected or changed."""
        return bool(self.missing or self.unexpected or self.changed)


def compare_list(kind: str, method, old_data, new_data, here: ThisTree, findings: Findings, where: str) -> None:
    """Compare one list of the backup with the same list of the tree, and add what was found to findings.

    old_data, new_data: the file's bytes in the backup and in the tree, or None where it has none.
    method: the method the list is of, or None for a series.  where: the file's name in the tree.
    Refuses (Refused) a list that cannot be read.
    """
    findings.lists += 1
    old = parse_list(old_data, f'the backup: {where}') if old_data is not None else None
    new = parse_list(new_data, f'the tree: {where}') if new_data is not None else None
    old_lines = by_draw(kind, old[1], f'the backup: {where}') if old else {}
    new_lines = by_draw(kind, new[1], f'the tree: {where}') if new else {}
    findings.lines[0] += len(old_lines)
    findings.lines[1] += len(new_lines)
    if old is None:
        findings.unexpected.append((method, 'the list', where))
    elif new is None:
        findings.missing.append((method, 'the list', where))
    elif old[0] != new[0]:
        findings.changed.append((method, 'header', differences_of_fields(old[0], new[0])))
    for draw in sorted(set(old_lines) - set(new_lines)):
        findings.missing.append((method, draw, ''))
    for draw in sorted(set(new_lines) - set(old_lines)):
        findings.unexpected.append((method, draw, ''))
    for draw in sorted(set(old_lines) & set(new_lines)):
        not_allowed, used = differences(kind, old_lines[draw], new_lines[draw], here)
        if not_allowed:
            findings.changed.append((method, draw, not_allowed))
        findings.allowed.update(used)


# ---------------------------------------------------------------- the whole comparison

def engine_of(data) -> str:
    """The engine fingerprint an INFRASTRUCTURE file holds, shortened to 12 characters, or 'none recorded'."""
    if data is None:
        return 'none recorded'
    found = re.search(rb'^fingerprint = ([0-9a-f]{64})\r?$', data, re.MULTILINE)
    return found[1].decode('ascii')[:12] + '...' if found else 'none recorded'


def say_findings(game_id: str, kind: str, findings: Findings, say) -> None:
    """Say what the comparison of one game's lists of one kind found: one line of counts, then each finding,
    at most NAMED_AT_MOST of each kind."""
    used = ', '.join(f'{name} {times}' for name, times in sorted(findings.allowed.items())) or 'none'
    say(f'{game_id}: {kind}: {findings.lists} lists, {findings.lines[0]} lines in the backup and '
        f'{findings.lines[1]} in the tree; missing {len(findings.missing)}, unexpected {len(findings.unexpected)}, '
        f'changed {len(findings.changed)}; allowed differences used: {used}')
    for word, found in (('MISSING', findings.missing), ('UNEXPECTED', findings.unexpected),
                        ('CHANGED', findings.changed)):
        for method, draw, detail in found[:NAMED_AT_MOST]:
            what = f'{method} ' if method else ''
            at = f'draw {draw}' if isinstance(draw, int) else draw
            fields = (': ' + ', '.join(detail)) if word == 'CHANGED' else (f' ({detail})' if detail else '')
            say(f'  {word:<10} {game_id} {kind} {what}{at}{fields}')
        if len(found) > NAMED_AT_MOST:
            say(f'  ... and {len(found) - NAMED_AT_MOST} more {word.lower()}')


def compare(tree_root: Path, backup_name: str, say=print) -> int:
    """Compare the science of the DEV tree at tree_root with that in one of its backups. Writes nothing.

    backup_name: a file name in DEV's backup folder, or a full path.  say: prints one line.
    Returns EXIT_SAME, EXIT_DIFFERENT or EXIT_REFUSED.
    """
    from research.research_job import GAMES
    from research.settings import SettingsRefused
    from research.tree_lock import LOCK_NAME, RECORDS_FOLDER, LaunchRefused, enter_tree
    import tree_tools
    try:
        settings = enter_tree(Path(tree_root), must_be='DEV')
        root = settings.tree_root
        if (root / RECORDS_FOLDER / LOCK_NAME).exists():
            raise Refused(f'{root / RECORDS_FOLDER / LOCK_NAME} exists: a command is running in this tree. Run '
                          f'this comparison when it has finished.')
        path = tree_tools.find_backup(settings, 'DEV', backup_name)
        names = set(tree_tools.check_backup(path, settings, 'DEV'))
        computed_here = {'role': settings.role, 'tree_root': str(root)}
        say(f'COMPARE SCIENCE WITH BACKUP - the DEV tree at {root} - the backup {path}')
        say('Read-only: nothing is written. Every field of every record is compared exactly, except these, each '
            'only as its rule says:')
        for name, kinds, field, rule, why in ALLOWED_DIFFERENCES:
            say(f'  {name}: {field} of {" and ".join(kinds)}: {rule}. Why: {why}')
        with zipfile.ZipFile(path) as archive:
            def from_backup(name: str):
                """A file's bytes in the backup, or None if it has none."""
                return archive.read(name) if name in names else None

            def from_tree(name: str):
                """A file's bytes in the tree, or None if it has none."""
                return (root / name).read_bytes() if (root / name).is_file() else None

            infrastructure = f'{RESEARCH}/INFRASTRUCTURE'
            old_engine, new_engine = engine_of(from_backup(infrastructure)), engine_of(from_tree(infrastructure))
            say(f'The engine the stored results were made with: in the backup {old_engine}; in the tree '
                f'{new_engine}.')
            if old_engine == new_engine:
                say('NOTE: the same engine fingerprint made both. How many lines were made again since the backup '
                    'shows below as TIME; where none were, SAME shows only that nothing changed.')
            backup_science = sorted(name for name in names if science_name(name))
            tree_science = tree_science_names(root)
            different = False
            for game_id in GAMES:
                master = f'{SOURCE_DATA}/{game_id}_results_master.csv'
                old_master, new_master = from_backup(master), from_tree(master)
                if old_master is None and new_master is None:
                    say(f'{game_id}: no accepted results in the backup or the tree: nothing to compare.')
                    continue
                if old_master != new_master:
                    raise Refused(f'{game_id}: the accepted results ({master}) are not the same in the backup and '
                                  f'the tree, so the science made from them cannot be compared. The comparison '
                                  f'needs the tree\'s job run with --no-update after the backup.')
                results_now, results_known = results_versions(root, game_id)
                here = ThisTree(computed_here, results_now, results_known)
                say(f'{game_id}: the accepted results are the same file in both (version {results_now[0]}; the '
                    f'version ledger records {len(results_known)}).')
                for kind in (FORECASTS, SCORES, PREVAILING, EXPLORATORY):
                    findings = Findings()
                    files = sorted({name for name in backup_science + tree_science
                                    if science_name(name)[:2] == (game_id, kind)})
                    for name in files:
                        compare_list(kind, science_name(name)[2], from_backup(name), from_tree(name), here,
                                     findings, name)
                    say_findings(game_id, kind, findings, say)
                    different |= findings.found_any()
    except (Refused, SettingsRefused, LaunchRefused, tree_tools.CommandRefused) as refusal:
        say(f'REFUSED: {refusal}')
        say('RESULT: NOT COMPARED.')
        return EXIT_REFUSED
    except OSError as fault:
        say(f'REFUSED: a file could not be read ({type(fault).__name__}: {fault}).')
        say('RESULT: NOT COMPARED.')
        return EXIT_REFUSED
    if different:
        say('RESULT: DIFFERENT: some records are missing, unexpected or changed (named above). Do not install. '
            'Keep the backup, and report it.')
        return EXIT_DIFFERENT
    say('RESULT: SAME: every forecast, score and OV-1 line of the tree is the same as in the backup, but for the '
        'allowed differences listed above.')
    return EXIT_SAME


def main(arguments) -> int:
    """The command line: one argument, the backup. Returns the exit code of compare(), or EXIT_REFUSED."""
    if len(arguments) != 1:
        print('Usage, in DEV\'s folder: .venv\\Scripts\\python.exe -I -B deploy\\compare_science_with_backup.py '
              '<backup>   (a file name in DEV\'s backup folder, or a full path)')
        return EXIT_REFUSED
    sys.path[:0] = [str(folder) for folder in IMPORT_FOLDERS]
    return compare(TREE_ROOT, arguments[0])


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
