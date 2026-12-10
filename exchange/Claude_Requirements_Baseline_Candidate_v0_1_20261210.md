# Self-repair and the ZIP work: the one requirements baseline (candidate v0.1)

10 December 2026, 16:25. Written by the Claude web chat on Fable 5.2 (High), step 3 of the eight steps, on the owner's
GO (entry 938). **A candidate for the reviewer's turn; it becomes the baseline when both AIs concur and the owner
approves it.** It is a requirements document: nothing here is designed, built or authorised.

## 0. What this is, and what you are asked

**One coherent set of requirements** for the one integrated design. It merges, and replaces as the thing the design
works from: the 26 working proposals (joint document v1.1), the 57 risk rows (register v0.7), the 20 ZIP requirements
(v0.9), the reviewer's six notes on them, and every decision you have made since (entries 924 to 938). Nothing in it
is new policy: where two agreed things touched, it says how they fit; where a later decision of yours replaced an
earlier text, the later one is written here and the earlier one is listed as superseded (appendix C).

**One numbering:** REQ-01 to REQ-37. Every older code (proposals, risk rows, ZIP requirements, the earlier G, U, TPC
and ZC codes) is mapped to these once, in appendices A and B, checked by the script that wrote this document: none is
left out.

**What you are asked, when both AIs concur:** to approve it as the baseline. Section 1 lists the seven places where
this document says something that no earlier document said in those words; everything else you have already agreed.
Nothing is asked of you before then.

## 1. What is new in this baseline (please look at these)

- **REQ-05:** Whether a game had a history before changes only the message ("repaired" or "first fill"), never what is
  done.
- **REQ-10:** After a copy, a restore or an install, the first job takes the tree as it now stands; it does not report
  the arriving record's differences as losses. (Without this, a copy of PROD's data into QA could raise false "lost
  retirement" warnings in QA.)
- **REQ-11:** A deleted `.venv` and a lost record of what the tree holds are named, each with its remedy.
- **REQ-21:** While an install waits for you to rebuild `.venv`, the four new scripts are not called damage, and an
  ordinary job says the install is pending instead of running old software on a new environment. (This replaces
  Claude's remark in entry 934 that the tree "can still run in the meantime".)
- **REQ-22:** The software check does not apply to DEV's ordinary development changes (carried from joint v1.1, stated
  as its own line).
- **REQ-24:** DEV at the first install: not made afresh; new software from Git, a new settings file, its `.venv`
  brought to the list, one recalculation.
- **Appendix D:** For the design, not a requirement: one small note per tree may serve owed work, "a deliberate change
  just happened", "an install is pending" and "what a half-finished command was doing".

## 2. The requirements

Each says what is required, where it is dealt with (in each tree; in moving software and data between trees; both; a
standing rule), its status, and the older codes it comes from.

### A. The aim, and the rules that stand

**REQ-01. It just works, in proportion**
- You run the ordinary commands. Whatever the system can see is missing, damaged or out of date, it puts right by
  itself where it can, and tells you. A recalculation, however long, is an acceptable price.
- It cannot repair what it cannot detect, and it says plainly where it could not finish.
- **In proportion:** this is a non-critical, recoverable home research system. Realistic likelihood and consequence
  decide how much protection a risk gets. That a whole tree can be made afresh (REQ-23) is itself a strong remedy, and
  it is why most protections here stay light.
- *Where:* both: they must agree. *Status:* decided by you. *From:* P1, G14.

**REQ-02. One DEV, independent trees, ZIPs only**
- One authoritative DEV, on the 3900X, under Git. Any number of QA and PROD trees, on either PC or the same PC, each
  run on its own. The 3900X keeps DEV, a QA and a PROD; the i5 gets a PROD, and a QA if you wish.
- No command of one tree reads, changes, locks or runs anything in another tree, on the same PC or another.
- Software and data move between trees only as ZIP files that you carry or copy.
- *Where:* in moving software and data between trees. *Status:* decided by you. *From:* G01, G02, G03, G04.

**REQ-03. The science rules stand**
- N-1 isolation; games never pooled; TOP and WORST from one ranking (the same frozen method and model); the draw
  number as the only time axis; the truthful timing of every forecast; both summary series (OV-1) exploratory, with no
  error bound; only approved software; the sealed Mode H records never altered; no method's calculation is changed for
  the sake of ZIPs.
- *Where:* standing rule. *Status:* decided by you. *From:* P25.

**REQ-04. The safeguards stand**
- The one official source and its manners; no website work in a job run without fetching or in the reports; the lock;
  your STOP; a job ends only workers it started itself; no automatic retry of a failed command.
- Neither AI nor the local runner ever runs the updater or searches for results; nothing runs on your PC without your
  GO.
- *Where:* standing rule. *Status:* decided by you. *From:* P17.

### B. The official draw results

**REQ-05. A game's results file or ledger is lost or damaged: fetch again, remake that game**
- The whole history of that game is fetched again from the official source, and that game's calculations and reports
  are made again in full. This replaces today's refusal. No attempt is made to prove the new history equals the old.
- It applies after any real repair of the file or ledger; not to an ordinary run that found no new draw, nor to
  clearing a leftover temporary file.
