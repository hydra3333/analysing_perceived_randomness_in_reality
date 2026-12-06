# TASK_T042 - worker spreading's Windows qualification on the 3900X: the gate, then real data at 10 placed workers

**Task ID:** T042. **Version:** r1, for the reviewer's focused recheck. **Date:** 6 December 2026. **Author:** the
Claude web chat (on Opus). **Rulebook v0.10** (step 1 checks), including section 2A items 3, 5 and 7(b). **Section 2A
applies to steps 2 to 20, in the new folder `D:\DELETE_ME\a_p_r_i_r\T042`.** r1 makes the corrections of the
reviewer's turn 50 (R50-B01, R50-B02, C01 to C03) and the owner's direction of that turn (decision log entry 768:
`spread = auto` written explicitly in the scratch tree, as in the real trees); r0's structure is unchanged.

**Purpose.** RAT-154 (`doc/Predictive_Randomness_Worker_Spreading_Specification_v0_4.md`) section 8.3, with the
owner's decisions of entries 757 and 768: one local-runner task on the owner's Ryzen 9 3900X, in two parts with
machine-checked gates between them. **Part (a), the Windows gate of the changed worker mechanism** (build `b133e8d`,
FINAL BUILD PASS in the reviewer's turn 48): the four full fingerprints of the software; DEV's whole suite on Windows,
every test run, none skipped; then the named placement tests again under a strict harness that requires every worker
VERIFIED at every count above one (1/2/4/8/10, research and reports) and shows that the every-worker test ran both its
4 and 10 cases and both mask rounds of each; then a gate that checks all of this line by line from the kept outputs.
**Part (b), the real-data proof at `workers = 10` and `spread = auto`, both written in the scratch tree's settings
file**, after the owner's thermal go: a scratch tree seeded from the real DEV tree's stored results (made by the engine
the trees run now, `7010d3cec419`); the rebuild by the new engine at 10 placed workers; the science compared by the
project's own tool (`RESULT: SAME`); the reports compared with the stored ones (TASK_T036's corrected comparison,
`REPORTS: SAME`); then every report with every workbook made again at 10 placed workers (`AFTER ALL: PASS`). Each
loaded run of part (b) must show this PC's whole processor, the 3900X's plan and `APPLIED: 10 of 10 workers VERIFIED`
with 10 distinct worker processes, checked by machine before the next step. **What the scratch runs compute is a
rehearsal and a comparison, not a result of the project.**

