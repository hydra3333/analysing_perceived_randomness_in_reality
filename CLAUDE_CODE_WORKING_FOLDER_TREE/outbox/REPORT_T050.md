# REPORT_T050 - B1's fix (RAT-167) on Windows: DEV's whole suite at 23e50700, with DEV's Python 3.15.2

RESULT: STOP at step 5

- Task file: inbox/TASK_T050.md at main-repository commit 13824a60e3d87626281251f1fb7e50ac7e218765
- Run by: Claude Code (local runner), 12 December 2026, finished 17:52 local time (UTC+10:30)
- Owner options used: defaults; the owner's GO for this task (the borrowed DEV interpreter, section 2A item 7(b)) and his reply `READY` at step 4
- Machine: Windows 11 Pro 10.0.26300; Python 3.15.2 at E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe

## Steps

| Step | What | Exit code | Result line |
|---|---|---|---|
| 1 | The rulebook in force, the repository's state, and the helper as reviewed | (no EXIT line; four read-only commands) | All four as expected: `1`; no output; `cff66cf905ced8e8ecc011a8b870c1d39ef00b58`; `23e50700385cc13fe139fd043b4bfe1e2569fbc2` |
| 2 | `check-scratch` on D:\DELETE_ME\a_p_r_i_r\T050 | 0 | `SCRATCH CHECK PASS` |
| 3, first command | The Python borrowed | 0 | `Python 3.15.2` |
| 3, second command | `copy-dev`: a copy of DEV's committed software | 0 | `files listed: 507; copied and read back: 507; families kept: all`; `COPY PASS` |
| 4 | The owner is ready | n/a | The owner replied `READY` |
| 5 | DEV's whole test suite on Windows | 1 | `TESTS RUN 1311; FAILURES 1; ERRORS 0; SKIPPED 3` - STOP (step 5 expects `FAILURES 0` and `EXIT 0`) |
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
23e50700385cc13fe139fd043b4bfe1e2569fbc2
```

### Step 2

```text
cd "D:/DELETE_ME" && TMP='D:\DELETE_ME' TEMP='D:\DELETE_ME' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" check-scratch "D:\DELETE_ME\a_p_r_i_r\T050"; echo "EXIT $?"
```

```text
real path of the scratch folder: D:\DELETE_ME
folders on the way that are links or junctions: []
task folder: D:\DELETE_ME\a_p_r_i_r\T050 (not there yet)
SCRATCH CHECK PASS
EXIT 0
```

### Step 3, first command

```text
mkdir -p "D:/DELETE_ME/a_p_r_i_r/T050/tmp" && cd "D:/DELETE_ME/a_p_r_i_r/T050" && TMP='D:\DELETE_ME\a_p_r_i_r\T050\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T050\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B -c "import sys; print('Python', sys.version.split()[0])"; echo "EXIT $?"
```

```text
Python 3.15.2
EXIT 0
```

### Step 3, second command

```text
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git ls-files a_p_r_i_r_DEV > "D:/DELETE_ME/a_p_r_i_r/T050/files.txt" && cd "D:/DELETE_ME/a_p_r_i_r/T050" && TMP='D:\DELETE_ME\a_p_r_i_r\T050\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T050\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" copy-dev "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" "D:\DELETE_ME\a_p_r_i_r\T050\files.txt" "D:\DELETE_ME\a_p_r_i_r\T050\s_DEV"; echo "EXIT $?"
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
cd "D:/DELETE_ME/a_p_r_i_r/T050" && TMP='D:\DELETE_ME\a_p_r_i_r\T050\tmp_suite' TEMP='D:\DELETE_ME\a_p_r_i_r\T050\tmp_suite' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" run-tests "D:\DELETE_ME\a_p_r_i_r\T050\s_DEV" "D:\DELETE_ME\a_p_r_i_r\T050\tmp_suite" > "D:/DELETE_ME/a_p_r_i_r/T050/suite.txt" 2>&1; echo "EXIT $?"; grep -E "^(Python:|Ran |TESTS RUN|SKIPPED|FAIL:|ERROR:)" "D:/DELETE_ME/a_p_r_i_r/T050/suite.txt"; tail -5 "D:/DELETE_ME/a_p_r_i_r/T050/suite.txt"
```

The command was started in the background, unchanged, and waited for to its end, as step 5 allows. Its whole output:

```text
EXIT 1
Python: E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe; temporary folder: D:\DELETE_ME\a_p_r_i_r\T050\tmp_suite
FAIL: test_unsafe_names_are_refused_whole_and_never_cleaned_up (test_research_release.TheOnePathAndCrcCheck.test_unsafe_names_are_refused_whole_and_never_cleaned_up) (members=['a\\b.txt'])
Ran 1311 tests in 1183.933s
TESTS RUN 1311; FAILURES 1; ERRORS 0; SKIPPED 3
SKIPPED: test_research_method_status.RetireTest.test_a_file_that_cannot_be_reached_stops: needs a file that cannot be read (POSIX, not root)
SKIPPED: test_research_release.TheStartProgramsOnThePcsOwnPython.test_copy_from_backup_check_runs_with_the_standard_library_alone: B2 on hold: these test the receiver run whole on the PC's own Python, which RAT-167 corrected; B1's fix restored the reader (numpy loaded at import, as accepted in B1); B2's rework replaces them
SKIPPED: test_research_release.TheStartProgramsOnThePcsOwnPython.test_install_release_check_and_a_first_pause_run_with_the_standard_library_alone: B2 on hold: these test the receiver run whole on the PC's own Python, which RAT-167 corrected; B1's fix restored the reader (numpy loaded at import, as accepted in B1); B2's rework replaces them
FAILED (failures=1, skipped=3)
TESTS RUN 1311; FAILURES 1; ERRORS 0; SKIPPED 3
SKIPPED: test_research_method_status.RetireTest.test_a_file_that_cannot_be_reached_stops: needs a file that cannot be read (POSIX, not root)
SKIPPED: test_research_release.TheStartProgramsOnThePcsOwnPython.test_copy_from_backup_check_runs_with_the_standard_library_alone: B2 on hold: these test the receiver run whole on the PC's own Python, which RAT-167 corrected; B1's fix restored the reader (numpy loaded at import, as accepted in B1); B2's rework replaces them
SKIPPED: test_research_release.TheStartProgramsOnThePcsOwnPython.test_install_release_check_and_a_first_pause_run_with_the_standard_library_alone: B2 on hold: these test the receiver run whole on the PC's own Python, which RAT-167 corrected; B1's fix restored the reader (numpy loaded at import, as accepted in B1); B2's rework replaces them
```

STOP at step 5. Step 5 expects `EXIT 0` and `TESTS RUN 1311; FAILURES 0; ERRORS 0; SKIPPED 3`; the exit code was 1
and one test failed. Everything else on those lines is as step 5 expects: 1311 tests run, 0 errors, 3 skipped, and
those three the ones it names, each with the reason it names.

Step 5 asks for every block of `suite.txt` that begins `FAIL:` or `ERROR:`, up to its next line of `-` characters,
and every `SKIPPED:` line. There is one such block and no `ERROR:` block. It is given here down to the second line
of `-` characters, so that the traceback lying between the two lines of `-` characters is whole (lines 3 to 12 of
`suite.txt`):

```text
======================================================================
FAIL: test_unsafe_names_are_refused_whole_and_never_cleaned_up (test_research_release.TheOnePathAndCrcCheck.test_unsafe_names_are_refused_whole_and_never_cleaned_up) (members=['a\\b.txt'])
----------------------------------------------------------------------
Traceback (most recent call last):
  File "D:\DELETE_ME\a_p_r_i_r\T050\s_DEV\tests\test_research_release.py", line 304, in test_unsafe_names_are_refused_whole_and_never_cleaned_up
    with self.assertRaises(zip_check.ZipRefused):
         ~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^
