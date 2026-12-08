"""The results updater: fetches new official results into this tree's own source_data, and nothing else.

What this file is for
    One results file per game holds the tree's accepted results, keyed by draw number, in drawn order:
        source_data/POWERBALL_results_master.csv    Draw_Number,Date,Drawn_1..Drawn_7,Powerball
        source_data/OZLOTTO_results_master.csv      Draw_Number,Date,Drawn_1..Drawn_7,Supp_1,Supp_2,Supp_3
    Beside each:
        source_data/<GAME>_results_master_ledger.csv   one appended line per version (append-only)
        source_data/backups/<GAME>_master_draws_<a>-<b>_as_at_<UTC>.csv   the file as it was before each update
        source_data/grabs/<GAME>_grab_draws_<a>-<b>_as_at_<UTC>.csv       what each update fetched
    Before it fetches, it looks at what the tree holds for the game (RAT-157 section 2.1):
      - a results file and its ledger: they are verified, and the update fetches from the earlier of the usual
        start (the first day of the month five months back) and the date of the last accepted draw, however far
        back that is (a catch-up). Every draw it fetched and the tree already holds must agree with the tree's
        file; the draws that are new are appended;
      - neither, and no sign that the tree has held the game before: a first fill. The whole history is fetched
        from the game's first draw and accepted as version 1 of the ledger (action INIT), written create-only;
      - neither, but a sign of an earlier history (the updater's own backup of a results file, a results file
        whose writing was interrupted, any file of the game's research, a method's results folder): refused. A
        lost history is never rebuilt by the updater itself;
      - one of the two without the other, or a link, a junction or an unreadable path where one of them or one
        of the folders should be: a check has failed. Nothing is fetched, repaired or deleted.
    What was fetched is kept as a grab before anything else is decided. Then nothing is accepted unless the
    draws fetched include the last accepted draw (or, for a first fill, begin at the game's first draw), include
    every accepted draw whose recorded date lies in the dates asked for, run upward by one with no gap, and reach
    the newest draw that the weekly rule dates before today. A mismatch, a gap, a page it cannot read or a page
    that is not the official one changes no accepted file and says why.

    The one source: Lotterywest's own results-search page on www.lotterywest.wa.gov.au (the project owner's
    decision: accepted as official). Honest automation only: a headless real browser with default settings, at
    least 2 seconds between page loads, and a block or challenge page means STOP. After every redirect the
    browser's final URL must be https on exactly that host; there is no fallback source of any kind.

    It is the first system's reviewed updater (src/results_master_v0_2.py at the top level of the repository)
    with every Mode H state taken out: the quarantine of the former holdout, the opening, freeze and seal
    records, the weekly session lock, the first-update admission and the one-off "init" command are gone; the
    source, the parsing and every check of game, draw number, date, range and overlap are that program's own
    statements. One statement is added: the check of the browser's final URL is made a second time, after the
    page has finished loading and immediately before it is parsed. And the updater's own lock file is gone:
    the tree's one lock, held by whoever starts an update, stands in its place. A comparison tool showed all of
    this, definition by definition and by running both on the same invented pages (decision log entry 357; the
    tool was retired at the tidy of 1 December 2026). For that reason the names and the layout of those
    statements are the reviewed program's, not this project's later style (the one exception to the coding
    practices in this file). What RAT-157 added (the state of a game, the dates asked for, the three checks of
    coverage, the first fill, the check of the ledger's last line) is in the project's own style.

    The games' fixed definitions are not written here: they are read from the master file of game definitions
    through _common.game_profiles (ERAS below is derived from it when this file is loaded), the website's two
    names for each game among them. What stays here is the one authorised host, the pattern of the address, and
    the form of the results file (its columns: seven main numbers, then each game's own secondary numbers).

    Exit codes: 0 done (or nothing new); 1 a check failed or the files disagree; 2 STOP (a blocked page, a page
    that cannot be read); 3 refused.

Which part of the scheme it carries out
    exchange/Claude_The_Simple_Scheme_v0_2_20261126.md section 8, and section 5 step 3 (the research job
    fetches new results with it unless --no-update); and
    doc/Predictive_Randomness_Updater_Fill_And_Game_Definitions_Specification_v0_3.md (RAT-157) sections 2 and
    3.3.

Which of the project's own modules it uses
    _common.game_profiles    get_profile, get_source_names: each game's fixed definitions and its two names at
                             the official source
    research.variant_lists   RESEARCH_FOLDER, VARIANTS_FOLDER: where a tree keeps a game's research, looked at
                             (never opened or changed) for signs of an earlier history
    and the standard library, and selenium for the browser (loaded only when a real fetch starts).

What uses it
    src/research_command.py (the program behind Run_Results_Updater.bat), research/research_job.py (at the
    start of a job, under the job's lock), and the tests (always with invented pages; no test, and neither AI,
    ever lets it reach the real site).
"""
from __future__ import annotations

import argparse
import calendar
import csv
import hashlib
import io
import os
from pathlib import Path
import re
import stat
import sys
import time
from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
from types import MappingProxyType

from _common.game_profiles import get_profile, get_source_names
from research.variant_lists import RESEARCH_FOLDER, VARIANTS_FOLDER

# The version this program writes into each ledger line it adds (0.2 was the first system's updater; 0.3 the
# simple scheme's; 0.4 fills a tree from nothing and catches up as far as needed, RAT-157).
TOOL_VERSION = "0.4"

# ---------------------------------------------------------------------------
# Fixed constants.
# ---------------------------------------------------------------------------
RESULTS_HOST = "www.lotterywest.wa.gov.au"   # the one origin (A6); scheme https; no fallback
DEFAULT_MONTHS_BACK = 5            # the least overlap checked: the current month plus the previous 5
MAX_MONTHS_BACK = 60               # the most overlap --months-back may ask for (never a limit on a catch-up)
MIN_PAUSE_SECONDS = 2.0            # the least time between two page loads; --pause may only lengthen it
PAGE_WAIT_SECONDS = 15.0           # how long a page may take to show the results asked for
WAIT_POLL_SECONDS = 0.5            # how often the page is looked at while waiting
# The columns of a ledger line, in order. The first six are what the research engine's reader uses.
LEDGER_COLUMNS = ("version", "utc", "action", "master_sha256", "first_draw", "last_draw", "draw_count",
                  "added_count", "added_first", "added_last", "grab_file", "grab_sha256",
                  "backup_file", "backup_sha256", "tool_version", "tool_sha256", "note")
