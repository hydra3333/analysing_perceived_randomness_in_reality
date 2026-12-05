# TASK_T037 - C05: TASK_T036's step 5 run again (the owner watching the PC's temperatures), then steps 6 to 8

**Task ID:** T037. **Date:** 5 December 2026. **Author:** the Claude web chat. **Rulebook v0.10** (step 1 checks),
including section 2A items 3, 5 and 7(b). **Section 2A applies to steps 2 to 6, in TASK_T035's folder
`D:\DELETE_ME\a_p_r_i_r\T035`, used again.**

**Purpose.** TASK_T036 (report `outbox/REPORT_T036.md`) passed its steps 1 to 4, **the corrected comparison of the
reports included (`REPORTS: SAME`, OZLOTTO's 53 moved marks judged exactly)**, and kept the manifest of the scratch
tree as the rebuild left it. Its step 5, every report made again with a workbook for every scored draw at 4 workers,
was stopped after 5.3 minutes: the PC's processor reached about 99 C, and the owner ended a worker himself. The job
caught that as designed (exit code 3, every report already written kept). The owner has set the processor cooler's
fan to its high setting and **wants to watch the temperatures through that same loaded step**. This task runs
TASK_T036's step 5 again, unchanged (the reports' own program's advice, "Run the same command again"), then
TASK_T036's steps 6 to 8 unchanged: what the reports' run changed against the manifest kept at TASK_T036's step 4,
the sizes, DEV's whole suite on Windows, and `git status`. TASK_T036's steps 2 and 4 are not repeated: they passed,
and the tree has since been changed only by the stopped run, which step 4 of this task judges with the rest. **What it
computes is a rehearsal and a comparison, not a result of the project.**

**What it does not do.** As TASK_T036: never the results updater (no research job is run at all); no lottery
website, no network, no `pip`, no install, no environment built; DEV's Python only as the interpreter, always
`-I -B`, with the working folder, `TMP`, `TEMP` and every output inside `D:\DELETE_ME\a_p_r_i_r\T035`; nothing written
in the real DEV tree; the real QA and PROD trees and their drives never named; no draw's numbers, forecast or score
printed or reported; the runner never ends a process and never presses Ctrl+C. The launcher task (the scope the
reviewer accepted for "T036", then "T037") becomes TASK_T038.

**Before the owner starts this task (the owner, not the runner):** `git pull --ff-only` has been done and this is a
new Claude Code conversation; nothing of the project is running; `D:\DELETE_ME\a_p_r_i_r\T035` is as TASK_T036 left
it. **About 40 to 60 minutes, and NOT unattended: the owner watches the temperatures throughout steps 4 and 6**
(step 4 perhaps 15 to 25 minutes, the suite about 15); estimates.

**The PC's heat: the reason for this task (the reviewer's T037-O01, adopted).** Have the temperature monitor open
before step 4 starts and watch it through steps 4 and 6 (the suite is a lighter load, but a long one). **Stop at
90 C**, or earlier if anything is unusual. The fan's high setting is not assumed to be enough (this PC runs a fixed
4 GHz setting, so the Windows "maximum processor state" control would not lower it).
**How to stop (the owner only; the runner never ends a process or sends Ctrl+C):**
1. Tell the runner `STOP`. It records the STOP and starts nothing more.
2. The command runs in the background, so there is no window to press Ctrl+C in. Instead, as in TASK_T036, end
   **one worker of this job, positively identified**: in Task Manager, Details, add the column "Command line"; a
   worker of this job is a `python.exe` whose command line holds `--multiprocessing-fork` and which is using
   processor time. End that one process only. **Never end the job itself** (its command line holds
   `TASK_T035_gate.py child`) **nor the watcher** (`TASK_T035_gate.py run`), and never end `python.exe` processes
   wholesale: the job, left alive, ends its other workers, keeps every report written and releases the tree's lock
   (exit code 3, `THE RUN STOPPED`), as it did in TASK_T036.
3. Wait until the job has ended (the runner says its command ended), then check in Task Manager that none of this
   job's `python.exe` processes is left, and tell the runner whether any is.
If the hardware is in imminent danger, shut the PC down safely instead. A power-off, by choice or not, is a STOP;
after any STOP nothing is rerun, cleaned up or unlocked until the web chat has looked.

**The long steps (4 and 6).** Each outlasts the ten minutes a command may run in the foreground: the runner starts
that same command, unchanged, in the background and waits for it to end. It never ends it, never presses Ctrl+C and
starts nothing else of this task while it runs.

## Owner options

- None.

## Paths