AssertionError: ZipRefused not raised

----------------------------------------------------------------------
```

Every `SKIPPED:` line of `suite.txt` (three lines, each printed twice by the suite, as the output above shows):

```text
SKIPPED: test_research_method_status.RetireTest.test_a_file_that_cannot_be_reached_stops: needs a file that cannot be read (POSIX, not root)
SKIPPED: test_research_release.TheStartProgramsOnThePcsOwnPython.test_copy_from_backup_check_runs_with_the_standard_library_alone: B2 on hold: these test the receiver run whole on the PC's own Python, which RAT-167 corrected; B1's fix restored the reader (numpy loaded at import, as accepted in B1); B2's rework replaces them
SKIPPED: test_research_release.TheStartProgramsOnThePcsOwnPython.test_install_release_check_and_a_first_pause_run_with_the_standard_library_alone: B2 on hold: these test the receiver run whole on the PC's own Python, which RAT-167 corrected; B1's fix restored the reader (numpy loaded at import, as accepted in B1); B2's rework replaces them
```

The suite's time on this PC: `Ran 1311 tests in 1183.933s`.

## Clean-up

Nothing was cleaned up, as the task file says: the owner deletes `D:\DELETE_ME\a_p_r_i_r\T050` himself when the
reviewer has read this report. The scratch folder is left exactly as it stood at the STOP (rulebook rule 10 and
section 2A item 9).

Folders this task created under `D:\DELETE_ME\`, all still in place:

```text
D:\DELETE_ME\a_p_r_i_r\T050
D:\DELETE_ME\a_p_r_i_r\T050\tmp
D:\DELETE_ME\a_p_r_i_r\T050\tmp_suite      (with whatever the suite left inside it)
D:\DELETE_ME\a_p_r_i_r\T050\s_DEV          (and its subfolders, from DEV's committed file list)
```

`D:\DELETE_ME\a_p_r_i_r` was already there (it holds `T049`), and `D:\DELETE_ME` is the owner's own folder; neither
was created by this task. Nothing outside `D:\DELETE_ME\` was written but this report.

## Deviations

- The report file was written with the editor's file-writing tool instead of a shell here-document: the permission
  settings refused the here-document command. The file written is the one the task asks for, in the place it asks
  for, and no other file was touched.
- Otherwise none. Steps 1 to 5 were run exactly as written, in order, and the task stopped at step 5 on its
  failure, with no retry, rerun or undo, and no command of step 5 started again.

## Observations

- Step 5 was started in the background and ran to its end untouched; no process was ended, and Ctrl+C was never
  pressed.
- The failing test's `FAIL:` line ends `(members=['a\\b.txt'])`, so the test is parameterised and this is the one
  member list that failed; the suite's progress line shows a single `F`.
- The traceback's file path shows the test ran from the copy under `D:\DELETE_ME\a_p_r_i_r\T050\s_DEV`.
- No warning was printed anywhere in `suite.txt`. The `Python:` line names DEV's interpreter and the task's own
  temporary folder, as step 5 expects.