# The games, in the order they are worked when none is named.
GAMES = ("POWERBALL", "OZLOTTO")
# The results file has seven columns of main numbers (Drawn_1 to Drawn_7): header, validate_draw and
# from_csv_bytes below are written for exactly that. It is part of the file's form, not a definition of a game,
# so it is written here; the master file's MAIN barrel must say the same (era_of refuses otherwise).
MAIN_NUMBERS = 7
# The name of the main barrel in the master file of game definitions.
MAIN_BARREL = "MAIN"
# What the ledger's column "action" says of a line: a first fill, an update that added draws, one that added none.
ACTION_INIT, ACTION_UPDATE, ACTION_NO_CHANGE = "INIT", "UPDATE", "NO_CHANGE"
# The form of a SHA-256 in the ledger.
SHA_FORM = re.compile(r"[0-9a-f]{64}")
# How the updater's own files are named: a results file being written is "<results file>.part-<process number>";
# a backup of a results file is "<GAME>_master_draws_..."; a grab is "<GAME>_grab_draws_...".
TEMPORARY_MARK = ".part-"
BACKUP_MARK = "_master_draws_"
GRAB_MARK = "_grab_draws_"
# What kind_of says lies at a path.
ABSENT, FILE, FOLDER = "absent", "file", "folder"
# What a tree holds for a game (Store.state), and what an update of it is called when it starts.
PAIR, EMPTY = "a results file and its ledger", "nothing"
FIRST_FILL, CATCH_UP, ORDINARY = "FIRST FILL", "CATCH-UP", "UPDATE"
# The most draw numbers or paths a message lists before it says "and more".
MOST_NAMED = 10


@dataclass(frozen=True)
class Era:
    """One game as it has been since its present rules began: its first draw and that draw's date, its weekday
    (Monday is 0), the highest main number, how many secondary numbers (the Powerball, or the supplementaries)
    and their highest, and the game's name and code on the results page. Every value comes from the master file
    of game definitions (era_of); none is written in this file."""
    first_draw: int
    first_date: date
    weekday: int          # Monday = 0
    main_max: int
    secondary_count: int
    secondary_max: int
    slug: str
    lotterywest_code: int


MONTH_NAMES = tuple(calendar.month_name[1:])


class Refused(Exception):
    """The update may not start or go on as asked (exit code 3). Nothing was changed; the message says why."""


class Stop(Exception):
    """A page could not be trusted or read: a block page, a wrong weekday, numbers not where expected, a gap
    (exit code 2). Nothing but the grab, if one was made, was written."""


class VerifyFail(Exception):
    """A check of data failed: the results file and its ledger disagree, or a fetched draw disagrees with the
    one the tree holds (exit code 1). The results file is unchanged."""


@dataclass(frozen=True)
class Draw:
    """One draw: its game, number, date, the seven main numbers in drawn order, and the secondary numbers."""
    game: str
    number: int
    day: str                 # ISO date
    main: tuple[int, ...]    # drawn order
    secondary: tuple[int, ...]


def era_of(game: str) -> Era:
    """One game's Era, taken from the master file of game definitions through _common.game_profiles.

    game: "POWERBALL" or "OZLOTTO".
    Returns, for example, Era(1144, date(2018, 4, 19), 3, 35, 1, 20, "powerball", 5132) for Powerball: the
    weekday is the first date's; the main numbers' highest is the MAIN barrel's; the secondary numbers are the
    second barrel's count and highest where the game has one (the Powerball), and otherwise the supplementary
    numbers, which are drawn from the MAIN barrel and so share its highest.
    Refuses (Refused) if the MAIN barrel is not first or does not draw the seven numbers the results file's
    columns are written for. The reader of the master file already refuses any other shape; this is this
    file's own check that its columns and the definitions agree."""
    profile, names = get_profile(game), get_source_names(game)
    main = profile.barrels[0]
    if main.barrel_id != MAIN_BARREL or main.selected != MAIN_NUMBERS:
        raise Refused(f"{game}: the master file of game definitions gives the first barrel as {main.barrel_id} "
                      f"with {main.selected} numbers drawn, but the results file has {MAIN_NUMBERS} columns of "
                      f"{MAIN_BARREL} numbers. The software in this tree does not agree with itself: install it "
                      "again.")
    if len(profile.barrels) > 1:
        secondary_count, secondary_max = profile.barrels[1].selected, profile.barrels[1].high
    else:
        secondary_count, secondary_max = profile.raw_supplementary_count, main.high
    return Era(profile.first_draw, profile.first_date, profile.first_date.weekday(), main.high,
               secondary_count, secondary_max, names.page_name, names.game_filter_code)


# The two games, derived once when this file is loaded. A draw's date follows from its number: one draw a week
# from the first.
ERAS = MappingProxyType({game: era_of(game) for game in GAMES})


# ---------------------------------------------------------------------------
# Pure rules
# ---------------------------------------------------------------------------
def derived_date(game: str, n: int) -> date:
    """The date of draw n of a game by the weekly rule, for example derived_date("POWERBALL", 1144) is
    date(2018, 4, 19)."""
    e = ERAS[game]
    return e.first_date + timedelta(days=7 * (n - e.first_draw))


def header(game: str) -> list[str]:
    """The column names of a game's results file, for example ["Draw_Number", "Date", "Drawn_1", ...,
    "Drawn_7", "Powerball"]."""
    cols = ["Draw_Number", "Date"] + [f"Drawn_{i}" for i in range(1, 8)]
    return cols + (["Powerball"] if game == "POWERBALL" else ["Supp_1", "Supp_2", "Supp_3"])


def check_constants() -> None:
    """Refuse (Refused) if the window or pause constants above are not sensible."""
    if not 1 <= DEFAULT_MONTHS_BACK <= MAX_MONTHS_BACK or MIN_PAUSE_SECONDS < 2.0:
        raise Refused("window or pause constants invalid")


def validate_draw(d: Draw) -> list[str]:
    """Raise VerifyFail on any hard error; return warnings (date off weekly rule)."""
    e = ERAS[d.game]
    day = date.fromisoformat(d.day)
    if d.number < e.first_draw:
        raise VerifyFail(f"{d.game} draw {d.number}: before the current era")
    if day.weekday() != e.weekday:
        raise VerifyFail(f"{d.game} draw {d.number}: wrong weekday")
    if len(d.main) != 7 or len(set(d.main)) != 7 or not all(1 <= x <= e.main_max for x in d.main):
        raise VerifyFail(f"{d.game} draw {d.number}: main numbers invalid")
    if (len(d.secondary) != e.secondary_count or len(set(d.secondary)) != e.secondary_count or
            not all(1 <= x <= e.secondary_max for x in d.secondary)):
        raise VerifyFail(f"{d.game} draw {d.number}: Powerball/supplementary invalid")
    if d.game == "OZLOTTO" and set(d.main) & set(d.secondary):
        raise VerifyFail(f"{d.game} draw {d.number}: supplementary overlaps a main number")
    return [] if day == derived_date(d.game, d.number) else [f"{d.game} draw {d.number}: date off the weekly rule"]


def validate_series(game: str, draws: list[Draw]) -> list[str]:
    """Consecutive from the era's first draw, every draw valid. Returns warnings."""
    if not draws:
        raise VerifyFail(f"{game}: no draws")
    warns = []
    for i, d in enumerate(draws):
        if d.game != game or d.number != ERAS[game].first_draw + i:
            raise VerifyFail(f"{game}: draws not consecutive from {ERAS[game].first_draw} (at position {i})")
        warns += validate_draw(d)
    return warns


