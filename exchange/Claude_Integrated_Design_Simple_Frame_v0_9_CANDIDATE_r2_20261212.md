# The one integrated design: the simple frame (v0.9 CANDIDATE r2; ratified v0.8 by RAT-163 and RAT-164; RAT-167 proposed)

10 December 2026, 22:19. Written by the Claude web chat **on Opus 5.5 (High)** (the owner's plan, entry 963: Fable is
kept for the final cross-check; the reviewer applies extra vigilance). It is v0.5 with the frame points of the
reviewer's turn 7 made (`exchange/ChatGPT_Simple_Frame_v0_5_Baseline_v1_2_Focused_Review_20261210.md`, blob
`7d005192`: FC-01 and FC-02); its baseline points are in the v1.2 candidate r2. The architecture is unchanged and
agreed. The reading notes SF-C01 to SF-C06 bind the sections. Nothing is built, and nothing is authorised on any PC.

**v0.7, 11 December 2026, 22:30, on Opus 5.5: RAT-164 (a release is one ZIP, unpacked whole by the owner; the separate
SHA-256 file goes), with the reviewer's CP1-B01 to CP1-B03 (decision log entry 1000): section 2's REQ-16 to REQ-18
lines; points 7, 8 and 10 of section 3; the table of section 4; section 5's first point. Nothing else changed.**
**v0.8, 12 December 2026, 00:50, on Opus 5.5: the reviewer's N01
(`exchange/ChatGPT_RAT164_165_166_Document_Delta_Review_20261212.md`): the installed record's release named "(name and
time, from RELEASE.json)" as in S1 v0.6 and REQ-20, in section 3 after point 10. Nothing else changed.**
**v0.9 CANDIDATE, 12 December 2026, by the Claude web chat on Opus 5.5 (Fable having run out; the reviewer is told):
the corrections the owner decided on 12 December (decision log entries 1034 to 1040; the list of differences for his
approval, `exchange/Claude_RAT167_List_Of_Differences_v0_1_20261212.md`): section 2's REQ-04, REQ-12, REQ-18 to
REQ-21, REQ-25 and REQ-36 lines; section 3's points 5, 7 and 8; section 4's table; section 5's first point. Each
changed place says "(RAT-167)". Nothing else changed; v0.8 stays unchanged as the record.**
**v0.9 CANDIDATE r1, 12 December 2026, on Opus 5.5 (step 2e): the reviewer's review of the candidates (R167-B02,
B03, C01, C02) and the owner's decisions of 12 December on the BAT rule (decision log entries 1042 to 1045):
section 2's opening and its REQ-04, REQ-12, REQ-13, REQ-18 to REQ-22 and REQ-29 to REQ-31 lines; section 3's points
1, 2, 5 and 8 and its last paragraph; section 4's table; section 5; section 6's opening. Each changed place says
"(RAT-167 r1)". The list of differences is `exchange/Claude_RAT167_List_Of_Differences_v0_2_20261212.md`. The
v0.9 candidate stays unchanged as the record.**
**v0.9 CANDIDATE r2, 12 December 2026, on Opus 5.5: the reviewer's R167-R1-02: in point 8's full sequence, the
environment step is said to be stage 1's alone ("(RAT-167 r2)"). Nothing else changed. The list of differences is
`exchange/Claude_RAT167_List_Of_Differences_v0_3_20261212.md`.**

**This frame is not a complete description of what was decided.** The ratified baseline (v1.1, as amended by
RAT-162) and the decisions and agreed approaches behind it govern: the 26 joint proposals, the ZIP requirements,
the risk register's treatments, and the owner's decisions, later ones winning. They were read again in full for
this frame. Section 2 restates each decided approach in a sentence or two so that a missing one can be seen. The
reviewer is asked to check this frame **against those sources, not against itself.**

## 1. The criterion

