"""The inventory of a game's ranking reports, and the check that says which of them are stale.

What this file is for
    The reporting part keeps, in each game's reports folder, one small file, REPORT_INVENTORY.json: what the
    ranking reports were made by and from, which draws it holds reports for, how far they were last brought,
    whether ALL has established complete coverage, which workbooks were asked for, and which draws are pending
    after a failure. It is bookkeeping for keeping reports current, never an input to a scientific figure. It
    survives an engine rebuild, a stopped job and a one-game job; a reports folder the owner deletes starts again.

    At the start of every run the check compares what the reports were made from with the records now:
      - a different role, reporting part, engine, set of methods (a fingerprint, a first target, an establishment
        draw, a retirement), list of foreign methods, or results file whose earlier bytes changed, or a list
        file whose earlier bytes changed or that is shorter: every draw held is stale. The tree's folder is
        noted but is not compared: a tree that was moved does not make its reports again (the integrated
        design, S4 v0.4 section 2, RAT-163);
      - otherwise lines were only added at the ends of lists. The earliest draw among the added lines is found,
        and every report through that draw or a later one is stale; in ordinary running it is after the last
        draw reported, so nothing held is stale.
    A workbook through draw T also shows the forecasts for draw T+1 (RAT-80), so for workbooks an added forecast
    line for draw F makes the workbooks through F - 1 and later stale; a removed or changed one already makes
    everything stale above. The text reports hold one rank column for each sort with a text file, so a change of
    those sorts makes every text report stale and nothing else. This may make more again than is strictly stale
    (a retirement from a late draw, say); A10 allows that, and it never makes less.

Which part of the design it carries out
    doc/Predictive_Randomness_Reporting_Design_And_Specification_Amendment_A1_v0_5.md (RAT-74) A10 (which reports
    are stale; the inventory; interruption); the code plan v0.2 section 6 with the reviewer's C04 (an added line
    may be for an earlier draw); doc/Predictive_Randomness_Reporting_Numbers_Worksheets_Addition_v0_4.md (RAT-80)
    section 7 and section 10 reading 7, with the reviewer's clarification.

Which of the project's own modules it uses
    research.variant_lists      variant_list_paths: where each method's two lists are
    research.windows_text       windows_lines: the file is written with each line ending CRLF

What uses it
    reporting/report_job.py, and the tests.
"""
from __future__ import annotations

import hashlib
import json
import os
import stat
from dataclasses import dataclass, field
from pathlib import Path

from research import variant_lists as lists
from research.windows_text import text_of, windows_lines

# The file's name in a game's reports folder, and the form named inside it.
INVENTORY_NAME = 'REPORT_INVENTORY.json'
INVENTORY_FORMAT = 'REPORT_INVENTORY_V1'
# What a staleness limit is when every draw held is stale.
EVERYTHING = 'everything'
# The keys of a list's identity in the science identity, and the two kinds of report the check answers for.
LIST_KEYS = ('forecasts', 'scores')
TABLES, TEXT, WORKBOOKS = 'tables', 'text', 'workbooks'


class InventoryFault(ValueError):
    """An inventory file that cannot be used. The run treats the game as having none and says so."""


@dataclass
class Inventory:
    """What a game's reports folder holds, as the inventory notes it.

    made_from: what the reports were made by and from (made_from_now).  lists: {method identity: {'forecasts':
    [size, sha256] or None, 'scores': ...}}.  results: [size, sha256] of the accepted results file.
    text_sorts: the digest of the text sorts in force (ReportSettings.text_digest).
    held: the draws that have ranking reports.  reported_to: the draw the reports were last brought up to, or
    None.  complete: True once ALL has established complete coverage.  workbooks_asked: the draws whose workbook
    was asked for (DRAW n; ALL --workbooks).  pending: the draws whose reports must still be made (a failure, or
    a run stopped part way).
    """
    made_from: dict
    lists: dict
    results: list
    text_sorts: str
    held: set = field(default_factory=set)
    reported_to: int | None = None
    complete: bool = False
    workbooks_asked: set = field(default_factory=set)
    pending: set = field(default_factory=set)

    def document(self) -> dict:
        """The inventory as the file holds it."""
        return {'format': INVENTORY_FORMAT, 'made_from': self.made_from, 'lists': self.lists,
                'results': self.results, 'text_sorts': self.text_sorts, 'held': sorted(self.held),
                'reported_to': self.reported_to, 'complete': self.complete,
                'workbooks_asked': sorted(self.workbooks_asked), 'pending': sorted(self.pending)}


