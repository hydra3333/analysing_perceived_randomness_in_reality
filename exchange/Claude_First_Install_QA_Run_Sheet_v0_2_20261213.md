# The first real install: QA on the 3900X - the run sheet (v0.2, for the owner's GO)

13 December 2026. Written by the Claude web chat on Opus 5.5 (Fable unavailable). **v0.2 (entry 1079):** the new QA
moves to `G:\a_p_r_i_r_QA`, beside PROD (the owner, 10:24); the reviewer's QA-B01 (the old QA's `[QA]` backup folder
read exactly; the rename checked before and after), QA-B02 (the old QA's Scheduled Tasks found by their Actions,
their earlier state recorded, disabled and none running; Q5 inspects whole Actions and changes or enables a task only
on the owner's GO) and QA-C01 (operational wording) incorporated
(`exchange/ChatGPT_First_Install_QA_Run_Sheet_v0_1_Review_20261213.md`, `4bf67386`: no further review cycle for these).
**Nothing here runs without the owner's GO.** It carries out S8 section 2 step 3 (the design in force:
`doc/Predictive_Randomness_Integrated_Design_RATIFIED_Index_RAT163_to_RAT169.md`) with the commands B3 proved on this
PC (entry 1077). PROD follows on its own GO, with its own run sheet.

## 1. What it does, and what it never does

**It does (S8 section 2 step 3):** the old QA's Scheduled Tasks off; its last backup with its own old commands; the
old folder renamed so that its name no longer ends in `_QA` (its launchers then refuse); a new empty
`G:\a_p_r_i_r_QA`; the new release installed through the pause and the stage-2 hand-over; its first ordinary run,
which fetches **both games' whole history** live from Lotterywest-GOV and calculates everything; that job accepted.

**It never:** carries anything from the old tree into the new one (S8: nothing carried, nothing converted, no seed);
deletes or replaces the old tree or any old backup (they stay as the fallback, used only with their own old
commands, until the owner chooses); touches PROD or DEV beyond `Make_Release`, or any PROD or DEV Scheduled Task;
presses Ctrl+C; changes the clock. The local runner takes no part.

**The owner's choices (10:18 and 10:24, entries 1078 and 1079):** the release goes to
`D:\DELETE_ME\a_p_r_i_r_transfer`; the new QA lives at `G:\a_p_r_i_r_QA`, beside PROD; its backups go into the old
QA's backup folder (the new backup names and the receiver's own checks keep them apart from the old ones).

## 2. Folders