Start from today's working system. **Simplicity first; complexity only where warranted.** Scientific correctness
is rigorous. Ordinary operations are simple and reliable. Common recoverable faults are repaired where that is
straightforward. Unusual faults get a safe refusal and clear instructions. Remote faults are accepted: **if a
command is interrupted, run it again; if that does not put things right, restore a backup or start a fresh
tree.** Nothing is designed or tested for each moment at which a PC might stop.

## 2. The decided approaches this frame carries

Each line gives the decision as it now stands. **[Changed 10 Dec]** marks what the owner changed on 10 December
(RAT-162); the words of that change were first set out in the baseline v1.2 candidate r2
(`exchange/Claude_Requirements_Baseline_v1_2_Candidate_r2_20261210.md`, now history), and section 6 lists them.
(RAT-167 r1) The baseline in force is v1.3 (`doc/Predictive_Randomness_Integrated_Requirements_Baseline_v1_3.md`),
with the v1.4 candidate r1 proposed for RAT-167. Everything else is as ratified.

**The aim and the standing rules**
- **REQ-01.** You run the ordinary commands; what the system can see is missing, damaged or out of date it puts
  right where it can, and says so; it says plainly what it could not finish. A fresh tree is a strong remedy,
  which is why protections stay light.
- **REQ-02.** One DEV under Git; any number of QA and PROD trees on either PC, each run on its own. No command of
  one tree reads, changes, locks or runs anything in another. Software and data move only as ZIP files.
- **REQ-03.** The science rules stand: N-1 isolation; games never pooled; TOP and WORST from one ranking; the draw
  number the only time axis; both summary series exploratory; only approved software; the sealed Mode H records
  never altered. A forecast made again is truthfully labelled as made after its result was on file; that label
  is provenance, and nothing is engineered to preserve when a line was computed.
- **REQ-04.** The safeguards stand unchanged: the one official source and its manners; no website work in a job
  run without fetching or in the reports; the lock, kept when a job cannot prove its workers gone, removed only
  by the owner; no automatic retry; each tree its own folder, settings and `.venv`; **(RAT-167)** the text-file
  standard of RAT-142, as its standard has it (CRLF on disk, the `.jsonl` lists included; RAT-167 r1: a Linux `.sh`
  file LF).

**The official draw results**
- **REQ-05.** A results file or ledger that is lost or damaged is put back by fetching that game's whole history
  again, validated as today. That game only. A first fill of an empty tree is said as "first fill", a repair as a
  repair. **[Changed 10 Dec]** Nothing is made again merely because a repair happened: REQ-08's ordinary check
  applies, as at any run.
- **REQ-06.** An ordinary update checks the current month and the five before. A fetched draw that differs from a
  valid results file the tree holds STOPS that game's update, names the game and the draws, and replaces nothing.
  The STOP depends on the results file alone: a lost ledger is no way round it; a file that is not valid is
  treated as missing. The owner decides. **[Added 10 Dec]** If the official results really have changed, his
  remedy for a PROD is a fresh tree. Deleting the results file still has the history fetched again (entry 910);
  the warning then names the draws that differ from the earlier accepted results files kept, never from a
  download, and never says "nothing changed". Never another source; never an automatic retry.
- **REQ-07.** The updater keeps a few earlier accepted results files per game (five). **[Changed 10 Dec]** Only
  the newest download per game is kept. Only its own files are tidied; a backup ZIP is never deleted.

**Calculations, holes and reports**
- **REQ-08.** A draw missing where one should be, in a method's stored forecasts or scores or among the reports
  asked for, is filled, recalculated and re-reported. Only what is affected is made again; a whole method where
  that is the simple sound way. Not holes: a draw a method properly declined; a draw not yet scored; draws before
  enough history; draws after retirement; reports never asked for.
- **REQ-09.** **[Changed 10 Dec]** Owed work is what the stored work and the reports' inventory show to be missing
  or unsupported; any run finishes what it finds within its scope. The reports command never fetches or
  calculates: it says what is owed and which command finishes it. After an interruption: run it again.
