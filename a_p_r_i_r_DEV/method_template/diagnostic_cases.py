"""The method template's proof: the shared cases that show a method's interactions with the real engine.

What this file is for
    Each case below takes a method's files, copies them into a disposable invented tree (the engine's own test
    fixtures, tests/research_fixtures.py), gives the real engine invented draws, and checks what actually happens:
    the variant is found and loaded from the copy; compute() is given the frozen task and only the earlier draws;
    the engine reads the ranking, TOP and WORST out of the scores; verify() checks the assembled record; a whole
    research job forecasts and scores. Each case raises CaseFailed, saying what was expected and what was found,
    when anything differs, and writes what it observed through a Report.

    The same cases serve three uses (the design's three purposes):
      - the template's proof, on the inert payload beside this file (method_template/payload/, the .txt files);
      - the permanent regression test, tests/test_research_method_template.py, which runs them in the suite;
      - a real method's own test, copied from that file, which runs the generic cases on the method's files in
        DEV's src/methods with the method's own invented draws and hand-worked answers;
    and check_named_variant() is the read-only INTERFACE CHECK of one living variant, by `diagnose.py
    <family>/<variant>`. None of it is a proof of a method's science: only the method's own known answers and an
    independent review are.

    Nothing here writes outside the temporary folder it is given, reads anything of a real tree but DEV's own
    source files, or lets the real results updater run (the fixtures put a stand-in that refuses in its place).

Which part of the design it carries out
    a_p_r_i_r_DEV/method_template/Method_Template_Detailed_Design_v0_3_CANDIDATE_20261130.md (RAT-101), sections
    2 to 4, with the two implementation readings of decision log entry 520.

Which of the project's own modules it uses
    research_fixtures (tests/)  make_tree, run_job, write_results, list_lines, LEDGER_COLUMNS: invented trees and
                                the research job run in them
    research.forecast_engine    compute_target: one variant's forecast for one target, as the job makes it;
                                read_out (watched, never changed): the readout's call
    research.variant_folders    find_variants, read_variant, load_method: how the engine finds and imports methods
    research.reader             results_on_file, header_for: the invented results the engine reads;
                                permitted_view: views built for another task (case 3)
    research.method_api         MethodFailed: a method's declared failure (shown once, case 10)
    research.code_identity      infrastructure_files: what the engine's fingerprint covers (case 12)
    tree_parts (deploy/)        infrastructure_paths: what an install would carry (case 12)
    _common.contract_forecast   ScoredRanking, ProbabilityVector: to alter a method's output (a planted fault)
    _common.contract_task       MethodTask: to build a task for another variant, method or view
    _common.game_profiles       get_profile: the two games' first draws and barrels

What uses it
    method_template/diagnose.py; tests/test_research_method_template.py and its copies for real methods.
"""
from __future__ import annotations

import hashlib
import importlib
import json
import math
import re
import shutil
import sys
from contextlib import contextmanager
from dataclasses import dataclass, field, replace
from fractions import Fraction
from pathlib import Path

import research_fixtures as fx
import tree_parts
from _common.contract_forecast import ProbabilityVector, ScoredRanking
from _common.contract_task import MethodTask
from _common.game_profiles import get_profile
from research import code_identity, forecast_engine
from research.method_api import MethodFailed
from research.reader import header_for, permitted_view, results_on_file
from research.variant_folders import VariantRefused, find_variants, load_method, read_variant

# Where things are: this folder, the DEV tree it lies in, the inert payload, and DEV's living methods.
TEMPLATE_FOLDER = Path(__file__).resolve().parent
DEV_ROOT = TEMPLATE_FOLDER.parent
PAYLOAD_FOLDER = TEMPLATE_FOLDER / 'payload'
LIVING_METHODS = DEV_ROOT / 'src' / 'methods'
# The ending every payload file carries so that nothing imports or discovers it; a copy drops only this.
INERT_ENDING = '.txt'
# The demonstration's names. No file under DEV's src/ may hold any of them, nor a file name ending as the inert
# payload's do (case 13 and the suite's guard): they would mean demonstration material left in a real method.
SENTINEL = 'TEMPLATE_DEMO_ONLY'
DEMO_FAMILY = 'E_990'
DEMO_VARIANTS = ('DEMO_LAST2_V1', 'DEMO_LAST3_V1')
DEMO_NAMES = (SENTINEL, DEMO_FAMILY) + DEMO_VARIANTS
INERT_NAME_ENDINGS = ('.py.txt', '.json.txt')
# Files the marker scan passes over: Python's own caches, which are made from the source it does scan.
CACHE_FOLDER, CACHE_ENDINGS = '__pycache__', ('.pyc', '.pyo')
# A variant's identity as people write it: family folder / variant folder, for example E_009/EXP_DECAY_5_6_V1.
IDENTITY_PATTERN = re.compile(r'(E_\d{3})/([A-Z0-9_]{3,96})\Z')
# The games, in the order every case works them.
GAMES = ('POWERBALL', 'OZLOTTO')
# How many marked demonstration blocks ("# BEGIN TEMPLATE_DEMO_ONLY" ... "# END TEMPLATE_DEMO_ONLY") each payload file
# must hold, so that the template's proof notices a boundary lost from the original payload (case 1).
REQUIRED_BLOCKS = {'E_990/core_v1.py': 5, 'E_990/variants.py': 1}
BLOCK_BEGIN, BLOCK_END = '# BEGIN TEMPLATE_DEMO_ONLY', '# END TEMPLATE_DEMO_ONLY'
# The interface the generic cases and the named check cover: the one view every living method uses. A method with
# another view is reported as outside their scope, never passed.
CHECKED_VIEW = 'UNORDERED_SET'


class CaseFailed(AssertionError):
    """A case found something other than what it expected. The message says what, where, what was expected and
    what was found."""


class Report:
    """Where a case writes what it observed: one line each, in the order observed.

    say: called with each line (diagnose.py prints them); by default they are only kept in `lines`.
    """

    def __init__(self, say=None):
        """say: a function taking one line of text, or None to keep the lines only."""
        self.lines = []
        self.say = say

    def note(self, text: str) -> None:
        """Record one observation, for example note('POWERBALL E_990/DEMO_LAST2_V1 target 1147: FORECAST').
        Returns nothing."""
        self.lines.append(text)
        if self.say is not None:
            self.say(text)


def expect(condition: bool, what: str, expected=None, found=None) -> None:
    """Refuse (CaseFailed) unless the condition holds.

    condition: what must be true.  what: what is being checked, for example 'POWERBALL MAIN scores at 1147'.
    expected, found: shown in the message when given, for example expected [1, 2], found [1, 3].
    Returns nothing.
    """
    if not condition:
        detail = '' if expected is None and found is None else f': expected {expected!r}, found {found!r}'
        raise CaseFailed(f'{what}{detail}')


# ---------------------------------------------------------------------------------------------------------------
# What a case is given: the method's files, and its invented draws with their hand-worked answers.
# ---------------------------------------------------------------------------------------------------------------

@dataclass(frozen=True)
class Subject:
    """The method a case works on: its family, its variants, and where each of its files comes from.

    family: the family folder, for example 'E_990'.  variants: its variant folders, for example
        ('DEMO_LAST2_V1', 'DEMO_LAST3_V1').
    copies: (source file, path under a tree's src/methods) for every file, for example
        ((Path('.../payload/E_990/core_v1.py.txt'), 'E_990/core_v1.py'), ...).
    helper_modules: modules of declared helpers outside the family, for example ('_shared.occurrence_counts_v1',),
        which a case forgets and checks the origin of as it does the family's own.
    """
    family: str
    variants: tuple
    copies: tuple
    helper_modules: tuple = ()

    def identity(self, variant: str) -> str:
        """A variant's identity, for example 'E_990/DEMO_LAST2_V1'."""
        return f'{self.family}/{variant}'


