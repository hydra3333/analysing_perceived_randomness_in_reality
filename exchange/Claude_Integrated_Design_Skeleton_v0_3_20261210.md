# The one integrated design: the whole-system skeleton (v0.3, for the reviewer's confirmation)

10 December 2026, 19:12. Written by the Claude web chat on Fable 5.2 (High). It replaces v0.2 (entry 947) and
settles the six interface points of the reviewer's focused review
(`exchange/ChatGPT_Integrated_Design_Skeleton_v0_2_Focused_Review_20261210.md`, blob `cab26caf`: FS-01 to FS-06).
The architecture, the three record files, the six rules and the ten sections are as the reviewer accepted them in
v0.2; no mechanism and no file is added. **Still the skeleton only:** the frame, the order of things and what must
hold at every interruption; formats, algorithms and messages belong to the sections. **No section is written
until the reviewer has confirmed this frame.** Nothing is built, and nothing is authorised on any PC. It works
from the ratified baseline (RAT-160; REQ-01 to REQ-37).

## 0A. What changed since v0.2

| Point | What v0.3 does | Where |
|---|---|---|
| FS-01 a copy of data changes no software | Readiness is judged by what is arriving: only an install or a copy that brings software can pause and put in environment scripts; a copy of data or results alone changes nothing but data and first checks that the target can run its own job; the receiving program backs up with its own code; a seed is per game | M8 steps 1, 3, 4; section 7 |
| FS-02 the external tool and its checks | The start program needs only a Python it supports; exact versions belong to the target's readiness; the start-program comparison stated plainly; the list read as data from verified bytes; what a transfer source must show; a check-only use of the same validator | M1, M7, M8, M9; section 6 |
| FS-03 exact scope of an `on_purpose` entry | An entry describes the exact change expected and excuses nothing else; none after a copy of both; no claim that the digest catches every stale entry; the comparisons are made before anything is invalidated | M2, M4, M6 |
| FS-04 debts across a hand-over and a copy | Only a validated accepted pair is the basis of a hand-over; a source is judged by a current record, not by an empty note; what happens to each carrier of the receiving tree's debts; R6 does not undo the accepted residuals | R6; M5; section 7 |
| FS-05 resume and authorisation | A pause only after the four pairs are proved in place; no second backup on a resume; a take-over plans from the old record and the new release, never from the disk; unknown extras end an install not clean; the installed record covers what is in the tree | M0, M1, M3, M8; section 11 |
| FS-06 table, sequences, map | The DEV commands under DEV's lock; a child borrows its parent's lock; the root from the entry point; six short counterexamples; REQ-14, REQ-18, REQ-32 homes | sections 5, 6, 8, 9 |
| The update cut off between results file and ledger | Kept as ratified (both AIs): a repair, and the game is made again | M11 |
| The REQ-18 words | Agreed by both AIs; recorded when this frame is confirmed | section 12 |

## 0. What changed since v0.1 (as in v0.2)

| Point | What v0.2 does | Where |
|---|---|---|
| The owner's BAT rule | Every BAT has a Python program beside it, always; a BAT holds only what is simple and easy | rule R1; M1, M7, M9; section 5 |
| SK-01 owed work | The successor is written before the predecessor is cleared; a repair noted but not accepted; ALL ranking reports after a repair; what "update not finished" means | R2; M2, M5, M11; sequence 1 |
| SK-02 evidence, flags, copies | The check reads every record before any invalidation; one rule for every start or retirement difference; entries bound to the record they explain; a copy never touches the receiving tree's debts | R3; M2, M4, M6; section 7 |
| SK-03 start and recovery | The marker is looked for first; install and copy are one receiving program run from outside the tree with the PC's Python; what the lock means when kept; no claim that a deleted marker is always caught | R4; M0, M1, M8; section 5 |
| SK-04 installed software | No installed record, or any difference from it, is a STOP; what the record covers; what may sit outside the engine's fingerprint; one source for the package list | M3, M9; section 11 |
| SK-05 archives and scopes | Trusted code checks a ZIP's paths before anything of it is unpacked or run; a release is a complete folder; the copy's scopes in one table | M7, M10; section 7 |
| SK-06 the updater | The states stated exactly; what is compared, kept and replaced | M11 |
| SK-07 moves, restores | The folder path leaves the reports' test, the origin stays recorded; a restore by hand uses the same path rule | M5; section 6 |
| SK-08 table, map, continuity | One fuller command table; more homes in the map; seven sequences; the continuity rule | sections 6, 8, 9, 10 |
| O1 | **Withdrawn:** the lock stays, as ratified | M0, M8 |
| O2 | **Adopted on the owner's word (entries 945, 946):** one DEV-made start for every release; REQ-18's words are amended on record when both AIs agree this skeleton | M7; section 12 |
| O3, O4, O7, O8, O10 | Adopted with the reviewer's qualifications | M5, M2, section 11 |
| O5, O6 | **Changed to the reviewer's position:** a STOP | M3 |
| O9 | No helper; the same path rule, by trusted code | section 6 |

Six points were new in v0.2 (N1 to N6); the reviewer accepted them with qualifications, now in the text.

## 1. Today's code: the facts the design rests on

- **F1. A job already heals most things** (`research_job.py`). Every job walks every method from its first missing
  draw to the draw after the last on file, a retired method up to its retirement; drops lines the results no longer
  support (each forecast line holds the digest of the history it saw, and says whether its result was already on
  file); deletes and remakes a method whose lists cannot be read, do not follow on, or were made by other files;
  makes both OV-1 series again; and, when the engine's fingerprint is not the one kept beside the results,
  deletes every stored list and series of both games (foreign lists too) and only then stores the new fingerprint.
- **F2. The job's record is `SCIENCE_IDENTITY.json`, one per game:** the results file's last draw, version and
  SHA-256; the engine's fingerprint; for each method its fingerprint, the draw it counts from (its start draw plus
  one), its retirement, how far its lines run, each list's size and SHA-256; both series. It is removed as soon as
  a game's results have been read and written again only when that game's work is done, so an interrupted job
  leaves none; and the engine check (F1) runs before it is looked at. `differences(stored, now)` exists.
