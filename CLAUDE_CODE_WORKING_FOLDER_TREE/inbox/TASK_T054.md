# TASK_T054 - R-052 on Windows: the one test that TASK_T053 skipped

**Task ID:** T054. **Version:** r0. **Date:** 25 December 2026. **Author:** the Claude web chat (on Opus 5.6).
**Rulebook v0.11** (step 1 checks). **Section 2A applies to steps 2 to 4, in the new folder
`D:\DELETE_ME\a_p_r_i_r\T054`.**

**Purpose.** TASK_T053 passed every case and 2036 tests without a failure, and stopped at one skip that its author had
not named: the test that a list of files is never followed through a link. That test asked for symbolic links, which
this Windows account may not make. It now makes a junction there, and this task runs its test file on Windows. **About
two minutes; nothing to answer while it runs.**

**What it does not do.** No command of rule 7, no network, no environment built, no results of any kind: one file of
tests, on invented files in this task's own folder. The real DEV tree is only read, by copying its committed software;
its Python is borrowed as an interpreter only (section 2A item 7(b)), always `-I -B`. **This is taken only if the
owner accepts it with his GO for this task, as he did for TASK_T048 to TASK_T053.**

**Before the owner starts this task:** `git pull --ff-only` in the main repository. The words that start it:
`Do inbox\TASK_T054.md`. TASK_T053's folder is neither used nor touched.

Run each command in Git Bash exactly as written, starting from
`E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality`, one at a time. On anything other than the
expected lines and exit code: STOP (rulebook rule 10), leave the scratch folder as it is, and go to step 5.

## Steps

**1. The rulebook in force, the repository's state, the helper and DEV's last commit.**
```
grep -c "^\*\*Version:\*\* v0.11" CLAUDE_CODE_WORKING_FOLDER_TREE/CLAUDE.md
git status --short --untracked-files=all -- a_p_r_i_r_DEV CLAUDE_CODE_WORKING_FOLDER_TREE/inbox
git rev-parse HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/REHEARSAL_HELPER.py
git log --format=%H -1 -- a_p_r_i_r_DEV
```
Expected: `1`; no output from `git status`; `cff66cf905ced8e8ecc011a8b870c1d39ef00b58`;
`b151783ae9eb22402adc81265813eeee23cee263`. Anything else: STOP.

**2. The scratch folder is an ordinary folder on D:, and this task's folder is new.**
```
cd "D:/DELETE_ME" && TMP='D:\DELETE_ME' TEMP='D:\DELETE_ME' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" check-scratch "D:\DELETE_ME\a_p_r_i_r\T054"; echo "EXIT $?"
```
Expected: `SCRATCH CHECK PASS`; `EXIT 0`.

**3. A copy of DEV's committed software.**
```
mkdir -p "D:/DELETE_ME/a_p_r_i_r/T054/tmp" && cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git ls-files a_p_r_i_r_DEV > "D:/DELETE_ME/a_p_r_i_r/T054/files.txt" && cd "D:/DELETE_ME/a_p_r_i_r/T054" && TMP='D:\DELETE_ME\a_p_r_i_r\T054\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T054\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" copy-dev "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" "D:\DELETE_ME\a_p_r_i_r\T054\files.txt" "D:\DELETE_ME\a_p_r_i_r\T054\s_DEV"; echo "EXIT $?"
```
Expected: `files listed: 813; copied and read back: 813; families kept: all`; `COPY PASS`; `EXIT 0`.

**4. The test file, on Windows.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T054" && TMP='D:\DELETE_ME\a_p_r_i_r\T054\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T054\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B -c "import sys, unittest; sys.path[:0] = ['D:/DELETE_ME/a_p_r_i_r/T054/s_DEV/src', 'D:/DELETE_ME/a_p_r_i_r/T054/s_DEV/src/methods', 'D:/DELETE_ME/a_p_r_i_r/T054/s_DEV/tests']; unittest.main(module='test_research_db_lists', argv=['TASK_T054'], verbosity=2)" 2>&1; echo "EXIT $?"
```
Expected: `test_an_entry_through_a_link_and_a_link_inside_a_listed_folder_are_faults (...) ... ok` (**the one this
task is for**); `Ran 25 tests in <s>s`; `OK (skipped=2)`; `EXIT 0`. The two skips are
`test_a_link_to_a_file_is_a_fault_named_by_itself_or_inside_a_listed_folder`, with the reason
`this machine cannot make a symbolic link to a file`, and
`test_two_files_whose_names_differ_only_in_case_are_a_fault_and_one_file_named_twice_is_not`, with the reason
`this disk does not tell the two names apart, so there can be no two`. (If this account may make symbolic links after
all, the first runs and shows `ok`, and the line is `OK (skipped=1)`: that is as expected too.) Anything else: STOP.

**5. The report.** Write `outbox\REPORT_T054.md` as `outbox\README.md` says, with step 4's output whole, and commit it
with `tools\cc_clone.py commit-report`; do not push. If any line would show the Windows user's own folder, write it as
`%USERPROFILE%`. Nothing is cleaned up: the owner deletes `D:\DELETE_ME\a_p_r_i_r\T054` himself. Then tell the owner, in
two or three lines: the result line, the report's path, and "please push".