- **REQ-10.** Before a job replaces its record of what it last computed, it compares the disk with that record,
  read before anything removes it. A method whose stored lists differ is recalculated. It is not a promise to
  detect everything. A tree that moved changes nothing. No tree identity. **[Changed 10 Dec]** A start or
  retirement that differs from the record is a plain notice; no register of deliberate changes is kept.
- **REQ-11.** Deleting a results file, a ledger, a method's stored work, the summary series, the job's record or
  reports is a supported fix: the next run makes them again and says so. Not fixed by deleting: software,
  settings, approval marks, the lock, a method's start and retirement files.
- **REQ-12.** A missing report that was asked for is made again. If the record of what was asked for is lost
  **(RAT-167, as accepted at RAT-163)** and evidence of earlier reports survives: all ranking reports, the latest
  workbook if enabled, and any known requested historical workbooks; with no evidence, what was asked for (LAST by
  default; RAT-167 r1), the commands for the rest named; an ALL, a DRAW n or `--workbooks` asked for is made as
  asked. A fresh tree is
  not given every historical report. A lost "written at" time is shown as unknown. Missing optional settings mean
  the defaults; invalid settings stop the reports.

**Methods**
- **REQ-13.** Retire and reinstate are commands in every tree, each acting on its own tree, under its lock, with a
  backup before a real change. A retirement starts at that tree's next draw for each game (a game with no results
  settles when it has them; never guessed). (RAT-167 r1, as S5) A retirement refuses for results that cannot be read
  only where it needs a new boundary in that game; an existing valid boundary is kept without reading them; a game
  with neither results file nor ledger gets its boundary later; a game whose pair is there but unusable is not such
  a game; a reinstate needs no results. Repeating an unchanged state is harmless; a method not installed is
  refused; either command settles a garbled retirement file; each says "this tree only: the next release from DEV
  may change it".
- **REQ-14.** Reinstating the same version is as if the method had never been retired: its missed draws are
  forecast and scored, labelled as made after; it counts in both summary series by their normal rules. No history
  of "on" and "off" periods. The same whether by the command or by a release.
- **REQ-15.** Nothing is put back locally (the owner's option A). The notice quotes the draw the last record held
  and names the remedies (the retire command; the next release). A lost start counts from the draw after the last
  held; lists are kept. A garbled retirement file passes the method over at every run, with the command that
  settles it, and the run is not clean. A loss with no record left cannot be noticed (accepted).

**Releases and installing**
- **REQ-16, REQ-17.** Two kinds of ZIP only. A release is DEV's approved software, always complete, with every
  method's status by name (active or retired), never DEV's draw numbers, flags, settings or data; its identity is
  RELEASE, DEV's PC and the local time; the installer in a top-level folder of its own; one ZIP and nothing beside
  it, carrying its own list of contents (RAT-164). A backup is a tree's own state, made even when the tree is
  unhealthy.
- **REQ-18.** A release is unpacked by the owner, whole, into a new folder outside every tree, and checked whole by
  its own start program before anything of a tree is read or changed (RAT-161, RAT-164). A
  backup's role, PC, release and last draws are read from inside it and from its name, never guessed (RAT-167 r1:
  no facts file, as the owner confirmed, entry 1036). No ZIP is ever written over. **(RAT-167)** A backup can be
  checked alone (the path-and-CRC check and its facts, no tree, its results pairs not checked), or with a named tree
  whose `.venv` checks the pairs (RAT-167 r1: said as not completed if it cannot).
