"""E_68 study: the walk-forward program (run by Run_Studies.bat, itself called after every clean research job).

What this file is for
    For each game asked for, it reads the accepted results once through the engine's own reader, walks forward
    over every target from the game's 105th draw to the draw after the last on file, fixes the three crests' laws
    from the earlier draws only (both routes, which must agree), reads the target's own draw only then, and keeps
    the three wealths and their mixture for the past reading and the forward test apart. It writes one CSV and one
    TXT report a game under results/studies/E_068/ of the tree it lies in (any role), never replacing an earlier
    report, checks continuity with the latest earlier report first, logs one line for every run that reached the
    games' work (a refusal before it is told on the console only, even under the lock), and prints a few
    plain lines for each game: the forward test, then the exploratory past reading. In a QA or a PROD it first
    checks the tree's installed software against its record, under the lock.

Which part of the specification it carries out
    doc/Predictive_Randomness_E68_Study_Specification_v0_2.md (RAT-127): section 4 (the two readings, the forward
    test's first draws, the bands), section 5 (where it runs, reading, determinism, writing, the order of work,
    the continuity guard, the log), section 6 (the two routes compared before the outcome is read), section 8
    (the program's refusals) and section 15's three clarifications; with RAT-188 (decision log entry 1304;
    exchange/E68_In_PROD_Joint_Recommendation_20261220.md), the operational amendment: it lies in the reporting
    part, runs in every tree, checks a QA's or a PROD's installed software first, prints plain lines (item 8), and
    its continuity identity covers its two scientific files while all four of its files must be present (item 9);
    and with RAT-190 (decision log entry 1319; doc/Predictive_Randomness_E68_Operational_Amendment_RAT190.md): a
    TXT report that differs from this run's only in the results file's SHA-256 and ledger version, beside a CSV
    that is this run's byte for byte, is left as it is (same_output_as_on_disk).

Which of the project's own modules it uses
    _common.game_profiles                    get_profile (the main barrel's lowest and highest numbers)
    collective_law_v1                        the law, both routes, the wealths and bits (this study's own pure module)
    infrastructure.shared.installed_record   check, SoftwareDiffers (a QA's or a PROD's software against its record)
    infrastructure.shared.settings           SettingsRefused
    infrastructure.shared.tree_lock          enter_tree (the tree, its settings and working folders), tree_lock (the
                                             tree's own lock, held for the whole run), check_real_folder (the output
                                             folders), LaunchRefused
    research.reader                          results_on_file (the accepted results, read once a game), permitted_view
                                             (the draws before a target and nothing else), ResultsRefused, LedgerFault
    research.scoring                         read_outcome (the target's own draw, read only after its laws are fixed)
    research.windows_text                    windows_lines (every text file ends its lines CRLF)

What uses it
    src/reporting/studies/E_068/Run_Study_E68.bat (its launcher, called only by the tree's Run_Studies.bat) and
    tests/test_research_study_E_068.py.
"""
from __future__ import annotations

import hashlib
import os
import stat
import sys
import textwrap
from datetime import datetime
from fractions import Fraction
from pathlib import Path

# This study's folder (<tree>/src/reporting/studies/E_068) and the tree it lies in, four folders up.
STUDY_FOLDER = Path(__file__).resolve().parent
TREE_ROOT = STUDY_FOLDER.parents[3]
# The folders Python imports from: this study's own first, so that the law it calculates with is the file whose SHA-256 its
# reports name, whatever else lies in the tree; then the engine, the methods' common code, and the tree (infrastructure).
IMPORT_FOLDERS = (STUDY_FOLDER, TREE_ROOT / 'src', TREE_ROOT / 'src' / 'methods', TREE_ROOT)
for _folder in reversed(IMPORT_FOLDERS):
    if str(_folder) not in sys.path:
        sys.path.insert(0, str(_folder))

import collective_law_v1 as law                                          # noqa: E402  (after the path lines)
from _common.game_profiles import get_profile                            # noqa: E402
from infrastructure.shared.installed_record import SoftwareDiffers, check as check_installed  # noqa: E402
from infrastructure.shared.settings import SettingsRefused  # noqa: E402
from infrastructure.shared.tree_lock import LaunchRefused, check_real_folder, enter_tree, tree_lock  # noqa: E402
from research.reader import LedgerFault, ResultsRefused, permitted_view, results_on_file   # noqa: E402
from research.scoring import read_outcome                                # noqa: E402
from research.windows_text import windows_lines                          # noqa: E402