**What it does not do.** Never the results updater: the research job is started only with `--no-update` (TASK_T035's
program refuses otherwise). No lottery website, no network, no `pip`, no install, no environment built: DEV's Python is
used only as the interpreter, always `-I -B`, with the working folder, `TMP`, `TEMP` and every output inside
`D:\DELETE_ME\a_p_r_i_r\T042`. Nothing is written in the real DEV tree. **What the task reads there:** its committed
software (by `git ls-files`; checked by Git's own status at steps 1 and 20 and by the blobs and fingerprints), and,
by reading, its `source_data`, `results\research` and job log `records\JOB_LOG.jsonl` (copied) and its method flags
under `src\methods` (compared by the seed); it only looks whether a `REPORT_SETTINGS.ini` exists (never opened). It
never reads its lock, another record, or its `ENVIRONMENT.ini`. Steps 4 and 20 compare the names, sizes and
modification times of those data, results, log and flag files and the existence of `REPORT_SETTINGS.ini` (no file is
opened for that): bounded evidence that finds files added, removed or written in the ordinary way, not a proof of
content (a change that keeps a file's size and puts its time back would not be seen); the seed's own checks prove what
was copied. The real QA and PROD trees and their drives are never named. No draw's numbers, forecast or score is
printed or reported. **No new runner permission.** The worker processes are started and ended only by the jobs and the
tests themselves; **the runner never ends a process and never presses Ctrl+C** (rulebook 2A item 6). No real-data run
at 4 or 8 workers, no standalone probe run. The launchers, the owner's own Ctrl+C, a workbook held in Excel and the
inherited-lock proof are TASK_T038's.

**Before the owner starts this task (the owner, not the runner):** `git pull --ff-only` has been done and this is a
new Claude Code conversation in VS Code; nothing of the project is running; **no research job has been run in DEV
since the pull** (DEV's stored results must still be the old engine's: step 11 checks it); drive D: has at least 15 GB
free; **HWMonitor is open, both CCDs' temperatures visible, with its CSV log started** (File, Start logging, 0.5 s),
kept for the whole task. **About 1.5 to 2.5 hours, NOT unattended:** the owner watches the temperatures throughout
steps 7, 8, 15 and 19 and answers the runner at steps 6, 10 and 18. The times are estimates, not promises (the suite
perhaps 20 minutes; the strict tests perhaps 10; the rebuild at 10 workers perhaps 15 to 25 minutes, against 33 at 4;
all reports perhaps 7 to 12 minutes, against 17 at 4 and 10 at 8 unplaced), and a balanced placement does not promise
a temperature.

**The PC's heat (RAT-154 8.3; the owner's decision 757; owner option O01).** The same rule in both parts, from the
first command to the last, whether or not a run's start lines have appeared: stop at 90 C on any processor reading,
or earlier if a reading keeps climbing; never rely on the processor slowing itself (this PC runs a fixed 4 GHz
all-core setting). Heat protection never waits for a process ID. **How to stop (the owner only; the runner never ends
a process, never presses Ctrl+C, never shuts the PC down):**
1. Tell the runner `STOP`. It records the STOP and the owner's words, starts nothing more, and waits for the running
   command to end.
2. **If the running command is a loaded run of part (b) (step 15 or 19) and its start lines are already there:** open
   the run's output file (`D:\DELETE_ME\a_p_r_i_r\T042\run_rebuild.txt` for step 15, `...\run_reports.txt` for step
   19) in Notepad, read-only: the `WORKERS:` line ends `job process <J>`, and the `APPLIED:` line ends `(processes <P1>
   ... <P10>)`. In Task Manager, Details, end **one** process whose PID you have matched to one of `<P1> ... <P10>` in
   the lines of **this** run. Never `<J>` (the job), never the watcher (its command line holds `TASK_T035_gate.py
   run`), never a process chosen by its name, its command line or a pattern, never `python.exe` wholesale. The job,
   left alive, ends its other workers and waits for them. If it proves them all gone it releases the scratch tree's
   lock (exit code 3, `THE RUN STOPPED` or `THE JOB STOPPED`); if it cannot prove one gone it keeps the lock (exit code
   5, the lock left as a record). Either is the expected end of a stop; **the runner never removes a kept lock** and
   never ends another process.
3. **Option O01, only with the owner's agreement given with the GO for this task:** whenever no worker's PID can be
   matched positively (all of part (a), steps 7 and 8, whose tests start and end their own short-lived workers and
   print no start lines; a loaded run before its start lines appear; or a PID that cannot be matched) and the heat
   demands it at once, the owner shuts the PC down safely himself (Start, Shut down) as equipment protection. Without
   that agreement, the owner ends nothing there and tells the runner `STOP` only. It is never a program's action, never
   automatic, and never a way to complete or qualify a stopped test.
4. Any stop, of either kind, and any power-off, chosen or not, is a **STOP of the task** (rulebook rule 10): nothing is
   run again, retried, cleaned up or unlocked, no after-check is run (not even step 20's comparison: the snapshot of
   step 4 and every output stay as they are in the scratch folder), until the web chat has looked; the runner goes to
   the report (step 21).

**The long steps (7, 8, 15 and 19).** Each may outlast the ten minutes a command may run in the foreground: the runner
starts that same command, unchanged, in the background and waits for it to end, however long it takes. It never ends
it, never presses Ctrl+C and starts nothing else of this task while it runs.

## Owner options

