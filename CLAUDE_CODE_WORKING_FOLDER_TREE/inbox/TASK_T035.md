# TASK_T035 - the proof of the multiprocessing build on the accepted results (C05), in the scratch folder

**Task ID:** T035. **Date:** 5 December 2026. **Author:** the Claude web chat. **Rulebook v0.9** (step 1 checks),
including section 2A items 3 (real results may be used in the scratch folder), 5 and 7(b) (DEV's Python as the
interpreter only). **Section 2A applies to steps 2 to 11, in the new folder `D:\DELETE_ME\a_p_r_i_r\T035`.**

**Purpose.** The multiprocessing build (RAT-140, slices S1 to S6, all passed by the reviewer on reading) has not yet
made one real result. This task is its proof, as the project owner decided it (decision log entry 695, RAT-150): **one
whole rebuild on the accepted results by the new engine at 4 workers**, in a scratch tree that starts from the real
DEV tree's stored results (made by the engine the trees run now, `7010d3cec419`), then compared with those results
record by record by the project's own tool. After it: every ranking report against the stored ones; all reports with
all workbooks made again at 4 workers; the sizes; and DEV's whole test suite on Windows (which runs the same
calculations at 1, 2 and 4 workers on invented results). Every step is timed and the two long runs are watched for
memory. **What the scratch run computes is a rehearsal and a comparison, not a result of the project.**

**What it does not do.** Never the results updater: both jobs are started with `--no-update` in force (the program
refuses a research job without it). No lottery website, no network at all, no `pip`, no install, no environment
built: DEV's Python is used only as the interpreter, always `-I -B`, with the working folder, `TMP`, `TEMP` and every
output inside `D:\DELETE_ME\a_p_r_i_r\T035`. Nothing is written in the real DEV tree: its `source_data` (each game's
accepted results and their ledger) and its `results\research` are copied **by reading**, and its `ENVIRONMENT.ini` is
not read. The real QA and PROD trees and their drives are never named. No draw, forecast or score is printed by any
step or put in the report: the steps print counts, timings, names and check lines. The worker processes are started
and ended only by the jobs themselves (their own workers, RAT-141); the runner never ends a process and never presses
Ctrl+C. The real launchers (`.bat`), a scratch Python environment, the owner's own Ctrl+C on a real job and a
workbook held open in Excel are **not** in this task: they are TASK_T036's, written after this task's timings are
known.

**Before the owner starts this task (the owner, not the runner):** `git pull --ff-only` has been done and this is a
new Claude Code conversation; **nothing of the project is running** (no job, report or backup in any tree); **no
research job has been run in DEV since the pull** (DEV's stored results must still be the old engine's: step 4 checks
it and stops otherwise); DEV has no `REPORT_SETTINGS.ini` of its own (step 4 checks that its reports were made with
the default settings); drive D: has about 10 GB free. **About 1.5 to 2.5 hours, all of it unattended** (the rebuild
perhaps half an hour to an hour; all reports with all workbooks perhaps as long again; the suite about 15 minutes).
These times are estimates: nothing here has run on real results before. The PC stays usable, at 4 of its 24
processors busy.

**The long steps (6, 9 and 11).** Each outlasts the ten minutes a command may run in the foreground: the runner
starts that same command, unchanged, in the background and waits for it to end, however long it takes. It never ends
it, never presses Ctrl+C and starts nothing else of this task while it runs.

## Owner options

- None.

## Paths