# The games, in the order the study runs them, and the word for both.
GAMES = ('POWERBALL', 'OZLOTTO')
BOTH = 'BOTH'
# The forward test's first draws, fixed at ratification (RAT-127, section 15, Q1; kept by the owner, entry 1287).
# Constants of the study: never inferred from a file and never given on a command line.
FORWARD_FIRST_DRAWS = {'POWERBALL': 1594, 'OZLOTTO': 1712}
# The ratified specification, as every report names it (section 5).
SPECIFICATION = 'doc/Predictive_Randomness_E68_Study_Specification_v0_2.md (RAT-127, decision log entry 610)'
# The commit that ratified it (its candidate, read by the reviewer, was c5f1588).
SPECIFICATION_COMMIT = 'f8132462308ca01deea755a1fb3119fbcd4f9d03 (the ratification; candidate c5f1588)'
SPECIFICATION_SHA256 = '4257a95f0b08e0ab9854684acaf914e44c88a58d9990f6cd4fecf4a4d59269b3'
# Its operational amendments, as every report names them: RAT-188 (where and when the study runs, its identity
# narrowed; exchange/E68_In_PROD_Joint_Recommendation_20261220.md) and RAT-190 (a report for the same draw range
# read from another version of the results file; doc/Predictive_Randomness_E68_Operational_Amendment_RAT190.md).
OPERATIONAL_AMENDMENT = 'RAT-188 (decision log entry 1304) and RAT-190 (decision log entry 1319)'
# The roles whose software is checked against an installed record before the study computes anything.
ROLES_WITH_A_RECORD = ('QA', 'PROD')
# The width the TXT report's paragraphs are wrapped to; their further lines begin with two spaces.
REPORT_WIDTH = 116
# The study's own files, every one required present and an ordinary file before a game's work (section 15,
# clarification 3, as RAT-188 item 9 keeps it).
STUDY_FILES = ('collective_law_v1.py', 'study_e68.py', 'Run_Study_E68.bat', 'README_E68_STUDY.md')
# The files that carry the study's science: their SHA-256 is its continuity identity in every report (RAT-188 item
# 9). A wording change to the README or the BAT leaves the identity alone; a change to either of these trips the
# continuity guard. A change to the science itself is made as a new study.
IDENTITY_FILES = ('collective_law_v1.py', 'study_e68.py')
# Where the study writes, from the tree root; the folders above it are checked too (section 5).
OUTPUT_FOLDERS = ('results', 'results/studies', 'results/studies/E_068')
# The study's log, one line a run (section 5).
LOG_NAME = 'E68_STUDY_LOG.txt'
# A new file is written under its name with this ending and renamed when whole (section 5).
WRITING_SUFFIX = '.writing'
# The two values of a TXT report that may differ from this run's when its CSV is this run's (RAT-190): each follows
# its label at the start of a line; the SHA-256 is 64 lower-case hexadecimal digits, the version a positive decimal
# integer without a leading zero, ended by '; ' and the draw range.
RESULTS_SHA_LABEL = b'\r\nResults file SHA-256: '
RESULTS_VERSION_LABEL = b'\r\nResults file ledger version and draws: '
SHA256_DIGITS = b'0123456789abcdef'
# The names the permitted view stores for the study (section 5); they register no method.
VIEW_METHOD_ID = 'E_68'
VIEW_KIND = 'UNORDERED_SET'
# What the lock file says holds it, for whoever finds it.
LOCK_PURPOSE = 'E_68 study'
# The earliest-first count of draws a game must have: 104 earlier draws and its first target.
FEWEST_DRAWS = law.MINIMUM_EARLIER_DRAWS + 1
# The readings' names, as the CSV gives them.
PAST, FORWARD, NEXT = 'PAST', 'FORWARD', 'NEXT'
# The CSV's columns (section 5): the draw, the reading, T, each crest's law, each crest's factor, the bits.
CSV_COLUMNS = (['draw', 'reading', 'earlier_draws']
               + [f'crest{crest}_{part}' for crest in law.CRESTS for part in ('step', 'zc', 'zs', 'floor', 'capped')]
               + [f'crest{crest}_factor' for crest in law.CRESTS]
               + [f'crest{crest}_bits' for crest in law.CRESTS] + ['mixture_bits', 'mixture_peak_bits'])
# The columns of a line that are the frozen law (compared on an earlier report's NEXT line): draw, T, the laws.
LAW_COLUMNS = [0, 2] + list(range(3, 3 + 5 * len(law.CRESTS)))
# Exit codes: every game done or left as it was; refused before any game's work; a game not done.
EXIT_DONE = 0
EXIT_REFUSED = 2
EXIT_GAME_NOT_DONE = 3
# Windows' mark of a reparse point (a link or a junction) in a file's attributes.
REPARSE_POINT = 0x400
# The bands of section 4.4, by reading: under 10 bits, 10 to under 20, 20 or more.
BANDS = {FORWARD: ('Did not reach the noting band.',
                   'Worth noting; not a finding (anytime bound 1 in 1,024 for one game). The test goes on.',
                   'Strong evidence against the fair law by this declared test (anytime bound 1 in 1,048,576 for '
                   'one game), put to the owner.'),
         PAST: ('Exploratory: did not reach the noting band.',
                'Exploratory: reached the 10-bit band; warrants attention only.',
                'Exploratory: reached the 20-bit band; warrants attention only; the forward test decides.')}
NOTING_BITS, STRONG_BITS = 10, 20


class GameRefused(Exception):
    """A game's run cannot go on: its reason is logged and no report is written for it.

    last_draw: the game's last draw on file once its results were read (the log gives it), or None before that."""

    def __init__(self, reason: str, last_draw: int | None = None):
        super().__init__(reason)
        self.last_draw = last_draw


class GameUncertain(Exception):
    """The continuity guard found the earlier record and this run disagree: CONTINUITY UNCERTAIN, for the owner."""