- **F3. Start and retirement are small files beside each method** (`method_flags.py`, in the engine).
  `IN_PLACE_SINCE` governs only from which draw the method counts in the second OV-1 series, never a list.
  `I_AM_RETIRED` holds a draw per game; a game with no draw takes its next draw at its next job; a missing file
  means not retired; an unreadable one means the method is passed over. Nothing reinstates a method.
- **F4. The reports keep an inventory** (`REPORT_INVENTORY.json`): what they were made from (role **and folder
  path**, engine, reporting part, methods), each list's size and SHA-256, the draws held, whether ALL gave complete
  coverage, the workbooks asked for, and draws pending after a failure. A run makes the draws it holds or newly
  wants; "pending" alone does not add a draw to what is wanted.
- **F5. The updater and the job share one test of acceptance:** a ledger whose last whole line names the results
  file's bytes (`accepted_last_line`). Without it neither reads the results. The updater keeps every download and
  the results file as it was before each update. With neither file and no trace it does a first fill; otherwise,
  where the pair is not accepted, it refuses or a check fails. A website STOP ends fetching for both games.
- **F6. The lock** is `records\TREE.lock`: made exclusively; removed by the command that made it; **kept on
  purpose** when that command cannot prove its own workers have gone; borrowed by a child job through a key; left
  behind by a killed command. Only the owner removes a kept or left lock.
- **F7. Fingerprints:** the engine's covers everything under `src` except the methods, the updater and the
  reporting part. Approval is the `I_AM_INSTALLABLE` marks, written only by `Make_Installable.bat` in DEV.
- **F8. Install today** runs in DEV and reaches into the other trees; it holds back a method whose shared helper
  would change another behind its back, and leaves alone methods DEV lacks. Its modules need only the standard
  library. QA and PROD keep no record of what was installed.
- **F9. Settings** name all three trees' folders. **F10.** Each computed line records role and folder. **F11.** A
  backup is the tree less `.venv`, the lock and caches. **F12.** The package list sits inside the dependency BAT;
  the launchers and environment scripts are BAT files with their logic inside them.

## 2. The change in one page

1. Three small files are added to a tree's `records` folder: a marker of an unfinished install or copy (M1), a
   note of what the disk cannot show (M2), and a record of what software the tree was given (M3).
2. The updater repairs a lost or damaged results file or ledger instead of refusing (M11).
3. The job checks each game against its last record before anything is invalidated (M4).
4. Retire and reinstate are commands in every tree (M6).
5. A release is a complete folder made in DEV; one receiving program, run from it with the PC's own Python,
   installs a release and copies from a backup (M7, M8). DEV's cross-tree commands go.
6. One exact package list (M9); a settings file that names only its own tree (M10).
7. Operational plumbing has a part and a fingerprint of its own; nothing that computes or validates science
   moves out of the engine (section 11).

## 3. Six rules for the whole design

- **R1. BAT files are thin** (the owner, entries 945 and 946). Every BAT has a Python program of the same name
  beside it, always, even where that program does little or nothing yet. A BAT holds only what is simple and easy
  (find the Python, one or two "does this file exist" tests, start the program, pass the exit code on). Anything
  more is in the Python, where it can be tested. Where a BAT must act in the calling window (activating and
  deactivating `.venv`), its Python program is a placeholder.
- **R2. Owed work is always durably written.** When a debt passes from one carrier to another, the successor is
  written first and the predecessor cleared after; an interruption between leaves both, which is safe and is
  applied again without harm. Nothing is cleared for work not actually done.
- **R3. Evidence is read before anything is invalidated or replaced,** and nothing lost is ever invented.
- **R4. A tree is changed from outside only by the receiving program** (M8), run from a release with the PC's
  Python: never by code inside the tree being changed, and never by code taken from a backup. The owner's own
  actions by the manual (a move, a restore, Git in DEV, the environment scripts) are outside this rule.
- **R5. One implementation of each thing:** one path rule for every ZIP, one piece of code that changes a
  method's status, one source of the package list, one table of commands.
- **R6. Nothing is approved, and no true stop is passed, on a guess:** software that cannot be verified stops,
  with the remedy named. The accepted residuals stay as agreed (an unknown time is shown as unknown; a lost start
  is warned of, not put back; a package difference outside an install is a warning).

## 4. The shared mechanisms, each defined once

### M0. The lock (meaning stated in full; behaviour as ratified)

`records\TREE.lock` (F6). It means: a command is running here, **or one ended without being able to say the tree
is safe to use** (its workers not proved gone; a receiving operation that stopped after changing something). A
receiving operation that stops with an error after any change keeps the lock, as ratified (REQ-20, REQ-25); a
planned pause for the environment releases it; an install that completed and whose following job then failed is
an ordinary job failure, under the same rule: if that job's workers are not proved gone the lock is kept, and
the receiving program passes that on and does not unlock. Nothing clears a lock but the command that holds it,
or the owner by hand.

### M1. The under-way marker: `records\UNDER_WAY.txt`

- **Its existence is the state:** an install or a copy has begun here and is not verified complete. While it
  exists no ordinary command starts. An unreadable or unknown marker blocks just the same.
- **It binds** the operation, its source (a release's name and checksum; or a backup's name, size and SHA-256 as
  first read), the scope, the target's role, the phase (`begun`, or `waiting for you`), the PC, the time, and
  where the backup made before the change lies; followed by plain instructions.
- **Written** whole and durably before the first change (after the checks, the lock and the backup). **Removed**
  only when the operation has verified everything it was authorised to do and has written the installed record
  and any note entries. Then, still under the lock, the tree's own job is started.
- **Every ordinary launcher tests for it first,** before settings or `.venv` (one existence test in the BAT,
  R1), prints it and refuses. Each program tests again once it holds the lock.
- **Recovery:** the same operation again; a restore of the tree's own backup; or a fresh tree. A resumed
  operation works to the same source, scope and plan, keeps the reference to the backup made before the first
  change, and makes no further backup. A different release may take over an unfinished *install* only on the
  owner's explicit word: it plans from the tree's last installed record and its own verified contents, treats
  nothing found on the disk as approved, and no ordinary work starts until its whole plan is verified; where
  that cannot be done the remedy is a restore or a fresh tree (N6). Nothing takes over an unfinished copy.
- A backup's size and SHA-256 are taken only so that a resumed copy is sure it has the same file. They are not
  an integrity scheme for backups: nothing is stored beside a backup and none is hashed as a routine.
