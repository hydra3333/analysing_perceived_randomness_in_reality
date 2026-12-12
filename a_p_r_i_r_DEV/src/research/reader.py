"""The reader: the accepted results on file, and the permitted view (the draws before a target, nothing else).

What this file is for
    It reads a tree's accepted results file for a game and checks that the file is whole and is the one its
    version ledger names. For a target draw T it then builds the permitted view: the draws before T and nothing
    else. A method receives only that view. Nothing from draw T or later, and nothing about the file as a whole,
    is in the view or in its digest.

    It also holds the one check of acceptance that the results updater shares with it (accepted_last_line): the
    ledger's last line must be a whole line, of the ledger's exact columns, that names the results file beside
    it. The updater writes that line last, so a line cut short means an update was interrupted, and neither
    program then takes the results as accepted. The ledger's columns are defined here, once, for both.

    The view class (DrawView), the prefix parser and the safe file read are the old reader's code, copied
    character for character from the first system's src/methods/_common/game_draws_reader.py (a test of the
    frozen engine, at the top level of the repository, compares the two). They are between the two marked lines
    below and keep the old file's own comments. The old loader's version, owner-record and Mode H opening-record
    checks are not here: the new system has no holdout, and every draw on file is an ordinary target.

Which part of the specification it carries out
    doc/Predictive_Randomness_System_Specification_v0_6.md section 6 (earlier draws only), section 5.4 (the
    permitted view's digest; the results file's version and SHA-256 for the envelope) and section 7.1 (the
    results on file); and
    doc/Predictive_Randomness_Updater_Fill_And_Game_Definitions_Specification_v0_3.md (RAT-157) section 2.3,
    the check of the ledger's last line, with its section 13 (the build review's R157-B01).

    numpy is loaded only when a view is first built (NumpyWhenUsed below), so that the results on file and the check
    of acceptance can be read with the standard library alone: the release's receiver, which runs on the PC's own
    Python, uses them (the integrated design, S7 sections 2 and 5). Nothing that is computed changes.

Which of the project's own modules it uses
    _common.game_profiles        get_profile: each game's first draw, barrels and draw dates
    _common.canonical_encoding   canonical_bytes: the encoding the view digest is taken over

What uses it
    research/forecast_engine.py (the view), research/scoring.py and research/research_job.py (the results on
    file), reporting/report_inputs.py, research/method_status.py and the release's receiver (the results on file),
    updater/results_updater.py (LEDGER_COLUMNS, LedgerFault, accepted_last_line), and the engine's tests.
"""
from __future__ import annotations

import csv
from dataclasses import dataclass
from datetime import date
import hashlib
import io
import os
from pathlib import Path
import re
from types import MappingProxyType

from _common.game_profiles import get_profile


class NumpyWhenUsed:
    """Stands for numpy under the name np until numpy is first used: the first attribute asked of it (for example
    np.int64 when the first view is built) imports numpy, puts numpy itself under the name np, and answers. So
    reading the results on file needs no numpy, and the view code below is unchanged."""

    def __getattr__(self, name: str):
        """Import numpy, put it in place of this stand-in, and give the attribute asked for, for example
        getattr(numpy, 'int64')."""
        import numpy
        globals()['np'] = numpy
        return getattr(numpy, name)


# numpy, once a view has been built; until then the stand-in that imports it when it is first used.
np = NumpyWhenUsed()

# ---------------------------------------------------------------- copied from the old reader, unchanged (begin)
_DIGIT = re.compile(rb'(0|[1-9][0-9]*)\Z', re.ASCII)
VIEW_KINDS = frozenset(('UNORDERED_SET', 'OPERATOR_DRAWN_ORDER', 'PAIRED_DIAGNOSTIC'))
_REAL = 'REAL_HISTORICAL_DEVELOPMENT'
_ORDER_STATUS = 'OPERATOR_DRAWN_ORDER_ASSUMED_OWNER_DECISION'
_E1_VARIANT = 'FULL_HISTORY_RAW_COUNTS_V1'