@dataclass(frozen=True)
class KnownAnswers:
    """A method's invented draws and the answers worked out by hand from them (never by the method's own code).

    rows: {game: one (main numbers, other numbers) for each draw from the game's first, in order}; the other
        numbers are (the Powerball,) for Powerball and the three supplementaries for Oz Lotto, for example
        {'POWERBALL': (((1, 2, 3, 4, 5, 6, 7), (3,)), ...), 'OZLOTTO': (...)}.
    scores: {(variant, offset of the target from the first draw): {barrel: {number: score}}}; every number not
        listed scores 0, for example {('DEMO_LAST2_V1', 2): {'MAIN': {7: 2, 1: 1, ...}, 'POWERBALL': {3: 1, 5: 1}}}.
        A barrel the game does not have is ignored for that game (POWERBALL in Oz Lotto).
    score_types: {variant: int or float}: the type every score of the variant must have.
    probabilities: {(variant, offset): {barrel: {number: exact chance}}} where the variant returns probabilities;
        every number not listed has 0. A variant absent from every key returns none.
    provenance: {variant: the probability vector's provenance text}, for those that return one.
    short_history: {variant: offsets of targets with too few earlier draws, at which the method answers "too
        little history"}, for example {'DEMO_LAST2_V1': (1,)}. Only offsets after the first draw are legal targets.
    later_rows: {game: {offset: (main numbers, other numbers)}} that replace draws at and after a checked target;
        the forecast for that target must not change at all, for example {'POWERBALL': {3: (...), 4: (...)}}.
    later_target: the offset of that target, for example 3.
    earlier_change: (offset, {game: (main numbers, other numbers)}): one earlier draw changed in a legal way.
    earlier_answers: {(variant, offset): {barrel: {number: new score}}}: what that change must do.
    supplementary_change: (offset, three other supplementary numbers) for Oz Lotto, which changes no forecast.
    """
    rows: dict
    scores: dict
    score_types: dict
    probabilities: dict = field(default_factory=dict)
    provenance: dict = field(default_factory=dict)
    short_history: dict = field(default_factory=dict)
    later_rows: dict = field(default_factory=dict)
    later_target: int | None = None
    earlier_change: tuple | None = None
    earlier_answers: dict = field(default_factory=dict)
    supplementary_change: tuple | None = None


def template_subject(payload: Path = PAYLOAD_FOLDER) -> Subject:
    """The template's demonstration family as a Subject: every inert file of the payload, copied with only its
    ending '.txt' dropped.

    payload: the payload folder; a planted-fault test gives a changed copy of it.
    Returns, for example, Subject('E_990', ('DEMO_LAST2_V1', 'DEMO_LAST3_V1'),
        ((Path('.../payload/E_990/__init__.py.txt'), 'E_990/__init__.py'), ...)).
    Refuses (CaseFailed) a payload file whose name does not end '.txt'.
    """
    copies = []
    for path in sorted(p for p in payload.rglob('*') if p.is_file()):
        relative = path.relative_to(payload).as_posix()
        expect(relative.endswith(INERT_ENDING), f'{path}: every payload file ends {INERT_ENDING}', INERT_ENDING,
               path.name)
        copies.append((path, relative[:-len(INERT_ENDING)]))
    return Subject(family=DEMO_FAMILY, variants=DEMO_VARIANTS, copies=tuple(copies))


def living_subject(family: str, variants, methods_root: Path = LIVING_METHODS) -> Subject:
    """A family of DEV's own src/methods as a Subject: exactly the files each variant's declaration lists, read
    from where they are (nothing is written there).

    family: for example 'E_020'.  variants: its variant folders to work on, for example ('MY_IDEA_V1',).
    Returns the Subject, its helper_modules being the declared helpers outside the family, for example
        ('_shared.occurrence_counts_v1',).
    Refuses (CaseFailed) a variant that the engine itself refuses (its declaration or files are not right).
    """
    copies, helpers = {}, set()
    for variant in variants:
        try:
            found = read_variant(methods_root, family, variant)
        except VariantRefused as refusal:
            raise CaseFailed(f'{family}/{variant} is refused by the engine: {refusal}') from None
        for relative, _ in found.fingerprint_lines:
            copies[relative] = methods_root / relative
            if not relative.startswith(f'{family}/') and relative.endswith('.py'):
                helpers.add(relative[:-len('.py')].replace('/', '.'))
    return Subject(family=family, variants=tuple(variants),
                   copies=tuple((source, relative) for relative, source in sorted(copies.items())),
                   helper_modules=tuple(sorted(helpers)))


# ---------------------------------------------------------------------------------------------------------------
# Invented trees, and importing a method from one without mixing it with another tree's copy.
# ---------------------------------------------------------------------------------------------------------------

def write_rows(tree: Path, game_id: str, rows) -> None:
    """Write a game's invented results file, draw by draw from the game's first, with a version ledger of one
    line; nothing else of the fixtures' generator is used, so the draws are exactly the ones given.

    tree: the invented tree.  rows: (main numbers, other numbers) for each draw, as KnownAnswers.rows holds them.
    Returns nothing.
    """
    profile = get_profile(game_id)
    lines = [','.join(header_for(game_id))]
    for offset, (main, others) in enumerate(rows):
        draw = profile.first_draw + offset
        lines.append(','.join([str(draw), profile.derived_date(draw).isoformat()]
                              + [str(n) for n in tuple(main) + tuple(others)]))
    raw = ('\n'.join(lines) + '\n').encode('ascii')
    folder = tree / 'source_data'
    folder.mkdir(parents=True, exist_ok=True)
    (folder / f'{game_id}_results_master.csv').write_bytes(raw)
    last = profile.first_draw + len(rows) - 1
    ledger = [','.join(fx.LEDGER_COLUMNS), ','.join(['1', '2026-01-01T00:00:00+00:00', 'INIT',
                                                     hashlib.sha256(raw).hexdigest(), str(profile.first_draw),
                                                     str(last), str(len(rows))])]
    (folder / f'{game_id}_results_master_ledger.csv').write_bytes(('\n'.join(ledger) + '\n').encode('ascii'))


def make_fixture_tree(workdir: Path, name: str, subject: Subject, rows_by_game: dict | None = None) -> Path:
    """Make an invented DEV tree in workdir holding the subject's files and, if given, invented draws.

    workdir: a temporary folder the caller owns.  name: the tree's name, for example 'proof' (the role is added).
    rows_by_game: {game: rows} as KnownAnswers.rows, or None (the caller writes the results).
    Returns the tree's folder. Each file is copied byte for byte, by its exact relative path.
    """
    tree = fx.make_tree(workdir / name)
    methods = tree / 'src' / 'methods'
    for source, relative in subject.copies:
        destination = methods / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, destination)
    for game_id, rows in (rows_by_game or {}).items():
        write_rows(tree, game_id, rows)
    return tree


def _module_names(subject: Subject) -> list:
    """The names in sys.modules that belong to the subject: its family's package and everything under it, and the
    top package of each declared outside helper with everything under it (for the helper
    '_shared.occurrence_counts_v1', '_shared' and every '_shared.*'), so that no earlier import of a package or of
    a sibling helper stands in for the tree's copy.

    subject: whose modules.
    Returns the names, for example ['E_990', 'E_990.core_v1', 'E_990.DEMO_LAST2_V1.method'], or for E_009
    ['E_009', 'E_009.core_v1', ..., '_shared', '_shared.occurrence_counts_v1']; [] when none is imported.
    """
    tops = [subject.family] + sorted({helper.split('.')[0] for helper in subject.helper_modules})
    return [name for name in sys.modules if any(name == top or name.startswith(top + '.') for top in tops)]


