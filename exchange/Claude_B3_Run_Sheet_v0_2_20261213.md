# B3: the owner's own live exercise, OZLOTTO only, in throwaway trees - the run sheet (v0.2, for review)

13 December 2026. **v0.2:** the throwaway folder moved under `D:\DELETE_ME` (the owner, 01:26: scratch work to be
deleted goes under `D:\DELETE_ME`); nothing else changed, so difference 3 of v0.1 is gone. Written by the Claude
web chat on Opus 5.5 (Fable unavailable: the reviewer is asked to be extra
vigilant). For the reviewer's review, then the owner's approval and GO. **Nothing here runs without the owner's GO.**
It rests on the design in force (`doc/Predictive_Randomness_Integrated_Design_RATIFIED_Index_RAT163_to_RAT168.md`;
S8 sections 3 and 4: "B3, the owner's own live exercise: OZLOTTO only, in throwaway trees") and on entry 1064 (the
reviewer: actual unmodified approved software; isolated throwaway trees; live fetching and repair limited to OZLOTTO;
both games in the offline suite and the receiver checks; the real stage-2 hand-over shown here; no live Ctrl+C).

## 1. What it shows, and what it never does

**It shows, on the owner's PC, with the real accepted software (DEV at `d4b9b079`, flag `bea10d03`):**
1. a real release made in DEV and unpacked by Windows' `tar`;
2. a fresh tree installed through the real pause, its `.venv` built by its own scripts, then **the real stage-2
   hand-over** (stage 1 on the PC's own Python starting stage 2 on the tree's `.venv` Python);
3. **the live first fill of OZLOTTO** from Lotterywest-GOV by the tree's own updater, inside an ordinary job, and the
   job's Oz Lotto science, reports and backup;
4. a repeat install into an established tree (nothing to install, no backup, the record not written again, the job);
5. both forms of a backup's `--check`;
6. a second fresh tree (QA) through the same pause and hand-over, then a real **copy of data** from the first tree's
   backup into it (one extraction, removed; the copy's backup; the QA's own job);
7. a refusal that gives the numbered steps.

**It never:** touches the real QA or PROD trees or their backups (`T:`, `G:`); runs anything in DEV but
`Make_Release.bat` (DEV is only read for its two Powerball files, step 4.1); fetches Powerball (step 4.1 seeds it);
presses Ctrl+C or ends a process; changes the PC's clock; sets up Scheduled Tasks for the throwaway trees. The local
runner takes no part: the owner types every command (the live updater is his alone).

**Why Powerball is seeded, not fetched (a difference from what you were shown before: see section 6):** every copy
needs BOTH games' accepted pairs (S7 section 5), and an install into a tree with history runs its job for both
games. A throwaway tree holding only Oz Lotto would make those steps refuse or say little. So the first tree gets
Powerball by the manual's seed (section 11.4: results file and ledger copied by hand into a fresh tree before its
first run), taken from DEV's own accepted Powerball pair, and calculates it with `--no-update`. Oz Lotto is the live
game.

## 2. Folders (all under D:\DELETE_ME, all new, all deleted at the end by the owner)

