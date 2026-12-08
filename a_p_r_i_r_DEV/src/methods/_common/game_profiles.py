"""The two games' fixed definitions, read once from the master file beside this module.

What this file is for
    One file, GAME_DEFINITIONS.json in this folder, holds the fixed definitions of Powerball and Oz Lotto as
    they have been since their present rules began: each game's profile (its first draw and that draw's date,
    its barrels, how many supplementary numbers, the profile's version and era names, and the fields carried
    from the first system) and the two names the one official results source uses for the game. This module is
    that file's only reader. It reads the file once, when the module is loaded, checks it strictly, and builds
    the unchangeable objects every other program uses. There is no default and no built-in copy to fall back
    on: a missing or faulty file is refused (DefinitionsRefused) with the file's path, the place in it and the
    reason. The file is infrastructure, not a setting: it is the same in every tree, is never edited in a tree,
    and any change to it is a change of the engine.

    The values are in the file alone. What is written here, in code, is the shape of the two games that the
    project's programs are written for (which barrels, in which order, how many numbers are drawn from each, how
    many supplementary numbers): the results files have seven main columns and each game's own secondary
    columns, and the updater's and the engine's checks of a draw are written for exactly that. A file of any
    other shape is refused. A game of another shape would be a new era: the owner's decision and a change of
    code, never an edit of the file.

    The fields holdout_first, holdout_last, nominal_draw_time, timezone and closing_time_utc are carried from
    the first system exactly as they were, for the records and compatibility functions that still name them.
    Nothing here restricts a forecast by them.

Which part of the specification it carries out
    doc/Predictive_Randomness_Updater_Fill_And_Game_Definitions_Specification_v0_3.md (RAT-157) sections 3.1
    and 3.2; the profiles themselves are those of doc/Predictive_Randomness_System_Specification_v0_6.md.

Which of the project's own modules it uses
    none: the standard library only.

What uses it
    The engine (research/reader.py, scoring.py, forecast_engine.py and others), the reporting part, every
    method (through get_profile), and the results updater (get_profile and get_source_names). The program
    behind the launchers (src/research_command.py) loads it before a research job, the reports or the updater
    starts, so that a faulty file is refused in one plain line.
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass
from datetime import date, timedelta
from pathlib import Path
from types import MappingProxyType

# The master file: its name, and where it lies (beside this module, whatever the current folder is).
DEFINITIONS_NAME = 'GAME_DEFINITIONS.json'
DEFINITIONS_PATH = Path(__file__).resolve().parent / DEFINITIONS_NAME
# The one form of the file this reader knows; the file names it in its key "format".
DEFINITIONS_FORMAT = 'GAME_DEFINITIONS_V1'
# The keys of the file, exactly: of the whole file, of a game, of a barrel, and of a game's names at the source.
TOP_KEYS = ('format', 'games')
GAME_KEYS = ('version', 'era_id', 'first_draw', 'first_date', 'barrels', 'raw_supplementary_count',
             'holdout_first', 'holdout_last', 'nominal_draw_time', 'timezone', 'closing_time_utc', 'lotterywest_gov')
BARREL_KEYS = ('barrel_id', 'low', 'high', 'selected')
SOURCE_KEYS = ('page_name', 'game_filter_code')
# A date in the file: four digits, two, two, with hyphens (and it must be a real date).
DATE_FORM = re.compile(r'\d{4}-\d{2}-\d{2}', re.ASCII)
# A game's page name at the source: lower-case letters, digits and hyphens, beginning with a letter, at most 40
# characters. It becomes one step of an address, so nothing that could name another site or path is allowed.
PAGE_NAME_FORM = re.compile(r'[a-z][a-z0-9-]{0,39}', re.ASCII)
# A game's code at the source: a whole number in this range.
LOWEST_FILTER_CODE, HIGHEST_FILTER_CODE = 1, 99999
# The lowest number of every barrel of both games.
LOWEST_NUMBER = 1

_GAME_ID = re.compile(r"[A-Z][A-Z0-9]*\Z", re.ASCII)


class DefinitionsRefused(Exception):
    """The master file of game definitions is missing or faulty. The message gives the file's path, the place
    in the file and the reason, for example '<path>: games.OZLOTTO.barrels[0].high: must be a whole number'."""

    def __init__(self, path: Path, reason: str):
        """path: the master file.  reason: the place in it and what is wrong."""
        super().__init__(f'{path}: {reason}. The file is part of the installed software and is never edited in '
                         f'a tree: install the software again (Install.bat from DEV), or in DEV restore the file '
                         f'from Git.')
        self.path, self.reason = path, reason


@dataclass(frozen=True)
class Barrel:
    """One barrel of a game: its name, its lowest and highest number, and how many numbers are drawn from it;
    for example Barrel('MAIN', 1, 35, 7)."""
    barrel_id: str
    low: int
    high: int
    selected: int

    def __post_init__(self) -> None:
        """Refuse (ValueError) a name that is not upper-case ASCII, or numbers that are not a sensible range."""
        if not self.barrel_id or not self.barrel_id.isascii() or not self.barrel_id.isupper():
            raise ValueError("invalid barrel ID")
        if not (type(self.low) is type(self.high) is type(self.selected) is int and
                1 <= self.low <= self.high and 1 <= self.selected <= self.high - self.low + 1):
            raise ValueError("invalid barrel")


@dataclass(frozen=True)
class GameProfile:
    """One game as it has been since its present rules began; for example the profile of Powerball has
    first_draw 1144, first_date 2018-04-19 and the barrels MAIN (1 to 35, 7 drawn) and POWERBALL (1 to 20, 1
    drawn). version and era_id are written into every forecast's record."""
    game_id: str
    version: str
    era_id: str
    first_draw: int
    first_date: date
    barrels: tuple[Barrel, ...]
    raw_supplementary_count: int
    holdout_first: int | None  # Historical DEV boundary, not an ongoing FINAL ceiling.
    holdout_last: int | None
    nominal_draw_time: str | None  # OPEN until official evidence reviewed.
    timezone: str | None
    closing_time_utc: str | None  # OPEN; never fabricate a deadline.

    def __post_init__(self) -> None:
        """Refuse (ValueError) a profile whose own fields contradict each other."""
        if not _GAME_ID.fullmatch(self.game_id) or not self.version or not self.era_id:
            raise ValueError("invalid profile identity")
        if type(self.first_draw) is not int or self.first_draw < 1:
            raise ValueError("invalid era draw")
        if not self.barrels or len({b.barrel_id for b in self.barrels}) != len(self.barrels):
            raise ValueError("duplicate or empty barrels")
        if type(self.raw_supplementary_count) is not int or self.raw_supplementary_count < 0:
            raise ValueError("invalid supplementary count")
        if (self.holdout_first is None) != (self.holdout_last is None):
            raise ValueError("incomplete holdout")
        if self.holdout_first is not None and not (self.first_draw <= self.holdout_first <= self.holdout_last):
            raise ValueError("invalid holdout bounds")

    def draw_key(self, draw_number: int) -> str:
        """The key of a draw of this game, for example 'POWERBALL_1600'. Refuses a draw before the first."""
        if type(draw_number) is not int or draw_number < self.first_draw:
            raise ValueError("draw outside current era")
        return f"{self.game_id}_{draw_number}"

    def derived_date(self, draw_number: int) -> date:
        """The date of a draw by the weekly rule (one draw a week from the first), for example 2018-04-26 for
        Powerball's draw 1145. Refuses a draw before the first."""
        if type(draw_number) is not int or draw_number < self.first_draw:
            raise ValueError("draw outside current era")
        return self.first_date + timedelta(days=7 * (draw_number - self.first_draw))

    def historical_development_target_allowed(self, draw_number: int) -> bool:
        """ONLY retrospective development, never an ongoing FINAL ceiling."""
        if type(draw_number) is not int or draw_number <= self.first_draw:
            return False
        return self.holdout_first is not None and draw_number < self.holdout_first


