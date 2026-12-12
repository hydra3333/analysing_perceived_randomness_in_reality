# REPORT_T051 - B2 (RAT-167, RAT-168) on Windows: DEV's whole suite at d4b9b079, with DEV's Python 3.15.2

RESULT: PASS

- Task file: inbox/TASK_T051.md at main-repository commit de89d4cfa29a14a83663c69c34a87c613a273c7d
- Run by: Claude Code (local runner), 13 December 2026, finished 00:58 local time (UTC+10:30)
- Owner options used: defaults; the owner's GO for this task (the borrowed DEV interpreter, section 2A item 7(b)) and his reply `READY` at step 4
- Machine: Windows 11 Pro 10.0.26300; Python 3.15.2 at E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe

## Steps

| Step | What | Exit code | Result line |
|---|---|---|---|
| 1 | The rulebook in force, the repository's state, and the helper as reviewed | (no EXIT line; four read-only commands) | All four as expected: `1`; no output; `cff66cf905ced8e8ecc011a8b870c1d39ef00b58`; `d4b9b0791fefc921acb8f881df7f2f984be3afb8` |
| 2 | `check-scratch` on D:\DELETE_ME\a_p_r_i_r\T051 | 0 | `SCRATCH CHECK PASS` |
| 3, first command | The Python borrowed | 0 | `Python 3.15.2` |
| 3, second command | `copy-dev`: a copy of DEV's committed software | 0 | `files listed: 507; copied and read back: 507; families kept: all`; `COPY PASS` |
| 4 | The owner is ready | n/a | The owner replied `READY` |
| 5 | DEV's whole test suite on Windows | 0 | `TESTS RUN 1333; FAILURES 0; ERRORS 0; SKIPPED 1`; `OK (skipped=1)`; `Ran 1333 tests in 1221.383s` |
| 6 | The report | n/a | This file |

## Outputs

### Step 1

Command 1:

```text
grep -c "^\*\*Version:\*\* v0.10" CLAUDE_CODE_WORKING_FOLDER_TREE/CLAUDE.md
```

```text
1
```

Command 2:

```text
git status --short --untracked-files=all -- a_p_r_i_r_DEV CLAUDE_CODE_WORKING_FOLDER_TREE/inbox
```

```text
(no output)
```

Command 3:

```text
git rev-parse HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/REHEARSAL_HELPER.py
```

```text
cff66cf905ced8e8ecc011a8b870c1d39ef00b58
```

Command 4:

```text
git log --format=%H -1 -- a_p_r_i_r_DEV
```

```text
d4b9b0791fefc921acb8f881df7f2f984be3afb8
```

### Step 2

```text
cd "D:/DELETE_ME" && TMP='D:\DELETE_ME' TEMP='D:\DELETE_ME' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" check-scratch "D:\DELETE_ME\a_p_r_i_r\T051"; echo "EXIT $?"
```

```text
real path of the scratch folder: D:\DELETE_ME
folders on the way that are links or junctions: []
task folder: D:\DELETE_ME\a_p_r_i_r\T051 (not there yet)
SCRATCH CHECK PASS
EXIT 0
```

### Step 3, first command

```text
mkdir -p "D:/DELETE_ME/a_p_r_i_r/T051/tmp" && cd "D:/DELETE_ME/a_p_r_i_r/T051" && TMP='D:\DELETE_ME\a_p_r_i_r\T051\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T051\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B -c "import sys; print('Python', sys.version.split()[0])"; echo "EXIT $?"
```

```text
Python 3.15.2
EXIT 0
```

### Step 3, second command

```text
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git ls-files a_p_r_i_r_DEV > "D:/DELETE_ME/a_p_r_i_r/T051/files.txt" && cd "D:/DELETE_ME/a_p_r_i_r/T051" && TMP='D:\DELETE_ME\a_p_r_i_r\T051\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T051\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" copy-dev "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" "D:\DELETE_ME\a_p_r_i_r\T051\files.txt" "D:\DELETE_ME\a_p_r_i_r\T051\s_DEV"; echo "EXIT $?"
```

```text
files listed: 507; copied and read back: 507; families kept: all
COPY PASS
EXIT 0
```

### Step 4

The runner said, word for word: "The suite starts: DEV's whole suite on Windows, about 25 minutes. Reply READY to
start." The owner replied `READY`.

### Step 5

