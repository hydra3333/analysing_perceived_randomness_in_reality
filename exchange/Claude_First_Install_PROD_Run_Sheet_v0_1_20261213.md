# The first real install: PROD on the 3900X - the run sheet (v0.1, for the reviewer and the owner's GO)

13 December 2026. Written by the Claude web chat on Opus 5.5 (Fable unavailable). **Nothing here runs without the
owner's GO.** It carries out S8 section 2 step 4 ("The 3900X's PROD: the same" as QA; the design in force:
`doc/Predictive_Randomness_Integrated_Design_RATIFIED_Index_RAT163_to_RAT169.md`) with the commands proven on this PC
by B3 (entry 1077) and by the new QA's install (entries 1081 to 1083, accepted). At the owner's request (11:57, entry
1083) the steps are in ONE batch file, `exchange/Claude_Install_New_PROD_20261213.bat`, with two GO prompts (his
addition, 12:00, entry 1084).

## 1. What it does, and what it never does

**It does:** checks first and changes nothing until the first GO; the old PROD's last backup with its own old
`Backup.bat`; the old folder renamed so that its name no longer ends in `_PROD` (its launchers then refuse); a new
empty `G:\a_p_r_i_r_PROD`; **the release QA accepted** installed through the pause; the settings file written by the
`.bat`, shown, and the second GO; the `.venv` built; the install resumed through the stage-2 hand-over; the first
ordinary run, which fetches **both games' whole history** live from Lotterywest-GOV and calculates everything.

**It never:** carries anything from the old tree into the new one (no seed, nothing converted); deletes or replaces
the old tree or any old backup (they stay as the fallback, used only with their own old commands, until the owner
chooses); touches QA or DEV; makes a new release; presses Ctrl+C; changes the clock; retries anything. It stops at
the first result that is not the expected one, prints `STOP: <why>` and ends with exit code 1. The local runner takes
no part.

## 2. Folders