def to_csv_bytes(game: str, draws: list[Draw]) -> bytes:
    """The bytes of a results file (or a grab) holding these draws: the header line, then one line a draw, each
    line ending CRLF."""
    out = [",".join(header(game))]
    for d in draws:
        out.append(",".join(str(x) for x in (d.number, d.day, *d.main, *d.secondary)))
    return ("\r\n".join(out) + "\r\n").encode("ascii")


def from_csv_bytes(game: str, data: bytes) -> list[Draw]:
    """The draws a results file's bytes hold, in the file's order. Raises VerifyFail on a header that is not
    the game's, a wrong number of columns, or a value that is not a number or a date."""
    rows = list(csv.reader(io.StringIO(data.decode("ascii"))))
    if not rows or rows[0] != header(game):
        raise VerifyFail(f"{game}: master/grab header not recognised")
    k = ERAS[game].secondary_count
    out = []
    for r in rows[1:]:
        if len(r) != 9 + k:
            raise VerifyFail(f"{game}: wrong column count")
        try:
            out.append(Draw(game, int(r[0]), date.fromisoformat(r[1]).isoformat(),
                            tuple(int(x) for x in r[2:9]), tuple(int(x) for x in r[9:9 + k])))
        except ValueError:
            raise VerifyFail(f"{game}: non-numeric or bad date in a row") from None
    return out


def sha(data: bytes) -> str:
    """The SHA-256 of some bytes, as 64 hexadecimal characters."""
    return hashlib.sha256(data).hexdigest()


def utc_stamp() -> str:
    """The present time (UTC) as it goes into a grab's or a backup's file name, for example
    "20270120_093015Z"."""
    return datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%SZ")