- **REQ-19, REQ-20.** One way to install: the release's own installer, never run from a backup; a faulty one is
  mended by a new release; it has a fingerprint of its own, and changing it never causes a recalculation. An install
  is where DEV prevails: it shows its plan (a look-only run stops there; **(RAT-167)** a preliminary plan only,
  where the environment is not ready, and an older release needs the owner's word before the pause);
  takes the lock; backs up an existing tree (RAT-167 r1: before a pause too); puts back missing approved
  software, replaces altered or older,
  adds approved methods, makes each named method's status agree; never approves, never removes or changes a
  method the release does not name, never installs an absent retired method; holds back and names what it cannot
  take as it stands. It records what the tree now holds. An older release is refused unless the owner says so. If
  it stops after changing anything the lock stays. The same release again is safe. Then the tree's own job runs
  without fetching.
- **REQ-21.** One exact list of Python and package versions travels in every release; one script installs exactly
  those, ready-made packages only. An install that finds a difference puts in the environment scripts (RAT-167 r1:
  six files), stops, and the owner rebuilds `.venv` and runs the installer again (entry 934). **(RAT-167,
  restoring entry 934)** The installer runs with the tree's own `.venv` Python; only its first checks and that
  pause are made on the PC's own Python; it stops and is run again, never waiting at a question. A package installed
  but not on the list is a warning only, everywhere (RAT-167 r1: a `.venv` is at the list when its Python and every
  listed package are at their listed versions and nothing is inconsistent). (RAT-167 r1) No installer, copy or
  ordinary command makes, fills or deletes a `.venv`: the owner does, with the environment scripts; a copy of data
  alone with a `.venv` not at its own list is refused with instructions. **[Changed 10 Dec]** No pending state is
  kept; the manual says to switch the tree's Scheduled Tasks off during an install or copy. Outside an install a job
  warns of a difference, naming the tree's own environment scripts (RAT-167 r1).
- **REQ-22.** Ordinary runs notice installed software that is missing or altered, against the record of what the
  tree holds, before trusting or discarding work, and name the remedy; (RAT-167 r1, the owner's L1) in a QA or a
  PROD that is a STOP for every command but Backup. They never install. DEV is different.

**Trees**
- **REQ-23, REQ-24.** A fresh tree is made by the installer into an empty folder whose name ends in its role;
  nothing runnable until software, settings and `.venv` are complete; its first job fetches each game's whole
  history and calculates everything; its methods count from the draw after that history; it receives no retired
  methods and never another tree's calculations. At the first install the 3900X's QA, then its PROD, and the
  i5's PROD start fresh; DEV takes the software from Git. **[Changed 10 Dec]** Seeding a fresh tree's results
  from a PROD's backup is a hand copy described in the manual, made after the install and before the first job.
- **REQ-25.** A PROD's backup: data into DEV; data, software or both into a QA; both into a PROD (a replacement).
  A QA's backup: data into DEV. Never DEV's or a QA's data into a PROD. Data never brings software, start or
  retirement files, settings, logs or `.venv`. Software or both brings the software with its start and retirement
  files and its package list: a trusted snapshot, not an approval. The receiving tree's settings, report settings
  and logs are never overwritten. The source is checked before anything is replaced; both games' last draws are
  shown on each side; older data or software needs the owner's word. A copy replaces its scope and never merges.
  **(RAT-167)** The copy runs from an unpacked release (the owner's decision of 12 December); software alone asks
  for the accepted pairs, data or both for those and each game's record; a copy of software or both that must
  pause checks the backup's results after the pause, before anything else is replaced.
- **REQ-26, REQ-27.** A move is by hand, and nothing is made again because of it. Recovering an unhealthy tree is
  the owner's choice, in no required order: let it repair itself; run the same release again; restore its own
  backup by the manual's checklist; or make a fresh tree, an ordinary choice, even the first.
- **REQ-28.** The true stops stay, each in its own scope. Nothing of the owner's is ever deleted automatically.
- **REQ-29, REQ-30, REQ-31.** No tree identity. ZIP names carry kind, role, the PC's name, an optional instance
  word, the local time. Each computed line records the PC it was computed on; old lines read "PC not recorded".
  The settings file holds the tree's role, backup folder, optional transfer folder, workers, spread, optional
  instance word and the PC it was written for (another PC: a warning); it names no tree's folder and is never
  overwritten. (RAT-167 r1, the owner's L4) The backup and transfer folders lie on a local drive. The game
  definitions travel with every release.

**Telling the owner, and proving it**
- **REQ-32 to REQ-35.** Ordinary work is plain information; an abnormal repair gets a short numbered warning
  naming the game, the method or file, what was found, what was done, what is left and the exact remedy, repeated
  at the end. Every install and copy shows its plan before acting and its result after. A run never ends clean
  over something unsettled. The updater's END line has a time. Evidence the tree holds is looked at before a file
  is replaced; no pile of damaged files; nothing lost is ever invented. No STOP marker, no daemon. Plain words.
- **REQ-36, REQ-37.** **[Changed 10 Dec]** Tests cover what the design ordinarily does, on invented data, both
  games; rehearsals in the scratch folder (**(RAT-167)** a release refused by its own check of its unpacked files,
  not of the ZIP's bytes); the owner's live exercises on OZLOTTO only; each new tree accepted by
  its own first job. Not required and postponed: as ratified, with a restore helper, a seeding program and any
  recovery from an interruption beyond "run it again".

## 3. What is built: the design in ten points

Most of the system stays as it runs today. **One new file per tree:** `records\INSTALLED.json` (QA and PROD).

1. **(RAT-167 r1) A simple BAT stands alone; where real logic is needed, a thin BAT starts the Python program that
   does it** (the owner, 12 December 2026, entries 1043 and 1045, superseding the rule recorded in entry 946). A
   launcher BAT finds the tree's Python, starts the command's program (`src\research_command.py`, or in DEV
   `deploy\dev_command.py`) with its word, and passes the exit code on; no Python program stands between.
2. **Every ordinary command starts the same way:** the settings; the tree's own Python; the lock; in a QA or a
   PROD, the installed software against the installed record (a STOP if they differ, naming the installer); a
   warning if Python or a package differs from the list (RAT-167 r1: naming the tree's own environment scripts);
   the game definitions. A backup needs only the first
   three, so that it works on a tree in trouble.
3. **The updater.** The results file and ledger accepted as today: the ordinary update, unchanged. Nothing, and
   no trace of the game: the first fill, unchanged. Any other state is a repair: fetch the whole history; if a
   valid results file is held, compare every held draw: a difference STOPS, and a held history that agrees is
   accepted with any new draws; with none held, accept the history and warn, naming any draw that differs from the
   newest credible earlier accepted file, or saying that no comparison was possible; never "nothing changed". The
   ledger is continued, or started again, with a line marked as a repair; no earlier line is invented. Then it tidies
   its own files (REQ-07).
4. **The research job.** First, for each game, it reads its last record and compares: a list that differs means
   that method is recalculated, and the job says so; a start or retirement that differs is a plain notice. Then
   **the one check that deals with every hole:** every stored forecast records the draws it was made from, and
   every score can be worked out again from its forecast and the result held; whatever the results no longer
   support, or is missing where it should be, is made again; a method whose stored work cannot be trusted or
   followed is made again whole. Then the summary series, the new record, the reports. Each new line records
   the PC.
5. **The reports** go stale by their own rule (what they were made from has changed; the folder path alone no
   longer counts); a missing report that was asked for is made again; a lost record of what was asked for means
   all ranking reports where evidence of earlier reports survives, otherwise what was asked for, LAST by default
   (REQ-12; RAT-167 r1).
   They refuse without a current record and say which command is needed.
6. **Retire and reinstate:** the lock; a backup; the retirement file written with each game's next draw, or
   removed. The next job reconciles, and prints its notice.
7. **A release** is one ZIP made in DEV (RAT-164), holding `Install_Release` and `Copy_From_Backup` (each a thin BAT
   with its Python program), the installer, the software and `RELEASE.json`. The owner unpacks it whole outside
   every tree; the start program checks the unpacked release whole against its own list and DEV's approval, and
   runs **the receiver**: **(RAT-167)** its first stage on the PC's own Python, the rest on the target's own
   `.venv` Python (point 8).
8. **The receiver: one program, one contract, for installs and copies** (its code is the release's: it runs from
   the unpacked release, outside every tree, never the target's own code and never code from a backup).
   **(RAT-167, restoring entry 934) In two stages:** stage 1, on the PC's own Python, makes every check that needs no
   `.venv` and, if the target's environment is not ready, the pause below (a preliminary plan; the lock; the backup
   of an established tree; the environment scripts; stop); otherwise it hands over to stage 2, the target's own
   `.venv` Python running the release's receiver, which makes the rest, and waits for it without ever ending it
   (S7 section 3). **(RAT-167 r1) Where the environment is not ready** (an install, or a copy of software or of
   both), stage 1 makes only the checks possible without `.venv` (an older release's or older software's word
   included), shows the preliminary plan, locks, checks again, backs up an established tree and makes the pause;
   the full checks and the full plan below come in stage 2, once the environment is ready. A copy of data alone
   never pauses. Stage 2 makes its checks again; if it finds the environment not ready it refuses, changing
   nothing, and never pauses. In order (the full sequence):
   - **Check, changing nothing:** the unpacked release whole (by the start program), each approved part
     and method against its bytes, the installer and helpers included; or the backup's paths and Python's ZIP test,
     its role from inside it, and what the chosen scope needs (both games' accepted pairs; for data, the science
     record; for software, the backup's software against the installed record it carries), all checked in the
     outside folder, never in a live tree; the target (an empty folder whose name ends in a role; a fresh folder
     left paused on purpose, holding only what the pause put in and the `.venv` and settings the owner then made; or
     an established tree of that role; anything else is refused; not locked); the scope against the REQ-25 table;
     an older release, older data or older software than the target holds, or one whose order cannot be told,
     needs the owner's word.
   - **Show the plan:** source, target, both games' last draws on each side, any draw that differs, what will
     change, what will be calculated again. A look-only run ends here and writes nothing.
   - **Lock, check again, back up** an established tree before a meaningful change (a failed backup stops it with
     nothing changed).
   - **The environment (RAT-167 r2: stage 1 only; in stage 2 this step has nothing to do):** if the target's
     `.venv` is not at the list that belongs to the arriving software (the
     release's, or for a copy of software the snapshot's own), or there is no `.venv`: put in only that software's
     environment scripts (RAT-167 r1: six files), end "not finished" with exact instructions, release the lock
     (REQ-21's planned pause; it stops and is run again). A package installed but not on the list is a warning,
     never a reason to pause (RAT-167). A copy of data alone brings no list and never pauses.
   - **Replace the chosen scope only;** make each named method's status agree (an install); verify; write the
     installed record (an install, a copy of software). Settings, report settings, logs and every line's origin are
     kept. A failure after a change keeps the lock.
   - **Then:** in an established tree, the tree's own job **without fetching**, on the new code (RAT-167 r1: the
     tree's own newly installed code, on its own `.venv`); work it leaves owed
     is ordinary owed work, not a half-install. **A fresh tree gets no job:** it has no history yet; the owner's
     first ordinary run fetches both games (or catches up from his hand-copied seed) and establishes its methods.
   - Never an automatic retry, a take-over or website access by the receiver.
9. **The two commands** `Install_Release` and `Copy_From_Backup` both start this receiver; installing into a fresh
   tree, updating an established one, and each copy scope are the same contract with different checks of scope.
10. **Checklists in the manual, with no program of their own:** a restore (the backup checked by a check-only
    call of the same path-and-CRC function, unpacked into an empty folder, `.venv` rebuilt); a move; seeding a
    fresh tree's results; the first install; Scheduled Tasks off during any of these.

**The installed record** holds the release last applied (name and time, from RELEASE.json), the fingerprint of each
part (engine, updater, reporting part, launchers and environment scripts), and the fingerprint of each method the tree
is authorised to hold: those the verified plan installed, those held back at an earlier approved version, and those
left alone because the release does not name them. It never blesses what happens to be on the disk: a held or extra
method whose approval cannot be established makes the installer refuse, naming it, and nothing is deleted. A method's
fingerprint already covers its helpers, and a method the release does not name is never changed through a shared
helper. The check at a command's start computes the same fingerprints, without loading any method's code. Missing,
unreadable or differing: STOP; the remedy is the installer again, a restore, or a fresh tree.

**No new part of the code.** The little shared code goes into the existing modules. **The installer keeps the
fingerprint of its own that REQ-19 requires:** it is within the infrastructure's approval and checked byte for
byte in every release; it lies outside `src`, so changing it never causes a recalculation; being outside the tree,
it is not in the installed record. The engine changes once in
this release, and DEV recalculates once (REQ-24); a full calculation was measured at about 15 minutes on the
3900X at 10 workers. (RAT-167 r1) For QA and PROD, which start fresh, that stays so. DEV recalculated for build B1
(its proof, entry 1032) and recalculates once more, by the ordinary fingerprint rule, after B1's fix takes eight
names off the engine's list of launcher files; no calculation is meant to change, and a cold read of that
difference by both AIs stands in for a second proof, for this change only (the owner, entry 1045).

## 4. Each command, briefly

| Command | Changes | Stops or refuses when | Afterwards |
|---|---|---|---|
| Research job | lists, series, the record; starts the updater first (unless told not to) and the reports after | point 2; a game whose results cannot be read (that game only); the true stops | run it again: it continues |
| Results updater | the results file and ledger; its kept files | point 2; a conflict with a held file; a website STOP; a file it cannot reach or write | the next ordinary run; for a conflict, the owner's decision |
| Reports | reports and their inventory | point 2; no current record; invalid report settings | run it again, or the research job |
| Backup | one new ZIP | the lock is held; the backup folder cannot be written | run it again |
| Retire, reinstate | a backup; one small file | point 2; a method not installed; for a retire only, a game that needs a new boundary and whose results are there but cannot be read (an existing valid boundary kept without reading; a game with neither results file nor ledger gets its draw later; RAT-167 r1, as S5) | the research job |
| Install a release (look-only: nothing) | point 8, in two stages (RAT-167): a backup of an established tree (RAT-167 r1: before the pause too); the pause if the environment is not ready; otherwise software; statuses; the installed record; then, in an established tree, its job without fetching (a fresh tree: none) | a release that fails its own check; a release folder and a target that contain each other; an unapproved part; a target that is neither empty nor a tree; a locked tree; an older release without the owner's word | the same release again; a restore; a fresh tree |
| Copy from a backup (look-only: nothing; `--check`: nothing, with or without a named tree) | point 8, in two stages (RAT-167): a backup; the pause for software or both if the environment is not ready (a copy of data alone never pauses; RAT-167 r1); the chosen scope; the installed record if software; then the tree's job without fetching | a backup that fails its checks or the table; older data or software without the owner's word; a locked tree | the same copy again; a restore; a fresh tree |
| Make a release (DEV) | one release ZIP | infrastructure not approved as it stands; DEV's environment not at the list (an extra package only warns; RAT-167 r1) | approve; put the environment right |
| `Make_Installable`, `Who_Uses` (DEV) | as today | as today | as today |
| The environment scripts (RAT-167 r1: four BATs, two with the Python program that does their work) | `.venv`, only when the owner runs them | a wrong Python; a failed install; a missing or wrong listed package or an inconsistency (an extra package only warns) | run again |

## 5. Where this frame departs from an earlier agreed approach

The first two were design choices within the requirements, (RAT-167 r1) now confirmed by the owner (entry 1036);
the third is a requirement change (RAT-162); the fourth is his clarification of a rule (RAT-167 r1).

- **The copy command runs from the unpacked release,** by the same receiver as an install; the ZIP requirements'
  table had it as the receiving tree's own command. **(RAT-167) Never put to the owner as a decision until 12
  December 2026, when he decided it (entry 1036, the reviewer concurring).**
  Reason: a copy that replaces software cannot be run by the
  software it replaces, and one receiver is simpler than two.
- **A backup has no facts file of its own;** its facts are read from its contents and its name (REQ-18's facts
  are all still available). (RAT-167 r1) Confirmed by the owner on 12 December 2026 (entry 1036, L3); a fact that
  cannot be read stays unknown.
- **The pause for `.venv` keeps no state.** This is a requirement change (RAT-162, REQ-21), not only a design
  choice. The owner's maintenance procedure (Scheduled Tasks off, no ordinary run until the operation has finished)
  is the guard. A changed environment script also makes the installed record differ, which stops ordinary commands,
  but that is not relied on.
- **(RAT-167 r1) The BAT rule.** The rule recorded in entry 946 (every BAT with a Python program of its name beside
  it, even a placeholder) is superseded by the owner's clarification of 12 December 2026 (entries 1043, 1045):
  point 1. Two placeholders and nine pass-through Python programs go; the two environment pairs and the two start
  programs stay.

## 6. The ratified words that change (baseline v1.2, on RAT-162)

The exact text is the candidate `exchange/Claude_Requirements_Baseline_v1_2_Candidate_20261210.md`: v1.1 with every
changed place marked "(RAT-162)"; it was issued in `doc/` when the reviewer confirmed it (RAT-167 r1: history;
the baseline in force is v1.3, with v1.4 proposed). In short:

| Requirement | Becomes |
|---|---|
| REQ-05 | a repair and a first fill share the one fetch and differ in what is said; a held history that agrees is accepted; nothing is made again merely because a repair happened (REQ-08 decides; a whole method or game where simpler) |
| REQ-06 | added: a disagreement is a STOP, not proof; a confirmed official change in a PROD: a fresh tree, by the owner's choice; deleting the results file remains; nothing disposed of automatically |
| REQ-07, REQ-33 | only the newest download per game; an unaccepted or disputed one is replaced by the next; earlier accepted results files kept; the rest of REQ-33 unchanged |
| REQ-09 | no note of owed work; owed work is what the stored work and the inventory show; every command reconciles within its authority and never ends clean over unfinished work; not a promise that every fault is repairable or every interruption resumed |
| REQ-10, REQ-15 | no record of deliberate changes and no inferred cause; any start or retirement difference is a plain notice; the compare-before-invalidation, no put-back and the version and status rules unchanged |
| REQ-18 | a backup's facts read from its contents (role) and name (PC, time); unknown said, never guessed |
| REQ-20, REQ-21 | no pending state; tasks off and no ordinary runs during receiving maintenance; the planned pause the one deliberate exception to a half-install keeping the lock; a copy of software takes the same pause |
| REQ-23 | the seed a hand copy, after the install, before the first job |
| REQ-27 | the restore's check by a check-only call of the same path-and-CRC check |
| REQ-34 | "the owed-work note" removed |
| REQ-36 | the planned pause and one representative failed install or copy, not an interruption campaign; every other case kept |
| Elsewhere | section 1, the accepted risks (four added), the owner's decisions (956, 957, 959, 961), the glossary ("planned pause"), appendix B rows 3 to 6 and 57, appendix C (three rows), appendix D note 1 withdrawn |

## 7. The sections to be written (eight, each short)

Each restates the decided logic it implements, is checked against the baseline and the prior decisions, and is
not approved alone. The final cross-check and the reviewer's whole-design review follow; then the owner ratifies.

| Section | Subject | Requirements |
|---|---|---|
| S1 | The start of every command; the installed record | REQ-04, 11, 22, 28 |
| S2 | The updater | REQ-05, 06, 07, 33 |
| S3 | The research job: the comparison with the last record; the one check; the PC on each line | REQ-03, 08, 09, 10, 14, 15, 29 |
| S4 | The reports | REQ-08, 09, 12, 26 |
| S5 | Retire and reinstate | REQ-13, 14 |
| S6 | Settings, names, backups, the environment scripts and the package list | REQ-18, 21, 29, 30 |
| S7 | The release, the receiver (install and copy), and the manual's checklists | REQ-02, 16 to 21, 23 to 27 |
| S8 | Messages; the first install; what changes in which files; tests and rehearsals; the manual | REQ-24, 32, 35, 36 |

END.
