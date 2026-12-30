"""Compare the science a DEV tree holds now with the science in one of its own backups, record by record.

What this file is for
    The proof that a change of the engine moved no science. Before a pull that changes the engine, the owner
    makes a backup of DEV; after it, DEV's own job (with --no-update) makes every result again with the new
    engine. This tool then compares the tree with the backup:
      - the methods: which methods the tree's software holds (the roster), and each method's establishment
        (its IN_PLACE_SINCE file, which also holds its fingerprint) and retirement (its I_AM_RETIRED file),
        byte for byte, so that a retirement or an establishment that no stored line shows yet is still seen;
      - for each game, every record: each method's forecast list and score list, and both OV-1 series, header
        and line by line.
    A thing is missing (in the backup, not in the tree), unexpected (in the tree, not in the backup) or changed
    (in both, and different). It says each, and ends SAME only if there is none.

    Making a record again necessarily changes a few fields that say when and where it was made, not what it
    says. Those fields, and the one direction each may change in, are listed in ALLOWED_DIFFERENCES below, each
    with its reason; nothing else is forgiven, and the tool prints the list and how often each was used. Every
    other field is compared exactly, and by type as well as value (true is not 1, and 1 is not 1.0): every
    forecast's content (what the method was given, as a digest, and all it computed) and its digest, every
    score's content, every list's header, and every OV-1 line's content (its cohort, weights, X, Z, logarithms
    and score). The accepted results themselves must be the same file in the backup and the tree, or nothing is
    compared. A list is compared draw by draw, and its lines must ascend by draw as the engine requires: a list
    that does not is not compared (exit 2), like one that cannot be read.

    It is read-only: it writes nothing anywhere, takes no lock, and refuses while the tree's lock exists (a
    command is running). It reads no draw value for itself and prints none: it compares records as they are.
    The reports are not compared: they are print-outs made from these records, and the reporting work changed
    them on purpose. SCIENCE_IDENTITY.json and INFRASTRUCTURE are not compared either: they say what the records
    were made from, which is what a rebuild changes; the tool prints both engine fingerprints instead, and the
    Python and package versions the last research job recorded in the backup's job log and in the tree's (for
    the record of the proof; they are no part of the result).

    Usage, in DEV's folder, with DEV's own Python:
        .venv\\Scripts\\python.exe -I -B infrastructure\\deploy\\compare_science_with_backup.py <backup>
    <backup>: a file name in DEV's backup folder, or a full path. Exit codes: 0 SAME; 1 DIFFERENT; 2 refused
    (nothing was compared, or the comparison could not be completed; the message says why).

Which part of the design it carries out
    doc/Predictive_Randomness_Reporting_Design_And_Specification_Amendment_A1_v0_5.md (RAT-74) A12 (the proof in
    DEV: every forecast's content and digest, every score, both OV-1 series, each method's identity, targets and
    establishment draw; the envelope alone set aside, every normalising stated; the environment's versions
    recorded) and the code plan v0.2 section 8 (retirement too; missing, unexpected and changed apart; exit 0, 1
    or 2); decision log entries 451 and 452; the reviewer's PROOF-C01 to PROOF-C03 of its reading of this tool.

Which of the project's own modules it uses
    infrastructure.shared.settings    pc_name: this PC's name, which a line made again here records; SettingsRefused
    infrastructure.shared.tree_lock   enter_tree (the folder is the DEV tree its settings say), LOCK_NAME,
                                      RECORDS_FOLDER
    research.method_flags             the names of a method's IN_PLACE_SINCE and I_AM_RETIRED files
    research.ov1_ledger               the two series' file names
    research.reader                   results_on_file, results_paths: the accepted results' version and last draw now,
                                      and the version ledger
    research.research_job             GAMES, JOB_LOG
    research.variant_folders          how a method's folder is known (its declaration or its method.py)
    research.variant_lists            the folders and names of the lists
    (its own)                         find_backup and check_backup: finding the backup the owner named, and checking it
                                      before anything is read (S8 v0.5 section 3: the tool keeps its own; it reads the
                                      backup's role from either form of the settings file inside it)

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
import zlib
from collections import Counter
from pathlib import PurePosixPath
from dataclasses import dataclass
from pathlib import Path

# The tree this program lies in: <tree>/infrastructure/deploy/compare_science_with_backup.py.
TREE_ROOT = Path(__file__).resolve().parents[2]
# The folders Python imports the project's code from: the engine, the methods, the tree itself (for the package
# infrastructure), and DEV's tools.
IMPORT_FOLDERS = (TREE_ROOT / 'src', TREE_ROOT / 'src' / 'methods', TREE_ROOT, TREE_ROOT / 'infrastructure' / 'deploy')

# The exit codes: no record missing, unexpected or changed; some are; nothing could be compared, or not all.
EXIT_SAME, EXIT_DIFFERENT, EXIT_REFUSED = 0, 1, 2
# The kinds of list compared. A method has a forecast list and a score list for each game; a game has two series.
FORECASTS, SCORES, PREVAILING, EXPLORATORY = 'forecasts', 'scores', 'prevailing OV-1 series', 'OV-1 series over all'
# The fields that may differ between a record in the backup and the same record made again, and how. Each entry:
# (its name, the kinds of list it applies to, the field, the rule, why the rule is justified). Nothing else may
# differ. The rules are applied by differences() below, one branch for each name.
ALLOWED_DIFFERENCES = (
    ('TIME', (FORECASTS, SCORES), 'envelope.time', 'any value',
     'the clock time at which the line was computed: a line made again is made later. Nothing reads it.'),
    ('COMPUTED_IN', (FORECASTS, SCORES), 'envelope.computed_in',
     "may become this tree's own role, folder and PC",
     'which tree and PC computed the line: a line made again is computed in this tree, on this PC (the PC was '
     'added by the integrated design, S3 v0.5, RAT-163; nothing else about the line may differ). A line the '
     'backup has from another tree (after Copy_From_PROD data DEV) may become this tree\'s, never another\'s.'),
    ('RESULTS_FILE', (FORECASTS, SCORES), 'envelope.results_version and envelope.results_sha256',
     'may change from a version the game\'s version ledger records to the version on file now, never to another',
     'which version of the accepted results file the line was computed with: a line made again is computed with '
     'the file as it is now, which is the same file in the backup and the tree (checked first). What a method was '
     'given is in its forecast\'s content (permitted_view_digest, a digest of exactly the earlier draws it saw), '
     'and what was scored is in its score\'s content (the numbers drawn): both are compared exactly, so a change '
     'to any draw a line depends on still shows.'),
    ('MADE_LATER', (FORECASTS,), 'envelope.target_result_on_file',
     'may change from false to true, never back, and only for a draw whose result is on file now',
     'whether the draw\'s result was on file when the forecast was made: a forecast made again for a draw '
     'whose result has since arrived is made with the result on file. It is bookkeeping about the tree\'s '
     'files, not part of the forecast; the forecast\'s content, which is all the method computed, is compared.'),
    ('AUDIT_SPLIT', (PREVAILING, EXPLORATORY), 'audit',
     'whole counts, none negative, with the same total; counts may move from before the result to after it, and '
     'to this tree\'s role, never back',
     'an OV-1 line\'s audit counts its counted forecasts by MADE_LATER and COMPUTED_IN: it moves only as they '
     'do. The number counted, and the line\'s whole content, are compared exactly.'),
)
# How many records of each kind of finding are named, for each game and kind of list; the counts are always given.
NAMED_AT_MOST = 20
# Where a tree keeps what is compared, from its folder; and the program every method's folder holds.
RESEARCH = 'results/research'
SOURCE_DATA = 'source_data'
METHODS = 'src/methods'
METHOD_PROGRAM = 'method.py'
# What a finding says where two records differ and no one field can be named.
WHOLE_RECORD = 'the record as a whole'
# The three fields of an OV-1 line's audit.
AUDIT_BEFORE, AUDIT_AFTER, AUDIT_WHERE = 'counted_before_result', 'counted_after_result', 'computed_in'


@dataclass(frozen=True)
class ThisTree:
    """What the allowed differences of one game are judged against.

    computed_in: this tree's own, as a line computed here records it, for example {'role': 'DEV', 'tree_root':
    'E:\\...\\a_p_r_i_r_DEV', 'pc': '3900X'}.
    results_now: (version, SHA-256) of the game's accepted results on file now.
    results_known: every (version, SHA-256) the game's version ledger records, the one now included.
    last_draw: the last draw of the accepted results on file now.
    """
    computed_in: dict
    results_now: tuple = (None, None)
    results_known: frozenset = frozenset()
    last_draw: int = 0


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
    a line that has none, or whose draw is not a whole number (true is not a draw)."""
    content = record.get('content')
    name = 'draw' if kind in (PREVAILING, EXPLORATORY) else 'target'
    key = content.get(name) if isinstance(content, dict) else None
    if type(key) is not int:
        raise Refused(f'{where}: a line names no draw, so it cannot be compared.')
    return key