def write_new(path: Path, data: bytes) -> str:
    """Write a file that must not exist yet (its folder is made if needed); return the SHA-256 of its bytes.
    Raises FileExistsError if the file exists: a grab and a backup are never written over."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as fh:      # create-only
        fh.write(data)
        fh.flush()
        os.fsync(fh.fileno())
    return sha(data)


def replace_atomically(path: Path, data: bytes) -> str:
    """Put new bytes in place of a file by writing them beside it and renaming, so that a reader finds the old
    file or the new one and never half of one; return the SHA-256 of the new bytes."""
    tmp = path.with_name(path.name + f"{TEMPORARY_MARK}{os.getpid()}")
    try:
        fh = tmp.open("xb")
    except FileExistsError:
        raise VerifyFail(f"{tmp} is already there: an earlier update that was interrupted left it, with the same "
                         "process number as this one. Nothing was written over and the results file is "
                         "unchanged. Look at that file, delete it yourself, then run again.") from None
    with fh:
        fh.write(data)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp, path)
    return sha(data)


def month_window(today: date, months_back: int) -> tuple[date, date]:
    """The dates an update of a tree that is up to date asks for (the usual start, and today): from the first
    day of the month months_back months before this one, to today; for example month_window(date(2027, 3, 15),
    5) is (date(2026, 10, 1), date(2027, 3, 15)).
    Refuses (Refused) a months_back outside 0..MAX_MONTHS_BACK."""
    if not 0 <= months_back <= MAX_MONTHS_BACK:
        raise Refused(f"--months-back must be 0..{MAX_MONTHS_BACK}")
    y, m = today.year, today.month
    for _ in range(months_back):
        y, m = (y - 1, 12) if m == 1 else (y, m - 1)
    return date(y, m, 1), today


def split_windows(a: date, b: date) -> list[tuple[date, date]]:
    """Overlapping inclusive search windows of at most ~12 months (each under the 100-draw cap).
    The first starts the day before a; the last ends exactly on b (never later)."""
    out, s = [], a - timedelta(days=1)
    while True:
        e = min(date(s.year + 1, s.month, 1), b)
        out.append((s, e))
        if e >= b:
            return out
        s = e - timedelta(days=2)


# ---------------------------------------------------------------------------
# What lies at a path (RAT-157 section 2.1: "absent" means found to be absent, and nothing else)
# ---------------------------------------------------------------------------
def kind_of(path: Path) -> str:
    """What lies at a path, asked without following a link.

    path: a file or folder of the tree that the updater is about to rely on.
    Returns ABSENT only if the system says the path is not there; FILE for an ordinary file; FOLDER for a real
    folder. Raises VerifyFail for a symbolic link (one that leads nowhere included), a junction, anything that
    is neither a file nor a folder, and a path that cannot be examined: such a path is never taken as absent,
    because "no results here" is what lets a first fill begin."""
    try:
        status = os.lstat(path)
    except FileNotFoundError:
        return ABSENT
    except OSError as fault:
        raise VerifyFail(f"{path} cannot be examined ({type(fault).__name__}: {fault}), so it is not known "
                         "whether it is there. Nothing was fetched or changed. Find out why (the drive, the "
                         "folder's permissions) before running again.") from None
    if stat.S_ISLNK(status.st_mode) or os.path.isjunction(path):
        raise VerifyFail(f"{path} is a symbolic link or a junction: a name that stands for another place. The "
                         "updater works only on real files and folders of this tree. Nothing was fetched or "
                         "changed. Find out how it came to be there; do not run again until it is put right.")
    if stat.S_ISREG(status.st_mode):
        return FILE
    if stat.S_ISDIR(status.st_mode):
        return FOLDER
    raise VerifyFail(f"{path} is neither an ordinary file nor a folder. Nothing was fetched or changed.")


def real_folder_or_absent(path: Path) -> bool:
    """True if a real folder lies at a path, False if nothing does. Raises VerifyFail if a file lies where
    the folder must be (and as kind_of does)."""
    kind = kind_of(path)
    if kind == FILE:
        raise VerifyFail(f"{path} is a file where a folder of the tree must be. Nothing was fetched or changed. "
                         "Find out how it came to be there before running again.")
    return kind == FOLDER


def names_in(folder: Path) -> list[str]:
    """The names in a folder that is there, sorted (so that what is found first never depends on the disk's
    own order), for example ["POWERBALL_master_draws_1144-1590_as_at_20270120_093015Z.csv"].
    Raises VerifyFail if the folder cannot be listed: a folder that cannot be read is never taken as empty."""
    try:
        return sorted(os.listdir(folder))
    except OSError as fault:
        raise VerifyFail(f"{folder} cannot be listed ({type(fault).__name__}: {fault}), so it is not known "
                         "what it holds. Nothing was fetched or changed. Find out why before running "
                         "again.") from None


def first_sign_under(folder: Path, below_game: tuple = ()) -> Path | None:
    """The first sign, in sorted order, that a game's research folder has been used.

    folder: the game's research folder, or a folder under it.  below_game: the names from the game's folder
    down to this one, for example ("variants", "E_002").
    Returns the path of the first file found anywhere below, or of the first folder of a method's results
    (variants/<family>/<variant>, even an empty one), for example <tree>/results/research/POWERBALL/
    SCIENCE_IDENTITY.json; None if there are only empty folders. Nothing is opened. Raises VerifyFail on a
    link, a junction or a folder that cannot be listed, as kind_of and names_in do."""
    for name in names_in(folder):
        path, where = folder / name, below_game + (name,)
        if kind_of(path) == FILE:
            return path
        if len(where) == 3 and where[0] == VARIANTS_FOLDER:
            return path
        found = first_sign_under(path, where)
        if found is not None:
            return found
    return None


def ledger_line(row: dict, with_header: bool = False) -> bytes:
    """The bytes of one ledger line, ending CRLF (after the header line, if asked for).
    row: {column: value}; columns not given are left empty."""
    line = io.StringIO()
    w = csv.DictWriter(line, fieldnames=LEDGER_COLUMNS, lineterminator="\r\n")
    if with_header:
        w.writeheader()
    w.writerow({k: row.get(k, "") for k in LEDGER_COLUMNS})
    return line.getvalue().encode("ascii")


# ---------------------------------------------------------------------------
# Ledger and master
# ---------------------------------------------------------------------------
class Store:
    """One game's results file, its ledger, and the folders of its backups and grabs, in one tree."""

    def __init__(self, root: Path, game: str):
        """root: the tree.  game: "POWERBALL" or "OZLOTTO"."""
        self.root, self.game = root, game
        self.dir = root / "source_data"
        self.master = self.dir / f"{game}_results_master.csv"
        self.ledger = self.dir / f"{game}_results_master_ledger.csv"
        self.backups = self.dir / "backups"
        self.grabs = self.dir / "grabs"

    def temporary_leftovers(self) -> list[Path]:
        """The results files of this game whose writing was interrupted: every "<results file>.part-<number>"
        in source_data, sorted ([] if there is none). Raises VerifyFail if one is not an ordinary file."""
        if not real_folder_or_absent(self.dir):
            return []
        found = [self.dir / name for name in names_in(self.dir)
                 if name.startswith(self.master.name + TEMPORARY_MARK)]
        for path in found:
            if kind_of(path) != FILE:
                raise VerifyFail(f"{path} is a folder where only a file left by an interrupted update could "
                                 "be. Nothing was fetched or changed. Find out how it came to be there.")
        return found

    def signs_of_earlier_history(self) -> list[Path]:
        """The signs that this tree has held this game before, looked for by existence only (nothing is opened):
        the updater's own backup of an earlier results file; a results file whose writing was interrupted; any
        file of the game's research, or a method's results folder. At most one of each is given, the first in
        sorted order; [] if there is none. A grab is not a sign: one is written before anything is accepted, so
        a first fill that failed leaves one, and running again must be allowed.
        Raises VerifyFail on a link, a junction or anything unreadable on the way (kind_of, names_in)."""
        signs = []
        if real_folder_or_absent(self.dir) and real_folder_or_absent(self.backups):
            signs += [self.backups / name for name in names_in(self.backups)
                      if name.startswith(self.game + BACKUP_MARK)][:1]
        signs += self.temporary_leftovers()[:1]
        research = self.root
        for part in (*Path(RESEARCH_FOLDER).parts, self.game):
            research = research / part
            if not real_folder_or_absent(research):
                return signs
        found = first_sign_under(research)
        return signs + ([found] if found is not None else [])

    def state(self) -> str:
        """What this tree holds for this game, read before anything is fetched (RAT-157 section 2.1).

        Returns PAIR if the results file and its ledger are both there as ordinary files (they are then still to
        be verified by load_verified_master), or EMPTY if neither is there and nothing shows that the tree has
        held the game before (a first fill may then begin).
        Refuses (Refused) if neither is there but something shows an earlier history: the updater does not
        rebuild a lost history. Raises VerifyFail if one of the two is there without the other, if either has a
        second name (a hard link), or if a link, a junction, a file in a folder's place or an unreadable path is
        met. In none of these cases is anything fetched, written, repaired or deleted."""
        folder_there = real_folder_or_absent(self.dir)
        kinds = {}
        for path in (self.master, self.ledger):
            kinds[path] = kind_of(path) if folder_there else ABSENT
            if kinds[path] == FOLDER:
                raise VerifyFail(f"{path} is a folder where a file must be. Nothing was fetched or changed. Find "
                                 "out how it came to be there before running again.")
            if kinds[path] == FILE and os.lstat(path).st_nlink != 1:
                raise VerifyFail(f"{path} has a second name (a hard link), so another name could change it. "
                                 "Nothing was fetched or changed. Find out how it came to be so; the results "
                                 "file and its ledger must each be an ordinary file of this tree alone.")
        if folder_there:
            for folder in (self.backups, self.grabs):
                real_folder_or_absent(folder)
        if kinds[self.master] == FILE and kinds[self.ledger] == FILE:
            return PAIR
        if kinds[self.master] != kinds[self.ledger]:
            there, missing = ((self.master, self.ledger) if kinds[self.master] == FILE
                              else (self.ledger, self.master))
            raise VerifyFail(f"{self.game}: {there} is there but {missing} is not. A first fill or an update may "
                             "have been interrupted, or one of the two was lost. Nothing was fetched or changed, "
                             "and nothing is repaired or deleted for you. Find out which before doing anything: "
                             "see OPERATIONS_MANUAL.md section 9.")
        signs = self.signs_of_earlier_history()
        if signs:
            raise Refused(f"{self.game}: this tree holds no results file and no ledger, but it has held this "
                          f"game before (found: {', '.join(str(sign) for sign in signs)}). The updater does not "
                          "rebuild a lost history by itself. Restore source_data from a backup; or, to start "
                          "this game afresh on purpose, first move what was found out of the tree (see "
                          "OPERATIONS_MANUAL.md section 9). Nothing was fetched or changed.")
        return EMPTY

    def ledger_rows(self) -> list[dict]:
        """The ledger's lines as records, oldest first ([] if there is no ledger, or only its header line).

        The ledger is read strictly where acceptance rests on it (RAT-157 section 2.3): its bytes must be ASCII;
        it must end with a line ending (CRLF), so that a line cut short is never taken for a whole one and a new
        line is never joined to it; its first line must be exactly LEDGER_COLUMNS; its last line must have
        exactly as many fields. Earlier lines are not examined again: this is not a check of the ledger's whole
        history. Raises VerifyFail, naming the file and the fault, never a fault of reading; nothing is repaired."""
        if kind_of(self.ledger) == ABSENT:
            return []
        data, name = self.ledger.read_bytes(), self.ledger.name
        advice = ("Nothing was fetched or changed, and the ledger is not repaired for you: see "
                  "OPERATIONS_MANUAL.md section 9.")
        if not data.isascii():
            raise VerifyFail(f"{name}: it holds a byte that is not ASCII. {advice}")
        if not data.endswith(b"\r\n"):
            raise VerifyFail(f"{name}: it does not end with a complete line (its last line is cut short, or "
                             f"lacks its line ending). {advice}")
        try:
            rows = list(csv.reader(io.StringIO(data.decode("ascii"), newline=""), strict=True))
        except csv.Error as fault:
            raise VerifyFail(f"{name}: it cannot be read as the ledger ({fault}). {advice}") from None
        if tuple(rows[0]) != LEDGER_COLUMNS:
            raise VerifyFail(f"{name}: unexpected columns in its first line. {advice}")
        if len(rows) > 1 and len(rows[-1]) != len(LEDGER_COLUMNS):
            raise VerifyFail(f"{name}: its last line has {len(rows[-1])} fields, not {len(LEDGER_COLUMNS)}. "
                             f"{advice}")
        return [dict(zip(LEDGER_COLUMNS, row)) for row in rows[1:]]

    def create_ledger(self, row: dict) -> None:
        """Write a new ledger: its header line and its first line, in one write, create-only and durable.
        row: {column: value}. Raises FileExistsError if a ledger is there: one that exists is never written
        over, and a first line is never added to it."""
        write_new(self.ledger, ledger_line(row, with_header=True))

    def append_ledger(self, row: dict) -> None:
        """Add one line to the end of the ledger that is there, and make it durable.
        row: {column: value}; columns not given are left empty. The caller has just verified the ledger
        (load_verified_master), so its last line is whole. Raises VerifyFail if there is no ledger: only
        create_ledger makes one."""
        if kind_of(self.ledger) != FILE:
            raise VerifyFail(f"{self.ledger.name} is not there to be added to. Nothing was added.")
        with self.ledger.open("ab") as fh:
            fh.write(ledger_line(row))
            fh.flush()
            os.fsync(fh.fileno())

    def load_verified_master(self) -> tuple[list[Draw], bytes, dict]:
        """Read the results file and check it: it must be the file its ledger's last line names (by SHA-256),
        hold consecutive valid draws from the game's first, and agree with that line's first draw, last draw
        and count; and that line's own fields must be well formed (a version of at least 1, a SHA-256, whole
        numbers).
        Returns (the draws, the file's bytes, the ledger's last line), for example ([Draw("POWERBALL", 1144,
        ...), ...], b"Draw_Number,...", {"version": "9", "action": "UPDATE", ...}). Raises VerifyFail on any
        disagreement, and if either file is not there (Store.state says so first, in its own words)."""
        if kind_of(self.master) != FILE:
            raise VerifyFail(f"{self.master.name} is not there to be verified. Nothing was fetched or changed.")
        data = self.master.read_bytes()
        rows = self.ledger_rows()
        if not rows:
            raise VerifyFail(f"{self.ledger.name} missing or empty")
        last = rows[-1]
        try:
            version, first_draw = int(last["version"]), int(last["first_draw"])
            last_draw, draw_count = int(last["last_draw"]), int(last["draw_count"])
        except ValueError:
            raise VerifyFail(f"{self.ledger.name}: its last line does not hold whole numbers for the version, the "
                             "first draw, the last draw and the count. Nothing was fetched or changed, and the "
                             "ledger is not repaired for you: see OPERATIONS_MANUAL.md section 9.") from None
        if version < 1 or not SHA_FORM.fullmatch(last["master_sha256"]):
            raise VerifyFail(f"{self.ledger.name}: its last line does not hold a version of at least 1 and a "
                             "SHA-256 of 64 hexadecimal characters. Nothing was fetched or changed, and the "
                             "ledger is not repaired for you: see OPERATIONS_MANUAL.md section 9.")
        if sha(data) != last["master_sha256"]:
            raise VerifyFail(f"{self.master.name} does not match the last ledger entry (edited outside the tool, "
                             "or an update was interrupted: see source_data/backups and the ledger)")
        draws = from_csv_bytes(self.game, data)
        validate_series(self.game, draws)
        if len(draws) != draw_count or draws[-1].number != last_draw or draws[0].number != first_draw:
            raise VerifyFail(f"{self.master.name} disagrees with its ledger counts")
        return draws, data, last