| Name | Full path |
|---|---|
| MAIN (the main repository) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality` |
| DPY (the real DEV tree's Python; section 2A item 7(b)) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe` |
| HELPER (read only) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py` |
| GATE (read only; TASK_T035's program, as reviewed) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py` |
| SCRATCH (TASK_T035's folder, used again) | `D:\DELETE_ME\a_p_r_i_r\T035` |
| TREE (TASK_T035's scratch tree, role DEV, 4 workers) | `D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV` |
| SOFT (a second copy of DEV's software, for the suite; new) | `D:\DELETE_ME\a_p_r_i_r\T035\s_DEV` |

Run each command in Git Bash exactly as written, starting from MAIN. On anything other than the expected lines and
exit code of a step: STOP (rulebook rule 10), leave the scratch folder exactly as it is, and go to step 8 (the
report). **The exit code of a step is the one its `EXIT` line prints**; a missing `EXIT` line, or a missing expected
line, is a STOP. **A `DIFFERENT`, `FAULTS`, `THE RUN STOPPED` or `STOP:` line at any step is a STOP.** Nothing is run
again.

- **What goes into the report:** every step's command, exit code and whole output, except step 4 (the program's own
  lines, the `EXIT` line and the lines the `grep` shows) and step 6 (the lines its `grep` and `tail` show). The owner
  deletes the scratch folder himself when he wishes.

## Steps

**1. The rulebook in force, the repository's state, and the files that must be as reviewed** (as TASK_T036's step 1).
```
grep -c "^\*\*Version:\*\* v0.10" CLAUDE_CODE_WORKING_FOLDER_TREE/CLAUDE.md
git rev-parse HEAD
git status --short --untracked-files=all -- a_p_r_i_r_DEV CLAUDE_CODE_WORKING_FOLDER_TREE/inbox
git rev-parse HEAD:a_p_r_i_r_DEV/src/research/work_pool.py HEAD:a_p_r_i_r_DEV/src/research/ov1_numeric.py HEAD:a_p_r_i_r_DEV/src/updater HEAD:a_p_r_i_r_DEV/src/methods/_common/canonical_encoding.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T035_gate.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/REHEARSAL_HELPER.py
git log --oneline -1 -- a_p_r_i_r_DEV
```
Expected: `1`; one commit hash (record it); no output from `git status`; then these six lines, in this order:
`4da129c23233707abe12147dfd49e152d8e5525c`,
`8706e015809c35ed889a70247ad2ac065a509d40`,
`6546fa94a3b0e31b68af227ac94618a83064d6c7`,
`246a8a2db6214fffe3fa10a1793a21c3dc97e560`,
`9b7dfc9dcb1631d23c0b416564a8b0e3fc985de0` (the program, unchanged since TASK_T036) and
`cff66cf905ced8e8ecc011a8b870c1d39ef00b58` (the scratch helper).
Then a line beginning `4dfb80a` (the living system unchanged since TASK_T035 ran). Anything else: STOP.

**2. The scratch tree holds no lock** (the stopped run released it).
```
ls "D:/DELETE_ME/a_p_r_i_r/T035/c05_DEV/records"; echo "EXIT $?"
```
Expected: the records folder's file names, among them `JOB_LOG.jsonl` and **no `TREE.lock`**, and `EXIT 0`. A
`TREE.lock` line: STOP.

**3. DEV's Python, its packages, the processors and the free space** (as TASK_T036's step 3).
```
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" environment --need-workers 4 --need-gb 10; echo "EXIT $?"
```
Expected: as TASK_T036's step 3, ending `ENVIRONMENT PASS` and `EXIT 0`.

