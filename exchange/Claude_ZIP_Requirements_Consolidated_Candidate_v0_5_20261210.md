# The ZIP work: the requirements, brought up to date (Claude's consolidated candidate v0.5)

10 December 2026, 14:57. Written by the Claude web chat on Opus 5.5, for step 2 of the eight steps (the joint
document v1.1), on the owner's GO of 14:55 (entry 927). **A requirements document only: no design, code or PC work.**

**How this step runs (the owner, 14:55):** he is unwell and asks the two AIs to take turns to consensus on "a likely
final set of ZIP requirements for my appraisal, without expecting much input from me", keeping to reliability and
simplicity. So this candidate: (1) keeps the parked work, not restarting it; (2) brings it up to date with what has
been built since 8 December and with the decisions of 10 December; (3) **settles every ordinary matter with a stated
default**, leaving the owner a short list to confirm or change at his appraisal (section 9), and no question that
blocks the work. The reviewer amends it; turns continue until both concur; then it goes to the owner.

**Read in full before writing:** the reviewer's v0.4
(`exchange/ChatGPT_Two_PC_ZIP_Requirements_And_Proposal_v0_4_20261207.md`), the joint discussion
(`exchange/ZIP_Requirements_Joint_Discussion_v0_1_20261207.md`, Claude's turn 1 with ZC-01 to ZC-16, and the updater
turns), decision log entries 824, 825, 835 and 836, the joint document v1.1 and the register v0.7. Checked again in
the code (DEV at main `da53b878`): the settings reader, the root files an install carries, the game definitions, the
dependency script, the updater's first fill.

## 0. What has changed since the work was parked (8 December)

| What | Then | Now | Effect here |
|---|---|---|---|
| Filling a game from nothing | The updater could not build a history (ZC-06's fact F4) | It fetches a whole history from the game's first draw; qualified in phase C (PB 1144 to 1594, OZ 1474 to 1712) | A fresh tree fills itself from the official source; no PROD data is needed to start one |
| The fixed game definitions (G15) | In `game_profiles.py` | One file, `src/methods/_common/GAME_DEFINITIONS.json`, read by the engine and the updater | Still engine scope; travels with every release; nothing more to build (ZC-13 holds) |
| The settings file | Six paths: every role's tree and backup folder | Unchanged: still six paths, and a tree must lie at the folder its settings name | Still to change, as v0.4 says (Z13) |
| The project's packages (Q4) | Open | **Decided** (entry 836): one short project list, ready-made packages only, the one project script for every install and upgrade | Not yet built (Z15) |
| How the i5's PROD begins (Q2) | Open | The owner's view (entries 835, 836): fresh, no data, to see what a full build takes on the i5 and because fresh installs reveal issues earliest | Default in Z08 |
| Two trees of one role on one PC (Q1) | Open | The owner (835): "can happen, but not now" | Default in Z12 |
| Which code receives a release (Q3, R10) | Open | The owner (835): the installer that comes with the release, in a top-level folder of its own | Default in Z05 |
| Self-repair | Separate | **One integrated design** (entry 916); 26 agreed proposals (joint v1.1) | Section 7 lists where the two meet |
| Retirement | DEV's `Retire.bat` writes into every tree | Retire and reinstate commands in every tree; a release carries every method's status; DEV has the last word at an install; a lost retirement is not put back locally (entries 913, 916, 925) | Z06 |
| Tree identity | Open (G10) | No persistent identity is needed for repair (entries 923, 925, 926); "ID changing is normal" (the owner) | Z12: names, not identities |

## 1. The aim (unchanged)

One authoritative DEV (on the 3900X); any number of independent QA and PROD trees, on either PC or the same PC; each
tree reaches no other tree; software and data move only as ZIP files the owner carries; simple and reliable first,
science and safety kept. v0.4's G01 to G16 stand, with the changes below. The 3900X keeps DEV and its PROD; the i5
gets a PROD, and a QA if the owner wishes.

## 2. The requirements

Each is numbered Z01 to Z20 for this step only; the requirements baseline (step 3) renumbers everything once. "From"
gives the earlier codes. **N** = needed; **E** = a worthwhile enhancement (small); **P** = postponed.

### A. What travels

**Z01. Two kinds of ZIP, and only two.** (N; from section 4, ZC-01, ZC-02, U03 to U08)
- **A release:** all of DEV's approved software, made in DEV. One kind only, always complete: it serves a fresh tree
  and every update alike, so releases never need applying in order and any tree at any earlier state can take the
  latest. The receiving tree works out what differs (add, replace, retire, reinstate, pass over, leave alone), as
  Install does today. No incremental releases; no separate "infrastructure-only" or "retire-only" release; U08
  (an exact standard as a separate operation) is dropped: a fresh tree or a PROD copy already gives it.
- **A backup:** a tree's own state (software, accepted results, calculations, records, reports, local settings as
  evidence), as today: the whole tree less `.venv`, the lock and Python's caches.