class Reading:
    """One reading's evidence (section 4.1): the three wealths and their mixture from 1, the draws it scored, the
    mixture's peak and lowest with the draws they were first reached at (None: the start).

    For example after one draw with factors (1/10, 19/10, 1/10): mixture 7/10, peak 1 at the start, lowest 7/10
    at that draw."""

    def __init__(self, name: str):
        self.name = name
        self.wealths = law.Wealths()
        self.draws = []
        self.peak, self.peak_draw = Fraction(1), None
        self.lowest, self.lowest_draw = Fraction(1), None

    def score(self, draw: int, factors: list) -> None:
        """Multiply in one draw's three factors and keep the peak and the lowest (first reached)."""
        self.wealths.multiply(factors)
        self.draws.append(draw)
        mixture = self.wealths.mixture()
        if mixture > self.peak:
            self.peak, self.peak_draw = mixture, draw
        if mixture < self.lowest:
            self.lowest, self.lowest_draw = mixture, draw

    def bits_fields(self) -> list:
        """The CSV's bits: each crest's, the mixture's and the mixture's peak, for example
        ['0.926', '0.926', '0.926', '0.926', '0.926']."""
        return ([law.bits_text(wealth) for wealth in self.wealths.by_crest]
                + [law.bits_text(self.wealths.mixture()), law.bits_text(self.peak)])

    def band(self) -> str:
        """The band of section 4.4 for this reading's peak, decided on the exact fraction."""
        texts = BANDS[self.name]
        if law.reached(self.peak, STRONG_BITS):
            return texts[2]
        return texts[1] if law.reached(self.peak, NOTING_BITS) else texts[0]

    def summary(self, first_forward: int) -> str:
        """One plain paragraph for the TXT report, or EMPTY when the reading has no draw."""
        title = ('PAST reading (exploratory; indicative)' if self.name == PAST
                 else f'FORWARD test (declared first draw {first_forward})')
        if not self.draws:
            return f'{title}: EMPTY (no draw of this reading is on file).'
        crests = ', '.join(law.bits_text(wealth) for wealth in self.wealths.by_crest)
        return (f'{title}: draws {self.draws[0]} to {self.draws[-1]} ({len(self.draws)} scored). Mixture: final '
                f'{law.bits_text(self.wealths.mixture())} bits; peak {law.bits_text(self.peak)} bits, first reached '
                f'{where(self.peak_draw)}; lowest {law.bits_text(self.lowest)} bits, first reached '
                f'{where(self.lowest_draw)}. Crests 1, 2, 3 final (description only): {crests} bits. Band: '
                f'{self.band()}')


# The plain words of each band for the owner's console line (RAT-188 item 8), by reading and by the peak (under 10
# bits, 10 to under 20, 20 or more). Only the forward test can give evidence; the past reading's upper bands warrant
# attention only (RAT-127 section 4.4, as the TXT's bands say).
PLAIN_BANDS = {FORWARD: ('the 10-bit threshold has not been reached',
                         'the 10-bit noting band has been reached (worth noting; not a finding)',
                         'the 20-bit band has been reached: strong evidence by this declared test, for the owner'),
               PAST: ('the 10-bit threshold has not been reached',
                      'exploratory: the 10-bit band has been reached; this warrants attention only',
                      'exploratory: the 20-bit band has been reached; this warrants attention only, and the forward '
                      'test decides')}


def plain_line(game_id: str, last_draw: int, reading: Reading) -> str:
    """One plain line for the owner's console (RAT-188 item 8), for example 'E_68 POWERBALL through 1596. Forward
    test, 3 draws: now -0.105 bits, peak 0.000 bits: the 10-bit threshold has not been reached.' The band is decided
    by the peak, on the exact fraction, in the reading's own words (the past reading is exploratory at every band);
    a reading with no draw says EMPTY."""
    title = 'Forward test' if reading.name == FORWARD else 'Past reading (exploratory)'
    if not reading.draws:
        return f'E_68 {game_id} through {last_draw}. {title}: EMPTY (no draw of it is on file yet).'
    level = 2 if law.reached(reading.peak, STRONG_BITS) else 1 if law.reached(reading.peak, NOTING_BITS) else 0
    return (f'E_68 {game_id} through {last_draw}. {title}, {len(reading.draws)} draws: now '
            f'{law.bits_text(reading.wealths.mixture())} bits, peak {law.bits_text(reading.peak)} bits: '
            f'{PLAIN_BANDS[reading.name][level]}.')


def where(draw) -> str:
    """'at draw 1300', or 'at the start' when the value was never passed."""
    return 'at the start' if draw is None else f'at draw {draw}'


def law_fields(laws) -> list:
    """The CSV's law columns for the three crests: step, zc, zs, floor, capped (YES or NO) each."""
    fields = []
    for frozen in laws:
        step, zc, zs, floor, capped = frozen.description()
        fields += [str(step), str(zc), str(zs), str(floor), 'YES' if capped else 'NO']
    return fields


def fraction_text(value: Fraction) -> str:
    """An exact fraction as the CSV gives it, for example '19/10' or '1/1'."""
    return f'{value.numerator}/{value.denominator}'


def laws_for_target(earlier_draws, low: int, high: int, counts_1: list, counts_2: list, target: int) -> list:
    """Both routes' laws for the three crests, each from its own arithmetic; refuses (GameRefused) if any part
    differs (section 6). Returns three pairs (route 1's FrozenLaw, route 2's FrozenLaw), kept until the factors
    have been compared; the report gives the agreed description."""
    pairs = []
    for crest in law.CRESTS:
        first = law.law_route_1(earlier_draws, low, high, crest, counts_1)
        second = law.law_route_2(earlier_draws, low, high, crest, counts_2)
        if not law.laws_agree(first, second, counts_1, counts_2):
            raise GameRefused(f'STOP: the two routes\' laws differ at draw {target}, crest {crest} '
                              f'(route 1 {first.description()}, route 2 {second.description()}). Nothing is '
                              f'written; this is a fault in the study\'s code, for Claude to find.')
        pairs.append((first, second))
    return pairs


