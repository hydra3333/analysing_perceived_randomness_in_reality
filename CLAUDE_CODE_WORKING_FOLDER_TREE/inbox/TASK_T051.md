# TASK_T051 - B2 (RAT-167, RAT-168) on Windows: DEV's whole suite at d4b9b079, with DEV's Python 3.15.2

**Task ID:** T051. **Version:** r0. **Date:** 12 December 2026. **Author:** the Claude web chat (on Opus 5.5).
**Rulebook v0.10** (step 1 checks), including section 2A items 5 and 7(b). **Section 2A applies to steps 2 to 5, in
the new folder `D:\DELETE_ME\a_p_r_i_r\T051`.**

**Purpose.** The Windows regression of B2's rework (RAT-167, RAT-168; decision log entries 1057 to 1064; the
reviewer's static PASS of entry 1064, `exchange/ChatGPT_B2_R2_Final_Confirmation_20261212.md`). It gives native
Windows and Python 3.15.2 evidence for DEV's last commit `d4b9b079`, on which B2's acceptance rests (the owner,
entry 1061: B2 is accepted only after satisfactory Windows evidence). Among its tests: TASK_T050's failing ZIP-check
case (a raw backslash member name, now refused on Windows too: entry 1057), the two start-program tests no longer
skipped, and B2's new tests. The engine is unchanged since the accepted B1 fix (`54d96102c60b`): no science proof.

**What it reuses.** TASK_T048's commands, unchanged but for the task's folder: REHEARSAL_HELPER's `check-scratch`,
`copy-dev` and `run-tests`. No new program.

**What it does not do.** Never the results updater (its code runs only inside the suite's own tests, on invented
pages with a browser that refuses, as the rulebook allows when a task runs the suite). No lottery website, no
network, no `pip`, no install: the real DEV tree's Python is used as an interpreter only (section 2A item 7(b)), by
its full path, always `-I -B`, with the working folder, `TMP`, `TEMP` and every output inside
`D:\DELETE_ME\a_p_r_i_r\T051`. One of the suite's tests builds a throwaway Python environment, with no packages,
inside the task's own temporary folder (section 2A item 5). **This borrowed interpreter is taken only if the owner
accepts it with his GO for this task, as he did for TASK_T048 to TASK_T050.** Nothing is read under any
`source_data`, `results` or `transitory_data` folder; nothing is written in the real DEV tree; the real QA and PROD
trees and their drives are never named. The runner never ends a process and never presses Ctrl+C.

**Before the owner starts this task (the owner, not the runner):** `git pull --ff-only` in the main repository; a new
Claude Code conversation in VS Code; nothing of the project running. The words that start it: `Do
inbox\TASK_T051.md`. **About 25 minutes** (TASK_T050's suite took 1184 s on this PC for 1311 tests; this one has
1333). No temperature checks (the owner, entry 1008). If the owner says `STOP` while the suite runs, that ends no
process: the running command goes on to its end, the runner starts nothing more, and the task is a STOP (rulebook
rule 10).

## Paths