- `Backup.bat` alone does not test for the marker: a tree in trouble may still be backed up, under its own lock.
- Deleting the marker by hand is not a supported fix, and not every such deletion can be detected.

### M2. The tree's note: `records\TREE_NOTE.json`

Where one command leaves word for a later job or report run. Missing means empty. Written whole and durably,
under the lock. It never blocks a command from starting.

| Field | Meaning | Written | Cleared |
|---|---|---|---|
| `remake_owed`, per game: `calculations`, `reports` | A repair of this game's results was begun: all its calculations and ALL its reports are to be made again | by the updater **before** it accepts a repaired history; written again at every real repair | each part only by R2 (M5) |
| `on_purpose`, a list of entries: kind (`retired`, `reinstated`, `data copied`, `software copied`); **the exact change expected** (the method and games, and the state before and after); and the digest of the job's record it explains | A change made on purpose, so that the next job does not read that one change as a loss | by the status code **before** it changes the file; by the receiving program, under the marker, before the marker is removed | by the job, per game, after that game's new record is written, whether or not the record changed; an entry that no longer fits the record or the files is dropped (N3) |

- The note records an obligation, never that a repair happened: the repair's own evidence is the ledger's line.
- **An entry excuses only the exact difference it describes.** `retired` and `reinstated` concern a method's
  retirement and never its start; `software copied` names, method by method, the start and retirement files
  actually adopted; `data copied` covers only what the imported record says against this tree's own files, per
  game, and never a file that cannot be read. After a copy of both there is no entry: the record and the files
  arrive together, so a difference between them is a real one.
- The record's digest is a cheap check of scope, not a proof. Across an interruption a rare loss may still be
  missed, or a warning given twice, as REQ-15 already accepts. No sequence number and no identity is kept.
- Content that cannot be understood is read as the worst case (both games' remake owed; nothing on purpose, so a
  warning may say that the reason for a difference is no longer known), with a warning. A note that cannot be
  reached or written is a STOP: it is not assumed empty and not written over.
- A copy brings nothing of the source's note and clears nothing of the receiving tree's (N4).

### M3. The installed record: `records\INSTALLED.json` (QA and PROD; not DEV)