def factors_for_target(pairs, observed, low: int, high: int, target: int) -> list:
    """The three factors of the observed set, route 1's from its own law and route 2's from its own law; refuses
    (GameRefused) if they differ. Returns route 1's three factors (equal to route 2's)."""
    factors = []
    for first_law, second_law in pairs:
        first = law.factor_route_1(first_law, observed, low, high)
        second = law.factor_route_2(second_law, observed, low, high)
        if first != second:
            raise GameRefused(f'STOP: the two routes\' factors differ at draw {target}, crest {first_law.crest} '
                              f'({first} against {second}). Nothing is written.')
        factors.append(first)
    return factors


class GameWork:
    """A game's whole computed run, before anything is written: its CSV lines, readings, next laws and results.

    game_id: for example 'POWERBALL'.  results: the engine's ResultsOnFile.  low, high: the main barrel.
    lines: the CSV's data lines, oldest target first.  readings: {PAST: Reading, FORWARD: Reading}.
    next_laws: the three FrozenLaws for the draw after the last on file.  first_forward: the declared first draw.
    """

    def __init__(self, game_id, results, low, high, lines, readings, next_laws, first_forward):
        self.game_id, self.results, self.low, self.high = game_id, results, low, high
        self.lines, self.readings, self.next_laws, self.first_forward = lines, readings, next_laws, first_forward


def compute_game(tree_root: Path, game_id: str, first_forward: int | None = None) -> GameWork:
    """Walk one game forward (sections 3 to 6), computing everything before anything is written.

    tree_root: the tree.  game_id: 'POWERBALL' or 'OZLOTTO'.  first_forward: the forward test's first draw;
    None (always, outside the tests) gives the declared constant FORWARD_FIRST_DRAWS[game_id].
    Returns the GameWork. Refuses (GameRefused): the reader refuses the results; fewer than 105 draws; the two
    routes differ; the pure module refuses a draw.
    """
    first_forward = FORWARD_FIRST_DRAWS[game_id] if first_forward is None else first_forward
    try:
        results = results_on_file(Path(tree_root), game_id)
    except (ResultsRefused, LedgerFault, ValueError, OSError) as refusal:
        raise GameRefused(f'the accepted results could not be read: {refusal}') from refusal
    count = results.last_draw - results.first_draw + 1
    if count < FEWEST_DRAWS:
        raise GameRefused(f'{count} draws are on file; the study needs at least {FEWEST_DRAWS} (104 earlier draws '
                          f'and a first target).', results.last_draw)
    barrel = get_profile(game_id).barrels[0]
    low, high = barrel.low, barrel.high
    ring_size = high - low + 1
    counts_1 = law.counts_route_1(ring_size, barrel.selected)
    counts_2 = law.counts_route_2(ring_size, barrel.selected)
    if counts_1 != counts_2:
        raise GameRefused(f'STOP: the two routes\' counts of sets by total place differ for {barrel.selected} of '
                          f'{ring_size}. Nothing is written; a fault in the study\'s code.', results.last_draw)
    readings = {PAST: Reading(PAST), FORWARD: Reading(FORWARD)}
    lines, next_laws = [], None
    try:
        for target in range(results.first_draw + law.MINIMUM_EARLIER_DRAWS, results.last_draw + 2):
            view = permitted_view(results, method_id=VIEW_METHOD_ID, variant_id=law.STUDY_ID, target=target,
                                  observation_view=VIEW_KIND, include_dates=False)
            earlier = [[int(number) for number in row] for row in view.main]
            pairs = laws_for_target(earlier, low, high, counts_1, counts_2, target)
            laws = [first for first, _ in pairs]
            reading = readings[FORWARD if target >= first_forward else PAST]
            if target > results.last_draw:
                next_laws = laws
                factor_fields = [''] * len(law.CRESTS)
                name = NEXT
            else:
                observed = list(read_outcome(results, target)['MAIN'])
                factors = factors_for_target(pairs, observed, low, high, target)
                reading.score(target, factors)
                factor_fields = [fraction_text(factor) for factor in factors]
                name = reading.name
            lines.append(','.join([str(target), name, str(len(earlier))] + law_fields(laws) + factor_fields
                                  + reading.bits_fields()))
    except GameRefused as refusal:
        raise GameRefused(str(refusal), results.last_draw) from refusal
    except (law.StudyRefused, ResultsRefused, ValueError) as refusal:
        raise GameRefused(f'the calculation refused: {refusal}', results.last_draw) from refusal
    return GameWork(game_id, results, low, high, lines, readings, next_laws, first_forward)


