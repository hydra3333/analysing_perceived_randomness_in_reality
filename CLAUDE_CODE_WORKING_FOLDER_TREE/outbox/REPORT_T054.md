# REPORT_T054 - R-052 on Windows: the one test that TASK_T053 skipped

RESULT: PASS

- Task file: inbox/TASK_T054.md at main-repository commit 1e2c72acf0cc79c03fa62105cd236dcb2493f361
- Run by: Claude Code (local runner), 25 December 2026, 12:25 to 12:28 CAST (UTC+10:30)
- Owner options used: the GO for this task (the real DEV tree's Python borrowed as an interpreter, section 2A item 7(b))
- Machine: Windows 11 Pro 10.0.26300; Python 3.15.3 at `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe`

The test this task is for, `test_an_entry_through_a_link_and_a_link_inside_a_listed_folder_are_faults`, ran on
Windows and printed `ok`. The file ran 25 tests with 0 failures and 0 errors, and `OK (skipped=2)`: the two skips
are the two the task file names, with the reasons it gives.

## Steps

| Step | What | Exit code | Result line |
|---|---|---|---|
| 1 | The rulebook in force, the repository's state, the helper and DEV's last commit | (no EXIT line) | `1`; no output from `git status`; both hashes as expected |
| 2 | The scratch folder is an ordinary folder on D:, and this task's folder is new | 0 | `SCRATCH CHECK PASS` |
| 3 | A copy of DEV's committed software | 0 | `files listed: 813; copied and read back: 813; families kept: all`; `COPY PASS` |
| 4 | The test file, on Windows | 0 | `Ran 25 tests in 0.317s`; `OK (skipped=2)`; the task's test `ok` |
| 5 | The report | - | this file |

## Outputs

### Step 1

```text
$ grep -c "^\*\*Version:\*\* v0.11" CLAUDE_CODE_WORKING_FOLDER_TREE/CLAUDE.md
1

$ git status --short --untracked-files=all -- a_p_r_i_r_DEV CLAUDE_CODE_WORKING_FOLDER_TREE/inbox
(no output)

$ git rev-parse HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/REHEARSAL_HELPER.py
cff66cf905ced8e8ecc011a8b870c1d39ef00b58

$ git log --format=%H -1 -- a_p_r_i_r_DEV
b151783ae9eb22402adc81265813eeee23cee263
```

### Step 2

```text
$ cd "D:/DELETE_ME" && TMP='D:\DELETE_ME' TEMP='D:\DELETE_ME' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" check-scratch "D:\DELETE_ME\a_p_r_i_r\T054"; echo "EXIT $?"
real path of the scratch folder: D:\DELETE_ME
folders on the way that are links or junctions: []
task folder: D:\DELETE_ME\a_p_r_i_r\T054 (not there yet)
SCRATCH CHECK PASS
EXIT 0
```

### Step 3

```text
$ mkdir -p "D:/DELETE_ME/a_p_r_i_r/T054/tmp" && cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git ls-files a_p_r_i_r_DEV > "D:/DELETE_ME/a_p_r_i_r/T054/files.txt" && cd "D:/DELETE_ME/a_p_r_i_r/T054" && TMP='D:\DELETE_ME\a_p_r_i_r\T054\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T054\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" copy-dev "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" "D:\DELETE_ME\a_p_r_i_r\T054\files.txt" "D:\DELETE_ME\a_p_r_i_r\T054\s_DEV"; echo "EXIT $?"
files listed: 813; copied and read back: 813; families kept: all
COPY PASS
EXIT 0
```

### Step 4

```text
$ cd "D:/DELETE_ME/a_p_r_i_r/T054" && TMP='D:\DELETE_ME\a_p_r_i_r\T054\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T054\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B -c "import sys, unittest; sys.path[:0] = ['D:/DELETE_ME/a_p_r_i_r/T054/s_DEV/src', 'D:/DELETE_ME/a_p_r_i_r/T054/s_DEV/src/methods', 'D:/DELETE_ME/a_p_r_i_r/T054/s_DEV/tests']; unittest.main(module='test_research_db_lists', argv=['TASK_T054'], verbosity=2)" 2>&1; echo "EXIT $?"
test_a_folder_that_cannot_be_listed_fails_the_whole_list_and_is_never_left_out_without_a_word (test_research_db_lists.ARefusedEntry.test_a_folder_that_cannot_be_listed_fails_the_whole_list_and_is_never_left_out_without_a_word) ... ok
test_a_folder_under_files_and_a_file_under_folders_are_faults (test_research_db_lists.ARefusedEntry.test_a_folder_under_files_and_a_file_under_folders_are_faults) ... ok
test_a_line_under_no_section_and_a_section_that_is_neither_are_faults (test_research_db_lists.ARefusedEntry.test_a_line_under_no_section_and_a_section_that_is_neither_are_faults) ... ok
test_a_link_to_a_file_is_a_fault_named_by_itself_or_inside_a_listed_folder (test_research_db_lists.ARefusedEntry.test_a_link_to_a_file_is_a_fault_named_by_itself_or_inside_a_listed_folder) ... skipped 'this machine cannot make a symbolic link to a file'
test_a_list_that_is_not_utf8_text_or_holds_a_nul_is_a_fault (test_research_db_lists.ARefusedEntry.test_a_list_that_is_not_utf8_text_or_holds_a_nul_is_a_fault) ... ok
test_a_named_file_or_folder_that_is_not_there_is_a_fault (test_research_db_lists.ARefusedEntry.test_a_named_file_or_folder_that_is_not_there_is_a_fault) ... ok
test_an_entry_that_is_another_again_apart_from_case_and_slashes_is_a_fault (test_research_db_lists.ARefusedEntry.test_an_entry_that_is_another_again_apart_from_case_and_slashes_is_a_fault) ... ok
test_an_entry_through_a_link_and_a_link_inside_a_listed_folder_are_faults (test_research_db_lists.ARefusedEntry.test_an_entry_through_a_link_and_a_link_inside_a_listed_folder_are_faults) ... ok
test_each_entry_the_design_refuses_is_a_fault_that_names_its_line (test_research_db_lists.ARefusedEntry.test_each_entry_the_design_refuses_is_a_fault_that_names_its_line) ... ok
test_every_fault_says_what_to_do (test_research_db_lists.ARefusedEntry.test_every_fault_says_what_to_do) ... ok
test_only_a_list_that_is_not_there_is_absent_and_anything_else_in_its_place_is_a_fault (test_research_db_lists.ARefusedEntry.test_only_a_list_that_is_not_there_is_absent_and_anything_else_in_its_place_is_a_fault) ... ok
test_the_projects_list_may_not_begin_with_the_signature_and_the_owners_own_file_may (test_research_db_lists.ARefusedEntry.test_the_projects_list_may_not_begin_with_the_signature_and_the_owners_own_file_may) ... ok
test_the_owners_list_absent_empty_or_naming_an_empty_folder_is_a_selection_of_none_and_no_fault (test_research_db_lists.ASelectionOfNone.test_the_owners_list_absent_empty_or_naming_an_empty_folder_is_a_selection_of_none_and_no_fault) ... ok
test_the_projects_list_absent_is_a_fault_and_never_a_selection_of_none (test_research_db_lists.ASelectionOfNone.test_the_projects_list_absent_is_a_fault_and_never_a_selection_of_none) ... ok
test_a_database_a_cache_and_a_file_still_being_written_under_a_listed_folder_are_not_carried (test_research_db_lists.ASoundList.test_a_database_a_cache_and_a_file_still_being_written_under_a_listed_folder_are_not_carried) ... ok
test_a_file_named_twice_over_by_a_file_entry_and_its_folder_is_given_once_and_in_order (test_research_db_lists.ASoundList.test_a_file_named_twice_over_by_a_file_entry_and_its_folder_is_given_once_and_in_order) ... ok
test_a_folder_entry_is_everything_under_it_and_a_file_entry_is_that_one_file (test_research_db_lists.ASoundList.test_a_folder_entry_is_everything_under_it_and_a_file_entry_is_that_one_file) ... ok
test_comments_and_blank_lines_are_passed_over_and_sections_are_read_in_any_case (test_research_db_lists.ASoundList.test_comments_and_blank_lines_are_passed_over_and_sections_are_read_in_any_case) ... ok
test_either_slash_and_one_slash_at_the_end_mean_the_same_path (test_research_db_lists.ASoundList.test_either_slash_and_one_slash_at_the_end_mean_the_same_path) ... ok
test_the_reader_and_these_tests_pass_the_file_form_check_and_the_reader_writes_nothing (test_research_db_lists.TheReadersOwnForm.test_the_reader_and_these_tests_pass_the_file_form_check_and_the_reader_writes_nothing) ... ok
test_an_entry_of_his_that_is_lies_inside_or_holds_one_of_the_projects_is_a_fault_of_his_list (test_research_db_lists.TheTwoListsApart.test_an_entry_of_his_that_is_lies_inside_or_holds_one_of_the_projects_is_a_fault_of_his_list) ... ok
test_an_overlap_does_not_hide_a_fault_of_the_projects_own_list (test_research_db_lists.TheTwoListsApart.test_an_overlap_does_not_hide_a_fault_of_the_projects_own_list) ... ok
test_his_folder_that_holds_a_file_of_the_projects_is_an_overlap (test_research_db_lists.TheTwoListsApart.test_his_folder_that_holds_a_file_of_the_projects_is_an_overlap) ... ok
test_the_projects_list_must_cover_itself_and_the_place_of_its_approval_and_the_owners_need_not (test_research_db_lists.TheTwoListsApart.test_the_projects_list_must_cover_itself_and_the_place_of_its_approval_and_the_owners_need_not) ... ok
test_two_files_whose_names_differ_only_in_case_are_a_fault_and_one_file_named_twice_is_not (test_research_db_lists.TheTwoListsApart.test_two_files_whose_names_differ_only_in_case_are_a_fault_and_one_file_named_twice_is_not) ... skipped 'this disk does not tell the two names apart, so there can be no two'

----------------------------------------------------------------------
Ran 25 tests in 0.317s

OK (skipped=2)
EXIT 0
```

## Clean-up

Nothing was cleaned up: the task file says the owner deletes `D:\DELETE_ME\a_p_r_i_r\T054` himself.

Folders this task created under `D:\DELETE_ME\`:

- `D:\DELETE_ME\a_p_r_i_r\T054` (with `tmp`, `s_DEV` and `files.txt` inside it) - not removed.

`D:\DELETE_ME\a_p_r_i_r` was already there from earlier tasks; nothing in it but this task's own folder was read,
written or touched.

## Deviations

None.

## Observations

- This account could not make a symbolic link to a file, so the first of the two named skips was skipped, and the
  line is `OK (skipped=2)`, the first of the two forms step 4 expects.
- No warning was printed by any step.