**Z02. What a release holds.** (N; from ZC-01, ZC-03, ZC-05, section 4, owner entry 835)
- The approved software as it stands, with its approval marks: a part is installed only if its approval matches its
  bytes; unapproved work travels but is passed over, with a line saying so (as Install does today).
- **Every method's status, active or retired** (Z06).
- **Its own identity:** a name made of the word RELEASE, DEV's PC name and the local date and time it was made, and
  one fingerprint of its contents.
- **The installer, in a top-level folder of its own** (the owner, entry 835).
- The example settings files (`ENVIRONMENT.example.ini`, `REPORT_SETTINGS.example.ini`), so that a PC with no DEV
  can write a tree's settings (ZC-05's gap: today the first is not carried).
- No accepted results, calculations, local settings, `.venv` or logs.
- **A release is made only when DEV's infrastructure is approved as it stands and the approving ended cleanly**
  (ZC-01's tightening): otherwise a PC with no DEV could receive new methods with an older engine, a mix DEV never
  ran. The owner already approves the infrastructure before every install, so this costs him nothing new.

**Z03. Checking a ZIP before anything uses it.** (N; from TPC-02, ZC-15, proposal 19)
- Every release and every new backup carries a small manifest: what it is, its role, PC, instance word if any (Z12),
  when made, the release it holds, each game's last draw, and its exact member list with each member's checksum.
- A reader refuses a ZIP that is unreadable, fails Python's own checks, has a member not in the list, lacks one in
  the list, or has a member whose checksum differs; every member must be a plain relative path. This one rule covers
  the odd-name hazards without a catalogue of them.
- The role is read from the manifest inside, never from the file's name.
- The owner chooses project-made ZIPs he trusts: no signing, no keys, no package database.

### B. Installing and updating

**Z04. One way to install: the release's own installer.** (N; from R10, ZC-04, ZC-05, owner entry 835)
- The owner unpacks a release in a transfer folder outside every tree and starts its installer, naming the one
  target tree. The same way makes a fresh tree and updates an existing one; a PC needs only Python, the project's
  dependency script (inside the release) and the ZIPs.
- Before running anything from the release, a small fixed check by code already trusted (the tree's own launcher
  for an update; Python's standard ZIP reader for a first tree) confirms Z03. Code is run only from a release,
  never from a backup.
- If a release's installer proves faulty, the remedy is a new release from DEV, never an edited ZIP (an edited ZIP
  fails its own check, rightly).
- The installer is a part with a fingerprint of its own, like the updater and the reports: changing it never makes
  any calculation again.

**Z05. What an install does, and does not do.** (N; from proposals 11, 13, 5, ZC-03, ZC-12, U13, U14)
- **Your authorised install is where DEV prevails** (proposal 13): within the release, it puts missing approved
  software back, replaces altered or outdated approved software, adds approved new methods, and makes each method's
  status agree with the release (Z06).
- It never approves anything, never installs unapproved bytes, never removes a method the release does not name
  (it names it and leaves it alone), and never installs an absent retired method just to mark it retired.
- **An older release than the tree holds is refused** unless the owner says so on the command line.
- A look-only run shows the plan and changes nothing.
- It takes the tree's lock, makes the tree's own backup first, and **once it has changed anything, the tree stays
  locked until it finishes or the owner puts the tree back** (ZC-12; needed before any Scheduled Task). Its owed
  work is recorded like any other (proposal 5).
- Running the same release again is safe: it does only what is left, and it reconciles any local retire or reinstate
  done since (proposal 11).
- The tree records which release it last installed; each job's opening lines and each backup's manifest show it.
  That record is also the list ordinary runs check installed software against (proposal 13).

**Z06. Method status: retire and reinstate.** (N; from G11, TPC-04, proposals 10, 11, 23; entries 913, 916, 925)
- Two commands in every tree, each acting only on the tree it is run in: retire a method; reinstate a method.
  Retirement starts at that tree's own next draw; repeating an unchanged state is harmless.
- A release carries every method's status; an install makes the tree agree with it, naming each change. A release
  never carries DEV's draw numbers: each tree applies its own boundaries.
- Reinstating is as if the method had never been retired (it fills its missed draws, labelled as made after).
- A lost retirement or start draw is not put back locally: a warning names the method, the draw the last record held
  and the remedies (option A, entry 925). Today's `Retire.bat` (DEV writing into every tree) is replaced.

### C. Making, filling, copying, moving and restoring trees

**Z07. Which ZIP may go where.** (N; v0.4 section 3, with the defaults below)

| Source | Into DEV | Into a QA | Into a PROD |
|---|---|---|---|
| A release | not used (DEV's software is Git's) | software | software |
| A PROD's backup | data | data, software or both | both together (a replacement, U10) |
| A QA's backup | data | its own restore only | never |
| Its own backup | restore | restore | restore |
| Accepted results only, from a PROD's backup | - | into a fresh tree | into a fresh tree (Z08's fallback) |