- **What it holds:** the last DEV release applied (name, checksum); each infrastructure part and its fingerprint
  (engine, updater, reporting part, upkeep part, launchers and environment scripts, each BAT with its Python
  program); **every method folder the
  tree is authorised to hold**, with its fingerprint, the fingerprints of the shared helpers it depends on, and how
  it came (this release; an earlier release, held back; left alone, an extra; a PROD's backup, with that
  snapshot's origin kept apart from the last release). It records what was authorised, never what is on the disk.
  It covers what is installed in the tree; the release's own start and receiving programs are never in a tree and
  are not in it.
- **Written** by the receiving program after it has verified the tree against its own plan (which may rightly
  differ from DEV: methods held back, extras left alone).
- **Checked at the start of every ordinary command** (section 5), before any method's code is loaded and before
  anything is invalidated. **Missing, invalid, or differing from the tree in any way** (a part or method missing,
  altered, or present and not listed) **is a STOP** for research, updater, reports and the status commands, naming
  the remedy: the release's installer again, a restore, or a fresh tree. A method held back on purpose is listed
  and runs as listed. A backup and the receiving program still work: the remedy needs nothing of the tree's own
  code, so it can always be run.
- Run on a tree with no record, the installer approves nothing by guessing. It puts right what the release names;
  a method the release does not name is unknown: it is named, not listed, not removed and not run. The install
  then ends "finished, not clean", starts no job, and the tree stops until the owner removes the method or a
  release names it.
- DEV has none: its software is Git's; today's checks (a missing file, an approval that no longer matches) stay.

### M4. The job's record, and the check before anything is invalidated

`SCIENCE_IDENTITY.json`, unchanged in form. **The order within a job becomes:** the start order (section 5);
**for every game, the record, the start and retirement files and the lists' identities are read and compared
(below), and the findings kept**; the engine check (F1); then for each game: the accepted pair is read and
validated; a remake that is owed is done (M5); the record is removed; the work; the new record; the findings are
reported and that game's `on_purpose` entries cleared. So nothing is compared after the job has itself deleted
it, and what the job deletes on purpose (an engine change, a remake) is never reported as damage. A game that is
not worked keeps its record, and its findings are made again next time. A record is evidence of what a finished
job left, not that the job ended clean; where there is no usable record, the existing readers and digests judge
the lists, as today.

- **Lists** (a method of the same version): a list that differs from the record was changed outside a job, and
  the method is recalculated (W2). A list that is missing is filled as today (a missing score list keeps valid
  forecasts), and the job says so.
- **Start and retirement, one rule:** any difference between the record and the files of a method of the same
  version (a recorded retirement with no file; a retirement on file that the record lacks; another retirement
  draw; a recorded start whose file is absent, unreadable or lacks this game; another start draw) is **information
  when an `on_purpose` entry describes exactly that difference (M2); otherwise a warning (W3)** that describes
  the difference, quotes the record (its counted-from draw, and the start draw that implies) without claiming a
  cause, and names the remedies. Nothing is put back. A valid file is used as it stands; an absent start counts
  from the draw after the last held. A start or retirement difference alone never discards a list.
- **Never differences:** a retirement with no draw yet for this game (it settles at the next draw); a new version
  of a method; a method's first establishment in a tree or for a game.
- **A garbled retirement file** always passes the method over, with the command that settles it, and the run is
  not clean, whatever the record or the note says. A garbled start file warns even with no record.
- A warning is given once: the new record shows the state as it now is. After it, with the work done, the run
  is clean and the warning stands in the closing lines and the job log.

### M5. Work owed: one carrier each, handed over by R2

| Owed | Carrier | Cleared when |
|---|---|---|
| Calculations | the disk itself (F1): lists short of the results, no record, another engine marker | a job has written that game's record |
| Reports | the reports' inventory (F4): what is wanted, what is pending | the reports are made |
| A game to be made again after a repair | `remake_owed` (M2) | see below |
| An install or copy not finished | the marker (M1), and the lock where kept | the same operation verifies its work |
| An update not finished | the pair itself: it is not accepted (F5), which M11 treats as a repair | an accepted pair |

**The hand-over of `remake_owed`:**
- **Only a validated accepted pair is the basis of a hand-over.** The note is never read as "a repair was
  accepted". If the pair was instead put right by hand, the game is still made again, from the pair held; a note
  that cannot be understood (M2) leads to the same, and fetches nothing.
- `calculations` is cleared only by a job that has read and validated that game's accepted pair, has deleted
  **every** stored
  list of that game (those of methods it cannot run here too, N5), both series and the record, and has verified
  under the lock that they are gone. From then the disk is the carrier, and a later interruption continues the
  work and does not start it again. A job that cannot read the pair does not work that game and clears nothing.
- `reports` is cleared only when the reporting part has written an inventory that **wants every eligible scored
  draw of that game (ALL), and the applicable workbooks (the latest if enabled, and every known requested
  historical one), all pending**, before any old report is removed. The inventory is then the carrier.
- A reports-only run finishes owed reports once the science is sound; it never calculates or fetches, and
  otherwise names the command. A lost inventory falls back to ALL where coverage is unknown; a new tree asks only
  for the ordinary reports.
- **The folder path leaves the reports' staleness test** (the role and every other input stay); the origin a
  report was made at stays recorded and is not restamped; inventories written before the change are still read.

### M6. Method status

- The reader and the meaning of the two files stay in the engine (F3). **One piece of code changes a status,**
  called by the two commands of every tree and by the receiving program.
- **Retire:** a backup; the note (`retired`); then the retirement file in one whole write, with each game's next
  draw from its accepted results. A game with no history gets no draw and settles at its first job, as today; a
  game whose results cannot be read is a refusal, never a guess. **Reinstate:** a backup; the note
  (`reinstated`); then the file is removed. Repeating an unchanged state changes nothing and keeps a valid draw.
- If interrupted between the note and the file, the files are as they were, the next job finds no difference,
  and the unused entry is cleared with that game's next record; the owner runs the command again.
- A release makes each named method's status agree with it by this same code. Status is per method.

### M7. A release: one complete folder

- Made in DEV by one command, which refuses unless the infrastructure is approved as it stands. It writes a
  folder `RELEASE_<PC>_<yyyymmdd>_<hhmmss>` under a temporary name and renames it when whole; a name already
  taken is refused. It is one coherent snapshot of DEV, taken under DEV's own lock, with the approvals, the
  statuses and the list checked again just before it is published. **Only the complete set is a release:**
  - the ZIP (the receiving program in a top-level folder of its own; the approved software as it lies in a tree,
    with its approval marks; `RELEASE.json`: name, PC, time, each part's fingerprint, every method's status by
    name whether its software is included or not; no draw numbers, flags, settings or data);
  - the ZIP's SHA-256 in a small file;
  - **the start programs:** `Install_Release.bat` and `Copy_From_Backup.bat`, each with its Python program (R1).
- **The start program is trusted DEV-made code beside the ZIP, never code from inside it.** With the standard
  library only, and before anything of the ZIP is unpacked or run, it: confirms the Python running it is one it
  supports (if not, it says exactly what is needed and touches nothing); confirms the set is complete; compares
  the ZIP's SHA-256 with the small file; checks every member by the path rule; unpacks into a new empty folder
  outside every tree; and starts the receiving program from there. The receiving program, now running from bytes
  the checksum has verified, compares the start programs beside the ZIP with the copies it carries and refuses on
  a difference: that catches a start program from another release, and claims no more.
- **The tool's Python and the software's Python are different questions.** To start, the tool needs only a
  Python it supports. The exact Python and packages that installed software needs are part of the target's
  readiness (M8, step 4), and play no part in a copy of data or in checking a ZIP.
- **Check-only:** the same start program, given the check-only word and any release or backup ZIP, applies the
  path rule and Python's own ZIP test, reads the role from the facts and confirms it from the contents, and says
  what state the snapshot was in (a marker, owed work, the release held). It changes nothing, needs no target, and
  asks for no sound science. It is what the restore checklist uses; it is not a restore helper.
- **The path rule (one, for every ZIP):** plain relative paths; nothing absolute or escaping; no duplicate, no two
  names that Windows would treat as one, no name that is both a file and a folder, no link. A ZIP that fails is
  refused whole; names are never "cleaned up".
- **What this trusts:** that the owner carries the folder from DEV. The checksum catches a wrong, damaged or
  half-copied ZIP; it is not protection against a hostile archive (REQ-17).

### M8. The receiving program: install a release, or copy from a backup

One program, from the release's stage (in DEV, for a copy of data, from the repository), **with the PC's own
Python,** standard library only. It never runs inside the tree it changes, and never runs code from a backup. It
checks and backs up with its own code: nothing of the target's Python or software is run or imported before the
tree's job in step 6, so it works when the target's `.venv` or its checking code is missing.

1. **Checks, changing nothing:** each part's approval against its staged bytes; the source (a backup: the path
   rule, Python's own ZIP test, a format it supports, its facts with the role confirmed from its contents, no
   marker in it, the scope asked for; for data, each copied game's accepted pair and a current record that agrees
   with its files; for results alone, the pairs only; for software, an installed record in it that its software
   matches byte for byte, with nothing unlisted); for a copy of data or results alone, that the target can run
   its own job (its installed record matches; its `.venv` is usable); the target (a folder whose name ends in a
   role; empty, a fresh
   folder its own marker left, or a tree; not locked; its marker, if any; for an install, the release it last
   applied: an older one is refused unless the owner says so, and when unsure both are shown and it asks).
2. **Plans and shows:** source, target, both games' last draws on each side, what will change, what will be made
   again. A look-only run ends here.
3. **Takes the lock; checks source, target and plan again** (the staged bytes included); backs up an existing
   tree, with its own code, if anything would change (a failed backup stops it; nothing has changed); writes the
   marker, `begun`.