| Name | Full path |
|---|---|
| MAIN (the main repository) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality` |
| DPY (the real DEV tree's Python; section 2A item 7(b)) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe` |
| HELPER (read only) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py` |
| SCRATCH (this task's folder, new) | `D:\DELETE_ME\a_p_r_i_r\T051` |
| SOFT (a copy of DEV's committed software) | `D:\DELETE_ME\a_p_r_i_r\T051\s_DEV` |

Run each command in Git Bash exactly as written, starting from MAIN. A step with more than one command: run them one
at a time, in order, checking each one's expected lines before the next. On anything other than the expected lines
and exit code: STOP (rulebook rule 10), leave the scratch folder exactly as it is, and go to step 6 (the report). The
exit code of a command is the one its `EXIT` line prints; a missing `EXIT` line or expected line is a STOP. The four
read-only commands of step 1 print no `EXIT` line: their expected output is exactly as given there.

## Steps

**1. The rulebook in force, the repository's state, and the helper as reviewed.**
```
grep -c "^\*\*Version:\*\* v0.10" CLAUDE_CODE_WORKING_FOLDER_TREE/CLAUDE.md
git status --short --untracked-files=all -- a_p_r_i_r_DEV CLAUDE_CODE_WORKING_FOLDER_TREE/inbox
git rev-parse HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/REHEARSAL_HELPER.py
git log --format=%H -1 -- a_p_r_i_r_DEV
```
Expected: `1`; no output from `git status`; `cff66cf905ced8e8ecc011a8b870c1d39ef00b58` (the helper, unchanged since
TASK_T046); `d4b9b0791fefc921acb8f881df7f2f984be3afb8` (DEV's last commit, B2's R2 corrections). Anything else:
STOP.

**2. The scratch folder is an ordinary folder on D:, and this task's folder is new.**
```
cd "D:/DELETE_ME" && TMP='D:\DELETE_ME' TEMP='D:\DELETE_ME' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" check-scratch "D:\DELETE_ME\a_p_r_i_r\T051"; echo "EXIT $?"
```
Expected: `SCRATCH CHECK PASS`; `EXIT 0`.

**3. The Python borrowed, and a copy of DEV's committed software.** Two commands, one at a time.
```
mkdir -p "D:/DELETE_ME/a_p_r_i_r/T051/tmp" && cd "D:/DELETE_ME/a_p_r_i_r/T051" && TMP='D:\DELETE_ME\a_p_r_i_r\T051\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T051\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B -c "import sys; print('Python', sys.version.split()[0])"; echo "EXIT $?"
```
Expected: `Python 3.15.2`; `EXIT 0`. Another version: STOP.

The second command:
```
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git ls-files a_p_r_i_r_DEV > "D:/DELETE_ME/a_p_r_i_r/T051/files.txt" && cd "D:/DELETE_ME/a_p_r_i_r/T051" && TMP='D:\DELETE_ME\a_p_r_i_r\T051\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T051\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" copy-dev "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" "D:\DELETE_ME\a_p_r_i_r\T051\files.txt" "D:\DELETE_ME\a_p_r_i_r\T051\s_DEV"; echo "EXIT $?"
```
Expected: `files listed: 507; copied and read back: 507; families kept: all` (507 at `d4b9b079`; another number
is a STOP); `COPY PASS`; `EXIT 0`.

**4. The owner is ready.** The runner says, word for word: "The suite starts: DEV's whole suite on Windows, about 25
minutes. Reply READY to start." It waits. Only the reply `READY` continues; anything else: STOP.

**5. (long) DEV's whole test suite on Windows**, on the copy, its
temporary trees in its own folder, timed by the suite itself. It may outlast the ten minutes a command may run in
the foreground: the runner starts this same command, unchanged, in the background and waits for it to end, however
long it takes; it never ends it and starts nothing else meanwhile.
```
cd "D:/DELETE_ME/a_p_r_i_r/T051" && TMP='D:\DELETE_ME\a_p_r_i_r\T051\tmp_suite' TEMP='D:\DELETE_ME\a_p_r_i_r\T051\tmp_suite' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" run-tests "D:\DELETE_ME\a_p_r_i_r\T051\s_DEV" "D:\DELETE_ME\a_p_r_i_r\T051\tmp_suite" > "D:/DELETE_ME/a_p_r_i_r/T051/suite.txt" 2>&1; echo "EXIT $?"; grep -E "^(Python:|Ran |TESTS RUN|SKIPPED|FAIL:|ERROR:)" "D:/DELETE_ME/a_p_r_i_r/T051/suite.txt"; tail -3 "D:/DELETE_ME/a_p_r_i_r/T051/suite.txt"
```
Expected: `EXIT 0`; `Python: <DPY>; temporary folder: D:\DELETE_ME\a_p_r_i_r\T051\tmp_suite`; `Ran 1333 tests in
<s>s`; **`TESTS RUN 1333; FAILURES 0; ERRORS 0; SKIPPED 1`**; exactly one `SKIPPED:` line:
`test_research_method_status.RetireTest.test_a_file_that_cannot_be_reached_stops` with the reason `needs a file that
cannot be read (POSIX, not root)` (POSIX-only; its case is covered on every system by the mocked permission tests).
The last three lines (`tail -3`): `OK (skipped=1)`, the `TESTS RUN` line and the `SKIPPED:` line again. Any failure
or error, another total, or any other skip: STOP, and put in the report every block of `suite.txt` that begins
`FAIL:` or `ERROR:`, up to its next line of `-` characters, and every `SKIPPED:` line. **The `Ran ... tests in <s>s`
line is the suite's time on this PC.**

**6. The report.** Write `outbox\REPORT_T051.md` as `outbox\README.md` says, and commit it with
`tools\cc_clone.py commit-report`; do not push. It holds every step's command, exit code and whole output exactly as
printed (step 5: the lines its `grep` and `tail` show, the `EXIT` line, and any blocks step 5 names),
the result line (`RESULT: PASS` only if every step was as expected; otherwise `RESULT: STOP at step
<n>`), and the folders this task created under `D:\DELETE_ME\`. **Nothing is cleaned up:** the owner deletes
`D:\DELETE_ME\a_p_r_i_r\T051` himself when the reviewer has read the report (and, if he wishes, T048's to
T050's). Then tell the owner, in two or three
lines: the result line, the report's path, and "please push".