| Name | Full path |
|---|---|
| MAIN (the main repository) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality` |
| DPY (the real DEV tree's Python; section 2A item 7(b)) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe` |
| HELPER (read only) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py` |
| GATE (read only; this task's program) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py` |
| SCRATCH (this task's folder, new) | `D:\DELETE_ME\a_p_r_i_r\T035` |
| TREE (the scratch tree, role DEV, 4 workers) | `D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV` |
| BACKUPS (the scratch tree's backup folder) | `D:\DELETE_ME\a_p_r_i_r\T035\backups\DEV` |
| SOFT (a second copy of DEV's software, for the suite) | `D:\DELETE_ME\a_p_r_i_r\T035\s_DEV` |

Run each command in Git Bash exactly as written, starting from MAIN. On anything other than the expected lines and
exit code of a step: STOP (rulebook rule 10), leave the scratch folder exactly as it is, and go to step 12 (the
report). **A `DIFFERENT` at step 7, 8 or 10 is a STOP like any other:** nothing is run again, and the folder is kept
so that the web chat can ask for what it holds.

- **What goes into the report:** every step's command, exit code and whole output, except steps 6 and 9 (the two
  lines the program prints, the `EXIT` line and the lines the `grep` shows; never the rest of the job's output) and
  step 11 (the lines its `grep` and `tail` show). The files under the scratch folder stay there; the owner deletes
  the folder himself when he wishes (the permission settings refuse `rm`, so this task does not clean up).

## Steps

**1. The rulebook in force, the repository's state, and two files that the build must not have changed.**
```
grep -c "^\*\*Version:\*\* v0.9" CLAUDE_CODE_WORKING_FOLDER_TREE/CLAUDE.md
git rev-parse HEAD
git status --short -- a_p_r_i_r_DEV CLAUDE_CODE_WORKING_FOLDER_TREE/inbox
git rev-parse HEAD:a_p_r_i_r_DEV/src/research/work_pool.py HEAD:a_p_r_i_r_DEV/src/research/ov1_numeric.py
```
Expected: `1`; one commit hash (record it); no output from `git status`; then
`4da129c23233707abe12147dfd49e152d8e5525c` (the worker mechanism, as it passed its Windows gate in TASK_T033 and
TASK_T034) and `8706e015809c35ed889a70247ad2ac065a509d40` (OV-1's arithmetic). Anything else: STOP.

**2. The scratch folder is an ordinary folder on D:, and this task's folder is new.**
```
cd "D:/DELETE_ME" && TMP='D:\DELETE_ME' TEMP='D:\DELETE_ME' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" check-scratch "D:\DELETE_ME\a_p_r_i_r\T035"
```
Expected: `SCRATCH CHECK PASS`; exit code 0.

**3. The folders, DEV's Python, its packages and this PC's processors.**
```
mkdir -p "D:/DELETE_ME/a_p_r_i_r/T035/tmp" && cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" environment
```
Expected: a Python version; `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv`;
`processors: <n> (usable by this Python: <n>)`; then `numpy <version>`, `scipy <version>`, `xlsxwriter <version>` and
`psutil <version>`; exit code 0. Record them as printed. If the last line is `psutil: not installed (the memory will
not be measured)`, that is **not** a STOP: carry on, and say so in Observations.

**4. The scratch tree: DEV's committed software, a settings file with `workers = 4`, and the real DEV tree's accepted
results and stored results copied by reading; then the checks that they are a usable reference.**
```
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git ls-files a_p_r_i_r_DEV > "D:/DELETE_ME/a_p_r_i_r/T035/files.txt" && cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" seed "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV" "D:\DELETE_ME\a_p_r_i_r\T035\files.txt" "D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV" --old-engine 7010d3cec419 --workers 4; echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T035/c05_DEV/ENVIRONMENT.ini"
```
Expected, in this order: `files listed: 475; copied and read back: 475; families kept: all` (475 at
the commit this task was written for; another number is fine if both numbers on the line are the same) and
`COPY PASS`; the settings file's lines, which are these and no others:
```
[environment]
role = DEV
workers = 4
[DEV]
tree_root = D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV
backup_root = D:\DELETE_ME\a_p_r_i_r\T035\backups\DEV
[QA]
tree_root = D:\DELETE_ME\a_p_r_i_r\T035\c05_QA
backup_root = D:\DELETE_ME\a_p_r_i_r\T035\backups\QA
[PROD]
tree_root = D:\DELETE_ME\a_p_r_i_r\T035\c05_PROD
backup_root = D:\DELETE_ME\a_p_r_i_r\T035\backups\PROD
```
then `every path above lies under D:\DELETE_ME`; `source_data: 4 files copied by reading from the real DEV tree ...`;
`results/research: <n> files copied by reading from the real DEV tree`; a line `engine of the software copied (the
new engine): <12 characters>...; engine the copied results were made with: 7010d3cec419...`; for each of POWERBALL
and OZLOTTO a line `...: the stored science was made from the accepted results as they are (version <v>, through draw
<n>)` and a line `...: the stored reports are a usable reference: ...`; `SEED PASS`; `EXIT 0`; then the same twelve
settings lines again, from the file itself (`cat`). **Every path in the settings file lies under `D:\DELETE_ME\`**
(rulebook section 2A item 5): if one does not, STOP. A line beginning `STOP:` (for example: the results copied were
not made by the engine `7010d3cec419`; the stored science is behind the accepted results; the stored reports are not
whole): STOP, and the line goes into the report as printed.

**5. The backup the comparison is made against: the scratch tree as it stands, before anything is made again** (as
`Backup.bat` makes one; a few minutes).
```
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" backup "D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV"
```
Expected: `backup: D:\DELETE_ME\a_p_r_i_r\T035\backups\DEV\DEV_<date>_<time>_before_the_rebuild.zip`; a line
`<n> files; <m> MB; made in <s> s`; `BACKUP MADE`; exit code 0.

**6. (long) The rebuild: the scratch tree's research job, both games, 4 workers.** The software copied is not the
engine the copied results were made with, so the job deletes every stored result and makes it again, as each real
tree's first job after the install will.
```
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" run "D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV" "D:\DELETE_ME\a_p_r_i_r\T035\run_rebuild.txt" research --game BOTH --no-update; echo "EXIT $?"; grep -E "^(RESEARCH JOB - (START|END)|About to work|REBUILD|REBUILT|Backup made|The job finished|THE JOB STOPPED|A STOP is a STOP|REFUSED|WARNING)|calculation time|s so far\.$|still waiting for|has been with worker" "D:/DELETE_ME/a_p_r_i_r/T035/run_rebuild.txt"
```
Expected: first the program's two lines, `RUN research --game BOTH --no-update: exit code 0; elapsed <s> s (<m>
minutes)` and `MEMORY (working set, sampled each second): ...`; `EXIT 0`; then, from the job's output:
`RESEARCH JOB - START - ... - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV`; a line beginning
`About to work:` that names both games and says `--no-update`; **one line beginning `REBUILD: everything`**; a
progress line about once a minute (`...: <n> calculated, ... delivered; in flight: ...; <s> s so far.`); for each
game its `calculation time` lines (the methods, the OV-1 factor tables, the fair-law walks, the ranking reports);
`Backup made: D:\DELETE_ME\a_p_r_i_r\T035\backups\DEV\DEV_<date>_<time>_after_job.zip`; `RESEARCH JOB - END - ...`;
a line beginning `REBUILT (said again)`; `The job finished.`
An exit code other than 0, no `REBUILD: everything` line, no `The job finished.`, or a line beginning
`THE JOB STOPPED`, `A STOP is a STOP` or `REFUSED`: STOP. A `WARNING` line is not a STOP: it is recorded as printed
and repeated in Observations.

**7. THE PROOF: the science the new engine made at 4 workers against the science the old engine made** (the project's
own tool, `deploy\compare_science_with_backup.py`; it prints no draw, forecast or score).
```
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" compare-science "D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV" "D:\DELETE_ME\a_p_r_i_r\T035\backups\DEV"; echo "EXIT $?"
```
Expected: the tool's whole output, whose last line begins **`RESULT: SAME`**; `EXIT 0`. `RESULT: DIFFERENT`
(`EXIT 1`) or a refusal (`EXIT 2`): STOP; the whole output goes into the report.

**8. The ranking reports the rebuild's job made against the stored ones, file by file.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" compare-reports "D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV" "D:\DELETE_ME\a_p_r_i_r\T035\backups\DEV"; echo "EXIT $?"
```
Expected: `the backup compared with: DEV_<date>_<time>_before_the_rebuild.zip`; for each game four lines (the two
folders; `RANKING REPORTS: <n> files in the backup ...; the same <n>; different or missing 0`; the other print-outs,
which are counted and not judged; the files the backup does not hold); last **`REPORTS: RANKINGS SAME`**; `EXIT 0`.
`REPORTS: RANKINGS DIFFERENT` (`EXIT 1`) or `NOT COMPARED` (`EXIT 2`): STOP.

**9. (long) Every report made again with a workbook for every scored draw, 4 workers** (`Run_Reports.bat ALL
--workbooks`, as its program; the bytes the job sends its workers are counted in this run).
```
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" run "D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV" "D:\DELETE_ME\a_p_r_i_r\T035\run_reports.txt" --ipc reports ALL --workbooks; echo "EXIT $?"; grep -E "^(REPORTS - (START|END)|IPC |THE |A STOP is a STOP|REFUSED|WARNING)|: reports made: |: seconds: |calculation time|NOT CURRENT|s so far\.$|still waiting for|has been with worker" "D:/DELETE_ME/a_p_r_i_r/T035/run_reports.txt"
```
Expected: the program's two lines, `RUN reports ALL --workbooks: exit code 0; elapsed ...` and `MEMORY ...`;
`EXIT 0`; then `REPORTS - START - ...`; any progress lines; for each game a `reports made:` line, a `seconds:` line
and its `calculation time` line or lines; `REPORTS - END - ... - every report asked for is made and current.`;
`IPC (the job to its workers): <n> messages, <m> MB in all, the largest <b> bytes`.
An exit code other than 0, an END line that does not say `every report asked for is made and current`, or a line
with `NOT CURRENT`: STOP.

**10. The sizes of what was made, and the ranking reports against the stored ones once more** (now every one of them
was made by the reports' own run).
```
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" sizes "D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" compare-reports "D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV" "D:\DELETE_ME\a_p_r_i_r\T035\backups\DEV"; echo "EXIT $?"
```
Expected: for each game a line `...: reports: <n> files, <m> MB; draws with ranking reports: <n>; workbooks: <n>,
the largest <b> bytes; the largest draw's files together: <b> bytes (<draw>)`; `SIZES DONE`; `EXIT 0`; then as step 8,
ending **`REPORTS: RANKINGS SAME`** and `EXIT 0` (the files the backup does not hold are now many: the new
workbooks). Anything else: STOP.

**11. (long) DEV's whole test suite on Windows**, on a second copy of DEV's committed software that holds no results
(about 15 minutes; its temporary trees in its own folder).
```
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" copy-dev "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" "D:\DELETE_ME\a_p_r_i_r\T035\files.txt" "D:\DELETE_ME\a_p_r_i_r\T035\s_DEV"
```
Expected: `files listed: 475; copied and read back: 475; families kept: all` (as step 4), `COPY PASS`;
exit code 0. Then:
```
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp_suite' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp_suite' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" run-tests "D:\DELETE_ME\a_p_r_i_r\T035\s_DEV" "D:\DELETE_ME\a_p_r_i_r\T035\tmp_suite" > "D:/DELETE_ME/a_p_r_i_r/T035/suite.txt" 2>&1; echo "EXIT $?"; grep -E "^(Python:|TESTS RUN|SKIPPED|FAIL:|ERROR:)" "D:/DELETE_ME/a_p_r_i_r/T035/suite.txt"; tail -3 "D:/DELETE_ME/a_p_r_i_r/T035/suite.txt"
```
Expected: `EXIT 0`; `Python: ...`; `TESTS RUN <n>; FAILURES 0; ERRORS 0; SKIPPED <k>` (n was 1148 in the cloud for
this commit; record it as printed); any `SKIPPED:` lines (recorded as printed); among the last three lines, `OK` (or
`OK (skipped=<k>)`) and the `TESTS RUN` line again.
Any failure or error: STOP, and also put every block of `suite.txt` that begins `FAIL:` or `ERROR:`, up to its next
line of `-` characters, in the report.

**12. The report.** Write `outbox\REPORT_T035.md` in the format of `outbox\README.md`, with: the commit of step 1;
each step's command, exit code and output as "What goes into the report" says above; a short table of the times and
memory, copied from the lines printed and from nowhere else (step 5's `made in`; step 6's and step 9's `RUN` and
`MEMORY` lines; step 9's `IPC` line; step 10's sizes); and, at the end, the folder this task created under
`D:\DELETE_ME\` (`D:\DELETE_ME\a_p_r_i_r\T035`, with `c05_DEV`, `s_DEV`, `backups`, `tmp`, `tmp_suite`, `files.txt`,
`run_rebuild.txt`, `run_reports.txt` and `suite.txt`), saying that it was not removed. In **Observations**, any
`WARNING` line and any other warning printed by any step, as printed. No draw, forecast, score or other figure of a
result goes into the report; if a line the `grep` of step 6 or step 9 shows seems to hold one, leave that line out
and say in Observations that a line was left out and why.

**13. Finish.** Commit the report:
```
"E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\tools\cc_clone.py" commit-report --task T035
```
Then tell the project owner the result line, the report's path, and "please push".
