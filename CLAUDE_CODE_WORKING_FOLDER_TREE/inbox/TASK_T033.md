# TASK_T033 - the Windows qualification of the worker mechanism (slice S1), in the scratch folder on D:

**Task ID:** T033. **Date:** 4 December 2026. **Author:** the Claude web chat. **Rulebook v0.9** (step 1 checks),
including section 2A item 7(b), which this task uses. **Section 2A applies to steps 2 to 8, in the folder
`D:\DELETE_ME\a_p_r_i_r\T033`.**

**Replaces TASK_T032**, which stopped correctly at its step 5: the permission settings refused the relative output
file `> pool_tests.txt`, because they judged it against the main repository's folder, not the scratch folder the
command had changed to. Every file this task writes or reads in the scratch folder is now named by its full path.
TASK_T032's folder `D:\DELETE_ME\a_p_r_i_r\T032` is left as it is; the owner may delete it. The program is the same,
`inbox\TASK_T032_gate.py`.

**Purpose.** The gate before slice S2 of the multiprocessing design (RAT-140; S1 passed its static reviews, decision
log entries 666 to 668). The cloud cannot show how the job's own worker processes behave on Windows: large messages
through Windows pipes, a worker that dies half way through sending, a stop while a pipe is full, the owner's real
Ctrl+C, and how long starting workers takes. This task shows it on the owner's PC, on a copy of DEV's committed
software under `D:\DELETE_ME\`, and also runs DEV's whole test suite on Windows once (an open item since entry 648).

**What it does not do.** It reads no draw and no data file, runs no research job and never the results updater. It
writes nothing in the real DEV tree, reads none of its data folders and never its `ENVIRONMENT.ini`; it reads only
DEV's software as committed (`git ls-files`). It changes nothing of DEV's Python environment: that Python is only the
interpreter, always `-I -B`, with the working folder, `TMP`, `TEMP` and every output inside
`D:\DELETE_ME\a_p_r_i_r\T033`; no `pip`, no install.
The worker processes are started and, when a scenario plants a failure or a stop, ended by the
test program itself (its own workers only, by the process objects it created: the amended hard rule, RAT-141); the
runner itself never ends a process and never presses Ctrl+C (section 2A item 6). The two Ctrl+C rounds of step 7 are
the owner's own, in his own window.

**Before the owner starts this task (the owner, not the runner):** `git pull --ff-only` has been done and this is a
new Claude Code conversation; nothing of the project is running; about 4 GB of memory is free. **The task takes about
20 minutes** (the whole suite in step 8 is most of it), and **the owner is needed for about two minutes at step 7.**

## Owner options

- None.

## Paths

| Name | Full path |
|---|---|
| MAIN (the main repository) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality` |
| DPY (the real DEV tree's Python; section 2A item 7(b)) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe` |
| HELPER (read only) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py` |
| GATE (read only; this task's program) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T032_gate.py` |
| SCRATCH (this task's folder) | `D:\DELETE_ME\a_p_r_i_r\T033` |
| SOFT (the copy of DEV's software) | `D:\DELETE_ME\a_p_r_i_r\T033\s_DEV` |
| TMP (its temporary folder) | `D:\DELETE_ME\a_p_r_i_r\T033\tmp` |

Run each command in Git Bash exactly as written, starting from MAIN. On anything other than the expected lines and
exit code of a step: STOP (rulebook rule 10), leave the scratch folder as it is, and go to step 9 (the report).

- **What goes into the report:** every step's command, exit code and whole output, except steps 5 and 8 (the lines
  their `grep` and `tail` show only). The files under the scratch folder stay there; the owner deletes the folder
  himself when he wishes (the permission settings refuse `rm`, so this task does not clean up).

## Steps

**1. The rulebook in force, the repository's state, and the worker mechanism's commit.**
```
grep -c "^\*\*Version:\*\* v0.9" CLAUDE_CODE_WORKING_FOLDER_TREE/CLAUDE.md
git rev-parse HEAD
git status --short -- a_p_r_i_r_DEV CLAUDE_CODE_WORKING_FOLDER_TREE/inbox
git log --oneline -1 -- a_p_r_i_r_DEV/src/research/work_pool.py
```
Expected: `1`; one commit hash (record it); no output from `git status`; then a line beginning `37ccd52 S1 round 3`.
Anything else: STOP.

**2. The scratch folder is an ordinary folder on D:, and this task's folder is new.**
```
cd "D:/DELETE_ME" && TMP='D:\DELETE_ME' TEMP='D:\DELETE_ME' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" check-scratch "D:\DELETE_ME\a_p_r_i_r\T033"
```
Expected: `SCRATCH CHECK PASS`; exit code 0.

**3. The folders, and DEV's Python** (only its version, its place and this PC's processors are printed).
```
mkdir -p "D:/DELETE_ME/a_p_r_i_r/T033/tmp" && cd "D:/DELETE_ME/a_p_r_i_r/T033" && TMP='D:\DELETE_ME\a_p_r_i_r\T033\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T033\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B -c "import os, sys; print(sys.version); print(sys.prefix); print('processors', os.cpu_count())"
```
Expected: a Python version; `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv`;
`processors <n>`; exit code 0.

**4. The copy of DEV's committed software** (every file `git ls-files` lists; no data folder is among them).
```
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git ls-files a_p_r_i_r_DEV > "D:/DELETE_ME/a_p_r_i_r/T033/files.txt" && cd "D:/DELETE_ME/a_p_r_i_r/T033" && TMP='D:\DELETE_ME\a_p_r_i_r\T033\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T033\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" copy-dev "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" "D:\DELETE_ME\a_p_r_i_r\T033\files.txt" "D:\DELETE_ME\a_p_r_i_r\T033\s_DEV"
```
Expected: `files listed: 469; copied and read back: 469; families kept: all` (469 at the commit this task was
written for; another number is fine if both numbers on the line are the same), then `COPY PASS`; exit code 0.

**5. The worker mechanism's own tests on Windows, three times** (about a minute).
```
cd "D:/DELETE_ME/a_p_r_i_r/T033" && TMP='D:\DELETE_ME\a_p_r_i_r\T033\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T033\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T032_gate.py" pool-tests "D:\DELETE_ME\a_p_r_i_r\T033\s_DEV" "D:\DELETE_ME\a_p_r_i_r\T033\tmp" > "D:/DELETE_ME/a_p_r_i_r/T033/pool_tests.txt" 2>&1; echo "EXIT $?"; grep -E "^(Python|POOL TESTS|FAIL:|ERROR:)" "D:/DELETE_ME/a_p_r_i_r/T033/pool_tests.txt"
```
Expected: `EXIT 0`; the `Python ...` line ending `research from D:\DELETE_ME\a_p_r_i_r\T033\s_DEV\src\research`;
three lines `POOL TESTS ROUND <n>: RUN 43; FAILURES 0; ERRORS 0; SKIPPED 0; <seconds> s`; `POOL TESTS PASS`. Anything
else: STOP; also put the last 60 lines of `pool_tests.txt`
(`tail -60 "D:/DELETE_ME/a_p_r_i_r/T033/pool_tests.txt"`) in the report.

**6. The Windows scenarios G0 to G6** (about two minutes; it moves 512 MB answers, so memory use rises for a while).
```
cd "D:/DELETE_ME/a_p_r_i_r/T033" && TMP='D:\DELETE_ME\a_p_r_i_r\T033\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T033\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T032_gate.py" scenarios "D:\DELETE_ME\a_p_r_i_r\T033\s_DEV" "D:\DELETE_ME\a_p_r_i_r\T033\tmp"
```
Expected exit code 0, and in this order: the `Python ...` line; `usable processors: <n>; default workers: 2`; one or
two lines beginning `G0 start`; then one line each beginning `G1 large both ways: PASS`, `G2 death mid-message: PASS`,
`G3 stop with a full pipe: PASS`, `G4 natural end, large answer outstanding: PASS`, `G5 progress during transfers:
PASS` and `G6 last words read on Windows: PASS`, every G0 line also saying `PASS`; last line `SCENARIOS PASS`. The
figures on those lines (seconds, MB/s, exit codes) vary and are recorded as printed. A line with `FAIL`, or the
program ending itself after 15 minutes (a traceback headed `Timeout`): STOP.

**7. The owner's own Ctrl+C, in his own window** (about two minutes of the owner's time; the runner never presses
Ctrl+C). The runner shows the owner the text below exactly, then waits until he replies `done` (or tells it to stop,
which is a STOP of this step):

