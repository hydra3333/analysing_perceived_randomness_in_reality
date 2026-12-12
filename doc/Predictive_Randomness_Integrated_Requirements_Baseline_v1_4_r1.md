# Self-repair and the ZIP work: the one requirements baseline (v1.4 r1, as ratified: RAT-160, amended RAT-161, RAT-162, RAT-164, RAT-167, RAT-168)

**v1.4 r1, 12 December 2026, on Opus 5.5, RATIFIED by the owner with RAT-168 (22:51, decision log entry 1065):**
v1.4 with ONE line added to REQ-21, marked "(RAT-168)": what the receiver and `Make_Release` check of a `.venv`, as
the owner approved (entries 1060, 1061, 1063; the list of differences v0.5, line 25). Nothing else changed. It is the
candidate `exchange/Predictive_Randomness_Integrated_Requirements_Baseline_v1_4_r1_CANDIDATE_20261212.md` with only
this paragraph and the title's status words changed; v1.4 stays in `doc/` as history.


10 December 2026, 22:30. Issued by the Claude web chat, the reviewer having confirmed its exact words (entry 965).
**v1.2 is v1.1 with the amendments of RAT-162** (decision log entry 961): the project owner's YES, after he stopped the
design for over-engineering (entries 956, 957), to the ordinary reconciliation of draw holes after a results repair in
place of an automatic full remake, and to the consequences listed with it. **What changes, requirement by requirement:**
REQ-05 (no full remake merely because a repair happened); REQ-06 (a confirmed official change in a PROD: a fresh tree,
by the owner's choice); REQ-07 and REQ-33 (only the newest download kept); REQ-09 (no note of owed work; owed work is
what the stored work and the reports' inventory show); REQ-10 and REQ-15 (a plain notice for any start or retirement
difference; no record of deliberate changes); REQ-18 (a backup's facts read from its contents and name); REQ-20 and
REQ-21 (no pending state; Scheduled Tasks off during receiving maintenance; the planned pause the one exception to a
half-install keeping the lock); REQ-23 (the seed a hand copy); REQ-27 (the same path-and-CRC check); REQ-34 (no
owed-work note); REQ-36 (no interruption campaign); with section 1, the accepted risks, the owner's decisions, the
glossary and appendices B, C and D brought into line. Each changed place says "(RAT-162)". Everything else stands as in
v1.1. It is a requirements document: nothing here is designed, built or authorised on any PC.

Earlier versions, for the record: v1.0 approved by the owner on 10 December 2026 at 16:50 (RAT-160, entry 942); v1.1
amended REQ-18's first point (RAT-161, entry 950).

**v1.3, 11 December 2026, 22:30, by the Claude web chat on Opus 5.5: v1.2 with the amendments of RAT-164** (decision
log entry 1000): the owner's YES to the change proposal CP-1 with the reviewer's CP1-B01 to CP1-B03: a release is one
ZIP, unpacked by the owner, and its separate SHA-256 file goes. What changes: REQ-17's last point, REQ-18's first
point, REQ-19's first point, REQ-20's first and third points, the accepted risks' release row, your decisions (entry
1000), appendix C (one row) and appendix D points 4 and 6. Each changed place says "(RAT-164)". Everything else stands
as in v1.2. Nothing here is designed, built or authorised on any PC.

**v1.4 CANDIDATE, 12 December 2026, by the Claude web chat (begun on Fable 5.2, finished on Opus 5.5): v1.3 with the
corrections the owner decided on 12 December** (decision log entries 1034 to 1040), proposed for his ratification as
RAT-167 together with **the list of differences he approves** (the new rule, entry 1036):
`exchange/Claude_RAT167_List_Of_Differences_v0_1_20261212.md`. **Why:** v1.2 had added to REQ-21 the sentence "The
installer and the copy run without the tree's `.venv`", and to appendix D note 6 a copy "by the same receiver run from
a release folder outside the tree", both under the heading of RAT-162, though neither was part of what he decided
then; the first contradicted his decision of entry 934. **What changes:** REQ-04 (the text-file standard stated as
RAT-142 has it); REQ-12 (a lost record of what was asked for, as S4 and RAT-163 have it); REQ-18 (a backup's
check-only in two forms); REQ-20 (the preliminary plan before a pause; `--older` before the pause); REQ-21 (which
Python runs what; an extra package a warning only; the pause stops and is run again); REQ-25 (the copy runs from the
unpacked release, his decision of 12 December; what each scope asks of the source; the order for a copy that
pauses); REQ-27 (the restore's check); REQ-36 (the release tests after RAT-164); your decisions (entries 1036, 1038,
1039); appendix B row 48; appendix D note 6. Each changed place says "(RAT-167)". Everything else stands as in v1.3.

**v1.4 CANDIDATE r1, 12 December 2026, by the Claude web chat on Opus 5.5 (step 2e): the reviewer's review of the
candidate (R167-B03, C01, C02) and your decisions on the BAT rule (entries 1042 to 1045).** What changes: REQ-04
(RAT-142 by reference, with its `.sh` exception); REQ-12 (LAST by default); REQ-18 (no facts file, as you confirmed;
a pair check not completed; its sources); REQ-21 (one rule for "at the list"; who makes a `.venv`; the environment
scripts; a copy of data alone; a job's remedy); REQ-22 (a STOP in a QA or a PROD, your L1); REQ-30 (a local drive,
your L4); your decisions (entries 1043, 1045); appendix D note 2. Each changed place says "(RAT-167 r1)". The list
of differences is `exchange/Claude_RAT167_List_Of_Differences_v0_2_20261212.md`. The v1.4 candidate stays unchanged
as the record.

**v1.4, RATIFIED by the owner on 12 December 2026, 16:21 (RAT-167, decision log entry 1048), with the list of
differences v0.3 (`exchange/Claude_RAT167_List_Of_Differences_v0_3_20261212.md`), which the earlier paragraphs'
references to v0.1 and v0.2 are read with.** This file is the candidate r1 with only the title's status words and
this paragraph changed.

## 0. What this is

**One coherent set of requirements** for the one integrated design. It merges, and replaces as the thing the design
works from: the 26 working proposals (joint document v1.1), the 57 risk rows (register v0.7), the 20 ZIP requirements
(v0.9), the reviewer's six notes on them, and every decision you have made since (entries 924 to 938). Nothing in it
is new policy: where two agreed things touched, it says how they fit; where a later decision of yours replaced an
earlier text, the later one is written here and the earlier one is listed as superseded (appendix C).

**One numbering:** REQ-01 to REQ-37. Every older code (proposals, risk rows, ZIP requirements, the earlier G, U, TPC
and ZC codes) is mapped to these once, in appendices A and B, checked by the script that wrote this document: none is
left out.

**Section 1** lists the seven places where this document says something that no earlier document said in those words;
everything else had been agreed before it was written.

## 1. What was new in this baseline

- **REQ-05:** One path serves a first fill and a repair: the same whole fetch and the same checks. They differ in what
  is said. (RAT-162: a repair no longer owes a full remake; the ordinary check of REQ-08 decides what is made again.)
- **REQ-10:** A copy of data brings the source tree's record but keeps the receiving tree's own start and retirement
  files. (RAT-162: no inference is withheld and nothing is recorded about it; any difference is a plain notice that
  claims no cause.)
- **REQ-11:** A deleted `.venv` and a lost record of what the tree holds are named, each with its remedy.
- **REQ-21:** (RAT-162: replaced.) While an install waits for you to rebuild `.venv`, no pending state is kept; you
  keep the tree's Scheduled Tasks off and start no ordinary run until the installer has finished.
- **REQ-22:** The software check does not treat DEV's ordinary development as damage; missing files, approvals and the
  true stops still apply there.
- **REQ-24:** DEV at the first install: not made afresh; new software from Git, a new settings file, its `.venv`
  brought to the list, one recalculation expected.
- **Appendix D:** (RAT-162: its first note is withdrawn; no such mechanism is built.)

## 2. The requirements

Each says what is required, where it is dealt with (in each tree; in moving software and data between trees; both; a
standing rule), its status, and where it comes from: "From" lists every working proposal (joint v1.1), ZIP requirement
(Z01 to Z20) and reviewer's note (C1 to C6) that maps to it; the earlier G, U, TPC and ZC codes are in appendix A
only.

### A. The aim, and the rules that stand

**REQ-01. It just works, in proportion**
- You run the ordinary commands. Whatever the system can see is missing, damaged or out of date, it puts right by
  itself where it can, and tells you. A recalculation, however long, is an acceptable price.
- It cannot repair what it cannot detect, and it says plainly where it could not finish.
- **In proportion:** this is a non-critical, recoverable home research system. Realistic likelihood and consequence
  decide how much protection a risk gets. That a whole tree can be made afresh (REQ-23) is itself a strong remedy, and
  it is why most protections here stay light.
- *Where:* both: they must agree. *Status:* decided by you. *From:* proposal 1.

**REQ-02. One DEV, independent trees, ZIPs only**
- One authoritative DEV, on the 3900X, under Git. Any number of QA and PROD trees, on either PC or the same PC, each
  run on its own. The 3900X keeps DEV, a QA and a PROD; the i5 gets a PROD, and a QA if you wish.
- No command of one tree reads, changes, locks or runs anything in another tree, on the same PC or another.
- Software and data move between trees only as ZIP files that you carry or copy.
- *Where:* in moving software and data between trees. *Status:* decided by you. *From:* proposal 17.

**REQ-03. The science rules stand**
- N-1 isolation, including metadata, seed and digest; games never pooled; TOP and WORST from one ranking (the same
  frozen method and model); the draw number as the only time axis; no new holdout; both summary series (OV-1)
  exploratory, with no error bound; only approved software; the sealed Mode H records never altered; no method's
  calculation is changed for the sake of ZIPs.
- **Truthful timing:** "made before its result" means before the result was on file in this tree, not necessarily
  before the draw itself; a forecast made again is labelled as made after; prospective claims stay honest.