| Name | Full path |
|---|---|
| B3 | `D:\DELETE_ME\a_p_r_i_r_B3` |
| REL (the unpacked release's parent) | `D:\DELETE_ME\a_p_r_i_r_B3\rel` |
| PROD3 (throwaway PROD) | `D:\DELETE_ME\a_p_r_i_r_B3\a_p_r_i_r_B3_PROD` |
| QA3 (throwaway QA) | `D:\DELETE_ME\a_p_r_i_r_B3\a_p_r_i_r_B3_QA` |
| BK (their backups) | `D:\DELETE_ME\a_p_r_i_r_B3\backups\PROD` and `D:\DELETE_ME\a_p_r_i_r_B3\backups\QA` |
| DEV | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV` |

Use a CMD window. After each command, `echo %ERRORLEVEL%` shows its exit code. **Paste each phase's whole output to
Claude** before starting the next phase; anything not as expected is a STOP (change nothing; paste it). **Time:**
about 1 to 1.5 hours in all, most of it the two `.venv` builds and the two calculations (phases 4 and 6).

## 3. Phase A: the release (about 2 minutes)

A1. Nothing of DEV running. Make the folders, then the release in DEV:
```
mkdir D:\DELETE_ME\a_p_r_i_r_B3\rel D:\DELETE_ME\a_p_r_i_r_B3\backups\PROD D:\DELETE_ME\a_p_r_i_r_B3\backups\QA
cd /d E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV
Make_Release.bat D:\DELETE_ME\a_p_r_i_r_B3\rel
echo %ERRORLEVEL%
```
Expected: it names `RELEASE_3900X_<date>_<time>.zip` written in `D:\DELETE_ME\a_p_r_i_r_B3\rel`; no method left
out (every
method is flagged); exit 0. Any WARNING about DEV's environment: paste it (a warning does not stop a release).

A2. Unpack it whole, then its own check (put the real name for `<NAME>`):
```
cd /d D:\DELETE_ME\a_p_r_i_r_B3\rel
tar -xf "<NAME>.zip"
cd /d D:\DELETE_ME\a_p_r_i_r_B3\rel\<NAME>
Install_Release.bat --check
echo %ERRORLEVEL%
```
Expected: the release described (its name, PC, time, methods), the words that the ZIP's own SHA-256, paths and CRCs
were not checked, "Nothing was changed."; exit 0. From here on, every receiver command is run from this folder.

## 4. Phase B: the throwaway PROD (about 40 to 60 minutes)

B1. A fresh folder, its preliminary plan, then the real pause:
```
mkdir D:\DELETE_ME\a_p_r_i_r_B3\a_p_r_i_r_B3_PROD
Install_Release.bat D:\DELETE_ME\a_p_r_i_r_B3\a_p_r_i_r_B3_PROD --show
echo %ERRORLEVEL%
Install_Release.bat D:\DELETE_ME\a_p_r_i_r_B3\a_p_r_i_r_B3_PROD
echo %ERRORLEVEL%
```
Expected: `--show`: "THE PRELIMINARY PLAN (the environment is not ready)", "Shown only (--show): nothing was
written.", exit 0, and the folder still empty. Then: "Put in:" the six environment files and the two example
settings files, the instructions, `NOT FINISHED`, exit 6.

B2. Its settings and its `.venv` (the pause's own instructions; Notepad for the settings):
```
cd /d D:\DELETE_ME\a_p_r_i_r_B3\a_p_r_i_r_B3_PROD
copy ENVIRONMENT.example.ini ENVIRONMENT.ini
notepad ENVIRONMENT.ini
```
In Notepad set exactly: `role = PROD`, `backup_root = D:\DELETE_ME\a_p_r_i_r_B3\backups\PROD`, `pc = 3900X`, and add
`workers = 10` and `spread = auto` (each on its own line, no `;` in front). Save as UTF-8 (not UTF-8 with BOM). Then:
```
create_venv.bat
echo %ERRORLEVEL%
install_upgrade_dependencies_into_venv.bat
echo %ERRORLEVEL%
```
Expected: each ends 0; the second ends "SUCCESS: this .venv is at the list." (packages are downloaded: a few
minutes).

B3. **The real stage-2 hand-over** (from the release folder):
```
cd /d D:\DELETE_ME\a_p_r_i_r_B3\rel\<NAME>
Install_Release.bat D:\DELETE_ME\a_p_r_i_r_B3\a_p_r_i_r_B3_PROD
echo %ERRORLEVEL%
```
Expected: "(stage 1, this PC's own Python)", "The target's environment is ready: stage 2 runs on its own Python
(D:\DELETE_ME\a_p_r_i_r_B3\a_p_r_i_r_B3_PROD\.venv\Scripts\python.exe)", then "INSTALL - stage 2 -", THE PLAN, "INSTALL
COMPLETED. No job: a fresh tree."; exit 0. **This is the step B3 exists for.**

B4. The seed of Powerball (by hand, before the first run; the manual's section 11.4), then the live run, Oz Lotto
only:
```
mkdir D:\DELETE_ME\a_p_r_i_r_B3\a_p_r_i_r_B3_PROD\source_data
copy E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\source_data\POWERBALL_results_master.csv D:\DELETE_ME\a_p_r_i_r_B3\a_p_r_i_r_B3_PROD\source_data\
copy E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\source_data\POWERBALL_results_master_ledger.csv D:\DELETE_ME\a_p_r_i_r_B3\a_p_r_i_r_B3_PROD\source_data\
cd /d D:\DELETE_ME\a_p_r_i_r_B3\a_p_r_i_r_B3_PROD
Run_Research.bat --game OZLOTTO
echo %ERRORLEVEL%
```
Expected: "About to work: OZLOTTO"; the updater's `FIRST FILL` for OZLOTTO from draw 1474, its results file's
SHA-256 printed; the 10 workers' start lines; Oz Lotto's forecasts and scores; the reports; "Backup made:
...after_job.zip"; "The job finished."; exit 0. (If `source_data` already exists, the `mkdir` says so: that is
fine.) If the website stops the updater, it stays stopped: paste it; nothing is retried.

B5. Powerball from the seed, without fetching:
```
Run_Research.bat --game POWERBALL --no-update
echo %ERRORLEVEL%
```
Expected: "About to work: POWERBALL (results updater left out: --no-update)"; everything for Powerball calculated;
reports; a backup; "The job finished."; exit 0 (about 15 to 25 minutes at 10 workers).

B6. A repeat install, into the established tree:
```
cd /d D:\DELETE_ME\a_p_r_i_r_B3\rel\<NAME>
Install_Release.bat D:\DELETE_ME\a_p_r_i_r_B3\a_p_r_i_r_B3_PROD
echo %ERRORLEVEL%
```
Expected: the hand-over to stage 2; "software: nothing to install"; NO "Backup made" before the change (nothing
changes); "(it already said so: not written again)"; the tree's own job without fetching, both games, nothing owed;
"INSTALL" ends with exit 0.

## 5. Phase C: the backup's check, the throwaway QA, a copy of data (about 20 to 30 minutes)

C1. The newest backup of PROD3 (its name from the listing), checked alone and with the tree:
```
dir /b /o-d D:\DELETE_ME\a_p_r_i_r_B3\backups\PROD
Copy_From_Backup.bat --check D:\DELETE_ME\a_p_r_i_r_B3\backups\PROD\<BACKUP>.zip
echo %ERRORLEVEL%
Copy_From_Backup.bat --check D:\DELETE_ME\a_p_r_i_r_B3\backups\PROD\<BACKUP>.zip D:\DELETE_ME\a_p_r_i_r_B3\a_p_r_i_r_B3_PROD
echo %ERRORLEVEL%
dir /b D:\DELETE_ME\a_p_r_i_r_B3\rel
```
Expected: the first: kind, role PROD, instance word none, its name's facts, the release, each game's last draw read
as text, the engine `54d96102c60b...`, no lock inside, "the results pairs inside were NOT checked", "The backup's
extraction ... was removed.", exit 0. The second: the same, then "the results pairs, checked by
...a_p_r_i_r_B3_PROD's own .venv Python (stage 2):" and `POWERBALL: an accepted pair, through draw ...`, `OZLOTTO:
an accepted pair, through draw ...`; exit 0. The listing of `rel` shows the release folder and its ZIP only (no
`STAGED_` folder left).

C2. The throwaway QA, through the same pause and hand-over (B1 to B3 again, for QA):
```
mkdir D:\DELETE_ME\a_p_r_i_r_B3\a_p_r_i_r_B3_QA
Install_Release.bat D:\DELETE_ME\a_p_r_i_r_B3\a_p_r_i_r_B3_QA
echo %ERRORLEVEL%
cd /d D:\DELETE_ME\a_p_r_i_r_B3\a_p_r_i_r_B3_QA
copy ENVIRONMENT.example.ini ENVIRONMENT.ini
notepad ENVIRONMENT.ini
```
Set `role = QA`, `backup_root = D:\DELETE_ME\a_p_r_i_r_B3\backups\QA`, `pc = 3900X`, `workers = 10`,
`spread = auto`. Then:
```
create_venv.bat
echo %ERRORLEVEL%
install_upgrade_dependencies_into_venv.bat
echo %ERRORLEVEL%
cd /d D:\DELETE_ME\a_p_r_i_r_B3\rel\<NAME>
Install_Release.bat D:\DELETE_ME\a_p_r_i_r_B3\a_p_r_i_r_B3_QA
echo %ERRORLEVEL%
```
Expected: exit 6 at the pause; the scripts 0; then the hand-over and "INSTALL COMPLETED. No job: a fresh tree.",
exit 0.

C3. A copy of data, PROD3's backup into QA3: the plan, then the copy:
```
Copy_From_Backup.bat D:\DELETE_ME\a_p_r_i_r_B3\backups\PROD\<BACKUP>.zip D:\DELETE_ME\a_p_r_i_r_B3\a_p_r_i_r_B3_QA data --show
echo %ERRORLEVEL%
Copy_From_Backup.bat D:\DELETE_ME\a_p_r_i_r_B3\backups\PROD\<BACKUP>.zip D:\DELETE_ME\a_p_r_i_r_B3\a_p_r_i_r_B3_QA data
echo %ERRORLEVEL%
dir /b D:\DELETE_ME\a_p_r_i_r_B3\rel
```
Expected: `--show`: the extraction made and removed, the hand-over, THE PLAN (source a PROD backup, target QA3,
last draws, "calculated again: the copied work is judged by the ordinary checks (the engine is the same)"), "Shown
only", exit 0. The copy: "Backup made of the QA tree: ...", "Copied: data.", QA3's own job without fetching, both
games, judged by the ordinary checks (little or nothing calculated), "The job finished."; "The backup's extraction
... was removed."; exit 0. No `STAGED_` folder left in `rel`.

C4. A refusal with its steps (changes nothing):
```
Copy_From_Backup.bat D:\DELETE_ME\a_p_r_i_r_B3\backups\PROD\<BACKUP>.zip D:\DELETE_ME\a_p_r_i_r_B3\a_p_r_i_r_B3_QA
echo %ERRORLEVEL%
```
Expected: "REFUSED: the words given ... are not a command Copy_From_Backup takes ...", then "HOW TO COPY FROM A
BACKUP" with numbered steps and complete example commands; exit 2.

## 6. The end, and what differs from what you were shown before (your rule, entry 1036)

**The end:** Claude checks each phase's output as it comes; at the end Claude records the result, and the reviewer
reads it; the owner then deletes `D:\DELETE_ME\a_p_r_i_r_B3` whole (nothing in it is kept; no Scheduled Task was
made). Then
the first real installs, QA then PROD on the 3900X, each on its own GO (entry 1064).

**Differences, for your approval:**
1. Powerball is seeded in the throwaway PROD from DEV's own accepted pair (the manual's seed, by hand), and
   calculated with `--no-update`; only Oz Lotto is fetched live (was: "OZLOTTO only", with nothing said of how the
   other game's prerequisites are met).
2. B3 includes a real copy of data between the two throwaway trees, and a repeat install (S8 named B3's live
   exercise without listing its steps).

**Not in B3 (already shown on Windows by T051's scratch-folder tests, or not needed before the first install):** a
copy of software or both, a restore or move, an install of a newer release, `--older`, a planted failure, any Ctrl+C.

END.