def tool_sha() -> str:
    """The SHA-256 of this program's own file, written into each ledger line it adds."""
    return sha(Path(__file__).read_bytes())


# ---------------------------------------------------------------------------
# UPDATE (network: run only by the project owner, on his PC)
# ---------------------------------------------------------------------------
# How a draw's heading reads on the results page: "Draw 1601 Thursday 21 January 2027".
_WEEKDAYS = "Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday"
_MONTHS = (r"Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|June?|July?|Aug(?:ust)?|"
           r"Sep(?:t(?:ember)?)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?")
_HEAD = re.compile(rf"Draw\s+(?P<n>\d{{3,5}})\s+(?:{_WEEKDAYS})\s+(?P<d>\d{{1,2}})\s+(?P<m>{_MONTHS})\s+(?P<y>\d{{4}})")


def _month_no(tok: str) -> int:
    """The number of a month from its name or the name's first letters, for example 1 for "Jan" or "January"."""
    return [m[:3].lower() for m in MONTH_NAMES].index(tok[:3].lower()) + 1


def parse_gov(game: str, text: str, a: date, b: date) -> list[Draw]:
    """Lotterywest results-search text. Each block is checked on number/date BEFORE its numbers are read.
    game: the game asked for.  text: the page's visible text.  a, b: the dates asked for (inclusive).
    Returns the draws of the page dated a..b, in page order. Raises Stop on a wrong weekday, on numbers or
    their labels not where expected, and on a draw that is not valid."""
    heads = list(_HEAD.finditer(text))
    out = []
    for i, h in enumerate(heads):
        n = int(h.group("n"))
        day = date(int(h.group("y")), _month_no(h.group("m")), int(h.group("d")))
        if not (a <= day <= b) or n < ERAS[game].first_draw:
            continue
        if day.weekday() != ERAS[game].weekday:
            raise Stop(f"{game} draw {n}: wrong weekday (wrong game page?)")
        tok = text[h.end(): heads[i + 1].start() if i + 1 < len(heads) else len(text)].split()
        try:
            j = next(k for k in range(len(tok) - 1) if tok[k].lower() == "winning" and tok[k + 1].lower() == "numbers:")
        except StopIteration:
            raise Stop(f"{game} draw {n}: 'Winning numbers:' not found") from None
        j += 2
        main = []
        while j < len(tok) and re.fullmatch(r"\d{1,2}", tok[j]):
            main.append(int(tok[j])); j += 1
        if game == "POWERBALL":
            if j >= len(tok) or tok[j].lower() != "powerball:":
                raise Stop(f"{game} draw {n}: 'Powerball:' not where expected")
            j += 1
        elif j < len(tok) and tok[j].lower() == "supplementary:":
            j += 1
        elif j + 1 < len(tok) and tok[j].lower() == "supplementary" and tok[j + 1].lower() == "numbers:":
            j += 2
        else:
            raise Stop(f"{game} draw {n}: 'Supplementary' not where expected")
        sec = []
        while j < len(tok) and re.fullmatch(r"\d{1,2}", tok[j]):
            sec.append(int(tok[j])); j += 1
        d = Draw(game, n, day.isoformat(), tuple(main), tuple(sec))
        try:
            validate_draw(d)
        except VerifyFail as exc:
            raise Stop(str(exc)) from None
        out.append(d)
    return out


