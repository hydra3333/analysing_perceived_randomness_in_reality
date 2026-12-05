# TASK_T036 - C05 continued from TASK_T035's step 8, in the same scratch folder

**Task ID:** T036. **Date:** 5 December 2026. **Author:** the Claude web chat. **Rulebook v0.10** (step 1 checks),
including section 2A items 3, 5 and 7(b) (DEV's Python as the interpreter only). **Section 2A applies to steps 2 to
9, in TASK_T035's folder `D:\DELETE_ME\a_p_r_i_r\T035`, used again.**

**Purpose.** TASK_T035 (report `outbox/REPORT_T035.md`) passed its steps 1 to 7: the rebuild by the new engine at 4
workers, and **THE PROOF, `RESULT: SAME`** for both games. It stopped at step 8, the comparison of the reports, on
OZLOTTO draw 1711 alone (16 ranking files different, 2 next-draw print-outs gone). The cause is known and is not a
fault of the build: 53 forecasts for that draw had been made before its result was on file; a rebuild makes them
again with the result on file, so they are marked "made after" (the science comparison's allowed difference
MADE_LATER, used exactly 53 times in step 7), and the reports print that mark (the "made before / after" counts, and
the next-draw print-out, which exists only for a draw forecast before its result). This is known behaviour of every
rebuild (decision log entries 412 and 413). TASK_T035's comparison did not allow for it; **its program is corrected**
(decision log entry 699): it puts the backup's marks back in its own copy of the records in memory only, makes those
draws' reports again with the system's own report maker, and requires them to be the backup's files byte for byte,
and the files on disk to be what the same maker makes from the records as they are. **This task carries on from
TASK_T035's step 8, on the same scratch tree, with no second rebuild:** it checks that the tree is exactly as the
rebuild left it, runs the corrected comparison, then TASK_T035's remaining steps 9 to 11 (all reports with all
workbooks at 4 workers, what that changed, the sizes, DEV's whole suite on Windows). **What it computes is a
rehearsal and a comparison, not a result of the project.**

**What it does not do.** As TASK_T035: never the results updater (no research job is run at all); no lottery
website, no network, no `pip`, no install, no environment built; DEV's Python only as the interpreter, always
`-I -B`, with the working folder, `TMP`, `TEMP` and every output inside `D:\DELETE_ME\a_p_r_i_r\T035`; nothing written
in the real DEV tree, and nothing more copied from it; the real QA and PROD trees and their drives never named; no
draw's numbers, forecast or score printed or reported; the runner never ends a process and never presses Ctrl+C.
The real launchers, a scratch Python environment, the owner's own Ctrl+C and a workbook held open in Excel are not in
this task: they are TASK_T037's (the scope the reviewer accepted for "T036" on 5 December is renumbered T037).

**Before the owner starts this task (the owner, not the runner):** `git pull --ff-only` has been done and this is a
new Claude Code conversation; **nothing of the project is running**; `D:\DELETE_ME\a_p_r_i_r\T035` is as TASK_T035
left it (nothing deleted or added there; step 2 checks). **Perhaps 45 to 90 minutes, unattended** (all reports with
all workbooks perhaps 20 to 45 minutes; the suite about 15 minutes); estimates, not promises. **The PC's heat:** as
for TASK_T035, watch the temperatures for the first fifteen minutes of step 5 and stop the task if anything is
unusual (a STOP); a power-off is a STOP, after which nothing is rerun, cleaned up or unlocked until the web chat has
looked.

**The long steps (5 and 7).** Each outlasts the ten minutes a command may run in the foreground: the runner starts
that same command, unchanged, in the background and waits for it to end, however long it takes. It never ends it,
never presses Ctrl+C and starts nothing else of this task while it runs.

## Owner options

- None.

## Paths

| Name | Full path |
|---|---|
| MAIN (the main repository) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality` |
| DPY (the real DEV tree's Python; section 2A item 7(b)) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe` |
| HELPER (read only) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py` |
| GATE (read only; TASK_T035's program, corrected) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py` |
| SCRATCH (TASK_T035's folder, used again) | `D:\DELETE_ME\a_p_r_i_r\T035` |
| TREE (TASK_T035's scratch tree, role DEV, 4 workers) | `D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV` |
| BACKUPS (its backup folder) | `D:\DELETE_ME\a_p_r_i_r\T035\backups\DEV` |
| SOFT (a second copy of DEV's software, for the suite; new) | `D:\DELETE_ME\a_p_r_i_r\T035\s_DEV` |

Run each command in Git Bash exactly as written, starting from MAIN. On anything other than the expected lines and
exit code of a step: STOP (rulebook rule 10), leave the scratch folder exactly as it is, and go to step 10 (the
report). **The exit code of a step is the one its `EXIT` line prints**; a missing `EXIT` line, or a missing expected
line, is a STOP. **A `DIFFERENT`, `FAULTS` or `STOP:` line at any step is a STOP.** Nothing is run again.

- **What goes into the report:** every step's command, exit code and whole output, except step 5 (the program's own
  lines, the `EXIT` line and the lines the `grep` shows) and step 7 (the lines its `grep` and `tail` show). A
  `STOP: an unexpected fault: ...` line is reported as printed; the account it names (`gate_errors.txt`) stays in
  the scratch folder. The owner deletes the scratch folder himself when he wishes.

## Steps

**1. The rulebook in force, the repository's state, and the files that must be as reviewed.**
```
grep -c "^\*\*Version:\*\* v0.10" CLAUDE_CODE_WORKING_FOLDER_TREE/CLAUDE.md
git rev-parse HEAD
git status --short --untracked-files=all -- a_p_r_i_r_DEV CLAUDE_CODE_WORKING_FOLDER_TREE/inbox
git rev-parse HEAD:a_p_r_i_r_DEV/src/research/work_pool.py HEAD:a_p_r_i_r_DEV/src/research/ov1_numeric.py HEAD:a_p_r_i_r_DEV/src/updater HEAD:a_p_r_i_r_DEV/src/methods/_common/canonical_encoding.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T035_gate.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/REHEARSAL_HELPER.py
git log --oneline -1 -- a_p_r_i_r_DEV
```
Expected: `1`; one commit hash (record it); no output from `git status`; then these six lines, in this order:
`4da129c23233707abe12147dfd49e152d8e5525c` (the worker mechanism),
`8706e015809c35ed889a70247ad2ac065a509d40` (OV-1's arithmetic),
`6546fa94a3b0e31b68af227ac94618a83064d6c7` (the updater's folder),
`246a8a2db6214fffe3fa10a1793a21c3dc97e560` (the canonical encoding),
`9b7dfc9dcb1631d23c0b416564a8b0e3fc985de0` (the program, as corrected and reviewed) and
`cff66cf905ced8e8ecc011a8b870c1d39ef00b58` (the scratch helper).
Then, from `git log`, the last commit that changed the living system: a line beginning `4dfb80a`, as
when TASK_T035 ran. Anything else: STOP.

**2. TASK_T035's scratch tree is exactly as its rebuild left it, holds no lock, and its software is the committed
software.**
```
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git ls-files a_p_r_i_r_DEV > "D:/DELETE_ME/a_p_r_i_r/T035/files_t036.txt" && cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" resume-check "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" "D:\DELETE_ME\a_p_r_i_r\T035\files_t036.txt" "D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV" "D:\DELETE_ME\a_p_r_i_r\T035\backups\DEV"; echo "EXIT $?"
```
Expected: `real path of the scratch folder: D:\DELETE_ME; folders on the way that are links or junctions: []`;
`the tree's lock file: none`; `the tree against its job's own backup DEV_20261205_120442_after_job.zip: <n> files in
the backup, <n> in the tree; changed 0, gone 0, new 0` (both numbers the same); `the tree's software against the
repository's committed software: 475 files listed; different or missing 0` (another count is fine if the last
number is 0); `RESUME CHECK PASS`; `EXIT 0`. Anything else (a lock present above all): STOP.

**3. DEV's Python, its packages, the processors and the free space.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" environment --need-workers 4 --need-gb 10; echo "EXIT $?"
```
Expected as TASK_T035's step 3: the Python version and folder; `processors: 24 (usable by this Python: 24; at least
4 needed)`; the line naming `[2, 4]`; `numpy`, `scipy`, `xlsxwriter`, `psutil` with their versions; `physical
memory: ...`; `free space ...: <g> GB (at least 10 GB needed)`; `ENVIRONMENT PASS`; `EXIT 0`.

**4. The corrected comparison of the reports the rebuild made with the stored ones (TASK_T035's step 8); then a
manifest of the tree as it now stands.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" compare-reports "D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV" "D:\DELETE_ME\a_p_r_i_r\T035\backups\DEV"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" manifest "D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV" "D:\DELETE_ME\a_p_r_i_r\T035\manifest_after_rebuild.json"; echo "EXIT $?"
```
Expected: `the backup compared with: DEV_20261205_113258_before_the_rebuild.zip`. For **POWERBALL** the lines of
TASK_T035's report, with the new line `POWERBALL: forecasts made before their result in the backup and marked made
after it by the rebuild (the science comparison's MADE_LATER): 0`, then `...: files by name: 13034 in the backup,
13034 in the tree; in the backup only 0; in the tree only 0; not explained 0; ...: missing 0; not in the backup 0`,
`...: RANKING REPORTS: 13022 compared (...); the same 13022`. For **OZLOTTO**: the staleness, `reports:` (ending
`inventory exactly current: yes`) and coverage lines as in TASK_T035; then **`OZLOTTO: forecasts made before their
result in the backup and marked made after it by the rebuild (the science comparison's MADE_LATER): 53, of <m>
methods, for draws 1711; ranking reports that count them: those of 1 draws (1711)`** (53 is the number step 7 of
TASK_T035 printed as `MADE_LATER 53`; any other number is a STOP); `OZLOTTO: the report maker run in this process on
the records as they are gives the files on disk for those draws, byte for byte: <k> of <k>` (both numbers the same);
`OZLOTTO: with those 53 marks put back (in memory only), the system's own report maker made the reports of 1 draws
again: <k> files`; the two folders; `OZLOTTO: files by name: 5229 in the backup, 5227 in the tree; in the backup
only 2 (each the next-draw print-out of a draw whose forecasts the rebuild marked made after its result); in the
tree only 0; not explained 0; against the names the system's rules give with the marks put back: missing 0; not in
the backup 0`; `OZLOTTO: RANKING REPORTS: 5215 compared (...); the same 5215 (<k> of them compared as made again with
the marks put back; 16 of those are other bytes on disk, by the marks alone)`; the companion texts the same 4 of 4;
the print-outs line; last **`REPORTS: SAME`**; `EXIT 0`. Then `manifest: <n> files, <m> MB, kept in
D:\DELETE_ME\a_p_r_i_r\T035\manifest_after_rebuild.json`; `MANIFEST MADE`; `EXIT 0`.
`REPORTS: DIFFERENT`, `NOT COMPARED` or a `STOP:` line: STOP. (The making in memory takes a minute or two.)

**5. (long) Every report made again with a workbook for every scored draw, 4 workers** (TASK_T035's step 9: a
measuring run).
```
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" space --need-gb 5; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" run "D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV" "D:\DELETE_ME\a_p_r_i_r\T035\run_reports.txt" --ipc reports ALL --workbooks; echo "EXIT $?"; grep -E "^(REPORTS - (START|END)|IPC \(|THE |A STOP is a STOP|REFUSED|WARNING)|: reports made: |: seconds: |calculation time|NOT CURRENT|s so far\.|still waiting for|has been with worker" "D:/DELETE_ME/a_p_r_i_r/T035/run_reports.txt"
```
Expected as TASK_T035's step 9: `free space ...`, `SPACE PASS`, `EXIT 0`; `RUN reports ALL --workbooks: exit code 0;
elapsed ...` and `MEMORY ...`; `EXIT 0`; `REPORTS - START - ...`; any progress lines; for each game a `reports
made:` line, a `seconds:` line and its `calculation time` line or lines; `REPORTS - END - ... - every report asked
for is made and current.`; the two `IPC (...)` lines. A `STOP:` line, an `EXIT` other than 0, another END line, or
a line with `NOT CURRENT`: STOP.

**6. What the reports' run changed, against the manifest of step 4, and the sizes** (TASK_T035's step 10).
```
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" check-after-all "D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV" "D:\DELETE_ME\a_p_r_i_r\T035\manifest_after_rebuild.json"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" sizes "D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV"; echo "EXIT $?"
```
Expected as TASK_T035's step 10: `outside the reports folders: <n> files; changed, removed or added: 0`; `reports
folders: <b> files before, <a> after; removed 0; changed (the two side files apart) 0; added <k>, of which not
ranking reports 0`; for each game its `reports:` line with complete coverage, a workbook asked for every scored
draw, `missing 0, unexpected 0`, every workbook a whole ZIP file, `NOT CURRENT 0; pending 0; inventory exactly
current: yes`; `file form (RAT-142): <n> files checked; faults 0`; **`AFTER ALL: PASS`**; `EXIT 0`; then each game's
sizes line, `SIZES DONE`, `EXIT 0`. Anything else: STOP.

**7. (long) DEV's whole test suite on Windows** (TASK_T035's step 11; about 15 minutes).
```
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" copy-dev "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" "D:\DELETE_ME\a_p_r_i_r\T035\files_t036.txt" "D:\DELETE_ME\a_p_r_i_r\T035\s_DEV"; echo "EXIT $?"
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

**8. Nothing of the repository was changed by this task.**
```
git status --short --untracked-files=all -- a_p_r_i_r_DEV CLAUDE_CODE_WORKING_FOLDER_TREE doc exchange
```
Expected: no output. Anything: STOP.

**9. (No command.)** The runner confirms that it ran nothing in step 1 to 8 but the commands given.

**10. The report.** Write `outbox\REPORT_T036.md` in the format of `outbox\README.md`, with: the commit of step 1;
each step's command, exit code and output as "What goes into the report" says; a short table of the measurements,
copied from the lines printed and labelled as TASK_T035's step 13 says (step 5's `RUN`, `MEMORY` and two `IPC`
lines: the measuring run; its `calculation time` lines: worker wall time summed, not elapsed or CPU time; step 6's
sizes: an estimate of the largest reply for one draw; memory working sets overstate shared pages); and, at the end,
what this task added to `D:\DELETE_ME\a_p_r_i_r\T035` (`files_t036.txt`, `manifest_after_rebuild.json`,
`run_reports.txt`, `s_DEV`, `tmp_suite`, `suite.txt`, and `gate_errors.txt` if a fault was kept), saying that
nothing was removed. In **Observations**, any `WARNING` line and any other warning, as printed. No draw's numbers,
forecast, score or other figure of a result goes into the report.

**11. Finish.** Commit the report:
```
"E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\tools\cc_clone.py" commit-report --task T036
```
Then tell the project owner the result line, the report's path, and "please push".
