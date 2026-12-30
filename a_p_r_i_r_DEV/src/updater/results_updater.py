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
      - neither, and no trace that the tree has held the game before: a first fill. The whole history is fetched
        from the game's first draw and accepted as version 1 of the ledger (action INIT), written create-only;
      - anything else (a pair that is not accepted, one of the two without the other, or neither with a trace of
        an earlier history: an earlier accepted results file kept here, any file of the game's research or
        reports, a method's results folder): a repair (the integrated design, S2 v0.5, RAT-163). The whole
        history is fetched again from the game's first draw. If a credible results file is held (by itself a
        valid series from the game's first draw), every draw of it is compared with what was fetched, and a
        missing or differing draw STOPS before anything is replaced; one that agrees is accepted with any newer
        draws. The ledger is continued with one REPAIR line if its last line is sound, and otherwise written
        afresh at version 1. The run says what it found and what it compared with (warning W1);
      - a link, a junction or an unreadable path where one of the files or one of the folders should be: a true
        stop. Nothing is fetched, repaired or deleted.
    It keeps the newest five earlier accepted results files of a game and the newest download; it removes the
    older ones, and a results file or ledger left half-written by an interrupted update, when a line of that game
    is accepted (S2 v0.5 section 6); only its own files, each by its whole name, and a file it cannot remove is
    said and left, never failing the update.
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
    coverage, the first fill) is in the project's own style. The check that the ledger's last line is a whole
    line naming the results file is not written here: it is the research engine's reader's
    (research.reader.accepted_last_line), so that the updater and everything that reads the accepted results
    apply one and the same check (the build review's R157-B01).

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
    research.reader          LEDGER_COLUMNS, LedgerFault, accepted_last_line, sound_last_line, WHERE_TO_READ:
                             the ledger's columns and the one check of its last line, shared with the reader
                             (its structural part alone decides whether a repair continues a ledger)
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
from research.reader import (LEDGER_COLUMNS, WHERE_TO_READ, LedgerFault, ResultsRefused, accepted_last_line,
                             check_results_bytes, sound_last_line)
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
# The games, in the order they are worked when none is named.
GAMES = ("POWERBALL", "OZLOTTO")
# The results file has seven columns of main numbers (Drawn_1 to Drawn_7): header, validate_draw and
# from_csv_bytes below are written for exactly that. It is part of the file's form, not a definition of a game,
# so it is written here; the master file's MAIN barrel must say the same (era_of refuses otherwise).
MAIN_NUMBERS = 7
# The name of the main barrel in the master file of game definitions.
MAIN_BARREL = "MAIN"
# What the ledger's column "action" says of a line: a first fill, an update that added draws, one that added none,
# a repair (the whole history fetched again and accepted after a lost or damaged results file or ledger).
ACTION_INIT, ACTION_UPDATE, ACTION_NO_CHANGE, ACTION_REPAIR = "INIT", "UPDATE", "NO_CHANGE", "REPAIR"
# How the updater's own files are named: a results file being written is "<results file>.part-<process number>";
# a backup of a results file is "<GAME>_master_draws_..."; a grab is "<GAME>_grab_draws_...".
TEMPORARY_MARK = ".part-"
BACKUP_MARK = "_master_draws_"
GRAB_MARK = "_grab_draws_"
# What comes before the UTC time in the name of a backup or a grab: "..._as_at_20270120_093015Z.csv".
AS_AT_MARK = "_as_at_"
# The whole names the updater gives its own files beside the results (S2 v0.5 section 6; the reviewer's B1-B05):
# a file being written, "<results file or ledger>.part-<process number>"; a backup, "<GAME>_master_draws_<first>-
# <last>_as_at_<yyyymmdd_hhmmss>Z.csv"; a grab, the same with "_grab_draws_" and "none" for an empty span. Only a
# file whose whole name has its form is the updater's own, to be tidied; anything else is left alone.
TEMPORARY_FORM = r"\d+"
SPAN_FORM, AS_AT_FORM = r"\d+-\d+", r"\d{8}_\d{6}Z\.csv"
# How many earlier accepted results files of a game are kept (the one number REQ-07 left to the design).
EARLIER_KEPT = 5
# What kind_of says lies at a path.
ABSENT, FILE, FOLDER = "absent", "file", "folder"
# What a tree holds for a game (Store.condition): an accepted pair; a credible results file without an accepted
# pair (a repair that compares it); a trace of an earlier history but no credible file (a repair with nothing to
# compare first); nothing at all. And what an update of it is called when it starts.
PAIR, REPAIR_HELD, REPAIR_NOTHING_HELD, EMPTY = ("an accepted results file and ledger", "a credible results file",
                                                 "a trace of an earlier history", "nothing")
FIRST_FILL, CATCH_UP, ORDINARY, REPAIR = "FIRST FILL", "CATCH-UP", "UPDATE", "REPAIR"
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


def names_if_folder(path: Path) -> list[str] | None:
    """The names in the folder at a path, sorted, or None if nothing lies there; for example [] for an empty
    folder and ["backups", "grabs", "POWERBALL_results_master.csv", ...] for source_data.
    A folder the updater relies on must be a real folder whose content can be seen (RAT-157 section 2.1): raises
    VerifyFail if a file lies where the folder must be, for a link, a junction or a path that cannot be examined
    (kind_of), and for a folder that cannot be listed (names_in)."""
    kind = kind_of(path)
    if kind == FILE:
        raise VerifyFail(f"{path} is a file where a folder of the tree must be. Nothing was fetched or changed. "
                         "Find out how it came to be there before running again.")
    return names_in(path) if kind == FOLDER else None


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
    row: {column: value}; columns not given are left empty. Each value is written as ledger_text gives it, so
    that the ledger stays one line of ASCII a row whatever a note holds (a path, a fault's words)."""
    line = io.StringIO()
    w = csv.DictWriter(line, fieldnames=LEDGER_COLUMNS, lineterminator="\r\n")
    if with_header:
        w.writeheader()
    w.writerow({k: ledger_text(str(row.get(k, ""))) for k in LEDGER_COLUMNS})
    return line.getvalue().encode("ascii")


def ledger_text(text: str) -> str:
    """Text as it goes into a ledger: one line of ASCII, any other character written as its escape (for example
    "\\xe9"), so that a ledger stays ASCII text (RAT-142 rule 5) whatever a folder's name or a fault holds."""
    return " ".join(text.split()).encode("ascii", "backslashreplace").decode("ascii")


def read_file(path: Path) -> bytes:
    """The bytes of a file that kind_of has found to be an ordinary file. Raises VerifyFail if they cannot be
    read (the disk, permissions): such a file is never taken as missing or as damaged."""
    try:
        return path.read_bytes()
    except OSError as fault:
        raise VerifyFail(f"{path} cannot be read ({type(fault).__name__}: {fault}). Nothing was fetched or "
                         "changed. Find out why (the drive, the file's permissions) before running again.") from None


# ---------------------------------------------------------------------------
# Ledger and master
# ---------------------------------------------------------------------------
@dataclass(frozen=True)
class Condition:
    """What a tree holds for a game, as Store.condition found it.

    kind: PAIR, REPAIR_HELD, REPAIR_NOTHING_HELD or EMPTY.  draws: the accepted draws (PAIR) or the credible held
    draws (REPAIR_HELD); [] otherwise.  data: the results file's bytes for those two; b"" otherwise.  last: the
    ledger's last line for PAIR; None otherwise.  found: for a repair, what was found, in plain words, for
    example "the ledger is missing"; "" otherwise.  ledger_raw: the ledger's bytes as read then, or None if
    there was no ledger (a repair decides from them whether the ledger can be continued, before it writes).
    """
    kind: str
    draws: list
    data: bytes
    last: dict | None
    found: str
    ledger_raw: bytes | None = None


def credible_draws(game: str, data: bytes) -> list | None:
    """The draws of a results file's bytes if the file is credible: by itself a valid series from the game's
    first draw, by this program's own checks (from_csv_bytes, validate_series). None if it is not; a file that
    is not credible is treated as missing, never compared with, and never a reason to pass the conflict STOP.
    For example [Draw("POWERBALL", 1144, ...), ...]."""
    try:
        draws = from_csv_bytes(game, data)
        validate_series(game, draws)
    except (VerifyFail, UnicodeDecodeError):
        return None
    return draws


def time_in_name(name: str) -> str:
    """The UTC time a backup's or a grab's name carries, as text that sorts in time order, for example
    "20270120_093015Z" for "POWERBALL_grab_draws_1590-1601_as_at_20270120_093015Z.csv"; "" if it has none."""
    return name.rsplit(AS_AT_MARK, 1)[1].removesuffix(".csv") if AS_AT_MARK in name else ""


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

    def own_files(self, folder: Path, form: str) -> list[Path]:
        """The updater's own files in a folder: each ordinary file whose whole name has the form given (a regular
        expression), sorted by name ([] if the folder is not there). A name of another form, or of this form but
        not an ordinary file (a folder, a link), is not the updater's own and is left alone. Raises VerifyFail
        if the folder cannot be examined or listed (names_if_folder)."""
        found = []
        for name in names_if_folder(folder) or []:
            if re.fullmatch(form, name):
                try:
                    if stat.S_ISREG(os.lstat(folder / name).st_mode):
                        found.append(folder / name)
                except OSError:
                    pass                            # not known to be an ordinary file: left alone
        return found

    def temporary_leftovers(self) -> list[Path]:
        """The results file and ledger of this game whose writing was interrupted: every ordinary file named
        "<results file or ledger>.part-<process number>" in source_data, sorted ([] if there is none)."""
        return self.own_files(self.dir, rf"(?:{re.escape(self.master.name)}|{re.escape(self.ledger.name)})"
                                        rf"{re.escape(TEMPORARY_MARK)}{TEMPORARY_FORM}")

    def research_folder(self) -> Path | None:
        """The game's research folder, <tree>/results/research/<GAME>, or None if it is not there.
        Every folder on the way down to it that is there (results, results/research, the game's own) must be a
        real folder that can be listed: raises VerifyFail otherwise (names_if_folder). Nothing below the game's
        folder is looked at here."""
        folder = self.root
        for part in (*Path(RESEARCH_FOLDER).parts, self.game):
            folder = folder / part
            if names_if_folder(folder) is None:
                return None
        return folder

    def signs_of_earlier_history(self) -> list[Path]:
        """The signs that this tree has held this game before, looked for by existence only (nothing is opened):
        the updater's own backup of an earlier results file; any file of the game's research or reports, or a
        method's results folder. At most one of each is given, the first in sorted order; [] if there is none.
        A grab is not a sign: one is written before anything is accepted, so a first fill that failed leaves
        one, and running again must be allowed. Nor is a half-written results file (".part-"): it shows only
        that a write was interrupted, so an interrupted first fill is a first fill again (S2 v0.5 section 2).
        Raises VerifyFail on a link, a junction or anything unreadable on the way (kind_of, names_in), and if
        something named as a backup of this game's results file is not an ordinary file: what is to count as
        evidence of an earlier history must be what its name says."""
        backups = [self.backups / name for name in names_if_folder(self.backups) or []
                   if name.startswith(self.game + BACKUP_MARK)]
        for path in backups:
            if kind_of(path) != FILE:
                raise VerifyFail(f"{path} is a folder where only the updater's backup of a results file could "
                                 "be. Nothing was fetched or changed. Find out how it came to be there.")
        signs = backups[:1]
        research = self.research_folder()
        found = first_sign_under(research) if research is not None else None
        return signs + ([found] if found is not None else [])

    def condition(self) -> "Condition":
        """What this tree holds for this game, read before anything is fetched (the integrated design, S2 v0.5
        section 2, RAT-163). The first of these that fits decides:
          - a link, a junction, a hard link, a folder where a file should be, or a path that cannot be read, at
            either file or one of the folders the updater names: a true stop (VerifyFail), as today; nothing is
            fetched, written, repaired or deleted;
          - a results file and a ledger that pass today's whole verification together: PAIR, the ordinary update;
          - a credible results file (by itself a valid series from the game's first draw, by this program's own
            checks) without an accepted pair (the ledger missing, cut short, not a ledger, or naming other
            bytes): REPAIR_HELD, a repair that compares every held draw first;
          - no credible results file (none, or one that is not credible), and a trace of an earlier history (a
            ledger; the results file that is not credible; the signs of signs_of_earlier_history):
            REPAIR_NOTHING_HELD, a repair with nothing held to compare first;
          - nothing at all, and no trace: EMPTY, the first fill.
        Returns the Condition, for example Condition(REPAIR_HELD, [Draw(...), ...], b"Draw_Number,...", None,
        "the ledger is missing"). Raises VerifyFail for a true stop."""
        folder_there = names_if_folder(self.dir) is not None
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
                names_if_folder(folder)
        self.research_folder()
        master_there, ledger_there = kinds[self.master] == FILE, kinds[self.ledger] == FILE
        data = read_file(self.master) if master_there else b""          # both read before anything is decided
        ledger_raw = read_file(self.ledger) if ledger_there else None
        if master_there and ledger_there:
            try:
                draws, last = self.verify_pair(data, ledger_raw)
                return Condition(PAIR, draws, data, last, "", ledger_raw)
            except VerifyFail as fault:
                why = f"the results file and its ledger are not an accepted pair ({fault})"
        elif master_there:
            why = "the ledger is missing"
        elif ledger_there:
            why = "the results file is missing"
        else:
            why = "the results file and its ledger are both missing"
        if master_there:
            draws = credible_draws(self.game, data)
            if draws is not None:
                return Condition(REPAIR_HELD, draws, data, None, why, ledger_raw)
            why += "; the results file is not a valid series from the game's first draw, so it is not credible"
        if master_there or ledger_there:
            return Condition(REPAIR_NOTHING_HELD, [], b"", None, why, ledger_raw)
        signs = self.signs_of_earlier_history()
        if signs:
            return Condition(REPAIR_NOTHING_HELD, [], b"", None,
                             f"{why}, but the tree has held this game before (found: "
                             f"{', '.join(str(sign.relative_to(self.root)) for sign in signs)})")
        return Condition(EMPTY, [], b"", None, "")

    def earlier_accepted_files(self) -> list[Path]:
        """The earlier accepted results files of this game the updater keeps (an ordinary file whose whole name is
        that of its backup of a results file), newest first by the UTC time in its name, for example
        [<tree>/source_data/backups/POWERBALL_master_draws_1144-1600_as_at_20270120_093015Z.csv, ...]."""
        found = self.own_files(self.backups, rf"{re.escape(self.game + BACKUP_MARK)}{SPAN_FORM}"
                                             rf"{re.escape(AS_AT_MARK)}{AS_AT_FORM}")
        return sorted(found, key=lambda path: time_in_name(path.name), reverse=True)

    def downloads(self) -> list[Path]:
        """The downloads (grabs) of this game (an ordinary file whose whole name is that of a grab), newest first
        by the UTC time in their names."""
        found = self.own_files(self.grabs, rf"{re.escape(self.game + GRAB_MARK)}(?:{SPAN_FORM}|none)"
                                           rf"{re.escape(AS_AT_MARK)}{AS_AT_FORM}")
        return sorted(found, key=lambda path: time_in_name(path.name), reverse=True)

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
        self.append_line(ledger_line(row))

    def append_line(self, line: bytes) -> None:
        """Add one ledger line already formed (ledger_line) to the end of the ledger that is there, durably.
        Raises VerifyFail if there is no ledger."""
        if kind_of(self.ledger) != FILE:
            raise VerifyFail(f"{self.ledger.name} is not there to be added to. Nothing was added.")
        with self.ledger.open("ab") as fh:
            fh.write(line)
            fh.flush()
            os.fsync(fh.fileno())

    def load_verified_master(self, read_back: bool = False) -> tuple[list[Draw], bytes, dict]:
        """Read the results file and its ledger and check them as a pair.

        read_back: True when this run has just written to the pair and is reading it back; the message of a
        failure then says so, and does not say that nothing was changed.
        The ledger's last line must be a whole line that names the results file: its exact columns, its line
        ending, its version, its SHA-256 equal to the file's, its first draw, last draw and count equal to the
        file's (verify_pair). Earlier ledger lines are not examined again, and nothing is repaired here.
        Returns (the draws, the file's bytes, the ledger's last line), for example ([Draw("POWERBALL", 1144,
        ...), ...], b"Draw_Number,...", {"version": "9", "action": "UPDATE", ...}). Raises VerifyFail on any
        disagreement, and if either file is not there or cannot be read (Store.condition finds these first,
        before anything is fetched)."""
        unchanged = ("This run has just written to these files and is reading them back: keep them as they are."
                     if read_back else "Nothing was fetched or changed.")
        for path in (self.master, self.ledger):
            if kind_of(path) != FILE:
                raise VerifyFail(f"{path.name} is not there to be verified. {unchanged}")
        data = read_file(self.master)
        try:
            draws, last = self.verify_pair(data, read_file(self.ledger))
        except VerifyFail as fault:
            raise VerifyFail(f"{fault}. {unchanged} The next run of the updater repairs the pair: it fetches the "
                             f"whole history again and compares it first (see {WHERE_TO_READ}).") from None
        return draws, data, last

    def verify_pair(self, data: bytes, ledger_raw: bytes) -> tuple[list[Draw], dict]:
        """Check a results file's bytes and its ledger's bytes, already read, as an accepted pair: the one check
        of acceptance the engine's reader shares (research.reader.accepted_last_line, then check_results_bytes:
        the ledger's last line whole and naming these bytes, and the file ASCII text whose draw numbers run in
        their plain form from the game's first), then this program's own check of every draw (from_csv_bytes,
        validate_series). Returns (the draws, the ledger's last line). Raises VerifyFail, saying what was found;
        a file that is not ASCII text is refused here, never left to fail as an error later."""
        try:
            last = accepted_last_line(ledger_raw, data)
        except LedgerFault as fault:
            raise VerifyFail(f"{self.ledger.name}: {fault}") from None
        try:
            check_results_bytes(data, self.game, self.master.name)
        except ResultsRefused as fault:
            raise VerifyFail(str(fault)) from None
        draws = from_csv_bytes(self.game, data)
        validate_series(self.game, draws)
        return draws, last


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


def check_coverage(game: str, master: list[Draw], grab: list[Draw], start: date, today: date, kept: str,
                   whole: str = "a first fill") -> None:
    """The three checks that nothing is missing from what was fetched (RAT-157 section 2.3), made straight after
    the grab is written and before anything is accepted. The gap check before them has shown that the draw
    numbers fetched run upward by one.

    master: the accepted draws ([] for a first fill).  grab: the draws fetched, in order.  start, today: the
    dates asked for.  kept: the grab's file name, for the messages.  whole: what a fetch of the whole history is
    for, in the message of check 1 ("a first fill", or "a repair").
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
        raise Stop(f"{game}: {whole} must begin at draw {ERAS[game].first_draw} ({ERAS[game].first_date}), "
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
    st.load_verified_master(read_back=True)
    return {"game": game, "mode": FIRST_FILL, "checked": 0, "added": len(grab),
            "added_range": f"{grab[0].number}..{grab[-1].number}", "warnings": warns, "grab": grab_name,
            "master_sha256": digest}


def repair(st: Store, condition: Condition, grab: list[Draw], grab_name: str, grab_sha: str, stamp: str) -> dict:
    """Accept a whole fetched history again after a game's results file or ledger was lost or damaged (the
    integrated design, S2 v0.5 section 4, RAT-163).

    st: the game in the tree.  condition: Store.condition's finding, REPAIR_HELD or REPAIR_NOTHING_HELD.
    grab: the draws fetched, already shown to begin at the game's first draw, to run upward by one and to reach
    the newest draw due.  grab_name, grab_sha: the download's file and SHA-256.  stamp: its UTC time.
    1. A held credible file: each of its draws must be among those fetched and equal to it; a missing or
       differing draw STOPS (VerifyFail, conflict_words) and nothing is replaced.
    2. The results file: a held file with nothing new, already in the standard form, is left as it is; a held
       file with new draws, or whose agreeing draws are written in another form (a leading zero, a space), is
       first kept as an earlier accepted file, then replaced by the standard bytes of the history fetched;
       otherwise the file is written (a file that was not credible is replaced and not kept).
    3. The ledger, action REPAIR: continued with one line if its last line, as read before anything was
       fetched, is sound (sound_last_line); created if missing; otherwise replaced, at version 1. No earlier line
       is rewritten or made up. Whether it is continued, and the line itself, are settled before anything is
       written.
    4. The pair is read back and verified, as for any update.
    Returns, for example, {"game": "POWERBALL", "mode": "REPAIR", "checked": 450, "added": 1, "added_range":
    "1594..1594", "warnings": [], "grab": "<file name>", "backup": "<file name>" or None, "version": 58,
    "repair_warning": "POWERBALL: RESULTS REPAIRED (W1). ..."}."""
    game = st.game
    warns = validate_series(game, grab)
    fetched = {d.number: d for d in grab}
    held = condition.draws
    if condition.kind == REPAIR_HELD:
        differing = [d for d in held if fetched.get(d.number) != d]
        if differing:
            raise VerifyFail(conflict_words(game, differing, fetched, grab_name))
    new = grab[len(held):]
    data = to_csv_bytes(game, grab)
    held_kept = condition.kind == REPAIR_HELD and not new and condition.data == data
    backup = (st.backups / f"{game}{BACKUP_MARK}{held[0].number}-{held[-1].number}{AS_AT_MARK}{stamp}.csv"
              if condition.kind == REPAIR_HELD and not held_kept else None)
    basis = (f"the results file found without a sound ledger: all {len(held)} of its draws agreed with the official "
             f"history fetched now" if condition.kind == REPAIR_HELD else compared_with_earlier(st, grab))
    ledger_raw = condition.ledger_raw
    version, continued = 1, False
    if ledger_raw is not None:
        try:
            version, continued = int(sound_last_line(ledger_raw)["version"]) + 1, True
        except LedgerFault:
            pass
    replaced = ledger_raw is not None and not continued
    ledger_words = ("the old ledger could not be continued and was replaced: its earlier lines are not kept"
                    if replaced else "the ledger was missing: it starts again at version 1, and its earlier lines are "
                    "not available" if ledger_raw is None else "")
    form_words = ("the results file held was written again in the standard form"
                  if condition.kind == REPAIR_HELD and not new and not held_kept else "")
    row = {"version": version, "utc": datetime.now(timezone.utc).isoformat(), "action": ACTION_REPAIR,
           "master_sha256": sha(data), "first_draw": grab[0].number, "last_draw": grab[-1].number,
           "draw_count": len(grab), "added_count": len(new), "added_first": new[0].number if new else "",
           "added_last": new[-1].number if new else "", "grab_file": grab_name, "grab_sha256": grab_sha,
           "backup_file": backup.name if backup else "",
           "backup_sha256": sha(condition.data) if backup else "", "tool_version": TOOL_VERSION,
           "tool_sha256": tool_sha(),
           "note": f"repaired: {condition.found}; compared with {basis}"
                   + "".join(f"; {words}" for words in (ledger_words, form_words) if words)
                   + f"; {len(warns)} date warnings"}
    line = ledger_line(row, with_header=not continued)      # formed before anything is written
    if backup is not None:
        write_new(backup, condition.data)
    if not held_kept:
        if kind_of(st.master) == FILE:
            replace_atomically(st.master, data)
        else:
            write_new(st.master, data)
    if continued:
        st.append_line(line)
    elif replaced:
        replace_atomically(st.ledger, line)
    else:
        try:
            write_new(st.ledger, line)
        except FileExistsError:
            raise VerifyFail(f"{st.ledger} appeared while the repair was being made; nothing was added to it. The "
                             f"results file {st.master.name} was written and has no ledger line: run again, and "
                             "the repair is made again.") from None
    st.load_verified_master(read_back=True)
    warning = (f"{game}: RESULTS REPAIRED (W1). Found: {condition.found}. The whole history was fetched again "
               f"from the official source and accepted as ledger version {version}"
               + "".join(f" ({words})" for words in (ledger_words, form_words) if words)
               + f". Compared with {basis}"
               + (f"; new draws {new[0].number}..{new[-1].number}" if new and condition.kind == REPAIR_HELD else "")
               + ". The research job checks its stored work against the accepted results at its next run.")
    return {"game": game, "mode": REPAIR, "checked": len(held), "added": len(new),
            "added_range": f"{new[0].number}..{new[-1].number}" if new else None, "warnings": warns,
            "grab": grab_name, "backup": backup.name if backup else None, "version": version,
            "repair_warning": warning}


def conflict_words(game: str, differing: list[Draw], fetched: dict, grab_name: str) -> str:
    """The message of a conflict, found by an ordinary update or by a repair: each held draw that is missing
    from, or differs from, the official history fetched now (held value and fetched value), what it is not
    proof of, and the choices (S2 v0.5 section 5).
    For example "POWERBALL: 1 held draw(s) disagree with the official history fetched now:
    draw 1590: held 1590,2026-11-05,...; fetched 1590,2026-11-05,..."."""
    shown = []
    for d in differing[:MOST_NAMED]:
        other = fetched.get(d.number)
        shown.append(f"draw {d.number}: held {row_text(d)}; " + (f"fetched {row_text(other)}" if other
                                                                 else "not among the draws fetched"))
    more = f"; and {len(differing) - MOST_NAMED} more" if len(differing) > MOST_NAMED else ""
    return (f"{game}: {len(differing)} held draw(s) disagree with the official history fetched now: "
            f"{'; '.join(shown)}{more}. This is not proof that the official results changed. Nothing was "
            f"replaced; the download is kept as {grab_name}. Your choices: wait and run again; or, if you decide "
            "the website is right, delete or move away the results file (the next run fetches the whole history "
            "and compares it with the earlier accepted files kept); or, for a PROD whose official results really "
            "changed, start a fresh tree.")


def row_text(d: Draw) -> str:
    """One draw as its line in a results file, for a message, for example "1590,2026-11-05,3,9,...,14"."""
    return ",".join(str(x) for x in (d.number, d.day, *d.main, *d.secondary))


def compared_with_earlier(st: Store, grab: list[Draw]) -> str:
    """What a repair with nothing held compares the fetched history with, in plain words: the newest credible
    earlier accepted results file kept (never a download), over the draws it holds.

    Returns for example "POWERBALL_master_draws_1144-1600_as_at_20270120_093015Z.csv, the newest credible earlier
    accepted results file kept, over its draws 1144..1600: none of the compared draws differs; draws 1601..1602
    could not be compared (after that file's last draw)"; "no credible earlier accepted results file was available
    (2 kept, none of them readable as a valid series)"; or "no earlier accepted results file, as none was kept"."""
    fetched = {d.number: d for d in grab}
    kept = st.earlier_accepted_files()
    for path in kept:
        try:
            draws = credible_draws(st.game, path.read_bytes())
        except OSError:
            draws = None
        if not draws:
            continue
        differing = [d.number for d in draws if fetched.get(d.number) != d]
        text = (f"{path.name}, the newest credible earlier accepted results file kept, over its draws "
                f"{draws[0].number}..{draws[-1].number}: "
                + (f"{len(differing)} draw(s) differ: {named(differing)}" if differing
                   else "none of the compared draws differs"))
        if grab[-1].number > draws[-1].number:
            text += (f"; draws {draws[-1].number + 1}..{grab[-1].number} could not be compared (after that file's "
                     "last draw)")
        return text
    if kept:
        return (f"no credible earlier accepted results file was available ({len(kept)} kept, none of them readable as "
                f"a valid series)")
    return "no earlier accepted results file, as none was kept"


def tidy_older(find, what: str) -> list[str]:
    """Remove the updater's own older files of one kind (remove_older), and say so; never fails a run (S2 v0.5
    section 6). find: gives the files to remove (a folder that cannot be listed raises VerifyFail, which is said
    and left: nothing of that kind is removed, and it is looked for again next time)."""
    try:
        paths = find()
    except VerifyFail as fault:
        return [f"[MASTER] {what}s could not be looked for ({fault}); none was removed, and they are looked for "
                "again next time"]
    return remove_older(paths, what)


def remove_older(paths: list[Path], what: str) -> list[str]:
    """Remove the updater's own older files of a game, and say so: one line each, for example
    "[MASTER] removed an older download: POWERBALL_grab_draws_...csv". A file that cannot be removed (open in
    another program) is left and said, and is tried again next time; it never fails a run."""
    said = []
    for path in paths:
        try:
            path.unlink()
            said.append(f"[MASTER] removed {what}: {path.name}")
        except OSError as fault:
            said.append(f"[MASTER] {what} could not be removed ({type(fault).__name__}: {fault}); it is left, and "
                        f"tried again next time: {path.name}")
    return said


def accepted(st: Store, result: dict) -> dict:
    """The tidying after a line of a game is accepted (S2 v0.5 section 6), under the tree's lock: the earlier
    accepted results files beyond the newest EARLIER_KEPT, and every results file or ledger left half-written by
    an interrupted update, each only by its whole name (Store.own_files), are removed. What cannot be removed or
    looked for is said and left, and never fails the update that was accepted. result: what the update returned;
    the lines said are added to it under "tidied". Returns result."""
    tidied = tidy_older(lambda: st.earlier_accepted_files()[EARLIER_KEPT:], "an older earlier accepted results file")
    tidied += tidy_older(st.temporary_leftovers, "a file left half-written by an interrupted update")
    result["tidied"] = tidied
    return result


def update_game(root: Path, game: str, fetcher, months_back: int, today: date) -> dict:
    """Update one game's results file in a tree, or fill it for the first time.

    root: the tree.  fetcher: gives the draws the source shows for a game and two dates (fetch(game, a, b)).
    months_back, today: the least overlap asked for (month_window) and the last date asked for.
    The tree's condition is read first (Store.condition): a pair that is not accepted is repaired (repair).
    With accepted results the dates asked for run from the earlier
    of the usual start and the last accepted draw's date, never before the game's first date; with none, from
    the game's first date. What was fetched is kept as a grab; then the three checks of coverage are made
    (check_coverage). For an update every fetched draw the tree already holds must equal the tree's and the
    draws beyond the tree's last must follow it with no gap; then either one NO_CHANGE line is added to the
    ledger, or the old file is kept as a backup, the new file is put in place, one UPDATE line is added and the
    file is read back and checked. A first fill is first_fill's.
    Returns, for example, {"game": "POWERBALL", "mode": "UPDATE", "checked": 20, "added": 2, "added_range":
    "1601..1602", "warnings": [], "grab": "<file name>", "backup": "<file name>"}.
    Raises Refused (a last accepted draw dated after today), Stop (the searches disagree; a gap in what was
    fetched; a draw that must be there was not returned) or VerifyFail (a path that cannot be relied on; a
    fetched draw disagrees with one held, conflict_words; new draws not consecutive)."""
    st = Store(root, game)
    e = ERAS[game]
    usual_start, _ = month_window(today, months_back)
    master, mode, start = [], FIRST_FILL, e.first_date
    condition = st.condition()
    if condition.kind in (REPAIR_HELD, REPAIR_NOTHING_HELD):
        mode = REPAIR
    if condition.kind == PAIR:
        master, master_bytes, last = condition.draws, condition.data, condition.last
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
        f"{condition.found}; fetching the whole history again from draw {e.first_draw} ({e.first_date}) {searches}"
        if mode == REPAIR else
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
    for line in tidy_older(lambda: st.downloads()[1:], "an older download"):
        print(line)
    check_coverage(game, master, grab, start, today, grab_path.name, "a repair" if mode == REPAIR else "a first fill")
    if mode == FIRST_FILL:
        return accepted(st, first_fill(st, grab, grab_path.name, grab_sha))
    if mode == REPAIR:
        return accepted(st, repair(st, condition, grab, grab_path.name, grab_sha, stamp))
    by_no = {d.number: d for d in master}
    overlap = [d for d in grab if d.number in by_no]
    bad = [by_no[d.number] for d in overlap if by_no[d.number] != d]
    if bad:
        raise VerifyFail(conflict_words(game, bad, {d.number: d for d in grab}, grab_path.name))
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
        st.load_verified_master(read_back=True)
        return accepted(st, {"game": game, "mode": mode, "checked": len(overlap), "added": 0, "warnings": warns,
                             "grab": grab_path.name})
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
    st.load_verified_master(read_back=True)
    return accepted(st, {"game": game, "mode": mode, "checked": len(overlap), "added": len(new),
                         "added_range": f"{new[0].number}..{new[-1].number}", "warnings": warns,
                         "grab": grab_path.name, "backup": backup.name})


def say_result(r: dict) -> None:
    """Print what an update of one game did, as soon as that game is done; r is what update_game returned. For
    example "[MASTER] POWERBALL: checked 20 overlapping draws (all matched), added 2 (1601..1602), warnings 0",
    or for a first fill "[MASTER] POWERBALL: FIRST FILL done: draws 1144..1594 (451 draws), no earlier results
    to compare, warnings 0" and the new results file's SHA-256; then each warning and the files kept."""
    if r["mode"] == FIRST_FILL:
        print(f"[MASTER] {r['game']}: {FIRST_FILL} done: draws {r['added_range']} ({r['added']} draws), no earlier "
              f"results to compare, warnings {len(r['warnings'])}")
        print(f"[MASTER]   results file SHA-256: {r['master_sha256']}")
    elif r["mode"] == REPAIR:
        print(f"[MASTER] {r['game']}: REPAIRED: the whole history accepted again as ledger version {r['version']}"
              f", {r['checked']} held draws compared, {r['added']} draws new, warnings {len(r['warnings'])}")
    else:
        print(f"[MASTER] {r['game']}: checked {r['checked']} overlapping draws (all matched), added {r['added']}"
              + (f" ({r['added_range']})" if r.get("added_range") else "") + f", warnings {len(r['warnings'])}")
    for w in r["warnings"]:
        print(f"[MASTER]   warning: {w}")
    print(f"[MASTER]   grab kept: {r['grab']}" + (f"; backup: {r['backup']}" if r.get("backup") else ""))
    for line in r.get("tidied", []):
        print(line)
    if r.get("repair_warning"):
        print(f"[MASTER] WARNING: {r['repair_warning']}")


def cmd_update(root: Path, games: list[str], months_back: int, browser: str, pause: float,
               fetcher_factory=None, today: date | None = None, results: list | None = None) -> int:
    """Update the results files of the named games in a tree, and say what was done.

    root: the tree.  games: for example ["POWERBALL", "OZLOTTO"].  months_back: the least number of previous
    months to ask for besides the current one (a tree that is further behind is reached however far back its
    last accepted draw lies; a tree with no results is filled from the game's first draw).  browser, pause: for
    the real fetcher.  fetcher_factory: makes the fetcher (a test gives one that reads invented pages; left
    out, the real browser is started).  today: the last date asked for (left out, the PC's date).
    results: a list each game's result is added to, so that the caller can say a repair's warning again at its
    end (the research job does); left out, it is said again here, at the end of the run.
    The caller holds the tree's lock (infrastructure/shared/tree_lock.py): the research job, or the command program when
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
    done = [] if results is None else results
    try:
        for g in games:
            done.append(update_game(root, g, fetcher, months_back, today))
            say_result(done[-1])
    finally:
        getattr(fetcher, "close", lambda: None)()
        if results is None:
            for r in done:
                if r.get("repair_warning"):
                    print(f"[MASTER] said again: WARNING: {r['repair_warning']}")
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
