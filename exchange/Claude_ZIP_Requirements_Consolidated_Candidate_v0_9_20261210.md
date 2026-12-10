# The ZIP work: the requirements (consolidated candidate v0.9, for the owner's appraisal once agreed)

10 December 2026, 15:48. **v0.9 replaces v0.8 and differs from it only in Z09, Z12 (one reference), sections 4,
7 and 9:** the owner decided (15:48) that the 3900X's QA and PROD start afresh at the transition, as the i5's PROD
does (entry 931). Earlier owner changes since the reviewer's review (entry 928): each computed line records its PC
(entry 929); the same exact package versions on every PC (entry 930).
Written by the Claude web chat on Opus 5.5, step 2 of the eight steps. **v0.6 replaces
v0.5** (entry 927). It takes in the reviewer's independent review
(`exchange/ChatGPT_ZIP_Requirements_Consolidated_Candidate_v0_5_Review_v0_1_20261210.md`, commit `8d7c85f5`:
CONDITIONAL CONCURRENCE, corrections ZB-01 to ZB-05, recommendations ZE-01 to ZE-05), **all of which Claude
accepts** (section 7 says how each landed), and the owner's direction given during that review: **a fresh QA or PROD
is an ordinary recovery choice, even the first one** (Z11). **A requirements document only: no design, code or PC
work.** Command names are illustrative.

**How this step runs (the owner, 14:55):** he is unwell and asks the two AIs to reach "a likely final set of zip
requirements for my appraisal, without expecting much input from me", sensibly and in proportion: this is a
non-critical, recoverable home research system, so realistic likelihood and consequence decide how much protection
a risk deserves. Every ordinary matter is settled here by a stated default; section 9 lists the few defaults he is
asked to confirm or change, and nothing else.

## 0. What has changed since the ZIP work was parked (8 December)

| What | Then | Now |
|---|---|---|
| Filling a game from nothing | not possible (the updater fetched only recent months) | the updater fetches a whole history from the game's first draw (qualified in phase C), so **a fresh tree fills itself** |
| The fixed game definitions | in `game_profiles.py` | in `src/methods/_common/GAME_DEFINITIONS.json`, engine scope, read by the engine and the updater |
| The settings file | six paths: every role's tree and backup folder | unchanged so far (Z13 changes it) |
| The project's packages | open | decided (entry 836): one short list, ready-made packages only, one script everywhere; not yet built |
| The owner's views on the four questions | open | Q1: two trees of one role on one PC "can happen, but not now"; Q2: the i5's PROD fresh; Q3: the installer that comes with the release, in a folder of its own; Q4: decided |
| Self-repair | separate | **one integrated design** (entry 916); 26 agreed proposals (joint v1.1) |
| Retirement | DEV's `Retire.bat` writes into every tree | retire and reinstate commands in every tree; status travels in the release; a lost retirement is not put back locally (option A) |
| Tree identity | open | none needed (entries 923 to 926) |
| Recovering an unhealthy tree | a new tree as the last resort | **a fresh tree is an ordinary choice at any point, even the first** (the owner, during the review) |

## 1. The aim

One authoritative DEV (on the 3900X, under Git); any number of independent QA and PROD trees, on either PC or the
same PC; no tree ever reaches into another; software and data move only as ZIP files the owner carries; simple and
reliable first, the science and the safeguards kept. The 3900X keeps DEV and its PROD; the i5 gets a PROD, and a QA
if the owner wishes. The reviewer's v0.4 goals G01 to G16 stand, as amended below.

## 2. The requirements

Z01 to Z20 number this step only; the one requirements baseline (step 3) renumbers everything once. "From" gives the
earlier codes. **N** needed; **E** a small worthwhile enhancement; **P** postponed.

### A. What travels

**Z01. Two kinds of ZIP, and only two.** (N; from section 4 of v0.4, ZC-01, ZC-02, U03 to U08, ZB-02)
- **A release:** DEV's approved software, made in DEV. One kind, always complete: it serves a fresh tree and every
  update alike, so releases never need applying in order. It is a complete *offer*: each tree takes what applies to
  it, and the plan names anything held back. No incremental, infrastructure-only or retire-only releases; no separate
  "exact standard" operation (a fresh tree, or a PROD copy, already gives that).
- **A backup:** a tree's own state, as today (the whole tree less `.venv`, the lock and Python's caches). A backup
  is made even when the tree is unhealthy: it is evidence and a way back, not a certificate.