- **That game only:** a fault in one game never costs the other game's calculations.
- **NEW (a simplification):** whether the game had a history before (an earlier results file, a ledger, or stored
  calculations of that game survive) changes only what the message says, "repaired" or "first fill"; what is done is
  the same: the whole history is fetched and everything for that game is calculated.
- *Where:* in each tree. *Status:* agreed, with a point NEW in this baseline. *From:* P2, P3.

**REQ-06. The website disagrees with a draw you already hold**
- Every ordinary update checks the current month and the five before it (further back if needed). If a fetched draw
  differs from a credible results file you hold, that game's update STOPS, names the game and the draws, and replaces
  nothing.
- **If you decide the website is right, you delete that game's results file** (or move it out of the tree). The next
  run does REQ-05 and says in a numbered warning which draws now differ from the earlier results files the tree still
  holds (REQ-07), or that nothing was left to compare. It never says "nothing changed".
- A deliberate deletion and an accidental one get the same treatment and the same warning.
- The STOP depends on the results file alone: a lost ledger is not a way round it. A results file that cannot be read
  or is invalid is treated as missing.
- The other stops are untouched (the website contradicting itself, an incomplete history, a file that cannot be
  written). Never another source; never an automatic retry.
- *Where:* in each tree. *Status:* decided by you. *From:* P8.

**REQ-07. What the updater keeps**
- A small number of its earlier accepted results files per game (the number is the design's): they are what the "which
  draws changed" warning compares against.
- Downloads are not evidence of acceptance: once a later update of that game has been accepted, older downloads are
  removed. A download behind an unresolved STOP stays until it is resolved, and repeated STOPs do not pile up copies.
- Only the system's own known files are ever tidied. Backup ZIPs are yours: nothing deletes one. No archive of damaged
  files; no housekeeping duty for you.
- *Where:* in each tree. *Status:* decided by you. *From:* Z16, P16, C5.

### C. Calculations and reports

**REQ-08. Every draw hole is filled**
- A draw missing where one should be (in a results file, in a method's stored forecasts and scores, among the reports
  you asked for) is filled, recalculated and re-reported. Old reports of the affected draws may be deleted and remade.
- **Not holes:** a draw a method properly declined, a draw not yet scored, draws before a method has enough history,
  draws after its retirement, reports you never asked for.
- *Where:* in each tree. *Status:* decided by you. *From:* P4.

**REQ-09. Work that is owed is never forgotten**
- Every command first looks for holes and for work still owed, within what it is allowed to do. A note of what is owed
  is kept until the work is truly finished, through a power cut, a closed window or a STOP.
- It covers an interrupted update, calculation, report run, retire or reinstate, install and copy.
- A run clears only what it actually finished: a job run without fetching may finish owed calculations; a reports-only
  run may finish owed reports and otherwise tells you what is owed and which command finishes it. The reports command
  never fetches or calculates.
- *Where:* both: they must agree. *Status:* decided by you. *From:* P5.

**REQ-10. A check at the start of every job; deliberate changes are not damage**
- Before a job replaces its record of what it last computed, it compares what is on the disk with that record. This
  catches the quiet faults: a file edited so that it still looks valid, something gone missing. A method whose stored
  work differs is recalculated. It is not a promise to detect everything.
- **Deliberate changes are never "repaired" back:** new draws, a new version of a method, an install, a copy, a
  restore, a move to another folder or PC, your retire or reinstate. Nothing is made again merely because a tree
  moved.
- **No tree identity is kept.** The record is read before anything removes it, and where it is quoted (REQ-15) it is
  quoted without claiming it was made in this tree.
- **NEW (an interaction resolved):** a copy of data brings the source tree's record with it. So after a copy, a
  restore or an install, the first job takes the tree as it now stands as its starting point; it must not report the
  differences between the arriving record and the tree's own files as losses. The command that made the change leaves
  the note that tells the job so (the same kind of note as REQ-09).
- *Where:* both: they must agree. *Status:* agreed, with a point NEW in this baseline. *From:* P6, P24.

**REQ-11. Deleting something is a supported fix**
- While no command is running, you may delete a results file or ledger, a method's stored work, the two summary
  series, the job's record, or reports; the next run makes them again and says so.
- **Not fixed by deleting, because they are not made from anything else:** software, settings files, approval marks,
  the lock, and the files that record a method's start draw and retirement.
- **NEW (two cases named):** a deleted `.venv` is rebuilt by you with the two environment scripts (REQ-21); a lost
  record of what the tree holds (REQ-20) is put right by running the release's installer again.
- *Where:* in each tree. *Status:* agreed, with a point NEW in this baseline. *From:* P7.

**REQ-12. Reports are made again when missing or known to be damaged**
- A missing report is regenerated. If the note of which reports you asked for is lost, all ranking reports, the latest
  workbook if enabled and any known requested historical workbooks are made. A fresh tree does not need every
  historical report.
- The reports' status file is rebuilt from valid evidence, not from the files' presence alone; a lost "written at"
  time is shown as unknown, never invented.
- Missing optional settings mean the defaults; a settings file that is present but invalid stops the run.
- A report whose content is damaged while its name still looks right may not be noticed (accepted: `Run_Reports ALL`
  remakes the ranking reports and the applicable workbooks).
- *Where:* in each tree. *Status:* decided by you. *From:* P12.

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
- *Where:* both: they must agree. *Status:* decided by you. *From:* P11, Z06, G11, TPC-04.

**REQ-14. What reinstating means**
- **As if the method had never been retired** (the same version of the method): it keeps its start draw; the draws it
  missed are forecast and scored; those forecasts are truthfully labelled as made after their results were on file; it
  counts in both regenerated summary series, the retired stretch included; the affected reports are remade.
- No history of "on" and "off" periods is kept in the series (the logs still show the commands). The same holds
  whether the reinstatement comes from the local command or from a release. A new version of a method still starts
  counting afresh, as today.
- *Where:* both: they must agree. *Status:* decided by you. *From:* P23, Z06.

**REQ-15. A lost start draw or retirement is warned of, not put back**
- Nothing is put back locally (your option A). If the job's last record names a retirement or a start draw whose file
  is now missing, the job gives a numbered warning, repeated at its end: the game, the method, the draw the record
  held, "not put back", and the remedies.
- **A lost retirement:** the method runs again from now; its missed draws are filled (labelled as made after) and the
  rankings and both summary series change accordingly. Remedies: the retire command in that tree (a new boundary, not
  the original), or your next install from DEV, which carries the status.
- **A lost start draw:** the method counts from now; valid calculations are not discarded.
- **A garbled retirement file** still skips the method at every run, with a warning naming the command to settle it,
  and the run does not finish clean.
- The warning is given once, by the job that notices; its new record then shows the method as active. A loss with no
  record at all cannot be noticed (accepted).
- *Where:* in each tree. *Status:* decided by you. *From:* P9, P10, Z06, C5.

### E. Releases and installing

**REQ-16. Two kinds of ZIP, and only two**
- **A release:** DEV's approved software, made in DEV. One kind, always complete: it serves a fresh tree and every
  update alike, so releases never need applying in order. It is a complete offer: each tree takes what applies to it,
  and anything held back is named. No incremental, infrastructure-only or retire-only releases; no separate "exact
  standard" operation.
- **A backup:** a tree's own state, as today (the whole tree less `.venv`, the lock and Python's caches). Every tree
  makes its own, on demand and at the usual points of a job, relying on no other tree. A backup is made even when the
  tree is unhealthy: it is evidence and a way back, not a certificate.