def header_for(game_id: str) -> tuple[str, ...]:
    get_profile(game_id)
    common = ('Draw_Number', 'Date') + tuple(f'Drawn_{i}' for i in range(1, 8))
    return common + (('Powerball',) if game_id == 'POWERBALL' else ('Supp_1', 'Supp_2', 'Supp_3'))


def _owned(values, dtype):
    """Every array owns a distinct *bytes* prefix; .base is exactly bytes.

    Unlike `np.frombuffer(...).reshape(...)`, ndarray(...,buffer=bytes)
    preserves `.base is bytes` even for the 2-D main-ball representation.
    """
    arr = np.asarray(values, dtype=dtype)
    raw = arr.tobytes(order='C')
    view = np.ndarray(shape=arr.shape, dtype=arr.dtype, buffer=raw, order='C')
    if type(view.base) is not bytes or view.flags.writeable or len(raw) != view.nbytes:
        raise RuntimeError('array prefix ownership invariant failed')
    return view


class DrawView:
    """Frozen metadata and independently byte-owned read-only prefix arrays.

    No path, master table, source bytes or supplementary outcomes are retained.
    The only prediction inputs are the published representations named here.
    """
    __slots__ = ('game_id', 'method_id', 'variant_id', 'target', 'kind',
                 'draw_number', 'draw_date', 'main', 'powerball', 'drawn_main',
                 'order_verification_status', 'order_evidence',
                 '_sealed')

    def __init__(self, *, game_id, method_id, variant_id, target, kind, numbers,
                 dates, main, powerball=None, drawn_main=None, order_status,
                 order_evidence):
        object.__setattr__(self, '_sealed', False)
        self.game_id, self.method_id, self.variant_id = game_id, method_id, variant_id
        self.target, self.kind = target, kind
        self.draw_number = _owned(numbers, np.int64)
        self.draw_date = _owned(dates, 'datetime64[D]') if dates is not None else None
        self.main = _owned(main, np.int64)
        self.powerball = _owned(powerball, np.int64) if powerball is not None else None
        self.drawn_main = _owned(drawn_main, np.int64) if drawn_main is not None else None
        self.order_verification_status = order_status
        self.order_evidence = (MappingProxyType(dict(order_evidence))
                               if order_evidence is not None else None)
        if (self.main.shape != (len(self.draw_number), 7) or
                (self.powerball is not None and self.powerball.shape != self.draw_number.shape) or
                (self.drawn_main is not None and self.drawn_main.shape != self.main.shape) or
                (self.draw_date is not None and self.draw_date.shape != self.draw_number.shape)):
            raise ValueError('inconsistent prefix-array shapes')
        object.__setattr__(self, '_sealed', True)

    def __setattr__(self, key, value):
        if getattr(self, '_sealed', False):
            raise AttributeError('DrawView fields are frozen')
        object.__setattr__(self, key, value)

    def simple_rows(self) -> list[dict]:
        """Plain Python integers; neither arrays nor table/paths escape."""
        rows = []
        for i, number in enumerate(self.draw_number):
            row = {'draw': int(number), 'main': [int(x) for x in self.main[i]]}
            if self.kind == 'PAIRED_DIAGNOSTIC':
                row['drawn_main'] = [int(x) for x in self.drawn_main[i]]
            if self.powerball is not None:
                row['powerball'] = int(self.powerball[i])
            if self.draw_date is not None:
                row['date'] = str(self.draw_date[i])
            rows.append(row)
        return rows

    def e1_view_digest(self, *, data_kind: str = _REAL) -> str:
        """Legacy E1 date-free digest is immutable; new schemas bind dates."""
        from _common.canonical_encoding import canonical_bytes
        rows = self.simple_rows()
        legacy = (self.game_id == 'POWERBALL' and self.method_id == 'E_1' and
                  self.variant_id == _E1_VARIANT and self.kind == 'UNORDERED_SET' and
                  self.draw_date is None)
        if legacy:
            payload = {'schema': 'E1_REAL_U_TRAINING_VIEW_V1',
                       'data_kind': data_kind, 'records': rows}
        else:
            p = get_profile(self.game_id)
            order = self.kind != 'UNORDERED_SET'
            payload = {
                'schema': f'{p.game_id}_{p.era_id}_{p.version}_{self.kind}_VIEW_' +
                          ('DATES_V2' if self.draw_date is not None else 'V1'),
                'data_kind': data_kind, 'game_id': p.game_id,
                'era_id': p.era_id, 'profile_version': p.version,
                'method_id': self.method_id, 'variant_id': self.variant_id,
                'target': self.target,
                'observation_view': self.kind, 'includes_dates': self.draw_date is not None,
                'order_assumption': self.order_verification_status if order else None,
                # Whole-master SHA/ledger/INIT identity are orchestration-only:
                # neither stored in DrawView nor included in this digest.
                'order_evidence_record': (self.order_evidence['record'] if order else None),
                'records': rows,
            }
        return hashlib.sha256(canonical_bytes(payload)).hexdigest()