**Z02. What a release holds.** (N; from ZC-01, ZC-03, ZC-05, entry 835, ZB-01, ZB-03)
- Only approved software: the infrastructure, approved as it stands (the approving ended cleanly), including the
  installer, the launchers, the dependency script, the manual and the example settings files; and each method
  approved as it stands. **Unapproved work is left out of the release** (the simplest safe choice).
- **Every method's status, active or retired**, by name. Never DEV's draw numbers, start or retirement files,
  settings or data.
- **Its identity:** the word RELEASE, DEV's PC name, the local date and time it was made.
- **The installer in a top-level folder of its own** (the owner, entry 835).
- **Beside the ZIP, not inside it: a small file holding the ZIP's SHA-256, written by DEV when the release is made.**
  This is the "identity recorded separately" of proposal 19: it catches a wrong, damaged or half-copied ZIP. It is
  not protection against a hostile archive; the owner uses only project-made releases he trusts. No signing, no keys.

**Z03. Checking a ZIP before it is used.** (N; from TPC-02, ZC-15, proposals 18 and 19, ZB-01, ZB-02)
- **A release** is checked against its separate SHA-256 **before it is unpacked or anything in it runs**, by a program
  and not by eye (the owner's copy-and-paste can drop characters): by the tree's own launcher where one exists, and
  otherwise by a short documented check using Windows' own tools. Then its paths are checked as safe (plain relative
  paths; nothing escaping, duplicated, aliased or linked), it is unpacked into an empty folder outside every tree,
  and the installer checks the approvals against the bytes.