| Name | Full path |
|---|---|
| OLDQA (the old QA, renamed in Q1.3) | `T:\a_p_r_i_r_QA`, then `T:\a_p_r_i_r_QA_OLD_20261213` |
| QA (the new tree) | `G:\a_p_r_i_r_QA` |
| TRANSFER | `D:\DELETE_ME\a_p_r_i_r_transfer` |
| DEV | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV` |

Start from a CMD window in which no `.venv` is active (no `(.venv)` in the prompt). Check each command's result before
the next that depends on it: a `mkdir`, `cd`, `ren`, `tar` or `copy` that says anything but its ordinary success, or
an exit code that is not the one expected, is a STOP: run nothing that depends on it, change nothing, paste it to
Claude. (A `mkdir` of `D:\DELETE_ME\a_p_r_i_r_transfer` that says it already exists is fine.) Paste each step's
output to Claude. **Time:** about 45 minutes, most of it the first run.

## 3. Step Q1: the old QA's tasks off, its backup folder, its last backup, its rename (about 10 minutes)

Q1.1. **The old QA's Scheduled Tasks, found by what they run.** In Task Scheduler, look at every task's **Actions**
(program, arguments, "Start in"), whatever its name, and note each task that runs anything in `T:\a_p_r_i_r_QA`
(directly, or through `cmd` or a BAT file), with whether it was **Enabled** or **Disabled** before you touch it. The
listing below is only a hint:
```
schtasks /query /fo LIST | findstr /i "a_p_r_i_r"
```
**Disable** each of those tasks (nothing else: leave every PROD and DEV task alone). Check in Task Scheduler that
each shows "Disabled" and none shows "Running". Disabling does not stop a task already running: if one is running,
let it finish normally (never Ctrl+C or End), then check again. Paste the list (names, earlier state) to Claude.

Q1.2. **Its backup folder, read exactly, then its last backup with its own old command** (the folder's name stays
unchanged until this backup is made):
```
cd /d T:\a_p_r_i_r_QA
type ENVIRONMENT.ini
Backup.bat
echo %ERRORLEVEL%
```
Expected: the settings file shows sections such as `[DEV]`, `[QA]` and `[PROD]`, each with its own `backup_root`:
**write down the `backup_root` of the `[QA]` section only** (`<BK>`), and check that the file names this tree's role as
QA. The old `Backup.bat` prints the full path of the backup it made, which must lie in `<BK>`; exit 0. Write down that
name (the old tree's last backup). A printed path outside `<BK>`, or any error: STOP.

Q1.3. **The rename** (close every window and Explorer view inside the folder first):
```
cd /d T:\
if exist T:\a_p_r_i_r_QA_OLD_20261213 (echo STOP: the new name is taken) else (echo FREE: the new name is free)
if exist T:\a_p_r_i_r_QA\ENVIRONMENT.ini (echo PRESENT: the old QA is there) else (echo STOP: the old QA is missing)
ren T:\a_p_r_i_r_QA a_p_r_i_r_QA_OLD_20261213
if exist T:\a_p_r_i_r_QA (echo STOP: the old name is still there) else (echo GONE: the old name is gone)
if exist T:\a_p_r_i_r_QA_OLD_20261213\ENVIRONMENT.ini (echo RENAMED: the old QA is under its new name) else (echo STOP: not renamed)
```
Expected: `FREE`, `PRESENT`, `ren` silent, `GONE`, `RENAMED`. "Access is denied" or "The process cannot access the
file": STOP (something still has it open). Nothing is replaced or deleted.

## 4. Step Q2: the release (about 2 minutes)

Nothing of DEV running.
```
mkdir D:\DELETE_ME\a_p_r_i_r_transfer
cd /d E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV
Make_Release.bat D:\DELETE_ME\a_p_r_i_r_transfer
echo %ERRORLEVEL%
cd /d D:\DELETE_ME\a_p_r_i_r_transfer
if exist "D:\DELETE_ME\a_p_r_i_r_transfer\<NAME>" (echo STOP: the release folder already exists) else (echo NEW: the release folder is not there)
tar -xf "<NAME>.zip"
cd /d D:\DELETE_ME\a_p_r_i_r_transfer\<NAME>
Install_Release.bat --check
echo %ERRORLEVEL%
```
Expected: `RELEASE_3900X_<date>_<time>.zip` (its name without `.zip` is `<NAME>`), the parts engine `54d96102c60b`,
updater `643fb965d5b3`, reporting `27c95da6a476`, root `0cc98afb8bf6`, installer `b38a31863d2a`, 64 methods, exit 0;
`NEW`; `tar` silent; `--check` exit 0.

## 5. Step Q3: the new QA through the pause and the hand-over (about 10 minutes)

Q3.1. From the release folder:
```
if exist G:\a_p_r_i_r_QA (echo STOP: G:\a_p_r_i_r_QA already exists) else (echo NEW: it is not there)
mkdir G:\a_p_r_i_r_QA
Install_Release.bat G:\a_p_r_i_r_QA --show
echo %ERRORLEVEL%
dir /b G:\a_p_r_i_r_QA
Install_Release.bat G:\a_p_r_i_r_QA
echo %ERRORLEVEL%
```
Expected: `NEW`; the preliminary plan (an empty folder), "nothing was written", exit 0; the `dir` lists nothing (the
folder still empty); then the pause, `NOT FINISHED`, exit 6.

Q3.2. Its settings and `.venv`:
```
cd /d G:\a_p_r_i_r_QA
copy ENVIRONMENT.example.ini ENVIRONMENT.ini
notepad ENVIRONMENT.ini
```
In its `[environment]` section set exactly: `role = QA`, `backup_root = <BK>` (Q1.2's `[QA]` folder),
`pc = 3900X`, and the lines `workers = 10` and `spread = auto` (added, or uncommented: no `;` in front); save as
UTF-8, not UTF-8 with BOM (as in B3). Then:
```
create_venv.bat
echo %ERRORLEVEL%
install_upgrade_dependencies_into_venv.bat
echo %ERRORLEVEL%
```
Expected: 0; "SUCCESS: this .venv is at the list."; 0.

Q3.3. **In a NEW CMD window (mandatory):**
```
where python
cd /d D:\DELETE_ME\a_p_r_i_r_transfer\<NAME>
Install_Release.bat G:\a_p_r_i_r_QA
echo %ERRORLEVEL%
```
Expected: the PC's own Python first (not under `G:\`); "(stage 1, this PC's own Python)"; the hand-over to
`G:\a_p_r_i_r_QA\.venv\Scripts\python.exe`; "a fresh folder paused for its environment"; THE PLAN; "INSTALL
COMPLETED. No job: a fresh tree."; exit 0.

## 6. Step Q4: its first ordinary run, both games (about 20 to 30 minutes)

```
cd /d G:\a_p_r_i_r_QA
Run_Research.bat
echo %ERRORLEVEL%
if exist G:\a_p_r_i_r_QA\records\TREE.lock (echo STOP: the lock is left) else (echo QA: no lock)
```
Expected: "About to work: POWERBALL, OZLOTTO"; `APPLIED: 10 of 10 workers VERIFIED`; for each game the updater's
`FIRST FILL` (its whole history in yearly searches, warnings 0; its results file's SHA-256); each game's results on
file through its latest draw; everything calculated; the reports (W4 on the first reports is expected); "Backup
made: ..._after_job.zip" in `<BK>`; "The job finished."; exit 0; `QA: no lock`. If the website stops the updater, it
stays stopped: paste it; nothing is retried in this run (the next ordinary job finds each game's own condition: a
game already filled is updated, one not filled is filled).

**Acceptance (S8 section 2 step 3: "accepted by that job, both games"):** both games' histories accepted through the
latest draws, the calculation, reports and backup made, exit 0, no lock left, only the expected warnings. Claude
checks the output; the reviewer reads it; the owner accepts.

## 7. Step Q5: the old QA's tasks, after acceptance (each change only on the owner's GO)

For each task found in Q1.1, look at its whole **Actions** (program, arguments, "Start in"). The old tasks name
`T:\a_p_r_i_r_QA`, which no longer exists: a task for the new QA must name `G:\a_p_r_i_r_QA` and only commands and
words the new tree has (for example `G:\a_p_r_i_r_QA\Run_Research.bat`). Paste each task's Actions to Claude first;
correct a task's command or path only on the owner's GO; enable again only a task that was enabled before Q1.1 and
whose Actions now suit the new tree, when the owner approves. PROD and DEV tasks are not touched. The old tree
(`T:\a_p_r_i_r_QA_OLD_20261213`) and its backups stay until the owner chooses to delete them.

## 8. Differences from what you were shown before (your rule, entry 1036)

1. The release goes to `D:\DELETE_ME\a_p_r_i_r_transfer`, the new QA lives at `G:\a_p_r_i_r_QA` (beside PROD, not at
   the old QA's place on `T:`), and its backups go into the old QA's backup folder: all your own choices (10:18,
   10:24); S8 named none of them.
2. Q1.1 and Q5 add the handling of the old QA's Scheduled Tasks (found by their Actions, disabled first, and changed
   or enabled again only on your GO, after their Actions are checked against the new tree); S8 said only "its
   Scheduled Tasks off".

END.
