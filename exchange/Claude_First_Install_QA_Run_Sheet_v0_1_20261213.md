# The first real install: QA on the 3900X - the run sheet (v0.1, for review)

13 December 2026. Written by the Claude web chat on Opus 5.5 (Fable unavailable: the reviewer is asked to be extra
vigilant). For the reviewer's review, then the owner's GO. **Nothing here runs without the owner's GO.** It carries
out S8 section 2 step 3 (the design in force:
`doc/Predictive_Randomness_Integrated_Design_RATIFIED_Index_RAT163_to_RAT169.md`)
with the commands B3 proved on this PC (entry 1077). PROD follows on its own GO, with its own run sheet.

## 1. What it does, and what it never does

**It does (S8 section 2 step 3):** a last backup of the old QA with its own old commands; its Scheduled Tasks off;
the old folder renamed so that its name no longer ends in `_QA` (its launchers then refuse); a new empty
`T:\a_p_r_i_r_QA`; the new release installed through the pause and the stage-2 hand-over; its first ordinary run,
which fetches **both games' whole history** live from Lotterywest-GOV and calculates everything; that job accepted.

**It never:** carries anything from the old tree into the new one (S8: nothing carried, nothing converted); deletes
the old tree or any old backup (they stay, used only with their own old commands, until the owner chooses); touches
PROD or DEV beyond `Make_Release`; presses Ctrl+C; changes the clock. The local runner takes no part.

**The owner's choices (10:18, entry 1078):** the release goes to `D:\DELETE_ME\a_p_r_i_r_transfer`; the new QA's
backups go into the same folder as the old QA's (each name carries its date and time, so none can clash).

## 2. Folders