def file_sha256(path: Path) -> str:
    """The SHA-256 of a file's bytes, for example '4257a95f...'."""
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def identity_lines() -> list:
    """The lines that tie a report to this study's identity (section 5; section 15, clarification 3, as RAT-188
    item 9 narrows it): the study ID, the specification and its amendment, the frozen table and the SHA-256 of each
    file that carries the science (IDENTITY_FILES)."""
    lines = [f'Study ID: {law.STUDY_ID}', f'Specification: {SPECIFICATION}',
             f'Specification commit: {SPECIFICATION_COMMIT}', f'Specification SHA-256: {SPECIFICATION_SHA256}',
             f'Operational amendment: {OPERATIONAL_AMENDMENT}',
             f'Frozen cosine table SHA-256: {law.cosine_digest()}']
    for name in IDENTITY_FILES:
        lines.append(f'Study file {name} SHA-256: {file_sha256(STUDY_FOLDER / name)}')
    return lines


def missing_study_files() -> list:
    """The study's own files that are not ordinary files beside this program (every report records each one's
    SHA-256, so a run with one missing is refused), for example [] or ['README_E68_STUDY.md']."""
    return [name for name in STUDY_FILES if is_link(STUDY_FOLDER / name) or not (STUDY_FOLDER / name).is_file()]


def report_names(game_id: str, last_draw: int) -> tuple:
    """The two reports' file names, for example ('E68_STUDY_POWERBALL_to_1596.csv', '..._to_1596.txt')."""
    stem = f'E68_STUDY_{game_id}_to_{last_draw}'
    return f'{stem}.csv', f'{stem}.txt'


def csv_bytes(work: GameWork) -> bytes:
    """The CSV report's bytes: a header line and one line a target, ASCII, every line ending CRLF."""
    return windows_lines('\n'.join([','.join(CSV_COLUMNS)] + work.lines) + '\n').encode('ascii')


def txt_bytes(work: GameWork, csv_name: str, csv_digest: str) -> bytes:
    """The TXT report's bytes (section 5): identity, the results read, the CSV's digest, each reading's summary
    with its band, and the laws fixed for the draw after the last on file. ASCII, every line ending CRLF."""
    results = work.results
    next_draw = results.last_draw + 1
    lines = [f'E_68 study report: {work.game_id}, main barrel {work.low} to {work.high}, through draw '
             f'{results.last_draw}', ''] + identity_lines() + [
        f'Forward test\'s first draw (declared at ratification): {work.first_forward}',
        f'Results file SHA-256: {results.sha256}',
        f'Results file ledger version and draws: {results.version}; {results.first_draw} to {results.last_draw}',
        f'Last draw read: {results.last_draw}',
        f'CSV report: {csv_name}',
        f'CSV SHA-256: {csv_digest}',
        '']
    lines += paragraph(
        'How to read it: every scored line was computed after its draw, from the frozen specification; no forecast '
        'file made before a draw is claimed. NEXT is the next draw not on file, which need not be a draw not yet '
        'drawn; it is an unscored law and the next report\'s continuity anchor. The results read are this tree\'s '
        'own accepted results, through the last draw named above; each game is read whole, whichever game the '
        'research job before it worked.')
    lines += [''] + paragraph(work.readings[PAST].summary(work.first_forward))
    lines += [''] + paragraph(work.readings[FORWARD].summary(work.first_forward))
    lines += ['', f'The laws fixed for draw {next_draw}, the next draw not on file (not scored):']
    for frozen in work.next_laws:
        step, zc, zs, floor, capped = frozen.description()
        lines.append(f'  crest {frozen.crest}: step {step}, zc {zc}, zs {zs}, floor {floor}, capped '
                     f'{"YES" if capped else "NO"}')
    lines += [''] + paragraph('Neither reading is a probability that draws are fair, a p-value of the wave model or '
                              'proof of a wave. The study never names a ticket.')
    return windows_lines('\n'.join(lines) + '\n').encode('ascii')


def paragraph(text: str) -> list:
    """A paragraph of the TXT report as lines of at most REPORT_WIDTH characters, the further ones indented by two
    spaces (so that no further line can be read as one of the report's 'name: value' lines)."""
    return textwrap.wrap(text, REPORT_WIDTH, subsequent_indent='  ', break_long_words=False, break_on_hyphens=False)


def is_link(path: Path) -> bool:
    """True if a name is a link, a junction or another reparse point (never followed)."""
    try:
        status = os.lstat(path)
    except FileNotFoundError:
        return False
    return stat.S_ISLNK(status.st_mode) or bool(getattr(status, 'st_file_attributes', 0) & REPARSE_POINT)


def check_file_name(path: Path) -> None:
    """Refuse (LaunchRefused) a name in the output folder that is a link, or exists and is not an ordinary file."""
    if is_link(path):
        raise LaunchRefused(f'{path} is a link or a junction; the study follows none. Remove it (it is not the '
                            f'study\'s) and run the study again.')
    if path.exists() and not path.is_file():
        raise LaunchRefused(f'{path} exists and is not an ordinary file. Move it away and run the study again.')


def prepare_output_folder(tree_root: Path) -> Path:
    """Check the output folders and the log's name (section 15, clarification 2), make the folders that are
    missing, and return the study's output folder. Called with the tree's lock held. Refuses (LaunchRefused) as
    check_real_folder and check_file_name do; nothing has been written when it refuses."""
    for relative in OUTPUT_FOLDERS:
        check_real_folder(tree_root, relative)
    folder = Path(tree_root).joinpath(*OUTPUT_FOLDERS[-1].split('/'))
    folder.mkdir(parents=True, exist_ok=True)
    for relative in OUTPUT_FOLDERS:
        check_real_folder(tree_root, relative)
    check_file_name(folder / LOG_NAME)
    return folder