| Name | Full path |
|---|---|
| The old PROD (renamed in P3) | `G:\a_p_r_i_r_PROD`, then `G:\a_p_r_i_r_PROD_OLD_20261213` |
| The new PROD | `G:\a_p_r_i_r_PROD` |
| Its backups (beside the old PROD's) | `T:\a_p_r_i_r_backups\PROD` |
| The release (QA's, accepted) | `D:\DELETE_ME\a_p_r_i_r_transfer\RELEASE_3900X_20261213_103848` |
| The `.bat` | `D:\DELETE_ME\a_p_r_i_r_transfer\Claude_Install_New_PROD_20261213.bat` |

## 3. Before it runs

- Nothing of the old PROD running (no window of it open); no Scheduled Tasks exist yet.
- **Excel closed**, and no Explorer view or window inside `G:\a_p_r_i_r_PROD` (either would stop the rename in P3).
- A CMD window in which no `.venv` is active (no `(.venv)` in the prompt).
- The `.bat` brought from Git (pull first in the main repository, as usual):
```
copy "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\exchange\Claude_Install_New_PROD_20261213.bat" D:\DELETE_ME\a_p_r_i_r_transfer\
```
  Expected: `1 file(s) copied.`

## 4. Step R1: a first run that changes nothing (answer N at the first GO; about 1 minute)

```
cd /d D:\DELETE_ME\a_p_r_i_r_transfer
Claude_Install_New_PROD_20261213.bat
echo %ERRORLEVEL%
```
Expected: `[P0]`: `OK: this PC's own Python first: C:\...\Python315\python.exe`; the release's `--check` (the same parts
and 64 methods as Q2, "Nothing was changed."); `OK: P0 checks passed; nothing has been changed.` `[P1]`: the old
PROD's settings file and the question `GO [Y,N]?`. **Read its `[PROD]` section's `backup_root`, then answer N.**
Then `STOP: GO not given at P1: nothing was changed`, exit 1. This proves the checks on this PC with nothing changed.
Paste it to Claude. If the `[PROD]` `backup_root` is not exactly `T:\a_p_r_i_r_backups\PROD`, say so: the `.bat` is
corrected before R2.

## 5. Step R2: the install (about 30 minutes, almost all of it the first run)

The same three commands. At the first `GO [Y,N]?` answer **Y**. Expected, part by part:

- **[P2]** the old `Backup.bat`'s line "Backup made of the PROD tree at G:\a_p_r_i_r_PROD: T:\a_p_r_i_r_backups\PROD\
  PROD_<date>_<time>_on_demand.zip" (it may take a minute or two: the old PROD is the largest tree), then
  `OK: the old PROD's last backup: ...` naming the same file.
- **[P3]** `OK: GONE: G:\a_p_r_i_r_PROD  RENAMED: G:\a_p_r_i_r_PROD_OLD_20261213`.
- **[P4]** the preliminary plan ("an empty folder"), "Shown only (--show): nothing was written.",
  `OK: --show wrote nothing.`; then the install: the eight files put in, `NOT FINISHED: paused for the environment`
  and its six steps, `OK: paused for the environment (exit code 6), as expected.`
- **[P5]** the new settings file, eight lines: two `;` comment lines, `[environment]`, `role = PROD`,
  `backup_root = T:\a_p_r_i_r_backups\PROD`, `pc = 3900X`, `workers = 10`, `spread = auto`; then `GO [Y,N]?`.
  **Check every line, then answer Y.**
- **[P6]** `[VENV] SUCCESS: .venv is made ...`; the dependency script: Python 3.15.2 and 21 packages, "SUCCESS: this
  .venv is at the list." (a notice about a newer pip is ignored); `OK: the .venv is at the list; "python" here is
  still this PC's own: ...`.
- **[P7]** "(stage 1, this PC's own Python)"; the hand-over to `G:\a_p_r_i_r_PROD\.venv\Scripts\python.exe`; THE PLAN
  ("a fresh folder paused for its environment"; 62 infrastructure files and 64 methods added; the list printed twice,
  the known cosmetic repeat); "INSTALL COMPLETED. No job: a fresh tree."; `OK: INSTALL COMPLETED (exit code 0).`
- **[P8]** the job as in QA's Q4: "About to work: POWERBALL, OZLOTTO"; `APPLIED: 10 of 10 workers VERIFIED`; each
  game's `FIRST FILL` (Powerball from draw 1144 in 10 searches, Oz Lotto from draw 1474 in 5, warnings 0, each results
  file's SHA-256); everything calculated; each game's LAST reports, workbooks included ("no earlier reports were
  found" is information, not a warning); "Backup made: T:\a_p_r_i_r_backups\PROD\PROD_3900X_..._after_job.zip";
  "The job finished."; `OK: the job finished (exit code 0); PROD: no lock.`
- The last line: `PROD INSTALL BAT - END - ... - every step as expected.` and `echo %ERRORLEVEL%` prints 0.

Paste the whole window to Claude. If the website stops the updater, the job stays stopped and the `.bat` stops after
it: paste it; nothing is retried in this run (the next ordinary job finds each game's own condition).

## 6. If it stops

Run nothing more, change nothing, paste the window. Where it stopped says what state things are in:

| Stopped at | State |
|---|---|
| P0, P1 (or N at P1) | nothing changed |
| P2 | the old PROD unchanged; perhaps a new backup of it made (harmless) |
| P3 | the old PROD unchanged under its old name if `ren` failed (the `.bat` may simply be run again) |
| P4 to P8 (or N at P5) | the old PROD renamed and backed up; the new PROD partly made. Claude gives the next steps; going back (the new folder set aside, the old name restored) is the owner's decision |

## 7. Acceptance (S8 section 2 step 4: "the same" as QA)

Both games' histories accepted through the latest draws, everything calculated, the reports and the after-job backup
made, exit 0, no lock left, only the expected messages. Claude checks the output; the reviewer reads it; the owner
accepts. Then the old PROD stays as `G:\a_p_r_i_r_PROD_OLD_20261213` with its backups until he deletes it.

## 8. Differences from what you were shown before (your rule, entry 1036; approved 12:00, entry 1084)

1. One `.bat` runs the steps in place of commands typed one by one (your request), with two GO prompts (your
   addition) and a stop at the first unexpected result.
2. The new settings file is written by the `.bat` (plain ASCII, no BOM), not by hand in Notepad from the example; the
   example stays beside it, and you check the file at the second GO.
3. The release QA accepted, `RELEASE_3900X_20261213_103848`, is installed; no new release is made (S8's "the same").
4. The new PROD's backups go into `T:\a_p_r_i_r_backups\PROD`, beside the old PROD's.

**New in this run sheet, for your approval:** the first run R1 that answers N at the first GO, so that the `.bat`'s
checks are proven on your PC before anything changes (the `.bat` has not run anywhere yet: Claude cannot run a batch
file in its workspace).