> Please open a new **Command Prompt** (CMD) window and paste these four lines:
> ```
> cd /d D:\DELETE_ME\a_p_r_i_r\T033
> set TMP=D:\DELETE_ME\a_p_r_i_r\T033\tmp
> set TEMP=D:\DELETE_ME\a_p_r_i_r\T033\tmp
> "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T032_gate.py" owner D:\DELETE_ME\a_p_r_i_r\T033\s_DEV D:\DELETE_ME\a_p_r_i_r\T033\tmp
> ```
> **Round 1:** when it says `ROUND 1 READY`, press **Ctrl+C**, then press **Ctrl+C again at once**.
> It then waits 10 seconds: press nothing.
> **Round 2:** when a line `Waiting for the workers to finish ...` appears, press **Ctrl+C once**.
> It ends with `OWNER CHECKS PASS` (or `FAIL`). Close the window, then reply `done` here.

After his `done`, the runner shows what the program wrote:
```
cat "D:/DELETE_ME/a_p_r_i_r/T033/owner_stop.txt"
```
Expected: among the lines, `OWNER ROUND 1: PASS: ...`, `OWNER ROUND 2: PASS: the job ended by KeyboardInterrupt; ...`
and last `OWNER CHECKS PASS`. A `FAIL` line, or no file: STOP.