@contextmanager
def imports_from(tree: Path, subject: Subject):
    """Import the subject's modules from this tree only, for the length of a `with` block.

    Before: the subject's modules already imported are set aside and the tree's methods folder is put first on the
    import path. After, even on an exception: the tree's modules are forgotten, the path is taken off and what was
    set aside is put back, so that one tree's copy never stands in for another's.
    tree: the invented tree.  subject: whose modules.
    Yields nothing.
    """
    set_aside = {name: sys.modules.pop(name) for name in _module_names(subject)}
    methods = str(tree / 'src' / 'methods')
    sys.path.insert(0, methods)
    importlib.invalidate_caches()
    try:
        yield
    finally:
        for name in _module_names(subject):
            del sys.modules[name]
        sys.path.remove(methods)
        sys.modules.update(set_aside)
        importlib.invalidate_caches()


def check_origins(tree: Path, subject: Subject) -> list:
    """Refuse (CaseFailed) unless every imported module of the subject (see _module_names) was loaded from this
    tree's copy. A namespace package, which has no file of its own (such as _shared), is passed over; the modules
    under it are checked.

    tree: the invented tree.  subject: whose modules.
    Returns the names checked, for example ['E_990', 'E_990.DEMO_LAST2_V1.method', 'E_990.core_v1', ...].
    Refuses (CaseFailed), naming the module and where it came from, for example a _shared helper imported from
    DEV's own src/methods because the tree has no copy of it.
    """
    names = sorted(_module_names(subject))
    root = (tree / 'src' / 'methods').resolve()
    for name in names:
        origin = getattr(sys.modules[name], '__file__', None)
        if origin is not None:
            expect(root in Path(origin).resolve().parents, f'module {name} comes from the invented tree',
                   str(root), origin)
    return names


def the_variant(tree: Path, subject: Subject, variant: str):
    """The engine's own Variant for one variant of an invented tree, as the research job finds it.

    tree: the invented tree.  subject: the method.  variant: for example 'DEMO_LAST2_V1'.
    Returns the Variant, for example Variant(family='E_990', variant='DEMO_LAST2_V1', fingerprint='c23b...', ...).
    Refuses (CaseFailed) if the engine refuses the folder (naming why) or does not find it.
    """
    variants, refused = find_variants(tree / 'src' / 'methods')
    named = [why for identity, why in refused if identity == subject.identity(variant)]
    expect(not named, f'{subject.identity(variant)} is accepted by the engine', 'no refusal', named)
    found = [v for v in variants if v.family == subject.family and v.variant == variant]
    expect(len(found) == 1, f'{subject.identity(variant)} is found by the engine', 1, len(found))
    return found[0]


# ---------------------------------------------------------------------------------------------------------------
# Watching one target: what compute() and verify() are given and give back, around the real engine.
# ---------------------------------------------------------------------------------------------------------------

class Watched:
    """A method as the engine sees it, for one target: compute() and verify() call the real ones exactly once
    each and record what passed. Nothing in the method or the engine is changed.

    module: the imported method.py.  events: the shared list the calls are recorded in, in order.
    alter: None, or a function taking compute()'s output and returning another (a planted fault, cases 9 and 10).
    instead: None, or a function used in place of the method's compute() (case 10's planted failures).
    """

    def __init__(self, module, events: list, alter=None, instead=None):
        """Keep the method and the planted faults; nothing is called yet.

        module: the imported method.py.  events: the shared list of calls.  alter, instead: see the class.
        Returns nothing. Afterwards task, view, output, record, diagnostic and verify_said hold what was observed
        (None until observed), for example verify_said 'accepted' or 'refused: E_990 check: ...'.
        """
        self.module, self.events, self.alter, self.instead = module, events, alter, instead
        self.task = self.view = self.output = self.record = self.diagnostic = self.verify_said = None

    def compute(self, task, view):
        """Record the task and view, call the method's compute() (or the planted one), and return its output,
        altered if a fault is planted. Returns the MethodOutput, for example MethodOutput(barrels={...})."""
        self.events.append('compute')
        self.task, self.view = task, view
        output = (self.instead or self.module.compute)(task, view)
        self.output = self.alter(output) if self.alter else output
        return self.output

    def verify(self, task, view, forecast, diagnostic) -> None:
        """Record the record and diagnostic verify() is given, call the method's verify(), and record whether it
        accepted. Returns None; passes on the method's ValueError unchanged."""
        self.events.append('verify')
        self.record, self.diagnostic = forecast, diagnostic
        try:
            self.module.verify(task, view, forecast, diagnostic)
        except ValueError as refusal:
            self.verify_said = f'refused: {refusal}'
            raise
        self.verify_said = 'accepted'


@contextmanager
def watching_readout(events: list):
    """For the length of a `with` block, record each call of the engine's readout in events (the call itself is
    the real one, unchanged); the engine's own function is put back afterwards, even on an exception."""
    original = forecast_engine.read_out

    def watched(*arguments, **keywords):
        """The engine's real readout, called with exactly what the engine gave and returning exactly what it
        returns (research/readout.read_out: the records of every barrel, or None for "too little history"); the
        call is first recorded as 'readout'. It raises whatever the real readout raises."""
        events.append('readout')
        return original(*arguments, **keywords)

    forecast_engine.read_out = watched
    try:
        yield
    finally:
        forecast_engine.read_out = original


@dataclass
class Observation:
    """What happened at one target: content and detail as compute_target returned them (None on an exception),
    the watched method, the calls in order, and any exception compute_target passed on."""
    content: dict | None
    detail: str | None
    watched: Watched
    events: list
    exception: BaseException | None = None


def observe(tree: Path, subject: Subject, variant: str, game_id: str, target: int, alter=None,
            instead=None) -> Observation:
    """Ask the real engine for one variant's forecast of one target, as a research job does, and record it.

    tree: an invented tree holding the subject and the game's results.  variant: for example 'DEMO_LAST2_V1'.
    target: the draw to forecast.  alter, instead: planted faults (see Watched).
    Returns the Observation, for example Observation(content={'status': 'FORECAST', ...}, detail=None, ...,
        events=['compute', 'readout', 'verify']). An exception compute_target passes on is kept, not raised.
    Refuses (CaseFailed) if the variant is not found, or any of its modules comes from elsewhere, before or after
    the target is computed.
    """
    events, content, detail, fault = [], None, None, None
    with imports_from(tree, subject):
        found = the_variant(tree, subject, variant)
        watched = Watched(load_method(found), events, alter=alter, instead=instead)
        check_origins(tree, subject)
        with watching_readout(events):
            try:
                content, detail = forecast_engine.compute_target(found, watched, results_on_file(tree, game_id),
                                                                 target)
            except Exception as error:          # an unexpected exception is the engine's to pass on: kept here
                fault = error
        check_origins(tree, subject)            # again: what compute() and verify() imported as they ran
    return Observation(content, detail, watched, events, fault)


def barrels_of(game_id: str) -> dict:
    """A game's barrels by their IDs.

    game_id: 'POWERBALL' or 'OZLOTTO'.
    Returns {barrel ID: the profile's barrel (low, high, selected)}, for example {'MAIN': <1 to 35, 7 drawn>,
    'POWERBALL': <1 to 20, 1 drawn>}; Oz Lotto has MAIN only. Refuses (ValueError, from get_profile) another game.
    """
    return {barrel.barrel_id: barrel for barrel in get_profile(game_id).barrels}


def vector(barrel, given: dict, default=0) -> list:
    """Every number's value in number order, as the engine stores scores.

    barrel: a profile's barrel (low, high).  given: {number: value} for the numbers that are not `default`.
    default: the value of every number not in `given`, for example 0 or Fraction(0).
    Returns one value a number from low to high, for example vector(<1 to 5>, {2: 1}) is [0, 1, 0, 0, 0].
    """
    return [given.get(number, default) for number in range(barrel.low, barrel.high + 1)]


def target_of(game_id: str, offset: int) -> int:
    """The draw number `offset` draws after a game's first draw.

    game_id: the game.  offset: 0 for the first draw, for example 3.
    Returns the draw number, for example target_of('POWERBALL', 3) is 1147 and target_of('OZLOTTO', 3) is 1477.
    """
    return get_profile(game_id).first_draw + offset