def read_report_identity(txt_path: Path) -> dict:
    """The fields an earlier TXT report records, by the start of their lines: 'Study ID', 'Specification', the
    table and each study file's SHA-256, 'Last draw read', 'CSV SHA-256'. Returns {line start: rest}."""
    fields = {}
    for line in txt_path.read_bytes().decode('ascii', errors='replace').splitlines():
        if ': ' in line and not line.startswith(' '):
            start, rest = line.split(': ', 1)
            fields.setdefault(start, rest)
    return fields


def earlier_reports(folder: Path, game_id: str) -> tuple:
    """The game's earlier reports a successful run made: both files present, ordinary files, and the CSV's
    recorded digest equal to the CSV (section 15, clarification 3). Returns (sorted list of (last draw, csv path,
    txt path, fields), notes on incomplete ones), for example ([(1595, ..., ..., {...})], [])."""
    prefix = f'E68_STUDY_{game_id}_to_'
    found, notes = [], []
    for txt_path in sorted(folder.glob(f'{prefix}*.txt')):
        last_text = txt_path.name[len(prefix):-len('.txt')]
        if not last_text.isdigit():
            continue
        csv_path = txt_path.with_suffix('.csv')
        check_file_name(txt_path)
        check_file_name(csv_path)
        fields = read_report_identity(txt_path)
        if not csv_path.is_file() or fields.get('CSV SHA-256') != file_sha256(csv_path):
            notes.append(f'{txt_path.name}: its CSV is missing or does not match its recorded digest; not counted '
                         f'as an earlier record')
            continue
        found.append((int(last_text), csv_path, txt_path, fields))
    for csv_path in sorted(folder.glob(f'{prefix}*.csv')):
        check_file_name(csv_path)
        if not csv_path.with_suffix('.txt').is_file():
            notes.append(f'{csv_path.name}: its TXT report is missing; not counted as an earlier record')
    return sorted(found), notes


def check_continuity(work: GameWork, latest) -> None:
    """The continuity guard (section 5, S68-C04; section 15, clarification 3) against the latest earlier report.

    latest: (last draw, csv path, txt path, fields) or None. The earlier CSV must have exactly the form this
    program writes: ASCII, every line ending CRLF, the header, then one line a target from the game's first target
    to its last draw + 1, each with every column, the last one alone its NEXT line. Each scored line must equal this
    run's line for that draw byte for byte; its NEXT line's law part (LAW_COLUMNS) must equal this run's.
    Refuses (GameUncertain): the results now end before it; its TXT's last draw is not its name's; its identity is
    not this run's; its CSV is not of that form; any line differs.
    """
    if latest is None:
        return
    last_draw, csv_path, txt_path, fields = latest
    if last_draw > work.results.last_draw:
        raise GameUncertain(f'the accepted results now end at draw {work.results.last_draw}, before the earlier '
                            f'report {txt_path.name}')
    if fields.get('Last draw read') != str(last_draw):
        raise GameUncertain(f'{txt_path.name} records "Last draw read: {fields.get("Last draw read")}", not the '
                            f'draw its name gives')
    for line in identity_lines():
        start, rest = line.split(': ', 1)
        if fields.get(start) != rest:
            raise GameUncertain(f'{txt_path.name} records "{start}: {fields.get(start)}", this run "{rest}"; a '
                                f'changed study is not certified silently (the owner reviews it)')
    data = csv_path.read_bytes()
    header = (','.join(CSV_COLUMNS) + '\r\n').encode('ascii')
    if not data.isascii() or not data.startswith(header) or not data.endswith(b'\r\n'):
        raise GameUncertain(f'{csv_path.name} is not ASCII, or lacks this program\'s header or final line end')
    earlier_lines = data[len(header):-2].split(b'\r\n')
    if any(b'\r' in line or b'\n' in line for line in earlier_lines):
        raise GameUncertain(f'{csv_path.name} has a line that does not end CRLF')
    first_target = work.results.first_draw + law.MINIMUM_EARLIER_DRAWS
    expected = list(range(first_target, last_draw + 2))
    if len(earlier_lines) != len(expected):
        raise GameUncertain(f'{csv_path.name} holds {len(earlier_lines)} lines; draws {first_target} to '
                            f'{last_draw + 1} are {len(expected)}')
    mine = {int(line.split(',', 1)[0]): line.encode('ascii') for line in work.lines}
    for draw, line in zip(expected, earlier_lines):
        parts = line.split(b',')
        if len(parts) != len(CSV_COLUMNS) or parts[0] != str(draw).encode('ascii'):
            raise GameUncertain(f'{csv_path.name}: the line for draw {draw} is missing or not whole')
        if draw == last_draw + 1:
            ours = mine[draw].split(b',')
            if parts[1] != NEXT.encode('ascii') or [parts[i] for i in LAW_COLUMNS] != [ours[i] for i in LAW_COLUMNS]:
                raise GameUncertain(f'{csv_path.name}: the law it fixed for draw {draw} (its NEXT line) is not the '
                                    f'law this run used')
        elif line != mine[draw]:
            raise GameUncertain(f'{csv_path.name}: its line for draw {draw} differs from this run\'s')


def write_new_file(path: Path, data: bytes) -> None:
    """Write a new file under a temporary name ending .writing and rename it when whole (section 5)."""
    temporary = path.with_name(path.name + WRITING_SUFFIX)
    with open(temporary, 'xb') as handle:
        handle.write(data)
    os.rename(temporary, path)