4. **Readiness, by what is arriving.**
   - *An install, or a copy that brings software.* If the target's Python or packages differ in any way from the
     list that belongs to the arriving software (the release's; for a copy, the snapshot's own, never that of the
     release folder it is run from), or there is no `.venv`, or a fresh tree has no settings file: it puts in
     only that software's four environment BAT and Python pairs (in a fresh tree also the example settings
     files), **proves them in place,** and only then sets the marker to `waiting for you`, releases the lock, ends
     "not finished", and says exactly what to do. Interrupted before that proof, it is an unfinished operation
     and the lock stays. Run again, it begins at step 1.
   - *A copy of data, or of results alone,* brings no software and never pauses: it changes no software, start or
     retirement file, environment script, list or setting of the target, whichever release folder it is run
     from. A target that cannot run its own job was refused in step 1 with nothing touched; its remedy is its own
     (its own scripts, the installer, a restore). A mere difference of versions is the ordinary warning (W6).
5. **Otherwise it acts within its scope** (an install: section 6; a copy: section 7), launchers last; verifies
   the result against its plan; writes the installed record and any note entries; removes the marker.
6. **Starts the tree's own job without fetching,** as a new process of the tree's own Python under the lock's
   key (not in a fresh tree, whose first job is the owner's ordinary run), and passes on how it ended, a kept lock
   included.

### M9. The package list

**One source: the dependency script's Python program** (R1 puts it there; "the four environment scripts" of REQ-21
are the four BATs with their Python programs). It names the exact Python and the exact version of every package,
those brought in by others included; installs exactly those, ready-made packages only, on every PC; then verifies
the result and reports anything missing, extra-versioned or inconsistent as a failure. Every check of an
environment (a job's warning W6, the receiving program's step 4, DEV's release command, which refuses if DEV's
own environment differs) reads the list from the approved script that belongs to the software in question: as
literal data, strictly, and only from bytes already verified (a staged release; a tree or snapshot that matches
its installed record). The script is never run to learn its list. No second copy is authoritative. A package
change alone remakes nothing.

### M10. Settings, names and the PC

`ENVIRONMENT.ini`: this tree's role, backup folder, optional transfer folder, workers, spread, optional instance
word, and the PC it was written for. The root is where the entry point is, never the current folder; the
folder's name must end in the role. The backup and transfer folders lie outside the tree (REQ-30 governs).
The PC's name, from Windows, goes into each new computed line (old lines read "PC not recorded"), every ZIP's
name, the job log and a backup's facts. **A backup's facts** are written inside the ZIP as it is made (role, PC,
instance word, time, the release held, each game's last draw, whether a marker or owed work stood): a value that
cannot be read is written as unknown, never invented, and never stops a backup. A ZIP's role is read from its
facts, never its name. No ZIP is written over. If `.venv` is unusable, `Backup.bat` cannot run: the owner keeps
the tree by hand; no second backup tool is built.

### M11. The updater's states

| The game's pair | What it does |
|---|---|
| **Accepted** (the ledger's last whole line names the results file, F5) | catch-up, as today; a conflict in the months checked STOPS |
| **Nothing, and no trace** of the game | first fill; it says "first fill" |
| **A credible results file** (readable, valid in itself) **whose ledger is lost, cut short or names other bytes** | repair: the whole history is fetched and **every held draw compared; any conflicting or missing held draw STOPS** and replaces nothing; draws beyond those held are new; then the pair is accepted again |
| **No results file, or one invalid in content,** with any trace of the game | repair: the whole history is fetched; the warning names the draws that differ from the earlier accepted results files still held, saying what it compared with, or that nothing was left to compare; never "nothing changed" |
| A link, a hard link, a folder in a file's place, a file that cannot be reached or written | a true STOP, as today; never permission to delete |

- One fetch path, with today's whole validation, for the first fill and every repair. **A repair, in order:**
  fetch and validate; compare where there is a credible file; write `remake_owed` (M2); accept (the results file,
  then the ledger line: a credible ledger is continued with a line marked as a repair; a lost one starts again
  with such a line; no earlier line is invented); warn (W1). A catch-up, a run that found nothing new, or
  clearing a leftover temporary file is not a repair. (An update cut off between the results file and its ledger
  line leaves a pair that is not accepted: as ratified that is a repair too, and the game is made again though
  every held draw agreed. It is rare, and it costs time only.)
- An invalid results file stays where it is until a repair is accepted, and is then replaced, not archived.
- **Kept:** a small fixed number of earlier accepted results files per game (comparison is against these, never
  against a download); a download goes when a later update of that game is accepted; the download behind an
  unresolved STOP stays, and only a newer download for that same unresolved fault replaces it.
- The END line carries a time. A website STOP ends fetching for both games in that job; accepted data is still
  worked under today's rules.

### M12. The warnings

Ordinary work is plain information. About six numbered kinds, each naming the game, the method or file, what was
found, what was done, what is left and the remedy, repeated at the end: **W1** official results repaired or
changed; **W2** calculations made again because they differed from the record; **W3** a method's start or
retirement; **W4** the reports' coverage or status rebuilt; **W5** work owed and not finished (a held workbook, a
failed after-job backup, a failed method); **W6** software, environment or settings. Stops keep today's exit
codes and scopes. A run never ends clean over something unsettled; there is no persistent STOP marker.

## 5. The start of every ordinary command

**The launcher BAT (R1):** if the marker exists, print it and refuse; if `.venv`'s Python is missing, say so and
refuse; otherwise start its Python program and pass the exit code on. Nothing else. (`Backup.bat` omits the
marker test, M1.)

**The program,** standard library only until step 8, saying plainly if a file it needs is missing:

1. The settings; the folder's name ends in the role (a refusal otherwise); another PC than they name: W6.
2. The Python running is this tree's own `.venv`.
3. The lock. (A child started by a job or by the receiving program borrows that lock by its key and does not
   take it again.)
4. The marker again, now under the lock: refuse.
5. The installed record against the tree (QA and PROD): M3's STOP. In DEV: today's checks.
6. The note (M2).
7. The environment against the tree's own dependency script: a difference is W6.
8. The game definitions. Then the command's own work.

A backup does steps 1 to 3 only, so that a fault in the record, the note or the definitions never prevents one.

## 6. Every command: one table

| Command | Started as | Reads | Writes | May leave owed | Refuses or stops | Recovery |
|---|---|---|---|---|---|---|
| Research job (`Run_Research`) | the owner, a task, or the receiving program's child under the lock's key; the tree's `.venv` | section 5; every game's record; the accepted pairs; the note; method files and lists | lists, series, the record; a missing start file; a retirement's missing draw; the engine marker; clears `calculations` and `on_purpose` by R2 and M4; the job log; starts the updater first (unless told not to) and the reports after | lists behind; reports | section 5; a game whose pair is not accepted (that game only); the true stops; a failed worker or method (not clean) | run it again: it continues |
| Results updater | the owner or the job; the tree's `.venv` | section 5; the pair; the earlier accepted files; traces of the game | the pair; kept files; `remake_owed` | a repair noted and not accepted; `remake_owed` | section 5; a website STOP or conflict; M11's last row | the next ordinary run; for a conflict, the owner's decision (REQ-06) |
| Reports (`Run_Reports`) | the owner, a task or the job; the tree's `.venv` | section 5; the record; lists; the note; its inventory and settings | reports; its inventory; clears `reports` by R2 | pending draws and workbooks | section 5; no current record; a game whose `calculations` are owed; invalid report settings | run it again, or the research job |
| Backup | the owner, or a job at its usual points; the tree's `.venv` | section 5 steps 1 to 3; the whole tree | one new ZIP with its facts | nothing | no lock; a name taken; a backup folder it cannot write | run it again; with no usable `.venv`, keep the tree by hand |
| Retire, reinstate | the owner; the tree's `.venv` | section 5; the accepted pairs (retire) | a backup; the note; the retirement file | the job's dropping or filling of lines; reports | section 5; a method not installed; results that cannot be read | run it again; then the job |
| Install a release | the owner, from the release folder; the PC's Python | M7, M8; the target's marker, lock, record, settings, environment, status files | a backup; the marker; software; status files through M6; the installed record; the note (`retired`, `reinstated`); then the tree's job | the marker (stopped or paused); then ordinary owed work | M7's checks; an unapproved part; a target that is neither empty nor a tree; a locked tree; an older release without the owner's word; a copy's marker. Unknown extra methods end it "finished, not clean" (M3) | the same release again; a restore; a fresh tree |
| Copy from a backup | the owner, from a release folder (DEV: the repository); the PC's Python | M8; the backup and its facts; both sides' pairs and last draws | a backup; the marker; what the scope brings (section 7); the installed record if software; the note (`data copied` after data alone; `software copied` after software alone); then the tree's job | the marker; then ordinary owed work | an unusable or unsuitable backup, or one holding a marker, refused before anything is touched; for data, a target that cannot run its own job; a scope the roles do not allow; older data or software without the owner's word; any other marker | the same copy again; a restore; a fresh tree |
| Look-only (install or copy) | as above with the look-only word | as above | nothing | nothing | as above | - |
| Check-only (any release or backup ZIP) | the owner, from a release folder, with the check-only word; the PC's Python | the ZIP: the path rule, Python's own ZIP test, its facts and contents | nothing | nothing | a ZIP that fails the rule or the test | another ZIP |
| Make a release (DEV) | the owner; DEV's `.venv`, under DEV's lock | approval marks; every method's status; the dependency script; DEV's environment | one release folder | nothing | infrastructure not approved as it stands; DEV's environment differing from the list; a name taken | approve; put the environment right |
| `Make_Installable` (DEV) | the owner, under DEV's lock, as today | the files to approve | approval marks | nothing | as today | as today |
| `Who_Uses` (DEV) | the owner; read-only | methods and helpers | nothing | nothing | - | - |
| `create_venv`, the dependency script | the owner; allowed while the marker waits | the listed Python; the list | `.venv` | nothing | a wrong Python; a failed or inconsistent install, reported as a failure | run it again |
| `activate_venv`, `deactivate_venv` | the owner | - | the calling window only | nothing | - | - |
| Restore by hand | the owner, by the manual's checklist | the chosen backup, checked by trusted code with the path rule (the check-only use of a release's start program; never code from the backup) | a tree unpacked into an empty folder; `.venv` rebuilt to the list that belongs to it | whatever the backup held: its marker, note and record come back and are obeyed | tasks on; a job running; a ZIP that fails the rule | another backup; a fresh tree |
| Move by hand | the owner, by the checklist | - | the folder moved; `.venv` rebuilt; settings adjusted | nothing: no report or calculation is made again because of a move | - | - |

