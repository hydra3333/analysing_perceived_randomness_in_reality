# TASK_T048 - B1 batch 1 on Windows: DEV's whole suite at 8fc7fe43, with DEV's Python 3.15.2

**Task ID:** T048. **Version:** r0. **Date:** 11 December 2026. **Author:** the Claude web chat (on Opus 5.5).
**Rulebook v0.10** (step 1 checks), including section 2A items 5 and 7(b). **Section 2A applies to steps 2 to 5, in
the new folder `D:\DELETE_ME\a_p_r_i_r\T048`.**

**Purpose.** The full regression of build B1's batch 1 on the owner's PC (decision log entry 1004: a completed
batch's whole suite is run once on his PC after the reviewer's pass; the reviewer closed batch 1 at `b6f3eb38`). It
gives native Windows and Python 3.15.2 evidence for the four code commits of batch 1 and their corrections, ending
with DEV's last commit `8fc7fe43`. **It is not B1's acceptance:** the proof that the engine moved no science
(`deploy\compare_science_with_backup.py`, X-01) comes at the end of B1, after batch 2.

**What it reuses.** Only commands already reviewed and run in TASK_T046 (steps 2, 5 and 7 there), unchanged:
REHEARSAL_HELPER's `check-scratch`, `copy-dev` and `run-tests`. No new program.

**What it does not do.** Never the results updater (its code runs only inside the suite's own tests, on invented
pages with a browser that refuses, as the rulebook allows when a task runs the suite). No lottery website, no
network, no `pip`, no install, no environment built: the real DEV tree's Python is used as an interpreter only
(section 2A item 7(b)), by its full path, always `-I -B`, with the working folder, `TMP`, `TEMP` and every output
inside `D:\DELETE_ME\a_p_r_i_r\T048`. **This borrowed interpreter is taken only if the owner accepts it with his GO
for this task, as he did for TASK_T046.** Nothing is read under any `source_data`, `results` or `transitory_data`
folder; nothing is written in the real DEV tree; the real QA and PROD trees and their drives are never named. The
runner never ends a process and never presses Ctrl+C.

**Before the owner starts this task (the owner, not the runner):** `git pull --ff-only` in the main repository; a new
Claude Code conversation in VS Code; nothing of the project running; HWMonitor open with both CCDs' temperatures
visible. **The words that start it carry option O01** (entry 769): `Do inbox\TASK_T048.md. O01 AGREED.` or
`Do inbox\TASK_T048.md. O01 NOT AGREED.` If they carry neither, the runner asks once, before step 1, word for word:
"Is option O01 agreed or not agreed for this task?" and records the reply exactly. **About 25 minutes** (TASK_T046's
suite took 1314 s on this PC for 1253 tests; this one has 1301), not unattended: the owner keeps an eye on the
temperatures during step 5.

**The PC's heat (the owner's decisions of entries 757 and 769, as in TASK_T046).** Stop at 90 C on any processor
reading, or earlier if a reading keeps climbing. The owner protects his PC himself, at once: telling the runner
`STOP` ends no process (the running command goes on to its end; the runner starts nothing more). The suite's tests
start and end their own short-lived workers and print no process numbers, so no worker can be matched: if the heat
demands it at once, the owner shuts the PC down himself (O01: first Start, Shut down; only as the last resort the
power button). Any stop or power-off is a STOP of the task (rulebook rule 10): nothing is run again; if the PC stayed
on, the runner goes to the report.

## Paths