- **A backup** carries simple facts about itself (role, PC, optional instance word, when made, the release it held,
  each game's last draw); it is checked when used by Python's own ZIP checks, the same safe-path rule, and the
  checks of whatever uses it (role, scope, both games' histories). No checksum scheme for backups.
- **No ZIP is ever written over, and none is presented before it is complete:** it is written under a unique
  temporary name and published only when whole; a name already taken is refused, not overwritten. This also closes
  today's small race when two trees share a backup folder.
- The role is read from inside the ZIP, never from its name.

### B. Installing and updating

**Z04. One way to install: the release's own installer.** (N; from R10, ZC-04, ZC-05, entry 835)
- The owner checks and unpacks a release (Z03) and starts its installer, naming the one target tree. The same way
  makes a fresh tree and updates an existing one, today's trees included (they hold no installer). A PC needs only
  Windows, a supported Python, Chrome for the updater, and the ZIPs.
- The installer is never run from a backup; a backup is only ever read. (A tree restored from its own backup then
  runs its own installed software as normal.)
- A faulty installer is mended by a new release from DEV, never by editing a ZIP.
- The installer has a fingerprint of its own, like the updater and the reports: changing it never causes a
  recalculation.

**Z05. What an install does, and does not do.** (N; from proposals 5, 11, 13, ZC-03, ZC-12, U13, U14, ZB-03, ZB-05)
- **The owner's install is where DEV prevails** (proposal 13): within what the release offers and the tree can take,
  it puts missing approved software back, replaces altered or older approved software, adds approved methods, and
  makes each named method's status agree with the release.
- It never approves anything, never installs unapproved bytes, never removes or changes a method the release does
  not name (it names it and leaves it alone, and does not change it indirectly through a shared helper), and never
  installs an absent retired method just to retire it. Where a method cannot be taken as it stands (a shared helper
  it needs is held back, say), it is held back and named, as Install does today.
- **The tree records what it now holds**: the software it is expected to have (each part and its fingerprint) and
  the release it last applied. That record, not merely the release's name, is what ordinary runs check installed
  software against (proposal 13). If it is lost, nothing is approved by guessing: the owner's remedy is named.
- **An older release than the tree last applied is refused** unless the owner says so on the command line. The date
  in a release's name is a practical guide, not a guaranteed order (a restored DEV or a changed clock); when unsure,
  the install shows both identities and asks.
- A look-only run shows the plan and writes nothing.
- On an existing tree it takes the lock and makes the tree's own backup first. **If it stops after changing anything,
  the tree stays locked**, so no ordinary or scheduled job runs on a half-installed tree; the lock's line names the
  operation. The owner clears it as the manual already says for a left-behind lock (check that no process of the
  tree is running, then delete the lock), and runs the same release again, restores, or makes a fresh tree.
- **An install that finished but left calculations or reports owed** is not half-installed: an ordinary job, even
  without fetching, finishes the owed work (proposal 5); the run is not clean until it is done.
- Running the same release again is safe: it does only what is left, changes no boundary that is already right, and
  reconciles any local retire or reinstate done since.
- After an install, the tree's own job runs without fetching, as today; fetching is the owner's ordinary run.

**Z06. Method status: retire and reinstate.** (N; from G11, TPC-04, proposals 10, 11, 23; entries 913, 916, 925)
- Two commands in every tree, each acting only on its own tree, under its lock, with a backup before a real change:
  retire a method (from that tree's own next draw, both games); reinstate a method. Repeating an unchanged state is
  harmless.
- A release carries each named method's status; an install makes the tree agree with it, naming each change. Each
  tree applies its own boundaries.
- Reinstating (of the same version) is as if the method had never been retired: its missed draws are filled and
  labelled as made after their results.
- A lost retirement or start draw is not put back locally (option A): a warning quotes the draw the last record held
  and names the remedies. A garbled retirement file still skips the method, with a warning, and the run is not clean.
- Today's `Retire.bat` (DEV writing into every tree) is replaced.

### C. Making, filling, copying, moving and restoring trees

**Z07. Which ZIP may go where, and what each carries.** (N; v0.4 section 3, ZB-04)

| Source | Into DEV | Into a QA | Into a PROD |
|---|---|---|---|
| A release | not used (DEV's software is Git's) | software | software |
| A PROD's backup | data | data, software, or both | both (a replacement, U10) |
| A QA's backup | data | its own restore only | never |
| Its own backup | restore | restore | restore |
| Accepted results only (the two results files and ledgers) from a PROD's backup | - | into a fresh tree, if the owner chooses | into a fresh tree, if the owner chooses |

- **Data** means the accepted results and the calculations, as today. It never brings the source's software, start
  or retirement files, settings, report preferences, logs or `.venv`; the receiving tree keeps its own and works out
  what to make again.
- **Software or both** from a PROD brings the PROD's software with its start and retirement files, as today
  (`Copy_From_PROD.bat`); it is a trusted snapshot, not an approval: DEV's next release still has the last word.
- **The receiving tree's settings and report preferences are never overwritten**; reports are made again as needed.
- **Before replacing anything** the copy shows both games' last draws on each side and what will be calculated
  again; an older last draw in either game needs the owner's word. A copy replaces its scope; it never merges
  forecasts; every line keeps its original origin.
- Never DEV or QA data into a PROD. No source is ever required for a PROD: a PROD can always start fresh (Z08).

**Z08. A fresh tree.** (N; from U02, ZC-05, ZC-06, proposal 20; entries 835, 836)
- Made by the release's installer into an empty folder whose name ends in its role. Nothing runnable is left until
  its software, settings and `.venv` are complete. The owner writes its settings from the example; the project's
  script builds its `.venv`; its first job fetches each game's whole history from the official source and
  calculates everything. **This is the default for the i5's PROD.**
- Each method's start draw is today's rule unchanged: the last draw the tree holds when the method is first settled,
  so a fresh tree's methods count from the draw after its first history.
- **If the owner chooses** (for example, if the official source no longer serves a whole history), the two results
  files and their ledgers may instead be taken from a PROD's backup (Z07's last row), validated first. A STOP from
  the official source stays a STOP: there is no automatic fallback or retry.
- A fresh tree never receives DEV's or a QA's calculations. Its history and its OV-1 series start truthfully as new.

**Z09. The 3900X's existing QA and PROD at the transition: fresh, like the i5.** (N; from section 8 of v0.4,
ZC-07, ZC-08; the owner, 15:48, entry 931)
- **QA first, then PROD,** each the same way: a last backup is made as usual; the old tree is renamed so that its
  launchers refuse and its Scheduled Tasks are switched off; nothing is deleted. A fresh tree is then made by the
  release's installer exactly as Z08 says, and its first job fills both games from the official source and
  calculates everything. **One procedure for every new tree, on either PC.**
- So nothing is carried from the old trees: no reading of today's backups, no conversion of any kind (ZC-07 is
  dropped). The old trees and their backups stay, untouched, as the record of what went before and as a fallback.