# ---------------------------------------------------------------------------------------------------------------
# The cases. Each takes (report, subject, known, workdir), raises CaseFailed when anything differs, and notes what
# it observed. GENERIC cases apply to any method; TEMPLATE cases to the template's payload only.
# ---------------------------------------------------------------------------------------------------------------

def case_payload_copies_exactly_and_is_found(report, subject, known, workdir):
    """TEMPLATE. The seven inert files copy byte for byte with only '.txt' dropped; the original payload keeps
    every marked demonstration block (REQUIRED_BLOCKS) and the marked titles and descriptions; and the engine
    finds both variants, with their declared files and helpers in their fingerprints, and refuses nothing."""
    tree = make_fixture_tree(workdir, 'copy', subject)
    for source, relative in subject.copies:
        copied = tree / 'src' / 'methods' / relative
        expect(copied.read_bytes() == source.read_bytes(), f'{relative} is a byte-for-byte copy of {source.name}')
    expect(len(subject.copies) == 7, 'the payload holds seven files', 7, len(subject.copies))
    for source, relative in subject.copies:
        text = source.read_bytes().decode('ascii')
        blocks = (text.count(BLOCK_BEGIN), text.count(BLOCK_END))
        wanted = REQUIRED_BLOCKS.get(relative, 0)
        expect(blocks == (wanted, wanted), f'{relative}: its marked demonstration blocks, begun and ended',
               (wanted, wanted), blocks)
        if relative.endswith('VARIANT.json'):
            declaration = json.loads(text)
            expect(SENTINEL in declaration['title'] and SENTINEL in declaration['description'],
                   f'{relative}: its title and description are marked {SENTINEL}')
    report.note(f'the payload\'s demonstration is marked: {sum(REQUIRED_BLOCKS.values())} blocks begun and ended, '
                f'both declarations\' title and description')
    for variant in subject.variants:
        found = the_variant(tree, subject, variant)
        listed = [path for path, _ in found.fingerprint_lines]
        wanted = sorted([f'{subject.family}/{variant}/VARIANT.json', f'{subject.family}/{variant}/method.py']
                        + list(found.declaration['helpers']))
        expect(listed == wanted, f'{found.identity}: its fingerprint covers its declared files', wanted, listed)
        report.note(f'found {found.identity}; fingerprint {found.fingerprint[:12]}...; files {", ".join(listed)}')


def case_methods_load_from_the_copy(report, subject, known, workdir):
    """GENERIC. Each variant's method.py is imported from the invented tree's copy, with compute() and verify(),
    and so are every module of its family and its declared outside helpers."""
    tree = make_fixture_tree(workdir, 'load', subject)
    for variant in subject.variants:
        with imports_from(tree, subject):
            module = load_method(the_variant(tree, subject, variant))
            expect(callable(getattr(module, 'compute', None)) and callable(getattr(module, 'verify', None)),
                   f'{subject.identity(variant)} has compute() and verify()')
            names = check_origins(tree, subject)
        report.note(f'loaded {subject.identity(variant)} from the invented tree: {Path(module.__file__).name}; '
                    f'modules {", ".join(names)}')


def case_tasks_for_another_variant_method_or_view_are_refused(report, subject, known, workdir):
    """GENERIC. compute() and verify() refuse (ValueError) a task for another variant, another method ID (the
    zero-padding trap: E_020 is method E_20) and another view; and a view that was not built for the task: for
    another target, another game, another variant, or one holding dates. A planted mistake in the code or its
    declaration then fails loudly at the first target."""
    game_id = GAMES[0]
    tree = make_fixture_tree(workdir, 'identity', subject, {name: known.rows[name] for name in GAMES})
    variant = subject.variants[0]
    observation = observe(tree, subject, variant, game_id, target_of(game_id, len(known.rows[game_id]) - 1))
    task = observation.watched.task
    expect(task is not None, 'compute() was called')
    wrong = {'variant': dict(variant_id=(subject.variants[1] if len(subject.variants) > 1 else 'NOT_THIS_V1')),
             'method ID': dict(method_id=subject.family),
             'view': dict(observation_view='OPERATOR_DRAWN_ORDER')}
    if subject.family == f'E_{int(subject.family[2:])}':          # no padding to drop, as for E_990
        wrong['method ID'] = dict(method_id=f'E_{int(subject.family[2:]) + 1}')
    rows = results_on_file(tree, game_id)
    with imports_from(tree, subject):
        module = load_method(the_variant(tree, subject, variant))
        for what, change in wrong.items():
            other_task = MethodTask(**dict(task.as_dict(), **change))
            # the view the engine would build for that task, so that only the task's own check can refuse it
            its_view = permitted_view(rows, method_id=other_task.method_id, variant_id=other_task.variant_id,
                                      target=other_task.target_draw_number,
                                      observation_view=other_task.observation_view, include_dates=False)
            try:
                module.compute(other_task, its_view)
            except ValueError as refusal:
                report.note(f'a task with another {what} is refused: {str(refusal)[:100]}')
                continue
            raise CaseFailed(f'{subject.identity(variant)}: compute() accepted a task with another {what}')
        other = subject.variants[1] if len(subject.variants) > 1 else 'NOT_THIS_V1'
        target = task.target_draw_number

        def view_for(game, variant_id, at, dates=False):
            """A view the engine's reader builds for other values than the task's (game, variant, target, dates):
            for example view_for('OZLOTTO', variant, the target) is Oz Lotto's view."""
            at = at if game == game_id else target_of(game, len(known.rows[game]) - 1)
            return permitted_view(results_on_file(tree, game), method_id=task.method_id, variant_id=variant_id,
                                  target=at, observation_view=task.observation_view, include_dates=dates)

        wrong_views = {'another target': view_for(game_id, variant, target - 1),
                       'another game': view_for(GAMES[1], variant, target),
                       'another variant': view_for(game_id, other, target),
                       'dates in it': view_for(game_id, variant, target, dates=True)}
        record = observation.watched.record
        for what, wrong_view in wrong_views.items():
            for name, call in (('compute', lambda: module.compute(task, wrong_view)),
                               ('verify', lambda: module.verify(task, wrong_view, record, None))):
                try:
                    call()
                except ValueError:
                    continue
                raise CaseFailed(f'{subject.identity(variant)}: {name}() accepted a view with {what}')
            report.note(f'a view with {what} is refused by compute() and verify()')


def case_the_engine_calls_compute_readout_verify_with_earlier_draws_only(report, subject, known, workdir):
    """GENERIC. At each known target the engine calls compute(), then the readout, then verify(), once each; the
    task is the variant's own; the view holds exactly the draws before the target, without dates and (Oz Lotto)
    without supplementaries; verify() is given the assembled record and no diagnostic, and accepts it."""
    for game_id in GAMES:
        tree = make_fixture_tree(workdir, f'order_{game_id}', subject, {game_id: known.rows[game_id]})
        for (variant, offset) in sorted(known.scores):
            target = target_of(game_id, offset)
            observation = observe(tree, subject, variant, game_id, target)
            watched = observation.watched
            expect(observation.events == ['compute', 'readout', 'verify'], f'{game_id} {variant} {target}: the '
                   f'order of calls', ['compute', 'readout', 'verify'], observation.events)
            task = watched.task
            expect((task.game_id, task.method_id, task.variant_id, task.target_draw_number,
                    task.observation_view, task.include_dates)
                   == (game_id, f'E_{int(subject.family[2:])}', variant, target, 'UNORDERED_SET', False),
                   f'{game_id} {variant} {target}: the task', None, task.as_dict())
            rows = watched.view.simple_rows()
            wanted = [target_of(game_id, n) for n in range(offset)]
            expect([row['draw'] for row in rows] == wanted, f'{game_id} {variant} {target}: the view holds the '
                   f'draws before the target only', wanted, [row['draw'] for row in rows])
            for row, (main, others) in zip(rows, known.rows[game_id]):
                expect(sorted(row['main']) == sorted(main), f'{game_id} draw {row["draw"]}: main numbers')
                expect('date' not in row and 'supplementary' not in row,
                       f'{game_id} draw {row["draw"]}: no date and no supplementaries in the view', None, row)
                if game_id == 'POWERBALL':
                    expect(row['powerball'] == others[0], f'draw {row["draw"]}: the Powerball')
                else:
                    expect('powerball' not in row, f'{game_id} draw {row["draw"]}: no Powerball')
            expect(watched.diagnostic is None and watched.verify_said == 'accepted',
                   f'{game_id} {variant} {target}: verify() given no diagnostic, and accepting', 'accepted',
                   watched.verify_said)
            report.note(f'{game_id} {subject.identity(variant)} target {target}: {" -> ".join(observation.events)}; '
                        f'view draws {wanted[0]}..{wanted[-1]}; verify {watched.verify_said}')