- **O01 (asked with the GO):** "During this task, when no worker's PID can be matched positively and the heat demands
  it at once, I may shut the PC down safely myself as equipment protection; it ends the task as a STOP." Agreed or not
  agreed, as the owner's GO says. Not agreed: the owner tells the runner `STOP` and ends nothing in that case.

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
| TREE (the scratch tree for part (b), role DEV, 10 workers, spread auto) | `D:\DELETE_ME\a_p_r_i_r\T042\q10_DEV` |
| BACKUPS (the scratch tree's backup folder) | `D:\DELETE_ME\a_p_r_i_r\T042\backups\DEV` |

Run each command in Git Bash exactly as written, starting from MAIN. **A step with more than one command:** run its
commands one at a time, in order, and check each one's `EXIT` line and expected lines before the next; if one is not
as expected, the step's later commands are not run, not even a check. On anything other than the expected lines and
exit code of a step: STOP (rulebook rule 10), leave the scratch folder exactly as it is, and go to step 21 (the
report). **The exit code of a command is the one its `EXIT` line prints** (the program's own, taken before any `grep`,
`tail` or `cat`); a missing `EXIT` line, or a missing expected line, is a STOP. **These lines are a STOP at any step**
(the whole line, or its beginning, as written; not the same words inside a passing line, such as `NOT CURRENT 0;` in a
reports line or `OUTSIDE: UNCHANGED`): a line beginning `STOP:`, `NOT SHOWN:`, `REFUSED`, `THE RUN STOPPED`, `THE JOB
STOPPED` or `A STOP is a STOP`; the lines `GATE A: FAIL`, `STRICT: FAIL`, `APPLIED CHECK: FAIL`, `IDENTITY: DIFFERENT`,
`OUTSIDE: CHANGED`, `REPORTS: DIFFERENT`, `AFTER ALL: FAULTS`; a line beginning `RESULT: DIFFERENT` or `RESULT: NOT
COMPARED`; and a `NOT CURRENT` count other than 0. Nothing is run again.

- **What goes into the report:** every step's command, exit code and whole output, exactly as printed, except steps 7,
  8, 15 and 19 (the lines their `grep` and `tail` show, and the `EXIT` line). The files stay in the scratch folder; the
  owner deletes it himself when he wishes.

## Steps

### Before anything: the repository and the scratch folder

**1. The rulebook in force, the repository's state, and the files that must be as reviewed** (read here; kept in the
scratch folder and checked by machine at steps 4 and 9).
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
`40cad7c5a9c31e1f98e6a2a7f4fef330642a9a74` (this task's program, r1, as the reviewer rechecks it; step 9 also
checks it against the bytes of the file that runs).
Then a line beginning `b133e8d` (the living system as the reviewer passed it). Anything else: STOP.

**2. The scratch folder is an ordinary folder on D:, and this task's folder is new.**
```
cd "D:/DELETE_ME" && TMP='D:\DELETE_ME' TEMP='D:\DELETE_ME' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" check-scratch "D:\DELETE_ME\a_p_r_i_r\T042"; echo "EXIT $?"
```
Expected: `SCRATCH CHECK PASS`; `EXIT 0`.

**3. DEV's Python, its packages, this PC's processors and memory, and the free space: all 24 logical processors
usable** (the 10-worker plan of steps 15 and 19 is the whole 3900X's; a changed affinity setting is a STOP here,
before any expensive work, and is not repaired).
```
mkdir -p "D:/DELETE_ME/a_p_r_i_r/T042/tmp" && cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" environment --need-workers 24 --need-gb 15; echo "EXIT $?"
```
Expected: as TASK_T035's step 3, with exactly `processors: 24 (usable by this Python: 24; at least 24 needed)` and
`free space ...: <g> GB (at least 15 GB needed)`; `ENVIRONMENT PASS`; `EXIT 0`. Fewer than 24 usable (the program
refuses: `STOP: ...`), or a total other than 24: STOP.

**4. Before anything else: the details of what the task will read in the real DEV tree (names, sizes and modification
times only; no file opened), and the repository's blobs kept for the gate.** Two commands, one at a time.
```
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T042_gate.py" outside-snapshot "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV" "D:\DELETE_ME\a_p_r_i_r\T042\outside_before.json"; echo "EXIT $?"
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git rev-parse HEAD:a_p_r_i_r_DEV/src/research/work_pool.py HEAD:a_p_r_i_r_DEV/src/research/tree_lock.py HEAD:a_p_r_i_r_DEV/src/research/processor_layout.py HEAD:a_p_r_i_r_DEV/src/research/research_job.py HEAD:a_p_r_i_r_DEV/src/reporting/report_job.py HEAD:a_p_r_i_r_DEV/src/research/settings.py HEAD:a_p_r_i_r_DEV/src/research/ov1_numeric.py HEAD:a_p_r_i_r_DEV/src/updater HEAD:a_p_r_i_r_DEV/src/methods/_common/canonical_encoding.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T035_gate.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/REHEARSAL_HELPER.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T042_gate.py > "D:/DELETE_ME/a_p_r_i_r/T042/repository.txt" && git log --format=%H -1 -- a_p_r_i_r_DEV >> "D:/DELETE_ME/a_p_r_i_r/T042/repository.txt"; echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T042/repository.txt"
```
Expected, first: `the real DEV tree, read only: source_data <n> files; results/research <m> files; method flags <f>;
job log present; REPORT_SETTINGS.ini absent`; `snapshot kept: ...`; `SNAPSHOT MADE`; `EXIT 0`. Then `EXIT 0` and
thirteen lines: the twelve blobs of step 1, in its order, and `b133e8d75bd1b6c491502dc6c61f03767793482c`.