- **What starts again, plainly:** each fresh tree's methods count from the draw after its first history, so its
  second OV-1 series starts anew; its forecasts for past draws read as made after their results. (The latter would
  have happened anyway: the integrated work changes engine files, and any engine change recalculates every forecast
  on file.) Retirements come from the release's statuses, each from the fresh tree's next draw. The owner's
  interest is prospective findings, which start cleanly from here.
- **Cost:** one whole-history fetch per game per fresh tree (as qualified in phase C), and one full calculation (once
  measured on the 3900X: 872 s at 10 workers). If he prefers fewer fetches, Z08's option to take the results files
  from a PROD's backup applies.
- DEV stays as it is, under Git.

**Z10. Moving a tree.** (N; from U12, G07, G09, ZC-16)
- By hand, as the owner prefers: switch off its Scheduled Tasks, make sure no job runs, move the folder, delete and
  rebuild `.venv` with the project's script, adjust the settings file and the tasks, run. Nothing is made again merely
  because the tree moved (proposals 6, 24).

**Z11. Recovering an unhealthy tree: the owner's choice.** (N; from U11, U14, ZC-16, proposal 14; the owner's
direction during the review)
- **The owner chooses whatever is simplest and safest, at any point; there is no required order:** let self-repair
  work (it runs anyway); run the same release again; restore the tree's own backup; or **make a fresh tree (Z08),
  which is an ordinary choice, even the first one.** Nothing replaces, abandons or deletes a tree automatically.
- **Restoring by hand:** rename the tree aside; check the backup (Z03) and unpack it into a folder of the right name;
  rebuild `.venv`; review the settings (another PC: adjust them); run a job without fetching; then the ordinary run.
  The backup is recognised by its role from inside it, never by a path. A helper is postponed (P).
- A fresh tree's consequences are stated plainly: its history, its start draws and its OV-1 series begin anew; the
  old tree and its backups are kept aside where practical.
- DEV's recovery stays the owner's: his full backup or DEV's own backup, then Git (U01).

### D. Names, settings, environment

**Z12. Names, not identities.** (N; from G10, TPC-05, ZC-10, ZE-01; entries 923 to 926)
- **No persistent tree identity.** A tree is what its folder and settings say.
- **ZIP names** carry the kind, the role, the PC's name (taken from Windows), an optional short instance word, and
  the local date and time: for example `PROD_i5_20261215_203000_after_job.zip`. The instance word is optional and is
  only for two trees of one role sharing a PC or a backup folder ("can happen, but not now"); nothing relies on it
  for safety. Each tree keeps its own backup folder (recommended).
