# REPORT_T049 - B1 batch 2 on Windows: DEV's whole suite at c39c9798, with DEV's Python 3.15.2

RESULT: PASS

- Task file: inbox/TASK_T049.md at main-repository commit 0dc095ae6d60ec4e20bb7103f6a3c6f08bcb7d35 (the file itself last changed in commit 23ca4c231609d2bb04924564be70a2e991124286)
- Run by: Claude Code (local runner), 11 December 2026, 19:52 to 20:14 ACDT (UTC+10:30)
- Owner options used: defaults (the owner replied `READY` at step 4)
- Machine: Microsoft Windows [Version 10.0.26300.10251]; Python 3.15.2 at E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe (the real DEV tree's interpreter, borrowed under section 2A item 7(b), with `-I -B`)

## Steps

| Step | What | Exit code | Result line |
|---|---|---|---|
| 1 | The rulebook in force, the repository's state, and the helper as reviewed | (no EXIT line printed; all four read-only commands returned 0) | `1`; no output from `git status`; `cff66cf905ced8e8ecc011a8b870c1d39ef00b58`; `c39c97984d1e7b86a256c7fab3c7c27eba5337ce` - all as expected |
| 2 | The scratch folder is an ordinary folder on D:, and this task's folder is new | 0 | `SCRATCH CHECK PASS` |
| 3a | The Python borrowed | 0 | `Python 3.15.2` |
| 3b | A copy of DEV's committed software | 0 | `files listed: 503; copied and read back: 503; families kept: all`; `COPY PASS` |
| 4 | The owner is ready | n/a | the owner replied `READY` |
| 5 | DEV's whole test suite on Windows | 0 | `TESTS RUN 1268; FAILURES 0; ERRORS 0; SKIPPED 1`; `OK (skipped=1)` |
| 6 | The report | - | this file |

## Outputs

### Step 1

Command 1:

```
grep -c "^\*\*Version:\*\* v0.10" CLAUDE_CODE_WORKING_FOLDER_TREE/CLAUDE.md
```

```
1
```

Command 2:

```
git status --short --untracked-files=all -- a_p_r_i_r_DEV CLAUDE_CODE_WORKING_FOLDER_TREE/inbox
```

```
```

(no output)

Command 3:

```
git rev-parse HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/REHEARSAL_HELPER.py
```

```
cff66cf905ced8e8ecc011a8b870c1d39ef00b58
```

Command 4:

```
git log --format=%H -1 -- a_p_r_i_r_DEV
```

```
c39c97984d1e7b86a256c7fab3c7c27eba5337ce
```

### Step 2

```
cd "D:/DELETE_ME" && TMP='D:\DELETE_ME' TEMP='D:\DELETE_ME' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" check-scratch "D:\DELETE_ME\a_p_r_i_r\T049"; echo "EXIT $?"
```

```
real path of the scratch folder: D:\DELETE_ME
folders on the way that are links or junctions: []
task folder: D:\DELETE_ME\a_p_r_i_r\T049 (not there yet)
SCRATCH CHECK PASS
EXIT 0
```

### Step 3

First command:

```
mkdir -p "D:/DELETE_ME/a_p_r_i_r/T049/tmp" && cd "D:/DELETE_ME/a_p_r_i_r/T049" && TMP='D:\DELETE_ME\a_p_r_i_r\T049\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T049\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B -c "import sys; print('Python', sys.version.split()[0])"; echo "EXIT $?"
```

```
Python 3.15.2
EXIT 0
```

Second command:

```
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git ls-files a_p_r_i_r_DEV > "D:/DELETE_ME/a_p_r_i_r/T049/files.txt" && cd "D:/DELETE_ME/a_p_r_i_r/T049" && TMP='D:\DELETE_ME\a_p_r_i_r\T049\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T049\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" copy-dev "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" "D:\DELETE_ME\a_p_r_i_r\T049\files.txt" "D:\DELETE_ME\a_p_r_i_r\T049\s_DEV"; echo "EXIT $?"
```

```
files listed: 503; copied and read back: 503; families kept: all
COPY PASS
EXIT 0
```

### Step 4

The runner said, word for word: "The suite starts: DEV's whole suite on Windows, about 25 minutes. Reply READY to start." The owner replied `READY`.

### Step 5

```
cd "D:/DELETE_ME/a_p_r_i_r/T049" && TMP='D:\DELETE_ME\a_p_r_i_r\T049\tmp_suite' TEMP='D:\DELETE_ME\a_p_r_i_r\T049\tmp_suite' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" run-tests "D:\DELETE_ME\a_p_r_i_r\T049\s_DEV" "D:\DELETE_ME\a_p_r_i_r\T049\tmp_suite" > "D:/DELETE_ME/a_p_r_i_r/T049/suite.txt" 2>&1; echo "EXIT $?"; grep -E "^(Python:|Ran |TESTS RUN|SKIPPED|FAIL:|ERROR:)" "D:/DELETE_ME/a_p_r_i_r/T049/suite.txt"; tail -3 "D:/DELETE_ME/a_p_r_i_r/T049/suite.txt"
```

```
EXIT 0
Python: E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe; temporary folder: D:\DELETE_ME\a_p_r_i_r\T049\tmp_suite
Ran 1268 tests in 1205.636s
TESTS RUN 1268; FAILURES 0; ERRORS 0; SKIPPED 1
SKIPPED: test_research_method_status.RetireTest.test_a_file_that_cannot_be_reached_stops: needs a file that cannot be read (POSIX, not root)
OK (skipped=1)
TESTS RUN 1268; FAILURES 0; ERRORS 0; SKIPPED 1
SKIPPED: test_research_method_status.RetireTest.test_a_file_that_cannot_be_reached_stops: needs a file that cannot be read (POSIX, not root)
```

No block of `suite.txt` begins `FAIL:` or `ERROR:`. The suite's time on this PC: `Ran 1268 tests in 1205.636s`.

## Clean-up

Nothing was cleaned up, as the task file says. The folders this task created under `D:\DELETE_ME\`, all still in place:

```
D:\DELETE_ME\a_p_r_i_r\T049
D:\DELETE_ME\a_p_r_i_r\T049\tmp
D:\DELETE_ME\a_p_r_i_r\T049\tmp_suite
D:\DELETE_ME\a_p_r_i_r\T049\s_DEV  (and the folders under it: cpu_topology_tester, deploy, method_template, src, tests)
```

`D:\DELETE_ME\a_p_r_i_r` itself was not created by this task: it was already there, created on 9 December 2026.

## Deviations

None. Step 5 was started in the background and waited for, as the task file allows for that step; the command was unchanged.

## Observations

- The suite took 1205.636 s, against 1392 s for TASK_T048's 1301 tests on this PC.
- The one skip is the expected POSIX-only test, with the expected reason, and the last three lines of `suite.txt` are `OK (skipped=1)`, the `TESTS RUN` line and that same `SKIPPED:` line, as the task file says TASK_T048 printed.
- After each command that began with `cd`, the shell harness printed a line of its own, `Shell cwd was reset to e:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality`. It is the harness's note, not output of the command, so it is not shown inside the output blocks above.