def results_now(tree_root: Path, game_id: str) -> tuple:
    """(results_now, results_known, last_draw) of a game in the tree, for ThisTree: the version and SHA-256 its
    version ledger gives the accepted results on file now and their last draw (through the engine's own reader,
    which checks that they agree), and every (version, SHA-256) the ledger records. Refuses (Refused) if they
    cannot be read."""
    from research.reader import ResultsRefused, results_on_file, results_paths
    try:
        now = results_on_file(tree_root, game_id)
        rows = list(csv.DictReader(io.StringIO(results_paths(tree_root, game_id)[1].read_text(encoding='ascii'))))
        known = frozenset((int(row['version']), row['master_sha256']) for row in rows)
    except (ResultsRefused, OSError, ValueError, KeyError, UnicodeDecodeError) as fault:
        raise Refused(f'{game_id}: the accepted results or their version ledger cannot be read ({fault}).') from None
    return (now.version, now.sha256), known, now.last_draw


def lines_by_draw(kind: str, lines: list, where: str) -> dict:
    """{draw: line} of a list's lines, which must ascend by draw as the engine requires of every list (so no draw
    has two lines). Refuses (Refused) a list whose lines do not: the engine would not accept it, and a
    comparison draw by draw would hide its order (the reviewer's PROOF-C02)."""
    found, last = {}, None
    for line in lines:
        key = key_of(kind, line, where)
        if last is not None and key <= last:
            raise Refused(f'{where}: the line for draw {key} follows the line for draw {last}. The lines of a '
                          f'list ascend by draw, one a draw; the engine accepts no other, so this list cannot be '
                          f'compared.')
        found[key] = line
        last = key
    return found


