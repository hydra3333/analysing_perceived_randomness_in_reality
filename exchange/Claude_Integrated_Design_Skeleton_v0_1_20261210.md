# The one integrated design: the whole-system skeleton (v0.1, for the reviewer's examination)

10 December 2026, 17:11. Written by the Claude web chat on Fable 5.2 at extra effort: step 4 of the eight
steps, on the owner's GO (entry 942). **This is the skeleton only:** the shared mechanisms, each defined once; what
every command reads and changes; and the map from the requirements. **No detailed section is written until the
reviewer has examined it** (an early check of the whole frame, not approval of a part). Nothing here is built, and
nothing is authorised on any PC. File and command names are the design's proposals, used the same way throughout.

It works from the ratified baseline, `doc/Predictive_Randomness_Integrated_Requirements_Baseline_v1_0.md`
(RAT-160; REQ-01 to REQ-37), and from the code as it stands at main `dbdf8e54`, which was read again for it.

## 0. How to read this, and what is asked of the reviewer

- Section 1: the facts of today's code that the design rests on.
- Section 2: the change in one page.
- Section 3: **the shared mechanisms (M0 to M12), each defined once.** Sections must use them as defined here; if
  a section needs one changed, this skeleton is changed first and every section that uses it is revisited.
- Section 4: the one order of checks at the start of every command.
- Section 5: **the table of every command against every shared mechanism.** Section 6: what each command refuses,
  may leave owed, and how it is recovered.
- Section 7: five sequences that cross mechanisms, walked briefly, to show that the frame holds.
- Section 8: every requirement, REQ-01 to REQ-37, with the mechanism and the section that will meet it.
- Section 9: the sections to be written, in order. Section 10: where the code lives, and what changes once.
- Section 11: **ten open points, each with Claude's lean.** Two of them (O1, O2) would change words of a ratified
  requirement and so need the owner's word if adopted; the skeleton stands as ratified without them.

**Asked of the reviewer:** is any shared mechanism missing, doubled, or carrying two meanings; does any command
read or change something the table does not show; does any requirement lack a home; and your view on O1 to O10.

## 1. Today's code: the facts the design rests on

- **F1. A job already heals most things** (`src/research/research_job.py`). Every job walks each method that is not
  retired from its first missing draw to the draw after the last on file; drops lines the results no longer
  support (each forecast line holds the digest of the history it saw, and says whether its result was already on
  file when it was computed); deletes and remakes a method whose lists cannot be read, do not follow on, or were
  made by other files; makes both OV-1 series again; and remakes everything, both games, when the engine's
  fingerprint is not the one kept beside the results.
- **F2. The job's record is `SCIENCE_IDENTITY.json`, one per game** (`science_identity.py`): the results file's
  last draw, version and SHA-256; the engine's fingerprint; for each method its fingerprint, start and retirement
  draws, how far its lines run, and the size and SHA-256 of each list; both series files. It is **removed as soon
  as a game's results have been read, and written again only when that game's work is done**, so an interrupted
  job leaves none. `differences(stored, now)` already names what differs. The reports refuse unless the record
  agrees with the files.
- **F3. Start and retirement are small files beside each method** (`method_flags.py`). `IN_PLACE_SINCE` is the
  start draw: from which draw the method counts in the second OV-1 series, and nothing else (it never changes a
  list; a method always forecasts the whole history it can). It is written afresh, silently, when missing; with a
  warning when unreadable; anew when the method's fingerprint changes. `I_AM_RETIRED` is one file with a draw per
  game: a game with no draw takes its next draw at its next job; a missing file means not retired; an unreadable
  one means the method is passed over. Nothing reinstates a method.
- **F4. The reports keep their own inventory** (`src/reporting/inventory.py`, `REPORT_INVENTORY.json`, their status
  file): what they were made from, each list's size and SHA-256, which draws are held, whether ALL has given
  complete coverage, which workbooks were asked for, and **which draws are pending after a failure**. Staleness is
  worked out at every run. What they were "made from" includes the tree's role **and its folder path**, so today
  a move makes every held report stale.