Never DEV or QA data into a PROD. A copy keeps each line's original origin. A copy into an existing tree replaces
its defined scope; it never merges forecasts. An older last draw in either game is refused unless the owner says so.

**Z08. A fresh tree.** (N; from U02, ZC-05, ZC-06, proposal 20; owner entries 835, 836)
- Made by the release's installer into an empty folder whose name ends in its role. The owner writes its settings
  from the example; the project's script builds its `.venv`; its first job fetches each game's whole history from
  the official source and calculates everything. **This is the default for the i5's PROD** (the owner's preference:
  a fresh install works best or reveals issues earliest, and shows what a full build takes on the i5).
- Each method's start draw is today's rule unchanged: the last draw the tree holds when the method is first settled
  there, so a fresh tree's methods count from its first job's history.
- **Fallback only if the official source cannot supply a whole history:** the two results files and their ledgers
  are taken from a PROD's backup (Z07's last row), and the job calculates the rest.
- A fresh tree never receives DEV's or a QA's calculations.

**Z09. The 3900X's existing trees at the transition.** (N; from section 8, ZC-07, ZC-08)
- The existing PROD's record is carried forward, not restarted: its results, its methods' start and retirement draws
  and its reports. **Default:** the present QA and PROD are renamed aside (so their launchers refuse) and new ones
  are made from the release and filled from the last backup of the old ones (a PROD backup, software and data);
  nothing is deleted. The new copy code reads today's backups once for this (no manifest; the PC and instance taken
  as "not recorded"); no general conversion tool.