- *Where:* standing rule. *Status:* decided by you. *From:* proposal 25.

**REQ-04. The safeguards stand**
- The one official source and its manners; no website work in a job run without fetching or in the reports; a website
  STOP ends fetching for both games in that job, with no retry; accepted data may still be worked on, and the run is
  not clean.
- The lock; your STOP; a job ends only workers it started itself and waits until they are gone before releasing the
  lock (kept when that cannot be proved); no automatic retry of a failed command; a left-behind lock is removed only
  by you, by the manual's procedure.
- Each tree uses its own folder, settings and `.venv`; workers and spread as configured (default 2, or 1 on a
  one-processor PC, spread automatic; the 3900X runs at 10; 4 is proposed for the i5, to be accepted there). The
  existing worker safeguards and the text-file standard stand exactly as ratified (**(RAT-167)** RAT-142, as its
  standard has it, (RAT-167 r1) with its exception that a Linux shell script (`.sh`) is LF: every other text file
  of a tree, the `.jsonl` lists included, is UTF-8 without BOM or NUL with CRLF line endings on disk; LF is only the
  canonical form records take inside the program when they are hashed).
- Neither AI nor the local runner ever runs the updater or searches for results; the runner works only in the scratch
  folder on named tasks; real-tree exercises are yours, each on its own GO; today's authorisations stand until
  replaced. Nothing runs on your PC without your GO.
- *Where:* standing rule. *Status:* decided by you. *From:* proposal 17.

### B. The official draw results

**REQ-05. A game's results file or ledger is lost or damaged: fetch the whole history again**
- The whole history of that game is fetched again from the official source and validated as today (complete, in order,
  from the game's first draw). This replaces today's refusal. No attempt is made to prove the new history equals the
  old.
- **A repair** (anything shows the game had a history: an earlier results file, a ledger, stored calculations or
  reports of that game) and **a first fill** (no trace of the game at all) share the one fetch and its checks; they
  differ in what is said: the message says "first fill" or "repaired", never the other.
- **REQ-06 still applies:** if a credible results file is still held (for example only the ledger was lost), every
  held draw is compared with the fetched history, and a difference STOPS before anything is accepted. A held history
  that agrees is accepted with the new draws.
- **(RAT-162) Nothing is made again solely because a repair happened.** The ordinary checks of REQ-08 and REQ-10, as
  at any run, make again whatever the accepted results no longer support, whatever is missing, and whatever fails
  those checks; if the draws are unchanged and the surviving work passes them, it is kept. A whole method, or the
  whole game, is made again wherever that is the simpler sound remedy.
- **That game only.** (An engine change or your explicit rebuild of everything still affects both games, as today.)
- *Where:* in each tree. *Status:* agreed; amended by you (RAT-162). *From:* proposal 2, proposal 3; entry 961.

**REQ-06. The website disagrees with a draw you already hold**
- Every ordinary update checks the current month and the five before it (further back if needed). If a fetched draw
  differs from a credible results file you hold, that game's update STOPS, names the game and the draws, and replaces
  nothing.
- **If you decide the website is right, you delete that game's results file** (or move it out of the tree). The next
  run does REQ-05 and says in a numbered warning which draws now differ from the earlier ACCEPTED results files the
  tree still holds (REQ-07), naming what it compared with, or that nothing was left to compare. A download is not such
  evidence. It never says "nothing changed".
- A deliberate deletion and an accidental one get the same treatment and the same warning.
- The STOP depends on the results file alone: a lost ledger is not a way round it. A results file that cannot be read
  or is invalid is treated as missing.
- A wrong draw older than the months checked, held in both file and ledger, is not found by ordinary runs (accepted);
  if you suspect one, deleting the results file has the whole history fetched again.
- The other stops are untouched (the website contradicting itself, an incomplete history, a file that cannot be
  written). Never another source; never an automatic retry.
- **(RAT-162)** A disagreement is a STOP, not proof that the official results changed: you decide its cause. If the
  official results really have changed, your remedy for a PROD is a fresh tree (REQ-23); deleting the results file
  remains available, in any tree. Nothing is disposed of automatically.
- *Where:* in each tree. *Status:* decided by you. *From:* proposal 8.

**REQ-07. What the updater keeps**
- A small number of its earlier accepted results files per game (the number is the design's): they are what the "which
  draws changed" warning compares against.
- Downloads are not evidence of acceptance. **(RAT-162)** Only the newest download of each game is kept: the next
  download replaces an earlier one, an unaccepted or disputed one included.
- Only the system's own known files are ever tidied. Backup ZIPs are yours: nothing deletes one. No archive of damaged
  files; no housekeeping duty for you.
- *Where:* in each tree. *Status:* decided by you. *From:* proposal 16, Z16, C5.

### C. Calculations and reports

**REQ-08. Every draw hole is filled**
- A draw missing where one should be (in a results file, in a method's stored forecasts and scores, among the reports
  you asked for) is filled, recalculated and re-reported. Old reports of the affected draws may be deleted and remade.
- Only what is affected is made again: a missing scores file is filled without discarding valid forecasts; a method
  whose stored work is damaged is recalculated; the summary series are rebuilt from the methods' work. Nothing is
  remade merely because something else is absent.
- **Not holes:** a draw a method properly declined, a draw not yet scored, draws before a method has enough history,
  draws after its retirement, reports you never asked for.
- *Where:* in each tree. *Status:* decided by you. *From:* proposal 4.

**REQ-09. Work that is owed is found and finished**
- **(RAT-162)** No separate note of owed work is kept. Owed work is what the stored work shows to be missing or no
  longer supported by the accepted results (REQ-08, REQ-10), and what the reports' inventory shows to be stale,
  pending or not yet made (REQ-12).
- Every command reconciles within what it is allowed to do: a job run without fetching may finish owed calculations; a
  reports-only run may finish owed reports and otherwise tells you what is owed and which command finishes it. The
  reports command never fetches or calculates; the updater by itself neither calculates nor reports, and new draws
  it adds are not a failure of it. A command never ends clean over unfinished or unsupported work within its own
  scope, and never certifies unsupported work as current.
- This is not a promise that every fault can be repaired or every interrupted command resumed. After an interruption
  you choose, at any point and in no required order: run the command again, restore a backup, or start a fresh tree
  (REQ-27).
- *Where:* both: they must agree. *Status:* decided by you; amended by you (RAT-162). *From:* proposal 5; entry 961.

**REQ-10. A check at the start of every job; deliberate changes are not damage**
- Before a job replaces its record of what it last computed, it compares what is on the disk with that record. This
  catches the quiet faults: a file edited so that it still looks valid, something gone missing. A method whose stored
  work differs is recalculated. The record is read before anything removes it or recalculates. It is not a promise to
  detect everything.
- **Deliberate changes are never "repaired" back:** new draws, a new version of a method, what an install or a copy
  was authorised to change, your retire or reinstate. A move to another folder or PC changes nothing and suppresses no
  check. Nothing is made again merely because a tree moved.
- **No tree identity is kept.** Where the record is quoted about a start or retirement draw (REQ-15) it is quoted
  without claiming it was made in this tree.
- **(RAT-162)** No record of deliberate changes is kept, and no cause is inferred. A start or retirement that differs
  from the job's last record is reported as a plain notice (REQ-15), whether it came from your retire, reinstate,
  install or copy, or from a loss. After a copy of data the arriving record is the source tree's, so such notices are
  expected; the start and retirement files in the tree govern.
- A tree restored by hand from its own backup is a coherent snapshot and is checked in the ordinary way; no note is
  needed and none is assumed.
- *Where:* both: they must agree. *Status:* agreed, with a point NEW in this baseline. *From:* proposal 6, proposal
  24.

**REQ-11. Deleting something is a supported fix**
- While no command is running, you may delete a results file or ledger, a method's stored work, the two summary
  series, the job's record, or reports; the next run makes them again and says so.
- **Not fixed by deleting, because they are not made from anything else:** software, settings files, approval marks,
  the lock, and the files that record a method's start draw and retirement.
- **NEW (two cases named):** a deleted `.venv` is rebuilt by you with the two environment scripts (REQ-21); a lost
  record of what the tree holds (REQ-20) is put right by running the release's installer again.
- *Where:* in each tree. *Status:* agreed, with a point NEW in this baseline. *From:* proposal 7.

**REQ-12. Reports are made again when missing or known to be damaged**
- A missing report is regenerated. **(RAT-167, as accepted at RAT-163)** If the note of which reports you asked for is
  lost and evidence of earlier reports survives, all ranking reports, the latest workbook if enabled and any known
  requested historical workbooks are made; if no evidence survives, what was asked for (LAST by default, RAT-167 r1)
  is made and the commands that bring back the rest are named (`Run_Reports ALL`, `ALL --workbooks`, `DRAW n`). An
  `ALL`, a `DRAW n` or `--workbooks` asked for is made as asked (S4). A fresh tree does not need every historical
  report.
- The reports' status file is rebuilt from valid evidence, not from the files' presence alone; a lost "written at"
  time is shown as unknown, never invented.
- Missing optional settings mean the defaults; a settings file that is present but invalid stops the run.
- A report whose content is damaged while its name still looks right may not be noticed (accepted: `Run_Reports ALL`
  remakes the ranking reports and the applicable workbooks).
- *Where:* in each tree. *Status:* decided by you. *From:* proposal 12.

### D. Methods: retire, reinstate, start

**REQ-13. Retire and reinstate commands in every tree**
- Two commands, in DEV, QA and PROD alike, each acting only on the tree it is run in, under its lock, with a backup
  before a real change: retire a method; reinstate a method. Status is kept per method (family and variant).
- A retirement starts at that tree's own next draw, for both games (a game with no results yet takes its draw when it
  has them; never guessed). Repeating an unchanged state is harmless. A method that is not installed is refused.
  Either command also settles a garbled retirement file.
- Each says "this tree only: the next release from DEV may change it", and says what work is now owed.
- In DEV you run the same command and commit. A release carries every method's status and an install makes the tree
  agree with it (REQ-20). Today's `Retire.bat` (DEV writing into every tree) is replaced.
- *Where:* both: they must agree. *Status:* decided by you. *From:* proposal 11, Z06.

**REQ-14. What reinstating means**
- **As if the method had never been retired** (the same version of the method): it keeps its valid start draw (if that
  is lost, REQ-15); the draws it missed are forecast and scored; those forecasts are truthfully labelled as made after
  their results were on file; it counts in both regenerated summary series under their normal rules, the retired
  stretch included; the affected reports are remade.
- No history of "on" and "off" periods is kept in the series (the logs still show the commands). The same holds
  whether the reinstatement comes from the local command or from a release; a version of the method that the tree
  cannot run as it stands is held back and named, not run. A new version of a method still starts counting afresh, as
  today.
- *Where:* both: they must agree. *Status:* decided by you. *From:* proposal 23, Z06.

**REQ-15. A start draw or retirement that differs is told, not put back**
- Nothing is put back locally (your option A). **(RAT-162)** If the job's last record, readable and for that game and
  method version, names a start draw or a retirement that differs from the files now (missing, or another draw), the
  job gives a plain notice, repeated at its end: the game, the method, what the record held and what the file now
  holds, "not put back", and the remedies if that is not what you meant. It claims no cause. The record is quoted, not
  trusted as this tree's own.
- **A lost retirement:** the method runs again from now; its missed draws are filled (labelled as made after) and the
  rankings and both summary series change accordingly. Remedies: the retire command in that tree (a new boundary; the
  old one and the old rankings do not come back), or your next install of a release that carries the method as
  retired. If DEV itself lost it, you retire it again in DEV.
- **A lost or garbled start draw:** the method counts from the draw after the last one held, with a warning even if no
  record survives; valid forecasts and scores are kept. A start draw missing with no record of it cannot be known as a
  loss; and a method's first establishment in a tree, a new version of it, or a game that has no draw yet are ordinary
  information, not warnings.
- **A garbled retirement file** still skips the method at every run, with a warning naming the command to settle it,
  and the run does not finish clean. (A retirement that has no draw yet for one game is not damage: it settles at that
  game's next draw, as today.)
- The warning is given by the job that notices; once that game's new record has been written it shows the method as it
  now is, so later jobs do not repeat it. An interrupted job may repeat or miss it. A loss with no record at all
  cannot be noticed (accepted).
- *Where:* in each tree. *Status:* decided by you. *From:* proposal 9, proposal 10, Z06, C5.

### E. Releases and installing

**REQ-16. Two kinds of ZIP, and only two**
- **A release:** DEV's approved software, made in DEV. One kind, always complete: it serves a fresh tree and every
  update alike, so releases never need applying in order. It is a complete offer: each tree takes what applies to it,
  and anything held back is named. No incremental, infrastructure-only or retire-only releases; no separate "exact
  standard" operation.
- **A backup:** a tree's own state, as today (the whole tree less `.venv`, the lock and Python's caches). Every tree
  makes its own, on demand and at the usual points of a job, relying on no other tree. A backup is made even when the
  tree is unhealthy: it is evidence and a way back, not a certificate.
- *Where:* in moving software and data between trees. *Status:* agreed by both AIs. *From:* Z01.

**REQ-17. What a release holds**
- Only approved software: the infrastructure, approved as it stands (the approving ended cleanly), including the
  installer, the launchers, the environment scripts with the exact package list (REQ-21), the manual and the example
  settings files; and each method approved as it stands. Unapproved work is left out.
- **Every method's status, active or retired, by name**, including methods whose software is left out. Never DEV's
  draw numbers, start or retirement files, settings or data.
- Its identity: the word RELEASE, DEV's PC name, and the local date and time it was made.
- The installer in a top-level folder of its own.
- **One ZIP file and nothing beside it (RAT-164).** It carries its own list of contents: each part's fingerprint and
  the release's exact membership. Its installer checks the unpacked release whole against that list and against
  DEV's approval before anything of a tree is read or changed. That catches a missing, changed or unlisted file in
  the unpacked release; it does not check the original ZIP's own bytes, is not independent of the release, and is
  not protection against a hostile archive: you use only project-made releases you trust. No signing, no keys.
- *Where:* in moving software and data between trees. *Status:* agreed by both AIs. *From:* Z02, C4.

**REQ-18. Checking a ZIP before it is used**
- **A release** is unpacked by you, whole, into a new folder outside every tree, by Windows' own `tar` or any
  ordinary means (an extraction error: delete the folder and unpack again), and is then checked whole by its own
  start program, by a program and never by eye, before anything of a tree is read or changed: **the same for a
  fresh tree, an existing tree and a PC with no tree** (amended, RAT-161, RAT-164). `Install_Release` and
  `Copy_From_Backup` (each a thin BAT with its Python program) are inside the release. A release folder and a
  target that contain each other are refused.
- **A backup's** simple facts (role, PC, optional instance word, when made, the release it held, each game's last
  draw) are read **(RAT-162)** from its contents and its name: the role from inside it, the PC that made it and the
  time from its name; a fact that cannot be read is said to be unknown, never guessed. (RAT-167 r1) No facts file is
  added to a backup: you confirmed this on 12 December 2026 (entry 1036, L3). It is checked when used:
  Python's own ZIP checks, the same safe-path rule, and the checks of
  whatever uses it. No checksum scheme for backups.