def _trusted_file_bytes(path: Path) -> bytes:
    """Refuse symbolic/hard links; read the opened regular file, not a symlink."""
    if not isinstance(path, Path) or path.is_symlink():
        raise ValueError('unsafe source path (symbolic link)')
    flags = os.O_RDONLY | getattr(os, 'O_BINARY', 0) | getattr(os, 'O_NOFOLLOW', 0)
    try:
        fd = os.open(path, flags)
    except OSError as exc:
        raise ValueError('missing or unsafe source file') from exc
    try:
        import stat
        before = os.fstat(fd)
        if not stat.S_ISREG(before.st_mode) or before.st_nlink != 1:
            raise ValueError('source must be a regular non-hardlinked file')
        with os.fdopen(fd, 'rb', closefd=False) as stream:
            raw = stream.read()
        after = os.fstat(fd)
        if (before.st_dev, before.st_ino, before.st_size, before.st_mtime_ns) != (
                after.st_dev, after.st_ino, after.st_size, after.st_mtime_ns):
            raise ValueError('source changed while pinned bytes were read')
        return raw
    finally:
        os.close(fd)


def _parse_prefix(raw: bytes, game_id: str, target: int, *, include_dates: bool):
    """Read no data columns of N or later. `raw` suffix is never decoded.

    Master completeness, dates and supplementary structure were already
    certified on creation by the owner-managed master tool. This routine
    rechecks only the rows needed by the particular N-1 prediction view.
    """
    profile = get_profile(game_id)
    length = target - profile.first_draw
    stream = io.BytesIO(raw)
    head = stream.readline()
    if head.rstrip(b'\r\n').decode('ascii') != ','.join(header_for(game_id)):
        raise ValueError('wrong pinned master header')
    numbers, dates, drawn, sorted_main, balls = [], [], [], [], []
    for i in range(length):
        line = stream.readline()
        first = line.split(b',', 1)[0]  # RAW FIRST FIELD ONLY, before CSV decode.
        if not _DIGIT.fullmatch(first) or int(first) != profile.first_draw + i:
            raise ValueError('missing or nonconsecutive prefix draw')
        row = next(csv.reader([line.decode('utf-8', errors='strict')], strict=True))
        if len(row) != len(header_for(game_id)):
            raise ValueError('malformed eligible prefix row')
        high = 35 if game_id == 'POWERBALL' else 47
        if any(not x.isascii() or not x.isdecimal() or x.startswith('0') for x in row[2:9]):
            raise ValueError('invalid prefix main number')
        main = [int(x) for x in row[2:9]]
        if not all(1 <= x <= high for x in main) or len(set(main)) != 7:
            raise ValueError('invalid eligible main set')
        if game_id == 'POWERBALL':
            if not row[9].isascii() or not row[9].isdecimal() or row[9].startswith('0'):
                raise ValueError('invalid prefix Powerball')
            pb = int(row[9])
            if not 1 <= pb <= 20:
                raise ValueError('invalid prefix Powerball')
            balls.append(pb)
        # Oz supplementary columns: already audited at master INIT; do NOT
        # parse, convert, store or expose them in predictor observation views.
        if include_dates:
            try:
                d = date.fromisoformat(row[1])
            except ValueError as exc:
                raise ValueError('invalid opted-in prefix date') from exc
            if d.isoformat() != row[1] or d != profile.derived_date(profile.first_draw + i):
                raise ValueError('date-dependent method halted: date discrepancy')
            dates.append(d.isoformat())
        numbers.append(profile.first_draw + i)
        drawn.append(main)
        sorted_main.append(sorted(main))
    return numbers, (dates if include_dates else None), drawn, sorted_main, (balls if game_id == 'POWERBALL' else None)