# ---------------------------------------------------------------- comparing two records

def exact(value) -> str:
    """A value read from a record, as one text that is equal only for an equal value of the same type: true is
    not 1, 1 is not 1.0, and a dictionary's keys are taken in order of name. Every comparison of two values here
    is a comparison of these texts (the reviewer's PROOF-C02: Python's own == holds True equal to 1). For example
    exact(True) is 'true', exact(1) is '1' and exact({'b': 1.0, 'a': [1]}) is '{"a":[1],"b":1.0}'."""
    return json.dumps(value, sort_keys=True, separators=(',', ':'))


def leaves(record, path: str = '') -> dict:
    """{field: value} of a record, its nested dictionaries opened out: for example leaves({'a': {'b': 1}, 'c': [2]})
    is {'a.b': 1, 'c': [2]}. A list is one value, compared whole."""
    if not isinstance(record, dict) or not record:
        return {path: record}
    found = {}
    for name, value in record.items():
        found.update(leaves(value, f'{path}.{name}' if path else name))
    return found


def differences_of_fields(old: dict, new: dict) -> list:
    """Every field in which two records differ, exactly and by type, sorted: for example ['content.x']; [] only
    if the two are the same throughout. Whether they differ is decided on the whole records; the fields are
    their names, and WHOLE_RECORD stands where they differ and no field's name shows it."""
    if exact(old) == exact(new):
        return []
    a, b = leaves(old), leaves(new)
    names = sorted(name or WHOLE_RECORD for name in set(a) | set(b)
                   if name not in a or name not in b or exact(a[name]) != exact(b[name]))
    return names or [WHOLE_RECORD]


def is_count(value) -> bool:
    """Whether a value is a whole number that is not negative (and not true or false)."""
    return type(value) is int and value >= 0


def audit_counts(audit) -> tuple | None:
    """(counted before the result, counted after it, {role: counted}) of an OV-1 line's audit, or None if it is
    not an audit: exactly its three fields, every count a whole number that is not negative, and the roles'
    counts adding up to the number counted."""
    if not isinstance(audit, dict) or set(audit) != {AUDIT_BEFORE, AUDIT_AFTER, AUDIT_WHERE}:
        return None
    before, after, where = audit[AUDIT_BEFORE], audit[AUDIT_AFTER], audit[AUDIT_WHERE]
    if not (is_count(before) and is_count(after) and isinstance(where, dict)
            and all(is_count(count) for count in where.values()) and sum(where.values()) == before + after):
        return None
    return before, after, where