- **(RAT-167) Checking a backup on its own, in two forms:** with the backup alone, the path-and-CRC check and its
  facts, on the PC's own Python, with no tree, saying that its results pairs were not checked; with a tree named as
  well, each game's results pair checked by the reader the copy uses, on that tree's own `.venv` (RAT-167 r1: if that
  `.venv` cannot run the check, it says the pair check was not completed). Neither says the backup's stored
  calculations are current, neither refuses a backup on its pairs, and no tree is used unasked.
- **No ZIP is ever written over, and none is presented before it is complete:** written under a unique temporary name,
  published only when whole; a name already taken is refused.
- A ZIP's role is read from inside it, never from its name.
- *Where:* in moving software and data between trees. *Status:* agreed by both AIs; its first point amended by
  you (RAT-161, RAT-164). *From:* proposal 19, Z03, C4; entries 945, 946, 1000; (RAT-167 r1) 1036, 1043, 1045.

**REQ-19. One way to install: the release's own installer**
- You unpack a release (REQ-18) and start its installer from it, naming the one target tree; it checks the release
  whole first (RAT-164). The same way makes a
  fresh tree and updates an existing one. A PC needs only Windows, the listed Python, Chrome for the updater, and the
  ZIPs.
- The installer is never run from a backup; a backup is only ever read. (A tree restored from its own backup then runs
  its own installed software as normal.)
- A faulty installer is mended by a new release from DEV, never by editing a ZIP.
- The installer has a fingerprint of its own, like the updater and the reports: changing it never causes a
  recalculation.
- *Where:* in moving software and data between trees. *Status:* decided by you. *From:* Z04.

**REQ-20. What an install does, and does not do**
- **Your install is where DEV prevails.** In order: it checks the release (the unpacked release whole against its own
  list, RAT-164; each part's approval against its bytes); checks the target (the right kind of folder, not locked,
  which release it last applied, its Python and packages, REQ-21); shows you the plan. A look-only run stops there and
  writes nothing. **(RAT-167)** Where the tree's environment is not ready (REQ-21), the full plan cannot yet be made:
  you are shown a preliminary plan (what the pause will put in, and why) and told so; a look-only run stops there,
  writing nothing. An older release than the tree last applied needs your word before even the pause changes
  anything.
- The real run takes the lock, checks source, target and plan again under it, and makes the tree's own backup before
  changing an existing tree (if the backup fails it stops; nothing to back up for an empty folder or when nothing
  would change). Then it acts.
- Within what the release offers and the tree can take, it puts missing approved software back, replaces altered or
  older approved software, adds approved methods, and makes each named method's status agree with the release, whether
  or not that method's software came with it (retiring from that tree's next draw; reinstating as REQ-14).
- It never approves anything, never installs unapproved bytes, never removes or changes a method the release does not
  name (it names it and leaves it alone, and does not change it indirectly through a shared helper), and never
  installs an absent retired method just to retire it. A method that cannot be taken as it stands, for example because
  a shared helper it needs is held back, is itself held back and named.
- **The tree records what it now holds:** each part actually installed with its fingerprint (including anything held
  back, any extra method left alone, and software that came by a copy from a PROD), and the release last applied (its
  name and time; RAT-164). It records what was authorised, never whatever bytes happen to be on the disk. If the
  record is lost, nothing is approved by guessing: the remedy is the installer again, a restore, or a fresh tree.
- **An older release than the tree last applied is refused** unless you say so on the command line. The date in a
  release's name is a guide, not a guaranteed order; when unsure it shows both and asks.
- **If it stops after changing anything, the tree stays locked**, so no ordinary or scheduled job runs on a
  half-installed tree; the same holds for a half-finished copy (REQ-25). (RAT-162: the planned pause of REQ-21 is the
  one deliberate exception.) You clear the lock as the manual says for a
  left-behind lock, then run the same release again, restore, or make a fresh tree. Nothing unlocks or retries by
  itself.
- **An install that finished but left calculations or reports owed** is not half-installed: an ordinary job finishes
  the owed work (REQ-09); the run is not clean until it is done.
- Running the same release again is safe: it does only what is left, changes no boundary that is already right, and
  reconciles any local retire or reinstate done since.
- Afterwards, **in an established tree,** the tree's own job runs without fetching, as today, using the newly installed
  software; fetching is your ordinary run. **(RAT-162) A fresh tree gets no automatic job:** your first ordinary run
  fetches both games' histories (or catches up from a checked seed copied by hand, REQ-23) and establishes its
  methods.