**An install, within what the release offers and the tree can take:** puts back missing approved software;
replaces altered or older approved software; adds approved methods; holds back, and names, a method it cannot
take as it stands (the existing helper check, which also protects a method left alone or held back); leaves
alone, and names, a method the release does not name; makes each named method's status agree (a fresh tree
receives no retired method; an absent retired method is not installed); never approves anything.

## 7. Copy from a backup: the scopes

| Source | Scope | Into | Brings | The source must have |
|---|---|---|---|---|
| a PROD's or a QA's backup | data | DEV | each copied game's accepted pair, calculations and record | no marker; for each game copied, an accepted pair and a current record that agrees with its files |
| a PROD's backup | data | a QA | the same | the same |
| a PROD's backup | software | a QA | software, start and retirement files, the four environment pairs | no marker; an installed record that its software matches byte for byte, nothing unlisted |
| a PROD's backup | both | a QA, or a PROD (a replacement) | both of the above, together | both of the above |
| a PROD's backup | results alone | a newly made tree, game by game, only for a game it holds no trace of (no pair, no science); at the owner's choice | that game's accepted pair only | no marker; the accepted pair |

- **Never:** DEV's or a QA's data into a PROD; software into DEV; a merge; a restamp of any line's origin.
- **The receiving tree always keeps** its settings, report settings and logs; its reports and its inventory,
  with everything the inventory still wants or holds pending (its own test decides what else is made again);
  and, in a copy of data or of results alone, its software, start and retirement files and environment scripts,
  untouched. No `.venv` is ever brought; the owner rebuilds his own during a pause for software.
- **The note:** after data alone, `data copied` for those games, written under the marker; after software alone,
  `software copied` naming exactly the start and retirement files adopted; after both, no entry (M2).
- **The receiving tree's debts, carrier by carrier:** `remake_owed` in its note is not touched (a `calculations`
  debt stays, and the job makes that game again from the copied results); unfinished calculations that only its
  disk carried are replaced by the adopted science, which is current and coherent by the source's check and is
  checked again by the job; what its inventory wants or holds pending stays. Nothing of the source's note, and
  none of the source's report requests, comes across.