def same_output_as_on_disk(on_disk: bytes, this_run: bytes) -> tuple | None:
    """RAT-190: whether a TXT report on disk differs from this run's TXT only in the results file's SHA-256 and
    ledger version, each at its own place and in its own form, every other byte the same (both labels, the draw
    range, every CRLF and the final line end). The caller has already found the CSV beside it to be this run's.

    on_disk: the TXT on disk. this_run: the TXT this run would write. Returns (the version on disk as text, whether
    the SHA-256 differs), for example ('4', False), or None when anything else differs. The two old values are
    found at the places this run's TXT gives, checked for their form, put into this run's bytes, and the result
    compared with the TXT on disk exactly: no line splitting and no number conversion.
    """
    if this_run.count(RESULTS_SHA_LABEL) != 1 or this_run.count(RESULTS_VERSION_LABEL) != 1:
        return None
    sha_at = this_run.index(RESULTS_SHA_LABEL) + len(RESULTS_SHA_LABEL)
    version_at = this_run.index(RESULTS_VERSION_LABEL) + len(RESULTS_VERSION_LABEL)
    version_end = this_run.find(b'; ', version_at)
    if not sha_at + 64 <= version_at < version_end:
        return None
    old_sha = on_disk[sha_at:sha_at + 64]
    if len(old_sha) != 64 or any(byte not in SHA256_DIGITS for byte in old_sha):
        return None
    middle = this_run[sha_at + 64:version_at]
    if on_disk[sha_at + 64:version_at] != middle:
        return None
    rest = on_disk[version_at:]
    digits = 0
    while digits < len(rest) and rest[digits:digits + 1].isdigit():
        digits += 1
    old_version = rest[:digits]
    if not old_version or old_version.startswith(b'0'):
        return None
    rebuilt = this_run[:sha_at] + old_sha + middle + old_version + this_run[version_end:]
    if rebuilt != on_disk:
        return None
    return old_version.decode('ascii'), old_sha != this_run[sha_at:sha_at + 64]


def same_output_note(stored_version: str, read_version, sha_changed: bool) -> str:
    """The log's and the console's words for a report left under RAT-190, for example 'stored ledger version 4,
    read version 5, results SHA-256 the same, same draw range and identical E_68 CSV, original TXT retained'."""
    return (f'stored ledger version {stored_version}, read version {read_version}, results SHA-256 '
            f'{"changed" if sha_changed else "the same"}, same draw range and identical E_68 CSV, original TXT '
            f'retained')


def write_reports(folder: Path, work: GameWork) -> tuple:
    """The order of work of section 5 for one game, after everything is computed: refuse a leftover .writing file
    or an existing report with other bytes, but for a TXT that RAT-190 leaves (same_output_as_on_disk, beside a CSV
    that is this run's); check continuity against the latest earlier report (so that results that now end before
    it are CONTINUITY UNCERTAIN even when this run's reports exist); leave identical reports; write what is
    missing.

    Returns (status, notes), status 'DONE' or 'LEFT AS IS'. Refuses (GameRefused, GameUncertain)."""
    csv_name, txt_name = report_names(work.game_id, work.results.last_draw)
    leftovers = sorted(path.name for path in folder.glob(f'E68_STUDY_{work.game_id}_to_*{WRITING_SUFFIX}'))
    if leftovers:
        raise GameRefused(f'{leftovers[0]} is left from an earlier fault; look at it, remove it, and run again')
    new_csv = csv_bytes(work)
    new_txt = txt_bytes(work, csv_name, hashlib.sha256(new_csv).hexdigest())
    planned = ((folder / csv_name, new_csv), (folder / txt_name, new_txt))
    left_note = None
    for path, data in planned:
        check_file_name(path)
        if path.exists() and path.read_bytes() != data:
            kept = None
            if path.name == txt_name and (folder / csv_name).is_file() and (folder / csv_name).read_bytes() == new_csv:
                kept = same_output_as_on_disk(path.read_bytes(), data)
            if kept is None:
                raise GameRefused(f'{path.name} exists with other bytes; it is kept and nothing is written')
            left_note = same_output_note(kept[0], work.results.version, kept[1])
    reports, notes = earlier_reports(folder, work.game_id)
    check_continuity(work, reports[-1] if reports else None)
    if all(path.exists() for path, _ in planned):
        return 'LEFT AS IS', notes + ([left_note] if left_note else [])
    for path, data in planned:
        if not path.exists():
            write_new_file(path, data)
    return 'DONE', notes