def gov_url(game: str, a: date, b: date) -> str:
    """The address of the official results search for a game and the dates a..b."""
    f = lambda d: d.strftime("%a+%b+%d+%Y")
    e = ERAS[game]
    return (f"https://www.lotterywest.wa.gov.au/results/{e.slug}?fromDate={f(a)}&toDate={f(b)}"
            f"&filterByGame={e.lotterywest_code}")


def check_final_url(url: str) -> None:
    """A6: after the browser followed every redirect, the final URL must be https on exactly RESULTS_HOST.
    A browser exposes no status code, so this is the check a browser allows. There is no fallback."""
    from urllib.parse import urlsplit
    parts = urlsplit(url or "")
    host = (parts.hostname or "")
    if parts.scheme != "https" or host != RESULTS_HOST:
        raise Refused(f"the browser's final URL is {parts.scheme or '(no scheme)'}://{host or '(no host)'}; only "
                      f"https://{RESULTS_HOST} is accepted and there is no fallback source. Nothing was parsed or written.")


class BrowserFetcher:
    """Real fetcher: headless, unmodified browser; only the page's own requests."""

    def __init__(self, browser: str, pause: float):
        """Start the browser. browser: "chrome" or "firefox".  pause: seconds between two page loads."""
        os.environ.setdefault("SE_AVOID_STATS", "true")
        os.environ.setdefault("SE_AVOID_BROWSER_DOWNLOAD", "true")
        from selenium import webdriver
        if browser == "chrome":
            o = webdriver.ChromeOptions(); o.add_argument("--headless=new"); o.add_argument("--window-size=1400,1000")
            self.driver = webdriver.Chrome(options=o)
        else:
            o = webdriver.FirefoxOptions(); o.add_argument("-headless")
            self.driver = webdriver.Firefox(options=o)
        self.pause, self.last, self.log = pause, 0.0, []

    def fetch(self, game: str, a: date, b: date) -> list[Draw]:
        """Load the results search for a game and the dates a..b, wait until the page shows the draws expected
        between them, and return the draws it shows. Raises Stop on a block or challenge page and when the
        results do not appear; Refused if the browser is anywhere but the official host, when the page is first
        loaded or when it has finished loading."""
        from selenium.webdriver.common.by import By
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.common.exceptions import TimeoutException
        url = gov_url(game, a, b)
        gap = time.monotonic() - self.last
        if self.last and gap < self.pause:
            time.sleep(self.pause - gap)
        self.last = time.monotonic()
        self.log.append({"utc": datetime.now(timezone.utc).isoformat(), "url": url})
        self.driver.get(url)
        if any(k in (self.driver.title or "").lower() for k in ("attention required", "cloudflare", "access denied", "just a moment")):
            raise Stop("www.lotterywest.wa.gov.au served a block/challenge page; nothing was bypassed")
        check_final_url(self.driver.current_url)
        inner, n = [], ERAS[game].first_draw
        while derived_date(game, n) < b:
            if derived_date(game, n) > a:
                inner.append(n)
            n += 1
        seen = {"headings": 0}

        def ready(d):
            """The page's text once it shows at least the headings expected, else False (keep waiting)."""
            t = d.find_element(By.TAG_NAME, "body").text
            seen["headings"] = sum(1 for h in _HEAD.finditer(t)
                                   if a < date(int(h.group("y")), _month_no(h.group("m")), int(h.group("d"))) < b)
            return t if seen["headings"] >= len(inner) else False
        try:
            text = WebDriverWait(self.driver, PAGE_WAIT_SECONDS, poll_frequency=WAIT_POLL_SECONDS).until(ready)
        except TimeoutException:
            raise Stop(f"results for {a}..{b} did not appear (expected at least {len(inner)}, saw {seen['headings']})") from None
        # The one statement that is not the first system's: the final-URL check again, now that the page has
        # finished loading and immediately before it is parsed (the reviewer's reading of step 3).
        check_final_url(self.driver.current_url)
        return parse_gov(game, text, a, b)

    def close(self):
        """End the browser this fetcher started."""
        self.driver.quit()


def named(numbers: list[int]) -> str:
    """Some draw numbers for a message, the first MOST_NAMED of them, for example "1596, 1597" or, of twelve,
    "1596, 1597, ..., 1605 and 2 more"."""
    shown = ", ".join(str(number) for number in numbers[:MOST_NAMED])
    return shown + (f" and {len(numbers) - MOST_NAMED} more" if len(numbers) > MOST_NAMED else "")


def newest_draw_due(game: str, today: date) -> int | None:
    """The newest draw that the weekly rule dates before today (never a draw dated today: nothing is assumed
    about when a draw is published), for example 1600 for Powerball on Wednesday 20 January 2027. None if the
    game's first draw is not yet before today."""
    e = ERAS[game]
    days = (today - e.first_date).days
    return None if days <= 0 else e.first_draw + (days - 1) // 7


def check_coverage(game: str, master: list[Draw], grab: list[Draw], start: date, today: date, kept: str) -> None:
    """The three checks that nothing is missing from what was fetched (RAT-157 section 2.3), made straight after
    the grab is written and before anything is accepted. The gap check before them has shown that the draw
    numbers fetched run upward by one.

    master: the accepted draws ([] for a first fill).  grab: the draws fetched, in order.  start, today: the
    dates asked for.  kept: the grab's file name, for the messages.
    1. The anchor: for an update the last accepted draw must be among the draws fetched; for a first fill the
       first draw fetched must be the game's first draw.
    2. The accepted draws in range: every accepted draw whose date, as the results file records it, is on or
       after start and before today must be among the draws fetched. The recorded date is used, not the weekly
       rule's, so that a draw recorded off the weekly rule is asked for where the source shows it.
    3. The top: the newest draw fetched must be at least the newest draw the weekly rule dates before today.
    Raises Stop naming the draws; no accepted file has been touched."""
    after = (f"No accepted file was changed; what was fetched is kept as {kept}. Run again later; if it happens "
             "again, report it.")
    got = {d.number for d in grab}
    if master:
        if master[-1].number not in got:
            raise Stop(f"{game}: the searches for {start} to {today} did not return draw {master[-1].number} "
                       f"({master[-1].day}), the last accepted draw, which they must include. {after}")
        missing = [d.number for d in master if start <= date.fromisoformat(d.day) < today and d.number not in got]
        if missing:
            raise Stop(f"{game}: the searches for {start} to {today} did not return {len(missing)} accepted "
                       f"draw(s) dated in that range (draws {named(missing)}). {after}")
    elif not grab or grab[0].number != ERAS[game].first_draw:
        raise Stop(f"{game}: a first fill must begin at draw {ERAS[game].first_draw} ({ERAS[game].first_date}), "
                   f"but the searches from that date returned "
                   f"{f'draw {grab[0].number} first' if grab else 'no draw'}. The official source may no longer "
                   f"show the whole history. {after}")
    due = newest_draw_due(game, today)
    if due is not None and grab[-1].number < due:
        raise Stop(f"{game}: the searches did not return draw(s) {named(list(range(grab[-1].number + 1, due + 1)))}"
                   f", which the weekly rule dates before {today}. {after}")


