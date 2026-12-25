# REPORT_T055 - R-052 on Windows: the tests of the trial's corrections

RESULT: PASS

- Task file: inbox/TASK_T055.md at main-repository commit 94f0440d55811e0e7fc30025b78fdff0d1e31887 (the file itself
  last changed in commit 51b11e8423780547458046961d282efa3f8d00ad)
- Run by: Claude Code (local runner), 25 December 2026, 17:21 to 17:24 CAST (UTC+10:30)
- Owner options used: the GO for this task (the real DEV tree's Python borrowed as an interpreter, section 2A item 7(b))
- Machine: Windows 11 Pro 10.0.26300; Python 3.15.3 at `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe`

The five test files of the trial's four corrections (S5-1 to S5-4) ran on Windows. Every line step 4 expects was
printed, among them the test Linux cannot run,
`test_the_real_shell_starts_with_his_settings_on_and_shows_a_boxed_table_with_null_a_word`, which printed `ok`. The
five files ran 117 tests with 0 failures and 0 errors, and `OK (skipped=1)`: the one skip is the one the task file
names, with the reason it gives.

## Steps

| Step | What | Exit code | Result line |
|---|---|---|---|
| 1 | The rulebook in force, the repository's state, the helper and DEV's last commit | (no EXIT line) | `1`; no output from `git status`; both hashes as expected |
| 2 | The scratch folder is an ordinary folder on D:, and this task's folder is new | 0 | `SCRATCH CHECK PASS` |
| 3 | A copy of DEV's committed software | 0 | `files listed: 814; copied and read back: 814; families kept: all`; `COPY PASS` |
| 4 | The five test files, on Windows | 0 | `Ran 117 tests in 84.287s`; `OK (skipped=1)`; the four named tests `ok`, the one named skip |
| 5 | The report | - | this file |

## Outputs

### Step 1

```text
$ grep -c "^\*\*Version:\*\* v0.11" CLAUDE_CODE_WORKING_FOLDER_TREE/CLAUDE.md
1

$ git status --short --untracked-files=all -- a_p_r_i_r_DEV/src a_p_r_i_r_DEV/tests a_p_r_i_r_DEV/deploy a_p_r_i_r_DEV/DB/system a_p_r_i_r_DEV/DB/examples CLAUDE_CODE_WORKING_FOLDER_TREE/inbox
(no output)

$ git rev-parse HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/REHEARSAL_HELPER.py
cff66cf905ced8e8ecc011a8b870c1d39ef00b58

$ git log --format=%H -1 -- a_p_r_i_r_DEV
93f8cee085ee61baaab634d72b21880f68f0be1d
```

### Step 2

```text
$ cd "D:/DELETE_ME" && TMP='D:\DELETE_ME' TEMP='D:\DELETE_ME' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" check-scratch "D:\DELETE_ME\a_p_r_i_r\T055"; echo "EXIT $?"
real path of the scratch folder: D:\DELETE_ME
folders on the way that are links or junctions: []
task folder: D:\DELETE_ME\a_p_r_i_r\T055 (not there yet)
SCRATCH CHECK PASS
EXIT 0
```

### Step 3

```text
$ mkdir -p "D:/DELETE_ME/a_p_r_i_r/T055/tmp" && cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git ls-files a_p_r_i_r_DEV > "D:/DELETE_ME/a_p_r_i_r/T055/files.txt" && cd "D:/DELETE_ME/a_p_r_i_r/T055" && TMP='D:\DELETE_ME\a_p_r_i_r\T055\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T055\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" copy-dev "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" "D:\DELETE_ME\a_p_r_i_r\T055\files.txt" "D:\DELETE_ME\a_p_r_i_r\T055\s_DEV"; echo "EXIT $?"
files listed: 814; copied and read back: 814; families kept: all
COPY PASS
EXIT 0
```

### Step 4

```text
$ cd "D:/DELETE_ME/a_p_r_i_r/T055" && TMP='D:\DELETE_ME\a_p_r_i_r\T055\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T055\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B -c "import sys, unittest; sys.path[:0] = ['D:/DELETE_ME/a_p_r_i_r/T055/s_DEV/src', 'D:/DELETE_ME/a_p_r_i_r/T055/s_DEV/src/methods', 'D:/DELETE_ME/a_p_r_i_r/T055/s_DEV/tests']; unittest.main(module=None, argv=['TASK_T055', 'test_research_db_build', 'test_research_db_query', 'test_research_db_rows', 'test_research_db_save', 'test_research_db_open'], verbosity=2)" > "D:/DELETE_ME/a_p_r_i_r/T055/tests.txt" 2>&1; echo "EXIT $?"; grep -E "skipped '|^Ran |^OK|^FAILED|^FAIL:|^ERROR:|test_the_real_shell_starts|test_a_method_with_no_forecast_due_yet|test_the_screen_shows_the_times|test_a_long_stage_says" "D:/DELETE_ME/a_p_r_i_r/T055/tests.txt"
EXIT 0
test_a_long_stage_says_now_and_then_how_far_it_has_come (test_research_db_build.ABuild.test_a_long_stage_says_now_and_then_how_far_it_has_come) ... ok
test_a_method_with_no_forecast_due_yet_is_in_the_database_and_the_report_says_so (test_research_db_build.ABuild.test_a_method_with_no_forecast_due_yet_is_in_the_database_and_the_report_says_so) ... ok
test_ctrl_c_in_a_long_statement_stops_it_and_keeps_nothing (test_research_db_query.AllOrNothing.test_ctrl_c_in_a_long_statement_stops_it_and_keeps_nothing) ... skipped 'the signal is sent as Linux sends it; on Windows it is pressed by hand'
test_the_screen_shows_the_times_of_the_run_and_of_each_statement_and_a_saved_answer_does_not (test_research_db_query.AllOrNothing.test_the_screen_shows_the_times_of_the_run_and_of_each_statement_and_a_saved_answer_does_not) ... ok
test_the_real_shell_starts_with_his_settings_on_and_shows_a_boxed_table_with_null_a_word (test_research_db_open.TheShell.test_the_real_shell_starts_with_his_settings_on_and_shows_a_boxed_table_with_null_a_word) ... ok
Ran 117 tests in 84.287s
OK (skipped=1)
```

The five tests the step names each printed its own line as expected, and the only line holding `skipped '` is the
one the step names. No line beginning `FAIL:`, `ERROR:` or `FAILED` was printed.

## Clean-up

Nothing was cleaned up: the task file says the owner deletes `D:\DELETE_ME\a_p_r_i_r\T055` himself.

Folders this task created under `D:\DELETE_ME\`:

- `D:\DELETE_ME\a_p_r_i_r\T055` (with `tmp`, `s_DEV`, `files.txt` and `tests.txt` inside it) - not removed.

`D:\DELETE_ME\a_p_r_i_r` was already there from earlier tasks; nothing in it but this task's own folder was read,
written or touched. No earlier task's folder was used or touched.

## Deviations

None.

## Observations

- `Ran 117 tests in 84.287s`: the whole of step 4 took under two minutes.
- No warning was printed by any step.
- Git Bash reported after each step that ran with `cd` that the shell's working folder was put back to the
  repository root; no command was affected.