# ---------------------------------------------------------------- copied from the old reader, unchanged (end)

# Where a tree keeps its accepted results, and the two files of one game.
SOURCE_FOLDER = 'source_data'
MASTER_NAME = '{game_id}_results_master.csv'
LEDGER_NAME = '{game_id}_results_master_ledger.csv'
# The columns of a version ledger's line, in order. The results updater writes every line; it and this reader
# both take the columns from here, so that the form is defined once.
LEDGER_COLUMNS = ('version', 'utc', 'action', 'master_sha256', 'first_draw', 'last_draw', 'draw_count',
                  'added_count', 'added_first', 'added_last', 'grab_file', 'grab_sha256',
                  'backup_file', 'backup_sha256', 'tool_version', 'tool_sha256', 'note')
# The columns of a ledger's last line that acceptance rests on and that must hold whole numbers.
LEDGER_NUMBER_COLUMNS = ('version', 'first_draw', 'last_draw', 'draw_count')
# The form of a whole number and of a SHA-256 in a ledger line: no sign, space or leading zero; 64 lower-case
# hexadecimal characters.
WHOLE_NUMBER_FORM = re.compile(r'0|[1-9][0-9]*', re.ASCII)
SHA256_FORM = re.compile(r'[0-9a-f]{64}', re.ASCII)
# What both programs tell the owner to read when the results file and its ledger do not agree.
WHERE_TO_READ = 'OPERATIONS_MANUAL.md section 9'


class ResultsRefused(ValueError):
    """The accepted results on file cannot be used. The message names the file, says what was found and what to
    do."""


class LedgerFault(ValueError):
    """A version ledger's last line is not a whole line that names the results file beside it. The message is
    the fault alone, without the file's name and without advice (for example "it does not end with a complete
    line (its last line is cut short, or lacks its line ending)"): each caller puts the ledger's name before it
    and its own advice after it, in its own kind of refusal."""


@dataclass(frozen=True)
class ResultsOnFile:
    """A game's accepted results as read from one tree.

    game_id: 'POWERBALL' or 'OZLOTTO'.  raw: the file's bytes.  sha256: their SHA-256.
    first_draw, last_draw: the first and the last draw on file, for example 1144 and 1591.
    version: the version the ledger's last row gives this file, for example 2.
    """
    game_id: str
    raw: bytes
    sha256: str
    first_draw: int
    last_draw: int
    version: int


def results_paths(tree_root: Path, game_id: str) -> tuple:
    """The results file and its version ledger of one game in a tree, for example
    (<tree>/source_data/POWERBALL_results_master.csv, <tree>/source_data/POWERBALL_results_master_ledger.csv)."""
    folder = Path(tree_root) / SOURCE_FOLDER
    return folder / MASTER_NAME.format(game_id=game_id), folder / LEDGER_NAME.format(game_id=game_id)