def audit_moved_only_as_allowed(old, new, here: ThisTree) -> bool:
    """AUDIT_SPLIT: whether an OV-1 line's audit in the tree differs from the backup's only as MADE_LATER and
    COMPUTED_IN allow: both are audits (audit_counts); the same number counted; no fewer counted as made after
    the result; and no more counted as computed in any tree but this one."""
    before, after = audit_counts(old), audit_counts(new)
    if before is None or after is None:
        return False
    return (after[0] + after[1] == before[0] + before[1] and after[1] >= before[1]
            and all(count <= before[2].get(role, 0) for role, count in after[2].items()
                    if role != here.computed_in['role']))


def results_pair(envelope: dict):
    """(version, SHA-256) of the accepted results a line's envelope names, or None unless the version is a whole
    number and the SHA-256 a text."""
    version, sha256 = envelope.get('results_version'), envelope.get('results_sha256')
    return (version, sha256) if type(version) is int and type(sha256) is str else None


def differences(kind: str, old: dict, new: dict, here: ThisTree) -> tuple:
    """How a record in the tree differs from the same record in the backup.

    kind: the kind of list.  old: the backup's record.  new: the tree's.  here: what the allowed differences of
    this game are judged against.
    Returns (the fields that differ and are not allowed, sorted; the names of the allowed differences used). For
    example (['content.barrels.MAIN.top'], []) for a forecast whose TOP numbers differ; ([], ['TIME']) for one
    made again later and otherwise the same; ([], []) for one that is the same.
    Every field that differs is found first (differences_of_fields); a rule of ALLOWED_DIFFERENCES then forgives
    its own field, and only when its condition holds; whatever is left is not allowed.
    """
    differing = differences_of_fields(old, new)
    forgiven, used = set(), []

    def under(*fields) -> set:
        """The differing fields that are one of these fields or lie inside one."""
        return {name for name in differing if any(name == field or name.startswith(field + '.') for field in fields)}

    def forgive(rule: str, fields: set) -> None:
        """Note that a rule forgives these fields."""
        forgiven.update(fields)
        used.append(rule)

    if kind in (PREVAILING, EXPLORATORY):
        if under('audit') and audit_moved_only_as_allowed(old.get('audit'), new.get('audit'), here):
            forgive('AUDIT_SPLIT', under('audit'))
    elif isinstance(old.get('envelope'), dict) and isinstance(new.get('envelope'), dict):
        before, after = old['envelope'], new['envelope']
        if under('envelope.time') and 'time' in before and 'time' in after:
            forgive('TIME', under('envelope.time'))
        if (under('envelope.computed_in') and 'computed_in' in before
                and exact(after.get('computed_in')) == exact(here.computed_in)):
            forgive('COMPUTED_IN', under('envelope.computed_in'))
        results = under('envelope.results_version', 'envelope.results_sha256')
        if results and results_pair(after) == here.results_now and results_pair(before) in here.results_known:
            forgive('RESULTS_FILE', results)
        if (kind == FORECASTS and under('envelope.target_result_on_file')
                and before.get('target_result_on_file') is False and after.get('target_result_on_file') is True
                and new['content']['target'] <= here.last_draw):
            forgive('MADE_LATER', under('envelope.target_result_on_file'))
    not_allowed = sorted(set(differing) - forgiven)
    return not_allowed, used if not not_allowed else []


# ---------------------------------------------------------------- comparing two lists

class Findings:
    """What one part of the comparison found (one game's lists of one kind; or the methods).

    lists: how many lists were compared.  lines: how many lines the backup and the tree hold (a pair).
    missing, unexpected, changed: each finding as the words that name it, for example 'E_901/TOY_A_V1 draw 1150'
    or, changed, 'E_901/TOY_A_V1 draw 1150: content.x'.  allowed: Counter of the allowed differences used, by
    name.
    """

    def __init__(self) -> None:
        self.lists = 0
        self.lines = [0, 0]
        self.missing, self.unexpected, self.changed = [], [], []
        self.allowed = Counter()

    def found_any(self) -> bool:
        """Whether anything is missing, unexpected or changed."""
        return bool(self.missing or self.unexpected or self.changed)