- **What a copy needs:** a release folder the owner has kept, and a Python its start program supports. That
  release's own package list plays no part in a copy of data. A backup in a format the program does not know is
  refused, and says so.
- **The installed record** after software or both: the snapshot's methods and parts as its own record listed
  them, the origin recorded as that backup, the last DEV release kept apart. It is a trusted snapshot, not an
  approval; DEV's next release has the last word.
- An older last draw in either game, or older software, needs the owner's word. A STOP from the official source
  is never answered by an automatic copy.

## 8. Seven sequences across mechanisms

1. **A repair, interrupted at each point.** (a) The note is written; power fails before acceptance. A job run
   without fetching cannot read that game's pair, does not work it, clears nothing; the next ordinary run repairs,
   writing the note again. (b) Accepted; the job deletes the game's stored work; power fails before `calculations`
   is cleared: the next job deletes what is left, verifies, clears, continues. (c) The record is written; power
   fails before the reports start: `reports` still stands. (d) The inventory is written wanting ALL, all pending;
   power fails before `reports` is cleared: the next run writes it again, clears, and makes them. A tree that
   only ever asked for the last draw's reports now holds ALL of that game's.
2. **An install finds old packages.** Checks, lock, backup, marker `begun`, the environment scripts, marker
   `waiting for you`, lock released. A scheduled job: its BAT prints the marker and refuses. The owner rebuilds
   `.venv` and runs `Install_Release.bat` again: all checks afresh, install, record, marker removed, the job.
3. **A copy of software needs another environment.** The same pause; `.venv` is deleted; a scheduled job is
   refused by its BAT though no Python of the tree exists; the same copy is run again from the release folder,
   which needs nothing of the tree; it completes, and starts the tree's job as a new process under the lock's key.
4. **Data is copied into a QA that still owed all of a game's reports.** `reports` stays; `data copied` is bound
   to the arriving record. The job reads that record: its differences from the QA's own start and retirement
   files are information. It writes the QA's own record and clears the entry; the reports are made in full. A
   month later a retirement file is lost: the record is now the QA's own, no entry explains it: W3.
5. **A retirement file is deleted by accident; the owner reinstates another method.** First method: no entry: W3,
   not put back. Second: `reinstated`, bound to this record: information. Both run again; no later job repeats it.
6. **The owner retires a method in PROD alone; DEV's next release carries it as active.** The plan shows
   "reinstate"; M6 notes it and removes the file; the job fills the missed draws, each marked as made after its
   result was on file; the reports are stale by their own test and are made again.
7. **A restore and a move.** The owner checks a backup with the check-only use of a release's start program;
   unpacks it
   into an empty folder; it held a marker `waiting for you`: every launcher refuses and prints it until the
   operation is run again or another backup is chosen. A tree moved to another folder: nothing is made again.

**Six short counterexamples, each of which the frame must refuse or get right:**

- **A copy of data run from a newer release's folder.** The target's software, scripts and list are untouched;
  that release's list is never consulted (M8 step 4).
- **A copy of both whose snapshot lacks a retirement file that its own record names.** No entry excuses it: W3.
- **A source that was part-way through a remake.** Its note shows nothing owed (the debt had passed to its disk),
  but it has no current record for that game: refused as a source of that game's data.
- **A copy, or a restore, on a tree with no `.venv`.** The receiving program and the check-only use need nothing
  of the tree; a copy of data is refused until the tree can run its own job; a copy that brings software pauses.
- **A pause interrupted before the four pairs are proved in place.** The marker still says `begun` and the lock
  stays; the owner clears the lock and runs the same operation again.
- **An installed record is lost, and the tree holds a method no release names.** The installer puts right what
  it can, names the method, lists nothing unknown, ends "finished, not clean" and starts no job.

## 9. Every requirement, and where it is met

| Requirement | Met by | Sections |
|---|---|---|
| REQ-01 It just works, in proportion | F1 kept; R2, R3; M1 to M5 add only what the disk cannot show | all |
| REQ-02 One DEV, independent trees, ZIPs only | R4; M7, M8; no command reaches into another tree | S7, S8 |
| REQ-03 The science rules | unchanged code paths; section 11's boundary | S3, S10 |
| REQ-04 The safeguards | M0 and the worker rules as ratified; the STOPs; backups first | S1, S2, S3, S4, S7, S8, S10 |
| REQ-05 A lost results file or ledger | M11; `remake_owed`; M5's hand-over, ALL reports | S2, S3, S4 |
| REQ-06 The website disagrees | M11 rows 1 and 3; W1 | S2 |
| REQ-07 What the updater keeps | M11, kept | S2 |
| REQ-08 Every draw hole is filled | F1; F4 | S3, S4 |
| REQ-09 Owed work never forgotten | R2; M5; M1 | S1, S2, S3, S4, S5, S7, S8 |
| REQ-10 The check at the start; deliberate changes | R3; M4; `on_purpose` | S3, S5, S7, S8 |
| REQ-11 Deleting is a supported fix | F1, F4, M11; M3 for what is not derived | S1 to S4 |
| REQ-12 Reports made again | M5 (ALL, coverage, the fallback); W4 | S4 |
| REQ-13 Retire and reinstate everywhere | M6 | S5 |
| REQ-14 What reinstating means | M6; F1's ordinary filling and marking; both OV-1 series by their normal rules; the start draw kept for the same version; the reports' own test | S3, S4, S5 |
| REQ-15 A lost start or retirement | M4's one rule; W3 | S3 |
| REQ-16 Two kinds of ZIP | M7; the backup (M10) | S6, S7, S8 |
| REQ-17 What a release holds | M7 | S7 |
| REQ-18 Checking a ZIP | M7's start program, path rule and check-only use (amended words, section 12); M8 step 1 | S6, S7, S8 |
| REQ-19 The release's own installer | M7, M8; R4 | S7 |
| REQ-20 What an install does | M8; M3; M1; M0 | S1, S6, S7, S8 |
| REQ-21 Python and packages | M9; M8 step 4; M1; section 5 | S1, S6, S7, S8 |
| REQ-22 Changed software is noticed | M3; section 5, step 5 | S1, S3, S4, S7, S8 |
| REQ-23 A fresh tree | M8 into an empty folder; M11's first fill; section 7's last row | S1, S2, S6, S7, S8 |
| REQ-24 The first install | M8 for each new tree; DEV from Git | S10 |
| REQ-25 Which ZIP may go where | section 7; M8 | S1, S3, S4, S6, S8 |
| REQ-26 Moving a tree | M10; M5 (the path leaves the test) | S4, S6, S8 |
| REQ-27 Recovering an unhealthy tree | M1's recovery; the checklists | S8 |
| REQ-28 The true stops stay | M0, M11's last row, M12; today's scopes | S1, S2, S3, S4, S6, S7, S8, S9 |
| REQ-29 Names; the PC on each line | M10; old lines still read by every reader | S3, S4, S6 |
| REQ-30 The settings file | M10 | S6 |
| REQ-31 The game definitions | unchanged: the engine's scope, checked in every release | - |
| REQ-32 Telling you | M12 (not clean only while something is unsettled; a first fill is ordinary); M8 step 2 and its closing lines; the END time | S2, S7, S8, S9 |
| REQ-33 Look before overwriting | R3; M11; M4 | S2, S3, S4, S8 |
| REQ-34 Running unattended | M0, M1, M5; truthful exit codes; no latch | S1, S2, S7, S8 |
| REQ-35 Plain words | one set of names, defined here | all |
| REQ-36 Tests, rehearsal, acceptance | the plan in S10, with the cases of section 8 | S10 |
| REQ-37 Not required, and postponed | accepted exclusions; nothing built | - |