- *Where:* both: they must agree. *Status:* agreed by both AIs. *From:* proposal 11, proposal 13, Z05, C1, C2, C4.

**REQ-21. Python and packages: the same exact versions on every PC**
- One short list names the exact Python version and the exact version of every package the project and its tests use,
  including what those packages bring with them. It travels in every release, so every tree on both PCs installs the
  same versions. One project script installs exactly those, ready-made packages only, on every PC; an incomplete or
  inconsistent result is reported as a failure, never as done. **(RAT-167 r1) A `.venv` is at the list** when its
  Python is the listed version, every listed package is installed at its listed version, and nothing is
  inconsistent; a package installed but not on the list is, alone, a warning; a failed install, a missing or wrong
  listed package, another Python or an inconsistency is a failure. Nothing removes an extra package. (RAT-168)
  `Make_Release` and the receiver apply this test to the exact Python and listed versions, and warn of extras; the
  dependencies' consistency is tested by the dependency script (when it installs, and with VERIFY), not by them.
- **Running the script brings a tree to DEV's listed versions.** Upgrading is deliberate: DEV changes the list, tests,
  and releases it. A package change alone causes no automatic recalculation; DEV judges whether it changes the science
  or the numbers in any way that matters, and a recalculation follows where it does. Python stays at 3.15.2 until the
  upgrade you have already scheduled after the stock-take.
- **An install that finds the tree's `.venv` not at the list** (RAT-167 r1, as above: a listed package older, newer,
  missing or broken, or another Python; an extra package is not a reason), and a copy that brings software (with
  the package list that belongs to it), first checks,
  plans (the preliminary plan, REQ-20), locks and backs up as REQ-20. It then puts in only the environment scripts,
  which carry the list (RAT-167 r1: the four BATs, two of them with the Python program that does their work),
  changes nothing else, releases the lock, ends as "not finished", and tells you exactly what to do: install the
  listed Python if it differs, delete `.venv`, run `create_venv.bat`, run the dependency script, run the same
  operation again. A fresh tree takes the same path. Nothing installs packages unattended: (RAT-167 r1) neither the
  installer, the copy nor any ordinary command deletes, makes or fills a `.venv` by itself; you do, with the
  environment scripts (in a fresh tree you make it; in an existing tree you delete it first). **(RAT-167, restoring
  entry 934)** The installer and the copy run with the tree's own `.venv` Python, using the release's code; only their
  first checks and this pause are made without a working `.venv`, on the PC's own Python. The operation stops and is
  run again; it never waits at a question (entry 1039). **A package installed but not on the list is a warning only**
  (entry 1036): never a reason for this pause, for DEV's release command to refuse, or for the dependency script or its
  check to report failure. A fresh folder left paused on purpose (holding only what the pause put in, and the
  `.venv` and settings you then made) is resumed by running the same release again; a folder holding anything else
  is never taken for one, and is refused. Environment scripts only partly put in are a failed operation, not a
  pause: the lock stays (REQ-20). A copy of data alone never changes the environment; the target must already be
  able to run its own job (RAT-167 r1: a target whose `.venv` is not at its own list is refused with instructions,
  never paused). An existing tree's settings file stays under REQ-30; the pause never writes or replaces it.
- **(RAT-162)** No pending state is kept. While the tree waits for you, its Scheduled Tasks are off and you start no
  ordinary run until the operation has finished; that is your maintenance procedure, in the manual. A failure after a
  change other than this planned pause keeps the lock (REQ-20).
- Outside an install, a job warns if its Python or any listed package differs from the list; the job log records them,
  as now; (RAT-167 r1) the remedy it names is the tree's own environment scripts, and no ordinary command puts in or
  replaces a script. Software that arrives by a copy or a restore is run with the package list that belongs to it.
- *Where:* both: they must agree. *Status:* agreed, with a point NEW in this baseline. *From:* Z15, C1, C2.

**REQ-22. Ordinary runs notice missing or changed software; they never install**
- During an ordinary research, updater or reporting run, where the system can tell that installed software is
  unexpectedly missing or altered (against the record of what the tree holds, REQ-20), it says so before trusting or
  discarding any affected work, **stops** in a QA or a PROD (every command but `Backup`; RAT-167 r1: your decision L1,
  entry 1036, in place of "warns or stops as fits"), and names your remedy: the release's installer.
- It never installs or approves anything by itself. Not every absence can be detected.
- DEV is different: its software is Git's, and ordinary development changes there are not damage. But a missing
  required file, an approval that no longer matches, and the true stops apply in DEV as anywhere; a lost approval mark
  is made again only by you (`Make_Installable.bat`).
- *Where:* both: they must agree. *Status:* decided by you. *From:* proposal 13.

### F. Trees: making, copying, moving, recovering

**REQ-23. A fresh tree**
- Made by the release's installer into an empty folder whose name ends in its role. Nothing runnable is left until its
  software, settings and `.venv` are complete. You write its settings from the example and build its `.venv` (REQ-21);
  its first job fetches each game's whole history from the official source and calculates everything.
- Each method's start draw is today's rule: the last draw the tree holds when the method is first settled there, so a
  fresh tree's methods count from the draw after its first history. A fresh tree does not receive retired methods.
- **If you choose** (for example if the official source no longer serves a whole history), the two results files and
  their ledgers may be taken from a PROD's backup instead, checked first: **(RAT-162)** a hand copy described in the
  manual, after the software is installed and before the tree's first job. A STOP from the official source stays a
  STOP: no automatic fallback or retry.
- A fresh tree never receives another tree's calculations. Its history and its summary series start truthfully as new.
- *Where:* in moving software and data between trees. *Status:* decided by you. *From:* proposal 20, Z07, Z08, C3.

**REQ-24. The first install of the new system**
- **The 3900X's QA first, then its PROD, start fresh** (REQ-23): a last backup; the old tree renamed so that its
  launchers refuse, its Scheduled Tasks off; nothing deleted. **The i5's PROD starts fresh** the same way. One
  procedure for every new tree; each is accepted by its own first job, both games.
- Nothing is carried over from the old trees; no reading or conversion of today's backups. The old trees and their
  backups stay as the record of what went before; they are used with their own old commands, not the new ones. You
  decide when, if ever, to delete them.
- **What starts again:** each fresh tree's methods count from the draw after its first history, so its second summary
  series starts anew; its forecasts for past draws read as made after their results.
- **NEW (DEV spelled out):** DEV is not made afresh and gets no identity of its own. It takes the new software from
  Git, has its settings file rewritten from the new example (REQ-30) and its `.venv` brought to the listed versions by
  you; its data, its start and retirement files and its backups are kept; the engine change is expected to recalculate
  DEV's stored work once, as any engine change does.
- *Where:* in moving software and data between trees. *Status:* agreed, with a point NEW in this baseline. *From:*
  Z09, C3.

**REQ-25. Which ZIP may go where, and what each carries**
- A release: software into a QA or a PROD (DEV's software is Git's). A PROD's backup: data into DEV; data, software or
  both into a QA; both together into a PROD (a replacement). A QA's backup: data into DEV; otherwise only its own
  restore. Any tree's own backup: its own restore. The two results files and ledgers alone, from a PROD's backup, into
  a fresh tree if you choose (REQ-23). Never DEV or QA data into a PROD. No source is ever required for a PROD: it can
  always start fresh.
- **Data** means the accepted results and the calculations. It never brings the source's software, start or retirement
  files, settings, report preferences, logs or `.venv`; the receiving tree keeps its own and works out what to make
  again.
- **Software or both** from a PROD brings its software with its start and retirement files and its package list; it is
  a trusted snapshot, not an approval: DEV's next release still has the last word.
- **(RAT-167) Where the copy runs:** from an unpacked release, by the same receiver as an install (your decision of 12
  December 2026, entry 1036, the reviewer concurring), not as the receiving tree's own command. **What each scope asks
  of the source:** software alone, both games' accepted pairs; data or both, those and each game's record agreeing
  with its stored work. A copy of data alone is judged against the target's own package list and never changes its
  environment.
- The receiving tree's settings, report preferences and logs are never overwritten; reports are made again as needed.
- **Before replacing anything** the copy checks the selected backup (REQ-18), its role and the scope asked for, both
  games' results and ledgers, and that the result can be run; it shows both games' last draws on each side, any
  same-draw difference, and what will be calculated again. An older last draw in either game, or older software, needs
  your word. A backup made of an unhealthy tree is not thereby usable as a source: unusable input is refused before
  good data is touched. **(RAT-167)** For a copy of software or of both whose environment must pause (REQ-21),
  everything that needs no `.venv` is checked before anything is written (the backup, its role and scope, its
  software against its installed record, older software); the pause puts in only the environment scripts from that
  checked software; once you have rebuilt `.venv`, the accepted pairs (and for both, each game's record) are checked
  before any software or data is replaced, and a backup that fails then is refused.
- It takes the lock, checks again under it, and backs up first; a copy that stops half way keeps the lock (REQ-20). A
  copy replaces its scope and never merges forecasts; every line keeps its original origin. When it has finished, the
  tree's own job runs without fetching; work still owed is ordinary owed work (REQ-09).
- *Where:* in moving software and data between trees. *Status:* agreed by both AIs. *From:* Z07, C1, C2.

**REQ-26. Moving a tree**
- By hand: switch off its Scheduled Tasks, make sure no job runs, move the folder, delete and rebuild `.venv`, adjust
  the settings file and the tasks, run. Nothing is made again merely because the tree moved (REQ-10).
- *Where:* in moving software and data between trees. *Status:* decided by you. *From:* Z10.

**REQ-27. Recovering an unhealthy tree: your choice**
- **You choose whatever is simplest and safest, at any point; there is no required order:** let self-repair work (it
  runs anyway); run the same release again; restore the tree's own backup; or, for a QA or a PROD, **make a fresh tree
  (REQ-23), which is an ordinary choice, even the first one.** Nothing replaces, abandons or deletes a tree
  automatically.
- **Restoring by hand** (a checklist in the manual, not a helper; a helper is postponed): switch off its Scheduled
  Tasks and make sure nothing runs; choose the backup (you know which is the right one: its role alone does not prove
  it is this tree's); check it (REQ-18; RAT-162: by a check-only call of the same path-and-CRC check; RAT-167: needing
  no tree, with the results pairs checked too if you name a tree whose `.venv` works); rename the
  tree aside; unpack into an empty folder of the right name, never
  over a live tree; rebuild `.venv` to the package list that belongs to the restored software; review the settings
  (another PC: adjust them); run a job without fetching; then the ordinary run. A damaged backup: use another, or
  start fresh.
- A fresh tree's consequences are stated plainly (REQ-24's "what starts again"); the old tree and its backups are kept
  aside where practical.
