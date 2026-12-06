# TASK_T042 - worker spreading's Windows qualification on the 3900X: the gate, then real data at 10 placed workers

**Task ID:** T042. **Version:** r0, a draft for the reviewer's task review. **Date:** 6 December 2026. **Author:** the
Claude web chat (on Opus). **Rulebook v0.10** (step 1 checks), including section 2A items 3, 5 and 7(b). **Section 2A
applies to steps 2 to 19, in the new folder `D:\DELETE_ME\a_p_r_i_r\T042`.**

**Purpose.** RAT-154 (`doc/Predictive_Randomness_Worker_Spreading_Specification_v0_4.md`) section 8.3, with the
owner's decision of entry 757: one local-runner task on the owner's Ryzen 9 3900X, in two parts with machine-checked
gates between them. **Part (a), the Windows gate of the changed worker mechanism** (build `b133e8d`, FINAL BUILD PASS
in the reviewer's turn 48): the four full fingerprints of the software; DEV's whole suite on Windows, every test run,
none skipped; then the named placement tests again under a strict harness that requires every worker VERIFIED at
every count above one (1/2/4/8/10, research and reports) and shows that the every-worker test ran both its 4 and 10
cases and both mask rounds of each. **Part (b), the real-data proof at `workers = 10`, `spread = auto`**, after the
owner's thermal go: a scratch tree seeded from the real DEV tree's stored results (made by the engine the trees run
now, `7010d3cec419`); the rebuild by the new engine at 10 placed workers; the science compared by the project's own
tool (`RESULT: SAME`); the reports compared with the stored ones (TASK_T036's corrected comparison, `REPORTS: SAME`);
then every report with every workbook made again at 10 placed workers (`AFTER ALL: PASS`). Each loaded run of part (b)
must say `APPLIED: 10 of 10 workers VERIFIED`, checked by machine before the next step. **What the scratch runs
compute is a rehearsal and a comparison, not a result of the project.**

**What it does not do.** Never the results updater: the research job is started only with `--no-update` (TASK_T035's
program refuses otherwise). No lottery website, no network, no `pip`, no install, no environment built: DEV's Python is
used only as the interpreter, always `-I -B`, with the working folder, `TMP`, `TEMP` and every output inside
`D:\DELETE_ME\a_p_r_i_r\T042`. Nothing is written in the real DEV tree: its `source_data`, `results\research` and job
log are copied by reading (never its lock, another record, or its `ENVIRONMENT.ini`); step 4 and step 18 compare the
details of every file the task reads there (no file is opened for that). The real QA and PROD trees and their drives
are never named. No draw's numbers, forecast or score is printed or reported. **No new runner permission.** The
worker processes are started and ended only by the jobs and the tests themselves; **the runner never ends a process and
never presses Ctrl+C** (rulebook 2A item 6). No real-data run at 4 or 8 workers, no standalone probe run. The launchers,
the owner's own Ctrl+C, a workbook held in Excel and the inherited-lock proof are TASK_T038's.

**Before the owner starts this task (the owner, not the runner):** `git pull --ff-only` has been done and this is a
new Claude Code conversation in VS Code; nothing of the project is running; **no research job has been run in DEV
since the pull** (DEV's stored results must still be the old engine's: step 13 checks it); drive D: has at least 15 GB
free; **HWMonitor is open, both CCDs' temperatures visible, with its CSV log started** (File, Start logging, 0.5 s),
kept for the whole task. **About 1.5 to 2.5 hours, NOT unattended:** the owner watches the temperatures throughout
steps 7, 8, 14 and 18 and answers the runner at steps 10 and 17 (the suite perhaps 20 minutes; the strict tests perhaps
10; the rebuild at 10 workers perhaps 15 to 25 minutes, against 33 at 4; all reports perhaps 7 to 12 minutes, against
17 at 4 and 10 at 8 unplaced); estimates.

**The PC's heat (RAT-154 8.3; the owner's decision 757).** Stop at 90 C on any processor reading, or earlier if a
reading keeps climbing; never rely on the processor slowing itself (this PC runs a fixed 4 GHz all-core setting).
**How to stop (the owner only; the runner never ends a process and never presses Ctrl+C):**
1. Tell the runner `STOP`. It records the STOP, starts nothing more, and waits for the running command to end.
2. **During part (b)'s loaded runs (steps 14 and 18):** the job's start lines name its own process and every worker's.
   Open the run's output file (`D:\DELETE_ME\a_p_r_i_r\T042\run_rebuild.txt` for step 14,
   `...\run_reports.txt` for step 18) in Notepad, read-only: the `WORKERS:` line ends `job process <J>`, and the
   `APPLIED:` line ends `(processes <P1> ... <P10>)`. In Task Manager, Details, end **one** process whose PID you have
   matched to one of `<P1> ... <P10>` in the lines of **this** run. Never `<J>` (the job), never the watcher (its
   command line holds `TASK_T035_gate.py run`), never a process chosen by its name, its command line or a pattern,
   never `python.exe` wholesale. The job, left alive, ends its other workers, proves them gone and releases the
   scratch tree's lock (exit code 3, `THE RUN STOPPED` or `THE JOB STOPPED`). If you cannot match a PID positively, end
   nothing and tell the runner and the web chat.