**8. (long) DEV's whole test suite on Windows** (about 10 to 15 minutes; its temporary trees in its own folder).
```
cd "D:/DELETE_ME/a_p_r_i_r/T033" && TMP='D:\DELETE_ME\a_p_r_i_r\T033\tmp_suite' TEMP='D:\DELETE_ME\a_p_r_i_r\T033\tmp_suite' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" run-tests "D:\DELETE_ME\a_p_r_i_r\T033\s_DEV" "D:\DELETE_ME\a_p_r_i_r\T033\tmp_suite" > "D:/DELETE_ME/a_p_r_i_r/T033/suite.txt" 2>&1; echo "EXIT $?"; grep -E "^(Python:|TESTS RUN|SKIPPED|FAIL:|ERROR:)" "D:/DELETE_ME/a_p_r_i_r/T033/suite.txt"; tail -3 "D:/DELETE_ME/a_p_r_i_r/T033/suite.txt"
```
Expected: `EXIT 0`; `Python: ...`; `TESTS RUN <n>; FAILURES 0; ERRORS 0; SKIPPED <k>` (n was 1060 in the cloud for
this commit; record it as printed); any `SKIPPED:` lines (recorded as printed); among the last three lines, `OK` (or
`OK (skipped=<k>)`) and the `TESTS RUN` line again.
Any failure or error: STOP, and also put every block of `suite.txt` that begins `FAIL:` or
`ERROR:`, up to its next line of `-` characters, in the report.

**9. The report.** Write `outbox\REPORT_T033.md` in the format of `outbox\README.md`, with: the commit of step 1;
each step's command, exit code and output as said above (step 7: the text shown to the owner is not repeated; its
`cat` output in full); and, at the end, the folder this task created under `D:\DELETE_ME\`
(`D:\DELETE_ME\a_p_r_i_r\T033`, with `s_DEV`, `tmp`, `tmp_suite`, `files.txt`, `pool_tests.txt`, `suite.txt` and
`owner_stop.txt`), saying that it was not removed. In **Observations**, any warning printed by any step, as printed.

**10. Finish.** Commit the report:
```
"E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\tools\cc_clone.py" commit-report --task T033
```
Then tell the project owner the result line, the report's path, and "please push".
