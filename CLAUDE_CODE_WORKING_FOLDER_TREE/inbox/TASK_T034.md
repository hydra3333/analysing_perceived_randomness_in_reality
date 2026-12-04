# TASK_T034 - the owner's Ctrl+C rounds and DEV's whole suite on Windows, on TASK_T033's scratch folder

**Task ID:** T034. **Date:** 4 December 2026. **Author:** the Claude web chat. **Rulebook v0.9** (step 1 checks),
including section 2A item 7(b). **Section 2A applies to steps 2 to 4, in TASK_T033's folder
`D:\DELETE_ME\a_p_r_i_r\T033`.**

**Purpose.** The rest of the Windows gate of slice S1. TASK_T033 passed its steps 1 to 6 (the pool tests three times
and the scenarios G0 to G6, all PASS) and stopped at step 7 because the owner replied `done` before his Ctrl+C rounds
had started (the instruction was not clear enough; the fault is the task file's). This task does only what is left,
in the same folder and on the same copy of DEV's software: the owner's two Ctrl+C rounds in his own window, then
DEV's whole test suite on Windows. The instructions to the owner now say to wait for `ROUND 1 READY` and to reply only
at the end.

**What it does not do.** As TASK_T033: no draw, no data file, no research job, never the results updater; nothing
written in the real DEV tree; DEV's Python only as the interpreter, always `-I -B`, with the working folder, `TMP`,
`TEMP` and every output inside `D:\DELETE_ME\a_p_r_i_r\T033`; no `pip`, no install. Step 2 writes nothing. The worker
processes are started and ended only by the test program itself (its own workers, RAT-141); the runner never ends a
process and never presses Ctrl+C.

**Before the owner starts this task (the owner, not the runner):** `git pull --ff-only` has been done and this is a
new Claude Code conversation; TASK_T033's folder is as that task left it. **About 15 minutes; the owner is needed for
about two minutes at step 3.**

## Owner options

- None.

## Paths

| Name | Full path |
|---|---|
| MAIN (the main repository) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality` |
| DPY (the real DEV tree's Python; section 2A item 7(b)) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe` |
| HELPER (read only) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py` |
| GATE (read only; this task's program) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T032_gate.py` |
| SCRATCH (TASK_T033's folder, used again) | `D:\DELETE_ME\a_p_r_i_r\T033` |
| SOFT (the copy of DEV's software) | `D:\DELETE_ME\a_p_r_i_r\T033\s_DEV` |
| TMP (its temporary folder) | `D:\DELETE_ME\a_p_r_i_r\T033\tmp` |

Run each command in Git Bash exactly as written, starting from MAIN. On anything other than the expected lines and
exit code of a step: STOP (rulebook rule 10), leave the scratch folder as it is, and go to step 5 (the report).

- **What goes into the report:** every step's command, exit code and whole output, except step 4 (the lines its
  `grep` and `tail` show only). The files under the scratch folder stay there; the owner deletes the folder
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

**2. TASK_T033's scratch folder is still ordinary folders on D:, and its copy of the worker mechanism is the
committed one** (this writes nothing).
```
cd "D:/DELETE_ME/a_p_r_i_r/T033" && TMP='D:\DELETE_ME\a_p_r_i_r\T033\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T033\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T032_gate.py" folder-check "D:\DELETE_ME\a_p_r_i_r\T033\s_DEV" "D:\DELETE_ME\a_p_r_i_r\T033\tmp"
```
Expected: `folders checked: [...]` naming `D:\DELETE_ME\a_p_r_i_r\T033\s_DEV`, `D:\DELETE_ME\a_p_r_i_r\T033`,
`D:\DELETE_ME\a_p_r_i_r` and `D:\DELETE_ME`; `folders that are missing, links or junctions: []`; a line ending
`: True`; `FOLDER CHECK PASS`; exit code 0.

**3. The owner's own Ctrl+C, in his own window** (about two minutes of the owner's time; the runner never presses
Ctrl+C). The runner shows the owner the text below exactly, then waits until he replies `done` (or tells it to stop,
which is a STOP of this step):

> Please open a new **Command Prompt** (CMD) window and paste these four lines:
> ```
> cd /d D:\DELETE_ME\a_p_r_i_r\T033
> set TMP=D:\DELETE_ME\a_p_r_i_r\T033\tmp
> set TEMP=D:\DELETE_ME\a_p_r_i_r\T033\tmp
> "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T032_gate.py" owner D:\DELETE_ME\a_p_r_i_r\T033\s_DEV D:\DELETE_ME\a_p_r_i_r\T033\tmp
> ```
> If a window from TASK_T033's step 7 is still open, close it first.
> **Wait** until the window shows `ROUND 1 READY` (a few seconds). Do not reply here until the end.
> **Round 1:** when it says `ROUND 1 READY`, press **Ctrl+C**, then press **Ctrl+C again at once**.
> It then waits 10 seconds: press nothing.
> **Round 2:** when a line `Waiting for the workers to finish ...` appears, press **Ctrl+C once**.
> It ends with a line `OWNER CHECKS PASS` (or `FAIL`). **Only then** close the window and reply `done` here.
> If `ROUND 1 READY` has not appeared after 30 seconds, reply with what the window shows instead.

After his `done`, the runner shows what the program wrote (if he replied with what the window shows instead, the
runner records his reply in the report and this step is a STOP):
```
cat "D:/DELETE_ME/a_p_r_i_r/T033/owner_stop.txt"
```
Expected: among the lines, `OWNER ROUND 1: PASS: ...`, `OWNER ROUND 2: PASS: the job ended by KeyboardInterrupt; ...`
and last `OWNER CHECKS PASS`. A `FAIL` line, or no file: STOP.

**4. (long) DEV's whole test suite on Windows** (about 10 to 15 minutes; its temporary trees in its own folder).
```
cd "D:/DELETE_ME/a_p_r_i_r/T033" && TMP='D:\DELETE_ME\a_p_r_i_r\T033\tmp_suite' TEMP='D:\DELETE_ME\a_p_r_i_r\T033\tmp_suite' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" run-tests "D:\DELETE_ME\a_p_r_i_r\T033\s_DEV" "D:\DELETE_ME\a_p_r_i_r\T033\tmp_suite" > "D:/DELETE_ME/a_p_r_i_r/T033/suite.txt" 2>&1; echo "EXIT $?"; grep -E "^(Python:|TESTS RUN|SKIPPED|FAIL:|ERROR:)" "D:/DELETE_ME/a_p_r_i_r/T033/suite.txt"; tail -3 "D:/DELETE_ME/a_p_r_i_r/T033/suite.txt"
```
Expected: `EXIT 0`; `Python: ...`; `TESTS RUN <n>; FAILURES 0; ERRORS 0; SKIPPED <k>` (n was 1060 in the cloud for
this commit; record it as printed); any `SKIPPED:` lines (recorded as printed); among the last three lines, `OK` (or
`OK (skipped=<k>)`) and the `TESTS RUN` line again.
Any failure or error: STOP, and also put every block of `suite.txt` that begins `FAIL:` or
`ERROR:`, up to its next line of `-` characters, in the report.

**5. The report.** Write `outbox\REPORT_T034.md` in the format of `outbox\README.md`, with: the commit of step 1;
each step's command, exit code and output (step 3: the text shown to the owner is not repeated; its `cat` output in
full; step 4: the lines its `grep` and `tail` show); and, at the end, the folder under `D:\DELETE_ME\` this task
used (`D:\DELETE_ME\a_p_r_i_r\T033`, to which it added `owner_stop.txt`, `tmp_suite` and `suite.txt`), saying that it
was not removed. In **Observations**, any warning printed by any step, as printed.

**6. Finish.** Commit the report:
```
"E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\tools\cc_clone.py" commit-report --task T034
```
Then tell the project owner the result line, the report's path, and "please push".