@dataclass(frozen=True)
class SourceNames:
    """The two names the one official results source uses for a game in the address of its results search: the
    page's name and the game's code; for example SourceNames('powerball', 5132). They describe the website, not
    the game: they are in no profile and are written into no forecast, score or record."""
    page_name: str
    game_filter_code: int


@dataclass(frozen=True)
class GameShape:
    """The shape of a game that the project's programs are written for: its barrels in order, each as (name,
    how many numbers are drawn from it), and how many supplementary numbers are drawn after the main ones."""
    barrels: tuple
    supplementary_count: int


# The two games and their shapes. The file must name exactly these games and give each exactly this shape; the
# profiles are built in this order whatever the file's order.
GAME_SHAPES = MappingProxyType({
    'POWERBALL': GameShape((('MAIN', 7), ('POWERBALL', 1)), 0),
    'OZLOTTO': GameShape((('MAIN', 7),), 3),
})


def _strict_object(pairs: list) -> dict:
    """A JSON object's pairs as a dict, refusing (ValueError) a key given twice; for json.loads."""
    found = {}
    for key, value in pairs:
        if key in found:
            raise ValueError(f'the key "{key}" is given twice')
        found[key] = value
    return found


def _no_constant(name: str):
    """Refuse (ValueError) NaN, Infinity and -Infinity, which are not JSON; for json.loads."""
    raise ValueError(f'{name} is not a number of JSON')