| Name | Full path |
|---|---|
| OLDQA (renamed old QA) | `T:\a_p_r_i_r_QA_OLD_20261213` |
| QA (the new tree) | `T:\a_p_r_i_r_QA` |
| TRANSFER | `D:\DELETE_ME\a_p_r_i_r_transfer` |
| DEV | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV` |

As in B3: a CMD window; each command's result checked before the next that depends on it (a `mkdir`, `cd`, `ren`,
`tar` or `copy` that says anything but its ordinary success, or an exit code that is not the one expected, is a STOP:
run nothing that depends on it, change nothing, paste it to Claude). Paste each step's output to Claude. **Time:**
about 45 minutes, most of it the first run (both games' history fetched and everything calculated).

## 3. Step Q1: the old QA's last backup, its Scheduled Tasks off, its backup folder noted (about 5 minutes)

Q1.1. Nothing of the old QA running. Its Scheduled Tasks, listed:
```
schtasks /query /fo LIST | findstr /i "a_p_r_i_r"
```
Open Task Scheduler and **disable** every task that runs anything in `T:\a_p_r_i_r_QA` (note their names). Run the
listing again and check in Task Scheduler that each of them shows "Disabled".

Q1.2. Its backup folder (the new QA uses the same one), and its last backup, with its own old command:
```
cd /d T:\a_p_r_i_r_QA
findstr /i "backup_root" ENVIRONMENT.ini
Backup.bat
echo %ERRORLEVEL%
```
Expected: the `backup_root` line (write down its folder: `<BK>`); the old `Backup.bat` names the backup it made in
`<BK>`; exit 0. Write down that name (the old tree's last backup).

Q1.3. The old folder renamed (close every window and Explorer view inside it first):
```
cd /d T:\
ren T:\a_p_r_i_r_QA a_p_r_i_r_QA_OLD_20261213
dir /b /ad T:\ | findstr /i "a_p_r_i_r"
```
Expected: `ren` silent; the listing shows `a_p_r_i_r_QA_OLD_20261213` and no `a_p_r_i_r_QA`. "Access is denied" or
"The process cannot access the file": STOP (something still has it open).

## 4. Step Q2: the release (about 2 minutes)

Nothing of DEV running.
```
mkdir D:\DELETE_ME\a_p_r_i_r_transfer
cd /d E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV
Make_Release.bat D:\DELETE_ME\a_p_r_i_r_transfer
echo %ERRORLEVEL%
cd /d D:\DELETE_ME\a_p_r_i_r_transfer
tar -xf "<NAME>.zip"
cd /d D:\DELETE_ME\a_p_r_i_r_transfer\<NAME>
Install_Release.bat --check
echo %ERRORLEVEL%
```
Expected: `RELEASE_3900X_<date>_<time>.zip` (`<NAME>`), the parts engine `54d96102c60b`, updater `643fb965d5b3`,
reporting `27c95da6a476`, root `0cc98afb8bf6`, installer `b38a31863d2a`, 64 methods; `tar` silent; `--check` exit 0.

## 5. Step Q3: the new QA through the pause and the hand-over (about 10 minutes)

Q3.1. From the release folder:
```
mkdir T:\a_p_r_i_r_QA
Install_Release.bat T:\a_p_r_i_r_QA --show
echo %ERRORLEVEL%
Install_Release.bat T:\a_p_r_i_r_QA
echo %ERRORLEVEL%
```
Expected: the preliminary plan, nothing written, exit 0; then the pause, `NOT FINISHED`, exit 6.

Q3.2. Its settings and `.venv`:
```
cd /d T:\a_p_r_i_r_QA
copy ENVIRONMENT.example.ini ENVIRONMENT.ini
notepad ENVIRONMENT.ini
```
Set exactly: `role = QA`, `backup_root = <BK>` (the folder noted in Q1.2), `pc = 3900X`, `workers = 10`,
`spread = auto`; save. Then:
```
create_venv.bat
echo %ERRORLEVEL%
install_upgrade_dependencies_into_venv.bat
echo %ERRORLEVEL%
```
Expected: 0; "SUCCESS: this .venv is at the list."; 0.

Q3.3. **In a NEW CMD window:**
```
where python
cd /d D:\DELETE_ME\a_p_r_i_r_transfer\<NAME>
Install_Release.bat T:\a_p_r_i_r_QA
echo %ERRORLEVEL%
```
Expected: the PC's own Python first; "(stage 1, this PC's own Python)"; the hand-over to
`T:\a_p_r_i_r_QA\.venv\Scripts\python.exe`; the folder "a fresh folder paused for its environment"; THE PLAN; "INSTALL
COMPLETED. No job: a fresh tree."; exit 0.

## 6. Step Q4: its first ordinary run, both games (about 20 to 30 minutes)

```
cd /d T:\a_p_r_i_r_QA
Run_Research.bat
echo %ERRORLEVEL%
```
Expected: "About to work: POWERBALL, OZLOTTO"; 10 workers VERIFIED; for each game the updater's `FIRST FILL` (each
game's whole history in yearly searches, warnings 0; its results file's SHA-256); everything calculated; the reports
(W4 on the first reports is expected); "Backup made: ...after_job.zip" in `<BK>`; "The job finished."; exit 0. If the
website stops the updater, it stays stopped: paste it; nothing is retried (a rerun later is a first fill again).

**Acceptance (S8 section 2 step 3: "accepted by that job, both games"):** both games finished, results on file
through the latest draws, warnings only W4, exit 0. Claude checks the output; the reviewer reads it; the owner
accepts.

## 7. Step Q5: after acceptance

Check each task disabled in Q1.1: its command must be one the new tree has (for example
`T:\a_p_r_i_r_QA\Run_Research.bat`, with no word the new commands refuse). Paste each task's "Task To Run" to Claude
first (`schtasks /query /tn "<name>" /fo LIST /v`); then enable them on the owner's own choice. The old tree
(`a_p_r_i_r_QA_OLD_20261213`) and its backups stay until the owner chooses to delete them.

## 8. Differences from what you were shown before (your rule, entry 1036)

1. The release goes to `D:\DELETE_ME\a_p_r_i_r_transfer` and the new QA's backups into the old QA's backup folder:
   both your own choices (10:18); S8 named neither.
2. Q1.1 and Q5 add the handling of the old QA's Scheduled Tasks (disabled first, and re-enabled only after their
   command lines are checked against the new commands); S8 said only "its Scheduled Tasks off".

END.
