# The one integrated design: the simple frame (skeleton v0.4, for the reviewer's check)

10 December 2026, 21:33. Written by the Claude web chat on Fable 5.2 (High), on the owner's word (RAT-162,
decision log entry 961). **It replaces skeleton v0.3, which the owner stopped for over-engineering; sections S1
and S2 as written are withdrawn and will be rewritten to this frame.** Nothing is built, and nothing is authorised
on any PC.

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
(RAT-162; section 6 has the old and new words). Everything else is as ratified.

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
  by the owner; no automatic retry; each tree its own folder, settings and `.venv`.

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
- **REQ-12.** A missing report that was asked for is made again. If the record of what was asked for is lost: all
  ranking reports, the latest workbook if enabled, and any known requested historical workbooks. A fresh tree is
  not given every historical report. A lost "written at" time is shown as unknown. Missing optional settings mean
  the defaults; invalid settings stop the reports.

**Methods**
- **REQ-13.** Retire and reinstate are commands in every tree, each acting on its own tree, under its lock, with a
  backup before a real change. A retirement starts at that tree's next draw for each game (a game with no results
  settles when it has them; never guessed). Repeating an unchanged state is harmless; a method not installed is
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
  RELEASE, DEV's PC and the local time; the installer in a top-level folder of its own; the ZIP's SHA-256 in a
  small file beside it. A backup is a tree's own state, made even when the tree is unhealthy.
- **REQ-18.** A release is checked against its SHA-256 before it is unpacked or anything in it runs, by the start
  program DEV makes beside it (RAT-161); its paths are checked as safe; it is unpacked outside every tree. A
  backup's role, PC, release and last draws are read from inside it and from its name, never guessed. No ZIP is
  ever written over.
- **REQ-19, REQ-20.** One way to install: the release's own installer, never run from a backup; a faulty one is
  mended by a new release. An install is where DEV prevails: it shows its plan (a look-only run stops there);
  takes the lock; backs up an existing tree; puts back missing approved software, replaces altered or older,
  adds approved methods, makes each named method's status agree; never approves, never removes or changes a
  method the release does not name, never installs an absent retired method; holds back and names what it cannot
  take as it stands. It records what the tree now holds. An older release is refused unless the owner says so. If
  it stops after changing anything the lock stays. The same release again is safe. Then the tree's own job runs
  without fetching.
- **REQ-21.** One exact list of Python and package versions travels in every release; one script installs exactly
  those, ready-made packages only. An install that finds a difference puts in the four environment scripts,
  stops, and the owner rebuilds `.venv` and runs the installer again (entry 934). **[Changed 10 Dec]** No pending
  state is kept; the manual says to switch the tree's Scheduled Tasks off during an install or copy. Outside an
  install a job warns of a difference.
- **REQ-22.** Ordinary runs notice installed software that is missing or altered, against the record of what the
  tree holds, before trusting or discarding work, and name the remedy. They never install. DEV is different.

**Trees**
- **REQ-23, REQ-24.** A fresh tree is made by the installer into an empty folder whose name ends in its role;
  nothing runnable until software, settings and `.venv` are complete; its first job fetches each game's whole
  history and calculates everything; its methods count from the draw after that history; it receives no retired
  methods and never another tree's calculations. At the first install the 3900X's QA, then its PROD, and the
  i5's PROD start fresh; DEV takes the software from Git. **[Changed 10 Dec]** Seeding a fresh tree's results
  from a PROD's backup is a hand copy described in the manual.
- **REQ-25.** A PROD's backup: data into DEV; data, software or both into a QA; both into a PROD (a replacement).
  A QA's backup: data into DEV. Never DEV's or a QA's data into a PROD. Data never brings software, start or
  retirement files, settings, logs or `.venv`. Software or both brings the software with its start and retirement
  files and its package list: a trusted snapshot, not an approval. The receiving tree's settings, report settings
  and logs are never overwritten. The source is checked before anything is replaced; both games' last draws are
  shown on each side; older data or software needs the owner's word. A copy replaces its scope and never merges.
- **REQ-26, REQ-27.** A move is by hand, and nothing is made again because of it. Recovering an unhealthy tree is
  the owner's choice, in no required order: let it repair itself; run the same release again; restore its own
  backup by the manual's checklist; or make a fresh tree, an ordinary choice, even the first.