def refuse_unless_ascii_text(raw: bytes, where: str, refusal) -> None:
    """Refuse (with the exception class `refusal`) bytes of a file that is ASCII by definition (the results master,
    its ledger) holding a NUL or a byte above 127, naming the file and the byte (RAT-142 rule 5, S6-C03)."""
    if raw.isascii() and 0 not in raw:      # the usual case, at the speed of a byte scan
        return
    for number, byte in enumerate(raw, start=1):
        if byte == 0 or byte > 127:
            raise refusal(f'{where}: byte {number} is {byte:#04x}, which the ASCII text of this file never holds. '
                          f'Restore it from a backup.')


def check_results_bytes(raw: bytes, game_id: str, where: str) -> int:
    """Check that results bytes are a whole file for the game and return the last draw number.

    raw: the file's bytes.  game_id: the game.  where: the file's name, for messages.
    Returns the last draw on file, for example 1591.
    Refuses (ResultsRefused) a file that is not ASCII text (a byte above 127, a NUL: the whole file is checked,
    RAT-142 rule 5), a wrong header, an empty file, a blank line, or draw numbers that do not run upward by one
    from the game's first draw. Only each row's first field is read here; a row's numbers are checked by the
    parser when a view or an outcome needs that row.
    """
    profile = get_profile(game_id)
    refuse_unless_ascii_text(raw, where, ResultsRefused)
    lines = raw.split(b'\n')
    if lines and lines[-1] == b'':
        lines.pop()
    if not lines or lines[0].rstrip(b'\r') != ','.join(header_for(game_id)).encode('ascii'):
        raise ResultsRefused(f'{where}: the first line is not the {game_id} results header. The file is not the '
                             f'accepted results file; restore it from a backup.')
    if len(lines) < 2:
        raise ResultsRefused(f'{where}: it holds no draw.')
    for index, line in enumerate(lines[1:]):
        first_field = line.split(b',', 1)[0]
        if not _DIGIT.fullmatch(first_field) or int(first_field) != profile.first_draw + index:
            raise ResultsRefused(f'{where}: line {index + 2} should be draw {profile.first_draw + index} but begins '
                                 f'{first_field[:20]!r}. The draws must run '
                                 f'upward by one; restore the file from a backup.')
    return profile.first_draw + len(lines) - 2


def sound_last_line(ledger_raw: bytes) -> dict:
    """A version ledger's last line, once the ledger is shown to be in form and its last line whole and sound,
    whatever results bytes that line names.

    ledger_raw: the ledger's bytes.
    The structural part of the shared check of acceptance (accepted_last_line uses it first): the ledger must be
    ASCII text without a NUL; it must end with a line ending (CRLF), so that a line cut short is never taken for
    a whole one; its first line must be exactly LEDGER_COLUMNS; it must hold a line after that; its last line
    must have exactly as many fields; that line's version, first draw, last draw and count must be whole numbers
    in their plain form, the version at least 1, and its SHA-256 64 lower-case hexadecimal characters. The
    results updater's repair continues a ledger only if it passes this (the integrated design, S2 v0.5 section
    4 step 4, RAT-163); otherwise it replaces the ledger.
    Returns the last line as {column: text}, as accepted_last_line does. Refuses (LedgerFault) each fault above,
    saying which. Earlier lines are not examined.
    """
    odd = next(((number, byte) for number, byte in enumerate(ledger_raw, start=1) if byte == 0 or byte > 127), None)
    if odd is not None:
        raise LedgerFault(f'it holds a byte that is not ASCII text (byte {odd[0]} is {odd[1]:#04x})')
    if not ledger_raw.endswith(b'\r\n'):
        raise LedgerFault('it does not end with a complete line (its last line is cut short, or lacks its line '
                          'ending)')
    try:
        rows = list(csv.reader(io.StringIO(ledger_raw.decode('ascii'), newline=''), strict=True))
    except csv.Error as fault:
        raise LedgerFault(f'it cannot be read as the ledger ({fault})') from None
    if tuple(rows[0]) != LEDGER_COLUMNS:
        raise LedgerFault('unexpected columns in its first line')
    if len(rows) < 2:
        raise LedgerFault('it is empty: it holds no line after its first')
    if len(rows[-1]) != len(LEDGER_COLUMNS):
        raise LedgerFault(f'its last line has {len(rows[-1])} fields, not {len(LEDGER_COLUMNS)}')
    line = dict(zip(LEDGER_COLUMNS, rows[-1]))
    if not all(WHOLE_NUMBER_FORM.fullmatch(line[column]) for column in LEDGER_NUMBER_COLUMNS):
        raise LedgerFault('its last line does not hold whole numbers for the version, the first draw, the last '
                          'draw and the count')
    if int(line['version']) < 1 or not SHA256_FORM.fullmatch(line['master_sha256']):
        raise LedgerFault('its last line does not hold a version of at least 1 and a SHA-256 of 64 hexadecimal '
                          'characters')
    return line


