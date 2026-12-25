# TASK_T055 - R-052 on Windows: the tests of the trial's corrections

**Task ID:** T055. **Version:** r0. **Date:** 25 December 2026. **Author:** the Claude web chat (on Opus 5.6 and
Fable 5.2). **Rulebook v0.11** (step 1 checks). **Section 2A applies to steps 2 to 4, in the new folder
`D:\DELETE_ME\a_p_r_i_r\T055`.**

**Purpose.** The trial of 25 December 2026 gave four corrections to the database software (S5-1 to S5-4, decision log
entries 1444 to 1450; code commit `93f8cee0`). Their tests passed on Linux. This task runs the five test files they
touch on Windows, where one test runs that Linux cannot: the shipped SQLite shell started with its start-up file.
**About three minutes; nothing to answer while it runs.**

**What it does not do.** No command of rule 7, no network, no environment built, no results of any kind: five files
of tests, on invented files in this task's own folder. The real DEV tree is only read, by copying its committed
software; its Python is borrowed as an interpreter only (section 2A item 7(b)), always `-I -B`. **This is taken only
if the owner accepts it with his GO for this task, as he did for TASK_T048 to TASK_T054.**

**Before the owner starts this task:** `git pull --ff-only` in the main repository. The words that start it:
`Do inbox\TASK_T055.md`. No earlier task's folder is used or touched.

Run each command in Git Bash exactly as written, starting from
`E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality`, one at a time. On anything other than the
expected lines and exit code: STOP (rulebook rule 10), leave the scratch folder as it is, and go to step 5.

## Steps

**1. The rulebook in force, the repository's state, the helper and DEV's last commit.**
```
grep -c "^\*\*Version:\*\* v0.11" CLAUDE_CODE_WORKING_FOLDER_TREE/CLAUDE.md
git status --short --untracked-files=all -- a_p_r_i_r_DEV/src a_p_r_i_r_DEV/tests a_p_r_i_r_DEV/deploy a_p_r_i_r_DEV/DB/system a_p_r_i_r_DEV/DB/examples CLAUDE_CODE_WORKING_FOLDER_TREE/inbox
git rev-parse HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/REHEARSAL_HELPER.py
git log --format=%H -1 -- a_p_r_i_r_DEV
```
Expected: `1`; no output from `git status`; `cff66cf905ced8e8ecc011a8b870c1d39ef00b58`;
`93f8cee085ee61baaab634d72b21880f68f0be1d`. Anything else: STOP. (The owner's own databases and build reports in
`a_p_r_i_r_DEV\DB` are not looked at: Git ignores them, and this task never reads them.)

**2. The scratch folder is an ordinary folder on D:, and this task's folder is new.**
```
cd "D:/DELETE_ME" && TMP='D:\DELETE_ME' TEMP='D:\DELETE_ME' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" check-scratch "D:\DELETE_ME\a_p_r_i_r\T055"; echo "EXIT $?"
```
Expected: `SCRATCH CHECK PASS`; `EXIT 0`.

**3. A copy of DEV's committed software.**
```
mkdir -p "D:/DELETE_ME/a_p_r_i_r/T055/tmp" && cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git ls-files a_p_r_i_r_DEV > "D:/DELETE_ME/a_p_r_i_r/T055/files.txt" && cd "D:/DELETE_ME/a_p_r_i_r/T055" && TMP='D:\DELETE_ME\a_p_r_i_r\T055\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T055\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" copy-dev "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" "D:\DELETE_ME\a_p_r_i_r\T055\files.txt" "D:\DELETE_ME\a_p_r_i_r\T055\s_DEV"; echo "EXIT $?"
```
Expected: `files listed: 814; copied and read back: 814; families kept: all`; `COPY PASS`; `EXIT 0`.

**4. The five test files, on Windows.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T055" && TMP='D:\DELETE_ME\a_p_r_i_r\T055\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T055\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B -c "import sys, unittest; sys.path[:0] = ['D:/DELETE_ME/a_p_r_i_r/T055/s_DEV/src', 'D:/DELETE_ME/a_p_r_i_r/T055/s_DEV/src/methods', 'D:/DELETE_ME/a_p_r_i_r/T055/s_DEV/tests']; unittest.main(module=None, argv=['TASK_T055', 'test_research_db_build', 'test_research_db_query', 'test_research_db_rows', 'test_research_db_save', 'test_research_db_open'], verbosity=2)" > "D:/DELETE_ME/a_p_r_i_r/T055/tests.txt" 2>&1; echo "EXIT $?"; grep -E "skipped '|^Ran |^OK|^FAILED|^FAIL:|^ERROR:|test_the_real_shell_starts|test_a_method_with_no_forecast_due_yet|test_the_screen_shows_the_times|test_a_long_stage_says" "D:/DELETE_ME/a_p_r_i_r/T055/tests.txt"
```
Expected: `EXIT 0`; then these lines, each test's own line ending as shown:
- `test_the_real_shell_starts_with_his_settings_on_and_shows_a_boxed_table_with_null_a_word (...) ... ok`
  (**the one Linux cannot run**)
- `test_a_method_with_no_forecast_due_yet_is_in_the_database_and_the_report_says_so (...) ... ok`
- `test_the_screen_shows_the_times_of_the_run_and_of_each_statement_and_a_saved_answer_does_not (...) ... ok`
- `test_a_long_stage_says_now_and_then_how_far_it_has_come (...) ... ok`
- `test_ctrl_c_in_a_long_statement_stops_it_and_keeps_nothing (...) ... skipped 'the signal is sent as Linux sends
  it; on Windows it is pressed by hand'`
- `Ran 117 tests in <s>s`
- `OK (skipped=1)`

Any failure or error, another total, or any other skip: STOP, and put in the report every block of `tests.txt` that
begins `FAIL:` or `ERROR:`, up to its next line of `=` characters, and every line that holds `skipped '`.

**5. The report.** Write `outbox\REPORT_T055.md` as `outbox\README.md` says, with what step 4 printed whole, and
commit it with `tools\cc_clone.py commit-report`; do not push. If any line would show the Windows user's own folder,
write it as `%USERPROFILE%`. Nothing is cleaned up: the owner deletes `D:\DELETE_ME\a_p_r_i_r\T055` himself. Then tell
the owner, in two or three lines: the result line, the report's path, and "please push".