- **REQ-28.** The true stops stay, each in its own scope. Nothing of the owner's is ever deleted automatically.
- **REQ-29, REQ-30, REQ-31.** No tree identity. ZIP names carry kind, role, the PC's name, an optional instance
  word, the local time. Each computed line records the PC it was computed on; old lines read "PC not recorded".
  The settings file holds the tree's role, backup folder, optional transfer folder, workers, spread, optional
  instance word and the PC it was written for (another PC: a warning); it names no tree's folder and is never
  overwritten. The game definitions travel with every release.

**Telling the owner, and proving it**
- **REQ-32 to REQ-35.** Ordinary work is plain information; an abnormal repair gets a short numbered warning
  naming the game, the method or file, what was found, what was done, what is left and the exact remedy, repeated
  at the end. Every install and copy shows its plan before acting and its result after. A run never ends clean
  over something unsettled. The updater's END line has a time. Evidence the tree holds is looked at before a file
  is replaced; no pile of damaged files; nothing lost is ever invented. No STOP marker, no daemon. Plain words.
- **REQ-36, REQ-37.** **[Changed 10 Dec]** Tests cover what the design ordinarily does, on invented data, both
  games; rehearsals in the scratch folder; the owner's live exercises on OZLOTTO only; each new tree accepted by
  its own first job. Not required and postponed: as ratified, with a restore helper, a seeding program and any
  recovery from an interruption beyond "run it again".

## 3. What is built: the design in ten points

Most of the system stays as it runs today. **One new file per tree:** `records\INSTALLED.json` (QA and PROD).