- The PC's name also goes into each ZIP's facts (Z03) and the job log. **Each computed line also records the PC it
  was computed on** (the owner, 15:43: "one of the reasons for the zip thing in the first place was to take into
  account 2 PCs ... so lets incorporate all that type of stuff from the start"). It rides the fresh start of Z08
  and Z09. Old lines read "PC not recorded"; copied lines keep the PC they were computed on; everything that reads
  computed lines keeps reading old ones (the design shows how).
- A release's identity (Z02) is a different thing and is needed.

**Z13. The settings file.** (N, with one E; from G08, TPC-07, ZC-11, ZE-02)
- It holds the tree's role, its backup folder, an optional transfer folder, workers and spread, and the optional
  instance word. **It no longer names any tree's folder**: the root is where the launcher is, and the role must match
  the folder name's ending (the existing guard, kept). No other tree's place appears anywhere. The backup and transfer
  folders must lie outside the tree; the owner keeps them outside other trees too, which no program can know.
- It is never overwritten by an install or a copy; a restore brings the tree's own back, which the owner reviews.
- **E: it records the PC it was written for, and a job on another PC warns** (check workers, the backup folder and
  `.venv`). A warning, never a refusal; nothing is rewritten automatically.

**Z14. The fixed game definitions.** (N; from G15, ZC-13)
- They stay in `GAME_DEFINITIONS.json`, in the engine's scope, travelling with every release. A change to them is a
  scientific change. Nothing to build.

**Z15. The Python environment.** (N; from ZC-14, entry 836)
- One project script installs every tree's packages, on every PC; its list is what the project and its tests use;
  ready-made packages only, everywhere (the exception by PC name goes); it says plainly when it could not finish.
- **The same exact versions on every PC** (the owner, 15:46: two-PC matters "in from the start"). The list names an
  exact version of each package and the Python version it was made for; it travels in every release, so QA, every
  PROD and both PCs install the same versions. Running the script installs exactly those versions, or brings a tree
  back to them.
- **Upgrading is deliberate:** DEV updates the list, tests, and it reaches the other trees with the next release
  (with no recalculation unless the engine changes). This replaces the script's present "upgrade to the latest"
  behaviour (entry 836's "install and update") by "install or bring to the listed versions".
- A job warns if its Python or any listed package differs from the list; the job log records them, as now. The
  owner provides a supported Python (the version the list names) and Chrome.

### E. Keeping files, and running unattended

**Z16. What is kept.** (N; from proposal 16, entry 924, ZE-03)
- Backup ZIPs are the owner's: nothing deletes one. Unpacked releases are the owner's to delete.
- The updater keeps **a small number of its earlier accepted results files per game** (the number is the design's):
  they tell a repair from a first fill and are what the "which draws changed" warning compares against.
- Downloads are not evidence of acceptance: **once an update of that game has been accepted, older downloads are
  removed**; a download behind an unresolved STOP stays until it is resolved, and repeated STOPs do not pile up
  copies.
- Only the system's own known files are ever tidied; no new archive of damaged files; no housekeeping duty for the
  owner.

**Z17. Running unattended.** (N; from section 9 of v0.4, TPC-06, ZE-04)
- The owner may set Scheduled Tasks for chosen trees, and switches them off for moves and maintenance; neither AI nor
  the runner sets or runs them.
- **No persistent STOP marker and no daemon.** The lock (a half-installed tree stays locked), the updater's STOP and
  the job's unclean ending, the owed-work note and truthful exit codes are enough for this system. A blocked or
  challenged website is for the owner to look at; the schedule is not a retry loop. Reopened only if a real need
  appears.

**Z18. Telling the owner.** (N; from proposals 15, 22)
- Every install, copy and restore shows, before acting: source, release, target, both games' last draws, what will
  change and what will be calculated again; and at its end what was done and what is owed. Never a clean finish over
  something unfinished. Plain words.

### F. Proving it

**Z19. Tests, rehearsal and acceptance.** (N; from section 8 of v0.4, TPC-08, proposal 26, ZE-05)
- Small tests on invented data, both games, within the existing suites; rehearsals in the scratch folder of: a wrong
  or damaged release refused; an unsafe archive refused; a fresh tree; an update, a repeat, an older release refused;
  a method held back; status by release and by the local commands; an interrupted install and its recovery,
  including a fresh tree; a copy's scope and an older-data refusal; the transition with the final release before the
  first job; a move and a restore; two trees of one role with no clash of names; option A; a results file fetched
  again. Windows behaviour of an installer replacing launchers, and of a job using the newly installed code.
- The owner's own live exercises on OZLOTTO only, and the i5's ordinary acceptance (its fresh PROD's first job is
  itself the test); no cross-PC comparison campaign.

**Z20. Postponed.** (P)
- A separate scientific fingerprint (ZC-09). A restore or move helper. A newer installer
  installing an older release. A persistent STOP marker. No special case for every
  PROD and every PROD backup lost at once: a fresh PROD fills itself from the official source.

## 3. Today's commands, and what becomes of them

| Today | Becomes |
|---|---|
| `Make_Installable.bat` (DEV) | stays: approval of software |
| (none) | a DEV command that makes a release ZIP and its separate SHA-256 file (Z02) |
| `Install.bat` (DEV, reaching into QA or PROD) | the release's installer, run by the owner for one target (Z04, Z05) |
| `Create_Tree.bat` (DEV) | the release's installer into an empty folder (Z08) |
| `Copy_From_PROD.bat` (DEV, reaching across trees) | the receiving tree's own copy from a PROD backup ZIP (Z07) |
| `Retire.bat` (DEV, writing into every tree) | retire and reinstate in every tree; status in the release (Z06) |
| `Restore.bat` | by hand, from the tree's own backup (Z11) |
| `Backup.bat`, `Run_Research.bat`, `Run_Reports.bat`, `Run_Results_Updater.bat` | stay, in every tree |
| `Who_Uses.bat` (DEV) | stays |

## 4. Where the ZIP work and self-repair meet (for the one design)

1. A half-installed tree stays locked; a finished install with owed work is finished by an ordinary job (Z05;
   proposal 5).
2. Deliberate changes are not damage: an install, a copy, a restore, a move, a retire or reinstate (proposals 6, 24).
3. The record of what a tree holds is what ordinary runs check software against (Z05; proposal 13).
4. Method status: the release, the local commands, option A (Z06; proposals 10, 11, 23).
5. The updater's earlier results files: repair, the comparison warning, bounded keeping (Z16; proposals 2, 8, 16).
6. Every tree starts fresh under the one integrated release, so engine changes cost no extra recalculation (Z08, Z09).
7. A fresh tree fills itself and is an ordinary recovery choice; a copied or restored tree keeps what is valid (Z08,
   Z11; proposals 14, 20).

## 5. The owner's tasks, walked once

| Task | What he does | What happens |
|---|---|---|
| Make a release | approves in DEV as now, runs the release command | a complete release ZIP and its SHA-256 file |
| Update QA, then PROD | copies both files if needed; runs the check-and-install for QA; looks at QA; the same for PROD | each check passes first; each tree backs up, installs what applies, reconciles status, records what it holds; its job runs without fetching |
| The i5's first PROD | installs Python and Chrome, copies the two files, runs the check, installs into a new folder, writes the settings, runs the dependency script, runs a job | the job fetches both histories and calculates everything |
| Retire a method now | runs the retire command in each tree that matters, and in DEV (then commits) | each tree retires it from its own next draw; the next release agrees |
| A tree is unhealthy | chooses: let it run, reinstall, restore, or make a fresh one | whichever he chooses; nothing is replaced automatically |
| A tree is moved | switches off its tasks, moves it, rebuilds `.venv`, adjusts settings and tasks | nothing is calculated again |

## 6. Invariants (unchanged)

v0.4 section 10 stands in full: N-1 isolation; games never pooled; TOP and WORST from one ranking; the draw number as
the only time axis; OV-1 exploratory; no change to method calculations for ZIPs; a job ends only its own workers;
locks and honest endings; the text-file rules; workers and spread; the runner's limits; no updater run or results
search by either AI.

## 7. How the review landed (traceability)

| Review point | Where |
|---|---|
| ZB-01 a release's SHA-256 kept separately, checked before unpacking, by a program | Z02, Z03, Z04, sections 3 and 5 |
| ZB-02 no checksum scheme for backups; simple facts; safe paths; unique temporary name and no overwrite | Z01, Z03 |
| ZB-03 a release is a complete offer; unapproved work left out; status by name; the tree records what it actually holds | Z01, Z02, Z05 |
| ZB-04 explicit scope of each copy; fresh tree's optional PROD seed; each 3900X tree from its own backup, final release first (the transition part superseded by the owner, 15:48: fresh trees) | Z07, Z08, Z09, Z11 |
| ZB-05 a half-installed tree stays locked; a finished install with owed work is not; no deadlock (the manual's lock procedure) | Z05, Z08 |
| ZE-01 no per-line PC field: **overruled by the owner (15:43)**: each computed line records its PC, from the start; also in ZIP facts and the job log | Z12 |
| ZE-02 the settings PC warning, never a refusal | Z13 |
| ZE-03 a few earlier results files; older downloads removed after an accepted update; none piled up | Z16 |
| ZE-04 no STOP latch; the schedule is not a retry loop | Z17 |
| ZE-05 the rehearsal list | Z19 |
| The owner (15:46): two-PC matters in from the start; the same exact package versions on every PC | Z15 |
| The owner: a fresh tree as an ordinary recovery choice, even the first | Z11 (and, in step 3, proposal 14 and risk row 55) |
| The review's section references corrected | this document |

## 8. Process

Both AIs concur on this version (or the reviewer's focused amendments), then **both refresh their handovers** (a
checkpoint), then the owner appraises section 9. Step 3 (one requirements baseline) then needs **Fable (High)**:
Claude will ask before it starts.

## 9. For the owner's appraisal (once both AIs concur; nothing is asked now)

Please confirm or change these defaults:

1. **The i5's PROD starts fresh** and fills itself from the official source (Z08).
2. **The 3900X's QA, then PROD, start fresh** as you asked: old trees renamed aside and kept; new ones fill
   themselves from the official source; the second OV-1 series starts anew (Z09).
3. **Names, not identities:** ZIPs named by role, PC and time, with an optional instance word; each computed line
   records the PC it was computed on, and every PC installs the same exact package versions, as you asked (Z12,
   Z15).
4. **A fresh QA or PROD is an ordinary recovery choice**, as you directed (Z11).
5. **Tidying:** older downloads removed automatically after an accepted update; a few earlier results files kept;
   backups never touched (Z16).

END.