**5. A copy of DEV's committed software, and its four full fingerprints** (kept in `identity.txt` for the gate). Two
commands, one at a time.
```
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git ls-files a_p_r_i_r_DEV > "D:/DELETE_ME/a_p_r_i_r/T042/files.txt" && cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" copy-dev "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" "D:\DELETE_ME\a_p_r_i_r\T042\files.txt" "D:\DELETE_ME\a_p_r_i_r\T042\s_DEV"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T042_gate.py" identity "D:\DELETE_ME\a_p_r_i_r\T042\s_DEV" > "D:/DELETE_ME/a_p_r_i_r/T042/identity.txt" 2>&1; echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T042/identity.txt"
```
Expected: `files listed: 485; copied and read back: 485; families kept: all` (another number is fine if both numbers
on the line are the same), `COPY PASS`, `EXIT 0`; then `EXIT 0` and four lines, each `<name>: <64 hexadecimal
characters> (as expected)`, for `engine` (`dd4a3727f37d...`), `reporting` (`db980cca4beb...`), `updater`
(`69f204cea1c2...`) and `launchers` (`d509ec38322b...`), then `IDENTITY: PASS`.

### Part (a): the Windows gate of the changed worker mechanism

**6. The owner is ready.** The runner says, word for word: "Part (a) starts: DEV's whole suite, then the strict
placement tests. Is HWMonitor logging, with both CCDs visible? Reply READY to start." It waits. Only the reply `READY`
continues; anything else: STOP.

**7. (long; the owner watches) DEV's whole test suite on Windows**, on the copy (its temporary trees in its own
folder).
```
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp_suite' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp_suite' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" run-tests "D:\DELETE_ME\a_p_r_i_r\T042\s_DEV" "D:\DELETE_ME\a_p_r_i_r\T042\tmp_suite" > "D:/DELETE_ME/a_p_r_i_r/T042/suite.txt" 2>&1; echo "EXIT $?"; grep -E "^(Python:|Ran |TESTS RUN|SKIPPED|FAIL:|ERROR:)" "D:/DELETE_ME/a_p_r_i_r/T042/suite.txt"; tail -3 "D:/DELETE_ME/a_p_r_i_r/T042/suite.txt"
```
Expected: `EXIT 0`; `Python: ...`; `Ran 1207 tests in <s>s`; **`TESTS RUN 1207; FAILURES 0; ERRORS 0; SKIPPED 0`**
(1207 at the commit this task was written for: 1203 ran in the cloud and 4 were skipped there, all four Windows-only
and needing a PC that places 8 and 10 workers; here none may be skipped; another total is a STOP); the last three
lines an empty line, `OK` and the `TESTS RUN` line again. Any failure, error or skip: STOP, and also put every block
of `suite.txt` that begins `FAIL:` or `ERROR:`, up to its next line of `-` characters, and every `SKIPPED:` line, in
the report.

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

**9. THE GATE BETWEEN THE PARTS, by machine, from the kept outputs** (the reviewer's R50-B02: `repository.txt` the
twelve blobs and DEV's last commit exactly, the twelfth checked against the bytes of the program that runs;
`identity.txt` the four fingerprints exactly; `suite.txt` exactly one summary of 1207 tests with none failed, in error
or skipped, `Ran 1207 tests` and `OK`; `strict.txt` every line of step 8's evidence exactly once and `STRICT: PASS`
last; no lock).
```
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T042_gate.py" gate-a "D:\DELETE_ME\a_p_r_i_r\T042"; echo "EXIT $?"
```
Expected: `repository.txt: 13 lines (want 13); not as reviewed: []`; `identity.txt: the four fingerprints as expected
and IDENTITY: PASS: yes`; `suite.txt: ['TESTS RUN 1207; FAILURES 0; ERRORS 0; SKIPPED 0']`; `strict.txt: 19 lines of
evidence each exactly once, STRICT: PASS last: yes`; `locks in the task folder: []`; **`GATE A: PASS`**; `EXIT 0`.
Anything else: STOP; part (b) does not start.