@dataclass(frozen=True)
class Staleness:
    """Which reports held are stale, for each kind: None (none), EVERYTHING, or a draw: every report through
    that draw or a later one. reasons: why, in plain words, for the run's lines."""
    tables: object
    text: object
    workbooks: object
    reasons: tuple

    def is_stale(self, kind: str, draw: int) -> bool:
        """True if the report of one kind (TABLES, TEXT or WORKBOOKS) through a draw is stale."""
        limit = getattr(self, kind)
        return limit is not None and (limit == EVERYTHING or draw >= limit)


def inventory_path(reports_folder: Path) -> Path:
    """Where a game's inventory is, for example <tree>/results/research/POWERBALL/reports/REPORT_INVENTORY.json."""
    return Path(reports_folder) / INVENTORY_NAME


def file_identity_of(data: bytes) -> list:
    """[size, SHA-256] of some bytes, for example [20341, 'ab12...']."""
    return [len(data), hashlib.sha256(data).hexdigest()]


def made_from_now(records, identity: dict, reporting_fingerprint: str) -> dict:
    """What the reports of a game would be made by and from now, apart from the lists' contents.

    records: the game's GameRecords (its role and tree, its states, its foreign lists, its cutoff).
    identity: the game's science identity as the job wrote it.  reporting_fingerprint: the reporting part's now.
    Returns for example {'tree': ['DEV', 'E:\\...\\a_p_r_i_r_DEV'], 'reporting': 'ab12...', 'engine': 'cd34...',
    'methods': [...], 'not_installed': [...], 'held_methods': [...], 'cutoff': None}.
    """
    methods = [{key: method[key] for key in ('identity', 'fingerprint', 'first_target', 'counted_from',
                                             'retired_from', 'retired_reason')} for method in identity['methods']]
    held = sorted(f'{state.variant.identity}: {state.foreign_reason}' for state in records.states if state.held)
    return {'tree': [records.role, str(records.tree_root)], 'reporting': reporting_fingerprint,
            'engine': identity['engine_fingerprint'], 'methods': methods,
            'not_installed': list(identity['not_installed']), 'held_methods': held,
            'cutoff': list(records.cutoff) if records.cutoff is not None else None}


def lists_now(identity: dict) -> dict:
    """{method identity: {'forecasts': [size, sha256] or None, 'scores': ...}} from the science identity."""
    return {method['identity']: {key: method[key] for key in LIST_KEYS} for method in identity['methods']}


def new_inventory(records, identity: dict, reporting_fingerprint: str, text_digest: str) -> Inventory:
    """An inventory that notes what the reports are made from now and holds nothing yet."""
    return Inventory(made_from=made_from_now(records, identity, reporting_fingerprint), lists=lists_now(identity),
                     results=file_identity_of(records.results.raw), text_sorts=text_digest)


