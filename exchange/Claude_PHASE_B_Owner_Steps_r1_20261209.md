# Phase B r1 - the owner's installs of the RAT-158 build into DEV, QA and PROD

**r1, 9 December 2026** (r0 with the reviewer's points of its review of r0, commit `e77b27c9`: B-B01 the gates and
the identities checked at each part; B-B02 the count program r1, which checks the four fingerprints of the software
actually installed, both files of each pair, each method and each OV-1 series, against what is expected; B-C01 the
normal runs checked by the same program, and DEV's ordinary run left to normal use; B-C02 the report files of QA and
PROD looked at side by side, and the evidence kept). Written by the Claude web chat, on Opus.
**For:** the project owner, who runs every command himself on the 3900X, in a plain Command Prompt window, **one at a
time**, looking at what each printed before typing the next. **Every command starts at the left edge** of its block
(copy one line, paste it, press Enter). **Not a local-runner task** (the runner never runs a command against a real
tree). **Authority:** the consolidated operational test plan, RAT-159 (entry 857), phase B, with the reviewer's
task-level points of entry 857 (QA and PROD by their own expected counts; DEV's recovery told apart from a reseed);
phase A PASSED (T046, T047), phase C PASSED (entry 883; its preflight P0 to P5 confirmed by the owner, entry 885).
**Needs the reviewer's PASS of this sheet; then the owner's GO for part 1 (DEV); then, once part 1's evidence is
accepted by both Claude and the reviewer, his GO for part 2 (QA); then, the same way, for part 3 (PROD).** The three
parts are reviewed together, once.

**What it does.** DEV's software in Git is already the RAT-158 build (`14bfffff`; the owner pulled it on 8
December; nothing has been run in DEV since). QA and PROD still run the build of 7 December (engine `dd4a3727f37d`).
- **Part 1, DEV:** flag the new infrastructure for installing (`Make_Installable.bat ALL INFRA`; the owner commits and
  pushes the one flag file); check and count DEV's baseline; back DEV up; make every result again with the new
  engine (`Run_Research.bat --no-update`); prove with `compare_science_with_backup.py` that no science moved
  (`RESULT: SAME`, every record compared); count again (both ledgers and both results files unchanged, every method
  and series the same); make the reports. **DEV gets no normal run (with the updater) in phase B:** DEV stays at
  POWERBALL 1593 and OZLOTTO 1711, and its next normal run, in ordinary use after phase B, fetches the draws since
  (the plan's "owner's ordinary run afterwards" means that, for DEV). Phase B proves DEV by the same input, and QA
  and PROD by their own normal runs.
- **Part 2, QA, and part 3, PROD:** count the tree's records; `Install.bat <tree> --show`, then `Install.bat <tree>`
  (it backs the tree up, copies the 7 changed infrastructure files, and runs the tree's own job with `--no-update`,
  which makes everything again); count again and compare (**by counts and records: weaker than DEV's direct
  comparison, and said so**); then the tree's **normal run** (`Run_Research.bat`, the results updater included: the
  owner's own tool, its first real run in that tree in the new build), and its reports; then count once more and
  check the normal run by the counts (the ledger one version on, the results phase C's, each method and series the
  new draws more). In part 3, QA's and PROD's report files are also set side by side (an observation, for phase
  E: entry 812 found QA holding 2 more POWERBALL report files than PROD).

**Cost.** Each tree makes everything again once (on 7 December at 10 workers: about 15 minutes of research and 6 of
reports a tree). About 1.5 hours in all, most of it waiting.

**When.** **Between two draws, all three parts the same evening (9 December as planned, before Powerball's draw on
10 December).** Nothing else of the project runs meanwhile. Python stays 3.15.2 (R-036). **If any part would start
on another day** (above all on a draw day), do not start it: ask Claude for the expected figures again, which the
reviewer reads first; the figures below are those of 9 December. **Between the parts, do not pull, commit or change
anything in the repository or in any tree** (each part's preflight checks this).

**What it does not do.** No `Copy_From_PROD.bat`, `Restore.bat`, `Retire.bat` or `Create_Tree.bat`; no
`--rebuild-all`; no method flags but those `ALL` finds already flagged; no `pip`, `.venv` or settings change; no test
suite; no new program in a tree. The two programs used besides the trees' own commands only read
(`compare_science_with_backup.py`, DEV's own; `exchange/CLAUDE_WEB_TOOLS/phaseB/tree_counts.py`, new, which writes
only its count file outside the tree and refuses to write over one that exists). The count program prints a line
ending `: LOOK` and `NORMAL RUN: LOOK` only when a game's last draw is not the one expected: that is a pause (paste
it; nothing further), not a failure.

**STOP.** If anything is printed that is not as written here (above all `WARNING`, `REFUSED`, `STOP`, `FAIL`,
`DIFFERENT`, `NOT COMPARED`, `THE INSTALL DID NOT FINISH`, `A STOP is a STOP`, a line ending `: NO`, or an exit code
other than the one written): run nothing further, change nothing (no file, no lock, nothing deleted or restored),
keep every backup, and paste the lines to Claude. Nothing is rerun, restored or rolled back without Claude's and the
reviewer's word and the owner's own. **Recovery, if it is ever needed, is decided then, by reviewed steps:** QA or
PROD by `Restore.bat <tree> <its backup made before the install>`, then its own Python made again and its job with
`--no-update` (the manual, section 7); DEV is never restored by `Restore.bat` (its software is Git's): stepping back
is a separate set of owner's steps, Claude's to write and the reviewer's to read, which tell a rollback (the earlier
commit; DEV's own backup) apart from a reseed (`Copy_From_PROD.bat data DEV`).

**Stopping the PC.** The owner may stop or shut down his PC at any moment, by his own act; nothing here asks for
Ctrl+C. Any stop is a STOP. A command that is stopped may leave its tree's lock: then nothing is run in that tree
until the lock is looked at (the manual, section 9, "How to manually remove a lock").

**Keep the evidence.** After each part, select everything in the window and save it as a text file in
`E:\SOFTWARE-Win11\powerball\phaseB_evidence\` (`part1_DEV_console.txt`, `part2_QA_console.txt`,
`part3_PROD_console.txt`), and paste it to Claude. The count files (`*.json`) and `part1_DEV_compare.txt` stay in
that folder too; nothing there is deleted or written over (after a STOP, a reissued step names new files). The
backups the steps make (DEV's in 1B3, QA's and PROD's by `Install.bat`) are kept, unopened, until phase E.

**The start lines** every job and report run of this sheet prints first (as on 7 December): the job's own process
number in the first; then

```
WORKERS: 10 (from ENVIRONMENT.ini); spread = auto (from ENVIRONMENT.ini); job process <J>
AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
REQUESTED: 10 workers on 10 physical cores: cores 0 6 3 9 1 7 4 10 2 8; per cache group 3 2 3 2; no die records; the split by die is UNVERIFIED
APPLIED: 10 of 10 workers VERIFIED on their planned cores (processes <P1> ... <P10>)
```

with ten numbers P1 to P10 all different and none equal to J. Anything else: STOP. "The start lines" below means
these.

---

## Part 1 - DEV

### 1P - preflight

1P1. **First:** nothing of the project is running; Excel is closed. Open a plain Command Prompt (no environment
active). Make the evidence folder, go to DEV and check where you are:

```
mkdir E:\SOFTWARE-Win11\powerball\phaseB_evidence
cd /d E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV
cd
```

Expected: no message from `mkdir` (if it says the folder exists, that is not a STOP); `cd` prints
`E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV`.

1P2. The repository up to date, DEV's software the reviewed build, and nothing changed in DEV's folder or in the
count program's folder:

```
git pull --ff-only
echo EXIT %ERRORLEVEL%
git status --short -- . ..\exchange\CLAUDE_WEB_TOOLS\phaseB
git log -1 --format=%H -- .
git rev-parse HEAD:exchange/CLAUDE_WEB_TOOLS/phaseB/tree_counts.py
```

Expected: the pull succeeds, `EXIT 0`; nothing from `git status`; `14bfffffdc347361dab6af91c64ce9a090227033`;
`272aa82d6a9caa6828bf8a55e14f90d30bb34239` (the count program r1 as the reviewer read it). Otherwise STOP.

1P3. No locks, and DEV's settings:

```
if exist records\TREE.lock (echo DEV LOCK PRESENT) else (echo DEV NO LOCK)
if exist T:\a_p_r_i_r_QA\records\TREE.lock (echo QA LOCK PRESENT) else (echo QA NO LOCK)
if exist G:\a_p_r_i_r_PROD\records\TREE.lock (echo PROD LOCK PRESENT) else (echo PROD NO LOCK)
findstr /b "role workers spread tree_root backup_root" ENVIRONMENT.ini
```

Expected: `DEV NO LOCK`, `QA NO LOCK`, `PROD NO LOCK`; then `role = DEV`, `workers = 10`, `spread = auto`, and the
six paths as 2P2 gives them; nothing else. Otherwise STOP.

### 1A - the infrastructure's flag (about one minute)

1A1. Flag every method (all already flagged) and the infrastructure:

```
Make_Installable.bat ALL INFRA
echo EXIT %ERRORLEVEL%
```

Expected: 64 lines `already flagged, unchanged: <family>/<variant> (fingerprint <12 characters>...)`; then
`flagged: the infrastructure (engine 0938c84ea0ed..., updater cfed122a9c44..., launchers 107a2541816a...)`; `Done.`;
`EXIT 0`. A line `flagged:` for a method, or `NOT` anything: STOP.

1A2. The flag's four values:

```
type src\I_AM_INSTALLABLE
```

Expected, exactly (and a `made = <time>` line):

```
fingerprint = 0938c84ea0eda1aa5fae2a1955928f4384ce65963826f0782b09f6f14de02160
updater_fingerprint = cfed122a9c444cd415f5478f06a77b54f1d1d49b402d5987f6b702fbd85e1ad6
reporting_fingerprint = db980cca4bebc1cadc28de233f90bb82aaaf12498e940268f8b72b9d82ab1cce
launcher_fingerprint = 107a2541816a74ae19f22edc73db0b5643d4853eb83c0e9a28eacd06c405c626
```

Any other value: STOP; do not commit.

1A3. Commit that one file alone (the path after `--` limits the commit to it), look, and push:

```
git status --short -- .
git commit -m "DEV: INFRA flag for RAT-158 (14bfffff)" -- src/I_AM_INSTALLABLE
git show --stat --format=%h HEAD
git push
echo EXIT %ERRORLEVEL%
git rev-parse HEAD
```

Expected: `git status` shows ` M src/I_AM_INSTALLABLE` and nothing else; the commit lists
`a_p_r_i_r_DEV/src/I_AM_INSTALLABLE` alone (note its short hash, `<F>` below); the push succeeds; `EXIT 0`; then the
commit's full hash (note it: `<F full>` below).

### 1B - baseline, backup, rebuild, proof, reports (about 25 minutes)

1B1. Nothing has moved since the flag:

```
git status --short -- .
git log -1 --format=%h -- .
```

Expected: nothing; then `<F>`. Otherwise STOP (a change to any file the flag names puts it out of date).

1B2. DEV's baseline, before anything is deleted (reads only):

```
type results\research\INFRASTRUCTURE
.venv\Scripts\python.exe -I -B -c "import pathlib; print('VARIANT FOLDERS:', sum(1 for p in pathlib.Path('results/research').glob('*/variants/*/*') if p.is_dir()))"
```

Expected: a line `fingerprint = dd4a3727f37d790e832ff4a3d2376c46366438355df859c7efc4936c3a86a6d7` (the engine
that made DEV's results); `VARIANT FOLDERS: 128` (64 in each game). Otherwise STOP.

1B2a. **DEV counted before** (reads only; writes the count file outside the tree):

```
.venv\Scripts\python.exe -I -B ..\exchange\CLAUDE_WEB_TOOLS\phaseB\tree_counts.py count E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV E:\SOFTWARE-Win11\powerball\phaseB_evidence\DEV_before.json
echo EXIT %ERRORLEVEL%
```

Expected: the stored engine `dd4a3727...`; the engine, updater, reporting part and launchers in the tree
`0938c84ea0ed...`, `cfed122a9c44...`, `db980cca4beb...`, `107a2541816a...` (the pulled build); `methods: 64`; then
POWERBALL through draw 1593, `eb203a2737d5...`, ledger version 8 (NO_CHANGE) `3673c21f4178...`; 64 method folders,
24410 forecast records, 24346 score records, OV-1 exploratory 449 records (draws 1145 to 1593), prevailing 2 records
(ending at draw 1593); OZLOTTO through draw 1711, `97660cb8cc51...`, ledger version 8 (NO_CHANGE) `2580d1e4d03a...`;
64 method folders, 10842 forecast records, 10778 score records, exploratory 237 records (draws 1475 to 1711),
prevailing 3 records (ending at draw 1711); the report files held (noted); `COUNTED: ...`; `EXIT 0`. A `REFUSED` or
another figure: STOP (nothing has been changed yet; paste it).

1B3. Back DEV up, then check that the ZIP reads back whole, with **the full path `Backup.bat` printed, in quotes**,
in place of `PASTE_THE_FULL_PATH_HERE` (in this command and in 1B5's):

```
Backup.bat
echo EXIT %ERRORLEVEL%
.venv\Scripts\python.exe -I -B -c "import sys,zipfile; z=zipfile.ZipFile(sys.argv[1]); bad=z.testzip(); z.close(); print('BACKUP CHECK: OK' if bad is None else 'BACKUP CHECK: BAD '+bad); sys.exit(bad is not None)" "PASTE_THE_FULL_PATH_HERE"
echo EXIT %ERRORLEVEL%
```

Expected: `Backup made of the DEV tree at ...: <its full path>`, `EXIT 0`; `BACKUP CHECK: OK`, `EXIT 0`. Keep this
backup.

1B4. **Make everything again** (about 15 minutes, then the reports of the last draw and the backup after the job).
**Never without `--no-update`:**

```
Run_Research.bat --no-update
echo EXIT %ERRORLEVEL%
```

Expected, in order: `RESEARCH JOB - START - <time> - the DEV tree at E:\...\a_p_r_i_r_DEV`; `About to work:
POWERBALL, OZLOTTO (results updater left out: --no-update)`; `REBUILD: everything, in both games (128 stored method
results deleted): the engine is not the one these results were made with. ...`; the start lines; `POWERBALL:
finished. Results on file through draw 1593; ...` and `OZLOTTO: finished. Results on file through draw 1711; ...`
(DEV's own last draws; neither "with ... methods failed"); `Backup made: ...`; `RESEARCH JOB - END - ...`; both
finished lines again; `REBUILT (said again): ...` (the recap of the one REBUILD line); `The job finished.`; `EXIT 0`.

1B5. **The proof** (reads only), with the same full path as 1B3, in quotes; the output kept at once:

```
.venv\Scripts\python.exe -I -B deploy\compare_science_with_backup.py "PASTE_THE_FULL_PATH_HERE" > E:\SOFTWARE-Win11\powerball\phaseB_evidence\part1_DEV_compare.txt 2>&1
echo EXIT %ERRORLEVEL%
type E:\SOFTWARE-Win11\powerball\phaseB_evidence\part1_DEV_compare.txt
```

Expected (the manual, section 3; as T046 found on a copy of DEV's data): its header naming that backup and DEV; the
allowed differences listed; `The engine the stored results were made with: in the backup dd4a3727f37d...; in the
tree 0938c84ea0ed....`; `METHODS: 64 in the backup and 64 in the tree; ... missing 0, unexpected 0, changed 0`; for
POWERBALL the accepted results the same file in both (version 8, through draw 1593), `forecasts: 64 lists, 24410
lines in the backup and 24410 in the tree; allowed differences used: ...; missing 0, unexpected 0, changed 0`,
`scores: 64 lists, 24346 lines ...`, the prevailing OV-1 series 2 lines and the series over all 449, each `missing
0, unexpected 0, changed 0`; for OZLOTTO version 8 through 1711, 10842 forecast lines, 10778 score lines, the OV-1
series 3 and 237 lines, the same; the last line **`RESULT: SAME: ...`**; `EXIT 0`. (Allowed differences used: as
the tool lists them, for example `TIME`; `MADE_LATER` and `COMPUTED_IN` are allowed too.) Other counts are not by
themselves a failure (paste them, to be reconciled); `DIFFERENT`, `NOT COMPARED`, any `missing`, `unexpected` or
`changed` above 0, or an error: STOP; keep the backup; install nowhere.

1B5a. **DEV counted after, and compared with 1B2a** (reads only):

```
.venv\Scripts\python.exe -I -B ..\exchange\CLAUDE_WEB_TOOLS\phaseB\tree_counts.py count E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV E:\SOFTWARE-Win11\powerball\phaseB_evidence\DEV_after.json
echo EXIT %ERRORLEVEL%
.venv\Scripts\python.exe -I -B ..\exchange\CLAUDE_WEB_TOOLS\phaseB\tree_counts.py install E:\SOFTWARE-Win11\powerball\phaseB_evidence\DEV_before.json E:\SOFTWARE-Win11\powerball\phaseB_evidence\DEV_after.json
echo EXIT %ERRORLEVEL%
```

Expected: the count as 1B2a's but for the stored engine, now `0938c84ea0ed...`; `COUNTED`, `EXIT 0`; then every
line ending `: yes` (the same tree; the flags and methods unchanged; the four parts the RAT-158 build's; the stored
engine old before and new after; for each game the results file, the ledger, the last draw and version unchanged,
every method's records and both OV-1 series unchanged), the report files as observations, **`COUNTS: SAME (by
counts and records; not a record-by-record comparison)`**, `EXIT 0`. Otherwise STOP.

1B6. The reports, and no lock:

```
Run_Reports.bat
echo EXIT %ERRORLEVEL%
if exist records\TREE.lock (echo DEV LOCK PRESENT) else (echo DEV NO LOCK)
git status --short -- .
```

Expected: `REPORTS - START - <time> - the DEV tree at ... - LAST`; the start lines; both games' `reports made:` and
`seconds:` lines; `REPORTS - END - ... every report asked for is made and current.`; `EXIT 0`; `DEV NO LOCK`; nothing
from `git status`.

**Then:** save the console as `part1_DEV_console.txt` and paste it (with `part1_DEV_compare.txt`) to Claude. Part
2 waits until Claude and the reviewer have both accepted part 1's evidence, and for the owner's GO.

---

## Part 2 - QA

### 2P - preflight (in DEV's folder)

2P1. Where you are, nothing pulled or changed since part 1, the flag and the count program as they were, and no
locks:

```
cd /d E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV
cd
git rev-parse HEAD
git status --short -- . ..\exchange\CLAUDE_WEB_TOOLS\phaseB
git rev-parse HEAD:exchange/CLAUDE_WEB_TOOLS/phaseB/tree_counts.py
findstr /b "fingerprint updater_fingerprint reporting_fingerprint launcher_fingerprint" src\I_AM_INSTALLABLE
if exist records\TREE.lock (echo DEV LOCK PRESENT) else (echo DEV NO LOCK)
if exist T:\a_p_r_i_r_QA\records\TREE.lock (echo QA LOCK PRESENT) else (echo QA NO LOCK)
```

Expected: DEV's folder; `<F full>`; nothing; the blob of 1P2; the four lines of 1A2 exactly; `DEV NO LOCK`; `QA NO
LOCK`. Otherwise STOP.

2P2. QA's settings (the six paths as on 7 December):

```
findstr /b "role workers spread tree_root backup_root" T:\a_p_r_i_r_QA\ENVIRONMENT.ini
```

Expected: `role = QA`, `workers = 10`, `spread = auto`, then `tree_root =
E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV`, `backup_root =
T:\a_p_r_i_r_backups\DEV`, `tree_root = T:\a_p_r_i_r_QA`, `backup_root = T:\a_p_r_i_r_backups\QA`, `tree_root =
G:\a_p_r_i_r_PROD`, `backup_root = T:\a_p_r_i_r_backups\PROD`; nothing else. Otherwise STOP.

2P3. **QA's records, counted before** (reads only; writes the count file outside the tree):

```
.venv\Scripts\python.exe -I -B ..\exchange\CLAUDE_WEB_TOOLS\phaseB\tree_counts.py count T:\a_p_r_i_r_QA E:\SOFTWARE-Win11\powerball\phaseB_evidence\QA_before.json
echo EXIT %ERRORLEVEL%
```

Expected (QA as it was left on 7 December, entry 806, and as the owner's copy of 8 December shows): the stored
engine and the engine in the tree `dd4a3727f37d...`; the updater `69f204cea1c2...`, the reporting part
`db980cca4beb...`, the launchers `ffc68b25e2b8...` (the build of 7 December); `methods: 64`; then POWERBALL through
draw 1594, `7664ffc35615...` (phase C's own file at that draw), ledger version 9 (UPDATE) `c9177f5b5697...`; 64
method folders, 24474 forecast records, 24410 score records (DEV's 24410 and 24346, and one draw more), OV-1
exploratory 450 records (draws 1145 to 1594), prevailing 1 record (draws 1594 to 1594); OZLOTTO through draw 1711,
`97660cb8cc51...`, ledger version 9 (NO_CHANGE) `e4cf5fc6cdbc...`; 64 method folders, 10842 forecast records, 10778
score records, exploratory 237 records (draws 1475 to 1711), prevailing 1 record (ending at draw 1711); the report
files held (noted); `COUNTED: ...`; `EXIT 0`. **A `REFUSED` or any other figure: a pause before anything is
changed:** run nothing further and paste it, to be reconciled by Claude and the reviewer before any GO.

2P4. What the install would do (changes nothing):

```
Install.bat QA --show
echo EXIT %ERRORLEVEL%
```

Expected, exactly: `INSTALL from DEV (E:\...\a_p_r_i_r_DEV) into the QA tree (T:\a_p_r_i_r_QA):`; `  infrastructure:
7 files added or replaced, 0 removed. The engine differs, so the QA tree's job makes everything again, in both
games.`; no line for any method; `--show: nothing was changed.`; `EXIT 0`. (The 7: the manual, the game definitions
file and `game_profiles.py`, the reader, the research job, `research_command.py` and the updater.) Another count, or
a method line: STOP.

### 2I - the install, and QA's own job (about 20 minutes)

2I1.

```
Install.bat QA
echo EXIT %ERRORLEVEL%
```

Expected, in order: the plan lines of 2P4; `Backup made of the QA tree: <its full path>` (note it); `Installed into
the QA tree: 7 infrastructure files, 0 methods.`; `Now the QA tree's own research job (results updater left out),
under the lock held:`; `RESEARCH JOB - START - <time> - the QA tree at T:\a_p_r_i_r_QA`; `About to work: POWERBALL,
OZLOTTO (results updater left out: --no-update)`; `REBUILD: everything, in both games (128 stored method results
deleted): ...`; the start lines; both games `finished.` (QA's own last draws, those of 2P3; no "methods failed");
`Backup made: ...`; `RESEARCH JOB - END - ...`; both finished lines again; `REBUILT (said again): ...`; `The job
finished.`; `Install finished: the QA tree has the software and its results are up to date with it.`; `EXIT 0`.

2I2. **QA's records, counted after, and compared** (reads only):

```
.venv\Scripts\python.exe -I -B ..\exchange\CLAUDE_WEB_TOOLS\phaseB\tree_counts.py count T:\a_p_r_i_r_QA E:\SOFTWARE-Win11\powerball\phaseB_evidence\QA_after.json
echo EXIT %ERRORLEVEL%
.venv\Scripts\python.exe -I -B ..\exchange\CLAUDE_WEB_TOOLS\phaseB\tree_counts.py install E:\SOFTWARE-Win11\powerball\phaseB_evidence\QA_before.json E:\SOFTWARE-Win11\powerball\phaseB_evidence\QA_after.json
echo EXIT %ERRORLEVEL%
if exist T:\a_p_r_i_r_QA\records\TREE.lock (echo QA LOCK PRESENT) else (echo QA NO LOCK)
```

Expected: the count, with the stored engine and the four parts in the tree now the RAT-158 build's
(`0938c84ea0ed...`, `cfed122a9c44...`, `db980cca4beb...`, `107a2541816a...`) and every other figure as 2P3's,
`COUNTED: ...`, `EXIT 0`; then every comparison line ending `: yes` (as 1B5a), the report files as observations,
**`COUNTS: SAME (by counts and records; not a record-by-record comparison)`**, `EXIT 0`; `QA NO LOCK`. Otherwise
STOP.

### 2N - QA's normal run, as after a draw

2N1. Go to QA (**check where you are: from DEV's folder the next command would start DEV's job and DEV's updater**):

```
cd /d T:\a_p_r_i_r_QA
cd
```

Expected: `T:\a_p_r_i_r_QA`. Otherwise STOP: do not type the next command.

2N2. **QA's normal run** (the results updater included: the owner's own tool, its first run in QA in the new build):

```
Run_Research.bat
echo EXIT %ERRORLEVEL%
```

Expected, in order: `RESEARCH JOB - START - <time> - the QA tree at T:\a_p_r_i_r_QA`; `About to work: POWERBALL,
OZLOTTO`; the start lines; `POWERBALL: fetching new official results with the results updater`; among the updater's
lines `[MASTER] POWERBALL: UPDATE: fetching from 2026-07-01 in 1 search`, `[MASTER] POWERBALL: search 1 of 1:
2026-06-30 to 2026-12-09`, `[MASTER] POWERBALL: checked <c> overlapping draws (all matched), added <k>` (with a range
when k is above 0), `warnings 0`, and its `grab kept` line; POWERBALL's work and `POWERBALL: finished. ...`; the same
for OZLOTTO (QA holds 1711: OZLOTTO's draw of 8 December, 1712, is expected to be added, k of 1; POWERBALL k of
0); the job's
backup; `RESEARCH JOB - END - ...`; both finished lines again; `The job finished.`; `EXIT 0`. **No `REBUILD:` line.**
New draws are normal (the job forecasts and scores them); k of 0 is normal; note k for each game.

2N3. QA's reports, and no lock:

```
cd
Run_Reports.bat
echo EXIT %ERRORLEVEL%
if exist records\TREE.lock (echo QA LOCK PRESENT) else (echo QA NO LOCK)
```

Expected: `T:\a_p_r_i_r_QA`; `REPORTS - START - ... the QA tree at T:\a_p_r_i_r_QA - LAST`; the start lines; both
games' lines; `REPORTS - END - ... every report asked for is made and current.`; `EXIT 0`; `QA NO LOCK`.

2N4. **QA's normal run checked by its counts** (back in DEV's folder; reads only):

```
cd /d E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV
cd
.venv\Scripts\python.exe -I -B ..\exchange\CLAUDE_WEB_TOOLS\phaseB\tree_counts.py count T:\a_p_r_i_r_QA E:\SOFTWARE-Win11\powerball\phaseB_evidence\QA_after_run.json
echo EXIT %ERRORLEVEL%
.venv\Scripts\python.exe -I -B ..\exchange\CLAUDE_WEB_TOOLS\phaseB\tree_counts.py run E:\SOFTWARE-Win11\powerball\phaseB_evidence\QA_after.json E:\SOFTWARE-Win11\powerball\phaseB_evidence\QA_after_run.json
echo EXIT %ERRORLEVEL%
```

Expected: DEV's folder; the count (POWERBALL still through 1594, ledger version 10 (NO_CHANGE); OZLOTTO through
1712, `268404ab1875...`, ledger version 10 (UPDATE); OZLOTTO 10906 forecast and 10842 score records, exploratory 238
records (draws 1475 to 1712), prevailing 2 records ending at 1712), `COUNTED`, `EXIT 0`; then every line ending `:
yes` (the software, flags, methods and stored engine unchanged; for each game k new draws, the ledger one version
on with the action UPDATE or NO_CHANGE, the results file phase C's at that draw, every method k records more, both
series k more and ending at the last draw), **`NORMAL RUN: AS EXPECTED (by counts and records)`**, `EXIT 0`. `NORMAL
RUN: LOOK` (a draw other than expected): a pause; paste it. Anything else: STOP.

**Then:** save the console as `part2_QA_console.txt` and paste it to Claude. Part 3 waits until Claude and the
reviewer have both accepted part 2's evidence, and for the owner's GO.

---

## Part 3 - PROD

### 3P - preflight (in DEV's folder)

3P1. Where you are, nothing pulled or changed since part 1, the flag and the count program as they were, and no
locks:

```
cd /d E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV
cd
git rev-parse HEAD
git status --short -- . ..\exchange\CLAUDE_WEB_TOOLS\phaseB
git rev-parse HEAD:exchange/CLAUDE_WEB_TOOLS/phaseB/tree_counts.py
findstr /b "fingerprint updater_fingerprint reporting_fingerprint launcher_fingerprint" src\I_AM_INSTALLABLE
if exist records\TREE.lock (echo DEV LOCK PRESENT) else (echo DEV NO LOCK)
if exist T:\a_p_r_i_r_QA\records\TREE.lock (echo QA LOCK PRESENT) else (echo QA NO LOCK)
if exist G:\a_p_r_i_r_PROD\records\TREE.lock (echo PROD LOCK PRESENT) else (echo PROD NO LOCK)
```

Expected: as 2P1 (`<F full>`; nothing; the blob of 1P2; the four lines of 1A2); `DEV NO LOCK`; `QA NO LOCK`; `PROD
NO LOCK`. Otherwise STOP.

3P2. PROD's settings:

```
findstr /b "role workers spread tree_root backup_root" G:\a_p_r_i_r_PROD\ENVIRONMENT.ini
```

Expected: `role = PROD`, `workers = 10`, `spread = auto`, and the same six paths as 2P2; nothing else.

3P3. **PROD's records, counted before:**

```
.venv\Scripts\python.exe -I -B ..\exchange\CLAUDE_WEB_TOOLS\phaseB\tree_counts.py count G:\a_p_r_i_r_PROD E:\SOFTWARE-Win11\powerball\phaseB_evidence\PROD_before.json
echo EXIT %ERRORLEVEL%
```

Expected: as 2P3 for `G:\a_p_r_i_r_PROD` (PROD as it was left on 7 December, entry 812: QA's figures exactly), but
for the two ledgers, PROD's own: POWERBALL version 9 (UPDATE) `71d178a043ec...`, OZLOTTO version 9 (NO_CHANGE)
`c6a84c43567f...`; `COUNTED: ...`; `EXIT 0`. A `REFUSED` or any other figure: a pause before anything is changed, as
in 2P3.

3P4. What the install would do:

```
Install.bat PROD --show
echo EXIT %ERRORLEVEL%
```

Expected: as 2P4 for `the PROD tree (G:\a_p_r_i_r_PROD)`: `7 files added or replaced, 0 removed`, no method line,
`--show: nothing was changed.`, `EXIT 0`.

### 3I - the install, and PROD's own job (about 20 minutes)

3I1.

```
Install.bat PROD
echo EXIT %ERRORLEVEL%
```

Expected: as 2I1 for PROD (`Backup made of the PROD tree: <path>`, note it; `Installed into the PROD tree: 7
infrastructure files, 0 methods.`; the job at `G:\a_p_r_i_r_PROD` with `--no-update`, `REBUILD: everything ... (128
...)`, the start lines, both games finished through PROD's own last draws of 3P3, `The job finished.`; `Install
finished: the PROD tree has the software and its results are up to date with it.`); `EXIT 0`.

3I2. **PROD's records, counted after, and compared:**

```
.venv\Scripts\python.exe -I -B ..\exchange\CLAUDE_WEB_TOOLS\phaseB\tree_counts.py count G:\a_p_r_i_r_PROD E:\SOFTWARE-Win11\powerball\phaseB_evidence\PROD_after.json
echo EXIT %ERRORLEVEL%
.venv\Scripts\python.exe -I -B ..\exchange\CLAUDE_WEB_TOOLS\phaseB\tree_counts.py install E:\SOFTWARE-Win11\powerball\phaseB_evidence\PROD_before.json E:\SOFTWARE-Win11\powerball\phaseB_evidence\PROD_after.json
echo EXIT %ERRORLEVEL%
if exist G:\a_p_r_i_r_PROD\records\TREE.lock (echo PROD LOCK PRESENT) else (echo PROD NO LOCK)
```

Expected: as 2I2 for PROD: **`COUNTS: SAME (...)`**, `EXIT 0`; `PROD NO LOCK`. Otherwise STOP.

3I3. **QA's and PROD's report files side by side** (an observation for phase E; reads only the two count files made
just after each install, when both trees held POWERBALL 1594 and OZLOTTO 1711):

```
.venv\Scripts\python.exe -I -B ..\exchange\CLAUDE_WEB_TOOLS\phaseB\tree_counts.py reports E:\SOFTWARE-Win11\powerball\phaseB_evidence\QA_after.json E:\SOFTWARE-Win11\powerball\phaseB_evidence\PROD_after.json
echo EXIT %ERRORLEVEL%
```

Expected: both REPORT_SETTINGS.ini (by SHA-256, or `none`); for each game the last draws (1594 and 1594; 1711 and
1711), the report files each holds and how many are in one only, with up to 20 names of each; `REPORTS COMPARED (an
observation, not a pass or a failure)`; `EXIT 0`. Whatever the figures, nothing is deleted or made again for this;
Claude and the reviewer look at them in phase E.

### 3N - PROD's normal run, as after a draw

3N1. Go to PROD (**check where you are**):

```
cd /d G:\a_p_r_i_r_PROD
cd
```

Expected: `G:\a_p_r_i_r_PROD`. Otherwise STOP: do not type the next command.

3N2. **PROD's normal run** (the results updater included):

```
Run_Research.bat
echo EXIT %ERRORLEVEL%
```

Expected: as 2N2 for `the PROD tree at G:\a_p_r_i_r_PROD` (OZLOTTO 1712 expected to be added, k of 1: PROD holds
1711; POWERBALL k of 0); **no `REBUILD:` line**; `EXIT 0`; note k for each game.

3N3. PROD's reports, and no lock:

```
cd
Run_Reports.bat
echo EXIT %ERRORLEVEL%
if exist records\TREE.lock (echo PROD LOCK PRESENT) else (echo PROD NO LOCK)
```

Expected: `G:\a_p_r_i_r_PROD`; as 2N3 for PROD; `EXIT 0`; `PROD NO LOCK`.

3N4. **PROD's normal run checked by its counts** (back in DEV's folder; reads only):

```
cd /d E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV
cd
.venv\Scripts\python.exe -I -B ..\exchange\CLAUDE_WEB_TOOLS\phaseB\tree_counts.py count G:\a_p_r_i_r_PROD E:\SOFTWARE-Win11\powerball\phaseB_evidence\PROD_after_run.json
echo EXIT %ERRORLEVEL%
.venv\Scripts\python.exe -I -B ..\exchange\CLAUDE_WEB_TOOLS\phaseB\tree_counts.py run E:\SOFTWARE-Win11\powerball\phaseB_evidence\PROD_after.json E:\SOFTWARE-Win11\powerball\phaseB_evidence\PROD_after_run.json
echo EXIT %ERRORLEVEL%
```

Expected: as 2N4 for PROD: **`NORMAL RUN: AS EXPECTED (by counts and records)`**, `EXIT 0`.

**Then:** save the console as `part3_PROD_console.txt` and paste it to Claude. That completes phase B; phase D
(self-repair) follows on its own specification and GO.