**10. The owner's thermal go.** The runner says, word for word: "Part (a) passed. Part (b) is the 10-worker rebuild on
real data, then all reports: the heaviest load of the task. When the processor is back near idle and both CCDs read
normally, reply THERMAL GO." It waits. Only the reply `THERMAL GO` continues; anything else: STOP.

### Part (b): the real-data proof at 10 placed workers

**11. The scratch tree, and the proof that what it copies is a genuine, whole reference** (as TASK_T035's step 4,
with 10 workers; TASK_T035's program unchanged, so its settings file has no `spread` line yet: step 12 writes it).
```
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" seed "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV" "D:\DELETE_ME\a_p_r_i_r\T042\files.txt" "D:\DELETE_ME\a_p_r_i_r\T042\q10_DEV" --old-engine 7010d3cec419 --old-reporting a421106cd98c --workers 10; echo "EXIT $?"
```
Expected: as TASK_T035's step 4 (the copy line with 485 and 485, `COPY PASS`; the settings, which are these twelve
lines and no others:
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
then `every path above lies under D:\DELETE_ME`; the lines about what was copied by reading; the method flags, none
different; the environment lines; the engine line, whose second part is `7010d3cec419...` and whose first part is the
new engine, `dd4a3727f37d...`; three lines for each game, ending `inventory exactly current: yes`); `SEED PASS`; `EXIT
0`. Not a STOP, but said in Observations: the environment NOT RECORDED, or a Python or package version different from
the stored results'.