def accepted_last_line(ledger_raw: bytes, master_raw: bytes) -> dict:
    """A version ledger's last line, once it is shown to be a whole line that names these results bytes.

    ledger_raw: the ledger's bytes.  master_raw: the bytes of the results file beside it.
    This is the one check of acceptance that the results updater and this reader share (RAT-157 section 2.3 and
    the build review's R157-B01). The updater writes a ledger line last, after the results file is in place, so
    a line that is not whole means an update was interrupted: the results are then not accepted by either
    program, however much of the line survived. First the ledger must pass sound_last_line (its form, and its
    last line's); then that line's SHA-256 must be the results bytes'; and its first draw, last draw and count
    must be those of the results bytes (the number that begins their first line of draws, the number that
    begins their last, and how many such lines there are).
    Returns the last line as {column: text}, for example {'version': '9', 'utc': '2026-12-03T10:41:07+00:00',
    'action': 'UPDATE', 'master_sha256': 'e4f2...', 'first_draw': '1144', 'last_draw': '1594', 'draw_count':
    '451', ..., 'note': '21 overlapping draws matched; 0 date warnings'}.
    Refuses (LedgerFault) each fault, saying which. Nothing is repaired and nothing is written.
    Earlier lines are not examined: this is not a check of the ledger's history. That the lines of the results
    bytes are valid draws running upward by one from the game's first is each caller's own check
    (check_results_bytes here; the updater's validate_series).
    """
    line = sound_last_line(ledger_raw)
    digest = hashlib.sha256(master_raw).hexdigest()
    if line['master_sha256'] != digest:
        raise LedgerFault(f'the results file does not match the last ledger entry: that line names SHA-256 '
                          f'{line["master_sha256"][:12]}... and the file on disk has {digest[:12]}... (the '
                          f'results were changed outside the updater or the checked copy, or an update was '
                          f'interrupted)')
    held = master_raw.split(b'\n')[1:]
    if held and held[-1] == b'':
        held.pop()
    ends = [row.split(b',', 1)[0] for row in held[:1] + held[-1:]]
    if not held or not all(_DIGIT.fullmatch(end) for end in ends):
        raise LedgerFault('the results file holds no draw, or its first or last line does not begin with a draw '
                          'number')
    on_file = (int(ends[0]), int(ends[-1]), len(held))
    named = (int(line['first_draw']), int(line['last_draw']), int(line['draw_count']))
    if on_file != named:
        raise LedgerFault(f'the results file disagrees with its ledger counts: the last ledger line gives first '
                          f'draw {named[0]}, last draw {named[1]} and {named[2]} draws, and the file holds first '
                          f'draw {on_file[0]}, last draw {on_file[1]} and {on_file[2]} lines of draws')
    return line