- DEV's recovery stays yours: your full backup or DEV's own backup, then Git.
- *Where:* both: they must agree. *Status:* decided by you. *From:* proposal 14, Z11, C1, C2.

**REQ-28. The true stops stay**
- Faults the system must not decide for you still stop it, with clearer messages that say what to do: a website
  conflict (REQ-06), an unavailable or incomplete website, a file that cannot be written, a full disk, a failed
  worker, a left-behind lock, missing or invalid settings, a missing Python.
- **Each fault keeps its own scope, as today:** a method whose calculation fails gets a big actionable warning and the
  run is not clean, but the job goes on; invalid report settings stop the reports; a workbook open in Excel is left
  owed until you close it; an after-job backup that fails is warned of, the science stands, and you run `Backup.bat`;
  a lost job log starts a new one.
- **Nothing of yours is ever deleted automatically:** your originals, unrelated files, settings, approval and status
  files, backup ZIPs. What the system may remove is only what these requirements say: derived files it makes again,
  what an install or copy replaces within its scope, and its own tidied files (REQ-07, REQ-33). It never deletes
  anything to make room. No unsafe automatic retry.
- *Where:* both: they must agree. *Status:* decided by you. *From:* proposal 14.

**REQ-29. Names, not identities; each line records its PC**
- No persistent tree identity. A tree is what its folder and settings say.
- ZIP names carry the kind, the role, the PC's name (taken from Windows), an optional short instance word, and the
  local date and time. The instance word is only for two trees of one role sharing a PC or a backup folder; nothing
  relies on it for safety. Each tree keeps its own backup folder (recommended).
- **Each computed line records the PC it was computed on**, beside today's role and folder. Old lines read "PC not
  recorded"; copied lines keep theirs; everything that reads computed lines keeps reading old ones. The PC also goes
  into each ZIP's facts and the job log.
- A release's identity (REQ-17) is a different thing and is needed.
- *Where:* both: they must agree. *Status:* decided by you. *From:* proposal 24, Z12.

**REQ-30. The settings file**
- It holds the tree's role, its backup folder, an optional transfer folder, workers and spread, and the optional
  instance word. **It no longer names any tree's folder:** the root is where the launcher is (a real local path), and
  the role must match the folder name's ending. No other tree's place appears anywhere. The backup and transfer
  folders lie outside the tree; you keep them outside every other tree too, which no program can know. (RAT-167 r1,
  your decision L4, entry 1038) They lie on a local drive of the PC, never on a network share.
- Neither it nor the report settings file is ever overwritten by an install or a copy; a restore brings the tree's own
  back, which you review.
- It records the PC it was written for, and a job on another PC warns (check workers, the backup folder and `.venv`).
  A warning, never a refusal; nothing is rewritten automatically. Settings that are plausible but wrong are yours to
  notice.
- *Where:* in each tree. *Status:* agreed by both AIs. *From:* Z13.

**REQ-31. The fixed game definitions**
- They stay in `GAME_DEFINITIONS.json`, in the engine's scope, travelling with every release. A change to them is a
  scientific change. Nothing to build.
- *Where:* standing rule. *Status:* decided by you. *From:* Z14.

### G. Telling you, and running unattended

**REQ-32. Telling you what happened**
- Ordinary work stays plain information. An abnormal repair gets a short numbered warning by kind (about six kinds is
  the intent, not a quota), saying the game, the method or file, what was found, what was done, what is left, and the
  exact command or action that remedies it where one exists; repeated at the end of the run.
- Every install and copy shows, before acting: source, release, target, both games' last draws, what will change and
  what will be calculated again; and at its end what was done and what is owed. For the things you do by hand (a
  restore, a move) the manual's checklist says the same.
- A run never finishes "clean" over something unsettled.
- The updater's END line gets a time.
- *Where:* both: they must agree. *Status:* decided by you. *From:* proposal 15, proposal 21, Z18.

**REQ-33. Look before overwriting; never invent history**
- Credible evidence the tree already holds (the updater's earlier accepted results files, the job's record) is used
  before a damaged or conflicting file is replaced. Backup ZIPs are never opened automatically; you choose one when
  you restore.
- Separately kept evidence is only what an unresolved fault needs, with its place and reason named in the warning; it
  goes when it is no longer needed, not merely because a run ended. **(RAT-162)** The exception is a download: an
  unaccepted or disputed one is replaced by the next download of that game (REQ-07); credible earlier accepted results
  files are kept. A leftover temporary file is cleared safely when nothing is writing. No pile of damaged files.
- A lost start draw, retirement draw, time, job log or ledger line is never made up.
- *Where:* both: they must agree. *Status:* decided by you. *From:* proposal 16.

**REQ-34. Running unattended**
- You may set Scheduled Tasks for chosen trees, and switch them off for moves and maintenance; neither AI nor the
  runner sets or runs them.
- No persistent STOP marker and no daemon. The lock, the updater's STOP and the job's unclean ending, and truthful
  exit codes are enough (RAT-162: no owed-work note). A blocked or challenged website is for you to look at; the
  schedule is not a retry loop.
- *Where:* in each tree. *Status:* agreed by both AIs. *From:* Z17, C5.

**REQ-35. Plain words**
- One glossary in your terms; "make again", "put back" and "re-establish" kept distinct; codes only for tracing,
  always beside plain words. This baseline's numbers (REQ-01 to REQ-37) are the only ones the design uses; every older
  code is mapped to them once, in the appendices.
- *Where:* standing rule. *Status:* decided by you. *From:* proposal 22.

### H. Proving it, and what is left out