def case_the_known_answers_come_out(report, subject, known, workdir):
    """GENERIC. At each known target, in both games: a FORECAST whose every score is the hand-worked one, of the
    variant's type; where the variant returns probabilities, each the hand-worked chance, each between 0 and 1,
    summing exactly to the barrel's drawn count, with its provenance; and no probability in the stored content."""
    for game_id in GAMES:
        tree = make_fixture_tree(workdir, f'answers_{game_id}', subject, {game_id: known.rows[game_id]})
        barrels = barrels_of(game_id)
        for (variant, offset), by_barrel in sorted(known.scores.items()):
            target = target_of(game_id, offset)
            observation = observe(tree, subject, variant, game_id, target)
            content = observation.content
            expect(content is not None and content['status'] == 'FORECAST', f'{game_id} {variant} {target}: a '
                   f'FORECAST', 'FORECAST', content and (content['status'], content.get('reason'), observation.detail))
            expect(sorted(content['barrels']) == sorted(barrels), f'{game_id} {variant} {target}: the barrels',
                   sorted(barrels), sorted(content['barrels']))
            record = observation.watched.record
            for barrel_id, barrel in barrels.items():
                scores = content['barrels'][barrel_id]['scores']
                wanted = vector(barrel, by_barrel.get(barrel_id, {}))
                expect(scores == wanted, f'{game_id} {variant} {target} {barrel_id}: the scores', wanted, scores)
                kind = known.score_types[variant]
                expect(all(type(s) is kind for s in scores), f'{game_id} {variant} {barrel_id}: every score is '
                       f'a {kind.__name__}')
                expect('probability' not in content['barrels'][barrel_id], f'{game_id} {variant} {barrel_id}: no '
                       f'probability is stored')
                probability = record['barrels'][barrel_id]['probability']
                chances = known.probabilities.get((variant, offset), {}).get(barrel_id)
                if (variant, offset) not in known.probabilities:
                    expect(probability == {'kind': 'NONE'}, f'{game_id} {variant} {barrel_id}: no probability',
                           {'kind': 'NONE'}, probability)
                    continue
                exact = vector(barrel, chances or {}, Fraction(0))
                expect(all(0 <= p <= 1 for p in exact) and sum(exact) == barrel.selected,
                       f'{variant} {barrel_id}: the hand-worked chances lie in [0, 1] and sum to {barrel.selected}')
                wanted_probability = {'kind': 'RETURNED', 'vector': [float(p) for p in exact],
                                      'provenance': known.provenance[variant]}
                expect(probability == wanted_probability, f'{game_id} {variant} {target} {barrel_id}: the '
                       f'probability vector given to verify()', wanted_probability, probability)
            report.note(f'{game_id} {subject.identity(variant)} target {target}: every score as worked by hand'
                        + ('; probabilities as worked by hand' if (variant, offset) in known.probabilities else ''))


def case_one_ranking_gives_top_and_worst_and_repeats_exactly(report, subject, known, workdir):
    """GENERIC. Each ranking is every number once, best score first; TOP is its first k numbers and WORST its
    last k reversed, two disjoint sets of the barrel's size; the same target asked again gives the same content."""
    for game_id in GAMES:
        tree = make_fixture_tree(workdir, f'ranking_{game_id}', subject, {game_id: known.rows[game_id]})
        for (variant, offset) in sorted(known.scores):
            target = target_of(game_id, offset)
            first = observe(tree, subject, variant, game_id, target).content
            again = observe(tree, subject, variant, game_id, target).content
            expect(first == again, f'{game_id} {variant} {target}: the same content when asked again')
            for barrel_id, barrel in barrels_of(game_id).items():
                record = first['barrels'][barrel_id]
                ranking, scores, k = record['ranking'], record['scores'], barrel.selected
                expect(sorted(ranking) == list(range(barrel.low, barrel.high + 1)), f'{barrel_id}: every number '
                       f'ranked once')
                ranked = [scores[number - barrel.low] for number in ranking]
                expect(ranked == sorted(ranked, reverse=True), f'{barrel_id}: the ranking is by score, best first')
                expect(record['top'] == ranking[:k] and record['worst'] == list(reversed(ranking))[:k],
                       f'{barrel_id}: TOP and WORST are the two ends of the one ranking')
                expect(len(record['top']) == k and not set(record['top']) & set(record['worst']),
                       f'{barrel_id}: TOP and WORST hold {k} numbers each and share none')
            report.note(f'{game_id} {subject.identity(variant)} target {target}: one ranking, TOP and WORST its '
                        f'ends, the same when asked again')


def case_too_little_history_is_typed(report, subject, known, workdir):
    """GENERIC (where the method's specification has it). At each target with too few earlier draws the engine
    records NO_FORECAST, INSUFFICIENT_HISTORY, after verify() has accepted the empty record; and verify() refuses a
    record that claims a forecast there."""
    for game_id in GAMES:
        tree = make_fixture_tree(workdir, f'short_{game_id}', subject, {game_id: known.rows[game_id]})
        for variant, offsets in sorted(known.short_history.items()):
            for offset in offsets:
                target = target_of(game_id, offset)
                observation = observe(tree, subject, variant, game_id, target)
                content, watched = observation.content, observation.watched
                expect(content is not None and (content['status'], content.get('reason'))
                       == ('NO_FORECAST', 'INSUFFICIENT_HISTORY'), f'{game_id} {variant} {target}: too little '
                       f'history', ('NO_FORECAST', 'INSUFFICIENT_HISTORY'), content and (content['status'],
                                                                                      content.get('reason')))
                expect(watched.record == {'record_status': 'INSUFFICIENT_HISTORY', 'barrels': {}}
                       and watched.verify_said == 'accepted', f'{game_id} {variant} {target}: verify() accepted '
                       f'the empty record', 'accepted', watched.verify_said)
                with imports_from(tree, subject):
                    module = load_method(the_variant(tree, subject, variant))
                    try:
                        module.verify(watched.task, watched.view, {'record_status': 'PREDICTION_AVAILABLE',
                                                                   'barrels': {}}, None)
                    except ValueError:
                        pass
                    else:
                        raise CaseFailed(f'{game_id} {variant} {target}: verify() accepted a forecast record with '
                                         f'too few earlier draws')
                report.note(f'{game_id} {subject.identity(variant)} target {target}: NO_FORECAST, '
                            f'INSUFFICIENT_HISTORY; a record claiming a forecast is refused')