def results_on_file(tree_root: Path, game_id: str) -> ResultsOnFile:
    """Read a game's accepted results from a tree, with the version its ledger gives them.

    tree_root: the tree's folder.  game_id: the game.
    Returns the ResultsOnFile, for example ResultsOnFile('POWERBALL', b'...', 'e4f2...', 1144, 1591, 2).
    Refuses (ResultsRefused): a missing, linked or changing file; a file that fails check_results_bytes; or a
    ledger whose last line is not a whole line that names this file (accepted_last_line: a ledger cut short by
    an interrupted update, another form, or a results file changed by something other than the updater or the
    checked copy). Nothing is repaired: this reader never writes.
    """
    master_path, ledger_path = results_paths(tree_root, game_id)
    try:
        raw = _trusted_file_bytes(master_path)
        ledger_raw = _trusted_file_bytes(ledger_path)
    except ValueError as error:
        raise ResultsRefused(f'{master_path} or its ledger {ledger_path.name}: {error}. Both files must be ordinary '
                             f'files in this tree; restore them from a backup.') from None
    last_draw = check_results_bytes(raw, game_id, str(master_path))
    try:
        line = accepted_last_line(ledger_raw, raw)
    except LedgerFault as fault:
        raise ResultsRefused(f'{ledger_path}: {fault}. So {master_path.name} is not taken as the accepted '
                             f'results, and nothing is repaired for you: see {WHERE_TO_READ} ("When the results '
                             f'updater says the results files do not agree") before doing anything.') from None
    return ResultsOnFile(game_id=game_id, raw=raw, sha256=line['master_sha256'],
                         first_draw=get_profile(game_id).first_draw, last_draw=last_draw,
                         version=int(line['version']))


def first_target(game_id: str, minimum_earlier_draws: int) -> int:
    """The first draw a variant can be asked to forecast: the first with enough earlier draws.

    For example first_target('POWERBALL', 104) is 1248: draws 1144 to 1247 are the 104 earlier draws.
    """
    return get_profile(game_id).first_draw + minimum_earlier_draws


def permitted_view(results: ResultsOnFile, *, method_id: str, variant_id: str, target: int,
                   observation_view: str, include_dates: bool = False) -> DrawView:
    """Build the permitted view for one target: the draws before it, and nothing else.

    results: the game's results on file.  method_id, variant_id: the method's identity as the view digest and the
    tie rule use it, for example 'E_2' and 'RECUR_MEAN_ALL_V1'.  target: the draw to be forecast.
    observation_view: 'UNORDERED_SET', 'OPERATOR_DRAWN_ORDER' or 'PAIRED_DIAGNOSTIC'.  include_dates: whether the
    view carries draw dates.
    Returns the DrawView. Its arrays own copies of the earlier draws only; rows at or after the target are never
    decoded.
    Refuses (ResultsRefused) a target that is not after the first draw and at most one past the last draw on
    file, or an unknown view; a malformed earlier row raises the parser's own ValueError.
    """
    if observation_view not in VIEW_KINDS or type(include_dates) is not bool:
        raise ResultsRefused(f'{variant_id}: "{observation_view}" is not an observation view '
                             f'({", ".join(sorted(VIEW_KINDS))}).')
    if type(target) is not int or not results.first_draw < target <= results.last_draw + 1:
        raise ResultsRefused(f'{results.game_id} target {target}: a target must be after draw {results.first_draw} '
                             f'and at most {results.last_draw + 1}, one past the last draw on file.')
    numbers, dates, drawn, sorted_main, powerball = _parse_prefix(results.raw, results.game_id, target,
                                                                  include_dates=include_dates)
    order_evidence = {'record': f'{results.game_id}_results_master_init_verification.json', 'status': _ORDER_STATUS}
    return DrawView(game_id=results.game_id, method_id=method_id, variant_id=variant_id, target=target,
                    kind=observation_view, numbers=numbers, dates=dates,
                    main=(drawn if observation_view == 'OPERATOR_DRAWN_ORDER' else sorted_main),
                    powerball=powerball, drawn_main=(drawn if observation_view == 'PAIRED_DIAGNOSTIC' else None),
                    order_status=_ORDER_STATUS,
                    order_evidence=(order_evidence if observation_view != 'UNORDERED_SET' else None))