- *Where:* in moving software and data between trees. *Status:* agreed by both AIs. *From:* Z01, G16, U15.

**REQ-17. What a release holds**
- Only approved software: the infrastructure, approved as it stands (the approving ended cleanly), including the
  installer, the launchers, the environment scripts with the exact package list (REQ-21), the manual and the example
  settings files; and each method approved as it stands. Unapproved work is left out.
- **Every method's status, active or retired, by name**, including methods whose software is left out. Never DEV's
  draw numbers, start or retirement files, settings or data.
- Its identity: the word RELEASE, DEV's PC name, and the local date and time it was made.
- The installer in a top-level folder of its own.
- **Beside the ZIP, not inside it:** a small file holding the ZIP's SHA-256, written by DEV. It catches a wrong,
  damaged or half-copied ZIP. It is not protection against a hostile archive: you use only project-made releases you
  trust. No signing, no keys.
- *Where:* in moving software and data between trees. *Status:* agreed by both AIs. *From:* Z02, C4, G05.

**REQ-18. Checking a ZIP before it is used**
- **A release** is checked against its separate SHA-256 before it is unpacked or anything in it runs, by a program and
  never by eye: by the tree's own launcher where one exists, otherwise by a short documented check using Windows' own
  tools. Then its paths are checked as safe (plain relative paths; nothing escaping, duplicated, aliased or linked)
  and it is unpacked into an empty folder outside every tree.