1. **Every BAT is thin and has a Python program beside it** (the owner's rule). A launcher BAT finds the tree's
   Python, starts its program and passes the exit code on.
2. **Every ordinary command starts the same way:** the settings; the tree's own Python; the lock; in a QA or a
   PROD, the installed software against the installed record (a STOP if they differ, naming the installer); a
   warning if Python or a package differs from the list; the game definitions. A backup needs only the first
   three, so that it works on a tree in trouble.
3. **The updater.** The results file and ledger accepted as today: the ordinary update, unchanged. Nothing, and
   no trace of the game: the first fill, unchanged. Any other state is a repair: fetch the whole history; if a
   valid results file is held, compare every held draw and STOP on a difference; otherwise accept the history and
   warn, naming any draw that differs from the newest earlier accepted file. The ledger is continued, or started
   again, with a line marked as a repair; no earlier line is invented. Then it tidies its own files (REQ-07).
4. **The research job.** First, for each game, it reads its last record and compares: a list that differs means
   that method is recalculated, and the job says so; a start or retirement that differs is a plain notice. Then
   **the one check that deals with every hole:** every stored forecast records the draws it was made from, and
   every score can be worked out again from its forecast and the result held; whatever the results no longer
   support, or is missing where it should be, is made again; a method whose stored work cannot be trusted or
   followed is made again whole. Then the summary series, the new record, the reports. Each new line records
   the PC.
5. **The reports** go stale by their own rule (what they were made from has changed; the folder path alone no
   longer counts); a missing report that was asked for is made again; a lost record of what was asked for means
   all ranking reports (REQ-12). They refuse without a current record and say which command is needed.
6. **Retire and reinstate:** the lock; a backup; the retirement file written with each game's next draw, or
   removed. The next job reconciles, and prints its notice.
7. **A release** is one folder made in DEV: the ZIP, its SHA-256, and `Install_Release` and `Copy_From_Backup`,
   each a thin BAT with its Python program. That start program checks the checksum and the ZIP's paths, unpacks
   it outside every tree, and runs **the receiver** with the PC's own Python.
8. **The receiver installing:** check; plan and show; lock; backup; replace what the plan says; make statuses
   agree; verify; write the installed record; start the tree's own job without fetching. If Python or the
   packages differ: put in the four environment scripts, stop, release the lock; the owner rebuilds `.venv` and
   runs it again. If it fails after changing something: the lock stays.
9. **The receiver copying from a backup,** by the ratified table (REQ-25): the backup is checked first (unpacked
   to the same outside folder; its software, if software is to be copied, checked against the installed record
   it carries); both sides' last draws shown; lock; backup; the chosen scope replaced whole; the installed record
   comes across with software; then the tree's own job.
10. **Checklists in the manual, with no program of their own:** a restore (the backup checked by a check-only
    call of the same path-and-CRC function, unpacked into an empty folder, `.venv` rebuilt); a move; seeding a
    fresh tree's results; the first install; Scheduled Tasks off during any of these.

**The installed record** holds the release last applied (name and checksum), the fingerprint of each part
(engine, updater, reporting part, launchers and environment scripts), and the fingerprint of each method folder
the verified plan left in the tree. A method's fingerprint already covers its helpers. The check at a command's
start computes the same fingerprints, without loading any method's code. Missing, unreadable or differing: STOP;
the remedy is the installer again, a restore, or a fresh tree.

**No new part of the code and no new fingerprint.** The little shared code goes into the existing modules. The
installer lies outside `src`, so changing it never causes a recalculation (REQ-19). The engine changes once in
this release, and DEV recalculates once (REQ-24); a full calculation was measured at about 15 minutes on the
3900X at 10 workers.

## 4. Each command, briefly

| Command | Changes | Stops or refuses when | Afterwards |
|---|---|---|---|
| Research job | lists, series, the record; starts the updater first (unless told not to) and the reports after | point 2; a game whose results cannot be read (that game only); the true stops | run it again: it continues |
| Results updater | the results file and ledger; its kept files | point 2; a conflict with a held file; a website STOP; a file it cannot reach or write | the next ordinary run; for a conflict, the owner's decision |
| Reports | reports and their inventory | point 2; no current record; invalid report settings | run it again, or the research job |
| Backup | one new ZIP | the lock is held; the backup folder cannot be written | run it again |
| Retire, reinstate | a backup; one small file | point 2; a method not installed; results that cannot be read | the research job |
| Install a release (look-only: nothing) | a backup; software; statuses; the installed record; then the tree's job | a wrong checksum or unsafe paths; an unapproved part; a target that is neither empty nor a tree; a locked tree; an older release without the owner's word | the same release again; a restore; a fresh tree |
| Copy from a backup (look-only: nothing) | a backup; the chosen scope; the installed record if software; then the tree's job | a backup that fails its checks or the table; older data or software without the owner's word; a locked tree | the same copy again; a restore; a fresh tree |
| Make a release (DEV) | one release folder | infrastructure not approved as it stands; DEV's environment differing from the list | approve; put the environment right |
| `Make_Installable`, `Who_Uses` (DEV) | as today | as today | as today |
| The four environment scripts | `.venv` | a wrong Python; a failed install of packages | run again |

## 5. Where this frame departs from an earlier agreed approach without changing a requirement

- **The copy command runs from a release folder,** by the same receiver as an install; the ZIP requirements'
  table had it as the receiving tree's own command. Reason: a copy that replaces software cannot be run by the
  software it replaces, and one receiver is simpler than two.
- **A backup has no facts file of its own;** its facts are read from its contents and its name (REQ-18's facts
  are all still available).
- **The pause for `.venv` keeps no state.** If the four scripts changed, the installed record no longer matches
  and ordinary commands stop until the installer finishes; if they did not change, nothing in the tree changed.

## 6. The ratified words that change (baseline v1.2, on RAT-162)

| Requirement | Was | Becomes |
|---|---|---|
| REQ-05 | a repair remakes all that game's calculations, ranking reports and workbooks; the work owed is noted first | nothing is made again merely because a repair happened; the ordinary check of REQ-08 applies, as at any run |
| REQ-06 | (no stated remedy by role) | added: if the official results really have changed, the owner's remedy for a PROD is a fresh tree; deleting the results file remains available |
| REQ-07 | older downloads go at acceptance; a download behind an unresolved STOP stays | only the newest download of each game is kept |
| REQ-09 | a note of what is owed is kept until the work is finished, through a power cut, a closed window or a STOP | owed work is what the stored work and the inventory show; any run finishes what it finds; after an interruption, run it again; failing that, restore or start afresh |
| REQ-10, REQ-15 | deliberate changes are told from losses; after a copy an inference is withheld; a warning for a loss | a start or retirement that differs from the last record is a plain notice with the remedy; nothing is put back; no record of deliberate changes |
| REQ-18 | a backup carries simple facts about itself | a backup's facts are read from its contents and its name |
| REQ-21 | the install notes that it is pending; no ordinary run starts meanwhile | no pending state; the manual says tasks off during an install or copy |
| REQ-23 | the results files may be taken from a PROD's backup, checked first | the same, as a hand copy described in the manual |
| REQ-27 | a backup is checked (REQ-18) before a restore by hand | the same, by a check-only call of the one path-and-CRC function |
| REQ-34 | "the owed-work note" among what suffices unattended | removed from that list |
| REQ-36 | rehearsals of an interrupted install and copy, the pause and its resumption, and their recovery | tests and rehearsals of what the design ordinarily does; one failed install; one paused install |
| Accepted risks | - | added: an interrupted install or copy may need a restore or a fresh tree; an earlier failed download is not kept; a notice follows a change the owner made himself |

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