def read_inventory(reports_folder: Path) -> Inventory | None:
    """A game's inventory, or None if there is none.

    Only a file that is not there at all is "none". Refuses (InventoryFault) a file that is read but is not an
    inventory of this form, its fields of the plain kinds the form gives them; the run then treats the game as
    having none (S4 v0.4 section 2) and says so. A path that is there but is not an ordinary file, or a file that
    cannot be reached (the disk, permissions), raises OSError: that is a fault to put right, never a reason to
    write the inventory afresh. (Python's own is_file is not used for this: from Python 3.14 it answers False,
    as if there were no file, when a file cannot be reached.)
    """
    path = inventory_path(reports_folder)
    try:
        mode = os.lstat(path).st_mode
    except FileNotFoundError:
        return None
    if not stat.S_ISREG(mode):
        raise OSError(f'{path} is there but is not an ordinary file. Remove what is there; the next run writes the '
                      f'inventory afresh.')
    raw = path.read_bytes()
    try:
        document = json.loads(text_of(raw, str(path)))
        if type(document) is not dict or document.get('format') != INVENTORY_FORMAT:
            raise ValueError(f'not an inventory of the form {INVENTORY_FORMAT}')
        return Inventory(made_from=of_kind(document, 'made_from', dict), lists=lists_of(document),
                         results=results_of(document), text_sorts=of_kind(document, 'text_sorts', str),
                         held=draws_of(document, 'held'), reported_to=draw_or_none(document, 'reported_to'),
                         complete=of_kind(document, 'complete', bool),
                         workbooks_asked=draws_of(document, 'workbooks_asked'), pending=draws_of(document, 'pending'))
    except (ValueError, KeyError, TypeError) as fault:
        raise InventoryFault(f'{path}: the inventory cannot be read ({fault}).') from None


def of_kind(document: dict, key: str, kind: type):
    """One field of an inventory, refused (ValueError) unless it is of the plain kind its form gives it."""
    value = document[key]
    if type(value) is not kind:
        raise ValueError(f'"{key}" is not a {kind.__name__}')
    return value


def draws_of(document: dict, key: str) -> set:
    """A field that lists draws, as a set; refused (ValueError) unless every member is a whole number."""
    value = of_kind(document, key, list)
    if not all(type(draw) is int for draw in value):
        raise ValueError(f'"{key}" is not a list of draws')
    return set(value)


def draw_or_none(document: dict, key: str) -> int | None:
    """A field that holds one draw or nothing; refused (ValueError) otherwise."""
    value = document[key]
    if value is not None and type(value) is not int:
        raise ValueError(f'"{key}" is not a draw')
    return value


def results_of(document: dict) -> list:
    """The results file's [size, sha256]; refused (ValueError) in any other form."""
    value = of_kind(document, 'results', list)
    if not is_file_identity(value):
        raise ValueError('"results" is not [size, sha256]')
    return value


def is_file_identity(value) -> bool:
    """Whether a value is [size, sha256] in its plain kinds (a whole number, then text), as file_identity_of
    gives it."""
    return type(value) is list and len(value) == 2 and type(value[0]) is int and type(value[1]) is str


def lists_of(document: dict) -> dict:
    """{method identity: {'forecasts': [size, sha256] or None, 'scores': ...}}, as lists_now gives it; refused
    (ValueError) unless each entry is such a map, with both lists, each None or [size, sha256]."""
    value = of_kind(document, 'lists', dict)
    for entry in value.values():
        if type(entry) is not dict or not all(key in entry and (entry[key] is None or is_file_identity(entry[key]))
                                              for key in LIST_KEYS):
            raise ValueError('"lists" is not a map of each method to its forecasts and scores, each [size, sha256] '
                             'or null')
    return value


def write_inventory(reports_folder: Path, inventory: Inventory) -> None:
    """Write a game's inventory whole: beside its place under another name, then put in place, so that a stopped
    run leaves the old file or the new one."""
    path = inventory_path(reports_folder)
    path.parent.mkdir(parents=True, exist_ok=True)
    staged = path.with_name(path.name + '.writing')
    staged.write_bytes(windows_lines(json.dumps(inventory.document(), indent=1, sort_keys=True) + '\n')
                       .encode('ascii'))
    os.replace(staged, path)