def first_fill(st: Store, grab: list[Draw], grab_name: str, grab_sha: str) -> dict:
    """Accept a whole fetched history as a tree's first results of a game (RAT-157 section 2.4).

    st: the game in the tree; it holds no results file and no ledger.  grab: the draws fetched, already shown to
    begin at the game's first draw and to run upward by one.  grab_name, grab_sha: the grab's file and SHA-256.
    The series is checked whole; the results file is written create-only (never over anything, and by no
    renaming); the ledger is written create-only, its header and one line of version 1, action INIT, in one
    write; the pair is read back and checked.
    Returns, for example, {"game": "POWERBALL", "mode": "FIRST FILL", "checked": 0, "added": 451, "added_range":
    "1144..1594", "warnings": [], "grab": "<file name>", "master_sha256": "<64 hexadecimal characters>"}.
    Raises VerifyFail if a draw is not valid, or if a results file or a ledger has appeared since the tree's
    state was read (nothing is then written over or added to)."""
    game = st.game
    warns = validate_series(game, grab)
    try:
        digest = write_new(st.master, to_csv_bytes(game, grab))
    except FileExistsError:
        raise VerifyFail(f"{st.master} appeared while the first fill was being made; it was not written over. "
                         "Nothing else was changed. Find out what wrote it before running again.") from None
    row = {"version": 1, "utc": datetime.now(timezone.utc).isoformat(), "action": ACTION_INIT,
           "master_sha256": digest, "first_draw": grab[0].number, "last_draw": grab[-1].number,
           "draw_count": len(grab), "added_count": len(grab), "added_first": grab[0].number,
           "added_last": grab[-1].number, "grab_file": grab_name, "grab_sha256": grab_sha,
           "tool_version": TOOL_VERSION, "tool_sha256": tool_sha(),
           "note": f"first fill from the official source; no earlier results to compare; {len(warns)} date warnings"}
    try:
        st.create_ledger(row)
    except FileExistsError:
        raise VerifyFail(f"{st.ledger} appeared while the first fill was being made; nothing was added to it. "
                         f"The results file {st.master.name} was written and has no ledger line: see "
                         "OPERATIONS_MANUAL.md section 9 before doing anything.") from None
    st.load_verified_master()
    return {"game": game, "mode": FIRST_FILL, "checked": 0, "added": len(grab),
            "added_range": f"{grab[0].number}..{grab[-1].number}", "warnings": warns, "grab": grab_name,
            "master_sha256": digest}


def update_game(root: Path, game: str, fetcher, months_back: int, today: date) -> dict:
    """Update one game's results file in a tree, or fill it for the first time.

    root: the tree.  fetcher: gives the draws the source shows for a game and two dates (fetch(game, a, b)).
    months_back, today: the least overlap asked for (month_window) and the last date asked for.
    The tree's state is read first (Store.state). With accepted results the dates asked for run from the earlier
    of the usual start and the last accepted draw's date, never before the game's first date; with none, from
    the game's first date. What was fetched is kept as a grab; then the three checks of coverage are made
    (check_coverage). For an update every fetched draw the tree already holds must equal the tree's and the
    draws beyond the tree's last must follow it with no gap; then either one NO_CHANGE line is added to the
    ledger, or the old file is kept as a backup, the new file is put in place, one UPDATE line is added and the
    file is read back and checked. A first fill is first_fill's.
    Returns, for example, {"game": "POWERBALL", "mode": "UPDATE", "checked": 20, "added": 2, "added_range":
    "1601..1602", "warnings": [], "grab": "<file name>", "backup": "<file name>"}.
    Raises Refused (a lost history; a last accepted draw dated after today), Stop (the searches disagree; a gap
    in what was fetched; a draw that must be there was not returned) or VerifyFail (the tree's files are not a
    verified pair; a fetched draw disagrees with the tree's; new draws not consecutive)."""
    st = Store(root, game)
    e = ERAS[game]
    usual_start, _ = month_window(today, months_back)
    master, mode, start = [], FIRST_FILL, e.first_date
    if st.state() == PAIR:
        master, master_bytes, last = st.load_verified_master()
        for leftover in st.temporary_leftovers():
            print(f"[MASTER] WARNING: {game}: {leftover} was left by an interrupted update. It is not part of the "
                  "accepted results, which are whole (they have just been verified). Look at it, then delete it "
                  "yourself; the updater never deletes it.")
        last_day = date.fromisoformat(master[-1].day)
        if last_day > today:
            raise Refused(f"{game}: the last accepted draw, {master[-1].number}, is dated {last_day}, which is "
                          f"after this PC's date, {today}. Nothing was fetched or changed.")
        mode, start = (CATCH_UP if last_day < usual_start else ORDINARY), max(e.first_date, min(usual_start, last_day))
    windows = split_windows(start, today)
    searches = f"in {len(windows)} search{'' if len(windows) == 1 else 'es'}"
    print(f"[MASTER] {game}: {mode}: " + (
        f"this tree holds no results; fetching from draw {e.first_draw} ({e.first_date}) {searches}"
        if mode == FIRST_FILL else
        f"the last accepted draw, {master[-1].number} ({master[-1].day}), is before the usual window; fetching "
        f"from it {searches}" if mode == CATCH_UP else f"fetching from {start} {searches}"))
    a, b = start, today
    got: dict[int, Draw] = {}
    for position, (wa, wb) in enumerate(windows, 1):
        print(f"[MASTER] {game}: search {position} of {len(windows)}: {wa} to {wb}")
        for d in fetcher.fetch(game, wa, wb):
            if d.number in got and got[d.number] != d:
                raise Stop(f"{game} draw {d.number}: overlapping searches disagree")
            got[d.number] = d
    got = {k: d for k, d in got.items() if a <= date.fromisoformat(d.day) <= b}
    grab = sorted(got.values(), key=lambda d: d.number)
    if any(y.number != x.number + 1 for x, y in zip(grab, grab[1:])):
        raise Stop(f"{game}: the grab has a gap in draw numbers; nothing written")
    stamp = utc_stamp()
    span = f"{grab[0].number}-{grab[-1].number}" if grab else "none"
    grab_path = st.grabs / f"{game}{GRAB_MARK}{span}_as_at_{stamp}.csv"
    grab_sha = write_new(grab_path, to_csv_bytes(game, grab))
    check_coverage(game, master, grab, start, today, grab_path.name)
    if mode == FIRST_FILL:
        return first_fill(st, grab, grab_path.name, grab_sha)
    by_no = {d.number: d for d in master}
    overlap = [d for d in grab if d.number in by_no]
    bad = [d.number for d in overlap if by_no[d.number] != d]
    if bad:
        raise VerifyFail(f"{game}: {len(bad)} overlapping draw(s) disagree with the master "
                         f"(draws {', '.join(map(str, bad[:10]))}); master unchanged; grab kept as {grab_path.name}")
    new = [d for d in grab if d.number > master[-1].number]
    expect = master[-1].number + 1
    for d in new:
        if d.number != expect:
            raise VerifyFail(f"{game}: new draws not consecutive (expected {expect}, got {d.number}); master unchanged")
        expect += 1
    warns = [w for d in new for w in validate_draw(d)]
    version = int(last["version"]) + 1
    row = {"version": version, "utc": datetime.now(timezone.utc).isoformat(), "grab_file": grab_path.name,
           "grab_sha256": grab_sha, "tool_version": TOOL_VERSION, "tool_sha256": tool_sha(),
           "first_draw": master[0].number}
    if not new:
        row.update({"action": ACTION_NO_CHANGE, "master_sha256": last["master_sha256"], "last_draw": master[-1].number,
                    "draw_count": len(master), "added_count": 0, "note": f"{len(overlap)} overlapping draws matched"})
        st.append_ledger(row)
        st.load_verified_master()
        return {"game": game, "mode": mode, "checked": len(overlap), "added": 0, "warnings": warns,
                "grab": grab_path.name}
    backup = st.backups / f"{game}{BACKUP_MARK}{master[0].number}-{master[-1].number}_as_at_{stamp}.csv"
    backup_sha = write_new(backup, master_bytes)
    merged = master + new
    validate_series(game, merged)
    h = replace_atomically(st.master, to_csv_bytes(game, merged))
    row.update({"action": ACTION_UPDATE, "master_sha256": h, "last_draw": merged[-1].number, "draw_count": len(merged),
                "added_count": len(new), "added_first": new[0].number, "added_last": new[-1].number,
                "backup_file": backup.name, "backup_sha256": backup_sha,
                "note": f"{len(overlap)} overlapping draws matched; {len(warns)} date warnings"})
    st.append_ledger(row)
    st.load_verified_master()
    return {"game": game, "mode": mode, "checked": len(overlap), "added": len(new),
            "added_range": f"{new[0].number}..{new[-1].number}", "warnings": warns, "grab": grab_path.name,
            "backup": backup.name}