def _keyed(value, keys: tuple, place: str) -> dict:
    """A JSON object that must have exactly the given keys. place: where it is in the file, for the message.
    Returns the object. Refuses (ValueError) anything else, naming the keys missing and the keys not known."""
    if type(value) is not dict:
        raise ValueError(f'{place or "the file"}: must be an object with the keys {", ".join(keys)}')
    missing, unknown = [key for key in keys if key not in value], sorted(key for key in value if key not in keys)
    if missing or unknown:
        raise ValueError(f'{place or "the file"}: must have exactly the keys {", ".join(keys)}'
                         + (f'; missing: {", ".join(missing)}' if missing else '')
                         + (f'; not known: {", ".join(unknown)}' if unknown else ''))
    return value


def _whole(value, place: str, least: int, most: int | None = None) -> int:
    """A whole number of at least `least` (and at most `most`, if given). true and false are not numbers here,
    and 7.0 is not a whole number. Returns it; refuses (ValueError) anything else."""
    if type(value) is not int or value < least or (most is not None and value > most):
        limits = f'of at least {least}' if most is None else f'from {least} to {most}'
        raise ValueError(f'{place}: must be a whole number {limits}')
    return value


def _text(value, place: str) -> str:
    """A text that is not empty and holds ASCII characters only. Returns it; refuses (ValueError) anything else."""
    if type(value) is not str or not value or not value.isascii():
        raise ValueError(f'{place}: must be a text that is not empty, in ASCII characters')
    return value


def _profile_of(game_id: str, entry: dict, place: str) -> GameProfile:
    """Build one game's profile from its object in the file, checking every field's type and the game's shape.

    game_id: 'POWERBALL' or 'OZLOTTO'.  entry: the game's object, its keys already checked.  place: for the
    message, for example 'games.POWERBALL'.
    Returns the profile. Refuses (ValueError) a field of the wrong type and a shape other than GAME_SHAPES'.
    """
    shape = GAME_SHAPES[game_id]
    first_date = entry['first_date']
    if type(first_date) is not str or not DATE_FORM.fullmatch(first_date):
        raise ValueError(f'{place}.first_date: must be a date in the form YYYY-MM-DD')
    try:
        first_day = date.fromisoformat(first_date)
    except ValueError:
        raise ValueError(f'{place}.first_date: {first_date} is not a real date') from None
    if type(entry['barrels']) is not list or len(entry['barrels']) != len(shape.barrels):
        raise ValueError(f'{place}.barrels: must be a list of exactly {len(shape.barrels)} barrel(s), '
                         f'{" then ".join(name for name, _ in shape.barrels)}')
    barrels = []
    for position, ((name, selected), given) in enumerate(zip(shape.barrels, entry['barrels'])):
        where = f'{place}.barrels[{position}]'
        _keyed(given, BARREL_KEYS, where)
        if given['barrel_id'] != name:
            raise ValueError(f'{where}.barrel_id: must be {name} (the barrels of {game_id} are '
                             f'{" then ".join(each for each, _ in shape.barrels)}, in that order)')
        low = _whole(given['low'], f'{where}.low', LOWEST_NUMBER, LOWEST_NUMBER)
        high = _whole(given['high'], f'{where}.high', LOWEST_NUMBER)
        _whole(given['selected'], f'{where}.selected', selected, selected)
        if selected > high - low + 1:
            raise ValueError(f'{where}.high: {selected} numbers cannot be drawn from {low} to {high}')
        barrels.append(Barrel(name, low, high, selected))
    supplementary = _whole(entry['raw_supplementary_count'], f'{place}.raw_supplementary_count',
                           shape.supplementary_count, shape.supplementary_count)
    if barrels[0].selected + supplementary > barrels[0].high - barrels[0].low + 1:
        raise ValueError(f'{place}.barrels[0].high: {barrels[0].selected} main and {supplementary} supplementary '
                         f'numbers, all different, cannot be drawn from {barrels[0].low} to {barrels[0].high}')
    holdout = [entry['holdout_first'], entry['holdout_last']]
    if holdout != [None, None]:
        holdout = [_whole(entry[key], f'{place}.{key} (with its pair, a whole number or both null)', 1)
                   for key in ('holdout_first', 'holdout_last')]
    optional = [None if entry[key] is None else _text(entry[key], f'{place}.{key} (a text or null)')
                for key in ('nominal_draw_time', 'timezone', 'closing_time_utc')]
    try:
        return GameProfile(game_id, _text(entry['version'], f'{place}.version'),
                           _text(entry['era_id'], f'{place}.era_id'),
                           _whole(entry['first_draw'], f'{place}.first_draw', 1), first_day, tuple(barrels),
                           supplementary, *holdout, *optional)
    except ValueError as fault:
        if str(fault).startswith(place):
            raise
        raise ValueError(f'{place}: {fault}') from None