- **A backup** carries simple facts about itself (role, PC, optional instance word, when made, the release it held,
  each game's last draw). It is checked when used: Python's own ZIP checks, the same safe-path rule, and the checks of
  whatever uses it. No checksum scheme for backups.
- **No ZIP is ever written over, and none is presented before it is complete:** written under a unique temporary name,
  published only when whole; a name already taken is refused.
- A ZIP's role is read from inside it, never from its name.
- *Where:* in moving software and data between trees. *Status:* agreed by both AIs. *From:* Z03, P19, C4, TPC-02.

**REQ-19. One way to install: the release's own installer**
- You check and unpack a release (REQ-18) and start its installer, naming the one target tree. The same way makes a
  fresh tree and updates an existing one. A PC needs only Windows, the listed Python, Chrome for the updater, and the
  ZIPs.
- The installer is never run from a backup; a backup is only ever read. (A tree restored from its own backup then runs
  its own installed software as normal.)
- A faulty installer is mended by a new release from DEV, never by editing a ZIP.
- The installer has a fingerprint of its own, like the updater and the reports: changing it never causes a
  recalculation.
- *Where:* in moving software and data between trees. *Status:* decided by you. *From:* Z04.

**REQ-20. What an install does, and does not do**
- **Your install is where DEV prevails.** In order: it checks the release (each part's approval against its bytes);
  checks the target (the right kind of folder, not locked, which release it last applied, its Python and packages,
  REQ-21); shows you the plan; takes the lock; makes the tree's own backup; then acts.
- Within what the release offers and the tree can take, it puts missing approved software back, replaces altered or
  older approved software, adds approved methods, and makes each named method's status agree with the release
  (retiring from that tree's next draw; reinstating as REQ-14).
- It never approves anything, never installs unapproved bytes, never removes or changes a method the release does not
  name (it names it and leaves it alone), and never installs an absent retired method just to retire it. A method that
  cannot be taken as it stands is held back and named.
- **The tree records what it now holds** (each part and its fingerprint) and the release it last applied.
- **An older release than the tree last applied is refused** unless you say so on the command line. The date in a
  release's name is a guide, not a guaranteed order; when unsure it shows both and asks.
- A look-only run shows the plan and writes nothing.
- **If it stops after changing anything, the tree stays locked**, so no ordinary or scheduled job runs on a
  half-installed tree; the same holds for a half-finished copy (REQ-25). You clear the lock as the manual says for a
  left-behind lock, then run the same release again, restore, or make a fresh tree.
- **An install that finished but left calculations or reports owed** is not half-installed: an ordinary job finishes
  the owed work (REQ-09); the run is not clean until it is done.
- Running the same release again is safe: it does only what is left, changes no boundary that is already right, and
  reconciles any local retire or reinstate done since.
- Afterwards the tree's own job runs without fetching, as today; fetching is your ordinary run.
- *Where:* both: they must agree. *Status:* agreed by both AIs. *From:* Z05, P11, P13, C1.

**REQ-21. Python and packages: the same exact versions on every PC**
- One short list names the exact Python version and the exact version of every package the project and its tests use,
  including what those packages bring with them. It travels in every release, so every tree on both PCs installs the
  same versions. One project script installs exactly those, ready-made packages only, on every PC, and says plainly
  when it could not finish.
- **Running the script brings a tree to DEV's listed versions.** Upgrading is deliberate: DEV changes the list, tests,
  and releases it; a package change alone causes no recalculation unless DEV's testing shows a real numerical change.
  Python stays at 3.15.2 until the upgrade you have already scheduled after the stock-take.
- **An install that finds the tree's Python or packages out of date** puts in only the four environment scripts,
  changes nothing else, releases the lock, and tells you exactly what to do: install the listed Python if it differs,
  delete `.venv`, run `create_venv.bat`, run the dependency script, run the installer again. A fresh tree takes the
  same path. Nothing installs packages unattended.
- **NEW (an interaction resolved):** while that install is pending, the four new scripts are not treated as altered
  software (REQ-22), and an ordinary job says an install is pending and repeats those instructions instead of running
  old software on a rebuilt environment.
- A job warns if its Python or any listed package differs from the list; the job log records them, as now.
- *Where:* both: they must agree. *Status:* agreed, with a point NEW in this baseline. *From:* Z15, C2, ZC-14.

**REQ-22. Ordinary runs notice missing or changed software; they never install**
- During an ordinary research, updater or reporting run, where the system can tell that installed software is
  unexpectedly missing or altered (against the record of what the tree holds, REQ-20), it says so before trusting or
  discarding any affected work, warns or stops as fits, and names your remedy: the release's installer.
- It never installs or approves anything by itself. Not every absence can be detected.
- DEV is different: its software is Git's, and ordinary development changes there are not damage.
- *Where:* both: they must agree. *Status:* decided by you. *From:* P13.

### F. Trees: making, copying, moving, recovering

**REQ-23. A fresh tree**
- Made by the release's installer into an empty folder whose name ends in its role. Nothing runnable is left until its
  software, settings and `.venv` are complete. You write its settings from the example and build its `.venv` (REQ-21);
  its first job fetches each game's whole history from the official source and calculates everything.
- Each method's start draw is today's rule: the last draw the tree holds when the method is first settled there, so a
  fresh tree's methods count from the draw after its first history. A fresh tree does not receive retired methods.
- **If you choose** (for example if the official source no longer serves a whole history), the two results files and
  their ledgers may be taken from a PROD's backup instead, checked first. A STOP from the official source stays a
  STOP: no automatic fallback or retry.
- A fresh tree never receives another tree's calculations. Its history and its summary series start truthfully as new.
- *Where:* in moving software and data between trees. *Status:* decided by you. *From:* Z08, P20, C3, G13, U02.

**REQ-24. The first install of the new system**
- **The 3900X's QA first, then its PROD, start fresh** (REQ-23): a last backup; the old tree renamed so that its
  launchers refuse, its Scheduled Tasks off; nothing deleted. **The i5's PROD starts fresh** the same way. One
  procedure for every new tree.
- Nothing is carried over from the old trees; no reading or conversion of today's backups. The old trees and their
  backups stay as the record of what went before; they are used with their own old commands, not the new ones. You
  decide when, if ever, to delete them.
- **What starts again:** each fresh tree's methods count from the draw after its first history, so its second summary
  series starts anew; its forecasts for past draws read as made after their results.
- **NEW (DEV spelled out):** DEV is not made afresh. It takes the new software from Git, has its settings file
  rewritten from the new example (REQ-30) and its `.venv` brought to the listed versions; the engine change
  recalculates DEV's stored work once, as any engine change does.
- *Where:* in moving software and data between trees. *Status:* agreed, with a point NEW in this baseline. *From:*
  Z09, C3, TPC-09.

**REQ-25. Which ZIP may go where, and what each carries**
- A release: software into a QA or a PROD (DEV's software is Git's). A PROD's backup: data into DEV; data, software or
  both into a QA; both together into a PROD (a replacement). A QA's backup: data into DEV; otherwise only its own
  restore. Any tree's own backup: its own restore. Never DEV or QA data into a PROD. No source is ever required for a
  PROD: it can always start fresh.
- **Data** means the accepted results and the calculations. It never brings the source's software, start or retirement
  files, settings, report preferences, logs or `.venv`; the receiving tree keeps its own and works out what to make
  again.
- **Software or both** from a PROD brings its software with its start and retirement files; it is a trusted snapshot,
  not an approval: DEV's next release still has the last word.
- The receiving tree's settings and report preferences are never overwritten.
- Before replacing anything the copy checks the backup and its scope, shows both games' last draws on each side and
  what will be calculated again; an older last draw in either game needs your word. It takes the lock and backs up
  first; a copy that stops half way keeps the lock (REQ-20). A copy replaces its scope and never merges forecasts;
  every line keeps its original origin.
- *Where:* in moving software and data between trees. *Status:* agreed by both AIs. *From:* Z07, C1, G06, TPC-03.

**REQ-26. Moving a tree**
- By hand: switch off its Scheduled Tasks, make sure no job runs, move the folder, delete and rebuild `.venv`, adjust
  the settings file and the tasks, run. Nothing is made again merely because the tree moved (REQ-10).
- *Where:* in moving software and data between trees. *Status:* decided by you. *From:* Z10, G07, G09, U12.

**REQ-27. Recovering an unhealthy tree: your choice**
- **You choose whatever is simplest and safest, at any point; there is no required order:** let self-repair work (it
  runs anyway); run the same release again; restore the tree's own backup; or **make a fresh tree (REQ-23), which is
  an ordinary choice, even the first one.** Nothing replaces, abandons or deletes a tree automatically.
- **Restoring by hand:** rename the tree aside; check the backup and unpack it into an empty folder of the right name;
  rebuild `.venv`; review the settings (another PC: adjust them); run a job without fetching; then the ordinary run.
  The backup is known by its role from inside it, never by a path. A helper is postponed.
- A fresh tree's consequences are stated plainly (REQ-24's "what starts again"); the old tree and its backups are kept
  aside where practical.
- DEV's recovery stays yours: your full backup or DEV's own backup, then Git.
- *Where:* both: they must agree. *Status:* decided by you. *From:* Z11, P14, C1, U01, U11.

**REQ-28. The true stops stay**
- Faults the system must not decide for you still stop it, with clearer messages that say what to do: a website
  conflict (REQ-06), an unavailable or incomplete website, a file that cannot be written, a full disk, a failed
  worker, a left-behind lock, missing or invalid settings, a missing Python.
- Nothing is deleted without your word; no unsafe automatic retry.
- *Where:* both: they must agree. *Status:* decided by you. *From:* P14.

**REQ-29. Names, not identities; each line records its PC**
- No persistent tree identity. A tree is what its folder and settings say.
- ZIP names carry the kind, the role, the PC's name (taken from Windows), an optional short instance word, and the
  local date and time. The instance word is only for two trees of one role sharing a PC or a backup folder; nothing
  relies on it for safety. Each tree keeps its own backup folder (recommended).
- **Each computed line records the PC it was computed on**, beside today's role and folder. Old lines read "PC not
  recorded"; copied lines keep theirs; everything that reads computed lines keeps reading old ones. The PC also goes
  into each ZIP's facts and the job log.
- A release's identity (REQ-17) is a different thing and is needed.
- *Where:* both: they must agree. *Status:* decided by you. *From:* Z12, P24, G10, TPC-05.

**REQ-30. The settings file**
- It holds the tree's role, its backup folder, an optional transfer folder, workers and spread, and the optional
  instance word. **It no longer names any tree's folder:** the root is where the launcher is, and the role must match
  the folder name's ending. No other tree's place appears anywhere. The backup and transfer folders lie outside the
  tree.
- It is never overwritten by an install or a copy; a restore brings the tree's own back, which you review.
- It records the PC it was written for, and a job on another PC warns (check workers, the backup folder and `.venv`).
  A warning, never a refusal.
- *Where:* in each tree. *Status:* agreed by both AIs. *From:* Z13, G08, TPC-07.

**REQ-31. The fixed game definitions**
- They stay in `GAME_DEFINITIONS.json`, in the engine's scope, travelling with every release. A change to them is a
  scientific change. Nothing to build.
- *Where:* standing rule. *Status:* decided by you. *From:* Z14, G15.

### G. Telling you, and running unattended

**REQ-32. Telling you what happened**
- Ordinary work stays plain information. An abnormal repair gets a short numbered warning by kind (about six kinds),
  saying the game, the method or file, what was found, what was done, what is left, and the exact command or action
  that remedies it where one exists; repeated at the end of the run.
- Every install, copy and restore shows, before acting: source, release, target, both games' last draws, what will
  change and what will be calculated again; and at its end what was done and what is owed.
- A run never finishes "clean" over something unsettled.
- The updater's END line gets a time.
- *Where:* both: they must agree. *Status:* decided by you. *From:* P15, P21, Z18.

**REQ-33. Look before overwriting; never invent history**
- Credible evidence that already exists (backups, the updater's earlier results files) is used before a damaged or
  conflicting file is replaced. Separately kept evidence is only what an unresolved fault needs, with its place and
  reason named in the warning, and it goes when the fault is resolved. No pile of damaged files (REQ-07).
- A lost start draw, retirement draw, time or ledger line is never made up.
- *Where:* both: they must agree. *Status:* decided by you. *From:* P16.

**REQ-34. Running unattended**
- You may set Scheduled Tasks for chosen trees, and switch them off for moves and maintenance; neither AI nor the
  runner sets or runs them.
- No persistent STOP marker and no daemon. The lock, the updater's STOP and the job's unclean ending, the owed-work
  note and truthful exit codes are enough. A blocked or challenged website is for you to look at; the schedule is not
  a retry loop.
- *Where:* in each tree. *Status:* agreed by both AIs. *From:* Z17, C5, G12, TPC-06.

**REQ-35. Plain words**
- One glossary in your terms; "make again", "put back" and "re-establish" kept distinct; codes only for tracing,
  always beside plain words. This baseline's numbers (REQ-01 to REQ-37) are the only ones the design uses; every older
  code is mapped to them once, in the appendices.
- *Where:* standing rule. *Status:* decided by you. *From:* P22.

### H. Proving it, and what is left out

**REQ-36. Tests, rehearsal and acceptance**
- Small tests on invented data, both games, within the existing suites; rehearsals in the scratch folder of the cases
  that matter: a wrong or damaged release refused; a fresh tree; an update, a repeat, an older release refused; status
  by release and by the local commands; an interrupted install and copy and their recovery; a copy's scope; a move and
  a restore; two trees of one role; a lost start draw and retirement; a results file fetched again; the exact package
  list and a mismatch; old lines still read, and the PC kept through a copy.
- Your own live exercises on OZLOTTO only, in throwaway trees, each on a separate GO; the first real trees (the
  3900X's QA, then PROD; the i5's PROD) are accepted by their ordinary first jobs. No cross-PC comparison campaign.
  Today's trees stay as the fallback.
- *Where:* both: they must agree. *Status:* agreed by both AIs. *From:* P26, Z19, C6, TPC-08.

**REQ-37. Not required, and postponed**
- **Not required:** any tree identity; PAR2 or blockchain; an integrity scheme for backup ZIPs; reading backups
  automatically; a registry of unresolved faults or repeated warnings; a history of a method's "on" and "off" periods;
  carrying today's trees or backups into the new system; a persistent STOP marker. The PC's date is yours to keep
  right; links and junctions are not used.
- **Postponed until a real need:** a separate scientific fingerprint; a restore or move helper; a newer installer
  installing an older release.
- *Where:* standing rule. *Status:* decided by you. *From:* P18, Z20, TPC-01, ZC-09.

## 3. The risks you have accepted

| Risk | What is accepted | Requirement |
|---|---|---|
| A start draw or retirement lost with no record left | not noticed at all | REQ-15 |
| A lost retirement that is noticed | warned of once; the method runs again and changes the rankings and both summary series until you retire it again or install from DEV; the new boundary is not the original | REQ-15 |
| A lost start draw | the method counts from now | REQ-15 |
| A stored calculation or a report altered so that it still looks valid | the start-of-job check is not a promise to detect everything; a report damaged under its own name may not be noticed | REQ-10 |
| Missing software the system cannot tell is missing | not every absence is detectable | REQ-22 |
| A release's checksum | guards against accident, not against a hostile archive | REQ-17 |
| Backup ZIPs | no extra integrity scheme; a damaged one is found when it is used | REQ-18 |
| No earlier results file survives | the "which draws changed" warning says nothing was left to compare | REQ-06 |
| Fresh trees at the first install | the second summary series restarts; past forecasts read as made after; the old record lives only in the old trees and backups, used with their old commands | REQ-24 |
| The official source may not serve a whole history, or may block | a STOP stays a STOP; you may seed from a PROD backup; an unattended tree waits until you look | REQ-23 |
| The same package versions | do not promise bit-identical results on different processors | REQ-21 |
| The date in a release's name | is a guide to order, not a guarantee | REQ-20 |

## 4. How the design will be made (unchanged from the joint document v1.1)

One design for the whole, on Fable. A short whole-system skeleton first (Fable at extra effort), every shared
mechanism defined once; the reviewer examines the skeleton before any section is written. Then sections (Fable, High),
each declaring what it uses and assumes, with one table of every command against every shared mechanism, re-checked as
each section is added; the text committed after each section and the handovers refreshed. Then a final cross-check in
one sitting (extra effort), walking faults that cross sections. Then the reviewer's whole-design review, and your
ratification before anything is built.

**The design must show:** (1) nothing left out: every requirement here accounted for; (2) the parts fit; (3) the
science and the safeguards kept; (4) simple first: reuse what works, one mechanism not two, extra complexity
justified; (5) a short table you can check, from each requirement to where the design meets it; (6) both AIs concur,
or show you where they differ; (7) you ratify; a flaw found later is corrected in the design itself.

**Then:** build and test in the stages the design sets, each on your GO; bring it into use (REQ-24); the joint
stock-take (phase E); the Python 3.15.3 reminder; research resumes.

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

## 6. Glossary

| Term | Meaning |
|---|---|
| role | DEV, QA or PROD: what a tree is for. Several trees may share a role, even on one PC. |
| tree | One environment: its software, data, results and settings in one root folder. |
| fresh tree | A newly made, empty tree that fills itself from the official source. Not a moved, copied or restored tree. |
| official draw results | The results published by Lotterywest-GOV, the one official source. |
| results file | A game's accepted draw results in a tree: `source_data\<GAME>_results_master.csv`. |
| ledger | The record of every accepted update of a results file; its last line names the current file. |
| earlier results file | The results file as it was before an update, kept by the updater in `source_data\backups`. Not a backup ZIP. |
| download | What one update fetched from the website, kept in `source_data\grabs`. Not evidence of acceptance. |
| first fill | Fetching a game's whole history into a tree that has none. |
| a method | One family and variant: a way of ranking the numbers for the next draw. |
| a method's stored work | Its forecasts and scores for each draw, kept in the tree. |
| summary series (OV-1) | The two exploratory series that summarise all methods together; no error bound. |
| the job's record | One per game: what the last completed calculation computed, from which results, with which methods and their start and retirement draws. |
| start draw | The draw a method has been in place since in this tree; it counts in the second summary series from the next draw. |
| retirement | The draw from which a method makes no forecast and no longer counts. Its earlier results stay. |
| reinstate | Take a retirement back, as if the method had never been retired. |
| status | Whether a method is active or retired. |
| approved | Marked by you in DEV (`Make_Installable.bat`) as fit to install, for exactly those bytes. |
| release | The ZIP DEV makes: all approved software, every method's status, the installer, the package list. |
| backup | A tree's own ZIP of itself, made by `Backup.bat` and by the jobs. |
| installer | The program inside a release that makes a fresh tree or updates one. |
| the record of what the tree holds | Written by an install: each installed part and its fingerprint, and the release last applied. |
| draw hole | A draw missing where one should be (REQ-08 says what is not a hole). |
| owed work | Work a repair or an install has made necessary and that is not yet done. |
| make again | Recalculate or re-report from sound inputs. |
| put back | Restore a lost thing to its original value from evidence. |
| re-establish | Set a lost thing anew, saying it is not the original. |
| credible | Readable and valid in form; a file that is not credible is treated as missing. |
| the lock | `records\TREE.lock`: a command is working on the tree, or stopped and left it. Never removed automatically. |
| half-installed | An install or copy that stopped after changing something: the tree stays locked. |
| clean | A run that finished with nothing unsettled. |
| instance word | An optional short word in the settings file, used in ZIP names when two trees of one role share a PC. |
| `.venv` | A tree's own Python environment and packages; never copied, always rebuilt by the two scripts. |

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
| Z07 | REQ-25 | Z20 | REQ-37 |
| Z08 | REQ-23 | C1 | REQ-20, REQ-25, REQ-27 |
| Z09 | REQ-24 | C2 | REQ-21 |
| Z10 | REQ-26 | C3 | REQ-23, REQ-24 |
| Z11 | REQ-27 | C4 | REQ-17, REQ-18 |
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
| 1 | New draws to fetch (catch-up) | REQ-04 |  |
| 2 | A game with no results at all (first fill) | REQ-04, REQ-23 |  |
| 3 | Results update stopped half way | REQ-05, REQ-09, REQ-32 |  |
| 4 | Ledger's last line cut short | REQ-05, REQ-32 |  |
| 5 | Results file or ledger missing or damaged | REQ-05, REQ-06, REQ-11, REQ-32 |  |
| 6 | Both results files gone, calculations still there | REQ-05, REQ-11, REQ-32 |  |
| 7 | First fill stopped half way | REQ-05, REQ-09 |  |
| 8 | Half-written temporary file left behind | REQ-05, REQ-33 |  |
| 9 | Results file cannot be written | REQ-09, REQ-28 |  |
| 10 | Website disagrees with a draw already held | REQ-06, REQ-28, REQ-33 |  |
| 11 | Website unavailable or incomplete | REQ-04, REQ-28 |  |
| 12 | PC clock wrong | REQ-37 |  |
| 13 | (withdrawn: links and junctions) | REQ-37 |  |
| 14 | Normal recalculation | REQ-01, REQ-03 |  |
| 15 | Results changed under stored calculations | REQ-05, REQ-10 |  |
| 16 | Last line of a method's stored work cut short | REQ-01, REQ-08 |  |
| 17 | A method's stored work damaged | REQ-08, REQ-11, REQ-32 |  |
| 18 | A method's stored work missing | REQ-08, REQ-11 |  |
| 19 | OV-1 series missing or damaged | REQ-01, REQ-11 |  |
| 20 | The job's record or engine marker missing | REQ-10, REQ-11 | the surviving record is only quoted (REQ-15), not used to put anything back |
| 21 | A method's start draw file missing or garbled | REQ-15 | not put back: the method counts from now, with the warning of REQ-15 |
| 22 | A method's retirement file garbled | REQ-13, REQ-15 | unchanged in effect (the method is skipped until you settle it); no putting back |
| 23 | A method's calculation fails | REQ-32 |  |
| 24 | A worker process fails | REQ-04, REQ-28 |  |
| 25 | The PC stops mid-job | REQ-04, REQ-09, REQ-28 |  |
| 26 | Reports missing or out of date | REQ-12 |  |
| 27 | A report open in Excel | REQ-12, REQ-32 |  |
| 28 | Run_Reports.bat finds no current calculations | REQ-09, REQ-12, REQ-28 |  |
| 29 | REPORT_SETTINGS.ini invalid | REQ-12, REQ-28 |  |
| 30 | Reports' status file damaged | REQ-12 |  |
| 31 | After-job backup not made | REQ-16, REQ-32 |  |
| 32 | Lock left behind | REQ-04, REQ-28 |  |
| 33 | Installed software missing or changed | REQ-20, REQ-22 | the remedy is the release's installer; today's cross-tree commands are replaced |
| 34 | Settings, paths or Python missing | REQ-28 |  |
| 35 | Install, copy or restore stopped half way | REQ-09, REQ-20, REQ-25 | a half-finished install or copy keeps the lock; the remedies are those of REQ-20 |
| 36 | Disk, clock or another program at fault | REQ-28, REQ-33 |  |
| 37 | Whole source_data folder deleted | REQ-05, REQ-11 |  |
| 38 | Whole calculations folder deleted | REQ-08, REQ-11 |  |
| 39 | A stored calculation altered but still valid-looking | REQ-10 | no check of which tree made the record; deliberate changes marked by the command that made them (REQ-10) |
| 40 | A method's retirement or start file deleted | REQ-13, REQ-14, REQ-15 | option A: warned of, not put back; the one-game partial case no longer arises |
| 41 | Record of which reports you asked for lost | REQ-12 |  |
| 42 | REPORT_SETTINGS.ini deleted | REQ-12 |  |
| 43 | A report damaged under its own name | REQ-12 |  |
| 44 | A method's software or a shared program folder lost | REQ-20, REQ-22 | the start draw is not put back; the installer puts approved software back |
| 45 | DEV's install approval mark lost | REQ-22 |  |
| 46 | Job log lost | REQ-37 |  |
| 47 | Lock deleted while a command runs | REQ-04 |  |
| 48 | Older ledger lines damaged | REQ-05, REQ-33 |  |
| 49 | Saved downloads or earlier results files lost | REQ-06, REQ-07 | older downloads are removed on purpose; a few earlier results files are kept (REQ-07) |
| 50 | Every trace of a game gone | REQ-05, REQ-23 |  |
| 51 | A wrong draw older than five months, in both file and ledger | REQ-06, REQ-11 |  |
| 52 | A defect in the software itself | REQ-03, REQ-36 |  |
| 53 | An install ZIP cut short, altered or wrong | REQ-18 |  |
| 54 | A backup ZIP damaged or its folder deleted | REQ-16, REQ-37 |  |
| 55 | A whole tree lost, or its settings wrong but plausible | REQ-23, REQ-27 | a fresh tree is an ordinary choice, even the first; restore is by hand; Create_Tree is replaced by the installer |
| 56 | Disk full, permissions, a file where a folder should be | REQ-28, REQ-33 |  |
| 57 | A repair itself interrupted, or forgotten | REQ-09 |  |

## Appendix C: earlier statements that this baseline supersedes

| Where | What it said | Replaced by |
|---|---|---|
| Joint v1.1, proposals 9 and 10 | putting a lost start or retirement draw back from the job's record; the one-game partial case | REQ-15 (option A, entry 925) |
| Joint v1.1, proposal 14; register row 55 | a new tree as "the last resort" | REQ-27 (entry 928) |
| Joint v1.1, proposal 24 | a record trusted only if made in this tree | REQ-10: no tree identity; the record is only quoted |
| Joint v1.1, proposals 13 and 20, and the plan's old command names | `Install.bat`, `Create_Tree.bat` and the other cross-tree commands | REQ-19, REQ-20, REQ-23, REQ-25 |
| ZIP v0.6, Z09 | each 3900X tree carried forward from its own backup | REQ-24 (entry 931) |
| ZIP v0.6, ZE-01 and Z20 | no PC on each line; versions not pinned | REQ-29, REQ-21 (entries 929, 930) |
| Entry 934, "releases the lock ... it can still run in the meantime" | an ordinary job running between the stop and the installer's second run | REQ-21: the job says an install is pending |

## Appendix D: notes for the design's skeleton (not requirements)

1. One small note per tree may serve four needs at once: work owed (REQ-09); "a copy, restore or install has just
   happened" for the start-of-job check (REQ-10); an install pending its environment (REQ-21); and what a
   half-finished command was doing (REQ-20, beside the lock). One mechanism, not four.
2. The package list is best one small file read by both the dependency script and the job's check (REQ-21).
3. How the reading programs treat old lines with no PC (REQ-29), and the number of earlier results files kept
   (REQ-07), are the design's to fix.
4. The check of a release before unpacking, on a PC or tree with no launcher yet (REQ-18), needs a short, exact,
   paste-proof procedure in the manual.
5. Retiring a whole family in one command may be offered as a convenience (REQ-13).
6. The commands that go: `Install.bat`, `Create_Tree.bat`, `Copy_From_PROD.bat`, `Retire.bat` and `Restore.bat` as
   cross-tree DEV commands. The commands that come: make a release (DEV); the installer (in the release); copy from a
   PROD backup (in the receiving tree); retire and reinstate (every tree). `Make_Installable.bat`, `Backup.bat`,
   `Run_Research.bat`, `Run_Reports.bat`, `Run_Results_Updater.bat` and `Who_Uses.bat` stay.

END.
