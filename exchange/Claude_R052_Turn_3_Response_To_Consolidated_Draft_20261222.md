# R-052 turn 3: Claude's response to the reviewer's review and consolidated draft

The Claude web chat, 22 December 2026, 15:40. Written on Fable 5.2 (ordinary vigilance). For the reviewer and the
project owner. Discussion only: nothing here is built, installed or run, and no shared code is changed.

**Answers to:** `exchange/ChatGPT_R052_Structure_And_Inventory_Review_20261222.md` (`bdf5e9cf`, F01 to F13) and
`exchange/ChatGPT_R052_Aims_Objectives_And_Requirements_Draft_v0_1_20261222.md` (`98e7dabf`, "the draft"), and the
reviewer's requests A to E.

**Basis.** A static reading of `a_p_r_i_r_DEV` at `d59029c4` (file and function named at each fact), and one executed
check: `exchange/CLAUDE_WEB_TOOLS/r052/report_columns.py`, corrected, with its output
`report_columns_output_20261222_v2.txt`. No data file was read and no tree was touched.

## 1. Position in brief

1. **The draft is accepted as the base text** for R-052's aim, objectives and requirements, with the eleven
   amendments of section 3 (CA-01 to CA-11). None overturns it; most stop a sentence growing into machinery.
2. **F01 to F13 are accepted in full** (section 2). Five of them correct errors of Claude's.
3. **None of the owner's directions is challenged.** Reading the prevailing tree, the in-tree area, portability and
   "no forecast recalculation" are all workable with what the system already has (section 4). Three cautions go with
   them: CA-01 (one-way), CA-08 (a stale or copied database) and section 4.2 (any new root command, R-051's
   included, touches the engine's fingerprint once).
4. **Proposed finish for now:** the reviewer issues the draft as v0.2 with the agreed amendments; the owner accepts it
   with its list of differences; R-052 pauses; R-051 resumes. Section 5 lists what waits.

## 2. Response to F01 to F13 (request B)

All accepted. Checked in the code:
- **F06:** `research_job.py` line 457 reads the results on file and line 458 then removes the game's identity; line
  992 writes it after the series. So an early refusal can leave the old identity, as the reviewer says.
- **F07:** `reporting/track_table.py` lines 221 to 233: the expected count rises from F even after retirement, and
  the draw is then counted as missing "retired". A report's "missing" and a storage hole are different things.
- **F09:** `research/scoring.py` (its head, citing R2 section 2.5): Oz Lotto's supplementary numbers serve the prize
  division only and are not stored. Raw supplementary labels leave the proposed coverage; the recorded
  supplementary match counts and the divisions stay.
- **F10:** `variant_lists.make_header` gives `first_target` to the forecast header only; `game_state.py` line 67 says
  held is always false. There is no stored supported or held status.
- **F13:** confirmed by the corrected script: the same 615 and 466 names in both orders, first differing at
  Powerball column 38 and Oz Lotto column 34 (logical `MR0.W1`, physical `last_ten`).

**Claude's errors, now corrected or withdrawn:**
- Inventory 2.3 said each variant has a status "supported, retired, held". Wrong (F10).
- Inventory 2.2 had Oz Lotto's raw supplementary numbers in. Withdrawn (F09).
- Inventory section 1 said the identity is removed "when the work begins". Precisely: after the results on file have
  been read successfully (F06).
- `report_columns.py` printed the track table's logical order as if it were the CSV's. The script now prints the
  physical order and where the two first differ; the first output is kept, and the new one is beside it (F13).
- Notes 0.6, R2 A2 said the runner's rulebook forbids it reading results. Imprecise: rules 5 and 11 protect the real
  trees, and section 2A allows named scratch work with real results under a task file (F03).

## 3. Amendments to the draft (requests A, C and E)

- **CA-01 (REVISED by the owner at 15:58: read section 8 instead).** As first written: a new constraint,
  C7: one way only. No method, engine, updater, report or study ever reads the database
  or anything in its area. The area will hold outcomes through draw N inside the same tree as the methods, so
  method-facing N-1 isolation must not rest on good manners. One sentence in the constraints, and one test when it
  is built (nothing under `src/methods`, `src/research` or `src/reporting` imports the component or opens its area).
- **CA-02. R17, derived answers.** "Retain enough to identify the query, definitions, inputs and exclusions" is met
  by the owner keeping a query file beside its output, with the launcher printing the build's identity at the top
  of every output. No query log and no store of answers.
- **CA-03. R7.** One trial run that prints its numbers. "Five years' growth" is two lines of arithmetic from the
  measured size a draw. Response-time targets are agreed only if a real question proves slow.
- **CA-04. Section 4 item 2, "frozen order including ties".** Structural checks only: every required barrel; one
  score a label; the ranking a permutation of the labels; scores never rising along the ranking; TOP and WORST the
  ranking's two ends in their recorded order. The loader never recomputes a ranking or breaks a tie again: that
  would be a second engine.
- **CA-05. Accepting a game, read directly under the lock.** Three existing facts and no more:
  - its results file agrees with its ledger (the reader's own check, `results_on_file`);
  - its `SCIENCE_IDENTITY.json` exists and agrees with the files (the existing comparison; the means stays open);
  - the most recent job-log line that covered this game records no failure for it.
  If the log is ambiguous, the loader says so and does not load that game.
- **CA-06. R18 is supported, as one piece of work with two uses.** The expected-key comparison R5 makes anyway is
  kept as coverage tables or views instead of being thrown away. The reviewer's seven kinds stand: a storage hole,
  a recorded NO_FORECAST, a method failure, retirement, a pending result, an unavailable historical report, a
  contradiction. Report endpoints come from `REPORT_INVENTORY.json` checked against the actual files.
- **CA-07. R2 A3, where the owner's queries and the database may live (facts).**
  - A copy of software deletes `src` whole and replaces it (`installer/copying.py`, `copy_software`).
  - A copy of data deletes and replaces each game's `variants` and `ov1` folders (`copy_data`).
  - A backup takes every file but the environment, the lock and Python's caches (`backup.py`, `files_to_back_up`).
  So the area lies outside `src` and outside those two folders. Installs and copies then never touch it, and every
  backup carries the owner's saved queries.
- **CA-08. A stale or copied database, without a new identity system.** After a copy of data, a restore or a new
  draw, the database in a tree may describe other evidence. The build stores the game's last draw, its results
  version and digest, and a digest of its `SCIENCE_IDENTITY.json`. The query launcher compares those with the tree
  as it is and says "current" or "built from other evidence: rebuild" before any query. One comparison.
- **CA-09. Two things the in-tree area brings (so they are not missed at design).**
  - DEV is in Git: the area must be ignored by Git, by `a_p_r_i_r_DEV/.gitignore` (which exists) or a file inside the
    area, never by the frozen top-level file. Draw outcomes and generated files are never committed.
  - The local runner's rulebook (rule 5) names `source_data`, `results` and `transitory_data`. The area holds draw
    outcomes, so the rulebook needs one line naming it when the facility is built: a change for the owner to ratify.
- **CA-10. Dates as sortable text:** agreed as a convention for any future administrative field. It adds no field.
- **CA-11. DB Browser for SQLite:** optional and not shipped by the project. As far as Claude knows it is offered as
  a no-installer ZIP for Windows, which suits "I install nothing"; to be confirmed if the owner wants it.

**Classification (request A).** Nothing in the draft is wrongly promoted to an owner decision: its table of standing
separates his decisions, his directions, the supported direction and what is still proposed. One duplication to
remove in v0.2: section 3's coverage table and the inventory's section 2 would be two in and out lists. The inventory
v0.2 (section 5) becomes the one list, and the draft points to it.

## 4. R19: an independent assessment of what exists (request D)

Facts first, then the routes. No design is chosen here.

### 4.1 Reading the prevailing tree

- **The lock exists and fits.** `research/tree_lock.py`, `tree_lock(tree_root, purpose, when)`, is the lock every job
  takes; `enter_tree` checks that the folder is the tree its settings name. The loader holds that lock for the whole
  read and releases it when done. A job then refuses while a load runs, and a load refuses while a job runs.
  Queries need no lock: they read only the database. Using the lock is an import, not a change to shared code.
- **So the backup ZIP is withdrawn as the routine source** (Claude's question 5). Its only purpose was a consistent
  snapshot, and the lock gives that in every tree. A ZIP stays useful for repeating an investigation.

### 4.2 Fingerprints, parts and root commands

- **The engine's fingerprint** covers every file under `src` except the method families, `src/updater` and
  `src/reporting` (`research/code_identity.py`, `infrastructure_files`). A new folder under `src` enters it.
- **The updater and the reporting part each have a fingerprint of their own**, and a release has five parts: engine,
  updater, reporting, root, installer (`installer/layout.py`, `PARTS`).
- **The root files that run are listed in `code_identity.LAUNCHER_FILES`, a file of the engine.** Adding a launcher
  to that list changes the engine's fingerprint, and everything is made again once in every tree. This applies
  equally to any new root command from R-051. The manual and the two example settings files are root files listed
  only in `installer/layout.py` (`ROOT_FILES`), outside the engine.
- **What a full rebuild cost when last measured:** about 15 minutes on the 3900X at 10 workers (913 seconds,
  TASK_T046), with fewer methods than today's 106. Not measured on the i5. It reproduces the same results, which
  `deploy/compare_science_with_backup.py` can show.

**Three routes for a separate component:**

- **P1. A part of its own under `src`**, excluded from the engine as the updater and reporting are, with its own
  fingerprint, a sixth release part, and its launchers in the launcher list.
  - For: the proven pattern; the installer verifies it and DEV's approval covers it. Afterwards a change to the
    database facility alone recalculates nothing, by construction.
  - Against: one edit of `code_identity.py`, so one full rebuild in each tree, once, at the first release.
- **P2. Inside `src/reporting`.** No engine change, but every change to the facility changes the reporting
  fingerprint, and all reports are made again. **Not recommended.**
- **P3. Outside `src`,** in a folder of its own that the installer carries as a new part defined in
  `installer/layout.py`, with its launchers listed there beside the manual.
  - For: no engine change and no rebuild at all.
  - Against: a new shape. Software outside `src`, root commands listed in two places, and import paths of its own.

**Claude's lean, to be tested at design:** P1 if R-051 adds a root command anyway, since both changes then share one
release and one rebuild; otherwise P3 deserves a serious look. **So R-051's turn 2 should come before this choice.**

### 4.3 Backups

Every after-job backup will carry the in-tree area. Measure the database's size in the trial before deciding
anything, as the owner directs. One point of timing: leaving the area out of backups later would be an edit of
`backup.py`, a file of the engine, and so another full rebuild. The measurement should therefore come before the
first release, not after it.

### 4.4 Portable tools

- **Python:** `sqlite3` is in Python's standard library, so the tree's own environment needs no new package. STRICT
  tables need SQLite 3.37 or later; one line run on each PC at design time prints the version each tree's Python
  carries.
- **The command-line shell:** `sqlite3.exe` from the SQLite project's precompiled Windows tools is one file, in the
  public domain, with no installer, registry entry or PATH change. It must be at least as new as STRICT needs.
- **How it reaches the trees:** it travels in the release like any other file of the component, so QA and both PRODs
  receive it by an ordinary install. It therefore has to be present in DEV. The owner downloads it once; neither AI
  can place a program on his PC.
- **Git:** either commit the one file, or keep it out of Git with its SHA-256 committed and the release refusing a
  missing or different file. A design-stage choice. Claude leans to committing it: one small file, fingerprinted
  like the rest, and a clone of DEV is then complete.

### 4.5 When a database is built

Start with an explicit command (recommended). An automatic step after research can be added later if wanted. Either
way a failed database build must never change a research job's result or its exit code.

### 4.6 Tests and documents

- The component's tests go in `tests/` (outside every fingerprint), on invented data, and it travels the ordinary
  route: DEV, then QA, then each PROD.
- The manual gains its commands. R-051's inventory of commands gains them too.

## 5. The five questions, and what waits for the resumption

- **Q1 (what is in and out):** the corrected list. To be written as inventory v0.2 when R-052 resumes: v0.1 with
  F09 to F13 applied, as the single in and out list for the owner's informed choice before design.
- **Q2 (ranking history):** H1, worded as the reviewer has it: every validated, current ranking CSV at the endpoints
  retained, with the coverage shown. Subject to the count.
- **Q3 (dates and write-times out):** agreed, and the owner accepts.
- **Q4 (lists with no installed software):** named and counted apart. A missing list for an installed variant that
  owes records is a fault.
- **Q5 (the source):** the prevailing tree, read under the tree's lock (section 4.1). Claude's ZIP proposal is
  withdrawn.

**Waiting, in order, after R-051:** inventory v0.2 and the owner's coverage choice; the counting script, on his go;
then the design on Fable, including the route of section 4.2 and the area's place.

## 6. Differences from what the owner decided or was shown before (one line each)

- CA-01 adds a constraint he has not seen: nothing in the science ever reads the database.
- CA-05 narrows "a clean covering job" to three named existing checks.
- CA-08 adds a "current or stale" message at query time.
- CA-09 names two consequences of the in-tree area: a Git ignore entry, and one line in the runner's rulebook.
- Section 4.2: a new root command changes the engine's fingerprint once (true of R-051's as well); routes P1 and P3
  are both open, and Claude suggests R-051 is settled first.
- Section 4.3: the backup measurement comes before the first release, because excluding the area later would cost a
  rebuild.
- Section 4.4: the owner downloads `sqlite3.exe` once into DEV; whether it is committed to Git is open.
- Claude's question 5 (a 3900X PROD backup ZIP as the source) is withdrawn in favour of his direction.
- Inventory v0.1 is superseded where F09 to F13 correct it; v0.2 follows at the resumption.

## 7. How the process went (Claude's note)

- The reviewer's check found five errors in Claude's inventory and notes, one of them (the column order) by running
  Claude's own script against the real header. The evidence rule earned its keep.
- The owner and the reviewer working directly moved faster than relaying each point through Claude.
- A risk to close: three papers now describe the structure (notes 0.6, the review, the draft). The proposal of
  section 1 item 4 brings them back to one.

## 8. Addendum, 22 December 2026, 16:05: the owner's two replies (entry 1352)

**The owner (15:58), on CA-01:** "sort of. I can imagine future studies etc accessing it in addition to an evolving
set of hopefully-well-named sql/py things which gets developed and perhaps sit in a db area for future use (and get
deployed if deemed good enough to keep even if only to research and prove a negative/null."
**On the rebuild:** "I am unfussed about a rebuild".

**CA-01 revised. C7 protects the forecasts, not the database.**
- No forecasting method, and nothing the engine hands to a method, ever reads the database or its area.
  Method-facing N-1 isolation is untouched. One test when it is built: nothing under `src/methods` or `src/research`
  imports the component or opens its area.
- **Studies and saved analyses may read it.** That is what it is for.
- A study whose figures are to count as results stays a reviewed program, as E_68's is. The checked build it reads is
  then part of what it rests on, so it reads only a build that passed R5 and is current (CA-08).
- A note for the design, not a requirement now: a study that reads the database needs it built first, which bears
  on when a database is built (section 4.5).

**CA-12 (new; cut down at the owner's word, 16:03). A free work area, and installed things.**
The owner: "I think we need to be very very careful of over-engineering this to death including automated admin
checks and controls ... to me a "free work area" concept whilst carrying "installed" things (some sql py mat md etc)
seems obvious."
- **A free work area** inside the database area: the owner's, for anything. No rules, no naming enforcement, no
  checks. Nothing of the system reads it, validates it, tidies it or deletes it. Backups carry it.
- **Installed things:** whatever files of the facility lie in DEV (SQL, Python, BATs, Markdown and the like) travel
  in a release to QA and each PROD, as all software does. Keeping an analysis is no more than putting its file
  there and committing it.
- **No machinery:** no promotion procedure, no register of analyses, no approval flag, no required header.
- Claude's first wording (two tiers with a naming and description rule, and a stated route) is withdrawn as more
  than is needed.

**Section 4.2, Claude's lean changed.** With the owner unfussed about one rebuild, **P1 is the simpler choice**: a
part of its own under `src` with its own fingerprint, as the updater and the reporting part already have, at the cost
of one full rebuild in each tree at the first release. P3 stays on the table only if the design finds a reason for
it. R-051 no longer needs to come first on this account; the owner returns to it next anyway.

**The owner's question to the reviewer** ("isn't the installer smart enough to know only a readme had changed and not
start a rebuild/recalculate and if it is then this could perhaps be the same ?"). Yes, and that is the mechanism
P1 uses:
- Every part has its own fingerprint: the engine, each method, the updater, the reporting part and the root files.
  After an install the tree's job runs, compares each stored fingerprint with the software now in the tree, and makes
  again only what depends on a part that changed.
- A change to the manual alone changes the root files' fingerprint, which no research job reads, so nothing is
  recalculated. (The README is not carried by a release at all; the manual is the true example.)
- A change to the reporting part alone makes the reports again and no forecast. A change to the updater alone makes
  nothing again.
- The database facility as a part of its own behaves the same way: a change to it alone would at most rebuild the
  database. The one rebuild of everything comes only from teaching the engine's own file about the new part.

**Two more differences for the owner's list (section 6):**
- CA-01 as revised allows studies and saved analyses to read the database; only methods and the engine may not.
- CA-12 adds a free work area and installed things, with no admin checks or controls (his words, 16:03).

## 9. Addendum, 22 December 2026, 16:40: the known state, R-052's infrastructure needs, and R-051 (entry 1355)

**The owner (16:31):** "how about instead, you and reviewer clarify R052 to a known state to agreed with me (before and
not including detailed design other than perhaps for "infrastructure" and to clarify the overlap with R051). Then
with that overlap clarified/defined as best we can then we pause r052 and return to R051 with that clarified
overlaps and reconsider/redesign R051 to accommodate ?" **Claude agrees.** This replaces entry 1354's proposal that
R-051's turn 2 work the groundwork out.

**The known state has three parts:**
1. The aim, objectives and requirements: the reviewer's draft as v0.2 with the agreed amendments (CA-01 as revised,
   CA-02 to CA-11, CA-12 as cut down), accepted by the owner with its list of differences.
2. R-052's needs from the tree's infrastructure, and where each meets R-051: the list below, agreed by both AIs and
   the owner. Needs, not a design.
3. What is deliberately left open: the in and out list (inventory v0.2), the data model, the loader, the views, one
   database a game, where exactly the area lies, every name, and when a database is built.

**R-052's infrastructure needs (I1 to I9), each with its meeting point with R-051.**

- **I1. Root commands of its own** (at least: build a game's database; open the query shell). The list of root
  commands is in an engine file (`code_identity.LAUNCHER_FILES`).
  **Meets R-051:** yes. R-051's root command for copying data in and for `--check` is an addition to the same list.
- **I2. A release carries the facility's files and a tree verifies them on receipt:** Python, SQL, BATs, Markdown,
  a shell start-up file, and one portable program (`sqlite3.exe`).
  **Meets R-051:** yes. The reviewer's R051-F02 asks where a tree's own copy command gets its receiver and reader
  from: that too is something new carried into every tree. One way of carrying a new part should serve both.
- **I3. An identity of its own**, so that a change to the facility alone recalculates nothing, an install can see
  whether it differs, and the installed record names it.
  **Meets R-051:** in the engine files. Teaching the engine about a new part, and R-051's change to the W3 notices
  (`research_job.py`), are both edits of the engine and can share one release and one full rebuild.
- **I4. An area inside the tree** for generated databases, working files and the owner's free work area. No install,
  copy of software or copy of data touches it; backups carry it; Git ignores it in DEV.
  **Meets R-051:** yes. R-051's copy of data must leave the area alone, and it is the commonest thing that makes a
  database stale. CA-08's one message at query time covers that; R-051 needs no extra step for it.
- **I5. The file-form standard** (`doc/FILE_FORM_STANDARD_v0_2.md`, RAT-49; `deploy/file_form.py`) names no `.sql`,
  `.exe` or database kind, and a kind it does not name is refused. The facility's installed files need their kinds
  named (SQL as CRLF text, the program and a database as binary), and the standard should say that the free work
  area is outside it, so that the area stays free. A change to a ratified document: the owner's decision.
  **Meets R-051:** no.
- **I6. The tree's lock, held for the whole of a load** (`research/tree_lock.py`; used, not changed).
  **Meets R-051:** no.
- **I7. The operations manual** gains the facility's commands. **Meets R-051:** yes: its inventory of commands, and
  whatever it decides about making commands easy to find, cover these too.
- **I8. The local runner's rulebook** gains one line naming the area as unreadable in a real tree (it holds draw
  outcomes). The owner ratifies it. **Meets R-051:** no.
- **I9. Tests** in `tests/` on invented data, and the ordinary route DEV, QA, each PROD. **Meets R-051:** no.

**So R-051, when it is reconsidered, is asked to settle three things in a way R-052 can reuse:**
- how a root command is added (I1);
- how a new part is carried into a tree, verified and named in the installed record (I2, I3);
- which edits of engine files go into its release, so that the one full rebuild is shared where that is easy (I3).
Everything else in the list is R-052's own.

**One more difference for the owner's list (section 6):** I5 would change a ratified standard, by adding three kinds
of file and one sentence about the free work area.

END.