def compare_list(kind: str, method, old_data, new_data, here: ThisTree, findings: Findings, where: str) -> None:
    """Compare one list of the backup with the same list of the tree, and add what was found to findings.

    old_data, new_data: the file's bytes in the backup and in the tree, or None where it has none.
    method: the method the list is of, or None for a series.  where: the file's name in the tree.
    Refuses (Refused) a list that cannot be read or whose lines do not ascend by draw.
    """
    findings.lists += 1
    whose = f'{method} ' if method else ''
    old = parse_list(old_data, f'the backup: {where}') if old_data is not None else None
    new = parse_list(new_data, f'the tree: {where}') if new_data is not None else None
    old_lines = lines_by_draw(kind, old[1], f'the backup: {where}') if old else {}
    new_lines = lines_by_draw(kind, new[1], f'the tree: {where}') if new else {}
    findings.lines[0] += len(old_lines)
    findings.lines[1] += len(new_lines)
    if old is None:
        findings.unexpected.append(f'{whose}the list ({where})')
    elif new is None:
        findings.missing.append(f'{whose}the list ({where})')
    elif differences_of_fields(old[0], new[0]):
        findings.changed.append(f'{whose}header: ' + ', '.join(differences_of_fields(old[0], new[0])))
    for draw in sorted(set(old_lines) - set(new_lines)):
        findings.missing.append(f'{whose}draw {draw}')
    for draw in sorted(set(new_lines) - set(old_lines)):
        findings.unexpected.append(f'{whose}draw {draw}')
    for draw in sorted(set(old_lines) & set(new_lines)):
        not_allowed, used = differences(kind, old_lines[draw], new_lines[draw], here)
        if not_allowed:
            findings.changed.append(f'{whose}draw {draw}: ' + ', '.join(not_allowed))
        findings.allowed.update(used)


# ---------------------------------------------------------------- comparing the methods

def method_identities(names) -> set:
    """The methods a tree's software holds, from its files' names: every family/variant whose folder under
    src/methods holds a declaration or a method.py, as the engine knows a method's folder; for example
    {'E_002/RECUR_MEAN_ALL_V1', ...}."""
    from research.variant_folders import DECLARATION_NAME, FAMILY_FOLDER_PATTERN
    found = set()
    for name in names:
        parts = name.split('/')
        if (len(parts) == 5 and '/'.join(parts[:2]) == METHODS and FAMILY_FOLDER_PATTERN.match(parts[2])
                and parts[4] in (DECLARATION_NAME, METHOD_PROGRAM)):
            found.add(f'{parts[2]}/{parts[3]}')
    return found


def tree_method_file_names(tree_root: Path) -> list:
    """The name of every file that lies directly in a method's folder of the tree, from the tree's folder."""
    return sorted(path.relative_to(tree_root).as_posix() for path in (Path(tree_root) / METHODS).glob('*/*/*')
                  if path.is_file())


def flag_fields(data: bytes, where: str) -> dict:
    """{key: value} of a small file's "key = value" lines, only to name what differs between two of them: a
    comment line stands under 'a comment line', any other line under its own text.

    where: the file, for the message, for example 'E_901/TOY_A_V1 I_AM_RETIRED in the tree'.
    Refuses (research.windows_text.TextRefused) bytes that are not project text: strict, so that nothing replaced
    is ever compared as data (RAT-142); the caller names the file as changed, with the refusal's words."""
    from research.windows_text import text_of
    found = {}
    for line in text_of(data, where).splitlines():
        key, separator, value = line.partition(' = ')
        if line.lstrip().startswith(';'):
            found['a comment line'] = line
        else:
            found[key.strip() if separator else line] = value.strip()
    return found