3. **During part (a) (steps 7 and 8):** the tests start and end their own short-lived workers and print no start lines
   to match. If a reading reaches 90 C there, shut the PC down safely (Start, Shut down) rather than end any process.
4. Any stop, of either kind, and any power-off, chosen or not, is a **STOP of the task**: nothing is run again, cleaned
   up or unlocked until the web chat has looked (rulebook rule 10).

**The long steps (7, 8, 14 and 18).** Each may outlast the ten minutes a command may run in the foreground: the runner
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
| GATE35 (read only; TASK_T035's program, as reviewed) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py` |
| GATE42 (read only; this task's program) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T042_gate.py` |
| SCRATCH (this task's folder, new) | `D:\DELETE_ME\a_p_r_i_r\T042` |
| SOFT (a copy of DEV's committed software: the identity, the suite, the strict tests) | `D:\DELETE_ME\a_p_r_i_r\T042\s_DEV` |
| TREE (the scratch tree for part (b), role DEV, 10 workers) | `D:\DELETE_ME\a_p_r_i_r\T042\q10_DEV` |
| BACKUPS (the scratch tree's backup folder) | `D:\DELETE_ME\a_p_r_i_r\T042\backups\DEV` |

Run each command in Git Bash exactly as written, starting from MAIN. On anything other than the expected lines and
exit code of a step: STOP (rulebook rule 10), leave the scratch folder exactly as it is, and go to step 20 (the
report). **The exit code of a step is the one its `EXIT` line prints** (the program's own, taken before any `grep`,
`tail` or `cat`); a missing `EXIT` line, or a missing expected line, is a STOP. **A `DIFFERENT`, `FAULTS`, `FAIL`,
`NOT SHOWN`, `CHANGED`, `THE RUN STOPPED`, `THE JOB STOPPED` or `STOP:` line at any step is a STOP.** Nothing is run
again.

- **What goes into the report:** every step's command, exit code and whole output, except steps 7, 8, 14 and 18 (the
  lines their `grep` and `tail` show, and the `EXIT` line). The files stay in the scratch folder; the owner deletes it
  himself when he wishes.

## Steps

### Before anything: the repository and the scratch folder

**1. The rulebook in force, the repository's state, and the files that must be as reviewed.**
```
grep -c "^\*\*Version:\*\* v0.10" CLAUDE_CODE_WORKING_FOLDER_TREE/CLAUDE.md
git rev-parse HEAD
git status --short --untracked-files=all -- a_p_r_i_r_DEV CLAUDE_CODE_WORKING_FOLDER_TREE/inbox
git rev-parse HEAD:a_p_r_i_r_DEV/src/research/work_pool.py HEAD:a_p_r_i_r_DEV/src/research/tree_lock.py HEAD:a_p_r_i_r_DEV/src/research/processor_layout.py HEAD:a_p_r_i_r_DEV/src/research/research_job.py HEAD:a_p_r_i_r_DEV/src/reporting/report_job.py HEAD:a_p_r_i_r_DEV/src/research/settings.py HEAD:a_p_r_i_r_DEV/src/research/ov1_numeric.py HEAD:a_p_r_i_r_DEV/src/updater HEAD:a_p_r_i_r_DEV/src/methods/_common/canonical_encoding.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T035_gate.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/REHEARSAL_HELPER.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T042_gate.py
git log --oneline -1 -- a_p_r_i_r_DEV
```
Expected: `1`; one commit hash (record it); no output from `git status`; then these twelve lines, in this order:
`9e03b0a20dcb852bb9c364b5173b3bc55fe86808` (the worker mechanism with the placement step),
`f7414ab5adaf7f1556dd4eaa9e216d7e65bdaf60` (the lock with its latch),
`59374e3385c214e61eeb75114de0c29b2735ab14` (the layout and the plan),
`ce5db0a886e753f60b6d9cf4b721298034ad7852` (the research job),
`4a95499c5e5156ca33daee40679ccc753d1f2ec5` (the reports' job),
`9e60a7396627b27686f66e2aad1154ba4ce0895b` (the settings),
`8706e015809c35ed889a70247ad2ac065a509d40` (OV-1's arithmetic, unchanged),
`6546fa94a3b0e31b68af227ac94618a83064d6c7` (the updater's folder, unchanged),
`246a8a2db6214fffe3fa10a1793a21c3dc97e560` (the canonical encoding, unchanged),
`9b7dfc9dcb1631d23c0b416564a8b0e3fc985de0` (TASK_T035's program, unchanged since TASK_T036),
`cff66cf905ced8e8ecc011a8b870c1d39ef00b58` (the scratch helper, unchanged) and
`32c00c837c31035f2f1214a1373ecd2f3e1be255` (this task's program, as reviewed).
Then a line beginning `b133e8d` (the living system as the reviewer passed it). Anything else: STOP.

**2. The scratch folder is an ordinary folder on D:, and this task's folder is new.**
```
cd "D:/DELETE_ME" && TMP='D:\DELETE_ME' TEMP='D:\DELETE_ME' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" check-scratch "D:\DELETE_ME\a_p_r_i_r\T042"; echo "EXIT $?"
```
Expected: `SCRATCH CHECK PASS`; `EXIT 0`.

**3. DEV's Python, its packages, this PC's processors and memory, and the free space.**
```
mkdir -p "D:/DELETE_ME/a_p_r_i_r/T042/tmp" && cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" environment --need-workers 10 --need-gb 15; echo "EXIT $?"
```
Expected: as TASK_T035's step 3, with `processors: 24 (usable by this Python: 24; at least 10 needed)` (any other
usable count below 24 is not a STOP if it is at least 10, but say so in Observations: the 10-worker plan of step 14
assumes all 24) and `free space ...: <g> GB (at least 15 GB needed)`; `ENVIRONMENT PASS`; `EXIT 0`.

**4. The details of every file the task will read in the real DEV tree, before anything** (sizes and modification
times only; no file opened).
```
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T042_gate.py" outside-snapshot "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV" "D:\DELETE_ME\a_p_r_i_r\T042\outside_before.json"; echo "EXIT $?"
```
Expected: `the real DEV tree, read only: source_data <n> files; results/research <m> files; job log present`;
`snapshot kept: ...`; `SNAPSHOT MADE`; `EXIT 0`.

**5. A copy of DEV's committed software, and its four full fingerprints.**
```
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git ls-files a_p_r_i_r_DEV > "D:/DELETE_ME/a_p_r_i_r/T042/files.txt" && cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" copy-dev "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" "D:\DELETE_ME\a_p_r_i_r\T042\files.txt" "D:\DELETE_ME\a_p_r_i_r\T042\s_DEV"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T042_gate.py" identity "D:\DELETE_ME\a_p_r_i_r\T042\s_DEV" --engine dd4a3727f37d790e832ff4a3d2376c46366438355df859c7efc4936c3a86a6d7 --reporting db980cca4bebc1cadc28de233f90bb82aaaf12498e940268f8b72b9d82ab1cce --updater 69f204cea1c2cdf1ac81c94e12d6737db74cc86158e36dbe810bde5635a6512c --launchers d509ec38322be50a0a7ae2c9a61cdb7528f1def87a0c2fc3045711198d630871; echo "EXIT $?"
```
Expected: `files listed: 485; copied and read back: 485; families kept: all` (another number is fine if both numbers
on the line are the same), `COPY PASS`, `EXIT 0`; then four lines, each `<name>: <64 hexadecimal characters> (as
expected)`, `IDENTITY: PASS`, `EXIT 0`.

### Part (a): the Windows gate of the changed worker mechanism

**6. The owner is ready.** The runner says, word for word: "Part (a) starts: DEV's whole suite, then the strict
placement tests. Is HWMonitor logging, with both CCDs visible? Reply READY to start." It waits. Only the reply `READY`
continues; anything else: STOP.

**7. (long; the owner watches) DEV's whole test suite on Windows**, on the copy (its temporary trees in its own
folder).
```
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp_suite' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp_suite' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" run-tests "D:\DELETE_ME\a_p_r_i_r\T042\s_DEV" "D:\DELETE_ME\a_p_r_i_r\T042\tmp_suite" > "D:/DELETE_ME/a_p_r_i_r/T042/suite.txt" 2>&1; echo "EXIT $?"; grep -E "^(Python:|TESTS RUN|SKIPPED|FAIL:|ERROR:)" "D:/DELETE_ME/a_p_r_i_r/T042/suite.txt"; tail -3 "D:/DELETE_ME/a_p_r_i_r/T042/suite.txt"
```
Expected: `EXIT 0`; `Python: ...`; **`TESTS RUN 1207; FAILURES 0; ERRORS 0; SKIPPED 0`** (1207 at the commit this task
was written for: 1203 ran in the cloud and 4 were skipped there, all four Windows-only and needing a PC that places 8
and 10 workers; here none may be skipped; another total is a STOP); among the last three lines, `OK` and the `TESTS
RUN` line again. Any failure, error or skip: STOP, and also put every block of `suite.txt` that begins `FAIL:` or
`ERROR:`, up to its next line of `-` characters, and every `SKIPPED:` line, in the report.

**8. (long; the owner watches) The named placement tests again, under the strict harness** (the reviewer's R46-C01:
the test sources as committed, run by this task's program, which requires every worker VERIFIED at every count above
one and prints the evidence).
```
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp_strict' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp_strict' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T042_gate.py" strict-tests "D:\DELETE_ME\a_p_r_i_r\T042\s_DEV" "D:\DELETE_ME\a_p_r_i_r\T042\tmp_strict" > "D:/DELETE_ME/a_p_r_i_r/T042/strict.txt" 2>&1; echo "EXIT $?"; grep -E "^(STRICT|Python:|TEST |research job equality|reports equality|every worker|TESTS RUN|NOT SHOWN|STOP)" "D:/DELETE_ME/a_p_r_i_r/T042/strict.txt"
```
Expected: `EXIT 0`; the harness's first line and `Python: ...`; six lines `TEST <name>: PASS` (the two research
equality tests, the two reports equality tests, the every-worker test and the small pool regression); ten lines
`research job equality, <c> worker(s): <k> run(s) asserted; every APPLIED line "...": yes` and `reports equality, ...:
yes`, for `<c>` = 1, 2, 4, 8 and 10 each, `<k>` at least 1, the line for 1 being `APPLIED: inline: no worker processes`
and for `<c>` above one `APPLIED: <c> of <c> workers VERIFIED on their planned cores`; two lines `every worker's own
core, 4 workers: subtest passed; mask rounds run 2 of 2: yes` and the same for 10 workers; `TESTS RUN 6; FAILURES 0;
ERRORS 0; SKIPPED 0`; last **`STRICT: PASS`**. A `NOT SHOWN`, `STRICT: FAIL` or `STOP:` line: STOP, and also put the
whole of `strict.txt` in the report.

**9. THE GATE BETWEEN THE PARTS, by machine.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T042_gate.py" gate-a "D:\DELETE_ME\a_p_r_i_r\T042"; echo "EXIT $?"
```
Expected: `suite.txt: TESTS RUN 1207; FAILURES 0; ERRORS 0; SKIPPED 0`; `strict.txt: STRICT: PASS`; `locks in the task
folder: []`; **`GATE A: PASS`**; `EXIT 0`. Anything else: STOP; part (b) does not start.

**10. The owner's thermal go.** The runner says, word for word: "Part (a) passed. Part (b) is the 10-worker rebuild on
real data, then all reports: the heaviest load of the task. When the processor is back near idle and both CCDs read
normally, reply THERMAL GO." It waits. Only the reply `THERMAL GO` continues; anything else: STOP.

### Part (b): the real-data proof at 10 placed workers

**11. The scratch tree, and the proof that what it copies is a genuine, whole reference** (as TASK_T035's step 4,
with 10 workers).
```
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" seed "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV" "D:\DELETE_ME\a_p_r_i_r\T042\files.txt" "D:\DELETE_ME\a_p_r_i_r\T042\q10_DEV" --old-engine 7010d3cec419 --old-reporting a421106cd98c --workers 10; echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T042/q10_DEV/ENVIRONMENT.ini"
```
Expected: as TASK_T035's step 4 (the copy line with 485 and 485, `COPY PASS`; the settings, which are these twelve
lines and no others; the lines about what was copied by reading; the method flags; the environment lines; the engine
line, whose second part is `7010d3cec419...` and whose first part is the new engine, `dd4a3727f37d...`; three lines for
each game, ending `inventory exactly current: yes`); `SEED PASS`; `EXIT 0`; then the same twelve lines again:
```
[environment]
role = DEV
workers = 10
[DEV]
tree_root = D:\DELETE_ME\a_p_r_i_r\T042\q10_DEV
backup_root = D:\DELETE_ME\a_p_r_i_r\T042\backups\DEV
[QA]
tree_root = D:\DELETE_ME\a_p_r_i_r\T042\q10_QA
backup_root = D:\DELETE_ME\a_p_r_i_r\T042\backups\QA
[PROD]
tree_root = D:\DELETE_ME\a_p_r_i_r\T042\q10_PROD
backup_root = D:\DELETE_ME\a_p_r_i_r\T042\backups\PROD
```
**Every path in the settings file lies under `D:\DELETE_ME\`** (rulebook section 2A item 5): if one does not, STOP.
The file has no `spread` line, so the jobs use the default, `auto`, as the real trees will (their files get only a
`workers` line by hand). Not a STOP, but said in Observations: the environment NOT RECORDED, or a Python or package
version different from the stored results'.

**12. The backup the comparison is made against** (as TASK_T035's step 5).
```
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" backup "D:\DELETE_ME\a_p_r_i_r\T042\q10_DEV"; echo "EXIT $?"
```
Expected: `backup: D:\DELETE_ME\a_p_r_i_r\T042\backups\DEV\DEV_<date>_<time>_before_the_rebuild.zip`; a line `<n>
files; <m> MB; made in <s> s`; `BACKUP MADE`; `EXIT 0`.

**13. Nothing else of this step: the runner tells the owner** "The rebuild starts now, at 10 workers. Its start lines,
with the job's and every worker's process ID, will be in D:\DELETE_ME\a_p_r_i_r\T042\run_rebuild.txt within a minute
(open it in Notepad to read them)." and goes on at once.

**14. (long; the owner watches) The rebuild: the scratch tree's research job, both games, 10 placed workers, the
software unmodified**; then its start lines, by machine.
```
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" run "D:\DELETE_ME\a_p_r_i_r\T042\q10_DEV" "D:\DELETE_ME\a_p_r_i_r\T042\run_rebuild.txt" research --game BOTH --no-update; echo "EXIT $?"; grep -E "^(RESEARCH JOB - (START|END)|About to work:|REBUILD: |REBUILT|The job finished|THE |A STOP is a STOP|REFUSED|WARNING|Backup made:)|calculation time|s so far\.|still waiting for|has been with worker" "D:/DELETE_ME/a_p_r_i_r/T042/run_rebuild.txt"
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T042_gate.py" check-applied "D:\DELETE_ME\a_p_r_i_r\T042\run_rebuild.txt" --workers 10; echo "EXIT $?"
```
Expected, first: as TASK_T035's step 6 (`RUN research --game BOTH --no-update: exit code 0; elapsed <s> s (<m>
minutes)`, `MEMORY ...`, `EXIT 0`; `RESEARCH JOB - START - ...`, `About to work: ...`, one `REBUILD: everything`
line, progress lines, each game's `calculation time` lines, `Backup made: ..._after_job.zip`, `RESEARCH JOB - END -
...`, `REBUILT (said again) ...`, `The job finished.`). Then the check: the `WORKERS:` line (`WORKERS: 10 (from
ENVIRONMENT.ini); spread = auto (the default: ENVIRONMENT.ini names none); job process <J>`), the `AVAILABLE:` line,
the `REQUESTED:` line, which is exactly `REQUESTED: 10 workers on 10 physical cores: cores 0 6 3 9 1 7 4 10 2 8; per
cache group 3 2 3 2; no die records; the split by die is UNVERIFIED`, one `APPLIED: 10 of 10 workers VERIFIED on their
planned cores (processes ...)` line, `worker process IDs: 10, distinct 10`, **`APPLIED CHECK: PASS`**, `EXIT 0`.
An `EXIT` other than 0, no `REBUILD: everything` or `The job finished.` line, a line beginning `THE JOB STOPPED`, `A
STOP is a STOP` or `REFUSED`, or anything but `APPLIED CHECK: PASS`: STOP (**a run whose start lines do not pass
counts for nothing**). A `WARNING` line is not a STOP: recorded as printed and repeated in Observations.

**15. THE PROOF: the science the new engine made at 10 placed workers against the science the old engine made** (the
project's own tool).
```
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" compare-science "D:\DELETE_ME\a_p_r_i_r\T042\q10_DEV" "D:\DELETE_ME\a_p_r_i_r\T042\backups\DEV"; echo "EXIT $?"
```
Expected: the tool's whole output, whose last line begins **`RESULT: SAME`**; `EXIT 0`. Anything else: STOP; the whole
output goes into the report.

**16. The reports the rebuild made against the stored ones (TASK_T036's corrected comparison, the made-after marks
judged exactly); then a manifest of the tree as it now stands.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" compare-reports "D:\DELETE_ME\a_p_r_i_r\T042\q10_DEV" "D:\DELETE_ME\a_p_r_i_r\T042\backups\DEV"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" manifest "D:\DELETE_ME\a_p_r_i_r\T042\q10_DEV" "D:\DELETE_ME\a_p_r_i_r\T042\manifest_after_rebuild.json"; echo "EXIT $?"
```
Expected: as TASK_T036's step 2 and TASK_T035's step 8: for each game the staleness line (`yes`), its `reports:` line
(`missing 0, unexpected 0; ...; NOT CURRENT 0; pending 0; inventory exactly current: yes`), coverage the same as the
backup's (`yes`), files by name the same in number with none missing or extra, `RANKING REPORTS: <n> compared ...; the
same <n>` (both equal), the made-after reports judged (each `the same` as the backup once its marks are put back),
`companion texts ...: the same <n>` (equal), the print-outs present; last **`REPORTS: SAME`**; `EXIT 0`. Then
`manifest: ...`, `MANIFEST MADE`, `EXIT 0`. Anything else: STOP.

**17. The owner's thermal go, again.** The runner says, word for word: "The rebuild and its proof passed. Next: every
report with every workbook at 10 workers. When the processor is back near idle and both CCDs read normally, reply
THERMAL GO." Only `THERMAL GO` continues; anything else: STOP. Then it tells the owner: "Its start lines will be in
D:\DELETE_ME\a_p_r_i_r\T042\run_reports.txt within a minute."

**18. (long; the owner watches) Every report made again with a workbook for every scored draw, 10 placed workers** (a
measuring run: the bytes the job exchanges with its workers are counted in this run only); then its start lines, by
machine.
```
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" space --need-gb 5; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" run "D:\DELETE_ME\a_p_r_i_r\T042\q10_DEV" "D:\DELETE_ME\a_p_r_i_r\T042\run_reports.txt" --ipc reports ALL --workbooks; echo "EXIT $?"; grep -E "^(REPORTS - (START|END)|IPC \(|THE |A STOP is a STOP|REFUSED|WARNING)|: reports made: |: seconds: |calculation time|NOT CURRENT|s so far\.|still waiting for|has been with worker" "D:/DELETE_ME/a_p_r_i_r/T042/run_reports.txt"
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T042_gate.py" check-applied "D:\DELETE_ME\a_p_r_i_r\T042\run_reports.txt" --workers 10; echo "EXIT $?"
```
Expected: `free space ...: <g> GB (at least 5 GB needed)`, `SPACE PASS`, `EXIT 0`; then as TASK_T035's step 9 (`RUN
reports ALL --workbooks: exit code 0; elapsed ...`, `MEMORY ...`, `EXIT 0`; `REPORTS - START - ...`; for each game a
`reports made:` line, a `seconds:` line and its `calculation time` line or lines; `REPORTS - END - ... - every report
asked for is made and current.`; the two `IPC (...)` lines); then the check as at step 14, ending **`APPLIED CHECK:
PASS`**, `EXIT 0`. A `STOP:` line, an `EXIT` other than 0, another END line (`THE RUN STOPPED` above all), a line with
`NOT CURRENT`, or anything but `APPLIED CHECK: PASS`: STOP.

**19. What the reports' run changed, the sizes, the real DEV tree untouched, and the repository untouched.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" check-after-all "D:\DELETE_ME\a_p_r_i_r\T042\q10_DEV" "D:\DELETE_ME\a_p_r_i_r\T042\manifest_after_rebuild.json"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" sizes "D:\DELETE_ME\a_p_r_i_r\T042\q10_DEV"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T042_gate.py" outside-compare "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV" "D:\DELETE_ME\a_p_r_i_r\T042\outside_before.json"; echo "EXIT $?"
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git status --short --untracked-files=all -- a_p_r_i_r_DEV CLAUDE_CODE_WORKING_FOLDER_TREE doc exchange
```
Expected: as TASK_T035's step 10 (`outside the reports folders: <n> files; changed, removed or added: 0`; `reports
folders: ...; removed 0; changed (the two side files apart) 0; added <k>, of which not ranking reports 0`; each game's
`reports:` line with complete coverage, `missing 0, unexpected 0`, every workbook a whole ZIP, `NOT CURRENT 0; pending
0; inventory exactly current: yes`; `file form (RAT-142): <n> files checked; faults 0`; **`AFTER ALL: PASS`**; `EXIT
0`); each game's sizes line, `SIZES DONE`, `EXIT 0`; `the real DEV tree against the snapshot: <n> files then, <n> now;
added 0, removed 0, changed 0`, **`OUTSIDE: UNCHANGED`**, `EXIT 0`; and no output from `git status`. Anything else:
STOP.

### The report

**20. The report.** Write `outbox\REPORT_T042.md` in the format of `outbox\README.md`, with: the commit of step 1;
each step's command, exit code and output as "What goes into the report" says; the owner's replies at steps 6, 10 and
17, as his words; a short table of the measurements, copied from the lines printed and from nowhere else, labelled as
TASK_T035's step 13 says (step 12's `made in`; step 14's `RUN` and `MEMORY` lines, the rebuild at 10 placed workers;
its `calculation time` lines: worker wall time summed, not elapsed or CPU time; step 18's `RUN`, `MEMORY` and `IPC`
lines, the measuring run; step 19's sizes: an estimate; memory working sets overstate shared pages); beside each, the
earlier figure for comparison where the earlier reports print one (the rebuild at 4 workers, 2003 s, REPORT_T035;
all reports at 4 workers, 1041 s, REPORT_T037; at 8 unplaced, 579 s, REPORT_T039); any temperature, and any stop, that
the owner tells the runner, under its own heading as the owner's words, with whether he kept the HWMonitor log (he
commits or sends it himself: the runner copies nothing out of the scratch folder but this report); and what this task
created under `D:\DELETE_ME\` (`D:\DELETE_ME\a_p_r_i_r\T042`, with `s_DEV`, `q10_DEV`, `backups`, `tmp`, `tmp_suite`,
`tmp_strict`, `files.txt`, `outside_before.json`, `suite.txt`, `strict.txt`, `run_rebuild.txt`, `run_reports.txt`,
`manifest_after_rebuild.json`, and `gate_errors.txt` if a fault was kept), saying that nothing was removed. In
**Observations**, any `WARNING` line and any other warning, as printed, and step 3's and step 11's notes if any. No
draw's numbers, forecast, score or other figure of a result goes into the report; if a line a `grep` shows seems to
hold one, leave it out and say so in Observations.

**21. Finish.** Commit the report:
```
"E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\tools\cc_clone.py" commit-report --task T042
```
Then tell the project owner the result line, the report's path, and "please push".