- **F5. The updater** (`src/updater/results_updater.py`) keeps every download (`source_data\grabs`) and the results
  file as it was before each update (`source_data\backups`), never writing over one. With a results file and
  ledger it catches up and checks the months asked for; with neither and no trace it does a first fill; with
  neither but a trace (an earlier results file, a leftover, any file of the game's research) **it refuses**; with
  one of the two, or an invalid one, **a check fails**. A website STOP ends fetching for both games in that job.
- **F6. The lock** (`tree_lock.py`) is one file, `records\TREE.lock`, made exclusively and removed by the command
  that made it; its line says what holds it. A job started by another command runs under that command's lock, by
  a key. A command that is killed leaves the lock; only the owner removes it.
- **F7. Fingerprints** (`code_identity.py`): the engine's covers everything under `src` except the methods, the
  updater and the reporting part, which have their own. A change to the engine remakes everything; a change to the
  updater or the reporting part does not. The root launchers and the four environment scripts have a fingerprint
  that the infrastructure's approval vouches for (`deploy/tree_parts.py`). Approval is the `I_AM_INSTALLABLE` marks
  that only `Make_Installable.bat` in DEV writes.
- **F8. Install today** (`deploy/install_tools.py`) runs in DEV and reaches into QA or PROD: it plans the
  difference between two folders, holds back a method whose shared helper would change another method behind its
  back, leaves alone methods DEV does not have, backs up, copies, checks that nothing still differs, and starts
  the target's own job without fetching under its lock. QA and PROD hold no installing code and no record of what
  was installed. The modules it uses need only Python's standard library.
- **F9. Settings** (`settings.py`, `ENVIRONMENT.ini`) name all three trees' folders and backup folders; a tree
  must lie at the folder its settings name. Every launcher refuses plainly, before Python starts, when the
  settings file, `.venv` or the program is missing.
- **F10. Each computed line says where it was computed**, as role and folder (`computed_in`).
- **F11. A backup** (`backup.py`) is the whole tree less `.venv`, the lock and caches, written as `<name>.writing`
  and put in place by a replace; a name already taken gets a number.
- **F12. The dependency script** holds its package list inside itself, allows building from source on the PC named
  3900X only, and upgrades to the latest versions each time. `create_venv.bat` uses the Python on the PC's PATH.

## 2. The change in one page

1. **Three small files are added to a tree's `records` folder, and no others.** The under-way marker (M1) exists
   only while an install or a copy is unfinished, and blocks ordinary commands. The tree's note (M2) holds the
   little that the disk itself cannot show. The installed record (M3) says what software the tree was given.
   Everything else that "it just works" needs is already worked out from the files (F1, F2, F4), and stays so.
2. **The updater repairs a lost or damaged results file or ledger instead of refusing** (M11), noting that the
   game is to be made again in full; the job and the reports do the making.
3. **The job checks each game against its last record before it removes that record** (M4), and tells a lost
   start or retirement from a deliberate change by the tree's note.
4. **Retire and reinstate become commands in every tree** (M6).
5. **A release is a checked ZIP made in DEV, and it installs itself** (M7, M8), with the PC's own Python, for a
   fresh tree and an existing one alike. Copying from a PROD's backup becomes a command of the receiving tree.
   DEV's cross-tree commands go.
6. **One exact package list** travels in every release (M9); the settings file names only its own tree (M10).
7. **The new plumbing lives in a part of its own** ("the upkeep part"), with its own fingerprint, so that later
   changes to it never remake a calculation. The engine changes once, in this release.

## 3. The shared mechanisms, each defined once

### M0. The lock (unchanged)

`records\TREE.lock`, as F6. It means "a command is running here", nothing else. No new meaning is given to it.

### M1. The under-way marker: `records\UNDER_WAY.txt`

It exists **only while an install or a copy has begun and is not verified complete.** A small text file in the
project's "key = value" form, followed by plain instructions: the operation (install or copy), its source (the
release's name and checksum, or the backup's name), its scope, its phase, the PC and the time.

- **Written** by the installer or the copy before its first change (after its checks, the lock and the backup).
  **Removed** by the same operation when it has verified its work. A restore or a fresh tree replaces it.
- **Two phases:** `begun` (changes are being made); `waiting for you` (the operation has paused, released the
  lock, and listed what you must do: rebuild `.venv`; in a fresh tree, also write the settings file).
- **While it exists, no ordinary command starts:** every ordinary launcher looks for it first, before it looks for
  `.venv`, prints the file and refuses; the programs check again at their start (section 4). So the guard works
  when `.venv` is missing, wrong or half rebuilt. The environment scripts, the installer, the copy command and a
  backup are not blocked.