## 10. The sections, their interfaces, and continuity

| Section | Subject | Defines | Relies on |
|---|---|---|---|
| S1 | The start of every command; the lock, marker, note and installed record | section 5; M0 to M3 | S6 (settings, environment), S7 and S8 (who writes the marker and record) |
| S2 | The updater | M11; when `remake_owed` is written | S3 and S4 (the hand-over, M5) |
| S3 | The research job | M4; the remake; the PC on each line | S5 (statuses), S6 (the PC), S2 |
| S4 | The reports | M5's reports half; the path; coverage | S3 (the record), S2 |
| S5 | Retire and reinstate | M6 | S1, S3 |
| S6 | Settings, names, backups and facts, the environment scripts and the package list | M9, M10 | S1 |
| S7 | The release, the start programs, the receiving program installing | M7, M8, section 6's install rules | S1, S5, S6 |
| S8 | The copy; the checklists for a restore and a move | section 7 | S1, S3, S4, S7 |
| S9 | The warnings and every message that names a remedy | M12 | all |
| S10 | The first install; files changed and fingerprints; tests and rehearsals; the manual | - | all |

**Continuity.** This skeleton is the one place where a shared thing is defined, and section 6 is the one command
table. A section that needs a definition changed stops; the skeleton is changed first; every earlier section that
relies on it, and the map of section 9, are read again and corrected before the work goes on. An unresolved point
is written down as open, never silently settled. Each section is committed when written and the handover
refreshed. No section is approved alone: the final cross-check reads the whole, then the reviewer reviews the
whole, then the owner ratifies.

## 11. Where the code lives, and what its fingerprint means

| Part | Where | Fingerprint | Holds |
|---|---|---|---|
| The engine | `src\research`, `src\research_command.py`, `src\methods\_common` | the engine's: a change remakes everything | **everything that computes, validates or gives meaning to science:** the job, M4's comparisons, the meaning and reading of the start and retirement files, the lists' and record's formats, the game definitions |
| The upkeep part (new) | `src\upkeep` | its own: a change remakes nothing | **operational code only:** the start order, reading and writing the marker, the note and the installed record, the status commands (which call the engine's own reader and writer) |
| The updater | `src\updater` | its own | as today, with M11 |
| The reporting part | `src\reporting` | its own (a change makes its reports again) | as today, with M5 |
| The receiving program (new) | `installer` in DEV; inside each release; the start programs beside it | its own | M7's start and check-only use, the one path rule, M8 |
| Making a release; approval | `deploy` | none (DEV only) | the release command; `Make_Installable`; `Who_Uses` |
| Launchers and environment scripts, each BAT with its Python program; the manual; example settings | the tree's root | the launchers' | R1; M9's list |

- Every part above, the upkeep part and the receiving and start programs included, is within the
  infrastructure's approval and is checked byte for byte in a release. The installed record covers what is
  installed in the tree (each root BAT with its Python program, and each method's helpers, included); the
  receiving and start programs stay with the release and are not in it.
- If a change to the upkeep part would alter a calculation, what stored data means, or whether a report is
  current, it does not belong there: it goes into the engine or the reporting part and remakes what it must by
  their existing rules. No separate scientific fingerprint is introduced.
- The engine changes once, in this release (the settings reader; the job's order and M4; the PC on each line; the
  backup; what its fingerprint leaves out). Each QA and PROD of the transition is made fresh; DEV is not, and
  recalculates once (REQ-24).
  `Install.bat`, `Create_Tree.bat`, `Copy_From_PROD.bat`, `Retire.bat` and `Restore.bat` go as cross-tree commands.
- Every module the receiving and start programs load needs the standard library only; a test holds that.

## 12. Where this stands

**The amendment to REQ-18** (the owner's word: entries 945, 946; the words agreed by both AIs). In place of "by
the tree's own launcher where one exists, otherwise by a short documented check using Windows' own tools": *"by
the start program that DEV makes beside every release (a thin BAT with its Python program), the same for a fresh
tree, an existing tree and a PC with no tree"*. Nothing else of REQ-18 changes. It is recorded, with the baseline
reissued as v1.1, when the reviewer confirms this frame.

**N1 to N6 of v0.2, as the reviewer accepted them, are now in the text:** N1 one receiving program (M8; section
7's last bullet keeps a copy free of any release's package list); N2 one rule for a start or retirement
difference (M4); N3 an entry bound to its record and to the exact change (M2); N4 a copy never brings the
source's note nor clears the receiving tree's debts (section 7); N5 a remake deletes every stored list of that
game and names the foreign ones (M5); N6 a take-over only on the owner's word, from the old record and the new
release (M1).

**Nothing is open for the owner.** Asked of the reviewer: confirmation that this frame is consistent enough to
begin S1, or the points that still stand in the way.

## 13. Not in this skeleton

File formats beyond the fields named; exact messages; how many earlier results files are kept; the tests; the
manual's text; the order of work within the build. They belong to the sections.

END.