def compare_methods(backup_names, tree_names, from_backup, from_tree) -> Findings:
    """Compare the methods of the backup with those of the tree (the reviewer's PROOF-C01): the roster, and for
    each method in both its IN_PLACE_SINCE (its fingerprint, and each game's establishment draw) and its
    I_AM_RETIRED (each game's retirement draw, and the reason), byte for byte. No rule forgives anything here: a
    rebuild after a change of the engine writes neither file.

    backup_names, tree_names: the names of the files in the backup and of the tree's method folders.
    from_backup, from_tree: give a file's bytes from its name, or None.
    Returns the Findings: a method, or one of its two files, missing or unexpected; a file changed, with the keys
    that differ.
    """
    from research.method_flags import IN_PLACE_NAME, RETIRED_NAME
    from research.windows_text import TextRefused
    old, new = method_identities(backup_names), method_identities(tree_names)
    findings = Findings()
    findings.lines = [len(old), len(new)]
    findings.missing += [f'{identity} (the method\'s software)' for identity in sorted(old - new)]
    findings.unexpected += [f'{identity} (the method\'s software)' for identity in sorted(new - old)]
    for identity in sorted(old & new):
        findings.lists += 1
        for file_name in (IN_PLACE_NAME, RETIRED_NAME):
            name = f'{METHODS}/{identity}/{file_name}'
            before, after = from_backup(name), from_tree(name)
            if before == after:
                continue
            if after is None:
                findings.missing.append(f'{identity} {file_name}')
            elif before is None:
                findings.unexpected.append(f'{identity} {file_name}')
            else:
                try:
                    a = flag_fields(before, f'{identity} {file_name} in the backup')
                    b = flag_fields(after, f'{identity} {file_name} in the tree')
                except TextRefused as refusal:      # the bytes differ; their keys cannot be named
                    findings.changed.append(f'{identity} {file_name}: its bytes ({refusal})')
                    continue
                keys = sorted(key for key in set(a) | set(b) if a.get(key) != b.get(key))
                findings.changed.append(f'{identity} {file_name}: ' + (', '.join(keys) or 'its bytes'))
    return findings


# ---------------------------------------------------------------- the whole comparison

def engine_of(data) -> str:
    """The engine fingerprint an INFRASTRUCTURE file holds, shortened to 12 characters, or 'none recorded'."""
    if data is None:
        return 'none recorded'
    found = re.search(rb'^fingerprint = ([0-9a-f]{64})\r?$', data, re.MULTILINE)
    return found[1].decode('ascii')[:12] + '...' if found else 'none recorded'


def environment_of(data, where: str = 'the job log') -> dict | None:
    """The Python and package versions the last research job recorded, from a job log's bytes: {'python':
    '3.15.0', 'packages': {'numpy': '2.5.5', ...}}; None if there is no job log or no line of it records them.
    where: which job log, for the message. Refuses (Refused) a job log that is not project text, strictly
    (RAT-142): nothing replaced is ever read as data."""
    from research.windows_text import TextRefused, text_of
    found = None
    try:
        text = text_of(data or b'', where)
    except TextRefused as refusal:
        raise Refused(f'{refusal} Report this; nothing was compared.') from None
    for line in text.splitlines():
        try:
            record = json.loads(line)
        except json.JSONDecodeError:
            continue
        if isinstance(record, dict) and isinstance(record.get('python'), str) \
                and isinstance(record.get('packages'), dict):
            found = {'python': record['python'], 'packages': record['packages']}
    return found


def say_environments(old, new, say) -> None:
    """Say the Python and package versions the last research job recorded in the backup and in the tree (A12:
    the environment's versions are recorded with the proof). They are no part of the result."""
    def words(environment) -> str:
        """One environment in words, or 'none recorded'."""
        if environment is None:
            return 'none recorded'
        return f'Python {environment["python"]}; ' + '; '.join(f'{name} {version}' for name, version
                                                                in sorted(environment['packages'].items()))

    where = 'The Python and packages the last research job recorded (records/JOB_LOG.jsonl; no part of the result)'
    if old is not None and exact(old) == exact(new):
        say(f'{where}: the same in the backup and the tree: {words(new)}.')
        return
    say(f'{where}: in the backup: {words(old)}.')
    say(f'  in the tree: {words(new)}.')
    if old is not None and new is not None:
        a, b = dict(old['packages'], Python=old['python']), dict(new['packages'], Python=new['python'])
        say('  THEY DIFFER in: ' + '; '.join(f'{name} {a.get(name, "absent")} -> {b.get(name, "absent")}'
                                             for name in sorted(set(a) | set(b)) if a.get(name) != b.get(name))
            + '. Results made in different environments can differ for that reason alone (A12).')