- The same release or backup, run again, continues from it. Another one is refused unless the owner says so.
- If it is deleted by hand, a half-installed existing tree is still caught by the installed record (section 4).

### M2. The tree's note: `records\TREE_NOTE.json`

The only place where one command leaves word for a later job or report run. Missing means empty. Written whole (beside
itself, then put in place), only under the lock. Two fields; neither blocks any command from starting.

| Field | Meaning | Set by, and when | Cleared by, and when |
|---|---|---|---|
| `remake_owed`, per game, in two parts: `calculations`, `reports` | This game's results were repaired: all its calculations and all its reports are to be made again | the updater, **before** it accepts a repaired history (both parts) | `calculations`: the research job, once it has deleted that game's stored lists, series and record. `reports`: the reporting part, once its inventory holds every report and asked-for workbook of that game as pending |
| `on_purpose`, a list | A change made on purpose that the next job must not read as a loss, with its scope: `reinstated` (a method); `data copied` (the games); `software copied` (the methods) | the reinstate command; an install that reinstates; a copy, as it completes | the research job, game by game, when it writes that game's new record |

A note that cannot be read is read as the worst case: both games' remake owed, nothing on purpose; with a warning
(O7). A backup carries the note as it stands.

### M3. The installed record: `records\INSTALLED.json` (QA and PROD; not DEV)