| Name | Full path |
|---|---|
| MAIN (the main repository) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality` |
| DPY (the real DEV tree's Python; section 2A item 7(b)) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe` |
| HELPER (read only) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py` |
| SCRATCH (this task's folder, new) | `D:\DELETE_ME\a_p_r_i_r\T048` |
| SOFT (a copy of DEV's committed software) | `D:\DELETE_ME\a_p_r_i_r\T048\s_DEV` |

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
TASK_T046); `8fc7fe43a9671edbc4e842145a261eee8cad9746` (DEV's last commit, B1-B03-R1). Anything else: STOP.

**2. The scratch folder is an ordinary folder on D:, and this task's folder is new.**
```
cd "D:/DELETE_ME" && TMP='D:\DELETE_ME' TEMP='D:\DELETE_ME' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" check-scratch "D:\DELETE_ME\a_p_r_i_r\T048"; echo "EXIT $?"
```
Expected: `SCRATCH CHECK PASS`; `EXIT 0`.

**3. The Python borrowed, and a copy of DEV's committed software.** Two commands, one at a time.
```
mkdir -p "D:/DELETE_ME/a_p_r_i_r/T048/tmp" && cd "D:/DELETE_ME/a_p_r_i_r/T048" && TMP='D:\DELETE_ME\a_p_r_i_r\T048\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T048\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B -c "import sys; print('Python', sys.version.split()[0])"; echo "EXIT $?"
```
Expected: `Python 3.15.2`; `EXIT 0`. Another version: STOP.

The second command:
```
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git ls-files a_p_r_i_r_DEV > "D:/DELETE_ME/a_p_r_i_r/T048/files.txt" && cd "D:/DELETE_ME/a_p_r_i_r/T048" && TMP='D:\DELETE_ME\a_p_r_i_r\T048\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T048\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" copy-dev "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" "D:\DELETE_ME\a_p_r_i_r\T048\files.txt" "D:\DELETE_ME\a_p_r_i_r\T048\s_DEV"; echo "EXIT $?"
```
Expected: `files listed: 492; copied and read back: 492; families kept: all` (492 at `8fc7fe43`; another number is
a STOP); `COPY PASS`; `EXIT 0`.

**4. The owner is ready.** The runner says, word for word: "The suite starts: DEV's whole suite on Windows, about 25
minutes. Option O01 is recorded as <AGREED or NOT AGREED, as the owner stated it>. Are the temperatures visible?
Reply READY to start." It waits. Only the reply `READY` continues; anything else: STOP.

**5. (long; the owner keeps an eye on the temperatures) DEV's whole test suite on Windows**, on the copy, its
temporary trees in its own folder, timed by the suite itself. It may outlast the ten minutes a command may run in
the foreground: the runner starts this same command, unchanged, in the background and waits for it to end, however
long it takes; it never ends it and starts nothing else meanwhile.
```
cd "D:/DELETE_ME/a_p_r_i_r/T048" && TMP='D:\DELETE_ME\a_p_r_i_r\T048\tmp_suite' TEMP='D:\DELETE_ME\a_p_r_i_r\T048\tmp_suite' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" run-tests "D:\DELETE_ME\a_p_r_i_r\T048\s_DEV" "D:\DELETE_ME\a_p_r_i_r\T048\tmp_suite" > "D:/DELETE_ME/a_p_r_i_r/T048/suite.txt" 2>&1; echo "EXIT $?"; grep -E "^(Python:|Ran |TESTS RUN|SKIPPED|FAIL:|ERROR:)" "D:/DELETE_ME/a_p_r_i_r/T048/suite.txt"; tail -3 "D:/DELETE_ME/a_p_r_i_r/T048/suite.txt"
```
Expected: `EXIT 0`; `Python: <DPY>; temporary folder: D:\DELETE_ME\a_p_r_i_r\T048\tmp_suite`; `Ran 1301 tests in
<s>s`; **`TESTS RUN 1301; FAILURES 0; ERRORS 0; SKIPPED 1`**; exactly one `SKIPPED:` line, naming
`test_research_method_status.RetireTest.test_a_file_that_cannot_be_reached_stops` with the reason `needs a file that
cannot be read (POSIX, not root)`: that test is POSIX-only, and its case is covered on every system by the mocked
permission tests; the last three lines an empty line, `OK` and the `TESTS RUN` line again. Any failure or error,
another total, or any other skip: STOP, and put in the report every block of `suite.txt` that begins `FAIL:` or
`ERROR:`, up to its next line of `-` characters, and every `SKIPPED:` line. **The `Ran ... tests in <s>s` line is
the suite's time on this PC.**

**6. The report.** Write `outbox\REPORT_T048.md` as `outbox\README.md` says, and commit it with
`tools\cc_clone.py commit-report`; do not push. It holds every step's command, exit code and whole output exactly as
printed (step 5: the lines its `grep` and `tail` show, the `EXIT` line, and any blocks step 5 names), the O01 words
as recorded, the result line (`RESULT: PASS` only if every step was as expected; otherwise `RESULT: STOP at step
<n>`), and the folders this task created under `D:\DELETE_ME\`. **Nothing is cleaned up:** the owner deletes
`D:\DELETE_ME\a_p_r_i_r\T048` himself when the reviewer has read the report. Then tell the owner, in two or three
lines: the result line, the report's path, and "please push".