def say_findings(title: str, prefix: str, findings: Findings, say) -> None:
    """Say what one part of the comparison found: its line of counts (title), then each finding, at most
    NAMED_AT_MOST of each kind, each as '  MISSING    <prefix> <the finding>'."""
    say(f'{title}; missing {len(findings.missing)}, unexpected {len(findings.unexpected)}, '
        f'changed {len(findings.changed)}')
    for word, found in (('MISSING', findings.missing), ('UNEXPECTED', findings.unexpected),
                        ('CHANGED', findings.changed)):
        for finding in found[:NAMED_AT_MOST]:
            say(f'  {word:<10} {prefix} {finding}')
        if len(found) > NAMED_AT_MOST:
            say(f'  ... and {len(found) - NAMED_AT_MOST} more {word.lower()}')


# What reading a damaged or unreadable ZIP raises.
UNREADABLE_ZIP = (OSError, zipfile.BadZipFile, zlib.error, EOFError)


def find_backup(settings, name: str) -> Path:
    """The backup ZIP the owner named: a full path, or a file name in DEV's backup folder. Refuses (Refused) if there
    is no such file."""
    typed = Path(name)
    for path in ((typed,) if typed.is_absolute() else (settings.backup_root / typed, typed.resolve())):
        if path.is_file():
            return path
    raise Refused(f'the backup "{name}" was not found (looked in {settings.backup_root}). Give a file name from that '
                  f'folder, or a full path.')


def check_backup(path: Path) -> list:
    """Check a backup before anything is read from it: a readable ZIP whose every file reads back whole, every name
    in it inside a tree, holding a settings file whose role, in either form of that file, is DEV. Returns the names
    of the files in it. Refuses (Refused) otherwise."""
    from infrastructure.shared.settings import SETTINGS_FILE_NAME, role_of_text
    from research.windows_text import TextRefused, text_of
    try:
        with zipfile.ZipFile(path) as archive:
            names = [info.filename for info in archive.infolist() if not info.is_dir()]
            damaged = archive.testzip()
            text = (text_of(archive.read(SETTINGS_FILE_NAME), SETTINGS_FILE_NAME) if SETTINGS_FILE_NAME in names
                    else None)
    except (*UNREADABLE_ZIP, TextRefused) as fault:
        raise Refused(f'{path} cannot be read as a backup ({type(fault).__name__}: {fault}). Use another '
                      f'backup.') from None
    if damaged:
        raise Refused(f'{path} is damaged: "{damaged}" in it does not read back whole. Use another backup.')
    outside = [name for name in names if name.startswith('/') or '\\' in name or ':' in name
               or '..' in PurePosixPath(name).parts]
    if outside:
        raise Refused(f'{path} holds a name that does not stay inside a tree ("{outside[0]}"): it is not one of '
                      f'this project\'s backups.')
    role = None if text is None else role_of_text(text, f'{path} / {SETTINGS_FILE_NAME}')
    if role != 'DEV':
        raise Refused(f'{path} is not the backup of a DEV tree (its settings file names the role {role or "none"}).')
    return names