What software this tree was given. Written by the installer, and by a copy of software from a PROD's backup, when
it has verified its work: the release last applied, with its checksum; each part installed and its fingerprint
(engine, updater, reporting part, upkeep part, launchers); each method, its fingerprint and how it came (this
release; an earlier one, held back; left alone, not named by the release; a PROD's backup); and the package list
(M9). **It records what was authorised, never whatever bytes are on the disk.** Ordinary runs check the installed
software against it (section 4). Lost: the installer again, a restore, or a fresh tree. DEV has none: its software
is Git's.

### M4. The job's record, and the check at the start of each game

`SCIENCE_IDENTITY.json`, unchanged in form (F2). New: **the job reads it before removing it** and, where a
readable record for this game exists, compares it with the disk (`differences`):

- **Stored work.** For a method of the same version: a list that differs from the record was changed outside a
  job, and the method is recalculated (W2); a list that is missing is filled as today, without discarding a valid
  one, and the job says so.
- **Start and retirement** (M6), for a method of the same version:

| Row | The record says | The disk says | Read as | What the job does |
|---|---|---|---|---|
| 1 | retired from draw N | no retirement file | lost | W3: quotes N, "not put back", the remedies; the method runs again |
| 2 | not retired | retired | retired since the last job | information |
| 3 | retired from N | retired from another draw | retired again, or edited | information, naming both draws |
| 4 | start draw C | no start file, or unreadable | lost | W3: quotes C, "not put back"; counts in the second series from the draw after the last held; lists kept |
| 5 | start draw C | a start file with another draw | changed by a copy, or by hand | information, naming both draws; the file's draw is used |
| 6 | another version | anything | a new version | information (today's rule) |
| 7 | no entry for the method | no start file | first establishment | information (today's rule) |
| 8 | (no readable record) | anything | not known | nothing inferred; an unreadable start file still warns |

- **`on_purpose` turns rows 1 and 4 into information**, each entry within its own scope and nothing else:
  `reinstated` for that method (row 1); `data copied` for those games (the arriving record is the source tree's,
  while the start and retirement files are this tree's own); `software copied` for those methods. Every other
  check runs as usual.
- The record is then removed and the work goes on as today. The new record is written when the game's work is
  done; that game's `on_purpose` entries are cleared then. The record is quoted, never trusted as this tree's own.

### M5. Work owed: always written somewhere, never in two places

Each kind of owed work has one carrier, which already exists where possible:

| Owed | Its carrier | Finished by |
|---|---|---|
| calculations (lists behind the results; a missing record; an engine marker that differs) | the disk itself (F1) | any research job |
| reports (stale or pending draws; workbooks asked for) | the reports' inventory (F4) | the reporting part |
| a game to be made again after a repair | `remake_owed` (M2), until each part has been handed to the two carriers above | the job, then the reports |
| an install or a copy not finished | the under-way marker (M1) | the same install or copy |
| an update not finished | the updater's own temporary files, cleared safely, as today | the next update |

Retire and reinstate are each one small file written or removed in one step: there is no half state. A reports-only
run reads these carriers, makes what it may, and names the command that finishes the rest.

### M6. Method status

The two small files stay exactly as they are (F3). **One piece of code changes a status,** in the upkeep part:
retire (writes the retirement file with each game's next draw, read from the accepted results; a game with no
results settles at its first job, as today) and reinstate (notes `reinstated`, then removes the retirement file).
Either settles a garbled retirement file. It is used by two commands in every tree, each acting on its own tree
under its lock after a backup, and by the installer (from the release's own copy of the same code), which makes
each named method's status agree with the release. Status is per method (family and variant).

### M7. A release

Made in DEV by one command, which refuses unless the infrastructure is approved as it stands. Three files travel
together in one folder:

- `RELEASE_<PC>_<date>_<time>.zip`: the installer in a top-level folder of its own; the approved software as it
  lies in a tree, with its approval marks; and `RELEASE.json`: its name, where and when it was made, each part's
  fingerprint, **every method with its status (active or retired), whether its software is included or left out**,
  and the package list (M9). No draw numbers, no start or retirement files, no settings, no data.
- `RELEASE_<...>.zip.sha256`: the ZIP's SHA-256, written by DEV.
- **The start file,** `Install_RELEASE_<...>.bat` (O2): a few plain lines written by DEV. It has Windows compute
  the ZIP's SHA-256 and compares it with the `.sha256` file by program; on a difference it refuses. Otherwise it
  starts the PC's Python (the one on PATH, which must be the listed version), which checks every path in the ZIP
  as safe, unpacks it into a new empty folder outside every tree, and runs the installer from there.

### M8. The installer

It runs **with the PC's own Python, never a tree's `.venv`,** using only the standard library and the release's
own code: so it works where there is no tree, and while `.venv` must be rebuilt. In order:

1. Checks each part's approval against its bytes. Checks the target: a folder whose name ends in a role; empty, a
   fresh folder its own marker left, or a tree; not locked; the release it last applied (an older release is
   refused unless the owner says so; when unsure it shows both and asks); its Python and packages (M9).
2. Plans, and shows the plan. A look-only run ends here and writes nothing.
3. Takes the lock; checks again; backs up an existing tree if anything would change; writes the marker, `begun`.
4. **If the target is not ready** (its Python or packages differ from the list in any way; there is no `.venv`;
   in a fresh tree, no settings file yet): puts in the four environment scripts (in a fresh tree also the example
   settings files), sets the marker to `waiting for you`, releases the lock, ends "not finished", and says exactly
   what to do. Run again, it starts from step 1.
5. **Otherwise it installs:** copies what is missing, altered or older; holds back, and names, a method it cannot
   take as it stands; leaves alone, and names, a method the release does not name; makes each named method's
   status agree (M6; a fresh tree receives no retired method); puts the launchers in last; verifies that nothing
   still differs; writes the installed record (M3); removes the marker.
6. Starts the tree's own job without fetching, under its lock (not in a fresh tree, whose first job is the
   owner's ordinary run), and releases the lock.

If it stops after changing anything, the lock stays, as ratified (REQ-20; O1), and so does the marker.

### M9. The package list

One authoritative list: the exact Python version and the exact version of every package, **held inside the
dependency script, as today,** so the four environment scripts carry it and no fifth file is needed. The script
installs exactly the list, ready-made packages only, on every PC, and reports an incomplete result as a failure.
DEV's release command reads the list out strictly, refuses if DEV's own environment does not match it, and writes
it into `RELEASE.json`; the installer compares the target with it and writes it into the installed record; a job
compares the running environment with that record and warns (W6).

### M10. Settings, names and the PC

`ENVIRONMENT.ini` holds this tree's role, backup folder, optional transfer folder, workers, spread, optional
instance word, and the PC it was written for. The root is where the launcher is; the role must match the ending
of the folder's name. No other tree's place appears anywhere. The PC's name is taken from Windows and goes into:
each new computed line (`computed_in` gains the PC beside role and folder; old lines read "PC not recorded");
every ZIP's name; the job log; and a backup's facts (`BACKUP_FACTS.json` at the top of each backup: role, PC,
instance word, when made, the release held, each game's last draw); a ZIP's role is read from its facts, never
from its name. No tree identity exists. Every ZIP is written
under a unique temporary name and put in place by a rename that fails if the name is taken.

### M11. The updater: what it does in each state, and what it keeps

| What the tree holds for a game | Today | In the design |
|---|---|---|
| results file and ledger, both valid | catch-up; a conflict stops | the same |
| nothing, and no trace of the game | first fill | the same; it says "first fill" |
| no results file (or an invalid one), but a trace of the game | refused, or a check fails | **repair:** the whole history is fetched; the warning names the draws that differ from the earlier accepted results files still held, or says nothing was left to compare |
| a valid results file; ledger lost or invalid | a check fails | **repair:** the whole history is fetched and **compared with the held file; a difference STOPS** and replaces nothing; if equal, the ledger is made again |
| a link, a folder in a file's place, a file that cannot be reached or written | a check fails | the same: a true stop |

**One fetch path** serves the first fill and every repair. Every repair, in this order: fetch and validate; write
`remake_owed` for that game (M2); accept the history (a valid ledger is continued with a line marked as a repair; a
lost one is started again with such a line, and no earlier line is invented); warn (W1). An invalid results file
is treated as missing and is not kept. **Keeping:** the last few earlier accepted results files per game; a
download goes when a later update of that game is accepted; one download is kept for an unresolved STOP, and the
next STOP replaces it.

### M12. The warnings

Six kinds, each a numbered line saying the game, the method or file, what was found, what was done, what is left
and the remedy, repeated at the end of the run: **W1** official results repaired or changed; **W2** calculations
made again because they were missing or differed from the record; **W3** a method's start or retirement; **W4**
the reports' coverage or status rebuilt; **W5** work owed and not finished; **W6** software, environment or
settings. A run never ends "clean" over something unsettled.

## 4. The start of every command: one order

Every ordinary command of a tree (research, updater, reports, retire, reinstate) begins the same way. The order
lives in the upkeep part and uses only Python's standard library, so it works in a half-built `.venv`.

0. The launcher: the settings file is there; **no under-way marker** (else it prints it and refuses); `.venv` is
   there; the program is there.
1. The settings are read; the folder's name must end in the role (a refusal). Another PC than the one the
   settings were written for: W6.
2. The Python running must be this tree's own `.venv` (today's check).
3. The under-way marker again (for a program not started by a launcher): refuse.
4. The lock (today's rule).
5. The tree's note is read (M2).
6. **The installed software against the installed record** (QA and PROD): the engine, updater, reporting part,
   upkeep part or launchers differ: STOP before any work is trusted or discarded, naming the installer. A method
   differs or is missing: that method is held (not run, its results kept), W6. No record at all: W6, and the run
   is not clean (O5). In DEV: today's checks (a missing file, an approval that no longer matches).
7. The environment against the record's package list: a difference is W6.
8. The game definitions (today's check). Then the command's own work.

A backup does steps 1, 2 and 4 only: it must work when the tree is in trouble. The copy command does all the steps
but treats its own marker as a continuation. Because the marker is looked for before the software is compared, the
four new environment scripts of a paused install are never seen as altered software: no exemption is needed.

## 5. Every command against every shared mechanism

R reads. W writes. C clears. X is refused by it. "-" does not touch it.

| Command | Lock | Under-way marker | Note: remake owed | Note: on purpose | Installed record | Results file, ledger, kept files | Lists, series, job's record | Start and retirement files | Reports and inventory | `.venv` |
|---|---|---|---|---|---|---|---|---|---|---|
| Research job | takes | X | R; C `calculations` (after deleting that game's stored work) | R; C per game, at the new record | R | through the updater, unless run without fetching | R, W | R; writes a missing start; settles a retirement's missing draw | starts the reporting part | runs in it |
| Results updater | takes, or the job's | X | W (a repair) | - | R | R, W | - | - | - | runs in it |
| Reports | takes, or the job's | X | R: refuses a game whose `calculations` are owed; C `reports` (once pending in its inventory) | - | R | R | R | R | R, W | runs in it |
| Backup | takes | carried; does not refuse | carried | carried | carried | carried | carried | carried | carried | not carried |
| Retire | takes | X | - | - | R (the method must be installed) | R (each game's last draw) | - | W | - | runs in it |
| Reinstate | takes | X | - | W | R | - | - | W (removes) | - | runs in it |
| Copy from a backup | takes | W, then removes | takes the backup's, for the games copied | W | W, if software | W, if data or results alone | W, if data | W, if software | not brought; the inventory's own test decides | R (must match the arriving list; else the same pause as M8) |
| The release's installer | takes | W, then removes | - | W, if it reinstates | W | - | - | W, only through M6 | - | R; never writes |
| Make a release (DEV) | takes | - | - | - | - | - | - | R (each method's status) | - | R (must match the list) |
| Make installable, Who uses (DEV) | as today | - | - | - | - | - | - | - | - | - |
| The environment scripts (the owner) | - | - | - | - | - | - | - | - | - | W |
| Restore, move (the owner, by hand) | nothing running | as restored | as restored | as restored | as restored | as restored | as restored | as restored | as restored | rebuilt |

## 6. What each command refuses, may leave owed, and how it is recovered

| Command | Refuses or stops when | May leave owed | Recovery |
|---|---|---|---|
| Research job | section 4; a results file it cannot read; the true stops | lists behind; reports pending; a remake not yet begun | run it again: it continues (F1) |
| Results updater | section 4; a website STOP or conflict; a link, or a file it cannot reach or write | `remake_owed` after a repair | run the research job |
| Reports | section 4; no current record; a game whose calculations are owed | pending draws, in its inventory | run it again, or the research job |
| Retire, reinstate | section 4; a method that is not installed | the next job's dropping or filling of lines | run the job |
| Copy from a backup | section 4; a backup that fails its checks, is of the wrong role for the scope, or was made while an install or copy was under way; older data or software without the owner's word | the marker, if it stops or pauses; then the tree's own job | the same copy again; or a restore; or a fresh tree |
| The installer | a wrong checksum (the start file, before anything is unpacked); unsafe paths; a part whose approval does not match its bytes; a target that is neither empty nor a tree; a locked tree; an older release without the owner's word; another operation's marker | the marker, if it stops or pauses; then the tree's own job | the same release again; or a restore; or a fresh tree |
| Make a release | infrastructure not approved as it stands; DEV's environment not matching the list | nothing | approve, or put the environment right |

## 7. Five sequences across mechanisms

1. **A results file is deleted; the repair is interrupted twice.** The updater fetches and validates, writes
   `remake_owed`, and power fails before the history is accepted. Next run: no results file, a trace: it repairs
   again; `remake_owed` is already there. Accepted, W1. The job deletes that game's stored work, clears
   `calculations`, recalculates; power fails. Next job: the lists are short; it continues (F1), writes the record,
   and starts the reports: they enter every held report and asked-for workbook as pending, clear `reports`, and
   make them. A failure there leaves them pending in the inventory (F4).
2. **An install finds old packages.** Checks, lock, backup, marker `begun`, four scripts, marker `waiting for
   you`, lock released. A scheduled job starts: its launcher prints the marker and refuses. The owner rebuilds
   `.venv` and runs the same start file: checksum, plan, lock, install, statuses, record written, marker removed,
   the tree's job, lock released.
3. **PROD's data is copied into QA; PROD had retired a method that QA has not.** The copy writes the marker,
   replaces the data, notes `data copied` for both games, removes the marker, starts QA's job. For each game the
   arriving record says "retired from N" and QA has no retirement file: row 1, turned into information because
   `data copied` covers the game. The job fills that method's draws in QA, writes QA's own record, and clears the
   entry for that game.
4. **A retirement file is deleted by accident; later the owner reinstates another method.** Next job, first
   method: row 1, nothing noted: W3, quoting the draw, not put back. Second method: row 1, `reinstated` noted:
   information. Both are filled; the new record shows both active; no later job repeats the warning.
5. **The owner retires a method in PROD alone; DEV's next release carries it as active.** The installer's plan
   shows "reinstate" for it; M6 notes `reinstated` and removes the file; the tree's job fills the missed draws,
   each line marked as made after its result was on file (F3); the reports are stale by their own test and are
   made again.

## 8. Every requirement, and where it is met

| Requirement | Met by | Section |
|---|---|---|
| REQ-01 It just works, in proportion | F1 kept; M1 to M5 add only what the disk cannot show | all |
| REQ-02 One DEV, independent trees, ZIPs only | M7, M8; the copy; DEV's cross-tree commands removed | S7, S8 |
| REQ-03 The science rules | unchanged code paths; one engine change, listed in section 10 | S3, S10 |
| REQ-04 The safeguards | F5, F6 kept; section 4 | S1 |
| REQ-05 Results file or ledger lost: fetch again, remake | M11; `remake_owed` (M2); M5 | S2, S3, S4 |
| REQ-06 The website disagrees | M11 (a conflict stops; the ledger-only case compares); W1 | S2 |
| REQ-07 What the updater keeps | M11, keeping | S2 |
| REQ-08 Every draw hole is filled | F1; F4 | S3, S4 |
| REQ-09 Work owed is never forgotten | M5 (O3) | S1, S3, S4 |
| REQ-10 The check at the start; deliberate changes | M4; `on_purpose` (M2) | S3 |
| REQ-11 Deleting is a supported fix | F1, F4, M11; M3 and section 4 for what is not made from anything else | S1 to S4 |
| REQ-12 Reports made again | F4; the inventory rebuilt from valid evidence; W4 | S4 |
| REQ-13 Retire and reinstate in every tree | M6 | S5 |
| REQ-14 What reinstating means | M6; F1 fills the missed draws; each line's own "result on file" mark (F3) | S5, S3 |
| REQ-15 A lost start or retirement is warned of | M4's table; W3 | S3 |
| REQ-16 Two kinds of ZIP | M7; the backup (F11, M10) | S6, S7 |
| REQ-17 What a release holds | M7 | S7 |
| REQ-18 Checking a ZIP | M7's start file and path check (O2); the backup's facts and the copy's checks | S7, S8 |
| REQ-19 The release's own installer | M8 | S7 |
| REQ-20 What an install does | M8; M3; M1 (O1) | S7 |
| REQ-21 Python and packages | M9; M8 step 4; M1; section 4 | S6, S7 |
| REQ-22 Ordinary runs notice changed software | M3; section 4, step 6 (O5, O6) | S1 |
| REQ-23 A fresh tree | M8 into an empty folder; M11's first fill; the copy of results alone | S7, S2, S8 |
| REQ-24 The first install of the new system | M8 for QA, PROD and the i5; DEV from Git | S10 |
| REQ-25 Which ZIP may go where | the copy command and its checks | S8 |
| REQ-26 Moving a tree | M10 (no path is tested anywhere; O4) | S6, S8 |
| REQ-27 Recovering an unhealthy tree | every route above; the manual's checklists (O9) | S8 |
| REQ-28 The true stops stay | section 4; M11's last row; today's scopes | S1, S2, S9 |
| REQ-29 Names; the PC on each line | M10 | S6, S3 |
| REQ-30 The settings file | M10 | S6 |
| REQ-31 The game definitions | unchanged (the engine's scope; travels in M7) | - |
| REQ-32 Telling you | M12; each install's and copy's opening and closing lines | S9 |
| REQ-33 Look before overwriting | M11 (compare first; nothing invented); M4 (read before removing) | S2, S3 |
| REQ-34 Running unattended | M0, M1, M5; truthful exit codes; no latch | S1 |
| REQ-35 Plain words | one set of names, defined here | all |
| REQ-36 Tests, rehearsal, acceptance | the test and rehearsal plan | S10 |
| REQ-37 Not required, and postponed | nothing built | - |

## 9. The sections to be written, in order

Each declares which mechanisms it uses and what it assumes of the others. This skeleton and the table of section 5
are kept current beside them; after each section the text is committed and the handover refreshed.

| Section | Subject | Uses |
|---|---|---|
| S1 | The start of every command; the marker; the note; the installed record and the software check | M0 to M3, section 4 |
| S2 | The updater: repair, conflict, keeping | M11, M2 |
| S3 | The research job: the remake, the check at the start of each game, the PC on each line | M2, M4, M5, M6, M10 |
| S4 | The reports: owed work, coverage, the inventory rebuilt, a moved tree | M5, F4 |
| S5 | Retire and reinstate | M6, M2 |
| S6 | Settings, names, backups and their facts, the environment scripts and the package list | M9, M10 |
| S7 | The release, its start file, the installer: fresh tree, update, pause, statuses, the record | M7, M8, M1, M3, M9 |
| S8 | The copy from a backup; the manual's checklists for a restore and a move | M1, M2, M3, M10 |
| S9 | The warnings, and every message that names a remedy | M12, all |
| S10 | The first install; the files changed and their fingerprints; tests and rehearsals; the manual | all |
| - | The final cross-check, then the reviewer's whole-design review | all |

## 10. Where the code lives, and what changes once

| Part | Where | Fingerprint | In QA and PROD |
|---|---|---|---|
| The engine | `src\research`, `src\research_command.py`, `src\methods\_common` | the engine's (a change remakes everything) | yes |
| **The upkeep part (new)** | `src\upkeep`: the start order, the marker, the note, the installed record and software check, method status, retire, reinstate, the copy | its own (a change remakes nothing) | yes |
| The updater | `src\updater` | its own | yes |
| The reporting part | `src\reporting` | its own | yes |
| **The installer (new)** | `installer` in DEV; inside each release | its own | no: only inside releases |
| Making a release; approval | `deploy` | none (DEV only) | no |
| Launchers, environment scripts, manual, example settings | the tree's root | the launchers' | yes |

**The engine changes once, in this release:** the settings reader; the job (the note, the check at the start of
each game, the PC on each line); the launcher program (it calls the start order); the backup (names, facts, no
overwriting); and what the engine's fingerprint leaves out (the upkeep part). Every new tree is fresh at that
release, and DEV recalculates once (REQ-24). The reporting part changes too (O4, the pending hand-over), so its
reports are made again once. `Install.bat`, `Create_Tree.bat`, `Copy_From_PROD.bat`, `Retire.bat` and
`Restore.bat` go as cross-tree commands of DEV. Every module the installer loads must need the standard library
only; a test holds that.

## 11. Open points for the reviewer

- **O1. "The tree stays locked" (REQ-20, REQ-25): as ratified, or by its purpose?** With the marker refusing every
  ordinary command, an installer or copy that ends with an error could release the lock, and the owner would
  simply run the same release again with no lock to clear by hand. (A killed installer leaves the lock in any
  case.) *Lean: release the lock on an error exit; the marker does the blocking.* It serves REQ-20's purpose with
  one hand step fewer, **but it changes that requirement's words, so it needs the owner's word.** The skeleton
  stands as ratified without it.
- **O2. The start file beside each release (M7).** REQ-18 says the check is made "by the tree's own launcher where
  one exists, otherwise by a short documented check using Windows' own tools". The start file is that second way
  made into a file DEV writes, and used in every case: one way in for a fresh tree, an existing tree and a PC with
  no tree; nothing is typed or compared by eye; and no launcher of the tree is running while the installer
  replaces it. It is not covered by the ZIP's checksum: like the `.sha256` file, it is trusted because the owner
  carries it from DEV. *Lean: the start file in every case,* **which also needs the owner's word.** As ratified
  instead: a launcher in each tree that makes the same check, and the start file only where there is no tree.
- **O3. Work owed is handed over, not held twice (M5).** REQ-09 asks that a note of what is owed is kept until
  the work is truly finished. The skeleton reads this as: the debt is always written somewhere until it is done,
  and `remake_owed` is cleared only when the disk or the inventory already carries it. The other reading keeps
  `remake_owed` to the very end, which restarts a long remake from nothing after every interruption. *Lean: the
  hand-over.*
- **O4. A moved tree and the reports (F4).** *Lean: take the folder path out of what the reports test* (the role
  stays), so that nothing is made again merely because a tree moved (REQ-10, REQ-26).
- **O5. No installed record** (deleted, or lost). *Lean: W6, and the run goes on, not clean, until the installer
  is run again.* The alternative is a stop.
- **O6. Software that differs from the record.** *Lean: infrastructure: STOP; a method: hold that method, keep
  its results, and go on.*
- **O7. A note that cannot be read.** *Lean: read it as both games' remake owed, warn, and go on;* not a stop.
- **O8. The upkeep part `src\upkeep`,** with its own fingerprint, rather than adding the plumbing to the engine.
  *Lean: yes.* The engine's own fingerprint rule is otherwise untouched.
- **O9. Checking a backup for a restore by hand.** *Lean: no new command:* the manual's checklist uses Python's
  own ZIP test and its own unpacking into an empty folder (which cannot write outside it), and then the tree's
  job without fetching. The full safe-path rule is applied by the copy command, where a program uses the backup.
- **O10. Does a lost start or retirement (W3) leave the run clean?** Under the owner's option A nothing remains
  owed once the job has said it. *Lean: clean, with the warning in the closing lines and the job log;* a garbled
  retirement file stays not clean, as ratified.

## 12. Not in this skeleton

File formats beyond the fields named; exact messages; how many earlier results files are kept; the tests; the
manual's text; the order of work within the build. They belong to the sections.

END.
