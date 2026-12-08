# TASK_T047 - RAT-158's Windows qualification, A3 and A4: the tree commands in scratch trees; the two trees for phase C

**Task ID:** T047. **Version:** r2, for the reviewer's final acceptance. **Date:** 9 December 2026. **Author:** the
Claude web chat (on Opus). **Rulebook v0.10** (step 1 checks), including section 2A items 3, 5 and 7. **Section 2A
applies to steps 2 to 61, in the new folder `D:\DELETE_ME\a_p_r_i_r\T047`.** r1 makes the corrections of the reviewer's
CONDITIONAL TASK PASS of r0 (`exchange/ChatGPT_TASK_T047_r0_Review_v0_1_20261209.md`, commit `38f3efcc`): T47-B01 (the
snapshot and lock walks fail closed; the snapshot's scope stated), T47-B02 (the cut a literal contiguous prefix; the
source pairs' identity against TASK_T046's; phase C's evidence kept), T47-C01 (Retire.bat itself shown to change no
line; the claim narrowed), T47-C02 (DEV's backup first; PROD and DEV shown as they should be after each remedy) and
T47-C03 (section 2A to step 61; each environment recorded; `--no-update` seen in every job). r0's steps and their order
are unchanged; checks are added inside them. r2 makes the one correction of the reviewer's focused recheck of r1
(`exchange/ChatGPT_TASK_T047_r1_Focused_Recheck_v0_1_20261209.md`, commit `762e7870`), T47-C03a: the seven `grep`
commands of the environment steps print an `EXIT` line, and a `grep` that cannot read its log is a STOP.

**Purpose.** Phase A, parts A3 and A4, of the consolidated operational test plan (RAT-159,
`exchange/Claude_Consolidated_Operational_Test_Plan_v0_4_20261208.md`, with the reviewer's consensus of decision log
entry 857), for the build of RAT-157 as corrected and accepted (RAT-158), with the wording-only commits of entries 858
and 865: DEV's last commit `14bfffff`, launchers `107a2541816a`. A1 and A2 passed (TASK_T046, entry 866).
- **A3, the tree commands** (F11 to F17, F22, F25 of the plan), on their own scratch trees with **invented results**
  (the fixtures' seeded generator and real 17-column ledgers; never a real draw), each tree with **its own Python**,
  built by its own two scripts: `Make_Installable.bat`, `Install.bat` (and `--show`), `Create_Tree.bat` QA and PROD,
  `Copy_From_PROD.bat` software, data and both into QA and data into DEV, `Retire.bat`, `Backup.bat`, `Restore.bat` of
  QA and of PROD, `Who_Uses.bat`, `diagnose.py` once, and the remedies of the manual's section 9 ("When the results
  updater says the results files do not agree") as they are written. Before each copy the trees are made to differ, so
  that the copy must replace something; after it a program shows, part by part and byte by byte, that the parts the
  scope names are now PROD's, that the other parts named at that step are the destination's own, and that PROD is
  unchanged. (A job remakes reports and records and may set flags, so only the parts named are claimed.) **The
  retirement's claim is bounded [T47-C01]:** the three trees here share the same last draws, so this run cannot tell
  each tree's own next draw from a common one. That each tree retires from its own next draw rests on the suite's
  `test_a_method_is_retired_in_every_tree_that_has_it_from_that_trees_own_next_draw_after_a_backup_of_each`
  (`tests/test_research_tree_moves.py`; QA two draws ahead of DEV), which passed on Windows in TASK_T046. This task
  shows Retire.bat writing each flag at the last draw + 1 and changing no line, and each job dropping only what lies
  from there on.
- **A4, the two throwaway trees for phase C** (the owner's own runs of the results updater, later, on his word): the
  "empty" set (DEV's pinned software, its own settings and Python, and nothing else) and the "behind" set (the same,
  with each game's real accepted results copied from the real DEV tree by reading and cut at its last draw dated before
  1 June 2026, with a test ledger of one INIT line marked as made for this test). **Both are left in place for phase
  C.**

**What the scratch runs compute is a rehearsal, not a result of the project.**

**What it does not do.** **Never the results updater, in any form, not even `--help`** (rule 7(a)); every research job
is started with `--no-update`, and the commands that run a tree's job start it with `--no-update` themselves. A4 only
prepares the trees: the owner alone runs the updater in them, in phase C. No lottery website, and no network but the
package downloads of the trees' own environment scripts (section 2A item 7(a)). Nothing is written in the real DEV tree
or the repository (only this task's report is committed). **What the task reads in the real DEV tree:** its committed
software (by `git ls-files`; checked by Git's status and by the four fingerprints) and, at step 59, by reading, its two
pairs in `source_data` (section 2A item 3); steps 4 and 61 compare the names, sizes and modification times of what lies
there (TASK_T042's reviewed check). It never reads its lock, another record or its `ENVIRONMENT.ini`. The real QA and
PROD trees and their drives are never named. No draw's drawn numbers, forecast or score is printed or reported: counts,
draw numbers, dates and SHA-256s only. **The runner never ends a process, never presses Ctrl+C and never removes a
lock** (rulebook 2A item 6); the commands start and end their own workers.

**Until phase B, nothing is run in the real DEV tree** (its software is already the new build).

**Faults planted on purpose, and the one planted refusal.** Steps 39, 46 and 47 cut a ledger's last line short in a
scratch tree, as an update stopped while writing it would leave it; this task's program shows the fault and, after the
manual's remedy, that it is gone. **No research, report or update command is launched to consume a damaged pair.** The
recovery commands (`Backup.bat`, `Copy_From_PROD.bat` from a sound PROD, `Restore.bat`) run against the damaged tree and
are expected to succeed: they back it up as it is or replace its pair, and never accept the damaged one. The copy into
QA or DEV re-seeds that tree from PROD; it is not a rollback to the tree's own earlier state. The one refusal planted on
purpose is at step 43, of the second kind the rulebook allows (section 2A item 5 (ii)): a launcher in a tree set aside
by a restore, whose folder name no longer ends with its role.

**Programs.** The scratch trees' own launchers, each with its tree's own Python; `diagnose.py` with the scratch DEV
tree's own Python; and, with DEV's Python as the interpreter only (section 2A item 7(b), `-I -B`, every working folder,
`TMP`, `TEMP` and output under the scratch folder): `inbox\REHEARSAL_HELPER.py` (unchanged since TASK_T046),
`inbox\TASK_T035_gate.py` (its `environment` command only), `inbox\TASK_T042_gate.py` (its `outside-snapshot` and
`outside-compare` only) and this task's program, **`inbox\TASK_T047_gate.py`** (new; read by the reviewer; tried in the
cloud on this build with the same sequence). Its docstring says what each command does.

**Before the owner starts this task (the owner, not the runner):** `git pull --ff-only` in the main repository; a new
Claude Code conversation in VS Code; nothing of the project running, and nothing run in DEV (as since the pull of 8
December); drive D: with at least 10 GB free; the PC online (the seven environments download their packages, the first
in full, the others mostly from the task's own cache). The starting words: `Do inbox\TASK_T047.md`. **About 1 to 1.5
hours, most of it the seven environments; no answer is asked of the owner.** The times are estimates.

**Stopping.** The owner may stop or shut down his PC at any moment, by his own act; telling the runner `STOP` ends no
process (the running command goes on to its end) and only stops the runner starting anything more. Any stop of any kind
is a STOP of the task (rule 10): nothing is run again, restarted, retried, cleaned up or unlocked until the web chat has
looked; if the PC stayed on, the runner goes to the report (step 62). (No heat monitoring: the owner's decision of entry
867.)

**The long steps** (the environments: 7, 12, 15, 44, 49, 55, 58). Each command may outlast the ten minutes a command may
run in the foreground: the runner starts that same command, unchanged, in the background and waits for it to end. It
never ends it, and starts nothing else of this task while it runs.

## Owner options

- None.

## Paths

| Name | Full path |
|---|---|
| MAIN (the main repository) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality` |
| DPY (the real DEV tree's Python, as the interpreter only; 2A item 7(b)) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe` |
| HELPER, GATE35, GATE42, GATE47 (read only) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\` `REHEARSAL_HELPER.py`, `TASK_T035_gate.py`, `TASK_T042_gate.py`, `TASK_T047_gate.py` |
| SCRATCH (this task's folder, new) | `D:\DELETE_ME\a_p_r_i_r\T047` (`tmp` every command's `TMP` and `TEMP`; `tmp_env` and `pip_cache` the environment scripts'; `kept` the outputs kept) |
| A3's scratch trees and their backups | `D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV`, `...\A3\s_QA`, `...\A3\s_PROD`; `...\A3\backups\DEV`, `...\QA`, `...\PROD` |
| A4's two trees, for phase C (role DEV each) | `D:\DELETE_ME\a_p_r_i_r\T047\C_empty\c_DEV` and `D:\DELETE_ME\a_p_r_i_r\T047\C_behind\c_DEV` (each with its own `backups`; the QA and PROD places their settings name are never made) |

**The methods named.** M1 `E_002/RECUR_MEDIAN_ALL_V1` (changed and installed), M2 `E_001/FULL_HISTORY_RAW_COUNTS_V1`
(changed and not flagged again), MR `E_002/RECUR_MEAN_LAST8_V1` (retired). **The parts** that the program compares
(`snapshot`, `compare`): `software` (`src` but its flags, and the launchers, environment scripts and manual at the
root), `flags` (`IN_PLACE_SINCE`, `I_AM_RETIRED`), `installable` (`I_AM_INSTALLABLE`, DEV's alone), `source_data`,
`science` (`results\research` but its reports), `reports` (made again by every job: their made-at marks), `settings`,
`records` (the lock apart), `other` (`transitory_data` among it, where the environment scripts keep their package
lists). **The snapshot's scope [T47-B01]:** every file of the tree but its `.venv`, Python's caches and
`records\TREE.lock` (looked for apart, by `no-lock`), as a backup takes them; a folder that cannot be listed stops it
(and `no-lock`) with a fault, as it stops a backup, never a silent omission. "ALL" below is
`software,flags,installable,source_data,science,reports,settings,records,other`.

Run each command in Git Bash exactly as written, starting from MAIN. **One command at a time:** in a step with more than
one command, check each one's `EXIT` line and expected lines before the next; if one is not as expected, the step's
later commands are not run. **The exit code of a command is the one its `EXIT` line prints** (the program's own, taken
before any `tail`); a missing `EXIT` line or a missing expected line is a STOP. **The exceptions:** the read-only Git
commands of steps 1 and 61, whose expected output is as given there. Paths in expected lines are the scratch paths
above; `<time>` stands for a date and time and `<n>` for a number. **These lines are a STOP at any step:** a line
beginning `STOP:`, `REFUSED` (but at step 43), `THE JOB STOPPED`, `THE RUN STOPPED`, `THE TREE WAS NOT CREATED`, `THE
COPY DID NOT FINISH`, `A STOP is a STOP` or `WARNING`; the lines `IDENTITY: DIFFERENT`, `SETTINGS CHECK: FAIL`,
`COMPARE: NOT AS EXPECTED`, `RETIREMENT CHECK: FAIL`, `PAIRS: NOT AS EXPECTED`, `NO LOCK: FAIL`, `FRESH CHECK: FAIL`,
`FLAG CHECK: FAIL`, `OUTSIDE: CHANGED`; any exit code but 0 (but at step 43). **Every research job, a tree's own or one
a command starts, must print `About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)`** [T47-C03]: a
job without that line is a STOP. On a STOP: leave the scratch folder exactly as it is, run nothing more, and go to step
62 (the report). Nothing is run again.

- **What goes into the report:** every step's command, exit code and whole output, exactly as printed, but for the
  environment scripts' own output (the lines `tail` and `grep` show; the whole logs stay in `kept`). The report does not
  claim that every warning of an environment script was seen beyond what `grep` shows. The files stay in the scratch
  folder.

## Steps

### Before anything: the repository, the scratch folder, the pinned software

**1. The rulebook in force, the repository's state, and the files that must be as reviewed.**
```
grep -c "^\*\*Version:\*\* v0.10" CLAUDE_CODE_WORKING_FOLDER_TREE/CLAUDE.md
git rev-parse HEAD
git status --short --untracked-files=all -- a_p_r_i_r_DEV CLAUDE_CODE_WORKING_FOLDER_TREE/inbox
git rev-parse HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/REHEARSAL_HELPER.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T035_gate.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T042_gate.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T047_gate.py
git log --format=%H -1 -- a_p_r_i_r_DEV
```
Expected: `1`; one commit hash (record it); no output from `git status`; then these four lines, in this order:
`cff66cf905ced8e8ecc011a8b870c1d39ef00b58` (the helper, unchanged); `9b7dfc9dcb1631d23c0b416564a8b0e3fc985de0`
(TASK_T035's program, unchanged); `40cad7c5a9c31e1f98e6a2a7f4fef330642a9a74` (TASK_T042's program, unchanged);
`1df05728a3fe5f39a9010a6ad4a49ac4a9356c58` (this task's program, r1, as the reviewer read it); then
`14bfffffdc347361dab6af91c64ce9a090227033` (the living system as RAT-158 with entries 858 and 865). Anything else: STOP.

**2. The scratch folder is an ordinary folder on D:, and this task's folder is new.**
```
cd "D:/DELETE_ME" && TMP='D:\DELETE_ME' TEMP='D:\DELETE_ME' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" check-scratch "D:\DELETE_ME\a_p_r_i_r\T047"; echo "EXIT $?"
```
Expected: `SCRATCH CHECK PASS`; `EXIT 0`.

**3. This task's working folders; then DEV's Python, this PC's processors and the free space.**
```
mkdir -p "D:/DELETE_ME/a_p_r_i_r/T047/tmp" "D:/DELETE_ME/a_p_r_i_r/T047/tmp_env" "D:/DELETE_ME/a_p_r_i_r/T047/pip_cache" "D:/DELETE_ME/a_p_r_i_r/T047/kept" "D:/DELETE_ME/a_p_r_i_r/T047/A3" "D:/DELETE_ME/a_p_r_i_r/T047/C_empty" "D:/DELETE_ME/a_p_r_i_r/T047/C_behind"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" environment --need-workers 2 --need-gb 10; echo "EXIT $?"
```
Expected: `EXIT 0`; then the Python and package lines, `processors: 24 (usable by this Python: 24; at least 2 needed)`,
`free space ...: <g> GB (at least 10 GB needed)`, `ENVIRONMENT PASS`, `EXIT 0`.

**4. Before anything else: the details of the real DEV tree's files that the task may read (names, sizes and
modification times only; no file opened).**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T042_gate.py" outside-snapshot "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV" "D:\DELETE_ME\a_p_r_i_r\T047\kept\outside_before.json"; echo "EXIT $?"
```
Expected: `the real DEV tree, read only: source_data <n> files; results/research <n> files; method flags <n>; job log
present; REPORT_SETTINGS.ini absent`; `snapshot kept: ...`; `SNAPSHOT MADE`; `EXIT 0`.

**5. A3's scratch DEV tree: DEV's committed files, keeping the method families E_001 and E_002 (as TASK_T030); its four
full fingerprints.**
```
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git ls-files a_p_r_i_r_DEV > "D:/DELETE_ME/a_p_r_i_r/T047/kept/files.txt"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" copy-dev "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" "D:\DELETE_ME\a_p_r_i_r\T047\kept\files.txt" "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV" --families E_001,E_002; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" identity "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV"; echo "EXIT $?"
```
Expected: `EXIT 0`; `files listed: 487; copied and read back: <n>; families kept: ['E_001', 'E_002']`, `COPY PASS`,
`EXIT 0`; then four lines `<name>: <64 hexadecimal characters> (as expected)` for `engine` (`0938c84ea0ed...`),
`reporting` (`db980cca4beb...`), `updater` (`cfed122a9c44...`) and `launchers` (`107a2541816a...`), `IDENTITY: PASS`,
`EXIT 0`.

### A3: three scratch trees, each with its own Python

**6. The scratch DEV tree's settings: role DEV, every path under the scratch folder (no `workers` line: the default,
two).**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" settings "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV" DEV; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" settings "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV" DEV; echo "EXIT $?"
```
Expected: the settings printed, with `role = DEV`, `tree_root = D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV`, `...\s_QA`,
`...\s_PROD` and `backup_root = D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\DEV`, `...\QA`, `...\PROD`; `every path above
lies under D:\DELETE_ME`; `SETTINGS PASS`; `EXIT 0`; then the same role and six paths as read back, `every path above
lies under D:\DELETE_ME`, **`SETTINGS CHECK: PASS`**, `EXIT 0`.

**7. (long) The scratch DEV tree's own Python, by its own two scripts.**
```
( unset VIRTUAL_ENV; TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' PIP_CACHE_DIR='D:\DELETE_ME\a_p_r_i_r\T047\pip_cache' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/create_venv.bat" > "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_DEV_1.txt" 2>&1 ); echo "EXIT $?"; tail -n 2 "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_DEV_1.txt"
( unset VIRTUAL_ENV; TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' PIP_CACHE_DIR='D:\DELETE_ME\a_p_r_i_r\T047\pip_cache' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/install_upgrade_dependencies_into_venv.bat" INSTALL > "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_DEV_2.txt" 2>&1 ); echo "EXIT $?"; tail -n 2 "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_DEV_2.txt"
grep -n -i -E "warn|error" "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_DEV_1.txt" "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_DEV_2.txt"; rc=$?; if [ "$rc" -eq 1 ]; then echo "no line with warn or error"; rc=0; fi; echo "EXIT $rc"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" packages "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV"; echo "EXIT $?"
```
Expected: for each script `EXIT 0`; the first script's last line says the environment was made and checked, and the
second's last lines include `[DEPS] SUCCESS. ...`. Then the lines of either log with "warn" or "error" in them, or `no
line with warn or error`, then `EXIT 0` (grep's 0, lines found, and its 1, none found, both give `EXIT 0`; a grep that
cannot read a log gives its own code, above 1, and is a STOP). The lines found are not a STOP (the scripts' exit codes
and `SUCCESS` decide); they go into the report under Observations, as printed, with the environment's name, an expected
notice of a package upgraded or changed kept apart from anything else. Then, by the tree's own Python [T47-C03]: `Python
<version> at <the tree's .venv>`, `distributions: <n>; SHA-256 of their sorted name==version list <...>`, the versions
of numpy, scipy, pandas, xlsxwriter, psutil and pywin32, `the environment script's package list: environment_<time>.txt,
SHA-256 <...>`, `ENVIRONMENT RECORDED`, `EXIT 0`. The environments are built from the packages current on the day: they
are not claimed to equal DEV's.

**8. Invented results for both games (a seeded generator; no real draw), by the tree's own Python.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" invented "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV" 115; echo "EXIT $?"
```
Expected: `POWERBALL: invented results through draw 1259`, `OZLOTTO: invented results through draw 1589`, `INVENTED
RESULTS WRITTEN`, `EXIT 0`.

**9. The scratch DEV tree's first research job.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/Run_Research.bat" --no-update; echo "EXIT $?"
```
Expected: `RESEARCH JOB - START - <time> - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV`; `About to work:
POWERBALL, OZLOTTO (results updater left out: --no-update)`; `POWERBALL: finished. Results on file through draw 1259;
written: 155 forecasts, 151 scores, ...` and the same for `OZLOTTO` through draw 1589; `Backup made:
...\DEV_<time>_after_job.zip`; the last line `The job finished.`; `EXIT 0`.

**10. Make_Installable for every method and the infrastructure: the flag is made before Create_Tree.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/Make_Installable.bat" ALL INFRA; echo "EXIT $?"
```
Expected: `already flagged, unchanged: E_001/FULL_HISTORY_RAW_COUNTS_V1 (fingerprint b86315c8ce9e...)`, and the same for
`E_002/RECUR_MEAN_ALL_V1 (... 6214b45fbcab...)`, `E_002/RECUR_MEAN_LAST8_V1 (... 4a9cec6cb75c...)` and
`E_002/RECUR_MEDIAN_ALL_V1 (... 6be9053a6c02...)`; `flagged: the infrastructure (engine 0938c84ea0ed..., updater
cfed122a9c44..., launchers 107a2541816a...)`; `Done.`; `EXIT 0`.

**11. Create_Tree QA, and its settings file checked before anything runs against it (2A item 5).**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/Create_Tree.bat" QA; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" settings "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA" QA; echo "EXIT $?"
```
Expected: `CREATE the QA tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA, from DEV (...)`; `  copied: the infrastructure and
4 methods (76 files), and DEV's accepted results (4 files). The settings file was written last.`; a line beginning `The
QA tree is created.`; `EXIT 0`; then `role = QA`, the same six paths as step 6, **`SETTINGS CHECK: PASS`**, `EXIT 0`.

**12. (long) The QA tree's own Python.**
```
( unset VIRTUAL_ENV; TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' PIP_CACHE_DIR='D:\DELETE_ME\a_p_r_i_r\T047\pip_cache' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_QA/create_venv.bat" > "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_QA_1.txt" 2>&1 ); echo "EXIT $?"; tail -n 2 "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_QA_1.txt"
( unset VIRTUAL_ENV; TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' PIP_CACHE_DIR='D:\DELETE_ME\a_p_r_i_r\T047\pip_cache' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_QA/install_upgrade_dependencies_into_venv.bat" INSTALL > "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_QA_2.txt" 2>&1 ); echo "EXIT $?"; tail -n 2 "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_QA_2.txt"
grep -n -i -E "warn|error" "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_QA_1.txt" "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_QA_2.txt"; rc=$?; if [ "$rc" -eq 1 ]; then echo "no line with warn or error"; rc=0; fi; echo "EXIT $rc"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" packages "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA"; echo "EXIT $?"
```
Expected: for each script `EXIT 0`; the first script's last line says the environment was made and checked, and the
second's last lines include `[DEPS] SUCCESS. ...`. Then the lines of either log with "warn" or "error" in them, or `no
line with warn or error`, then `EXIT 0` (grep's 0, lines found, and its 1, none found, both give `EXIT 0`; a grep that
cannot read a log gives its own code, above 1, and is a STOP). The lines found are not a STOP (the scripts' exit codes
and `SUCCESS` decide); they go into the report under Observations, as printed, with the environment's name, an expected
notice of a package upgraded or changed kept apart from anything else. Then, by the tree's own Python [T47-C03]: `Python
<version> at <the tree's .venv>`, `distributions: <n>; SHA-256 of their sorted name==version list <...>`, the versions
of numpy, scipy, pandas, xlsxwriter, psutil and pywin32, `the environment script's package list: environment_<time>.txt,
SHA-256 <...>`, `ENVIRONMENT RECORDED`, `EXIT 0`. The environments are built from the packages current on the day: they
are not claimed to equal DEV's.

**13. The QA tree's first research job.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_QA/Run_Research.bat" --no-update; echo "EXIT $?"
```
Expected: `... the QA tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA`; the same two `finished.` lines as step 9 (155
forecasts, 151 scores in each game); the last line `The job finished.`; `EXIT 0`.

**14. Create_Tree PROD, and its settings file checked.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/Create_Tree.bat" PROD; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" settings "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD" PROD; echo "EXIT $?"
```
Expected: as step 11 for PROD (`... 4 methods (76 files) ...`); then `role = PROD`, the same six paths,
**`SETTINGS CHECK: PASS`**, `EXIT 0`.

**15. (long) The PROD tree's own Python.**
```
( unset VIRTUAL_ENV; TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' PIP_CACHE_DIR='D:\DELETE_ME\a_p_r_i_r\T047\pip_cache' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_PROD/create_venv.bat" > "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_PROD_1.txt" 2>&1 ); echo "EXIT $?"; tail -n 2 "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_PROD_1.txt"
( unset VIRTUAL_ENV; TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' PIP_CACHE_DIR='D:\DELETE_ME\a_p_r_i_r\T047\pip_cache' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_PROD/install_upgrade_dependencies_into_venv.bat" INSTALL > "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_PROD_2.txt" 2>&1 ); echo "EXIT $?"; tail -n 2 "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_PROD_2.txt"
grep -n -i -E "warn|error" "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_PROD_1.txt" "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_PROD_2.txt"; rc=$?; if [ "$rc" -eq 1 ]; then echo "no line with warn or error"; rc=0; fi; echo "EXIT $rc"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" packages "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD"; echo "EXIT $?"
```
Expected: for each script `EXIT 0`; the first script's last line says the environment was made and checked, and the
second's last lines include `[DEPS] SUCCESS. ...`. Then the lines of either log with "warn" or "error" in them, or `no
line with warn or error`, then `EXIT 0` (grep's 0, lines found, and its 1, none found, both give `EXIT 0`; a grep that
cannot read a log gives its own code, above 1, and is a STOP). The lines found are not a STOP (the scripts' exit codes
and `SUCCESS` decide); they go into the report under Observations, as printed, with the environment's name, an expected
notice of a package upgraded or changed kept apart from anything else. Then, by the tree's own Python [T47-C03]: `Python
<version> at <the tree's .venv>`, `distributions: <n>; SHA-256 of their sorted name==version list <...>`, the versions
of numpy, scipy, pandas, xlsxwriter, psutil and pywin32, `the environment script's package list: environment_<time>.txt,
SHA-256 <...>`, `ENVIRONMENT RECORDED`, `EXIT 0`. The environments are built from the packages current on the day: they
are not claimed to equal DEV's.

**16. The PROD tree's first research job.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_PROD/Run_Research.bat" --no-update; echo "EXIT $?"
```
Expected: as step 13 for the PROD tree; `EXIT 0`.

### F11: an install (as TASK_T030 and TASK_T038, now on this build)

**17. A change to M1 in the scratch DEV tree, and its flag.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" plant-edit "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV\src\methods\E_002\RECUR_MEDIAN_ALL_V1\method.py"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/Make_Installable.bat" E_002/RECUR_MEDIAN_ALL_V1; echo "EXIT $?"
```
Expected: a line with the SHA-256 before and after, `EDIT PLANTED`, `EXIT 0`; then `flagged: E_002/RECUR_MEDIAN_ALL_V1
(fingerprint <12 hexadecimal characters>...)`, `Done.`, `EXIT 0`.

**18. Install QA --show: the plan, and nothing changed.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/Install.bat" QA --show; echo "EXIT $?"
```
Expected, exactly: `INSTALL from DEV (D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV) into the QA tree
(D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA):`, `  replace: E_002/RECUR_MEDIAN_ALL_V1 (its results in the QA tree are made
again)`, `--show: nothing was changed.`; `EXIT 0`.

**19. Install QA: the backup, the copy, the QA tree's own job under the lock the install holds; then no lock left.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/Install.bat" QA; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" no-lock "D:\DELETE_ME\a_p_r_i_r\T047\A3"; echo "EXIT $?"
```
Expected: the two lines of step 18 but `--show`; `Backup made of the QA tree: ...\QA_<time>_before_install.zip`;
`Installed into the QA tree: 0 infrastructure files, 1 methods.`; the QA job's lines, with `written: 13 forecasts, 12
scores` in each game and `The job finished.`; the last line `Install finished: the QA tree has the software and its
results are up to date with it.`; `EXIT 0`. Then `locks in ...: []`, **`NO LOCK: PASS`**, `EXIT 0`.

**20. Install QA again: nothing to install.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/Install.bat" QA; echo "EXIT $?"
```
Expected, exactly: `INSTALL from DEV (...) into the QA tree (D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA):`, `  Nothing to
install: the QA tree already has every part that is flagged in DEV.`; `EXIT 0`.

**21. A method changed in DEV and not flagged again is not installed (M2).**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" plant-edit "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV\src\methods\E_001\FULL_HISTORY_RAW_COUNTS_V1\method.py"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/Install.bat" PROD --show; echo "EXIT $?"
```
Expected: `EDIT PLANTED`, `EXIT 0`; then, exactly: `INSTALL from DEV (...) into the PROD tree
(D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD):`, `  replace: E_002/RECUR_MEDIAN_ALL_V1 (its results in the PROD tree are made
again)`, `  NOT INSTALLED: E_001/FULL_HISTORY_RAW_COUNTS_V1: in DEV it is flagged, but its flag is older than its files;
Make_Installable.bat makes the flag.`, `--show: nothing was changed.`; `EXIT 0`. (Nothing is installed into PROD in this
task.)

### F16: Copy_From_PROD, each copy after the trees are made to differ

**22. PROD moves on: five more invented draws in the PROD tree (written by the scratch DEV tree's fixtures), and its
job.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" invented "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV" "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD" 120; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_PROD/Run_Research.bat" --no-update; echo "EXIT $?"
```
Expected: `POWERBALL: invented results through draw 1264`, `OZLOTTO: invented results through draw 1594`, `INVENTED
RESULTS WRITTEN`, `EXIT 0`; then the PROD job with `written: 20 forecasts, 20 scores` in each game, through draws 1264
and 1594, and `The job finished.`; `EXIT 0`.

**23. Before the software copy: QA and PROD differ in software (M1, step 19) and in accepted results (step 22).**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" snapshot "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA" "D:\DELETE_ME\a_p_r_i_r\T047\kept\qa0.json"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" snapshot "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD" "D:\DELETE_ME\a_p_r_i_r\T047\kept\prod0.json"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" compare "D:\DELETE_ME\a_p_r_i_r\T047\kept\qa0.json" "D:\DELETE_ME\a_p_r_i_r\T047\kept\prod0.json" software,source_data --expect differs; echo "EXIT $?"
```
Expected: two snapshot lines (`... lock absent; own Python yes`), `SNAPSHOT KEPT: ...`, `EXIT 0` each; then `software:
differs (1 paths, the first: ['src/methods/E_002/RECUR_MEDIAN_ALL_V1/method.py']) ...`, `source_data: differs (4 paths,
...) ...`, **`COMPARE: AS EXPECTED`**, `EXIT 0`.

**24. Copy_From_PROD software QA.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/Copy_From_PROD.bat" software QA; echo "EXIT $?"
```
Expected: `COPY FROM PROD (D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD) into the QA tree
(D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA): software.`; `Backup made of the QA tree:
...\QA_<time>_before_copy_from_PROD.zip`; `  software: the QA tree's src folder and launchers are now PROD's.`; the QA
job's lines (through draws 1259 and 1589, its own results) and `The job finished.`; the last line `Copy finished: the QA
tree's results are up to date with what it now holds.`; `EXIT 0`.

**25. After it: QA's software and flags are PROD's; its accepted results and settings its own; PROD unchanged; no
lock.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" snapshot "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA" "D:\DELETE_ME\a_p_r_i_r\T047\kept\qa1.json"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" snapshot "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD" "D:\DELETE_ME\a_p_r_i_r\T047\kept\prod1.json"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" compare "D:\DELETE_ME\a_p_r_i_r\T047\kept\qa1.json" "D:\DELETE_ME\a_p_r_i_r\T047\kept\prod1.json" software,flags --expect same; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" compare "D:\DELETE_ME\a_p_r_i_r\T047\kept\qa0.json" "D:\DELETE_ME\a_p_r_i_r\T047\kept\qa1.json" source_data,settings --expect same; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" compare "D:\DELETE_ME\a_p_r_i_r\T047\kept\prod0.json" "D:\DELETE_ME\a_p_r_i_r\T047\kept\prod1.json" software,flags,installable,source_data,science,reports,settings,records,other --expect same; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" no-lock "D:\DELETE_ME\a_p_r_i_r\T047\A3"; echo "EXIT $?"
```
Expected: the two snapshots kept; then three comparisons, each with every part named `same` and **`COMPARE: AS
EXPECTED`**, `EXIT 0`; then **`NO LOCK: PASS`**, `EXIT 0`.

**26. Before the data copy: QA's accepted results and science differ from PROD's; then Copy_From_PROD data QA.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" compare "D:\DELETE_ME\a_p_r_i_r\T047\kept\qa1.json" "D:\DELETE_ME\a_p_r_i_r\T047\kept\prod1.json" source_data,science --expect differs; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/Copy_From_PROD.bat" data QA; echo "EXIT $?"
```
Expected: both parts `differs`, **`COMPARE: AS EXPECTED`**, `EXIT 0`; then `COPY FROM PROD (...) into the QA tree (...):
data.`; `Backup made of the QA tree: ...\QA_<time>_before_copy_from_PROD.zip`; `  data: 4 files of accepted results and
<n> files of computed results are now PROD's.`; the QA job, through draws 1264 and 1594, with `written: 0 forecasts, 0
scores` in each game (the same software and data: nothing to compute) and `The job finished.`; `Copy finished: ...`;
`EXIT 0`.

**27. After it: QA's accepted results and science are PROD's; its software, flags and settings its own; PROD unchanged;
no lock.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" snapshot "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA" "D:\DELETE_ME\a_p_r_i_r\T047\kept\qa2.json"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" snapshot "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD" "D:\DELETE_ME\a_p_r_i_r\T047\kept\prod2.json"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" compare "D:\DELETE_ME\a_p_r_i_r\T047\kept\qa2.json" "D:\DELETE_ME\a_p_r_i_r\T047\kept\prod2.json" source_data,science --expect same; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" compare "D:\DELETE_ME\a_p_r_i_r\T047\kept\qa1.json" "D:\DELETE_ME\a_p_r_i_r\T047\kept\qa2.json" software,flags,settings --expect same; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" compare "D:\DELETE_ME\a_p_r_i_r\T047\kept\prod1.json" "D:\DELETE_ME\a_p_r_i_r\T047\kept\prod2.json" software,flags,installable,source_data,science,reports,settings,records,other --expect same; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" no-lock "D:\DELETE_ME\a_p_r_i_r\T047\A3"; echo "EXIT $?"
```
Expected: as step 25 (three comparisons, every part `same`, `COMPARE: AS EXPECTED`; `NO LOCK: PASS`). (The reports are
made again by every job, so they are compared only where no job ran between, as for PROD.)

**28. QA made to differ in both: M1 installed again (QA has PROD's M1 since step 24), and three more invented draws in
QA, with its job.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/Install.bat" QA; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" invented "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV" "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA" 123; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_QA/Run_Research.bat" --no-update; echo "EXIT $?"
```
Expected: `  replace: E_002/RECUR_MEDIAN_ALL_V1 ...`, `  NOT INSTALLED: E_001/FULL_HISTORY_RAW_COUNTS_V1: ...`, `Backup
made of the QA tree: ...before_install.zip`, `Installed into the QA tree: 0 infrastructure files, 1 methods.`, the QA
job and `Install finished: ...`; `EXIT 0`; then `... through draw 1267`, `... through draw 1597`, `INVENTED RESULTS
WRITTEN`, `EXIT 0`; then the QA job through draws 1267 and 1597, `The job finished.`, `EXIT 0`.

**29. Before the copy of both: QA differs from PROD in software, accepted results and science; then Copy_From_PROD both
QA.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" snapshot "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA" "D:\DELETE_ME\a_p_r_i_r\T047\kept\qa3.json"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" compare "D:\DELETE_ME\a_p_r_i_r\T047\kept\qa3.json" "D:\DELETE_ME\a_p_r_i_r\T047\kept\prod2.json" software,source_data,science --expect differs; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/Copy_From_PROD.bat" both QA; echo "EXIT $?"
```
Expected: the snapshot kept; the three parts `differs`, **`COMPARE: AS EXPECTED`**, `EXIT 0`; then `COPY FROM PROD (...)
into the QA tree (...): both.`; `Backup made of the QA tree: ...before_copy_from_PROD.zip`; `  software: ...`; `  data:
4 files of accepted results and <n> files of computed results are now PROD's.`; the QA job through draws 1264 and 1594
with `written: 0 forecasts, 0 scores` in each game; `Copy finished: ...`; `EXIT 0`.

**30. After it: QA is PROD's twin in software, flags, accepted results and science; its settings its own; PROD
unchanged; no lock.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" snapshot "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA" "D:\DELETE_ME\a_p_r_i_r\T047\kept\qa4.json"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" snapshot "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD" "D:\DELETE_ME\a_p_r_i_r\T047\kept\prod3.json"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" compare "D:\DELETE_ME\a_p_r_i_r\T047\kept\qa4.json" "D:\DELETE_ME\a_p_r_i_r\T047\kept\prod3.json" software,flags,source_data,science --expect same; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" compare "D:\DELETE_ME\a_p_r_i_r\T047\kept\qa3.json" "D:\DELETE_ME\a_p_r_i_r\T047\kept\qa4.json" settings --expect same; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" compare "D:\DELETE_ME\a_p_r_i_r\T047\kept\prod2.json" "D:\DELETE_ME\a_p_r_i_r\T047\kept\prod3.json" software,flags,installable,source_data,science,reports,settings,records,other --expect same; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" no-lock "D:\DELETE_ME\a_p_r_i_r\T047\A3"; echo "EXIT $?"
```
Expected: as step 25.

**31. Before the copy into DEV: DEV's accepted results differ from PROD's; then Copy_From_PROD data DEV.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" snapshot "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV" "D:\DELETE_ME\a_p_r_i_r\T047\kept\dev0.json"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" compare "D:\DELETE_ME\a_p_r_i_r\T047\kept\dev0.json" "D:\DELETE_ME\a_p_r_i_r\T047\kept\prod3.json" source_data --expect differs; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/Copy_From_PROD.bat" data DEV; echo "EXIT $?"
```
Expected: the snapshot kept (`... installable 5; ...`); `source_data: differs ...`, **`COMPARE: AS EXPECTED`**, `EXIT
0`; then `COPY FROM PROD (...) into the DEV tree (D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV): data.`; `Backup made of the DEV
tree: ...\DEV_<time>_before_copy_from_PROD.zip`; `  data: 4 files of accepted results and <n> files of computed results
are now PROD's.`; the DEV job through draws 1264 and 1594, rebuilding M1 and M2 (`REBUILD: ...: its stored results were
made by other files than the method has now`: DEV's own changed software) and `The job finished.`; `Copy finished: ...`;
`EXIT 0`.

**32. After it: DEV's accepted results are PROD's; its software, its flags I_AM_INSTALLABLE, its settings and its other
files its own; PROD unchanged; no lock.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" snapshot "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV" "D:\DELETE_ME\a_p_r_i_r\T047\kept\dev1.json"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" snapshot "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD" "D:\DELETE_ME\a_p_r_i_r\T047\kept\prod4.json"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" compare "D:\DELETE_ME\a_p_r_i_r\T047\kept\dev1.json" "D:\DELETE_ME\a_p_r_i_r\T047\kept\prod4.json" source_data --expect same; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" compare "D:\DELETE_ME\a_p_r_i_r\T047\kept\dev0.json" "D:\DELETE_ME\a_p_r_i_r\T047\kept\dev1.json" software,installable,settings,other --expect same; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" compare "D:\DELETE_ME\a_p_r_i_r\T047\kept\prod3.json" "D:\DELETE_ME\a_p_r_i_r\T047\kept\prod4.json" software,flags,installable,source_data,science,reports,settings,records,other --expect same; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" no-lock "D:\DELETE_ME\a_p_r_i_r\T047\A3"; echo "EXIT $?"
```
Expected: as step 25. (DEV's `IN_PLACE_SINCE` flags of M1 and M2 are its own job's to set, so `flags` is not compared
here.)

### F15: Retire, applied by each tree's job from its own next draw

**33. MR's forecast and score lines in the three trees, kept; then Retire.bat.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" method-files "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV" E_002/RECUR_MEAN_LAST8_V1 "D:\DELETE_ME\a_p_r_i_r\T047\kept\mr_DEV_0.json"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" method-files "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA" E_002/RECUR_MEAN_LAST8_V1 "D:\DELETE_ME\a_p_r_i_r\T047\kept\mr_QA_0.json"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" method-files "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD" E_002/RECUR_MEAN_LAST8_V1 "D:\DELETE_ME\a_p_r_i_r\T047\kept\mr_PROD_0.json"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/Retire.bat" E_002/RECUR_MEAN_LAST8_V1 rehearsal of a retirement; echo "EXIT $?"
```
Expected, for each tree: `POWERBALL: E_002/RECUR_MEAN_LAST8_V1: <n> forecast lines, <n> score lines; last draw on file
1264; not retired`, the same for `OZLOTTO` (1594), `METHOD FILES KEPT: ...`, `EXIT 0`. Then three lines `Backup made of
the DEV tree: ...\DEV_<time>_before_retire.zip` (then QA, then PROD); three lines `  DEV: E_002/RECUR_MEAN_LAST8_V1 is
retired from POWERBALL draw 1265, OZLOTTO draw 1595. ...` (then `  QA:`, `  PROD:`, the same draws: each tree's own next
draw); the last line beginning `Retired: E_002/RECUR_MEAN_LAST8_V1 (rehearsal of a retirement).`; `EXIT 0`.

**34. Each tree's flag, and Retire.bat itself changed no forecast or score line [T47-C01].**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" method-files "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV" E_002/RECUR_MEAN_LAST8_V1 "D:\DELETE_ME\a_p_r_i_r\T047\kept\mr_DEV_1.json"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" method-files "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA" E_002/RECUR_MEAN_LAST8_V1 "D:\DELETE_ME\a_p_r_i_r\T047\kept\mr_QA_1.json"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" method-files "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD" E_002/RECUR_MEAN_LAST8_V1 "D:\DELETE_ME\a_p_r_i_r\T047\kept\mr_PROD_1.json"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" flagged "D:\DELETE_ME\a_p_r_i_r\T047\kept\mr_DEV_0.json" "D:\DELETE_ME\a_p_r_i_r\T047\kept\mr_DEV_1.json"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" flagged "D:\DELETE_ME\a_p_r_i_r\T047\kept\mr_QA_0.json" "D:\DELETE_ME\a_p_r_i_r\T047\kept\mr_QA_1.json"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" flagged "D:\DELETE_ME\a_p_r_i_r\T047\kept\mr_PROD_0.json" "D:\DELETE_ME\a_p_r_i_r\T047\kept\mr_PROD_1.json"; echo "EXIT $?"
```
Expected, for each tree: the same counts as step 33, `last draw on file 1264; retired from draw 1265` and `last draw on
file 1594; retired from draw 1595`, `METHOD FILES KEPT: ...`, `EXIT 0`. Then, for each tree: `POWERBALL: last draw on
file 1264; retired from draw 1265 (want 1265); forecast and score lines unchanged: yes`, the same for `OZLOTTO` (1594,
1595), **`FLAG CHECK: PASS`**, `EXIT 0`.

**35. Each tree's job applies the retirement.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/Run_Research.bat" --no-update; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_QA/Run_Research.bat" --no-update; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_PROD/Run_Research.bat" --no-update; echo "EXIT $?"
```
Expected, for each: `REBUILD: POWERBALL: E_002/RECUR_MEAN_LAST8_V1: retired from draw 1265: 1 forecasts and 0 scores for
that draw or later dropped` and the same for `OZLOTTO` from draw 1595; `written: 0 forecasts, 0 scores` in each game;
`The job finished.`; `EXIT 0`.

**36. Nothing earlier changed: MR's forecast for the next draw dropped, every earlier line as it was.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" method-files "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV" E_002/RECUR_MEAN_LAST8_V1 "D:\DELETE_ME\a_p_r_i_r\T047\kept\mr_DEV_2.json"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" retired "D:\DELETE_ME\a_p_r_i_r\T047\kept\mr_DEV_1.json" "D:\DELETE_ME\a_p_r_i_r\T047\kept\mr_DEV_2.json" 1; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" method-files "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA" E_002/RECUR_MEAN_LAST8_V1 "D:\DELETE_ME\a_p_r_i_r\T047\kept\mr_QA_2.json"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" retired "D:\DELETE_ME\a_p_r_i_r\T047\kept\mr_QA_1.json" "D:\DELETE_ME\a_p_r_i_r\T047\kept\mr_QA_2.json" 1; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" method-files "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD" E_002/RECUR_MEAN_LAST8_V1 "D:\DELETE_ME\a_p_r_i_r\T047\kept\mr_PROD_2.json"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" retired "D:\DELETE_ME\a_p_r_i_r\T047\kept\mr_PROD_1.json" "D:\DELETE_ME\a_p_r_i_r\T047\kept\mr_PROD_2.json" 1; echo "EXIT $?"
```
Expected, for each tree: the method files kept (one forecast line fewer in each game), `EXIT 0`; then `POWERBALL:
forecast lines <n> -> <n-1> (want <n-1>, ...); score lines <m> -> <m> ...; retired from draw 1265`, the same for
`OZLOTTO` (1595), **`RETIREMENT CHECK: PASS`**, `EXIT 0`.

**37. PROD's next draw arrives: MR makes nothing for it; the job's backup is the one step 48 restores.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" invented "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV" "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD" 121; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_PROD/Run_Research.bat" --no-update; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" method-files "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD" E_002/RECUR_MEAN_LAST8_V1 "D:\DELETE_ME\a_p_r_i_r\T047\kept\mr_PROD_3.json"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" retired "D:\DELETE_ME\a_p_r_i_r\T047\kept\mr_PROD_2.json" "D:\DELETE_ME\a_p_r_i_r\T047\kept\mr_PROD_3.json" 0; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" snapshot "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD" "D:\DELETE_ME\a_p_r_i_r\T047\kept\prodJ.json"; echo "EXIT $?"
```
Expected: `... through draw 1265`, `... through draw 1595`, `INVENTED RESULTS WRITTEN`, `EXIT 0`; the PROD job through
draws 1265 and 1595 with `written: 3 forecasts, 3 scores` in each game (the three other methods), `Backup made:
...\PROD_<time>_after_job.zip` (record its name), `The job finished.`, `EXIT 0`; the method files kept (`last draw on
file 1265; retired from draw 1265`, the same counts as step 36), `EXIT 0`; the retirement check with 0 dropped,
**`RETIREMENT CHECK: PASS`**, `EXIT 0`; the snapshot kept, `EXIT 0`.

### F13, F14 and F25: Backup, the manual's remedies, and Restore of QA and of PROD

**38. Backup.bat in the QA tree; its name kept; QA as that backup holds it.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_QA/Backup.bat"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" newest "D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\QA" _on_demand.zip > "D:/DELETE_ME/a_p_r_i_r/T047/kept/qa_backup.txt"; echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T047/kept/qa_backup.txt"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" snapshot "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA" "D:\DELETE_ME\a_p_r_i_r\T047\kept\qaB.json"; echo "EXIT $?"
```
Expected: one line `Backup made of the QA tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA: ...\QA_<time>_on_demand.zip`,
`EXIT 0`; then `EXIT 0` and that same file name alone; then the snapshot kept, `EXIT 0`.

**39. (A fault planted on purpose.) QA's POWERBALL ledger line cut short, and shown to be at fault; OZLOTTO's
accepted.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" cut-ledger "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA" POWERBALL; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" pairs "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA" --fault POWERBALL; echo "EXIT $?"
```
Expected: `...POWERBALL_results_master_ledger.csv: <n> bytes, ... -> <n> bytes, ... (the last line cut to its first
half, its line end gone)`, `LEDGER CUT SHORT`, `EXIT 0`; then `POWERBALL: its ledger's last line is at fault: it does
not end with a complete line ...`, `OZLOTTO: accepted (version 1, draws 1474 to 1594, 121 draws, ...)`, `expected:
POWERBALL at fault, the other accepted`, **`PAIRS: AS EXPECTED`**, `EXIT 0`.

**40. The manual's remedy for QA (its section 9: first a backup; then `Copy_From_PROD.bat data QA`); the pair accepted
again, and QA's accepted results and science PROD's.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_QA/Backup.bat"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/Copy_From_PROD.bat" data QA; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" pairs "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" snapshot "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA" "D:\DELETE_ME\a_p_r_i_r\T047\kept\qaF.json"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" compare "D:\DELETE_ME\a_p_r_i_r\T047\kept\qaF.json" "D:\DELETE_ME\a_p_r_i_r\T047\kept\prodJ.json" source_data,science --expect same; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" snapshot "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD" "D:\DELETE_ME\a_p_r_i_r\T047\kept\prod5.json"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" compare "D:\DELETE_ME\a_p_r_i_r\T047\kept\prodJ.json" "D:\DELETE_ME\a_p_r_i_r\T047\kept\prod5.json" software,flags,installable,source_data,science,reports,settings,records,other --expect same; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" no-lock "D:\DELETE_ME\a_p_r_i_r\T047\A3"; echo "EXIT $?"
```
Expected: `Backup made of the QA tree at ...: ...\QA_<time>_on_demand.zip`, `EXIT 0`; then the copy as step 26, through
draws 1265 and 1595, with `written: 0 forecasts, 0 scores` in each game, `Copy finished: ...`, `EXIT 0`; then both games
`accepted` (draws 1144 to 1265 and 1474 to 1595), `expected: both accepted`, **`PAIRS: AS EXPECTED`**, `EXIT 0`; the
snapshot kept; both parts `same`, **`COMPARE: AS EXPECTED`**, `EXIT 0`; then PROD's snapshot kept and every part `same`
as at step 37 (the source unchanged by the remedy), **`COMPARE: AS EXPECTED`**, `EXIT 0`; **`NO LOCK: PASS`**, `EXIT 0`.
(QA is re-seeded from PROD here, not rolled back.)

**41. Restore QA from the backup of step 38: the backup checked first; the tree renamed aside, never deleted.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/Restore.bat" QA "$(tr -d '\r\n' < "D:/DELETE_ME/a_p_r_i_r/T047/kept/qa_backup.txt")"; echo "EXIT $?"
```
Expected: `RESTORE the QA tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA from
D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\QA\QA_<time>_on_demand.zip:` (the name of step 38); `Backup made of the QA tree:
...\QA_<time>_before_restore.zip`; `  unpacked: <n> files into a fresh folder.`; `  the tree as it was is kept at
D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA_set_aside_<time>. ...`; the last line beginning `Restored: the QA tree at
D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA is now as the backup holds it.`; `EXIT 0`.

**42. After it: the folders; the restored tree's settings; its content exactly as at step 38, without a Python.**
```
ls "D:/DELETE_ME/a_p_r_i_r/T047/A3"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" settings "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA" QA; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" snapshot "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA" "D:\DELETE_ME\a_p_r_i_r\T047\kept\qaR.json"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" compare "D:\DELETE_ME\a_p_r_i_r\T047\kept\qaB.json" "D:\DELETE_ME\a_p_r_i_r\T047\kept\qaR.json" software,flags,installable,source_data,science,reports,settings,records,other --expect same; echo "EXIT $?"
```
Expected: `backups`, `s_DEV`, `s_PROD`, `s_QA`, one `s_QA_set_aside_<time>`, `EXIT 0`; then the settings as step 11,
**`SETTINGS CHECK: PASS`**, `EXIT 0`; the snapshot `... own Python no`, `EXIT 0`; every part `same`, **`COMPARE: AS
EXPECTED`**, `EXIT 0`.

**43. (The refusal planted on purpose, rulebook section 2A item 5 kind (ii).) Nothing runs in the tree set aside: its
folder name no longer ends with its role.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "$(ls -d D:/DELETE_ME/a_p_r_i_r/T047/A3/s_QA_set_aside_*)/Run_Research.bat" --no-update; echo "EXIT $?"
```
Expected: a line beginning `REFUSED: D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA_set_aside_<time>\ENVIRONMENT.ini [environment]
role: the file says QA, but the folder it lies in is named "s_QA_set_aside_<time>", which does not end with QA.`; `EXIT
2`. **This refusal is the PASS of this step**; anything else (above all a job that starts) is a STOP.

**44. (long) The restored QA tree's own Python, made again.**
```
( unset VIRTUAL_ENV; TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' PIP_CACHE_DIR='D:\DELETE_ME\a_p_r_i_r\T047\pip_cache' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_QA/create_venv.bat" > "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_QA_restored_1.txt" 2>&1 ); echo "EXIT $?"; tail -n 2 "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_QA_restored_1.txt"
( unset VIRTUAL_ENV; TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' PIP_CACHE_DIR='D:\DELETE_ME\a_p_r_i_r\T047\pip_cache' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_QA/install_upgrade_dependencies_into_venv.bat" INSTALL > "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_QA_restored_2.txt" 2>&1 ); echo "EXIT $?"; tail -n 2 "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_QA_restored_2.txt"
grep -n -i -E "warn|error" "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_QA_restored_1.txt" "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_QA_restored_2.txt"; rc=$?; if [ "$rc" -eq 1 ]; then echo "no line with warn or error"; rc=0; fi; echo "EXIT $rc"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" packages "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA"; echo "EXIT $?"
```
Expected: for each script `EXIT 0`; the first script's last line says the environment was made and checked, and the
second's last lines include `[DEPS] SUCCESS. ...`. Then the lines of either log with "warn" or "error" in them, or `no
line with warn or error`, then `EXIT 0` (grep's 0, lines found, and its 1, none found, both give `EXIT 0`; a grep that
cannot read a log gives its own code, above 1, and is a STOP). The lines found are not a STOP (the scripts' exit codes
and `SUCCESS` decide); they go into the report under Observations, as printed, with the environment's name, an expected
notice of a package upgraded or changed kept apart from anything else. Then, by the tree's own Python [T47-C03]: `Python
<version> at <the tree's .venv>`, `distributions: <n>; SHA-256 of their sorted name==version list <...>`, the versions
of numpy, scipy, pandas, xlsxwriter, psutil and pywin32, `the environment script's package list: environment_<time>.txt,
SHA-256 <...>`, `ENVIRONMENT RECORDED`, `EXIT 0`. The environments are built from the packages current on the day: they
are not claimed to equal DEV's.

**45. The restored QA tree's job, and its pairs.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_QA/Run_Research.bat" --no-update; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" pairs "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA"; echo "EXIT $?"
```
Expected: the QA job through draws 1264 and 1594 (as the backup holds them), `written: 0 forecasts, 0 scores` in each
game, `The job finished.`, `EXIT 0`; then both games `accepted`, **`PAIRS: AS EXPECTED`**, `EXIT 0`.

**46. (A fault planted on purpose.) DEV's OZLOTTO ledger line cut short; the manual's remedy for DEV as written (first
`Backup.bat`, then `Copy_From_PROD.bat data DEV`) [T47-C02]; the pair accepted again; DEV's own parts and PROD as they
should be.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" snapshot "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV" "D:\DELETE_ME\a_p_r_i_r\T047\kept\dev2.json"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" cut-ledger "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV" OZLOTTO; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" pairs "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV" --fault OZLOTTO; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/Backup.bat"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/Copy_From_PROD.bat" data DEV; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" pairs "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" snapshot "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV" "D:\DELETE_ME\a_p_r_i_r\T047\kept\dev3.json"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" compare "D:\DELETE_ME\a_p_r_i_r\T047\kept\dev2.json" "D:\DELETE_ME\a_p_r_i_r\T047\kept\dev3.json" software,installable,settings,other --expect same; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" compare "D:\DELETE_ME\a_p_r_i_r\T047\kept\dev3.json" "D:\DELETE_ME\a_p_r_i_r\T047\kept\prodJ.json" source_data --expect same; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" snapshot "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD" "D:\DELETE_ME\a_p_r_i_r\T047\kept\prod6.json"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" compare "D:\DELETE_ME\a_p_r_i_r\T047\kept\prodJ.json" "D:\DELETE_ME\a_p_r_i_r\T047\kept\prod6.json" software,flags,installable,source_data,science,reports,settings,records,other --expect same; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" no-lock "D:\DELETE_ME\a_p_r_i_r\T047\A3"; echo "EXIT $?"
```
Expected: the snapshot kept, `EXIT 0`; `LEDGER CUT SHORT`, `EXIT 0`; `POWERBALL: accepted ...`, `OZLOTTO: its ledger's
last line is at fault: ...`, `expected: OZLOTTO at fault, the other accepted`, **`PAIRS: AS EXPECTED`**, `EXIT 0`;
`Backup made of the DEV tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV: ...\DEV_<time>_on_demand.zip`, `EXIT 0`; the copy
as step 31, through draws 1265 and 1595, `Copy finished: ...`, `EXIT 0`; both games `accepted`, **`PAIRS: AS
EXPECTED`**, `EXIT 0`; the snapshot kept; DEV's software, flags I_AM_INSTALLABLE, settings and other files `same` as
before the fault, **`COMPARE: AS EXPECTED`**, `EXIT 0`; DEV's accepted results `same` as PROD's, **`COMPARE: AS
EXPECTED`**, `EXIT 0`; PROD's snapshot kept and every part `same` as at step 37, **`COMPARE: AS EXPECTED`**, `EXIT 0`;
**`NO LOCK: PASS`**, `EXIT 0`. (DEV is re-seeded from PROD, not rolled back.)

**47. (A fault planted on purpose.) PROD's POWERBALL ledger line cut short; the manual's first step, a backup; and the
newest backup made after a job that finished.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" cut-ledger "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD" POWERBALL; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" pairs "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD" --fault POWERBALL; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_PROD/Backup.bat"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" newest "D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\PROD" _after_job.zip > "D:/DELETE_ME/a_p_r_i_r/T047/kept/prod_backup.txt"; echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T047/kept/prod_backup.txt"
```
Expected: `LEDGER CUT SHORT`, `EXIT 0`; `POWERBALL: its ledger's last line is at fault: ...`, `OZLOTTO: accepted ...`,
**`PAIRS: AS EXPECTED`**, `EXIT 0`; `Backup made of the PROD tree at ...: ...\PROD_<time>_on_demand.zip`, `EXIT 0`; then
`EXIT 0` and **the name step 37 recorded** (`PROD_<time>_after_job.zip`): another name is a STOP.

**48. The manual's remedy for PROD: Restore.bat PROD from that backup; its settings; its content exactly as at step
37.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/Restore.bat" PROD "$(tr -d '\r\n' < "D:/DELETE_ME/a_p_r_i_r/T047/kept/prod_backup.txt")"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" settings "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD" PROD; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" snapshot "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD" "D:\DELETE_ME\a_p_r_i_r\T047\kept\prodR.json"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" compare "D:\DELETE_ME\a_p_r_i_r\T047\kept\prodJ.json" "D:\DELETE_ME\a_p_r_i_r\T047\kept\prodR.json" software,flags,installable,source_data,science,reports,settings,records,other --expect same; echo "EXIT $?"
```
Expected: as step 41 for PROD (`RESTORE the PROD tree at ... from ...\PROD_<time>_after_job.zip:`, the backup before the
restore, `  unpacked: <n> files ...`, `  the tree as it was is kept at
D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD_set_aside_<time>. ...`, `Restored: the PROD tree ...`), `EXIT 0`; the settings,
**`SETTINGS CHECK: PASS`**, `EXIT 0`; the snapshot `... own Python no`, `EXIT 0`; every part `same`, **`COMPARE: AS
EXPECTED`**, `EXIT 0`.

**49. (long) The restored PROD tree's own Python, made again.**
```
( unset VIRTUAL_ENV; TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' PIP_CACHE_DIR='D:\DELETE_ME\a_p_r_i_r\T047\pip_cache' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_PROD/create_venv.bat" > "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_PROD_restored_1.txt" 2>&1 ); echo "EXIT $?"; tail -n 2 "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_PROD_restored_1.txt"
( unset VIRTUAL_ENV; TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' PIP_CACHE_DIR='D:\DELETE_ME\a_p_r_i_r\T047\pip_cache' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_PROD/install_upgrade_dependencies_into_venv.bat" INSTALL > "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_PROD_restored_2.txt" 2>&1 ); echo "EXIT $?"; tail -n 2 "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_PROD_restored_2.txt"
grep -n -i -E "warn|error" "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_PROD_restored_1.txt" "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_PROD_restored_2.txt"; rc=$?; if [ "$rc" -eq 1 ]; then echo "no line with warn or error"; rc=0; fi; echo "EXIT $rc"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" packages "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD"; echo "EXIT $?"
```
Expected: for each script `EXIT 0`; the first script's last line says the environment was made and checked, and the
second's last lines include `[DEPS] SUCCESS. ...`. Then the lines of either log with "warn" or "error" in them, or `no
line with warn or error`, then `EXIT 0` (grep's 0, lines found, and its 1, none found, both give `EXIT 0`; a grep that
cannot read a log gives its own code, above 1, and is a STOP). The lines found are not a STOP (the scripts' exit codes
and `SUCCESS` decide); they go into the report under Observations, as printed, with the environment's name, an expected
notice of a package upgraded or changed kept apart from anything else. Then, by the tree's own Python [T47-C03]: `Python
<version> at <the tree's .venv>`, `distributions: <n>; SHA-256 of their sorted name==version list <...>`, the versions
of numpy, scipy, pandas, xlsxwriter, psutil and pywin32, `the environment script's package list: environment_<time>.txt,
SHA-256 <...>`, `ENVIRONMENT RECORDED`, `EXIT 0`. The environments are built from the packages current on the day: they
are not claimed to equal DEV's.

**50. The restored PROD tree's job, and its pairs.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_PROD/Run_Research.bat" --no-update; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" pairs "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD"; echo "EXIT $?"
```
Expected: the PROD job through draws 1265 and 1595, `written: 0 forecasts, 0 scores` in each game, `The job finished.`,
`EXIT 0`; then both games `accepted`, **`PAIRS: AS EXPECTED`**, `EXIT 0`.

### F17 and F22: Who_Uses and the method template's diagnostic

**51. Who_Uses.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/Who_Uses.bat" _shared/recurrence_gaps_v1.py; echo "EXIT $?"
```
Expected: `E_002/RECUR_MEAN_ALL_V1    uses _shared/recurrence_gaps_v1.py` (then `RECUR_MEAN_LAST8_V1`,
`RECUR_MEDIAN_ALL_V1`), `3 of 4 methods use "_shared/recurrence_gaps_v1.py". ...`; `EXIT 0`.

**52. `diagnose.py` once, on a method of the scratch DEV tree, by that tree's own Python (invented draws only; it writes
nothing to the tree).**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV\.venv\Scripts\python.exe" -I -B "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV\method_template\diagnose.py" E_002/RECUR_MEAN_ALL_V1; echo "EXIT $?"
```
Expected: `METHOD TEMPLATE DIAGNOSTIC - START - E_002/RECUR_MEAN_ALL_V1 - ...`; the lines for POWERBALL and OZLOTTO; the
last line `METHOD TEMPLATE DIAGNOSTIC - END - E_002/RECUR_MEAN_ALL_V1: INTERFACE CHECK PASS (not a proof of the
science).`; `EXIT 0`.

**53. No lock anywhere in A3.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" no-lock "D:\DELETE_ME\a_p_r_i_r\T047\A3"; echo "EXIT $?"
```
Expected: `locks in ...: []`, **`NO LOCK: PASS`**, `EXIT 0`.

### A4: the two throwaway trees for phase C (left in place)

**54. The "empty" set: DEV's committed files (every method), its fingerprints, its settings.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" copy-dev "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" "D:\DELETE_ME\a_p_r_i_r\T047\kept\files.txt" "D:\DELETE_ME\a_p_r_i_r\T047\C_empty\c_DEV"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" identity "D:\DELETE_ME\a_p_r_i_r\T047\C_empty\c_DEV"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" settings "D:\DELETE_ME\a_p_r_i_r\T047\C_empty\c_DEV" DEV; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" settings "D:\DELETE_ME\a_p_r_i_r\T047\C_empty\c_DEV" DEV; echo "EXIT $?"
```
Expected: `files listed: 487; copied and read back: 487; families kept: all`, `COPY PASS`, `EXIT 0`; the four
fingerprints as step 5, **`IDENTITY: PASS`**, `EXIT 0`; the settings with `role = DEV`, `tree_root =
D:\DELETE_ME\a_p_r_i_r\T047\C_empty\c_DEV`, `...\c_QA`, `...\c_PROD` and `backup_root =
D:\DELETE_ME\a_p_r_i_r\T047\C_empty\backups\DEV`, `...\QA`, `...\PROD`, `SETTINGS PASS`, `EXIT 0`; the same read back,
**`SETTINGS CHECK: PASS`**, `EXIT 0`.

**55. (long) The "empty" set's own Python.**
```
( unset VIRTUAL_ENV; TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' PIP_CACHE_DIR='D:\DELETE_ME\a_p_r_i_r\T047\pip_cache' "D:/DELETE_ME/a_p_r_i_r/T047/C_empty/c_DEV/create_venv.bat" > "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_C_empty_1.txt" 2>&1 ); echo "EXIT $?"; tail -n 2 "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_C_empty_1.txt"
( unset VIRTUAL_ENV; TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' PIP_CACHE_DIR='D:\DELETE_ME\a_p_r_i_r\T047\pip_cache' "D:/DELETE_ME/a_p_r_i_r/T047/C_empty/c_DEV/install_upgrade_dependencies_into_venv.bat" INSTALL > "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_C_empty_2.txt" 2>&1 ); echo "EXIT $?"; tail -n 2 "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_C_empty_2.txt"
grep -n -i -E "warn|error" "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_C_empty_1.txt" "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_C_empty_2.txt"; rc=$?; if [ "$rc" -eq 1 ]; then echo "no line with warn or error"; rc=0; fi; echo "EXIT $rc"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "D:\DELETE_ME\a_p_r_i_r\T047\C_empty\c_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" packages "D:\DELETE_ME\a_p_r_i_r\T047\C_empty\c_DEV"; echo "EXIT $?"
```
Expected: for each script `EXIT 0`; the first script's last line says the environment was made and checked, and the
second's last lines include `[DEPS] SUCCESS. ...`. Then the lines of either log with "warn" or "error" in them, or `no
line with warn or error`, then `EXIT 0` (grep's 0, lines found, and its 1, none found, both give `EXIT 0`; a grep that
cannot read a log gives its own code, above 1, and is a STOP). The lines found are not a STOP (the scripts' exit codes
and `SUCCESS` decide); they go into the report under Observations, as printed, with the environment's name, an expected
notice of a package upgraded or changed kept apart from anything else. Then, by the tree's own Python [T47-C03]: `Python
<version> at <the tree's .venv>`, `distributions: <n>; SHA-256 of their sorted name==version list <...>`, the versions
of numpy, scipy, pandas, xlsxwriter, psutil and pywin32, `the environment script's package list: environment_<time>.txt,
SHA-256 <...>`, `ENVIRONMENT RECORDED`, `EXIT 0`. The environments are built from the packages current on the day: they
are not claimed to equal DEV's.

**56. The "empty" set holds no results, no research, no records: no sign of an earlier history.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" fresh "D:\DELETE_ME\a_p_r_i_r\T047\C_empty\c_DEV"; echo "EXIT $?"
```
Expected: `D:\DELETE_ME\a_p_r_i_r\T047\C_empty\c_DEV: settings file present; own Python yes; source_data absent; results
absent; records absent`, **`FRESH CHECK: PASS`**, `EXIT 0`.

**57. The "behind" set: the same software, fingerprints and settings.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" copy-dev "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" "D:\DELETE_ME\a_p_r_i_r\T047\kept\files.txt" "D:\DELETE_ME\a_p_r_i_r\T047\C_behind\c_DEV"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" identity "D:\DELETE_ME\a_p_r_i_r\T047\C_behind\c_DEV"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" settings "D:\DELETE_ME\a_p_r_i_r\T047\C_behind\c_DEV" DEV; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" settings "D:\DELETE_ME\a_p_r_i_r\T047\C_behind\c_DEV" DEV; echo "EXIT $?"
```
Expected: as step 54, with `C_behind` in every path.

**58. (long) The "behind" set's own Python.**
```
( unset VIRTUAL_ENV; TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' PIP_CACHE_DIR='D:\DELETE_ME\a_p_r_i_r\T047\pip_cache' "D:/DELETE_ME/a_p_r_i_r/T047/C_behind/c_DEV/create_venv.bat" > "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_C_behind_1.txt" 2>&1 ); echo "EXIT $?"; tail -n 2 "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_C_behind_1.txt"
( unset VIRTUAL_ENV; TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' PIP_CACHE_DIR='D:\DELETE_ME\a_p_r_i_r\T047\pip_cache' "D:/DELETE_ME/a_p_r_i_r/T047/C_behind/c_DEV/install_upgrade_dependencies_into_venv.bat" INSTALL > "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_C_behind_2.txt" 2>&1 ); echo "EXIT $?"; tail -n 2 "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_C_behind_2.txt"
grep -n -i -E "warn|error" "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_C_behind_1.txt" "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_C_behind_2.txt"; rc=$?; if [ "$rc" -eq 1 ]; then echo "no line with warn or error"; rc=0; fi; echo "EXIT $rc"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "D:\DELETE_ME\a_p_r_i_r\T047\C_behind\c_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" packages "D:\DELETE_ME\a_p_r_i_r\T047\C_behind\c_DEV"; echo "EXIT $?"
```
Expected: for each script `EXIT 0`; the first script's last line says the environment was made and checked, and the
second's last lines include `[DEPS] SUCCESS. ...`. Then the lines of either log with "warn" or "error" in them, or `no
line with warn or error`, then `EXIT 0` (grep's 0, lines found, and its 1, none found, both give `EXIT 0`; a grep that
cannot read a log gives its own code, above 1, and is a STOP). The lines found are not a STOP (the scripts' exit codes
and `SUCCESS` decide); they go into the report under Observations, as printed, with the environment's name, an expected
notice of a package upgraded or changed kept apart from anything else. Then, by the tree's own Python [T47-C03]: `Python
<version> at <the tree's .venv>`, `distributions: <n>; SHA-256 of their sorted name==version list <...>`, the versions
of numpy, scipy, pandas, xlsxwriter, psutil and pywin32, `the environment script's package list: environment_<time>.txt,
SHA-256 <...>`, `ENVIRONMENT RECORDED`, `EXIT 0`. The environments are built from the packages current on the day: they
are not claimed to equal DEV's.

**59. The cut: each game's accepted results copied from the real DEV tree by reading (section 2A item 3), cut at the
last draw dated before 1 June 2026, with a test ledger of one INIT line; the tree's own reader accepts each pair.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" cut "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV" "D:\DELETE_ME\a_p_r_i_r\T047\C_behind\c_DEV" 2026-06-01; echo "EXIT $?"
```
Expected: `this PC's date <date>; the usual start <date> (the first day of the month 5 months back); the cut: the last
draw dated before 2026-06-01` (the usual start on or after 2026-06-01: the program refuses otherwise). Then, for each
game, DEV's accepted results, **which must be the pairs TASK_T046 copied and reported** [T47-B02] (nothing has been run
in DEV since): `POWERBALL: DEV's accepted results: draws 1144 to 1593, 450 draws, version 8, SHA-256
eb203a2737d59ebdd630d9862b7b4c0848d35b70d068529557bd2b76c4c8dd03; its ledger's SHA-256
3673c21f41785a79e5cb0bbf0077b1fca630dae374c1788cc8c48f1cbb40e9a4` and `OZLOTTO: DEV's accepted results: draws 1474 to
1711, 238 draws, version 8, SHA-256 97660cb8cc51a0e657846a5469f0f6adccc4d43b980c70cdc8b22ff0586331c6; its ledger's
SHA-256 2580d1e4d03a133325ae1f48c9b15fd48644dfe6d58d8414083b232a1621b875` (REPORT_T046 step 12); any other value is a
STOP for review, not a verdict that either is wrong. Then the cut file's line, **which the cloud trial on the owner's
copies of 8 December gave as** `POWERBALL: the cut file: draws 1144 to 1567, 424 draws, the last dated 2026-05-28; 26 of
DEV's draws left out, the first of them dated <date>; SHA-256
0ab708c6857bbf7dd3aaff81c6e8b5099af0b3d6911f119011b6683d7ec9e1d7` and `OZLOTTO: the cut file: draws 1474 to 1684, 211
draws, the last dated 2026-05-26; 27 of DEV's draws left out, the first of them dated <date>; SHA-256
e2a044e009d0082a71c2f9b09062bff88722cf9c93964785108200aae3301fa0` (a draw history is never rewritten, so the same lines
are expected here; a difference is a STOP for the web chat to look into, not a verdict on either file); the seven checks
each `yes` (read back; the exact first lines; 0 < kept < all; every draw kept dated before 2026-06-01; every draw left
out on or after it; the draws kept upward by one from the first; the last before the usual start); the test ledger's
line (`one INIT line, written <time>, version 1, ...; its note: MADE BY TASK_T047 FOR THE CATCH-UP TEST OF PHASE C; NOT
WRITTEN BY THE RESULTS UPDATER; ...`); `... the tree's own reader accepts the pair: ...`. Then **`CUT: PASS`**, `EXIT
0`.

**60. The "behind" set holds its two pairs and nothing else of a history; both pairs accepted; the "empty" set still as
step 56 left it; no lock anywhere in the task's folder.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" fresh "D:\DELETE_ME\a_p_r_i_r\T047\C_behind\c_DEV" --results; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" pairs "D:\DELETE_ME\a_p_r_i_r\T047\C_behind\c_DEV"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" fresh "D:\DELETE_ME\a_p_r_i_r\T047\C_empty\c_DEV"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T047_gate.py" no-lock "D:\DELETE_ME\a_p_r_i_r\T047"; echo "EXIT $?"
```
Expected: `... source_data ['OZLOTTO_results_master.csv', 'OZLOTTO_results_master_ledger.csv',
'POWERBALL_results_master.csv', 'POWERBALL_results_master_ledger.csv']; results absent; records absent`, **`FRESH CHECK:
PASS`**, `EXIT 0`; both games `accepted` (draws 1144 to 1567 and 1474 to 1684, as step 59), **`PAIRS: AS EXPECTED`**,
`EXIT 0`; the "empty" set as step 56, **`FRESH CHECK: PASS`**, `EXIT 0`; **`NO LOCK: PASS`**, `EXIT 0`.

**61. The real DEV tree untouched, and the repository untouched (only after every step before has passed).**
```
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T042_gate.py" outside-compare "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV" "D:\DELETE_ME\a_p_r_i_r\T047\kept\outside_before.json"; echo "EXIT $?"
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git status --short --untracked-files=all -- a_p_r_i_r_DEV CLAUDE_CODE_WORKING_FOLDER_TREE doc exchange
```
Expected: `the real DEV tree against the snapshot: <n> files then, <n> now; added 0, removed 0, changed 0`,
**`OUTSIDE: UNCHANGED`** (names, sizes and modification times: bounded evidence, not a proof of content), `EXIT 0`; and
no output from `git status`. Anything else: STOP.

### The report

**62. The report (also the first thing after any STOP).** Write `outbox\REPORT_T047.md` in the format of
`outbox\README.md`, with: the commit of step 1; each step's command, exit code and output, exactly as printed, as "What
goes into the report" says; and what this task created under `D:\DELETE_ME\` (`D:\DELETE_ME\a_p_r_i_r\T047`, with `A3`
(its three trees, the two trees set aside, their backups), `C_empty`, `C_behind`, `kept`, `tmp`, `tmp_env`, `pip_cache`,
and `gate_errors.txt` if a fault was kept), saying that nothing was removed: the runner removes nothing of it, pass or
STOP. **What is kept for phase C [T47-B02]:** `C_empty`, `C_behind` and `kept` (the cut's evidence, the environments'
logs and records) stay until phase C is done and its evidence reviewed; only `A3` (with `tmp`, `tmp_env` and
`pip_cache`) may be deleted by the owner once the reviewer has read this report. Nothing of the scratch folder is ever
copied into a real tree, and phase C has its own GO. On a STOP, also say at which step and command, and that the scratch
folder and every output were left as they were. In **Observations**: the environment steps' `warn` and `error` lines as
printed, by environment; the Python version and package lines of step 3; and the seven environment records. No draw's
drawn numbers, forecast or score goes into the report.

**63. Finish.** Commit the report:
```
"E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\tools\cc_clone.py" commit-report --task T047
```
Then tell the project owner the result line, the report's path, and "please push".