def case_later_draws_change_nothing_and_an_earlier_one_does(report, subject, known, workdir):
    """GENERIC. Draws at and after a target replaced: the forecast for it is the same, byte for byte (the same view
    digest, scores, ranking, TOP and WORST). One earlier draw changed: the view digest changes, and the scores
    change exactly as worked by hand. An Oz Lotto supplementary changed: nothing a method sees changes."""
    offset = known.later_target
    for game_id in GAMES:
        rows = known.rows[game_id]
        changed_later = tuple(known.later_rows[game_id].get(n, row) if n >= offset else row
                              for n, row in enumerate(rows))
        at, earlier = known.earlier_change
        changed_earlier = tuple(earlier[game_id] if n == at else row for n, row in enumerate(rows))
        trees = {name: make_fixture_tree(workdir, f'{name}_{game_id}', subject, {game_id: given})
                 for name, given in (('base', rows), ('later', changed_later), ('earlier', changed_earlier))}
        for variant in subject.variants:
            target = target_of(game_id, offset)
            base, later, before = (observe(trees[name], subject, variant, game_id, target).content
                                   for name in ('base', 'later', 'earlier'))
            for name, content in (('as given', base), ('later draws changed', later), ('an earlier draw changed',
                                                                                        before)):
                expect(content is not None and content['status'] == 'FORECAST', f'{game_id} {variant} {target}, '
                       f'{name}: a FORECAST', 'FORECAST', content and (content['status'], content.get('reason')))
            expect(base == later, f'{game_id} {variant} {target}: draws at and after it changed, the same forecast')
            expect(before['permitted_view_digest'] != base['permitted_view_digest'],
                   f'{game_id} {variant} {target}: an earlier draw changed, the view digest changes')
            for barrel_id, answers in known.earlier_answers.get((variant, offset), {}).items():
                if barrel_id not in before['barrels']:
                    continue
                barrel = barrels_of(game_id)[barrel_id]
                for number, score in answers.items():
                    found = before['barrels'][barrel_id]['scores'][number - barrel.low]
                    expect(found == score, f'{game_id} {variant} {target} {barrel_id} number {number}: the score '
                           f'after the earlier change', score, found)
            report.note(f'{game_id} {subject.identity(variant)} target {target}: later draws changed, the same '
                        f'forecast; draw {target_of(game_id, at)} changed, the scores change as worked by hand')
    if known.supplementary_change is not None:
        at, others = known.supplementary_change
        rows = known.rows['OZLOTTO']
        changed = tuple((row[0], tuple(others)) if n == at else row for n, row in enumerate(rows))
        base_tree = make_fixture_tree(workdir, 'supp_base', subject, {'OZLOTTO': rows})
        changed_tree = make_fixture_tree(workdir, 'supp_changed', subject, {'OZLOTTO': changed})
        for variant in subject.variants:
            target = target_of('OZLOTTO', offset)
            expect(observe(base_tree, subject, variant, 'OZLOTTO', target).content
                   == observe(changed_tree, subject, variant, 'OZLOTTO', target).content,
                   f'OZLOTTO {variant} {target}: a supplementary changed, the same forecast')
        report.note('OZLOTTO: supplementary numbers changed, every forecast the same (a method never sees them)')


def changed_score(score):
    """Another finite score of the same type that certainly differs, for a planted fault.

    score: an int or a finite float.
    Returns score + 1 for an int (3 becomes 4); for a float, score + 1.0 when that differs and is finite (2.0
    becomes 3.0), else -score (1e17 + 1.0 equals 1e17, so 1e17 becomes -1e17; -score differs from every finite
    score but 0.0, for which + 1.0 already differs).
    Refuses (CaseFailed) if no such value was found (it never happens for a finite score).
    """
    if type(score) is int:
        changed = score + 1
    else:
        changed = score + 1.0
        if changed == score or not math.isfinite(changed):
            changed = -score
    expect(changed != score and type(changed) is type(score) and math.isfinite(changed),
           'the planted score differs from the original, with the same type', score, changed)
    return changed


def alter_one_score(output):
    """compute()'s output with the first score of its first barrel changed to another finite value of the same
    type, so that the readout accepts it and only verify() can refuse it (entry 520's reading).
    Returns the new MethodOutput, for example one whose MAIN score of number 1 is 3 where it was 2."""
    barrel_id = sorted(output.barrels)[0]
    barrel = output.barrels[barrel_id]
    scores = dict(barrel.ranking.scores)
    first = min(scores)
    scores[first] = changed_score(scores[first])
    return replace(output, barrels=dict(output.barrels, **{barrel_id: replace(barrel,
                                                                              ranking=ScoredRanking(scores))}))


def alter_one_chance(output):
    """compute()'s output with the first entry of the first barrel's probability vector changed to another finite
    float (0.5, or 0.25 if it was 0.5). Returns the new MethodOutput."""
    barrel_id = sorted(output.barrels)[0]
    barrel = output.barrels[barrel_id]
    entries = list(barrel.probability.vector)
    entries[0] = 0.25 if entries[0] == 0.5 else 0.5
    return replace(output, barrels=dict(output.barrels, **{barrel_id: replace(
        barrel, probability=ProbabilityVector(entries, barrel.probability.provenance))}))


def alter_provenance(output):
    """compute()'s output with the first barrel's probability provenance replaced by other words. Returns the new
    MethodOutput."""
    barrel_id = sorted(output.barrels)[0]
    barrel = output.barrels[barrel_id]
    return replace(output, barrels=dict(output.barrels, **{barrel_id: replace(
        barrel, probability=ProbabilityVector(list(barrel.probability.vector), 'altered words'))}))


def case_verify_refuses_an_altered_result(report, subject, known, workdir):
    """GENERIC. With one returned score changed (and, for a variant returning probabilities, one chance, and the
    provenance), each a value the readout accepts, the real engine records NO_FORECAST, METHOD_FAILED because
    verify() refused it: verify() is a real second check, not a formality."""
    for game_id in GAMES:
        tree = make_fixture_tree(workdir, f'altered_{game_id}', subject, {game_id: known.rows[game_id]})
        for (variant, offset) in sorted(known.scores):
            faults = [('one score', alter_one_score)]
            if (variant, offset) in known.probabilities:
                faults += [('one chance', alter_one_chance), ('the provenance', alter_provenance)]
            target = target_of(game_id, offset)
            for what, alter in faults:
                observation = observe(tree, subject, variant, game_id, target, alter=alter)
                content = observation.content
                expect(content is not None and (content['status'], content.get('reason'))
                       == ('NO_FORECAST', 'METHOD_FAILED') and observation.detail.startswith('verify() refused'),
                       f'{game_id} {variant} {target}: {what} altered, verify() refuses',
                       'NO_FORECAST, METHOD_FAILED, verify() refused', content and (content['status'],
                                                                                   observation.detail))
                report.note(f'{game_id} {subject.identity(variant)} target {target}: {what} altered: '
                            f'{content["status"]}, {content["reason"]}: {observation.detail[:90]}')


def case_the_engines_own_answers_shown_once(report, subject, known, workdir):
    """TEMPLATE (a demonstration, not a re-test: the engine's own tests prove these). Shows what the real engine
    does when compute() declares a failure of its mathematics, returns an output the readout refuses, or raises
    an unexpected exception: the first two are recorded as NO_FORECAST, METHOD_FAILED; the third is passed on and
    no line is written (the research job then passes that method over and goes on with the others)."""
    game_id, variant = GAMES[0], subject.variants[0]
    tree = make_fixture_tree(workdir, 'engine', subject, {game_id: known.rows[game_id]})
    target = target_of(game_id, min(offset for v, offset in known.scores if v == variant))

    def declared_failure(task, view):
        """A planted failure of the method's own mathematics."""
        raise MethodFailed('a planted failure: no fit can be made at this target')

    def unexpected_fault(task, view):
        """A planted fault that is not the method's declared failure."""
        raise RuntimeError('a planted fault in the code')

    def drop_main(output):
        """A planted output with its MAIN barrel missing, which the readout refuses."""
        return replace(output, barrels={b: o for b, o in output.barrels.items() if b != 'MAIN'})

    for what, keywords, wanted in (('a declared failure (MethodFailed)', {'instead': declared_failure},
                                    'compute() declared a failure'),
                                   ('an output the readout refuses', {'alter': drop_main},
                                    'the readout refused the output')):
        observation = observe(tree, subject, variant, game_id, target, **keywords)
        content = observation.content
        expect(content is not None and content.get('reason') == 'METHOD_FAILED'
               and observation.detail.startswith(wanted), f'{what}: NO_FORECAST, METHOD_FAILED',
               wanted, content and observation.detail)
        report.note(f'shown once: {what}: {content["status"]}, {content["reason"]}: {observation.detail[:80]}')
    observation = observe(tree, subject, variant, game_id, target, instead=unexpected_fault)
    expect(isinstance(observation.exception, RuntimeError) and observation.content is None,
           'an unexpected exception is passed on, and no content is made', 'RuntimeError',
           observation.exception and type(observation.exception).__name__)
    report.note(f'shown once: an unexpected exception: passed on by the engine ({observation.exception}); no line '
                f'is written; the job passes the method over and goes on (the engine\'s own tests prove that)')