def say_result(r: dict) -> None:
    """Print what an update of one game did, as soon as that game is done; r is what update_game returned. For
    example "[MASTER] POWERBALL: checked 20 overlapping draws (all matched), added 2 (1601..1602), warnings 0",
    or for a first fill "[MASTER] POWERBALL: FIRST FILL done: draws 1144..1594 (451 draws), no earlier results
    to compare, warnings 0" and the new results file's SHA-256; then each warning and the files kept."""
    if r["mode"] == FIRST_FILL:
        print(f"[MASTER] {r['game']}: {FIRST_FILL} done: draws {r['added_range']} ({r['added']} draws), no earlier "
              f"results to compare, warnings {len(r['warnings'])}")
        print(f"[MASTER]   results file SHA-256: {r['master_sha256']}")
    else:
        print(f"[MASTER] {r['game']}: checked {r['checked']} overlapping draws (all matched), added {r['added']}"
              + (f" ({r['added_range']})" if r.get("added_range") else "") + f", warnings {len(r['warnings'])}")
    for w in r["warnings"]:
        print(f"[MASTER]   warning: {w}")
    print(f"[MASTER]   grab kept: {r['grab']}" + (f"; backup: {r['backup']}" if r.get("backup") else ""))


def cmd_update(root: Path, games: list[str], months_back: int, browser: str, pause: float,
               fetcher_factory=None, today: date | None = None) -> int:
    """Update the results files of the named games in a tree, and say what was done.

    root: the tree.  games: for example ["POWERBALL", "OZLOTTO"].  months_back: the least number of previous
    months to ask for besides the current one (a tree that is further behind is reached however far back its
    last accepted draw lies; a tree with no results is filled from the game's first draw).  browser, pause: for
    the real fetcher.  fetcher_factory: makes the fetcher (a test gives one that reads invented pages; left
    out, the real browser is started).  today: the last date asked for (left out, the PC's date).
    The caller holds the tree's lock (research/tree_lock.py): the research job, or the command program when
    the updater is started by itself. The first system's updater had a lock of its own; the tree's one lock
    stands in its place.
    Each game is fetched and checked whole before its results file is touched, and its result is printed as
    soon as it is done: a game that was completed stands, and stays reported, if a later game fails.
    Returns 0. Raises Refused, Stop or VerifyFail as update_game does; a game after the one that failed is not
    worked."""
    check_constants()
    if pause < MIN_PAUSE_SECONDS:
        raise Refused(f"--pause must be at least {MIN_PAUSE_SECONDS}")
    today = today or date.today()
    fetcher = (fetcher_factory or (lambda: BrowserFetcher(browser, pause)))()
    try:
        for g in games:
            say_result(update_game(root, g, fetcher, months_back, today))
    finally:
        getattr(fetcher, "close", lambda: None)()
    return 0


def main(argv, root: Path) -> int:
    """The command line of Run_Results_Updater.bat.

    argv: what the owner typed after the command, for example ["--games", "OZLOTTO"].
    root: the tree the launcher lies in; only its source_data is written.
    Returns the exit code: 0 done (or nothing new); 1 a check failed; 2 STOP; 3 refused."""
    p = argparse.ArgumentParser(prog="Run_Results_Updater.bat",
                                description=f"Fetch new official results into this tree (updater v{TOOL_VERSION})")
    p.add_argument("--games", default=",".join(GAMES))
    p.add_argument("--months-back", type=int, default=DEFAULT_MONTHS_BACK,
                   help=f"the least number of previous months to check besides the current one (0..{MAX_MONTHS_BACK}); "
                        "a tree that is further behind is caught up however far back it is")
    p.add_argument("--browser", choices=("chrome", "firefox"), default="chrome")
    p.add_argument("--pause", type=float, default=MIN_PAUSE_SECONDS)
    a = p.parse_args(argv)
    try:
        games = [g.strip().upper() for g in a.games.split(",") if g.strip()]
        if not games or any(g not in ERAS for g in games):
            raise Refused("games must be POWERBALL and/or OZLOTTO")
        return cmd_update(Path(root), games, a.months_back, a.browser, a.pause)
    except Refused as exc:
        print(f"[MASTER] REFUSED: {exc}", file=sys.stderr); return 3
    except Stop as exc:
        print(f"[MASTER] STOP: {exc}", file=sys.stderr); return 2
    except VerifyFail as exc:
        print(f"[MASTER] VERIFY FAIL: {exc}", file=sys.stderr); return 1
    except OSError as exc:
        print(f"[MASTER] FILE ERROR: {exc} (is a file open in another program?)", file=sys.stderr); return 1