def _source_names_of(entry, place: str) -> SourceNames:
    """Build a game's names at the source from their object in the file. place: for the message, for example
    'games.OZLOTTO.lotterywest_gov'. Returns the names; refuses (ValueError) a page name or a code not of the
    allowed form."""
    _keyed(entry, SOURCE_KEYS, place)
    page_name = entry['page_name']
    if type(page_name) is not str or not PAGE_NAME_FORM.fullmatch(page_name):
        raise ValueError(f'{place}.page_name: must be 1 to 40 lower-case letters, digits and hyphens, beginning '
                         f'with a letter')
    return SourceNames(page_name, _whole(entry['game_filter_code'], f'{place}.game_filter_code',
                                         LOWEST_FILTER_CODE, HIGHEST_FILTER_CODE))


def read_definitions(path: Path) -> tuple:
    """Read and check a master file of game definitions.

    path: the file.
    Returns (the profiles by game, the source names by game), both unchangeable and in the order POWERBALL,
    OZLOTTO; for example ({'POWERBALL': GameProfile('POWERBALL', 'POWERBALL_PROFILE_V1', ...), 'OZLOTTO': ...},
    {'POWERBALL': SourceNames('powerball', 5132), 'OZLOTTO': SourceNames('oz-lotto', 5130)}).
    Refuses (DefinitionsRefused, with the path, the place and the reason): a file that is missing or cannot be
    read; bytes that are not ASCII text; text that is not strict JSON (a key twice, NaN or Infinity); keys other
    than exactly those of this module's tables; a field of the wrong type; a game of a shape other than
    GAME_SHAPES'; two games with the same page name or the same code.
    """
    try:
        data = Path(path).read_bytes()
    except OSError as fault:
        raise DefinitionsRefused(path, f'the file cannot be read ({type(fault).__name__}: {fault})') from None
    if not data.isascii() or b'\x00' in data:
        raise DefinitionsRefused(path, 'the file must hold ASCII text only, with no NUL and no signature')
    try:
        whole = json.loads(data.decode('ascii'), object_pairs_hook=_strict_object, parse_constant=_no_constant)
    except ValueError as fault:
        raise DefinitionsRefused(path, f'the file is not strict JSON ({fault})') from None
    try:
        _keyed(whole, TOP_KEYS, '')
        if whole['format'] != DEFINITIONS_FORMAT:
            raise ValueError(f'format: must be {DEFINITIONS_FORMAT}')
        games = _keyed(whole['games'], tuple(GAME_SHAPES), 'games')
        profiles, names = {}, {}
        for game_id in GAME_SHAPES:
            place = f'games.{game_id}'
            entry = _keyed(games[game_id], GAME_KEYS, place)
            profiles[game_id] = _profile_of(game_id, entry, place)
            names[game_id] = _source_names_of(entry['lotterywest_gov'], f'{place}.lotterywest_gov')
        for field in SOURCE_KEYS:
            if len({getattr(each, field) for each in names.values()}) != len(names):
                raise ValueError(f'games: two games have the same lotterywest_gov.{field}; each game must have '
                                 f'its own')
    except ValueError as fault:
        raise DefinitionsRefused(path, str(fault)) from None
    return MappingProxyType(profiles), MappingProxyType(names)


# The definitions, read once when this module is loaded. A faulty file stops the load with DefinitionsRefused.
PROFILES, SOURCE_NAMES = read_definitions(DEFINITIONS_PATH)
POWERBALL, OZLOTTO = PROFILES['POWERBALL'], PROFILES['OZLOTTO']


def get_profile(game_id: str) -> GameProfile:
    """The profile of a game, for example get_profile('OZLOTTO'). Refuses (ValueError) any other name."""
    # No case folding: typos do not silently select an unintended game.
    if type(game_id) is not str or game_id not in PROFILES:
        raise ValueError("unsupported game_id; select POWERBALL or OZLOTTO")
    return PROFILES[game_id]


def get_source_names(game_id: str) -> SourceNames:
    """The names the official results source uses for a game, for example get_source_names('OZLOTTO') is
    SourceNames('oz-lotto', 5130). Refuses (ValueError) any other name, as get_profile does."""
    if type(game_id) is not str or game_id not in SOURCE_NAMES:
        raise ValueError("unsupported game_id; select POWERBALL or OZLOTTO")
    return SOURCE_NAMES[game_id]


def legacy_powerball_game_id(schema: str, game_id: str | None) -> str:
    """Compatibility for known historical schema only. Not generic inference."""
    if schema in {'E1_HISTORICAL_DEVELOPMENT_FORECAST_V0_1_REVIEW',
                  'E1_STANDALONE_MANIFEST_V0_1_REVIEW'} and game_id is None:
        return 'POWERBALL'
    if game_id not in PROFILES:
        raise ValueError('new schema requires approved game_id')
    return game_id