def run_game(tree_root: Path, folder: Path, game_id: str) -> tuple:
    """Compute one game and write its reports. Returns (status, last draw or None, text, plain lines): status
    'DONE', 'LEFT AS IS', 'REFUSED' or 'CONTINUITY UNCERTAIN'; text the reason or the notes, for the log and
    console; the plain lines of RAT-188 item 8 (the forward test, then the past reading) on DONE and LEFT AS IS,
    [] otherwise."""
    if law.cosine_digest() != law.COSINE_SHA256:
        return 'REFUSED', None, 'the frozen table\'s SHA-256 is not the pinned one; the study\'s file is damaged', []
    missing = missing_study_files()
    if missing:
        return 'REFUSED', None, (f'the study\'s own file {", ".join(missing)} is missing beside study_e68.py (all '
                                 f'four of its files must be there); install the release again, or in DEV take '
                                 f'them from Git again'), []
    try:
        work = compute_game(tree_root, game_id)
    except GameRefused as refusal:
        return 'REFUSED', refusal.last_draw, str(refusal), []
    try:
        status, notes = write_reports(folder, work)
    except GameRefused as refusal:
        return 'REFUSED', work.results.last_draw, str(refusal), []
    except GameUncertain as doubt:
        return 'CONTINUITY UNCERTAIN', work.results.last_draw, f'{doubt}; no report written, earlier ones kept', []
    except LaunchRefused as refusal:
        return 'REFUSED', work.results.last_draw, str(refusal), []
    plain = [plain_line(game_id, work.results.last_draw, work.readings[name]) for name in (FORWARD, PAST)]
    return status, work.results.last_draw, '; '.join(notes), plain


def append_log(folder: Path, line: str) -> None:
    """Add one line to the study's log, ASCII, ending CRLF; the log's name was checked under the lock."""
    check_file_name(folder / LOG_NAME)
    with open(folder / LOG_NAME, 'ab') as handle:
        handle.write(windows_lines(line.encode('ascii', errors='replace').decode('ascii') + '\n').encode('ascii'))


def games_asked(arguments: list) -> list:
    """The games the command line asks for: POWERBALL, OZLOTTO or BOTH (the default). Refuses (ValueError)."""
    if not arguments:
        return list(GAMES)
    if len(arguments) == 1 and arguments[0].upper() in GAMES + (BOTH,):
        word = arguments[0].upper()
        return list(GAMES) if word == BOTH else [word]
    raise ValueError(f'the study takes one word, POWERBALL, OZLOTTO or BOTH (the default), not '
                     f'{" ".join(arguments)!r}. Run_Studies.bat runs it with no word (both games).')


def software_refusal(settings) -> str | None:
    """In a QA or a PROD, the tree's software against its installed record (the existing check the commands make at
    their start; RAT-188 item 7). Returns None if it is as recorded or the tree is DEV, else the STOP's words."""
    if settings.role not in ROLES_WITH_A_RECORD:
        return None
    try:
        check_installed(settings.tree_root)
    except SoftwareDiffers as stop:
        return f'STOP: {stop}'
    except Exception as fault:              # reading the methods' declarations can be refused too: said, not raised
        return f'REFUSED: the installed software could not be checked: {type(fault).__name__}: {fault}'
    return None


def main(arguments: list, tree_folder: Path = TREE_ROOT) -> int:
    """Run the study (section 5, as RAT-188 amends it: in any tree). arguments: the words after the launcher, for
    example [] or ['BOTH']. tree_folder: the tree (the tests give a fixture tree). Returns the exit code: 0 every
    game done or left as it was, 2 refused before any game's work (the words, the tree's settings, the lock, the
    installed software of a QA or a PROD, or an unsafe output path: console only, no log line, nothing written but
    the lock while it was held), 3 a game refused or its continuity uncertain.
    """
    try:
        games = games_asked(arguments)
        settings = enter_tree(Path(tree_folder))
    except (ValueError, SettingsRefused, LaunchRefused) as refusal:
        print(f'E_68 study REFUSED (before its log could be opened, so no log line): {refusal}', file=sys.stderr)
        return EXIT_REFUSED
    when = datetime.now().astimezone().strftime('%Y-%m-%d %H:%M')
    print(f'E_68 study ({law.STUDY_ID}) in the {settings.role} tree {settings.tree_root}: {", ".join(games)}.')
    try:
        with tree_lock(settings.tree_root, LOCK_PURPOSE, when):
            stop = software_refusal(settings)
            if stop:
                print(f'E_68 study REFUSED (before its log could be opened, so no log line): {stop}', file=sys.stderr)
                return EXIT_REFUSED
            folder = prepare_output_folder(settings.tree_root)
            print(f'Reports go to {folder}.')
            outcomes, plain = [], []
            for game_id in games:
                print(f'{game_id}: walking forward (both routes at every target; this takes about a minute).')
                status, last_draw, text, lines = run_game(settings.tree_root, folder, game_id)
                outcomes.append((game_id, status, last_draw, text))
                print(f'{game_id}: {status}' + (f' (to draw {last_draw})' if last_draw else '')
                      + (f': {text}' if text else ''))
                plain += lines or [f'E_68 {game_id}: {status}; no reading this time (the reason is above and in '
                                   f'{folder / LOG_NAME}).']
            append_log(folder, ' | '.join([when, law.STUDY_ID, 'asked ' + ' '.join(games)] + [
                f'{game_id} to {last_draw if last_draw else "-"}: {status}' + (f': {text}' if text else '')
                for game_id, status, last_draw, text in outcomes]))
    except LaunchRefused as refusal:
        print(f'E_68 study REFUSED (before its log could be opened, so no log line): {refusal}', file=sys.stderr)
        return EXIT_REFUSED
    for line in plain:
        print(line)
    done = all(status in ('DONE', 'LEFT AS IS') for _, status, _, _ in outcomes)
    print('E_68 study finished: ' + ('every game done or left as it was.' if done else
                                     'a game was refused or its continuity is uncertain; see above and the log.'))
    return EXIT_DONE if done else EXIT_GAME_NOT_DONE


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