def case_a_whole_job_forecasts_and_scores_as_expected(report, subject, known, workdir):
    """GENERIC. A whole research job (the updater replaced by a stand-in that refuses, no backup) on the invented
    draws of both games: it ends cleanly; each variant forecasts every draw from its first target to the next
    draw, and scores every one whose result is on file; each score's matches are those of its stored ticket with
    the invented draw, worked out here; the reports are made."""
    tree = make_fixture_tree(workdir, 'job', subject, {game_id: known.rows[game_id] for game_id in GAMES})
    with imports_from(tree, subject):
        code, said = fx.run_job(tree, games=GAMES)
        check_origins(tree, subject)
    trouble = [line for line in said if 'WARNING' in line or 'failed' in line or 'STOPPED' in line]
    expect(code == 0 and not trouble and 'The job finished.' in said, 'the job ends cleanly',
           'exit 0, no warning', (code, trouble[:3]))
    for game_id in GAMES:
        rows, first_draw = known.rows[game_id], get_profile(game_id).first_draw
        last = first_draw + len(rows) - 1
        for variant in subject.variants:
            declaration = the_variant(tree, subject, variant).declaration
            first_target = first_draw + declaration['minimum_earlier_draws'][game_id]
            forecasts = fx.list_lines(tree, subject.family, variant, 'forecasts', game_id)
            scores = fx.list_lines(tree, subject.family, variant, 'scores', game_id)
            expect([line['content']['target'] for line in forecasts] == list(range(first_target, last + 2)),
                   f'{game_id} {variant}: forecasts from its first target to the next draw',
                   list(range(first_target, last + 2)), [line['content']['target'] for line in forecasts])
            expect([line['content']['target'] for line in scores] == list(range(first_target, last + 1)),
                   f'{game_id} {variant}: scores for every target on file, none for the next draw')
            by_target = {line['content']['target']: line['content'] for line in forecasts}
            for line in scores:
                score = line['content']
                main, others = rows[score['target'] - first_draw]
                ticket = by_target[score['target']]['barrels']
                for which in ('top', 'worst'):
                    wanted = len(set(ticket['MAIN'][which]) & set(main))
                    expect(score['matches']['MAIN'][which] == wanted, f'{game_id} {variant} {score["target"]} '
                           f'{which}: main matches', wanted, score['matches']['MAIN'][which])
                    if game_id == 'POWERBALL':
                        wanted = int(ticket['POWERBALL'][which][0] == others[0])
                        expect(score['matches']['POWERBALL'][which] == wanted, f'{variant} {score["target"]} '
                               f'{which}: Powerball match', wanted, score['matches']['POWERBALL'][which])
            report.note(f'{game_id} {subject.identity(variant)}: forecasts {first_target}..{last + 1}, scores '
                        f'{first_target}..{last}; every match as worked out here')
        reports = [p for p in (tree / 'results' / 'research' / game_id / 'reports').rglob('*') if p.is_file()]
        expect(len(reports) > 0, f'{game_id}: the reports are made')
        report.note(f'{game_id}: {len(reports)} report files made')


def case_the_template_is_outside_the_living_system(report, subject, known, workdir):
    """TEMPLATE. Read only, on DEV's own source: the engine's fingerprint covers no file of method_template; the
    engine finds no E_990 variant and refuses no folder naming it; an install would carry nothing of it."""
    infrastructure = code_identity.infrastructure_files(DEV_ROOT)
    expect(not [p for p in infrastructure if 'method_template' in p], 'the engine\'s fingerprint covers nothing of '
           'method_template')
    variants, refused = find_variants(LIVING_METHODS)
    expect(not [v for v in variants if v.family == DEMO_FAMILY] and not [i for i, _ in refused if DEMO_FAMILY in i],
           f'DEV\'s methods hold no {DEMO_FAMILY} variant and no refused folder of it')
    installed = tree_parts.infrastructure_paths(DEV_ROOT)
    expect(not [p for p in installed if 'method_template' in p], 'an install carries nothing of method_template')
    report.note(f'DEV: {len(infrastructure)} engine files, {len(variants)} methods, {len(installed)} files an '
                f'install carries: none of them method_template\'s')


def demonstration_marks(folder: Path) -> list:
    """Every mark of the demonstration left in the files under a folder: a line holding TEMPLATE_DEMO_ONLY,
    E_990, DEMO_LAST2_V1 or DEMO_LAST3_V1, a path (folder or file name) holding one of them, or a file named like
    an inert payload file (.py.txt, .json.txt).
    Python's caches are passed over (they are made from the source, which is scanned).

    folder: for example DEV's src.
    Returns one line for each mark, path from the folder, line number and the name found, for example
        ['methods/E_020/core_v1.py:41: TEMPLATE_DEMO_ONLY', 'methods/E_020/core_v1.py.txt: named like the
        payload']; [] when there is none.
    """
    marks = []
    for path in sorted(folder.rglob('*')):
        if not path.is_file() or CACHE_FOLDER in path.parts or path.name.endswith(CACHE_ENDINGS):
            continue
        marks += marks_in_file(path, path.relative_to(folder).as_posix())
    return marks


def case_no_demonstration_mark_in_living_source(report, subject, known, workdir):
    """TEMPLATE. No file under DEV's src holds a mark of the demonstration; and the scan does find each kind of
    mark when planted: the payload copied in, a copy with its TEMPLATE_DEMO_ONLY lines removed (its demonstration
    names remain), and a file still named like the payload."""
    living = demonstration_marks(DEV_ROOT / 'src')
    expect(living == [], 'no mark of the demonstration under DEV\'s src', [], living[:5])
    planted = workdir / 'planted' / 'src'
    for source, relative in subject.copies:
        destination = planted / 'methods' / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, destination)
    expect(any(SENTINEL in mark for mark in demonstration_marks(planted)), 'the payload copied in is found')
    core = planted / 'methods' / subject.family / 'core_v1.py'
    core.write_bytes(b''.join(line for line in core.read_bytes().splitlines(keepends=True) if SENTINEL.encode()
                              not in line))
    left = [mark for mark in demonstration_marks(planted) if mark.startswith(f'methods/{subject.family}/core_v1.py')]
    expect(any(mark.endswith(f': {subject.family}') for mark in left)
           and not [mark for mark in left if SENTINEL in mark], 'a copy with its TEMPLATE_DEMO_ONLY lines removed '
           'is still found by its family name', f'{subject.family} marks', left[:3])
    shutil.copyfile(core, core.with_name('core_v1.py.txt'))
    expect(any(mark.endswith('named like the payload') for mark in demonstration_marks(planted)),
           'a file named like the payload is found')
    report.note(f'DEV src: no mark; planted: {len(demonstration_marks(planted))} marks found, of each kind')