def added_targets(path: Path, noted) -> list | None:
    """The target draws of the lines added at the end of a list file since it was noted, or None if lines were
    not only added (the file is gone, is shorter, or its noted bytes changed).

    path: the list file.  noted: [size, sha256] as noted, or None if there was no file then.
    For example [1594] for one forecast line added; [] for a file that is as noted.
    """
    data = path.read_bytes() if path.is_file() else None
    if noted is None:
        if data is None:
            return []
        tail, first_line = data, 1                  # every line is new, the header included
    else:
        size, digest = noted
        if data is None or len(data) < size or hashlib.sha256(data[:size]).hexdigest() != digest:
            return None
        tail, first_line = data[size:], 0
    found = []
    for number, piece in enumerate(tail.split(b'\n')[:-1]):
        if number < first_line:
            continue                                # the header of a list that is new since it was noted
        try:
            found.append(int(json.loads(piece.decode('ascii'))['content']['target']))
        except (ValueError, KeyError, TypeError, UnicodeDecodeError):
            return None                             # not a line the check can read: treat it as a change
    return found


def role_of(made_from: dict) -> str | None:
    """The role of the tree the reports were made in, from what an inventory notes ('tree': [role, folder]); for
    example 'PROD'. None if it is not noted in that form. The folder beside it is a record of where the reports
    were made, not a reason to make them again."""
    tree = made_from.get('tree')
    return tree[0] if isinstance(tree, list) and tree else None


def staleness(noted: Inventory, now: Inventory, records) -> Staleness:
    """Which of the reports held are stale, comparing what they were made from with what is so now.

    noted: the inventory as read.  now: new_inventory() for the records now.  records: the game's GameRecords
    (its tree, its game and the bytes of its accepted results). Returns the Staleness, with the reasons.
    """
    tree_root, game_id = records.tree_root, records.game_id
    reasons = []
    if role_of(noted.made_from) != role_of(now.made_from):
        reasons.append('the tree\'s role changed')
    for key, words in (('reporting', 'the reporting part'), ('engine', 'the engine'),
                       ('methods', 'the methods, a fingerprint, a first target, an establishment draw or a '
                                   'retirement'),
                       ('not_installed', 'the foreign lists'), ('held_methods', 'the methods held'),
                       ('cutoff', 'the results-not-current marker')):
        if noted.made_from.get(key) != now.made_from.get(key):
            reasons.append(f'{words} changed')
    size, digest = noted.results
    raw = records.results.raw
    if len(raw) < size or hashlib.sha256(raw[:size]).hexdigest() != digest:
        reasons.append('an earlier draw of the accepted results changed')
    if reasons:
        return Staleness(EVERYTHING, EVERYTHING, EVERYTHING, tuple(reasons))
    table_limit, workbook_limit = None, None
    for identity in sorted(now.lists):
        method_folder = identity.split('/')
        paths = dict(zip(LIST_KEYS, lists.variant_list_paths(tree_root, game_id, *method_folder)))
        for key in LIST_KEYS:
            if noted.lists.get(identity, {}).get(key) == now.lists[identity][key]:
                continue
            added = added_targets(paths[key], noted.lists.get(identity, {}).get(key))
            if added is None:
                reason = f'{identity}: its {key} list changed before its end'
                return Staleness(EVERYTHING, EVERYTHING, EVERYTHING, (reason,))
            if not added:
                continue
            table_limit = min(added) if table_limit is None else min(table_limit, min(added))
            earliest = min(added) - 1 if key == 'forecasts' else min(added)
            workbook_limit = earliest if workbook_limit is None else min(workbook_limit, earliest)
    text_limit = EVERYTHING if noted.text_sorts != now.text_sorts else table_limit
    if text_limit == EVERYTHING:
        reasons.append('the sorts with a text file changed')
    if table_limit is not None:
        reasons.append(f'lines were added for draw {table_limit} or later')
    return Staleness(table_limit, text_limit, workbook_limit, tuple(reasons))