**12. The scratch tree's settings with the explicit `spread = auto`** (the owner's direction, decision log entry 768,
as in the real trees; the reviewer's R50-B01). This task's program writes the file again only if it is exactly the
twelve lines of step 11; it adds `spread = auto` after `workers = 10`, reads the file back, and reads it as a job does
(the tree's own settings module).
```
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T042_gate.py" settings "D:\DELETE_ME\a_p_r_i_r\T042\q10_DEV" --workers 10; echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T042/q10_DEV/ENVIRONMENT.ini"
```
Expected: the thirteen lines below, then `13 lines, CRLF, read back the same; every path above lies under
D:\DELETE_ME`, `read by the tree's own settings module: role DEV; workers 10; spread auto; origins ('from
ENVIRONMENT.ini', 'from ENVIRONMENT.ini')`, **`SETTINGS PASS`**, `EXIT 0`; then the same thirteen lines from the file:
```
[environment]
role = DEV
workers = 10
spread = auto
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

**13. The backup the comparison is made against** (as TASK_T035's step 5).
```
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" backup "D:\DELETE_ME\a_p_r_i_r\T042\q10_DEV"; echo "EXIT $?"
```
Expected: `backup: D:\DELETE_ME\a_p_r_i_r\T042\backups\DEV\DEV_<date>_<time>_before_the_rebuild.zip`; a line `<n>
files; <m> MB; made in <s> s`; `BACKUP MADE`; `EXIT 0`.

**14. Nothing else of this step: the runner tells the owner** "The rebuild starts now, at 10 workers. Its start lines,
with the job's and every worker's process ID, will be in D:\DELETE_ME\a_p_r_i_r\T042\run_rebuild.txt once the job has
started its workers (usually within a minute or two, but not promised; open the file in Notepad, read-only, to read
them). Until they are there, no worker PID can be matched." and goes on at once.

**15. (long; the owner watches) The rebuild: the scratch tree's research job, both games, 10 placed workers, the
software unmodified**; then its start lines, by machine. Two commands, one at a time.
```
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" run "D:\DELETE_ME\a_p_r_i_r\T042\q10_DEV" "D:\DELETE_ME\a_p_r_i_r\T042\run_rebuild.txt" research --game BOTH --no-update; echo "EXIT $?"; grep -E "^(RESEARCH JOB - (START|END)|About to work:|REBUILD: |REBUILT|The job finished|THE |A STOP is a STOP|REFUSED|WARNING|Backup made:)|calculation time|s so far\.|still waiting for|has been with worker" "D:/DELETE_ME/a_p_r_i_r/T042/run_rebuild.txt"
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T042_gate.py" check-applied "D:\DELETE_ME\a_p_r_i_r\T042\run_rebuild.txt" --workers 10; echo "EXIT $?"
```
Expected, first: as TASK_T035's step 6 (`RUN research --game BOTH --no-update: exit code 0; elapsed <s> s (<m>
minutes)`, `MEMORY ...`, `EXIT 0`; `RESEARCH JOB - START - ...`, `About to work: ...`, one `REBUILD: everything`
line, progress lines, each game's `calculation time` lines, `Backup made: ..._after_job.zip`, `RESEARCH JOB - END -
...`, `REBUILT (said again) ...`, `The job finished.`). An `EXIT` other than 0, no `REBUILD: everything` or `The job
finished.` line, or a STOP line: STOP, and the check is not run. Then the check: the four start lines, each once and
in this order: `WORKERS: 10 (from ENVIRONMENT.ini); spread = auto (from ENVIRONMENT.ini); job process <J>`, exactly
`AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or
more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records`, exactly `REQUESTED: 10 workers on 10
physical cores: cores 0 6 3 9 1 7 4 10 2 8; per cache group 3 2 3 2; no die records; the split by die is UNVERIFIED`,
and `APPLIED: 10 of 10 workers VERIFIED on their planned cores (processes <P1> ... <P10>)`; then `job process <J>;
worker process IDs: 10, positive 10, distinct 10, the job's among them 0`, **`APPLIED CHECK: PASS`**, `EXIT 0`.
Anything but `APPLIED CHECK: PASS`: STOP (**a run whose start lines do not pass counts for nothing**). A `WARNING`
line is not a STOP: recorded as printed and repeated in Observations.

**16. THE PROOF: the science the new engine made at 10 placed workers against the science the old engine made** (the
project's own tool).
```
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" compare-science "D:\DELETE_ME\a_p_r_i_r\T042\q10_DEV" "D:\DELETE_ME\a_p_r_i_r\T042\backups\DEV"; echo "EXIT $?"
```
Expected: the tool's whole output, whose last line begins **`RESULT: SAME`**; `EXIT 0`. Anything else: STOP; the whole
output goes into the report.

**17. The reports the rebuild made against the stored ones (TASK_T036's corrected comparison, the made-after marks
judged exactly); then a manifest of the tree as it now stands.** Two commands, one at a time.
```
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" compare-reports "D:\DELETE_ME\a_p_r_i_r\T042\q10_DEV" "D:\DELETE_ME\a_p_r_i_r\T042\backups\DEV"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" manifest "D:\DELETE_ME\a_p_r_i_r\T042\q10_DEV" "D:\DELETE_ME\a_p_r_i_r\T042\manifest_after_rebuild.json"; echo "EXIT $?"
```
Expected: as TASK_T036's step 2 and TASK_T035's step 8: for each game the staleness line (`yes`), its `reports:` line
(`missing 0, unexpected 0; ...; NOT CURRENT 0; pending 0; inventory exactly current: yes`), coverage the same as the
backup's (`yes`), files by name the same in number with none missing or extra, `RANKING REPORTS: <n> compared ...; the
same <n>` (both equal), the made-after reports judged (each `the same` as the backup once its marks are put back),
`companion texts ...: the same <n>` (equal), the print-outs present; last **`REPORTS: SAME`**; `EXIT 0`. Then
`manifest: ...`, `MANIFEST MADE`, `EXIT 0`.

**18. The owner's thermal go, again.** The runner says, word for word: "The rebuild and its proof passed. Next: every
report with every workbook at 10 workers. When the processor is back near idle and both CCDs read normally, reply
THERMAL GO." Only `THERMAL GO` continues; anything else: STOP. Then it tells the owner: "Its start lines will be in
D:\DELETE_ME\a_p_r_i_r\T042\run_reports.txt once the job has started its workers (usually within a minute or two, but
not promised). Until they are there, no worker PID can be matched."

**19. (long; the owner watches) Every report made again with a workbook for every scored draw, 10 placed workers** (a
measuring run: the bytes the job exchanges with its workers are counted in this run only); then its start lines, by
machine. Three commands, one at a time.
```
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" space --need-gb 5; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" run "D:\DELETE_ME\a_p_r_i_r\T042\q10_DEV" "D:\DELETE_ME\a_p_r_i_r\T042\run_reports.txt" --ipc reports ALL --workbooks; echo "EXIT $?"; grep -E "^(REPORTS - (START|END)|IPC \(|THE |A STOP is a STOP|REFUSED|WARNING)|: reports made: |: seconds: |calculation time|NOT CURRENT|s so far\.|still waiting for|has been with worker" "D:/DELETE_ME/a_p_r_i_r/T042/run_reports.txt"
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T042_gate.py" check-applied "D:\DELETE_ME\a_p_r_i_r\T042\run_reports.txt" --workers 10; echo "EXIT $?"
```
Expected: `free space ...: <g> GB (at least 5 GB needed)`, `SPACE PASS`, `EXIT 0`; then as TASK_T035's step 9 (`RUN
reports ALL --workbooks: exit code 0; elapsed ...`, `MEMORY ...`, `EXIT 0`; `REPORTS - START - ...`; for each game a
`reports made:` line, a `seconds:` line and its `calculation time` line or lines; `REPORTS - END - ... - every report
asked for is made and current.`; the two `IPC (...)` lines); an `EXIT` other than 0, another END line (`THE RUN
STOPPED` above all), a `NOT CURRENT` count other than 0 or a STOP line: STOP, and the check is not run. Then the check
as at step 15, ending **`APPLIED CHECK: PASS`**, `EXIT 0`.

**20. What the reports' run changed, the sizes, the real DEV tree untouched, and the repository untouched** (only after
every step before has passed; never after a STOP). Four commands, one at a time.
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
added 0, removed 0, changed 0`, **`OUTSIDE: UNCHANGED`** (the names, sizes and modification times unchanged: bounded
evidence, not a proof of content), `EXIT 0`; and no output from `git status`. Anything else: STOP.

### The report

**21. The report** (also the first thing after any STOP). Write `outbox\REPORT_T042.md` in the format of
`outbox\README.md`, with: the commit of step 1; each step's command, exit code and output, exactly as printed, as
"What goes into the report" says; the owner's replies at steps 6, 10 and 18, as his words; a short table of the
measurements, copied from the lines printed and from nowhere else, labelled as TASK_T035's step 13 says (step 13's
`made in`; step 15's `RUN` and `MEMORY` lines, the rebuild at 10 placed workers; its `calculation time` lines: worker
wall time summed, not elapsed or CPU time; step 19's `RUN`, `MEMORY` and `IPC` lines, the measuring run; step 20's
sizes: an estimate; memory working sets overstate shared pages); beside each, the earlier figure for comparison where
the earlier reports print one (the rebuild at 4 workers, 2003 s, REPORT_T035; all reports at 4 workers, 1041 s,
REPORT_T037; at 8 unplaced, 579 s, REPORT_T039); any temperature, any stop and any shutdown that the owner tells the
runner, under its own heading as the owner's words, with whether he kept the HWMonitor log (he commits or sends it
himself: the runner copies nothing out of the scratch folder but this report); and what this task created under
`D:\DELETE_ME\` (`D:\DELETE_ME\a_p_r_i_r\T042`, with `s_DEV`, `q10_DEV`, `backups`, `tmp`, `tmp_suite`, `tmp_strict`,
`files.txt`, `outside_before.json`, `repository.txt`, `identity.txt`, `suite.txt`, `strict.txt`, `run_rebuild.txt`,
`run_reports.txt`, `manifest_after_rebuild.json`, and `gate_errors.txt` if a fault was kept), saying that nothing was
removed. On a STOP, also say at which step and command, and that the scratch folder, the snapshot and every output were
left as they were. In **Observations**, any `WARNING` line and any other warning, as printed, and step 11's notes if
any. No draw's numbers, forecast, score or other figure of a result goes into the report; if a line a `grep` shows
seems to hold one, leave it out and say so in Observations.

**22. Finish.** Commit the report:
```
"E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\tools\cc_clone.py" commit-report --task T042
```
Then tell the project owner the result line, the report's path, and "please push".