**REQ-36. Tests, rehearsal and acceptance**
- Small tests on invented data, both games, within the existing suites; rehearsals in the scratch folder of the cases
  that matter: **(RAT-167, after RAT-164)** a release whose unpacked files differ from its own list or DEV's approval
  refused (the ZIP's own bytes are not checked), and a damaged or unsafe backup ZIP refused;
  a fresh tree; an update, a repeat, an older release or
  older data refused; a method held back with its helper, and the record of what the tree holds; status by release and
  by the local commands; **(RAT-162)** the planned pause for the environment and its rerun, and one representative
  failed install or copy that keeps the lock, not each moment at which a PC might stop; no ZIP written over; a copy's
  scope; a move and a restore; two trees of one role; a lost start draw and retirement; a results file fetched again;
  holes and owed work; the exact package list, a mismatch and a failed package install; old lines still read, and the
  PC kept through a copy; no command touching another tree. On Windows:
  an installer replacing launchers, and the job after an install using the new code. No exhaustive campaign; the
  worker tests already passed are not repeated.
- Your own live exercises on OZLOTTO only, in throwaway trees, each on a separate GO; the first real trees (the
  3900X's QA, then PROD; the i5's PROD) are accepted by their ordinary first jobs, both games. No cross-PC comparison
  campaign. Today's trees stay as the fallback.
- *Where:* both: they must agree. *Status:* agreed by both AIs. *From:* proposal 26, Z19, C6.

**REQ-37. Not required, and postponed**
- **Not required:** any tree identity; PAR2 or blockchain; an integrity scheme for backup ZIPs; reading backups
  automatically; a registry of unresolved faults or repeated warnings; a history of a method's "on" and "off" periods;
  carrying today's trees or backups into the new system; a persistent STOP marker. The PC's date is yours to keep
  right (it is used for the website's date ranges, for checking dates and for operational times, never as the
  science's time axis); links and junctions are not used.
- **Postponed until a real need:** a separate scientific fingerprint; a restore or move helper; a newer installer
  installing an older release.
- *Where:* standing rule. *Status:* decided by you. *From:* proposal 18, Z20.

## 3. The risks you have accepted

| Risk | What is accepted | Requirement |
|---|---|---|
| A start draw or retirement lost with no record left | not noticed at all | REQ-15 |
| A lost retirement that is noticed | warned of once; the method runs again and changes the rankings and both summary series until you retire it again or install from DEV; the new boundary is not the original | REQ-15 |
| A lost start draw | the method counts from now | REQ-15 |
| A stored calculation or a report altered so that it still looks valid | the start-of-job check is not a promise to detect everything; a report damaged under its own name may not be noticed | REQ-10 |
| Missing software the system cannot tell is missing | not every absence is detectable | REQ-22 |
| A release's own check (RAT-164) | checks the unpacked contents against the release's own list and DEV's approval, not the original ZIP's bytes; not independent of the release; guards against accident, not against a hostile archive | REQ-17, REQ-18 |
| Backup ZIPs | no extra integrity scheme; a damaged one is found when it is used | REQ-18 |
| No earlier results file survives | the "which draws changed" warning says nothing was left to compare | REQ-06 |
| Fresh trees at the first install | the second summary series restarts; past forecasts read as made after; the old record lives only in the old trees and backups, used with their old commands | REQ-24 |
| The same package versions | do not promise bit-identical results on different processors | REQ-21 |
| The date in a release's name | is a guide to order, not a guarantee | REQ-20 |
| The official source may not serve a whole history, or may block | a STOP stays a STOP and nothing retries within a job; a scheduled tree simply runs again at its next time; you look at a blocked site and may seed from a PROD backup | REQ-23 |
| A wrong draw older than the months checked, in both file and ledger | not found by ordinary runs; you delete the results file if you suspect one | REQ-06 |
| Older ledger lines, the job log, reports' "written at" times, the note of which reports you asked for | if lost they are not recovered and never invented | REQ-33 |
| An after-job backup that was not made | warned of; the science stands; you run `Backup.bat` | REQ-28 |
| A damaged backup ZIP | found when used; use another, or start fresh | REQ-27 |
| Settings that are plausible but wrong; a wrong PC clock | yours to notice and correct | REQ-30 |
| A defect in the software itself | cannot be ruled out; the reviews, tests and rehearsals are the protection | REQ-36 |
| A warning from an interrupted job | may be repeated or missed; it is not guaranteed exactly once | REQ-15 |
| An interrupted install, copy or other command (RAT-162) | not resumed automatically: you run it again, restore, or start afresh, as you choose | REQ-09, REQ-20, REQ-27 |
| An earlier download (RAT-162) | an unaccepted or disputed download is replaced by the next one | REQ-07, REQ-33 |
| A change you made yourself (RAT-162) | the next job gives a plain notice of it, as of a loss | REQ-10, REQ-15 |
| The planned pause for the environment (RAT-162) | no guard is enforced while you maintain the tree; you keep its tasks off | REQ-21 |

## 4. How the design will be made (the joint document v1.1 governs, unchanged)

The joint document v1.1 (`exchange/Joint_Working_Proposals_And_Integrated_Plan_v1_1_20261210.md`), its plan, its seven
conditions and its section on continuity, stand in full, with "every requirement of this baseline" read where they say
"every proposal". In short:

**What the one design must show before you are asked to ratify it:**
1. **Nothing left out:** every requirement here, and through appendices A and B every one of the 57 risks, 26
   proposals, 20 ZIP requirements and their use cases, and the existing rules, mapped to a design provision, an
   existing mechanism or an accepted risk.
2. **The parts fit:** what happens across the whole when things go half wrong.
3. **The science and the safeguards are kept** (REQ-03, REQ-04).
4. **Simple first:** reuse what works; compare simpler ways; one mechanism, not two; any extra complexity justified;
   "make the tree afresh" counts as a remedy.
5. **A short table you can check,** from each requirement to where the design meets it.
6. **Both AIs assess the whole design** (the reviewer reads all of it, not the skeleton or a handover) and concur, or
   show you where they differ.
7. **You ratify before anything is built.** A flaw found later is corrected in the one design, the affected sections
   reviewed again; no stage goes its own way, and no install is made merely to prove a stage.

**How it is written:** a short whole-system skeleton first (Fable at extra effort), every shared mechanism defined
once; the reviewer examines the skeleton before any section is written. Then sections (Fable, High), each declaring
what it uses and assumes, beside one table of every command against every shared mechanism (what it reads, changes,
preserves, invalidates, leaves owed, refuses, recovers), re-checked as each section is added; when a shared definition
changes, every affected earlier section and map is revisited, and anything unresolved is recorded, not silently
settled. The text is committed after each section and the handovers refreshed. Then a final cross-check in one sitting
(extra effort), walking faults that cross sections: an interrupted install or copy, then a job; a local retire or
reinstate, then a release; a results file repaired, then an interrupted calculation or report run; a restore; a fresh
tree; for both games, the lock, a STOP, what is current and where lines came from.

**Then:** build and test in the stages the design sets, each on your GO (Opus, High; Fable only for the root cause of
an unexplained failure); bring it into use (REQ-24); the joint stock-take of the whole system (phase E), which the
reviewer opens; the Python 3.15.3 reminder; research resumes. No one can promise a design free of every unforeseen
flaw; these conditions are how the risk is kept small.

## 5. Your decisions, in your words

| Entry | Your words (or, where long, their substance) |
|---|---|
| 898 to 901 | It just works: whatever is detected as wrong or missing is put right if it can be; recalculation is an accepted cost. |
| 906 | A deleted results file is fetched again and the game remade; no proof of sameness is sought. |
| 908 (1) | yes, Every draw hole is filled, recomputed and re-reported ... yes to "any repair of a game's results file or ledger means a full remake of that game". |
| 908 (2 to 4) | The residual risk of a retirement lost without trace accepted; reports as proposed; software noticed and never self-installed; the true stops kept. |
| 910 | something as simple as deleting a file ... is an ideal way get round a known conflict |
| 913 | it probably should reinstate ... worthy of working in all 3 trees like the retire bat. |
| 916 | for simplicity yes. [a reinstated method counts during the period it was retired] |
| 916 | I have become extremely uncomfortable with any concept of separate design phases and wish for one single design phase which takes all of the factors into account and ensure these work well together ... |
| 917, 918 | as long as there is exceptionally good overarching continuity across all sections ... [extra effort for the skeleton and the final cross-check; the reviewer sees the skeleton first] |
| 921 | ID changing is normal and no reason to discard perfectly good calcs and reports. |
| 925 | "Option A: do nothing locally" looks good with a warn |
| 927 | make sensible assessments whilst minimising my input ... without going overboard |
| 928 | safe recovery may be start a new prod (or QA) afresh, if need be ... it may even be mid level resort or if need be a first level resort |
| 929 | one of the reasons for the zip thing in the first place was to take into account 2 PCs ... so lets incorporate all that type of stuff from the start. |
| 930, 932 | 2-PC stuff was in from the start ... bring it up to whatever DEV has |
| 931 | rename old prod, make a new one afresh, tell it "go" to populate from nothing ? (QA first of course). |
| 933 | status is kept per method (variant) is fine by me |
| 934 | copy latest create_venv.bat and install_upgrade_dependencies_into_venv.bat and activate_venv.bat and deactivate_venv.bat from the zip ... stop and tell the user ... delete .venv and re-create ... restart the installer |
| 937, 938 | The five ZIP defaults accepted: the i5's PROD fresh; the 3900X's QA then PROD fresh; names not identities; a fresh tree an ordinary recovery choice; tidying. |
| 956, 957 | we appear to have have drastically over-engineered and/or misinterpreted the objectives and perhaps engineered for even the most unlikely of scenarios ... Simpliciry first with complexity only where warranted |
| 959 | the methods have no "look forward" which means that calculations will always deliver the same forecasts provided that the draw results do not change (they are government official and will not, if they do then we toss prod and start afresh) |
| 961 (RAT-162) | YES to Claude's proposed change, and YES to the five accompanying consequences. |
| 1000 (RAT-164) | 1. yes to A release is one ZIP, unpacked by you. 2. yes to The separate SHA-256 file goes. |
| 1036 (RAT-167 proposed) | Decision 1: correct it  Decision 2: per your recommendation if chatgpt agrees  Decision 3: l1 keep l2 make an extra package a warning only l3 keep l4 allow network share (eg NET mapped drive) if easy otherwise refuse. yes to new rule. |
| 1038 (RAT-167 proposed) | ok no network share. |
| 1039 (RAT-167 proposed) | if need be I am OK with being prompted ... to delete and/or recreate /repopulate .venv manually using the latest .bat file(s) to ensure a valid .venv is available for infra or update or install etc type tasks about to commence. |
| 945 | The owner wishes to minimise substantive logic in BAT files ... Prefer thin BAT entry points invoking Python, wherever practical. (Relayed by the reviewer.) |
| 946 | if something is simple and easy in a .bat then OK, if it is a bit more complex than that I suggest we consider the .py which should always accompany the .bat even it if does little or nothing it is a placeholder for the day we do need it to do more. |
| 1043, 1045 (RAT-167 proposed; r1) | [12 December, to the reviewer] I did not require an associated .py where a simple .bat would do. [On entry 946] you interpreted it in the correct way at the time ... the mis-communication and/or mis-interpretation is all on my part. [The decisions] P1 yes P2 yes p3 yes p4 one fix of its own first, which means one more review round |

## 6. Glossary

| Term | Meaning |
|---|---|
| role | DEV, QA or PROD: what a tree is for. Several trees may share a role, even on one PC. |
| tree | One environment: its software, data, results and settings in one root folder. |
| fresh tree | A newly made, empty tree that fills itself from the official source (or, if you choose, takes only the results files and ledgers from a PROD backup). Not a moved, copied or restored tree. |
| official draw results | The results published by Lotterywest-GOV, the one official source. |
| results file | A game's accepted draw results in a tree: `source_data\<GAME>_results_master.csv`. |
| ledger | The record of every accepted update of a results file, including updates that added nothing; its last line names the current file. Lost old lines are never invented. |
| earlier results file | The results file as it was before an update, kept by the updater in `source_data\backups`. Not a backup ZIP. |
| download | What one update fetched from the website, kept in `source_data\grabs`. Not evidence of acceptance. |
| first fill | Fetching a game's whole history into a tree that has none. |
| a method | One family and variant: a way of ranking the numbers for the next draw. |
| a method's stored work | Its forecasts and scores for each draw, kept in the tree. |
| summary series (OV-1) | The two exploratory series that summarise all methods together; no error bound. |
| the job's record | One per game: what the last completed calculation computed (not necessarily a clean job), from which results, with which methods and their start and retirement draws. |
| start draw | Per game and per version of a method: the draw it has been in place since in this tree; it counts in the second summary series from the next draw. |
| retirement | The draw from which a method makes no forecast and no longer counts. Its earlier results stay. |
| reinstate | Take a retirement back, as if the method had never been retired. |
| status | Whether a method is active or retired. |
| approved | Marked by you in DEV (`Make_Installable.bat`) as fit to install, for exactly those bytes. |
| release | The ZIP DEV makes: all approved software, every method's status, the installer, the package list. |
| backup | A tree's own ZIP of itself, made by `Backup.bat` and by the jobs. Checked when used; no checksum scheme. |
| installer | The program inside a release that makes a fresh tree or updates one. |
| the record of what the tree holds | Written by an install: each installed part and its fingerprint, and the release last applied. |
| draw hole | A draw missing where one should be (REQ-08 says what is not a hole). |
| owed work | Work a repair or an install has made necessary and that is not yet done. |
| make again | Recalculate or re-report from sound inputs. |
| put back | Restore a lost thing to its original value from evidence. |
| re-establish | Set a lost thing anew, saying it is not the original. |
| credible | Readable and valid in form, for the game and method version in question. Not proof that it is correct. A file that is not credible is treated as missing; a file that merely cannot be reached (a disk fault) is not thereby free to be deleted. |
| the lock | `records\TREE.lock`: a command is working on the tree, or stopped and left it. Released only by the command that holds it; a left-behind one is removed only by you. |
| half-installed | An install or copy that stopped after changing something: the tree stays locked (the planned pause excepted, REQ-21). |
| clean | A run that finished with nothing unsettled. |
| instance word | An optional short word in the settings file, used in ZIP names when two trees of one role share a PC. |
| `.venv` | A tree's own Python environment and packages; never copied, always rebuilt by the two scripts. |
| planned pause | An install or copy paused on purpose so that you can rebuild `.venv`; the lock is released; you keep the tree's tasks off until it has finished (REQ-21, RAT-162). |

## Appendix A: every older code, mapped once

**The 26 working proposals (joint document v1.1)**

| Proposal | What it was | Now |
|---|---|---|
| 1 | It just works | REQ-01 |
| 2 | A results file or ledger lost or damaged: fetch again and remake that game | REQ-05 |
| 3 | The remake is of that one game, never both | REQ-05 |
| 4 | Every draw hole is filled | REQ-08 |
| 5 | Work that is owed is never forgotten | REQ-09 |
| 6 | A check at the start of every job against the last job's record | REQ-10 |
| 7 | Deleting something is a supported fix | REQ-11 |
| 8 | The website disagrees with a draw you already hold | REQ-06 |
| 9 | A method's start-draw file is lost | REQ-15 |
| 10 | A method's retirement file is lost | REQ-15 |
| 11 | Retire and reinstate commands in every tree; DEV has the last word | REQ-13, REQ-20 |
| 12 | Reports are made again when missing or known to be damaged | REQ-12 |
| 13 | Missing or changed software is noticed in ordinary runs; an authorised install puts it right | REQ-20, REQ-22 |
| 14 | The true stops stay; a new tree is the last resort | REQ-27, REQ-28 |
| 15 | Warnings you can act on | REQ-32 |
| 16 | Look before overwriting; no accumulating archive of damaged files; never invent history | REQ-07, REQ-33 |
| 17 | The safeguards stand | REQ-02, REQ-04 |
| 18 | Not concerns | REQ-37 |
| 19 | An install ZIP is checked before it is used | REQ-18 |
| 20 | What a freshly created, empty tree gets | REQ-23 |
| 21 | The updater's END line gets a time | REQ-32 |
| 22 | Plain words | REQ-35 |
| 23 | What reinstating means | REQ-14 |
| 24 | What counts as trustworthy evidence; tree, role and location; deliberate changes and moves are not damage | REQ-10, REQ-29 |
| 25 | The science rules stand | REQ-03 |
| 26 | How it will be proven and brought in | REQ-36 |

**The 20 ZIP requirements (v0.9) and the reviewer's six notes**

| Code | Now | Code | Now |
|---|---|---|---|
| Z01 | REQ-16 | Z14 | REQ-31 |
| Z02 | REQ-17 | Z15 | REQ-21 |
| Z03 | REQ-18 | Z16 | REQ-07 |
| Z04 | REQ-19 | Z17 | REQ-34 |
| Z05 | REQ-20 | Z18 | REQ-32 |
| Z06 | REQ-13, REQ-14, REQ-15 | Z19 | REQ-36 |
| Z07 | REQ-23, REQ-25 | Z20 | REQ-37 |
| Z08 | REQ-23 | C1 | REQ-20, REQ-21, REQ-25, REQ-27 |
| Z09 | REQ-24 | C2 | REQ-20, REQ-21, REQ-25, REQ-27 |
| Z10 | REQ-26 | C3 | REQ-23, REQ-24 |
| Z11 | REQ-27 | C4 | REQ-17, REQ-18, REQ-20 |
| Z12 | REQ-29 | C5 | REQ-07, REQ-15, REQ-34 |
| Z13 | REQ-30 | C6 | REQ-36 |

**The earlier ZIP codes (the reviewer's v0.4 and the parked joint discussion)**

| Code | Now | Note |
|---|---|---|
| G01 | REQ-02 |  |
| G02 | REQ-02 |  |
| G03 | REQ-02 |  |
| G04 | REQ-02, REQ-16 |  |
| G05 | REQ-17, REQ-19, REQ-20 |  |
| G06 | REQ-25 |  |
| G07 | REQ-26, REQ-30 |  |
| G08 | REQ-30 |  |
| G09 | REQ-21, REQ-26 |  |
| G10 | REQ-29 |  |
| G11 | REQ-13, REQ-20 |  |
| G12 | REQ-34 |  |
| G13 | REQ-23 |  |
| G14 | REQ-01 |  |
| G15 | REQ-31 |  |
| G16 | REQ-16 |  |
| U01 | REQ-27 |  |
| U02 | REQ-23 |  |
| U03 | REQ-16, REQ-20 |  |
| U04 | REQ-16, REQ-20 |  |
| U05 | REQ-16, REQ-20 |  |
| U06 | REQ-13, REQ-20 |  |
| U07 | REQ-16, REQ-20 |  |
| U08 | REQ-16 | dropped as an operation |
| U09 | REQ-25 |  |
| U10 | REQ-25 |  |
| U11 | REQ-27 |  |
| U12 | REQ-26 |  |
| U13 | REQ-20 |  |
| U14 | REQ-09, REQ-20 |  |
| U15 | REQ-16 |  |
| TPC-01 | REQ-37 | postponed |
| TPC-02 | REQ-18 |  |
| TPC-03 | REQ-25 |  |
| TPC-04 | REQ-13, REQ-20 |  |
| TPC-05 | REQ-29 |  |
| TPC-06 | REQ-34 |  |
| TPC-07 | REQ-30 |  |
| TPC-08 | REQ-36 |  |
| TPC-09 | REQ-24 |  |
| ZC-01 | REQ-16, REQ-17 |  |
| ZC-02 | REQ-16 |  |
| ZC-03 | REQ-17, REQ-20 |  |
| ZC-04 | REQ-19 |  |
| ZC-05 | REQ-19, REQ-23 |  |
| ZC-06 | REQ-23 | superseded: a fresh tree fills itself |
| ZC-07 | REQ-24 | dropped: nothing is carried from today's trees |
| ZC-08 | REQ-24 | superseded: fresh trees |
| ZC-09 | REQ-37 | postponed |
| ZC-10 | REQ-29 |  |
| ZC-11 | REQ-30 |  |
| ZC-12 | REQ-20 |  |
| ZC-13 | REQ-31 |  |
| ZC-14 | REQ-21 |  |
| ZC-15 | REQ-18 |  |
| ZC-16 | REQ-26, REQ-27 |  |

## Appendix B: the 57 risk rows (register v0.7), each with the requirements that answer it

The register v0.7 remains the record of each risk, its rating and how it arises. Where its "what we would do" has been
replaced by a later decision, the last column says so, and this baseline governs. (The register can be reissued from
this table by its script once the baseline is approved.)

| Row | Risk | Requirements | Treatment changed since register v0.7 |
|---|---|---|---|
| 1 | New draws to fetch (catch-up) | REQ-04, REQ-06 |  |
| 2 | A game with no results at all (first fill) | REQ-05, REQ-23 |  |
| 3 | Results update stopped half way | REQ-05, REQ-09, REQ-32 | RAT-162: a refetch; nothing made again because of the repair itself; the ordinary check of REQ-08 finds what is owed |
| 4 | Ledger's last line cut short | REQ-05, REQ-32 | RAT-162: a refetch; nothing made again because of the repair itself; the ordinary check of REQ-08 finds what is owed |
| 5 | Results file or ledger missing or damaged | REQ-05, REQ-06, REQ-11, REQ-32 | RAT-162: a refetch; nothing made again because of the repair itself; the ordinary check of REQ-08 finds what is owed |
| 6 | Both results files gone, calculations still there | REQ-05, REQ-11, REQ-32 | RAT-162: a refetch; nothing made again because of the repair itself; the ordinary check of REQ-08 finds what is owed |
| 7 | First fill stopped half way | REQ-05, REQ-09 |  |
| 8 | Half-written temporary file left behind | REQ-07, REQ-33 |  |
| 9 | Results file cannot be written | REQ-09, REQ-28 | RAT-162: see rows 3 and 4: a refetch; run it again |
| 10 | Website disagrees with a draw already held | REQ-06, REQ-28, REQ-33 | RAT-162: no full remake solely because of a repair; the ordinary checks of REQ-08 and REQ-10 decide what is made again (REQ-05); a confirmed official change in a PROD: a fresh tree, by your choice (REQ-06) |
| 11 | Website unavailable or incomplete | REQ-04, REQ-28 |  |
| 12 | PC clock wrong | REQ-37 |  |
| 13 | (withdrawn: links and junctions) | REQ-37 |  |
| 14 | Normal recalculation | REQ-01, REQ-03 |  |
| 15 | Results changed under stored calculations | REQ-05, REQ-10 | RAT-162: no full remake solely because of a repair; the ordinary checks of REQ-08 and REQ-10 decide what is made again (REQ-05) |
| 16 | Last line of a method's stored work cut short | REQ-01, REQ-08 |  |
| 17 | A method's stored work damaged | REQ-08, REQ-11, REQ-32 |  |
| 18 | A method's stored work missing | REQ-08, REQ-10, REQ-11 |  |
| 19 | OV-1 series missing or damaged | REQ-01, REQ-11 |  |
| 20 | The job's record or engine marker missing | REQ-10, REQ-11, REQ-15 | the surviving record is still read as evidence of the calculations; a start or retirement draw is quoted from it, not put back (REQ-15). An unknown engine still means both games recalculated, as today |
| 21 | A method's start draw file missing or garbled | REQ-15 | not put back: the method counts from now, with the warning of REQ-15 |
| 22 | A method's retirement file garbled | REQ-13, REQ-15, REQ-32 | unchanged in effect (the method is skipped until you settle it); no putting back; a retirement with no draw yet for one game still settles at its next draw |
| 23 | A method's calculation fails | REQ-32 |  |
| 24 | A worker process fails | REQ-04, REQ-28 |  |
| 25 | The PC stops mid-job | REQ-04, REQ-09, REQ-28 |  |
| 26 | Reports missing or out of date | REQ-12 | RAT-162: the ordinary report coverage (REQ-12); a repair no longer forces ALL; changed calculations may still make every held report stale |
| 27 | A report open in Excel | REQ-09, REQ-12, REQ-32 |  |
| 28 | Run_Reports.bat finds no current calculations | REQ-09, REQ-12, REQ-28 |  |
| 29 | REPORT_SETTINGS.ini invalid | REQ-12, REQ-28 |  |
| 30 | Reports' status file damaged | REQ-12 |  |
| 31 | After-job backup not made | REQ-16, REQ-32, REQ-37 |  |
| 32 | Lock left behind | REQ-04, REQ-28 |  |
| 33 | Installed software missing or changed | REQ-20, REQ-22 | the remedy is the release's installer; today's cross-tree commands are replaced |
| 34 | Settings, paths or Python missing | REQ-21, REQ-28, REQ-30 |  |
| 35 | Install, copy or restore stopped half way | REQ-09, REQ-20, REQ-21, REQ-25, REQ-27 | a half-finished install or copy keeps the lock; RAT-162: the planned pause releases it and keeps no state, the tree's tasks off being your guard (REQ-21); recovery is your choice: run again, restore or fresh |
| 36 | Disk, clock or another program at fault | REQ-28, REQ-33 |  |
| 37 | Whole source_data folder deleted | REQ-05, REQ-11 | RAT-162: no full remake solely because of a repair; the ordinary checks of REQ-08 and REQ-10 decide what is made again (REQ-05) |
| 38 | Whole calculations folder deleted | REQ-08, REQ-11, REQ-15 | valid start and retirement files are kept; a lost one is not put back (REQ-15) |
| 39 | A stored calculation altered but still valid-looking | REQ-10 | the content checks remain; RAT-162: a start or retirement difference is a plain notice with no cause inferred, after a copy too; no check is made of which tree made the record (REQ-10) |
| 40 | A method's retirement or start file deleted | REQ-13, REQ-14, REQ-15 | option A: warned of, not put back; a retirement with no draw yet for one game still settles normally |
| 41 | Record of which reports you asked for lost | REQ-12 |  |
| 42 | REPORT_SETTINGS.ini deleted | REQ-12 |  |
| 43 | A report damaged under its own name | REQ-12 |  |
| 44 | A method's software or a shared program folder lost | REQ-15, REQ-20, REQ-22, REQ-27 | the start draw is not put back; the installer puts approved software back, never an absent retired method; restore or a fresh tree are your choice |
| 45 | DEV's install approval mark lost | REQ-17, REQ-22 |  |
| 46 | Job log lost | REQ-33, REQ-37 |  |
| 47 | Lock deleted while a command runs | REQ-04, REQ-28 |  |
| 48 | Older ledger lines damaged | REQ-05, REQ-33 | RAT-162: see rows 3 and 4: a refetch, **if the damage is noticed** (RAT-167; older damage not noticed stays an accepted limit, as the register had it); earlier lines never invented |
| 49 | Saved downloads or earlier results files lost | REQ-07, REQ-33 | RAT-162: only the newest download per game is kept, a disputed one included; a few earlier accepted results files are kept (REQ-07) |
| 50 | Every trace of a game gone | REQ-05, REQ-23 |  |
| 51 | A wrong draw older than five months, in both file and ledger | REQ-06, REQ-11 | RAT-162: no full remake solely because of a repair; the ordinary checks of REQ-08 and REQ-10 decide what is made again (REQ-05); a confirmed official change in a PROD: a fresh tree, by your choice (REQ-06) |
| 52 | A defect in the software itself | REQ-03, REQ-36 |  |
| 53 | An install ZIP cut short, altered or wrong | REQ-18 |  |
| 54 | A backup ZIP damaged or its folder deleted | REQ-18, REQ-27, REQ-37 |  |
| 55 | A whole tree lost, or its settings wrong but plausible | REQ-23, REQ-27, REQ-28, REQ-30 | a fresh tree is an ordinary choice, even the first; restore is by hand; Create_Tree is replaced by the installer |
| 56 | Disk full, permissions, a file where a folder should be | REQ-07, REQ-28, REQ-33 |  |
| 57 | A repair itself interrupted, or forgotten | REQ-09, REQ-20, REQ-21 | RAT-162: run it again; failing that, restore or start afresh; no note of owed work |

## Appendix C: earlier statements that this baseline supersedes

| Where | What it said | Replaced by |
|---|---|---|
| Joint v1.1, proposals 9 and 10 | putting a lost start or retirement draw back from the job's record; the one-game partial case | REQ-15 (option A, entry 925) |
| Joint v1.1, proposal 14; register row 55 | a new tree as "the last resort" | REQ-27 (entry 928) |
| Joint v1.1, proposal 24 | a record trusted only if made in this tree | REQ-10, REQ-15: no tree identity; a start or retirement draw is quoted from the record, not put back (the record still serves the checks of the calculations) |
| Joint v1.1, proposals 13 and 20, and the plan's old command names | `Install.bat`, `Create_Tree.bat` and the other cross-tree commands | REQ-19, REQ-20, REQ-23, REQ-25 |
| ZIP v0.6, Z09 | each 3900X tree carried forward from its own backup | REQ-24 (entry 931) |
| ZIP v0.6, ZE-01 and Z20 | no PC on each line; versions not pinned | REQ-29, REQ-21 (entries 929, 930) |
| Entry 934, "releases the lock ... it can still run in the meantime" | an ordinary job running between the stop and the installer's second run | v1.1's pending guard, itself superseded by RAT-162: your maintenance procedure (tasks off, no ordinary run until the installer has finished) (REQ-21) |
| v1.1, REQ-05; entries 906 and 908; joint v1.1 proposals 2, 5 and 12 | a repair remakes all that game's calculations and ALL its reports; a note of owed work kept through a power cut | RAT-162: REQ-05 and REQ-09 amended; REQ-12 unchanged |
| v1.1, REQ-10 and REQ-21 (their NEW points); appendix D note 1 | an inference withheld after a copy; a pending install guarding ordinary runs; a common per-tree note | RAT-162: REQ-10, REQ-15, REQ-21 as amended; no such mechanism |
| v1.1, REQ-07 and REQ-33 | a download behind an unresolved STOP kept | RAT-162: only the newest download kept |
| v1.2, REQ-17 and REQ-18 (RAT-161); the reviewer's WD-B04 as to releases | a release folder; a small file beside the ZIP holding its SHA-256; the start program beside the ZIP checking it and its paths, then unpacking it | RAT-164: one ZIP, unpacked whole by you, checked whole by its own start program; the path-and-CRC check stays for backups |
| Baseline candidate v0.1, REQ-05 and REQ-10 | "changes only the message, never what is done"; "the first job takes the tree as it now stands" | v0.2 (historical): a repair owed more than a first fill; an inference was withheld after a data copy (the reviewer's RB-01, RB-02); both superseded by RAT-162 (REQ-05, REQ-10) |

## Appendix D: notes for the design's skeleton (not requirements)

1. (Withdrawn by RAT-162; kept for the record.) A candidate to explore in the skeleton, not a decided design: one
   small common mechanism per tree might record work
   owed (REQ-09), what a copy was authorised to change (REQ-10), an install pending its environment (REQ-21) and what
   a half-finished command was doing (REQ-20). These have different meanings and lifetimes (work owed does not block
   ordinary commands; a half-finished or pending install does; the lock is separate), so each must be set before the
   change it covers, survive interruption, and be cleared only by the completion of its own obligation. No registry,
   no identity. A backup may carry such a note.
2. There is one authoritative package list. The environment scripts (RAT-167 r1) must carry or bring it when an
   install pauses (REQ-21); whether it sits inside the dependency script, as today, or in a small file beside it is
   the design's choice; if another file proves necessary it is put to the owner first, not slipped in.
3. How the reading programs treat old lines with no PC (REQ-29), and the number of earlier results files kept
   (REQ-07), are the design's to fix.
4. (Settled by RAT-161, amended by RAT-164.) A release is unpacked by you and checked whole by its own start program
   before anything of a tree is read or changed (REQ-18), the same with or without a tree.
5. Retiring a whole family in one command may be offered as a convenience (REQ-13).
6. The commands that go: `Install.bat`, `Create_Tree.bat`, `Copy_From_PROD.bat`, `Retire.bat` and `Restore.bat` as
   cross-tree DEV commands. The commands that come: make a release (DEV); the installer (in the release); copy from a
   backup, by the same receiver run from an unpacked release outside the tree (RAT-164; **decided by you on 12
   December 2026, RAT-167**: v1.2 had written it under RAT-162, which it was not), within the scopes of REQ-25;
   retire and
   reinstate (every tree). `Make_Installable.bat`, `Backup.bat`,
   `Run_Research.bat`, `Run_Reports.bat`, `Run_Results_Updater.bat` and `Who_Uses.bat` stay.

END.