- **One full recalculation in each existing tree cannot be avoided**, because the integrated work changes engine
  files (the settings reader; self-repair's checks in the research job). So every engine change of the whole
  integrated work goes into one release. Measured once on the 3900X: 872 s at 10 workers, reports and backup besides.
  Its effect, as at every engine change: forecasts already on file are made again and read as made after their
  results; the originals stay in the backups.
- DEV stays as it is, under Git.

**Z10. Moving a tree.** (N; from U12, G07, G09, ZC-16; owner entries 921 to 925)
- By hand, as the owner prefers: no job running, move the folder, delete and rebuild `.venv` with the project's
  script, adjust the settings file, run. Nothing is made again merely because the tree moved: a move is not damage
  (proposals 6, 24).
- Nothing ties a tree or a backup to a path any more (today's settings and restore do: Z13).

**Z11. Restoring a tree.** (N; from U11, U14, ZC-16)
- By hand: rename the damaged tree aside, unpack its backup into a folder of the right name, rebuild `.venv`, run a
  job without fetching; the job's own checks and self-repair do the rest. A helper is postponed until a rehearsal
  shows the steps are error-prone (P).
- A backup is accepted for its own role by its manifest (or, for an old backup, its settings file), not by a path.
- DEV's recovery stays the owner's: his full backup or DEV's own backup, then Git (U01).

### D. Names, settings, environment

**Z12. Names, not identities.** (N, with one E; from G10, TPC-05, ZC-10; entries 923 to 926)
- **No persistent tree identity** (no generated identifier, no identity from the path): nothing needs one; a moved or
  copied tree simply is what its folder and settings say.
- **ZIP names** carry the role, the PC's name (taken from Windows), an optional short instance word from the settings
  file, the local date and time, and the kind: `PROD_i5-4670_20261215_203000_after_job.zip`. The instance word is
  needed only for two trees of one role on one PC (the owner: "can happen, but not now"), so it is optional.
- **A ZIP is never written over:** it is created exclusively; a clash is refused, not overwritten. Each tree has its
  own backup folder, as now (recommended, not enforced).
- **E: each computed line also records the PC's name.** It is an engine change, but it rides in Z09's one
  recalculation at no extra cost, and it keeps the origin of lines truthful when trees on two PCs exchange backups.
  Old lines read "PC not recorded"; imported lines keep theirs.
- A release's identity (Z02) is a different thing and is needed.

**Z13. The settings file.** (N, with one E; from G08, TPC-07, ZC-11)
- It holds the tree's role, its backup folder, its transfer folder (optional), workers and spread, and the optional
  instance word. **It no longer names any tree's folder**: the tree's root is where its launcher is, and the role is
  checked against the folder name's ending (the existing guard, kept). No other tree's place appears anywhere.
- It is never overwritten by an install or a copy; a restore brings the tree's own back.
- **E: it also records the PC it was written for**, and a job on another PC warns at its start: "these settings were
  written for 3900X; this is i5-4670: check workers and the backup folder, and rebuild .venv." A warning, not a
  refusal (the owner: a change is normal).

**Z14. The fixed game definitions.** (N; from G15, ZC-13)
- They stay in `GAME_DEFINITIONS.json`, inside the engine's fingerprint, travelling with every release; never in
  `source_data`, a settings file or a ZIP's data. A change to them is a scientific change. Nothing to build.

**Z15. The Python environment.** (N; from ZC-14, Q4 decided, entry 836)
- One project script, `install_upgrade_dependencies_into_venv.bat`, installs and upgrades every tree's packages on
  every PC; its list becomes what the project and its tests use (numpy, scipy, selenium, xlsxwriter and what they
  bring, and whatever the kept processor probe needs); ready-made packages only, on every PC (the exception by PC
  name can then go). Package versions are not pinned between PCs (P): the job log records them.

### E. Keeping files, and running unattended

**Z16. What is kept, and for how long.** (N; from proposal 16 and entry 924)
- Backup ZIPs are the owner's: nothing deletes one.
- The updater's earlier results files are kept (they are small): they tell a repair from a first fill and are what
  the "which draws changed" warning compares against. **Default:** the most recent few per game are kept and older
  ones removed by the updater itself; the number is the design's.
- Downloads (grabs) are not evidence of acceptance. **Default:** a grab is removed once a later update of that game
  has been accepted, except a grab involved in an unresolved STOP, which stays until it is resolved.
- Unpacked releases in the transfer folder are the owner's to delete; an install never deletes them.
- No new archive of damaged files (proposal 16).

**Z17. Running unattended.** (N; from section 9, TPC-06, ZC-12)
- The owner may set Scheduled Tasks for chosen trees; neither AI nor the runner sets or runs them.
- **No persistent STOP marker and no daemon (default).** What already protects an unattended run is enough: the lock
  (a half-finished install keeps it, Z05); the updater's STOP, which recurs at each run while the conflict lasts and
  makes the job unclean; the owed-work note (proposal 5); truthful exit codes. No automatic retry within a job.

**Z18. Telling the owner.** (N; from proposals 15, 22)
- Every install, copy and restore prints, before acting: source, release, target, what will change, what will be
  calculated again; and at its end what was done and what is owed. Plain words; the warnings of proposal 15.

### F. Proving it

**Z19. Rehearsal and acceptance.** (N; from section 8, TPC-08, proposal 26)
- Tests on invented data; rehearsals in the scratch folder of: a fresh tree, an update, a repeat, an older release
  refused, a status change by release, a local retire and reinstate, an interrupted install, a move, a restore, two
  trees of one role, a legacy backup read once; Windows behaviour of an installer replacing a launcher and of a job
  using the newly installed code.
- The i5: ordinary operational acceptance only (its fresh PROD's first job is itself the test); no special
  cross-PC comparison.

**Z20. What is postponed.** (P)
- A separate scientific fingerprint (ZC-09): no rebuild has yet been caused by plumbing alone, and the installer
  gets its own part instead (Z04).
- A restore or move helper (Z11, Z10).
- Pinning package versions between PCs (Z15).
- A newer release's installer installing an older release (entry 835): until a case needs it.
- The case of every PROD and every PROD backup lost at once: the owner's own full backups cover it.

## 3. Today's commands, and what becomes of them

| Today | Becomes |
|---|---|
| `Make_Installable.bat` (DEV) | stays: approval of software |
| (none) | a DEV command that makes a release ZIP (Z02) |
| `Install.bat` (DEV, reaching into QA or PROD) | the release's installer, run by the owner for one target (Z04, Z05) |
| `Create_Tree.bat` (DEV) | the release's installer into an empty folder (Z08) |
| `Copy_From_PROD.bat` (DEV, reaching across trees) | the target's own copy from a PROD backup ZIP (Z07) |
| `Retire.bat` (DEV, writing into every tree) | retire and reinstate in every tree; status in the release (Z06) |
| `Restore.bat` | by hand, from the tree's own backup (Z11) |
| `Backup.bat`, `Run_Research.bat`, `Run_Reports.bat`, `Run_Results_Updater.bat` | stay, in every tree |
| `Who_Uses.bat` (DEV) | stays |

## 4. Where the ZIP work and self-repair meet (for the one design)

1. **An interrupted install** keeps the lock and records owed work (Z05; proposal 5).
2. **Deliberate changes are not damage**: an install, a copy, a restore, a move, a retire or reinstate (proposals 6,
   24); the start-of-job check must know them as such.
3. **The release record kept in each tree** is the list ordinary runs check installed software against (Z05;
   proposal 13).
4. **Method status** travels in the release; local commands; option A (Z06; proposals 10, 11, 23).
5. **The updater's earlier results files** serve repair, the comparison warning and bounded keeping (Z16; proposals
   2, 8, 16).
6. **One recalculation** carries every engine change of both parts (Z09).
7. **A fresh tree** fills itself; a copied or restored tree keeps what is valid (Z08, Z11; proposal 20).

## 5. Use cases, walked once (as the owner will perform them)

| Case | What he does | What happens |
|---|---|---|
| Make a release | approves in DEV as now, then runs the release command | a checked ZIP with its manifest, in DEV's transfer folder |
| Update QA, then PROD | copies the ZIP if needed, unpacks it, runs its installer for QA; checks QA; the same for PROD | each tree backs up, installs what differs, reconciles status, prints the release; a job runs as usual |
| The i5's first PROD | installs Python, copies the release ZIP, unpacks it, runs its installer for a new folder, writes the settings, runs the dependency script, runs a job | the job fetches both histories and calculates everything |
| A method should be retired now | runs the retire command in each tree that matters, and in DEV (then commits) | each tree retires it from its own next draw; the next release agrees |
| A tree is damaged | renames it aside, unpacks its last backup, rebuilds `.venv`, runs a job without fetching | the job's checks and self-repair finish the work |
| A tree is moved | moves the folder, rebuilds `.venv`, adjusts settings | nothing is recalculated |

## 6. Invariants (unchanged)

v0.4 section 10 stands in full: N-1 isolation, games never pooled, TOP and WORST from one ranking, the draw number as
the only time axis, OV-1 exploratory, no change to method calculations for ZIPs, the process rules (a job ends only
its own workers), locks and honest endings, the text-file rules, workers and spread, the runner's limits, no
updater run or results search by either AI.

## 7. For the reviewer

Please amend or concur, row by row where you differ. In particular: Z02's "release only when the infrastructure is
approved as it stands"; Z09's default transition (rename aside and refill from the old backups) against an in-place
install; Z12's PC name on each line (an enhancement riding the one recalculation); Z13's settings warning rather
than a refusal; Z16's two defaults for keeping files; Z17's "no persistent STOP marker". Anything you think the owner
must decide, say so; the aim is a short appraisal list.

**Handovers:** both AIs refresh their handovers at each checkpoint of this step (when this candidate is agreed, and
before the step-3 baseline begins), so that nothing is lost if a chat ends.

## 8. Not in this document

No design, file formats, command names or code. Command names in section 3 are illustrative.

## 9. For the owner's appraisal (later; nothing is asked of him now)

When both AIs concur, the owner is asked only to confirm or change these defaults:

1. The i5's PROD starts fresh, filling itself from the official source (Z08).
2. The 3900X's QA and PROD are renamed aside and new ones made and filled from their last backups; one full
   recalculation in each 3900X tree (Z09).
3. An instance word is optional, used only if two trees of one role ever share a PC (Z12).
4. Each computed line gains the PC's name, riding the one recalculation (Z12).
5. Older downloads are tidied automatically; a few earlier results files per game are kept; backups are never
   touched (Z16).

END.