def compare(tree_root: Path, backup_name: str, say=None) -> int:
    """Compare the science of the DEV tree at tree_root with that in one of its backups. Writes nothing.

    backup_name: a file name in DEV's backup folder, or a full path.  say: prints one line (by default
    research.windows_text.say_line).
    Returns EXIT_SAME, EXIT_DIFFERENT or EXIT_REFUSED.
    """
    from research.research_job import GAMES, JOB_LOG
    from research.windows_text import say_line
    say = say or say_line
    from infrastructure.shared.settings import SettingsRefused, pc_name
    from infrastructure.shared.tree_lock import LOCK_NAME, RECORDS_FOLDER, LaunchRefused, enter_tree
    try:
        settings = enter_tree(Path(tree_root), must_be='DEV')
        root = settings.tree_root
        if (root / RECORDS_FOLDER / LOCK_NAME).exists():
            raise Refused(f'{root / RECORDS_FOLDER / LOCK_NAME} exists: a command is running in this tree. Run '
                          f'this comparison when it has finished.')
        path = find_backup(settings, backup_name)
        names = set(check_backup(path))
        computed_here = {'role': settings.role, 'tree_root': str(root), 'pc': pc_name()}
        say(f'COMPARE SCIENCE WITH BACKUP - the DEV tree at {root} - the backup {path}')
        say('Read-only: nothing is written. Every field of every record is compared exactly, by type as well as '
            'value, except these, each only as its rule says:')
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
                say('NOTE: the same engine fingerprint made both. How many forecast and score lines were made again '
                    'since the backup shows below as TIME; where none were, SAME shows only that nothing changed.')
            say_environments(environment_of(from_backup(JOB_LOG), f'{JOB_LOG} in the backup'),
                             environment_of(from_tree(JOB_LOG), f'{JOB_LOG} in the tree'), say)
            methods = compare_methods(names, tree_method_file_names(root), from_backup, from_tree)
            say_findings(f'METHODS: {methods.lines[0]} in the backup and {methods.lines[1]} in the tree; the '
                         f'establishment (IN_PLACE_SINCE) and retirement (I_AM_RETIRED) files of the '
                         f'{methods.lists} in both compared byte for byte', 'method', methods, say)
            different = methods.found_any()
            backup_science = sorted(name for name in names if science_name(name))
            tree_science = tree_science_names(root)
            for game_id in GAMES:
                master = f'{SOURCE_DATA}/{game_id}_results_master.csv'
                old_master, new_master = from_backup(master), from_tree(master)
                if old_master is None and new_master is None:
                    stored = [name for name in backup_science + tree_science if science_name(name)[0] == game_id]
                    if stored:
                        raise Refused(f'{game_id}: neither the backup nor the tree holds accepted results '
                                      f'({master}), yet stored records of it exist ({stored[0]}, for one). '
                                      f'Records without the results they were made from cannot be compared.')
                    say(f'{game_id}: no accepted results and no stored records in the backup or the tree: nothing '
                        f'to compare.')
                    continue
                if old_master != new_master:
                    raise Refused(f'{game_id}: the accepted results ({master}) are not the same in the backup and '
                                  f'the tree, so the science made from them cannot be compared. The comparison '
                                  f'needs the tree\'s job run with --no-update after the backup.')
                here = ThisTree(computed_here, *results_now(root, game_id))
                say(f'{game_id}: the accepted results are the same file in both (version {here.results_now[0]}, '
                    f'through draw {here.last_draw}; the version ledger records {len(here.results_known)}).')
                for kind in (FORECASTS, SCORES, PREVAILING, EXPLORATORY):
                    findings = Findings()
                    files = sorted({name for name in backup_science + tree_science
                                    if science_name(name)[:2] == (game_id, kind)})
                    for name in files:
                        compare_list(kind, science_name(name)[2], from_backup(name), from_tree(name), here,
                                     findings, name)
                    used = ', '.join(f'{name} {times}' for name, times in sorted(findings.allowed.items()))
                    say_findings(f'{game_id}: {kind}: {findings.lists} lists, {findings.lines[0]} lines in the '
                                 f'backup and {findings.lines[1]} in the tree; allowed differences used: '
                                 f'{used or "none"}', f'{game_id} {kind}', findings, say)
                    different |= findings.found_any()
    except (Refused, SettingsRefused, LaunchRefused) as refusal:
        say(f'REFUSED: {refusal}')
        say('RESULT: NOT COMPARED.')
        return EXIT_REFUSED
    except OSError as fault:
        say(f'REFUSED: a file could not be read ({type(fault).__name__}: {fault}).')
        say('RESULT: NOT COMPARED.')
        return EXIT_REFUSED
    if different:
        say('RESULT: DIFFERENT: something is missing, unexpected or changed (named above). Do not install. Keep '
            'the backup, and report it.')
        return EXIT_DIFFERENT
    say('RESULT: SAME: the methods, each one\'s establishment and retirement, and every forecast, score and OV-1 '
        'line of the tree are the same as in the backup, but for the allowed differences listed above.')
    return EXIT_SAME


def main(arguments) -> int:
    """The command line: one argument, the backup. Returns the exit code of compare(), or EXIT_REFUSED."""
    if len(arguments) != 1:
        print('Usage, in DEV\'s folder: .venv\\Scripts\\python.exe -I -B '
              'infrastructure\\deploy\\compare_science_with_backup.py <backup>   '
              '(a file name in DEV\'s backup folder, or a full path)')
        return EXIT_REFUSED
    sys.path[:0] = [str(folder) for folder in IMPORT_FOLDERS]
    return compare(TREE_ROOT, arguments[0])


if __name__ == '__main__':
    sys.path[:0] = [str(folder) for folder in IMPORT_FOLDERS]
    from research.windows_text import set_up_standard_streams
    set_up_standard_streams()               # UTF-8, CRLF named outright (the UTF-8 amendment, RAT-142, rule 8)
    sys.exit(main(sys.argv[1:]))