**4. (long; the owner watches the temperatures) Every report made again with a workbook for every scored draw, 4
workers** (TASK_T036's step 5, unchanged: a measuring run).
```
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" space --need-gb 5; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" run "D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV" "D:\DELETE_ME\a_p_r_i_r\T035\run_reports.txt" --ipc reports ALL --workbooks; echo "EXIT $?"; grep -E "^(REPORTS - (START|END)|IPC \(|THE |A STOP is a STOP|REFUSED|WARNING)|: reports made: |: seconds: |calculation time|NOT CURRENT|s so far\.|still waiting for|has been with worker" "D:/DELETE_ME/a_p_r_i_r/T035/run_reports.txt"
```
Expected as TASK_T036's step 5 was to give: `free space ...`, `SPACE PASS`, `EXIT 0`; `RUN reports ALL --workbooks:
exit code 0; elapsed ...` and `MEMORY ...`; `EXIT 0`; `REPORTS - START - ...`; progress lines; for each game a
`reports made:` line, a `seconds:` line and its `calculation time` line or lines; `REPORTS - END - ... - every report
asked for is made and current.`; the two `IPC (...)` lines. A `STOP:` line, an `EXIT` other than 0, another END line
(`THE RUN STOPPED` above all), or a line with `NOT CURRENT`: STOP.

**5. What the reports' runs changed, against the manifest kept at TASK_T036's step 4, and the sizes** (TASK_T036's
step 6, unchanged; it judges the stopped run's files with the rest).
```
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" check-after-all "D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV" "D:\DELETE_ME\a_p_r_i_r\T035\manifest_after_rebuild.json"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" sizes "D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV"; echo "EXIT $?"
```
Expected as TASK_T036's step 6: `outside the reports folders: <n> files; changed, removed or added: 0`; `reports
folders: <b> files before, <a> after; removed 0; changed (the two side files apart) 0; added <k>, of which not ranking
reports 0`; for each game its `reports:` line with complete coverage, a workbook asked for every scored draw, `missing
0, unexpected 0`, every workbook a whole ZIP file, `NOT CURRENT 0; pending 0; inventory exactly current: yes`; `file
form (RAT-142): <n> files checked; faults 0`; **`AFTER ALL: PASS`**; `EXIT 0`; then each game's sizes line, `SIZES
DONE`, `EXIT 0`. Anything else: STOP.

**6. (long) DEV's whole test suite on Windows** (TASK_T036's step 7, unchanged; about 15 minutes).
```
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git ls-files a_p_r_i_r_DEV > "D:/DELETE_ME/a_p_r_i_r/T035/files_t037.txt" && cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" copy-dev "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" "D:\DELETE_ME\a_p_r_i_r\T035\files_t037.txt" "D:\DELETE_ME\a_p_r_i_r\T035\s_DEV"; echo "EXIT $?"
```
Expected: `files listed: 475; copied and read back: 475; families kept: all` (another number is fine if both are the
same), `COPY PASS`; `EXIT 0`. Then:
```
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp_suite' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp_suite' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" run-tests "D:\DELETE_ME\a_p_r_i_r\T035\s_DEV" "D:\DELETE_ME\a_p_r_i_r\T035\tmp_suite" > "D:/DELETE_ME/a_p_r_i_r/T035/suite.txt" 2>&1; echo "EXIT $?"; grep -E "^(Python:|TESTS RUN|SKIPPED|FAIL:|ERROR:)" "D:/DELETE_ME/a_p_r_i_r/T035/suite.txt"; tail -3 "D:/DELETE_ME/a_p_r_i_r/T035/suite.txt"
```
Expected: `EXIT 0`; `Python: ...`; `TESTS RUN <n>; FAILURES 0; ERRORS 0; SKIPPED <k>` (1148 in the cloud); any
`SKIPPED:` lines (recorded as printed); among the last three lines, `OK` (or `OK (skipped=<k>)`) and the `TESTS RUN`
line again. Any failure or error: STOP, and also put every block of `suite.txt` that begins `FAIL:` or `ERROR:`, up to
its next line of `-` characters, in the report. **A `SKIPPED:` line that names a test of the workers** (its name holds
`worker`, `pool` or `job_workers`): STOP.

**7. Nothing of the repository was changed by this task.**
```
git status --short --untracked-files=all -- a_p_r_i_r_DEV CLAUDE_CODE_WORKING_FOLDER_TREE doc exchange
```
Expected: no output. Anything: STOP.

**8. The report.** Write `outbox\REPORT_T037.md` in the format of `outbox\README.md`, with: the commit of step 1; each
step's command, exit code and output as "What goes into the report" says; a short table of the measurements, copied
from the lines printed and labelled as TASK_T036's step 10 says (step 4's `RUN`, `MEMORY` and two `IPC` lines: the
measuring run; its `calculation time` lines: worker wall time summed, not elapsed or CPU time; step 5's sizes: an
estimate of the largest reply for one draw; memory working sets overstate shared pages); any temperature, and any stop
and the check that no process of the job was left, that the owner tells the runner, under its own heading as the
owner's words; and what this task added to `D:\DELETE_ME\a_p_r_i_r\T035` (`files_t037.txt`, `run_reports.txt` written
over, `s_DEV`, `tmp_suite`, `suite.txt`), saying that nothing was removed. In **Observations**, any `WARNING` line and
any other warning, as printed. No draw's numbers, forecast, score or other figure of a result goes into the report.

**9. Finish.** Commit the report:
```
"E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\tools\cc_clone.py" commit-report --task T037
```
Then tell the project owner the result line, the report's path, and "please push".