```text
cd "D:/DELETE_ME/a_p_r_i_r/T051" && TMP='D:\DELETE_ME\a_p_r_i_r\T051\tmp_suite' TEMP='D:\DELETE_ME\a_p_r_i_r\T051\tmp_suite' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" run-tests "D:\DELETE_ME\a_p_r_i_r\T051\s_DEV" "D:\DELETE_ME\a_p_r_i_r\T051\tmp_suite" > "D:/DELETE_ME/a_p_r_i_r/T051/suite.txt" 2>&1; echo "EXIT $?"; grep -E "^(Python:|Ran |TESTS RUN|SKIPPED|FAIL:|ERROR:)" "D:/DELETE_ME/a_p_r_i_r/T051/suite.txt"; tail -3 "D:/DELETE_ME/a_p_r_i_r/T051/suite.txt"
```

The command was started in the background, unchanged, and waited for to its end, as step 5 allows. Its whole output:

```text
EXIT 0
Python: E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe; temporary folder: D:\DELETE_ME\a_p_r_i_r\T051\tmp_suite
Ran 1333 tests in 1221.383s
TESTS RUN 1333; FAILURES 0; ERRORS 0; SKIPPED 1
SKIPPED: test_research_method_status.RetireTest.test_a_file_that_cannot_be_reached_stops: needs a file that cannot be read (POSIX, not root)
OK (skipped=1)
TESTS RUN 1333; FAILURES 0; ERRORS 0; SKIPPED 1
SKIPPED: test_research_method_status.RetireTest.test_a_file_that_cannot_be_reached_stops: needs a file that cannot be read (POSIX, not root)
```

In that output, the first four lines after `EXIT 0` are the `grep`'s (the `Python:` line, the `Ran` line, the
`TESTS RUN` line and the one `SKIPPED:` line), and the last three are the `tail -3`'s (`OK (skipped=1)`, the
`TESTS RUN` line and the `SKIPPED:` line again), exactly as step 5 expects.

Every line of step 5's expectation was met: `EXIT 0`; the `Python:` line naming DEV's interpreter and the task's own
temporary folder; `Ran 1333 tests in 1221.383s`; `TESTS RUN 1333; FAILURES 0; ERRORS 0; SKIPPED 1`; no `FAIL:` line
and no `ERROR:` line anywhere in `suite.txt`; and exactly one `SKIPPED:` line, the POSIX-only test
`test_research_method_status.RetireTest.test_a_file_that_cannot_be_reached_stops` with the reason `needs a file that
cannot be read (POSIX, not root)`.

The suite's time on this PC: `Ran 1333 tests in 1221.383s`.

## Clean-up

Nothing was cleaned up, as the task file says: the owner deletes `D:\DELETE_ME\a_p_r_i_r\T051` himself when the
reviewer has read this report (and, if he wishes, T048's to T050's folders).

Folders this task created under `D:\DELETE_ME\`, all still in place:

```text
D:\DELETE_ME\a_p_r_i_r\T051
D:\DELETE_ME\a_p_r_i_r\T051\tmp
D:\DELETE_ME\a_p_r_i_r\T051\tmp_suite      (with whatever the suite left inside it)
D:\DELETE_ME\a_p_r_i_r\T051\s_DEV          (and its subfolders, from DEV's committed file list)
```

The files `files.txt` and `suite.txt` were created in `D:\DELETE_ME\a_p_r_i_r\T051` by the commands of steps 3 and
5. `D:\DELETE_ME\a_p_r_i_r` was already there (it holds `T049` and `T050`), and `D:\DELETE_ME` is the owner's own
folder; neither was created by this task. Nothing outside `D:\DELETE_ME\` was written but this report.

## Deviations

None. Steps 1 to 5 were run exactly as written, in order, one command at a time, each one's expected lines checked
before the next.

## Observations

- Step 5 was started in the background and ran to its end untouched; no process was ended, and Ctrl+C was never
  pressed.
- The two start-program tests that TASK_T050 found skipped (`TheStartProgramsOnThePcsOwnPython`) printed no
  `SKIPPED:` line here, and TASK_T050's single failure (`test_unsafe_names_are_refused_whole_and_never_cleaned_up`,
  the case whose ZIP member name holds a raw backslash) printed no `FAIL:` line here.
- The total rose from TASK_T050's 1311 tests to 1333, as the task file states.
- No warning was printed anywhere in `suite.txt`.