# The template's proof: every case, in the order they are shown.
TEMPLATE_CASES = (
    case_payload_copies_exactly_and_is_found,
    case_methods_load_from_the_copy,
    case_tasks_for_another_variant_method_or_view_are_refused,
    case_the_engine_calls_compute_readout_verify_with_earlier_draws_only,
    case_the_known_answers_come_out,
    case_one_ranking_gives_top_and_worst_and_repeats_exactly,
    case_too_little_history_is_typed,
    case_later_draws_change_nothing_and_an_earlier_one_does,
    case_verify_refuses_an_altered_result,
    case_the_engines_own_answers_shown_once,
    case_a_whole_job_forecasts_and_scores_as_expected,
    case_the_template_is_outside_the_living_system,
    case_no_demonstration_mark_in_living_source,
)


def title_of(case) -> str:
    """A case's name in words, as the diagnostic prints it.

    case: a case function.
    Returns its name without 'case_' and with spaces, for example 'the known answers come out' for
    case_the_known_answers_come_out.
    """
    name = case.__name__
    return (name[len('case_'):] if name.startswith('case_') else name).replace('_', ' ')


def run_cases(cases, subject, known, workdir: Path, report: Report) -> list:
    """Run cases one after another, each in its own sub-folder of workdir, noting PASS or FAIL for each.

    Returns [(case title, None or the failure's message)], for example [('the known answers come out', None)].
    A case that raises anything else is a FAIL too, with the exception's type and message.
    """
    outcomes = []
    for number, case in enumerate(cases, start=1):
        folder = workdir / f'case_{number:02d}'
        folder.mkdir()
        try:
            case(report, subject, known, folder)
        except Exception as failure:            # every failure of a case is reported, none hidden
            message = f'{type(failure).__name__}: {failure}'
            report.note(f'FAIL {number:2d} {title_of(case)}: {message}')
            outcomes.append((title_of(case), message))
            continue
        report.note(f'PASS {number:2d} {title_of(case)}')
        outcomes.append((title_of(case), None))
    return outcomes


# ---------------------------------------------------------------------------------------------------------------
# The INTERFACE CHECK of one living variant (design 4.4, with entry 520's first reading).
# ---------------------------------------------------------------------------------------------------------------

def check_named_variant(report, identity: str, workdir: Path, methods_root: Path = LIVING_METHODS) -> str:
    """Check how one variant of DEV's src/methods works with the engine, on invented draws: an INTERFACE CHECK,
    never a proof of its science.

    identity: for example 'E_009/EXP_DECAY_5_6_V1'.  workdir: a temporary folder.  methods_root: where it lies.
    For each game it declares: no mark of the demonstration in its files; found and loaded from a copy; enough
    invented draws for its declared minimum; at its first target a FORECAST that verify() accepted; the same when
    asked again; the same when the target and later draws change; a NO_FORECAST, METHOD_FAILED when one score is
    altered (verify() refuses). One draw short of the minimum, where that target is legal (after the first draw),
    what the method answers is reported, not judged: whether it should answer "too little history" there is its
    specification's matter, checked by its own tests.
    Returns 'INTERFACE CHECK PASS (not a proof of the science)'.
    Refuses (CaseFailed) at the first thing that is not so, including 'positive path NOT PROVED' when no forecast
    is made at the first target.
    """
    matched = IDENTITY_PATTERN.match(identity)
    expect(matched is not None, 'the variant is named as <family>/<variant>, for example E_009/EXP_DECAY_5_6_V1',
           'E_nnn/NAME', identity)
    family, variant = matched.groups()
    subject = living_subject(family, (variant,), methods_root)
    marks = [mark for source, relative in subject.copies for mark in marks_in_file(source, relative)]
    expect(not marks, f'{identity}: no mark of the demonstration in its files', [], marks[:5])
    report.note(f'{identity}: {len(subject.copies)} declared files, no mark of the demonstration; outside helpers '
                f'{", ".join(subject.helper_modules) or "none"}')
    declaration = read_variant(methods_root, family, variant).declaration
    expect(declaration['observation_view'] == CHECKED_VIEW, f'{identity}: NOT CHECKED: its view '
           f'{declaration["observation_view"]} is outside the interface this check covers ({CHECKED_VIEW}); it '
           f'needs checks of its own', CHECKED_VIEW, declaration['observation_view'])
    report.note(f'{identity}: scope: the current common interface (scores for every number, an optional '
                f'probability vector, the {CHECKED_VIEW} view, deterministic) in {", ".join(declaration["games"])}; '
                f'its science and any other capability are not checked here')
    for game_id in declaration['games']:
        profile = get_profile(game_id)
        minimum = declaration['minimum_earlier_draws'][game_id]
        target = profile.first_draw + minimum
        tree = make_fixture_tree(workdir, f'named_{game_id}', subject)
        fx.write_results(tree, game_id, target + 2)
        observation = observe(tree, subject, variant, game_id, target)
        content = observation.content
        expect(content is not None and content['status'] == 'FORECAST', f'{game_id} {identity} {target}: positive '
               f'path NOT PROVED: no forecast was made at its first target', 'FORECAST',
               content and (content['status'], content.get('reason'), observation.detail)
               if observation.exception is None else repr(observation.exception))
        expect(observation.events == ['compute', 'readout', 'verify'] and observation.watched.verify_said
               == 'accepted', f'{game_id} {identity} {target}: compute, readout, verify; verify accepted')
        kinds = {b: observation.watched.record['barrels'][b]['probability']['kind'] for b in content['barrels']}
        report.note(f'{game_id} {identity} target {target} (minimum {minimum}): FORECAST; '
                    f'{" -> ".join(observation.events)}; probability {kinds}')
        expect(observe(tree, subject, variant, game_id, target).content == content,
               f'{game_id} {identity} {target}: the same content when asked again')
        later = make_fixture_tree(workdir, f'named_later_{game_id}', subject)
        fx.write_results(later, game_id, target + 2, reseed_from=target)
        expect(observe(later, subject, variant, game_id, target).content == content,
               f'{game_id} {identity} {target}: the target and later draws changed, the same forecast')
        altered = observe(tree, subject, variant, game_id, target, alter=alter_one_score)
        expect(altered.content is not None and altered.content.get('reason') == 'METHOD_FAILED'
               and altered.detail.startswith('verify() refused'), f'{game_id} {identity} {target}: one score '
               f'altered, verify() refuses', 'verify() refused', altered.content and altered.detail)
        report.note(f'{game_id} {identity}: the same when asked again and when later draws change; one score '
                    f'altered: verify() refused')
        if target - 1 > profile.first_draw:
            short = observe(tree, subject, variant, game_id, target - 1)
            said = (f'{short.content["status"]} {short.content.get("reason", "")}'.strip()
                    if short.content is not None else f'an exception: {short.exception!r}')
            report.note(f'{game_id} {identity} target {target - 1}, one draw short of its minimum: {said} '
                        f'(reported, not judged: its specification decides)')
        else:
            report.note(f'{game_id} {identity}: one draw short of its minimum is not a legal target (the first '
                        f'draw has no earlier draw): not applicable')
    return 'INTERFACE CHECK PASS (not a proof of the science)'


def marks_in_file(source: Path, relative: str) -> list:
    """The marks of the demonstration in one file (see demonstration_marks), named by the path given.

    source: the file.  relative: how to name it, for example 'E_020/core_v1.py'.
    Returns, for example, ['E_020/core_v1.py:41: E_990'], or [] for a clean file.
    """
    marks = [f'{relative}: named like the payload'] if source.name.endswith(INERT_NAME_ENDINGS) else []
    marks += [f'{relative}: its path holds {name}' for name in DEMO_NAMES
              if any(name in part for part in relative.split('/'))]
    text = source.read_bytes().decode('ascii', errors='replace')
    for number, line in enumerate(text.splitlines(), start=1):
        marks += [f'{relative}:{number}: {name}' for name in DEMO_NAMES if name in line]
    return marks
